import frappe
from frappe import _
from frappe.utils import flt, now

def get_quality_inspection_settings():
    """Get Quality Inspection Settings"""
    settings = frappe.get_single("Quality Inspection Settings")
    return settings

def create_quality_inspection_for_item(purchase_receipt_doc, item):
    """Create Quality Inspection for Purchase Receipt Item"""
    
    # Get item master to check sample size setting
    item_doc = frappe.get_doc("Item", item.item_code)
    qi_check = item_doc.get("inspection_required_before_purchase")
    if qi_check != 1:
        return
    sample_size_setting = item_doc.get("quality_inspection_sample_size")
    
    # Determine sample size
    sample_size = 0
    if sample_size_setting == "Full Received Qty":
        sample_size = item.qty
    
    # Create Quality Inspection
    qi_doc = frappe.get_doc({
        "doctype": "Quality Inspection",
        "inspection_type": "Incoming",
        "reference_type": "Purchase Receipt",
        "reference_name": purchase_receipt_doc.name,
        "item_code": item.item_code,
        "sample_size": sample_size,
        "is_from_purchase_receipt": 1,
        "item_serial_no": item.get("serial_no"),
        "batch_no": item.get("batch_no"),
        "inspected_by": frappe.session.user
    })
    
    # Get quality inspection template if exists
    template = frappe.db.get_value("Item", item.item_code, "quality_inspection_template")
    if template:
        qi_doc.quality_inspection_template = template
        # You might want to copy parameters from template here
    
    qi_doc.insert()
    frappe.db.commit()
    
    return qi_doc

def update_purchase_receipt_quantities(qi_doc):
    """Update Purchase Receipt item quantities based on Quality Inspection"""
    if qi_doc.reference_type != "Purchase Receipt":
        return
    
    # Find the specific item in Purchase Receipt
    purchase_receipt = frappe.get_doc("Purchase Receipt", qi_doc.reference_name)
    
    for item in purchase_receipt.items:
        if item.item_code == qi_doc.item_code:
            # Update quantities based on QI status
            if qi_doc.status == "Accepted":
                item.accepted_quantity = qi_doc.sample_size
                item.rejected_quantity = 0
            elif qi_doc.status == "Rejected":
                item.accepted_quantity = 0
                item.rejected_quantity = qi_doc.sample_size
            elif qi_doc.status == "Partially Accepted":
                item.accepted_quantity = qi_doc.accepted_quantity
                item.rejected_quantity = qi_doc.rejected_quantity
            
            break
    
    purchase_receipt.save()
    frappe.db.commit()

def auto_submit_purchase_receipt(purchase_receipt_name):
    """Auto-submit Purchase Receipt if all Quality Inspections are complete"""
    # Check if all QIs for this PR are submitted
    pending_qis = frappe.db.count("Quality Inspection", {
        "reference_type": "Purchase Receipt",
        "reference_name": purchase_receipt_name,
        "docstatus": 0
    })
    
    if pending_qis == 0:
        purchase_receipt = frappe.get_doc("Purchase Receipt", purchase_receipt_name)
        if purchase_receipt.docstatus == 0:
            purchase_receipt.submit()
            frappe.db.commit()

def create_purchase_return(purchase_receipt_doc, rejected_items):
    """Create Purchase Return for rejected quantities"""
    # Check if return already exists
    existing_return = frappe.db.get_value("Purchase Receipt", {
        "return_against": purchase_receipt_doc.name,
        "is_return": 1,
        "docstatus": ["!=", 2]
    })
    
    if existing_return:
        # Add items to existing return
        return_doc = frappe.get_doc("Purchase Receipt", existing_return)
    else:
        # Create new return
        return_doc = frappe.get_doc({
            "doctype": "Purchase Receipt",
            "supplier": purchase_receipt_doc.supplier,
            "is_return": 1,
            "return_against": purchase_receipt_doc.name,
            "posting_date": now(),
            "items": []
        })
    
    # Add rejected items
    for item in rejected_items:
        return_item = {
            "item_code": item.item_code,
            "qty": -abs(flt(item.rejected_quantity)),  # Negative for return
            "rate": item.rate,
            "warehouse": item.warehouse,
            "purchase_receipt_item": item.name
        }
        return_doc.append("items", return_item)
    
    if not existing_return:
        return_doc.insert()
    else:
        return_doc.save()
    
    return return_doc