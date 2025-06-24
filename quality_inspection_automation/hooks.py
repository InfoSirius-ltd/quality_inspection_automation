app_name = "quality_inspection_automation"
app_title = "Quality Inspection Automation"
app_publisher = "infosirius"
app_description = "Customizations for Quality Inspection"
app_email = "infosirius@erpnext.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "quality_inspection_automation",
# 		"logo": "/assets/quality_inspection_automation/logo.png",
# 		"title": "Quality Inspection Automation",
# 		"route": "/quality_inspection_automation",
# 		"has_permission": "quality_inspection_automation.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/quality_inspection_automation/css/quality_inspection_automation.css"
# app_include_js = "/assets/quality_inspection_automation/js/quality_inspection_automation.js"

# include js, css files in header of web template
# web_include_css = "/assets/quality_inspection_automation/css/quality_inspection_automation.css"
# web_include_js = "/assets/quality_inspection_automation/js/quality_inspection_automation.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "quality_inspection_automation/public/scss/website"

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
# app_include_icons = "quality_inspection_automation/public/icons.svg"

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
# 	"methods": "quality_inspection_automation.utils.jinja_methods",
# 	"filters": "quality_inspection_automation.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "quality_inspection_automation.install.before_install"
# after_install = "quality_inspection_automation.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "quality_inspection_automation.uninstall.before_uninstall"
# after_uninstall = "quality_inspection_automation.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "quality_inspection_automation.utils.before_app_install"
# after_app_install = "quality_inspection_automation.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "quality_inspection_automation.utils.before_app_uninstall"
# after_app_uninstall = "quality_inspection_automation.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "quality_inspection_automation.notifications.get_notification_config"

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

doc_events = {
    "Purchase Receipt": {
        "before_save": "quality_inspection_automation.quality_inspection_automation.overrides.purchase_receipt.before_save",
        "on_submit": "quality_inspection_automation.quality_inspection_automation.overrides.purchase_receipt.on_submit",
        "before_submit": "quality_inspection_automation.quality_inspection_automation.overrides.purchase_receipt.before_submit",
        "after_insert": "quality_inspection_automation.quality_inspection_automation.overrides.purchase_receipt.after_insert"
    },
    "Quality Inspection": {
        "before_save": "quality_inspection_automation.quality_inspection_automation.overrides.quality_inspection.before_save",
        "on_submit": "quality_inspection_automation.quality_inspection_automation.overrides.quality_inspection.on_submit"
    }
}




fixtures = [
    {
        "doctype": "Custom Field",
        "filters": [
            [
                "name", "in", [
                    "Item-quality_inspection_sample_size",
                    "Quality Inspection-accepted_quantity",
                    "Quality Inspection-rejected_quantity",
                    "Quality Inspection-is_from_purchase_receipt",
                    "Purchase Receipt Item-accepted_quantity",
                    "Purchase Receipt Item-rejected_quantity"
                ]
            ]
        ]
    },
    {
        "doctype": "Property Setter",
        "filters": [
            [
                "name", "in", [
                    "Quality Inspection-status-options"
                ]
            ]
        ]
    }
]


after_install = "quality_inspection_automation.setup.install.after_install"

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
# 		"quality_inspection_automation.tasks.all"
# 	],
# 	"daily": [
# 		"quality_inspection_automation.tasks.daily"
# 	],
# 	"hourly": [
# 		"quality_inspection_automation.tasks.hourly"
# 	],
# 	"weekly": [
# 		"quality_inspection_automation.tasks.weekly"
# 	],
# 	"monthly": [
# 		"quality_inspection_automation.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "quality_inspection_automation.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "quality_inspection_automation.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "quality_inspection_automation.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["quality_inspection_automation.utils.before_request"]
# after_request = ["quality_inspection_automation.utils.after_request"]

# Job Events
# ----------
# before_job = ["quality_inspection_automation.utils.before_job"]
# after_job = ["quality_inspection_automation.utils.after_job"]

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
# 	"quality_inspection_automation.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

