"""Offline tests for the three local IT support tools.

These tests do not call OpenAI. They use temporary copies of the JSON data
so the project's sample data is not permanently changed.
"""

import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.knowledge_search import search_knowledge
from tools.ticket_lookup import lookup_tickets
from tools.ticket_creation import create_ticket


PROJECT_DATA = Path(__file__).resolve().parents[1] / "data"


class ITSupportToolTests(unittest.TestCase):

    def test_knowledge_search_finds_vpn_article(self):
        result = search_knowledge("reset my VPN password")
        self.assertTrue(result["success"])
        self.assertGreaterEqual(len(result["results"]), 1)
        self.assertEqual(result["results"][0]["article_id"], "KB001")

    def test_knowledge_search_handles_blank_query(self):
        result = search_knowledge("   ")
        self.assertFalse(result["success"])
        self.assertEqual(result["results"], [])

    def test_ticket_lookup_finds_employee_ticket(self):
        result = lookup_tickets(employee_id="EMP1001")
        self.assertTrue(result["success"])
        self.assertGreaterEqual(len(result["tickets"]), 1)
        self.assertEqual(result["tickets"][0]["ticket_id"], "INC10001")

    def test_ticket_lookup_rejects_unknown_employee(self):
        result = lookup_tickets(employee_id="EMP9999")
        self.assertFalse(result["success"])
        self.assertEqual(result["tickets"], [])

    def test_ticket_creation_requires_fields(self):
        result = create_ticket(
            employee_id="EMP1001",
            category="",
            description="Laptop not working"
        )
        self.assertFalse(result["success"])
        self.assertIsNone(result["ticket"])

    def test_ticket_creation_rejects_unknown_employee(self):
        result = create_ticket(
            employee_id="EMP9999",
            category="Printer",
            description="Printer is offline"
        )
        self.assertFalse(result["success"])
        self.assertIsNone(result["ticket"])

    def test_ticket_creation_detects_active_duplicate(self):
        result = create_ticket(
            employee_id="EMP1001",
            category="Laptop",
            description="Laptop battery is draining quickly.",
            priority="Medium"
        )
        self.assertFalse(result["success"])
        self.assertIn("INC10001", result["message"])

    def test_ticket_creation_creates_new_ticket(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_data = Path(temp_dir)
            for file_name in ["employees.json", "tickets.json"]:
                shutil.copy(PROJECT_DATA / file_name, temp_data / file_name)

            def temporary_load(file_name):
                with (temp_data / file_name).open("r", encoding="utf-8") as file:
                    return json.load(file)

            def temporary_save(file_name, data):
                with (temp_data / file_name).open("w", encoding="utf-8") as file:
                    json.dump(data, file, indent=2)

            with patch("tools.ticket_creation.load_json", side_effect=temporary_load), patch("tools.ticket_creation.save_json", side_effect=temporary_save):
                result = create_ticket(
                    employee_id="EMP1003",
                    category="Printer",
                    description="Printer is showing offline.",
                    priority="Medium"
                )

            self.assertTrue(result["success"])
            self.assertEqual(result["ticket"]["ticket_id"], "INC10004")
            saved_tickets = temporary_load("tickets.json")
            self.assertEqual(saved_tickets[-1]["ticket_id"], "INC10004")


if __name__ == "__main__":
    unittest.main(verbosity=2)
