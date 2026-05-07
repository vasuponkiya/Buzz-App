# Copyright (c) 2026, vasu and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class TalkProposal(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from buzz.events.doctype.proposal_speakers.proposal_speakers import ProposalSpeakers
		from frappe.types import DF

		description: DF.TextEditor | None
		event: DF.Link
		speakers: DF.Table[ProposalSpeakers]
		status: DF.Literal["Review Pending", "Shortlisted", "Approved", "Rejected"]
		submmited_by: DF.Link
		title: DF.Data
	# end: auto-generated types
	pass
