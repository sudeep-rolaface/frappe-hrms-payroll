# overrides/payroll_entry.py or a simple patch

# overrides/payroll_entry.py
import frappe
from frappe.utils import nowdate

def before_insert(doc, method):
    """Auto-generate payroll name and exchange rate"""
    _set_payroll_name(doc)
    _set_exchange_rate(doc)

def before_submit(doc, method):
    """Validate required fields before submitting"""
    if not doc.payment_account:
        frappe.throw("Payment Account is required before submitting.")
    if not doc.currency:
        frappe.throw("Currency is required.")

def _set_payroll_name(doc):
    """Auto-generate friendly name if not provided"""
    if doc.custom_payroll_name:
        return  # User already filled it
    
    date = doc.start_date or nowdate()
    year = str(date)[:4]
    month = str(date)[5:7]
    frequency = doc.payroll_frequency or "Payroll"
    
    doc.custom_payroll_name = f"{doc.company} - {frequency} {year}/{month}"
    # Example: "Izyane - Monthly 2026/01"

def _set_exchange_rate(doc):
    """Auto-fetch exchange rate from Currency Exchange"""
    company_currency = frappe.get_cached_value("Company", doc.company, "default_currency")
    
    if doc.currency == company_currency:
        doc.custom_exchange_rate = 1.0
        return
    
    rate = frappe.db.get_value(
        "Currency Exchange",
        {"from_currency": doc.currency, "to_currency": company_currency},
        "exchange_rate"
    )
    doc.custom_exchange_rate = rate or 1.0