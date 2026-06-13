import pandas as pd

def save_to_excel(employees, file_name="employee_dataset.xlsx"):

    employee_data = [
        employee.to_dict()
        for employee in employees
    ]

    df = pd.DataFrame(employee_data)
    df.to_excel(file_name, index=False)
    print(f"\nExcel file saved as {file_name}")