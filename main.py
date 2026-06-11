from employee_generator import generate_employees
from excel_service import save_to_excel

print("\n========== EMPLOYEE AI AUTOMATION ==========\n")

num_employees = int(input("Enter number of employees: "))
min_age = int(input("Enter minimum age: "))
max_age = int(input("Enter maximum age: "))

employees = generate_employees(
    num_employees,
    min_age,
    max_age
)

save_to_excel(employees)
print("\nEmployees generated successfully!\n")