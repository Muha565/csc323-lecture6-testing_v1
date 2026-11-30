from datetime import date
import unittest
from loan_policy import due_date


class BoundaryTests(unittest.TestCase):
    def test_month_boundary(self):
        actual = due_date(date(2026, 11, 30))
        self.assertEqual(actual, date(2026, 12, DAY))

    def test_year_boundary(self):
        actual = due_date(date(2026, 12, 29))
        self.assertEqual(actual, date(2027, 1, DAY))
