import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def load_data():

    return pd.read_excel("employee_dataset.xlsx")
def department_distribution():

    df = load_data()

    counts = df["Department"].value_counts()

    counts.plot(kind="bar")

    plt.title("Employees by Department")

    plt.tight_layout()

    plt.savefig("department_distribution.png")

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

    plt.savefig("gender_distribution.png")

    plt.close()
    
def salary_vs_experience():

    df = load_data()

    plt.scatter(
        df["Experience (Years)"],
        df["Salary (LPA)"]
    )

    plt.xlabel("Experience")

    plt.ylabel("Salary")

    plt.title("Salary vs Experience")

    plt.savefig("salary_vs_experience.png")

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

    sns.heatmap(
        corr,
        annot=True
    )

    plt.title("Employee Correlation Matrix")

    plt.savefig("correlation_heatmap.png")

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

    print("\n===== INSIGHTS =====")

    print(
        f"Highest Employees: {highest_dept}"
    )

    print(
        f"Average Salary: {avg_salary:.2f} LPA"
    )

    print(
        f"Average Satisfaction: {avg_satisfaction:.2f}"
    )