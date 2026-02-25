# # api/payroll.py
# import frappe
# import json

# @frappe.whitelist()
# def get_payroll_entries(company, status=None, limit=20):
#     """
#     List payroll entries for the company.
    
#     Test:
#     GET /api/method/izyane_payroll.api.payroll.get_payroll_entries?company=Izyane
#     """
#     filters = {"company": company}
#     if status:
#         filters["status"] = status

#     return frappe.get_all(
#         "Payroll Entry",
#         filters=filters,
#         fields=[
#             "name", "custom_payroll_name", "posting_date",  # ✅ Changed
#             "currency", "custom_exchange_rate",
#             "payroll_frequency", "start_date", "end_date",
#             "status", "payment_account", "cost_center"
#         ],
#         order_by="posting_date desc",
#         limit=int(limit),
#     )


# @frappe.whitelist()
# def get_payroll_entry(name):
#     """
#     Single payroll entry detail.
    
#     Test:
#     GET /api/method/izyane_payroll.api.payroll.get_payroll_entry?name=PAY-00001
#     """
#     doc = frappe.get_doc("Payroll Entry", name)
#     return doc.as_dict()


# @frappe.whitelist()
# def create_payroll_entry(data):
#     """
#     Create payroll entry from React form.
    
#     Test (POST):
#     POST /api/method/izyane_payroll.api.payroll.create_payroll_entry
#     Body: {"data": {...}}
#     """
#     if isinstance(data, str):
#         data = json.loads(data)

#     # Validate required fields
#     required = ["company", "currency", "posting_date",
#                 "payroll_frequency", "payroll_payable_account",
#                 "start_date", "end_date"]
#     for field in required:
#         if not data.get(field):
#             frappe.throw(f"{field.replace('_', ' ').title()} is required")

#     # Check for duplicate
#     existing = frappe.db.exists("Payroll Entry", {
#         "company": data["company"],
#         "start_date": data["start_date"],
#         "end_date": data["end_date"],
#         "docstatus": ["!=", 2],
#     })
#     if existing:
#         frappe.throw(f"Payroll Entry already exists for this period: {existing}")

#     doc = frappe.get_doc({
#         "doctype": "Payroll Entry",
#         "company":                          data.get("company"),
#         "currency":                         data.get("currency"),
#         "posting_date":                     data.get("posting_date"),
#         "payroll_frequency":                data.get("payroll_frequency"),
#         "payroll_payable_account":          data.get("payroll_payable_account"),
#         "start_date":                       data.get("start_date"),
#         "end_date":                         data.get("end_date"),
#         "payment_account":                  data.get("payment_account"),
#         "cost_center":                      data.get("cost_center"),
#         "project":                          data.get("project"),
#         "letter_head":                      data.get("letter_head"),
#         "salary_slip_based_on_timesheet":   data.get("salary_slip_based_on_timesheet", 0),
#         "deduct_tax_for_unsubmitted_proof": data.get("deduct_tax_for_unsubmitted_proof", 0),
#         "custom_payroll_name":              data.get("payroll_name"),  # ✅ Added
#     })

#     doc.insert(ignore_permissions=False)
#     frappe.db.commit()

#     return {
#         "success": True,
#         "name": doc.name,
#         "payroll_name": doc.custom_payroll_name,  # ✅ Changed
#         "status": doc.status,
#     }


# @frappe.whitelist()
# def get_exchange_rate(from_currency, to_currency):
#     """
#     Live exchange rate between two currencies.
    
#     Test:
#     GET /api/method/izyane_payroll.api.payroll.get_exchange_rate?from_currency=ZMW&to_currency=INR
#     """
#     if from_currency == to_currency:
#         return {"rate": 1.0, "from": from_currency, "to": to_currency}

#     rate = frappe.db.get_value(
#         "Currency Exchange",
#         {"from_currency": from_currency, "to_currency": to_currency},
#         "exchange_rate",
#     )

#     return {
#         "rate": rate or 1.0,
#         "from": from_currency,
#         "to": to_currency,
#         "found": bool(rate),
#     }


# @frappe.whitelist()
# def get_salary_structures(company):
#     """
#     Salary structures available for this company.
    
#     Test:
#     GET /api/method/izyane_payroll.api.payroll.get_salary_structures?company=Izyane
#     """
#     return frappe.get_all(
#         "Salary Structure",
#         filters={"company": company, "is_active": "Yes", "docstatus": 1},
#         fields=["name", "currency", "payroll_frequency"],
#     )


# api/payroll.py
import frappe
import json

@frappe.whitelist()
def get_payroll_entries(company, status=None, limit=20):
    """
    List payroll entries for the company.
    
    Test:
    GET /api/method/payroll_rola_izyane.api.payroll.get_payroll_entries?company=Izyane
    """
    filters = {"company": company}
    if status:
        filters["status"] = status

    return frappe.get_all(
        "Payroll Entry",
        filters=filters,
        fields=[
            "name", "custom_payroll_name", "posting_date",
            "currency", "custom_exchange_rate", "exchange_rate",  # Added exchange_rate
            "payroll_frequency", "start_date", "end_date",
            "status", "payment_account", "cost_center"
        ],
        order_by="posting_date desc",
        limit=int(limit),
    )


@frappe.whitelist()
def get_payroll_entry(name):
    """
    Single payroll entry detail.
    
    Test:
    GET /api/method/payroll_rola_izyane.api.payroll.get_payroll_entry?name=HR-PRUN-2026-00001
    """
    doc = frappe.get_doc("Payroll Entry", name)
    return doc.as_dict()


# @frappe.whitelist()
# def create_payroll_entry(data):
#     """
#     Create payroll entry from React form.
    
#     Test (POST):
#     POST /api/method/payroll_rola_izyane.api.payroll.create_payroll_entry
#     Body: {"data": {...}}
#     """
#     if isinstance(data, str):
#         data = json.loads(data)

#     # Validate required fields
#     required = ["company", "currency", "posting_date",
#                 "payroll_frequency", "payroll_payable_account",
#                 "start_date", "end_date"]
#     for field in required:
#         if not data.get(field):
#             frappe.throw(f"{field.replace('_', ' ').title()} is required")

#     # Check for duplicate
#     existing = frappe.db.exists("Payroll Entry", {
#         "company": data["company"],
#         "start_date": data["start_date"],
#         "end_date": data["end_date"],
#         "docstatus": ["!=", 2],
#     })
#     if existing:
#         frappe.throw(f"Payroll Entry already exists for this period: {existing}")

#     # ✅ Calculate exchange_rate (mandatory field)
#     company_currency = frappe.get_cached_value("Company", data["company"], "default_currency")
    
#     if data["currency"] == company_currency:
#         exchange_rate = 1.0
#     else:
#         exchange_rate = frappe.db.get_value(
#             "Currency Exchange",
#             {"from_currency": data["currency"], "to_currency": company_currency},
#             "exchange_rate"
#         ) or 1.0

#     doc = frappe.get_doc({
#         "doctype": "Payroll Entry",
#         "company":                          data.get("company"),
#         "currency":                         data.get("currency"),
#         "exchange_rate":                    exchange_rate,  # ✅ ADDED - Mandatory field
#         "posting_date":                     data.get("posting_date"),
#         "payroll_frequency":                data.get("payroll_frequency"),
#         "payroll_payable_account":          data.get("payroll_payable_account"),
#         "start_date":                       data.get("start_date"),
#         "end_date":                         data.get("end_date"),
#         "payment_account":                  data.get("payment_account"),
#         "cost_center":                      data.get("cost_center"),
#         "project":                          data.get("project"),
#         "letter_head":                      data.get("letter_head"),
#         "salary_slip_based_on_timesheet":   data.get("salary_slip_based_on_timesheet", 0),
#         "deduct_tax_for_unsubmitted_proof": data.get("deduct_tax_for_unsubmitted_proof", 0),
#         "custom_payroll_name":              data.get("payroll_name"),
#     })

#     doc.insert(ignore_permissions=False)
#     frappe.db.commit()

#     return {
#         "success": True,
#         "name": doc.name,
#         "payroll_name": doc.custom_payroll_name,
#         "status": doc.status,
#         "exchange_rate": exchange_rate,  # Return it for reference
#     }


# api/payroll.py - Update the create_payroll_entry function

@frappe.whitelist()
def create_payroll_entry(data):
    """
    Create payroll entry from React form with employee filters.
    """
    if isinstance(data, str):
        data = json.loads(data)

    # Validate required fields
    required = ["company", "currency", "posting_date",
                "payroll_frequency", "payroll_payable_account",
                "start_date", "end_date"]
    for field in required:
        if not data.get(field):
            frappe.throw(f"{field.replace('_', ' ').title()} is required")

    # Check for duplicate
    existing = frappe.db.exists("Payroll Entry", {
        "company": data["company"],
        "start_date": data["start_date"],
        "end_date": data["end_date"],
        "docstatus": ["!=", 2],
    })
    if existing:
        frappe.throw(f"Payroll Entry already exists for this period: {existing}")

    # Calculate exchange_rate
    company_currency = frappe.get_cached_value("Company", data["company"], "default_currency")
    
    if data["currency"] == company_currency:
        exchange_rate = 1.0
    else:
        exchange_rate = frappe.db.get_value(
            "Currency Exchange",
            {"from_currency": data["currency"], "to_currency": company_currency},
            "exchange_rate"
        ) or 1.0

    doc = frappe.get_doc({
        "doctype": "Payroll Entry",
        "company":                          data.get("company"),
        "currency":                         data.get("currency"),
        "exchange_rate":                    exchange_rate,
        "posting_date":                     data.get("posting_date"),
        "payroll_frequency":                data.get("payroll_frequency"),
        "payroll_payable_account":          data.get("payroll_payable_account"),
        "start_date":                       data.get("start_date"),
        "end_date":                         data.get("end_date"),
        "payment_account":                  data.get("payment_account"),
        "cost_center":                      data.get("cost_center"),
        "project":                          data.get("project"),
        "letter_head":                      data.get("letter_head"),
        
        # ✅ EMPLOYEE FILTERS - These determine which employees are included
        "branch":                           data.get("branch"),
        "department":                       data.get("department"),
        "designation":                      data.get("designation"),
        "grade":                            data.get("grade"),
        
        "salary_slip_based_on_timesheet":   data.get("salary_slip_based_on_timesheet", 0),
        "deduct_tax_for_unsubmitted_proof": data.get("deduct_tax_for_unsubmitted_proof", 0),
        "custom_payroll_name":              data.get("payroll_name"),
    })

    doc.insert(ignore_permissions=False)
    frappe.db.commit()

    # ✅ Count matched employees
    employee_count = get_matched_employee_count(
        data.get("company"),
        data.get("branch"),
        data.get("department"),
        data.get("designation"),
        data.get("grade")
    )

    return {
        "success": True,
        "name": doc.name,
        "payroll_name": doc.custom_payroll_name,
        "status": doc.status,
        "exchange_rate": exchange_rate,
        "employee_count": employee_count,  # How many employees matched
    }


def get_matched_employee_count(company, branch=None, department=None, designation=None, grade=None):
    """Helper function to count matched employees"""
    filters = {"company": company, "status": "Active"}
    if branch:      filters["branch"] = branch
    if department:  filters["department"] = department
    if designation: filters["designation"] = designation
    if grade:       filters["grade"] = grade
    
    return frappe.db.count("Employee", filters)

@frappe.whitelist()
def get_exchange_rate(from_currency, to_currency):
    """
    Live exchange rate between two currencies.
    
    Test:
    GET /api/method/payroll_rola_izyane.api.payroll.get_exchange_rate?from_currency=ZMW&to_currency=INR
    """
    if from_currency == to_currency:
        return {"rate": 1.0, "from": from_currency, "to": to_currency}

    rate = frappe.db.get_value(
        "Currency Exchange",
        {"from_currency": from_currency, "to_currency": to_currency},
        "exchange_rate",
    )

    return {
        "rate": rate or 1.0,
        "from": from_currency,
        "to": to_currency,
        "found": bool(rate),
    }


@frappe.whitelist()
def get_salary_structures(company):
    """
    Salary structures available for this company.
    
    Test:
    GET /api/method/payroll_rola_izyane.api.payroll.get_salary_structures?company=Izyane
    """
    return frappe.get_all(
        "Salary Structure",
        filters={"company": company, "is_active": "Yes", "docstatus": 1},
        fields=["name", "currency", "payroll_frequency"],
    )