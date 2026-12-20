"""Look up existing IT support tickets."""

from utils.data_utils import load_json

def lookup_tickets(employee_id=None, ticket_id=None):
    """
    Find tickets by employee ID or ticket ID.
    At least one search value must be supplied.
    """
    employee_id = employee_id.strip().upper() if isinstance(employee_id, str) else None
    ticket_id = ticket_id.strip().upper() if isinstance(ticket_id, str) else None

    if not employee_id and not ticket_id:
        return {
            "success": False,
            "message": "Please provide an employee ID or ticket ID.",
            "tickets": []
        }

    try:
        employees = load_json("employees.json")
        tickets = load_json("tickets.json")
    except (FileNotFoundError, ValueError) as error:
        return {"success": False, "message": f"Could not read support data: {error}", "tickets": []}

    if employee_id:
        employee_exists = any(
            employee.get("employee_id", "").upper() == employee_id
            for employee in employees
        )
        if not employee_exists:
            return {
                "success": False,
                "message": f"Employee ID {employee_id} was not found.",
                "tickets": []
            }

    matching_tickets = []
    for ticket in tickets:
        employee_match = not employee_id or ticket.get("employee_id", "").upper() == employee_id
        ticket_match = not ticket_id or ticket.get("ticket_id", "").upper() == ticket_id

        if employee_match and ticket_match:
            matching_tickets.append(ticket)

    if not matching_tickets:
        return {
            "success": True,
            "message": "No matching support tickets were found.",
            "tickets": []
        }

    return {
        "success": True,
        "message": f"Found {len(matching_tickets)} support ticket(s).",
        "tickets": matching_tickets
    }
