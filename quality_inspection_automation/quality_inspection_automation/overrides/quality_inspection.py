import frappe
from frappe import _
from frappe.utils import flt
from quality_inspection_automation.quality_inspection_automation.utils.quality_inspection_helper import (
    get_quality_inspection_settings,
    update_purchase_receipt_quantities,
    auto_submit_purchase_receipt
)

# def validate(doc, method):
#     """Validate Quality Inspection"""
#     if doc.is_from_purchase_receipt:
#         settings = get_quality_inspection_settings()
#         if settings.allow_partial_acceptance:
#             validate_quantities(doc)

def before_save(doc, method):
    """Before saving Quality Inspection"""
    if doc.is_from_purchase_receipt:
        calculate_status_based_on_quantities(doc)

def on_submit(doc, method):
    """After submitting Quality Inspection"""
    if doc.is_from_purchase_receipt and doc.reference_type == "Purchase Receipt":
        # Update Purchase Receipt quantities
        update_purchase_receipt_quantities(doc)
        
        # Auto-submit Purchase Receipt if enabled and all QIs are complete
        settings = get_quality_inspection_settings()
        if settings.allow_automatic_submission:
            auto_submit_purchase_receipt(doc.reference_name)

def validate_quantities(doc):
    """Validate accepted and rejected quantities"""
    total_qty = flt(doc.accepted_quantity, 3) + flt(doc.rejected_quantity, 3)
    sample_size = flt(doc.sample_size, 3)
    
    if total_qty > sample_size:
        frappe.throw(_("Total of Accepted Quantity ({0}) and Rejected Quantity ({1}) cannot exceed Sample Size ({2})").format(
            doc.accepted_quantity, doc.rejected_quantity, doc.sample_size))

def calculate_status_based_on_quantities(doc):
    """Calculate status based on accepted and rejected quantities"""
    if not doc.is_from_purchase_receipt:
        return
    
    accepted_qty = flt(doc.accepted_quantity, 3)
    rejected_qty = flt(doc.rejected_quantity, 3)
    sample_size = flt(doc.sample_size, 3)
    
    if accepted_qty == sample_size and rejected_qty == 0:
        doc.status = "Accepted"
    elif rejected_qty == sample_size and accepted_qty == 0:
        doc.status = "Rejected"
    elif accepted_qty + rejected_qty == sample_size and accepted_qty > 0 and rejected_qty > 0:
        doc.status = "Partially Accepted"