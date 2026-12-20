"""Create a new IT support ticket in the local JSON database."""

from datetime import date
from utils.data_utils import load_json, save_json

def create_ticket(employee_id, category, description, priority="Medium"):
    """
    Validate the request, prevent a simple duplicate, and save a new ticket.
    Required fields: employee_id, category and description.
    """
    employee_id = employee_id.strip().upper() if isinstance(employee_id, str) else ""
    category = category.strip().title() if isinstance(category, str) else ""
    description = description.strip() if isinstance(description, str) else ""
    priority = priority.strip().title() if isinstance(priority, str) else "Medium"

    if not employee_id or not category or not description:
        return {
            "success": False,
            "message": "Employee ID, issue category and issue description are required.",
            "ticket": None
        }

    if priority not in ["Low", "Medium", "High"]:
        return {
            "success": False,
            "message": "Priority must be Low, Medium or High.",
            "ticket": None
        }

    try:
        employees = load_json("employees.json")
        tickets = load_json("tickets.json")
    except (FileNotFoundError, ValueError) as error:
        return {"success": False, "message": f"Could not read support data: {error}", "ticket": None}

    employee = next(
        (item for item in employees if item.get("employee_id", "").upper() == employee_id),
        None
    )

    if employee is None:
        return {
            "success": False,
            "message": f"Employee ID {employee_id} was not found. No ticket was created.",
            "ticket": None
        }

    # Avoid creating the same active issue more than once.
    for existing_ticket in tickets:
        same_employee = existing_ticket.get("employee_id", "").upper() == employee_id
        same_category = existing_ticket.get("category", "").lower() == category.lower()
        same_description = existing_ticket.get("description", "").strip().lower() == description.lower()
        active_status = existing_ticket.get("status", "").lower() in ["open", "in progress", "pending"]

        if same_employee and same_category and same_description and active_status:
            return {
                "success": False,
                "message": (
                    "A similar active ticket already exists. "
                    f"Existing ticket ID: {existing_ticket.get('ticket_id')}."
                ),
                "ticket": existing_ticket
            }

    # Generate the next ticket number using the existing INC ticket IDs.
    ticket_numbers = []
    for item in tickets:
        existing_id = item.get("ticket_id", "")
        if existing_id.startswith("INC") and existing_id[3:].isdigit():
            ticket_numbers.append(int(existing_id[3:]))

    next_number = max(ticket_numbers, default=10000) + 1
    new_ticket = {
        "ticket_id": f"INC{next_number}",
        "employee_id": employee_id,
        "category": category,
        "description": description,
        "priority": priority,
        "status": "Open",
        "created_date": date.today().isoformat()
    }

    tickets.append(new_ticket)

    try:
        save_json("tickets.json", tickets)
    except OSError as error:
        return {"success": False, "message": f"Ticket could not be saved: {error}", "ticket": None}

    return {
        "success": True,
        "message": f"Ticket {new_ticket['ticket_id']} was created successfully.",
        "ticket": new_ticket
    }
