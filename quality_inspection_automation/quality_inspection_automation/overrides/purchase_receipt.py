import frappe
from frappe import _
from frappe.utils import flt
from quality_inspection_automation.quality_inspection_automation.utils.quality_inspection_helper import (
    create_quality_inspection_for_item,
    create_purchase_return,
    get_quality_inspection_settings
)

def before_save(doc, method):
    """Before saving Purchase Receipt"""
    # Set status to "Under Inspection" if QI is required
    items_requiring_qi = [item for item in doc.items if frappe.db.get_value("Item", item.item_code, "inspection_required_before_purchase")]

    if items_requiring_qi and doc.docstatus == 0:
        if not hasattr(doc, 'status') or doc.status != "Under Inspection":
            doc.status = "Under Inspection"

def before_submit(doc, method):
    """Before submitting Purchase Receipt"""
    # Check if all quality inspections are completed
    for item in doc.items:
        if frappe.db.get_value("Item", item.item_code, "inspection_required_before_purchase"):
            qi_status = get_qi_status_for_item(doc.name, item.item_code, item.idx)
            if qi_status == "In Progress":
                frappe.throw(_("Cannot submit Purchase Receipt. Quality Inspection for item {0} in row {1} is still in progress.").format(item.item_code, item.idx))


def on_submit(doc, method):
    """After submitting Purchase Receipt"""
    settings = get_quality_inspection_settings()
    
    # Create purchase return for rejected quantities
    items_with_rejected_qty = []
    for item in doc.items:
        if flt(item.get('rejected_quantity', 0)) > 0:
            items_with_rejected_qty.append(item)
    
    if items_with_rejected_qty:
        create_purchase_return(doc, items_with_rejected_qty)

def after_insert(doc, method):
    if doc.is_return:
        return
    # Create Quality Inspections automatically
    for item in doc.items:
        create_quality_inspection_for_item(doc, item)

def get_qi_status_for_item(purchase_receipt, item_code, item_row):
    """Get Quality Inspection status for a specific item"""
    qi = frappe.db.get_value("Quality Inspection", {
        "reference_type": "Purchase Receipt",
        "reference_name": purchase_receipt,
        "item_code": item_code,
        "docstatus": ["!=", 2]  # Not cancelled
    }, "inspection_type")
    
    return qi or "In Progress"  