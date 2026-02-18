# api/config.py
import frappe

@frappe.whitelist()
def get_site_config():
    """
    Returns site-level config.
    React calls this on app load to know which site it's on.
    
    Test:
    GET /api/method/izyane_payroll.api.config.get_site_config
    """
    company = frappe.defaults.get_defaults().get("company")
    currency = frappe.get_cached_value("Company", company, "default_currency") if company else None

    return {
        "site": frappe.local.site,
        "company": company,
        "currency": currency,
        "user": frappe.session.user,
    }


@frappe.whitelist()
def get_companies():
    """
    All active companies on this site.
    
    Test:
    GET /api/method/izyane_payroll.api.config.get_companies
    """
    return frappe.get_all(
        "Company",
        fields=["custom_company_id","name", "default_currency", "country", "abbr"],
    )


@frappe.whitelist()
def get_company_defaults(company):
    """
    Currency, accounts, letter heads for a company.
    React loads this when company is selected.
    
    Test:
    GET /api/method/izyane_payroll.api.config.get_company_defaults?company=Izyane
    """
    if not company:
        frappe.throw("Company is required")

    doc = frappe.get_cached_doc("Company", company)

    # Payroll payable accounts for this company
    payroll_accounts = frappe.get_all(
        "Account",
        filters={
            "company": company,
            "account_type": "Payable",
            "is_group": 0,
            "disabled": 0,
        },
        fields=["name", "account_currency"],
    )

    # Payment accounts (bank + cash)
    payment_accounts = frappe.get_all(
        "Account",
        filters={
            "company": company,
            "account_type": ["in", ["Bank", "Cash"]],
            "is_group": 0,
            "disabled": 0,
        },
        fields=["name", "account_currency"],
    )

    # Cost centers
    cost_centers = frappe.get_all(
        "Cost Center",
        filters={"company": company, "is_group": 0, "disabled": 0},
        fields=["name"],
    )

    # Letter heads
    letter_heads = frappe.get_all("Letter Head", 
        filters={"disabled": 0}, fields=["name"])

    return {
        "company": company,
        "currency": doc.default_currency,
        "country": doc.country,
        "payroll_accounts": payroll_accounts,
        "payment_accounts": payment_accounts,
        "cost_centers": cost_centers,
        "letter_heads": letter_heads,
    }