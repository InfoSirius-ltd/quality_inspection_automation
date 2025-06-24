import frappe

def after_install():
    """Execute after app installation"""
    create_custom_fields()
    print("Quality Inspection Automation installed successfully!")

def create_custom_fields():
    """Create custom fields for Quality Inspection automation"""
    
    custom_fields = [
        # Item Master Fields
        {
            "doctype": "Item",
            "fieldname": "quality_inspection_sample_size",
            "label": "Quality Inspection Sample Size",
            "fieldtype": "Select",
            "options": "Full Received Qty\nCustom Selection",
            "insert_after": "inspection_required_before_purchase"
        },
        
        # Quality Inspection Fields
        {
            "doctype": "Quality Inspection",
            "fieldname": "accepted_quantity",
            "label": "Accepted Quantity",
            "fieldtype": "Float",
            "precision": 3,
            "depends_on": "eval:doc.is_from_purchase_receipt==1",
            "insert_after": "sample_size"
        },
        {
            "doctype": "Quality Inspection",
            "fieldname": "rejected_quantity",
            "label": "Rejected Quantity",
            "fieldtype": "Float",
            "precision": 3,
            "depends_on": "eval:doc.is_from_purchase_receipt==1",
            "insert_after": "accepted_quantity"
        },
        {
            "doctype": "Quality Inspection",
            "fieldname": "is_from_purchase_receipt",
            "label": "Is From Purchase Receipt",
            "fieldtype": "Check",
            "hidden": 1,
            "insert_after": "reference_name"
        },
        
        # Purchase Receipt Item Fields
        {
            "doctype": "Purchase Receipt Item",
            "fieldname": "accepted_quantity",
            "label": "Accepted Quantity",
            "fieldtype": "Float",
            "precision": 3,
            "read_only": 1,
            "insert_after": "qty"
        },
        {
            "doctype": "Purchase Receipt Item",
            "fieldname": "rejected_quantity",
            "label": "Rejected Quantity",
            "fieldtype": "Float",
            "precision": 3,
            "read_only": 1,
            "insert_after": "accepted_quantity"
        }
    ]
    
    for field in custom_fields:
        if not frappe.db.exists("Custom Field", f"{field['doctype']}-{field['fieldname']}"):
            custom_field = frappe.get_doc({
                "doctype": "Custom Field",
                "dt": field["doctype"],
                "fieldname": field["fieldname"],
                "label": field["label"],
                "fieldtype": field["fieldtype"],
                "options": field.get("options"),
                "precision": field.get("precision"),
                "depends_on": field.get("depends_on"),
                "hidden": field.get("hidden", 0),
                "read_only": field.get("read_only", 0),
                "insert_after": field["insert_after"]
            })
            custom_field.insert()
    
    # Update Quality Inspection status options
    if not frappe.db.exists("Property Setter", "Quality Inspection-status-options"):
        property_setter = frappe.get_doc({
            "doctype": "Property Setter",
            "doctype_or_field": "DocField",
            "doc_type": "Quality Inspection",
            "field_name": "status",
            "property": "options",
            "value": "Accepted\nRejected\nPartially Accepted",
            "property_type": "Text"
        })
        property_setter.insert()
    if not frappe.db.exists("Property Setter", "Purchase Receipt-status-options"):
        property_setter = frappe.get_doc({
            "doctype": "Property Setter",
            "doctype_or_field": "DocField",
            "doc_type": "Purchase Receipt",
            "field_name": "status",
            "property": "options",
            "value": "Draft\nPartly Billed\nTo Bill\nCompleted\nReturn Issued\nCancelled\nClosed\nUnder Inspection",
            "property_type": "Text"
        })
        property_setter.insert()
    if not frappe.db.exists("Property Setter", "Purchase Receipt-status-options"):
        property_setter = frappe.get_doc({
            "doctype": "Property Setter",
            "doctype_or_field": "DocField",
            "doc_type": "Purchase Receipt",
            "field_name": "status",
            "property": "options",
            "value": "Draft\nPartly Billed\nTo Bill\nCompleted\nReturn Issued\nCancelled\nClosed\nUnder Inspection",
            "property_type": "Text"
        })
        property_setter.insert()
    if not frappe.db.exists("Property Setter", {
    "doc_type": "Purchase Receipt Item",
    "field_name": "qty",
    "property": "label"
    }):
        property_setter = frappe.get_doc({
            "doctype": "Property Setter",
            "doctype_or_field": "DocField",
            "doc_type": "Purchase Receipt Item",
            "field_name": "qty",
            "property": "label",
            "value": "Quantity",
            "property_type": "Data"
        })
        property_setter.insert()
    
    frappe.db.commit()
    print("Custom fields created successfully!")

if __name__ == "__main__":
    create_custom_fields()