# patches/add_payroll_custom_fields.py
import frappe

def execute():
    fields = [
        {
            "dt": "Payroll Entry",
            "fieldname": "custom_payroll_name",
            "label": "Payroll Name",
            "fieldtype": "Data",
            "insert_after": "company",
            "bold": 1,
            "description": "e.g. March Payroll 2026"
        },
        {
            "dt": "Payroll Entry",
            "fieldname": "custom_exchange_rate",
            "label": "Exchange Rate",
            "fieldtype": "Float",
            "default": "1.0",
            "insert_after": "currency",
            "description": "Auto-fetched based on currency"
        },
    ]

    for f in fields:
        if not frappe.db.exists("Custom Field",
            {"dt": f["dt"], "fieldname": f["fieldname"]}):
            frappe.get_doc({"doctype": "Custom Field", **f}).insert()
            print(f"✓ Added: {f['fieldname']}")
        else:
            print(f"— Exists: {f['fieldname']}")

    frappe.db.commit()