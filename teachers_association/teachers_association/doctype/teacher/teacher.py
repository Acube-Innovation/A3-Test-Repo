# Copyright (c) 2026, Acube Innovation and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document
from frappe.model.naming import make_autoname


class Teacher(Document):

    def before_insert(self):
        if not self.membership_number:
            self.membership_number = make_autoname("TAM-.#####")
