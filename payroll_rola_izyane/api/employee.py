# api/employee.py
import frappe

@frappe.whitelist()
def get_employees(company, branch=None, department=None, designation=None, grade=None):
    """
    Filtered employee list for payroll entry tab 2.
    
    Test:
    GET /api/method/izyane_payroll.api.employee.get_employees?company=Izyane
    GET /api/method/izyane_payroll.api.employee.get_employees?company=Izyane&department=Engineering
    """
    filters = {"company": company, "status": "Active"}
    if branch:      filters["branch"] = branch
    if department:  filters["department"] = department
    if designation: filters["designation"] = designation
    if grade:       filters["grade"] = grade

    employees = frappe.get_all(
        "Employee",
        filters=filters,
        fields=[
            "name", "employee_name", "department",
            "designation", "branch", "grade"
            # "custom_payroll_currency"
        ]
    )
    return {"employees": employees, "count": len(employees)}


@frappe.whitelist()
def get_filter_options(company):
    """
    Returns unique branches, departments, designations, grades
    for the filter dropdowns in Employees tab.
    
    Test:
    GET /api/method/izyane_payroll.api.employee.get_filter_options?company=Izyane
    """
    def distinct(doctype, field, company_field="company"):
        return [
            r[field] for r in frappe.get_all(
                doctype,
                filters={company_field: company, field: ["!=", ""]},
                fields=[field],
                group_by=field,
            ) if r[field]
        ]

    return {
        "branches":      distinct("Employee", "branch"),
        "departments":   distinct("Employee", "department"),
        "designations":  distinct("Employee", "designation"),
        "grades":        distinct("Employee", "grade"),
    }