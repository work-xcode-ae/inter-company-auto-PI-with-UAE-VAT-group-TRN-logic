import frappe


def handle_inter_company_invoice(doc, method):
	"""
	Single entry point for Sales Invoice on_submit and on_cancel.
	  docstatus 1 = Submitted -> create Purchase Invoice
	  docstatus 2 = Cancelled -> cancel/delete Purchase Invoice
	"""
	if doc.docstatus == 1:
		_create_inter_company_pi(doc)
	elif doc.docstatus == 2:
		_cancel_inter_company_pi(doc)


def _create_inter_company_pi(doc):

	# 1. Is this customer part of our group?
	target_company = frappe.db.get_value(
		"Customer", doc.customer, "represents_company"
	)

	if not target_company:
		return

	# 2. TRN check -> determines VAT rate
	company_trn  = frappe.db.get_value("Company",  doc.company,  "tax_id")
	customer_trn = frappe.db.get_value("Customer", doc.customer, "tax_id")

	same_trn = bool(
		company_trn
		and customer_trn
		and company_trn == customer_trn
	)

	# 3. Find the matching Supplier in the buying company
	supplier = frappe.db.get_value(
		"Supplier",
		{"represents_company": doc.company},
		"name"
	)

	if not supplier:
		frappe.msgprint(
			f"Skipping Auto-PI: No Supplier found representing {doc.company} in {target_company}",
			title="Inter-Company Automation"
		)
		return

	# 4. Build the Purchase Invoice
	pi = frappe.new_doc("Purchase Invoice")
	pi.company      = target_company
	pi.supplier     = supplier
	pi.set_posting_time = 1
	pi.posting_date = doc.posting_date
	pi.due_date     = doc.due_date
	pi.update_stock = 0

	# 5. Copy line items
	for item in doc.items:
		pi.append("items", {
			"item_code" : item.item_code,
			"qty"       : item.qty,
			"uom"       : item.uom,
			"rate"      : item.rate,
			"warehouse" : None
		})

	# 6. Tax mapping based on TRN match
	if same_trn:
		tax_template = frappe.db.get_value(
			"Purchase Taxes and Charges Template",
			{"company": target_company, "title": "Zero VAT - UAE Group"},
			"name"
		)
		vat_label = "Zero VAT (Same TRN Group)"
	else:
		tax_template = None

		# Level 1: Match by SI tax template title (normal flow)
		if doc.taxes_and_charges:
			sales_tax_title = frappe.db.get_value(
				"Sales Taxes and Charges Template",
				doc.taxes_and_charges,
				"title"
			)
			if sales_tax_title:
				tax_template = frappe.db.get_value(
					"Purchase Taxes and Charges Template",
					{"title": sales_tax_title, "company": target_company},
					"name"
				)

		# Level 2: Use default purchase tax template for target company
		if not tax_template:
			tax_template = frappe.db.get_value(
				"Purchase Taxes and Charges Template",
				{"company": target_company, "is_default": 1},
				"name"
			)

		# Level 3: Find any 5% VAT template for target company
		if not tax_template:
			tax_template = frappe.db.get_value(
				"Purchase Taxes and Charges Template",
				{"company": target_company, "title": ["like", "%5%"]},
				"name"
			)

		vat_label = "5% VAT (Different TRN)"

	if tax_template:
		pi.taxes_and_charges = tax_template
		# Fetch and copy tax rows from the template into the PI
		template_doc = frappe.get_doc("Purchase Taxes and Charges Template", tax_template)
		for tax in template_doc.taxes:
			pi.append("taxes", {
				"charge_type"         : tax.charge_type,
				"account_head"        : tax.account_head,
				"description"         : tax.description,
				"rate"                : tax.rate,
				"cost_center"         : tax.cost_center,
				"included_in_print_rate": tax.included_in_print_rate
			})
	else:
		frappe.log_error(
			message=f"SI: {doc.name} | Target: {target_company} | same_trn: {same_trn} | taxes: {doc.taxes_and_charges}",
			title="Inter-Company PI - Tax Template Not Found"
		)

	# 7. Store reference for cancellation
	# Copy invoice-level (additional) discount from the Sales Invoice
	if doc.apply_discount_on:
		pi.apply_discount_on = doc.apply_discount_on
	if doc.additional_discount_percentage:
		pi.additional_discount_percentage = doc.additional_discount_percentage
	elif doc.discount_amount:
		pi.discount_amount = doc.discount_amount

	# Safety: due date must not be before posting date
	if pi.due_date and pi.posting_date and str(pi.due_date) < str(pi.posting_date):
		pi.due_date = pi.posting_date

	pi.inter_company_invoice_reference = doc.name

	# 8. Insert and submit
	pi.flags.ignore_permissions = True
	pi.insert()
	pi.submit()

	frappe.msgprint(
		f"Auto Purchase Invoice {pi.name} created for {target_company} - {vat_label}",
		title="Inter-Company Automation"
	)


def _cancel_inter_company_pi(doc):

	# 1. Find linked PI (exclude already-cancelled)
	purchase_invoice = frappe.db.get_value(
		"Purchase Invoice",
		{
			"inter_company_invoice_reference": doc.name,
			"docstatus": ["!=", 2]
		},
		"name"
	)

	if not purchase_invoice:
		return

	pi_doc = frappe.get_doc("Purchase Invoice", purchase_invoice)
	pi_doc.flags.ignore_permissions = True

	if pi_doc.docstatus == 1:
		pi_doc.cancel()
		frappe.msgprint(
			f"Linked Purchase Invoice {purchase_invoice} has been automatically cancelled.",
			title="Inter-Company Automation"
		)

	elif pi_doc.docstatus == 0:
		frappe.delete_doc("Purchase Invoice", purchase_invoice, ignore_permissions=True)
		frappe.msgprint(
			f"Linked Draft Purchase Invoice {purchase_invoice} has been deleted.",
			title="Inter-Company Automation"
		)
