class Employee:

    def __init__(
        self,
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
    ):

        self.emp_id = emp_id
        self.department = department
        self.name = name
        self.gender = gender
        self.age = age
        self.experience = experience
        self.satisfaction = satisfaction
        self.work_life_balance = work_life_balance
        self.salary = salary
        self.promotion = promotion
        self.overtime = overtime
        self.status = status

    def to_dict(self):

        return {
            "EmpID": self.emp_id,
            "Department": self.department,
            "Name": self.name,
            "Gender": self.gender,
            "Age": self.age,
            "Experience (Years)": self.experience,
            "Satisfaction (1-10)": self.satisfaction,
            "Work-Life Balance (1-10)": self.work_life_balance,
            "Salary (LPA)": self.salary,
            "Promotion (last 3 yrs)": self.promotion,
            "OverTime (Hours)": self.overtime,
            "Status": self.status
        }


