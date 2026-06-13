import pandas as pd
import os

def save_to_excel(employees, file_name="data/employee_dataset.xlsx"):

    os.makedirs("data", exist_ok=True)

    employee_data = [
        employee.to_dict()
        for employee in employees
    ]

    df = pd.DataFrame(employee_data)
    df.to_excel(file_name, index=False)

    print(f"\nExcel file saved as {file_name}")