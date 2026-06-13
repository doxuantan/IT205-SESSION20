import unittest
from main import calculate_total_revenue


class TestTicketing(unittest.TestCase):
    def test_calculate_total_revenue(self):

        ticket_list = [
            {
                "ticket_id": "T01",
                "buyer_name": "A",
                "price": 500.0,
                "status": "Booked",
                "seat": ("A", 1),
            },
            {
                "ticket_id": "T02",
                "buyer_name": "B",
                "price": 300.0,
                "status": "Cancelled",
                "seat": ("B", 2),
            },
            {
                "ticket_id": "T03",
                "buyer_name": "C",
                "price": 200.0,
                "status": "Booked",
                "seat": ("C", 3),
            },
        ]

        self.assertEqual(calculate_total_revenue(ticket_list), 700.0)

    def test_empty_ticket_list(self):

        ticket_list = []

        self.assertEqual(calculate_total_revenue(ticket_list), 0.0)


if __name__ == "__main__":
    unittest.main()
