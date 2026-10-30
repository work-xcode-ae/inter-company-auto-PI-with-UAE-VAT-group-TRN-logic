app_name = "xcode_interco"
app_title = "Xcode Intercompany Automation"
app_publisher = "Xcode Technology LLC"
app_description = "Automated inter-company Sales and Purchase Invoice creation with UAE VAT group support"
app_email = "info@xcode.ae"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "xcode_interco",
# 		"logo": "/assets/xcode_interco/logo.png",
# 		"title": "Xcode Intercompany Automation",
# 		"route": "/xcode_interco",
# 		"has_permission": "xcode_interco.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/xcode_interco/css/xcode_interco.css"
# app_include_js = "/assets/xcode_interco/js/xcode_interco.js"

# include js, css files in header of web template
# web_include_css = "/assets/xcode_interco/css/xcode_interco.css"
# web_include_js = "/assets/xcode_interco/js/xcode_interco.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "xcode_interco/public/scss/website"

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
# app_include_icons = "xcode_interco/public/icons.svg"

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

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "xcode_interco.utils.jinja_methods",
# 	"filters": "xcode_interco.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "xcode_interco.install.before_install"
# after_install = "xcode_interco.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "xcode_interco.uninstall.before_uninstall"
# after_uninstall = "xcode_interco.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "xcode_interco.utils.before_app_install"
# after_app_install = "xcode_interco.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "xcode_interco.utils.before_app_uninstall"
# after_app_uninstall = "xcode_interco.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "xcode_interco.notifications.get_notification_config"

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

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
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
# 		"xcode_interco.tasks.all"
# 	],
# 	"daily": [
# 		"xcode_interco.tasks.daily"
# 	],
# 	"hourly": [
# 		"xcode_interco.tasks.hourly"
# 	],
# 	"weekly": [
# 		"xcode_interco.tasks.weekly"
# 	],
# 	"monthly": [
# 		"xcode_interco.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "xcode_interco.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "xcode_interco.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "xcode_interco.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["xcode_interco.utils.before_request"]
# after_request = ["xcode_interco.utils.after_request"]

# Job Events
# ----------
# before_job = ["xcode_interco.utils.before_job"]
# after_job = ["xcode_interco.utils.after_job"]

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
# 	"xcode_interco.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }


# Document Events
# ---------------
doc_events = {
	"Sales Invoice": {
		"on_submit": "xcode_interco.utils.inter_company.handle_inter_company_invoice",
		"on_cancel": "xcode_interco.utils.inter_company.handle_inter_company_invoice",
	}
}
