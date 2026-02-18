app_name = "payroll_rola_izyane"
app_title = "Payroll Rolaface Izyane"
app_publisher = "Rolaface Izyane"
app_description = "Generic Payroll System"
app_email = "sudeep.panchpuri@rolaface.com"
app_license = "mit"


# Override Payroll Entry naming
doc_events = {
    "Payroll Entry": {
        "before_insert": "payroll_rola_izyane.overrides.payroll_entry.before_insert",
        "before_submit": "payroll_rola_izyane.overrides.payroll_entry.before_submit",
    }
}


# hooks.py
fixtures = [
    {
        "dt": "Custom Field",
        "filters": [
            ["dt", "in", ["Payroll Entry"]]
        ]
    }
]

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "payroll_rola_izyane",
# 		"logo": "/assets/payroll_rola_izyane/logo.png",
# 		"title": "Payroll Rolaface Izyane",
# 		"route": "/payroll_rola_izyane",
# 		"has_permission": "payroll_rola_izyane.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/payroll_rola_izyane/css/payroll_rola_izyane.css"
# app_include_js = "/assets/payroll_rola_izyane/js/payroll_rola_izyane.js"

# include js, css files in header of web template
# web_include_css = "/assets/payroll_rola_izyane/css/payroll_rola_izyane.css"
# web_include_js = "/assets/payroll_rola_izyane/js/payroll_rola_izyane.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "payroll_rola_izyane/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "payroll_rola_izyane/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "payroll_rola_izyane.utils.jinja_methods",
# 	"filters": "payroll_rola_izyane.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "payroll_rola_izyane.install.before_install"
# after_install = "payroll_rola_izyane.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "payroll_rola_izyane.uninstall.before_uninstall"
# after_uninstall = "payroll_rola_izyane.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "payroll_rola_izyane.utils.before_app_install"
# after_app_install = "payroll_rola_izyane.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "payroll_rola_izyane.utils.before_app_uninstall"
# after_app_uninstall = "payroll_rola_izyane.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "payroll_rola_izyane.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"payroll_rola_izyane.tasks.all"
# 	],
# 	"daily": [
# 		"payroll_rola_izyane.tasks.daily"
# 	],
# 	"hourly": [
# 		"payroll_rola_izyane.tasks.hourly"
# 	],
# 	"weekly": [
# 		"payroll_rola_izyane.tasks.weekly"
# 	],
# 	"monthly": [
# 		"payroll_rola_izyane.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "payroll_rola_izyane.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "payroll_rola_izyane.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "payroll_rola_izyane.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["payroll_rola_izyane.utils.before_request"]
# after_request = ["payroll_rola_izyane.utils.after_request"]

# Job Events
# ----------
# before_job = ["payroll_rola_izyane.utils.before_job"]
# after_job = ["payroll_rola_izyane.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"payroll_rola_izyane.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

