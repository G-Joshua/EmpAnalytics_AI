import random

from employee import Employee
from llm_service import generate_employee_data


departments = [
    "IT",
    "HR",
    "Finance",
    "Sales",
    "Marketing",
    "Operations",
    "Support"
]


def predict_status(
    satisfaction,
    work_life_balance,
    overtime,
    promotion,
    experience,
    salary
):

    score = 0

    if satisfaction >= 6:
        score += 1
        #gggg

    if work_life_balance >= 6:
        score += 1

    if overtime <= 8:
        score += 1

    if promotion >= 1:
        score += 1

    if experience >= 3:
        score += 1

    if salary >= 6:
        score += 1

    return "Stay" if score >= 3 else "Leave"


def generate_employees(
    total_employees,
    min_age,
    max_age
):

    ai_employees = generate_employee_data(
        total_employees
    )

    employees = []

    for i in range(total_employees):

        if i < len(ai_employees):

            name = ai_employees[i]["name"]

            gender = ai_employees[i]["gender"]

        else:

            name = f"Employee {i+1}"

            gender = "Male"

        emp_id = f"EMP{random.randint(1000, 9999)}"

        department = random.choice(departments)

        age = random.randint(min_age, max_age)

        experience = random.randint(0,max(1, age - 21))
        satisfaction = random.randint(1, 10)
        work_life_balance = random.randint(1, 10)
        salary = round(random.uniform(3.0, 25.0),1)
        promotion = random.randint(0, 3)
        overtime = random.randint(0, 15)
        status = predict_status(
            satisfaction,
            work_life_balance,
            overtime,
            promotion,
            experience,
            salary
        )
        employee = Employee(
            emp_id,
            department,
            name,
            gender,
            age,
            experience,
            satisfaction,
            work_life_balance,
            salary,
            promotion,
            overtime,
            status
        )
        employees.append(employee)
    return employees