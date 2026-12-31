# Copyright (c) 2026, Acube Innovation and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class MembershipType(Document):

    def validate(self):
        if self.membership_fee is not None and self.membership_fee < 0:
            frappe.throw("Membership Fee cannot be negative.")

        if not self.duration_months or self.duration_months <= 0:
            frappe.throw("Duration must be at least 1 month.")

        if not self.membership_type_name or not self.membership_type_name.strip():
            frappe.throw("Membership Type Name is required.")
