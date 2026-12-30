def get_employee_details():
    employee = {
        "id": 101,
        "name": "Jagan",
        "department": "DevOps"
    }

    return employee


if __name__ == "__main__":
    employee = get_employee_details()

    print("Employee Details")
    print("----------------")
    print(f"ID: {employee['id']}")
    print(f"Name: {employee['name']}")
    print(f"Department: {employee['department']}")
#Tesing GitHub Acrions paths files
