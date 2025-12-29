# ----------------------------------------
# HR Analytics — Attrition & Performance
# ----------------------------------------

import pandas as pd
import numpy as np

# Load dataset
file_path = "HR_Attrition_Dataset_500.xlsx"   # change path if needed
df = pd.read_excel(file_path)

print("\nDataset Loaded Successfully!")
print("Shape:", df.shape)
print("\nColumns:\n", df.columns.tolist())

print("\n--- Missing Values ---\n")
print(df.isnull().sum())

print("\n--- Data Types ---\n")
print(df.dtypes)

print("\n--- Summary Statistics ---\n")
print(df.describe())

total_employees = len(df)
employees_left = df[df["Attrition"]=="Yes"].shape[0]
attrition_rate = round((employees_left / total_employees) * 100, 2)

print("\n--- Attrition Overview ---\n")
print("Total Employees:", total_employees)
print("Employees Left:", employees_left)
print("Attrition Rate:", attrition_rate, "%")

avg_age = round(df["Age"].mean(),2)
avg_salary = round(df["MonthlyIncome"].mean(),2)
avg_experience = round(df["TotalExperience"].mean(),2)

print("\n--- Workforce KPIs ---\n")
print("Average Age:", avg_age)
print("Average Monthly Salary:", avg_salary)
print("Average Total Experience (years):", avg_experience)

dept_attrition = (
    df.groupby("Department")["Attrition"]
    .value_counts(normalize=True)
    .rename("AttritionRate")
    .mul(100)
    .reset_index()
)

print("\n--- Department-wise Attrition (%) ---\n")
print(dept_attrition)

gender_attrition = (
    df.groupby("Gender")["Attrition"]
    .value_counts(normalize=True)
    .mul(100)
    .rename("AttritionRate")
    .reset_index()
)

print("\n--- Gender-wise Attrition (%) ---\n")
print(gender_attrition)

bins = [18,25,30,35,40,45,50,60]
labels = ["18-25","26-30","31-35","36-40","41-45","46-50","51+"]

df["AgeGroup"] = pd.cut(df["Age"], bins=bins, labels=labels, right=False)

age_attrition = (
    df.groupby("AgeGroup")["Attrition"]
    .value_counts(normalize=True)
    .mul(100)
    .rename("AttritionRate")
    .reset_index()
)

print("\n--- Age Group-wise Attrition (%) ---\n")
print(age_attrition)

salary_attrition = df.groupby("Attrition")["MonthlyIncome"].mean()

print("\n--- Average Salary (Left vs Stayed) ---\n")
print(salary_attrition)

experience_attrition = df.groupby("Attrition")[["TotalExperience","YearsAtCompany"]].mean()

print("\n--- Experience & Tenure Comparison ---\n")
print(experience_attrition)

performance_attrition = (
    df.groupby("PerformanceRating")["Attrition"]
    .value_counts(normalize=True)
    .mul(100)
    .rename("AttritionRate")
    .reset_index()
)

print("\n--- Attrition by Performance Rating (%) ---\n")
print(performance_attrition)

overtime_attrition = (
    df.groupby("OverTime")["Attrition"]
    .value_counts(normalize=True)
    .mul(100)
    .rename("AttritionRate")
    .reset_index()
)

print("\n--- Overtime vs Attrition (%) ---\n")
print(overtime_attrition)


wlb_attrition = (
    df.groupby("WorkLifeBalance")["Attrition"]
    .value_counts(normalize=True)
    .mul(100)
    .rename("AttritionRate")
    .reset_index()
)

print("\n--- Work Life Balance vs Attrition (%) ---\n")
print(wlb_attrition)

num_cols = [
    "Age","MonthlyIncome","YearsAtCompany",
    "TotalExperience","PerformanceRating",
    "JobSatisfaction","WorkLifeBalance"
]

corr_matrix = df[num_cols].corr()

print("\n--- Correlation Matrix ---\n")
print(corr_matrix)

df.to_csv("HR_Attrition_Processed.csv", index=False)
print("\nProcessed file saved as: HR_Attrition_Processed.csv")
