import frappe
from frappe.utils import cint

PASSING_FIELDS = ("enforce_quiz_passing", "enforce_open_ended_quiz_passing")


def execute() -> None:
	"""Keep both quiz passing switches on where quizzes gate completion: before this
	change every gated quiz, open-ended included, needed a pass. Both switches are new
	in this version, so where completion gating is on they take that old default (on).

	They are turned on unconditionally, not only where their Singles row is missing:
	saving LMS Settings (which storing enforce_quiz_completion does) persists every Check
	field, so an untouched switch is already stored as "0" rather than absent, and a
	missing-row guard would skip exactly the sites this patch exists to fix."""
	if not cint(frappe.db.get_single_value("LMS Settings", "enforce_quiz_completion")):
		return
	for field in PASSING_FIELDS:
		frappe.db.set_single_value("LMS Settings", field, 1)
