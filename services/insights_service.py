import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("visualizations", exist_ok=True)
DATA_FILE = "data/employee_dataset.xlsx"
def load_data():
    return pd.read_excel(DATA_FILE)

def department_distribution():
    df = load_data()
    counts = df["Department"].value_counts()
    counts.plot(kind="bar")
    plt.title("Employees by Department")
    plt.tight_layout()
    plt.savefig("visualizations/department_distribution.png")
    plt.close()


def gender_distribution():

    df = load_data()
    gender = df["Gender"].value_counts()
    plt.pie(
        gender,
        labels=gender.index,
        autopct="%1.1f%%"
    )
    plt.title("Gender Distribution")
    plt.savefig("visualizations/gender_distribution.png")
    plt.close()


def salary_vs_experience():

    df = load_data()
    plt.scatter(
        df["Experience (Years)"],
        df["Salary (LPA)"]
    )
    plt.xlabel("Experience (Years)")
    plt.ylabel("Salary (LPA)")
    plt.title("Salary vs Experience")
    plt.savefig("visualizations/salary_vs_experience.png")
    plt.close()

def correlation_heatmap():
    df = load_data()
    cols = [
        "Age",
        "Experience (Years)",
        "Satisfaction (1-10)",
        "Work-Life Balance (1-10)",
        "Salary (LPA)",
        "OverTime (Hours)"
    ]
    corr = df[cols].corr()
    plt.figure(figsize=(8, 6))
    sns.heatmap(
        corr,
        annot=True,
        cmap="coolwarm"
    )
    plt.title("Employee Correlation Matrix")
    plt.tight_layout()
    plt.savefig(
        "visualizations/correlation_heatmap.png"
    )
    plt.close()


def generate_insights():
    df = load_data()
    highest_dept = (
        df["Department"]
        .value_counts()
        .idxmax()
    )
    avg_salary = (
        df["Salary (LPA)"]
        .mean()
    )
    avg_satisfaction = (
        df["Satisfaction (1-10)"]
        .mean()
    )

    total_employees = len(df)

    print("\n===== EMPLOYEE INSIGHTS =====")
    print(f"Total Employees: {total_employees}")
    print(f"Department with Highest Employees: {highest_dept}")
    print(f"Average Salary: {avg_salary:.2f} LPA")
    print(f"Average Satisfaction Score: {avg_satisfaction:.2f}/10")
    print("\nCharts saved in 'visualizations/' folder.")