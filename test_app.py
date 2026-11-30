import unittest
from app import get_employee_details


class TestEmployeeApp(unittest.TestCase):

    def test_employee_id(self):
        employee = get_employee_details()
        self.assertEqual(employee["id"], 101)

    def test_employee_name(self):
        employee = get_employee_details()
        self.assertEqual(employee["name"], "Jagan")

    def test_employee_department(self):
        employee = get_employee_details()
        self.assertEqual(employee["department"], "DevOps")


if __name__ == "__main__":
    unittest.main()
