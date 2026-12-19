
# ============================================================
# CASE STUDY 3: HOSPITAL PATIENT DATA ANALYSIS
# ============================================================

# 1. Import libraries

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import re


# 2. Create hospital dataset

hospital = {
    'Patient_ID': [301, 302, 303, 304, 305,
                   306, 307, 308, 309, 310],

    'Patient_Name': [
        'Amit', 'Rahul', 'Priya', 'Sneha', 'Karan',
        'Neha', 'Rohan', 'Pooja', 'Sahil', 'Anjali'
    ],

    'Age': [25, 40, 32, 55, 60, 28, 45, 35, 50, 22],

    'Department': [
        'Cardiology', 'Neurology', 'Orthopedic',
        'Cardiology', 'Neurology', 'Orthopedic',
        'Cardiology', 'Neurology', 'Orthopedic',
        'Cardiology'
    ],

    'Treatment_Cost': [
        15000, 22000, 12000, 18000, 25000,
        10000, 20000, 16000, 24000, 11000
    ],

    'Days_Admitted': [3, 5, 2, 4, 7, 2, 5, 3, 6, 2],

    'Gender': [
        'Male', 'Male', 'Female', 'Female', 'Male',
        'Female', 'Male', 'Female', 'Male', 'Female'
    ]
}

df = pd.DataFrame(hospital)

print("\n--- HOSPITAL PATIENT DATA ---")
print(df)


# 3. NumPy operations

age_np = df['Age'].to_numpy()

cost_np = df['Treatment_Cost'].to_numpy()

print("\n--- NUMPY OPERATIONS ---")

print("Age Array:", age_np)

print("Treatment Cost Array:", cost_np)

print("Average Age:", np.mean(age_np))

print("Maximum Age:", np.max(age_np))

print("Minimum Age:", np.min(age_np))

print("Total Treatment Cost:", np.sum(cost_np))


# 4. Pandas Series

age_series = pd.Series(df['Age'])

print("\n--- PATIENT AGE SERIES ---")
print(age_series)


# 5. Calculate hospital charges

df['Daily_Cost'] = (
    df['Treatment_Cost'] / df['Days_Admitted']
)

print("\n--- DAILY TREATMENT COST ---")
print(df[['Patient_Name', 'Daily_Cost']])


# 6. Categorize patients by age

df['Age_Group'] = np.where(
    df['Age'] < 30,
    'Young',
    np.where(
        df['Age'] < 50,
        'Middle Age',
        'Senior'
    )
)

print("\n--- AGE GROUP ---")
print(df[['Patient_Name', 'Age', 'Age_Group']])


# 7. Grouping by department

department_group = df.groupby(
    'Department'
)['Treatment_Cost'].mean()

print("\n--- DEPARTMENT WISE AVERAGE COST ---")
print(department_group)


# 8. Group patients by gender

gender_group = df.groupby('Gender')['Patient_ID'].count()

print("\n--- GENDER WISE PATIENT COUNT ---")
print(gender_group)


# 9. Filter senior patients

senior_patients = df[df['Age'] >= 50]

print("\n--- SENIOR PATIENTS ---")
print(senior_patients)


# 10. Find expensive treatments

expensive = df[df['Treatment_Cost'] > 18000]

print("\n--- EXPENSIVE TREATMENTS ---")
print(expensive)


# 11. Sort patient records

sorted_patients = df.sort_values(
    by='Treatment_Cost',
    ascending=False
)

print("\n--- SORTED PATIENT RECORDS ---")
print(sorted_patients)


# 12. Regex - Patient ID grouping

text = "Patient ID: PAT-2026-00301"

pattern = r"PAT-(\d{4})-(\d{5})"

result = re.search(pattern, text)

if result:
    print("\n--- PATIENT ID GROUPING ---")

    print("Complete ID:", result.group(0))

    print("Year:", result.group(1))

    print("Patient Number:", result.group(2))


# 13. Regex - Extract dates

text = "Appointments: 19-12-2026, 20-12-2026, 21-12-2026"

pattern = r"\b\d{2}-\d{2}-\d{4}\b"

result = re.findall(pattern, text)

print("\n--- APPOINTMENT DATES ---")
print(result)


# 14. Regex - Extract time

text = "Appointment at 10:30 AM and 02:45 PM"

pattern = r"\b\d{1,2}:\d{2}\s?(?:AM|PM)\b"

result = re.findall(pattern, text)

print("\n--- APPOINTMENT TIME ---")
print(result)


# 15. Regex - Email extraction

text = "Contact: hospital@gmail.com, doctor@yahoo.com"

pattern = r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}"

result = re.findall(pattern, text)

print("\n--- EMAIL EXTRACTION ---")
print(result)


# 16. Regex - Case insensitive

text = "CARDIOLOGY cardiology Cardiology"

pattern = r"cardiology"

result = re.findall(
    pattern,
    text,
    re.IGNORECASE
)

print("\n--- CASE INSENSITIVE ---")
print(result)


# 17. Regex - Greedy matching

text = "<patient>Amit</patient><department>Cardiology</department>"

result = re.findall(r"<.*>", text)

print("\n--- GREEDY MATCHING ---")
print(result)


# 18. Regex - Non-greedy matching

result = re.findall(r"<.*?>", text)

print("\n--- NON GREEDY MATCHING ---")
print(result)


# 19. Regex - Lookahead

text = "Patient25 Doctor40 Patient35 Doctor50"

pattern = r"\d+(?=\sPatient)"

result = re.findall(pattern, text)

print("\n--- LOOKAHEAD ---")
print(result)


# 20. Regex - Lookbehind

text = "Patient25 Doctor40 Patient35 Doctor50"

pattern = r"(?<=Patient)\d+"

result = re.findall(pattern, text)

print("\n--- LOOKBEHIND ---")
print(result)


# 21. Regex - Substitute

text = "Patient ID 301 and Patient ID 302"

result = re.sub(
    r"\d{3}",
    "XXX",
    text
)

print("\n--- SUBSTITUTE ---")
print(result)


# 22. Regex - Split

text = "Cardiology,Neurology,Orthopedic"

result = re.split(r",", text)

print("\n--- SPLIT ---")
print(result)


# 23. Matplotlib - Patient age graph

plt.figure(figsize=(9, 5))

plt.plot(
    df['Patient_Name'],
    df['Age'],
    marker='o'
)

plt.title("Patient Age Analysis")

plt.xlabel("Patient Name")

plt.ylabel("Age")

plt.xticks(rotation=45)

plt.show()


# 24. Matplotlib - Treatment cost graph

plt.figure(figsize=(9, 5))

plt.bar(
    df['Patient_Name'],
    df['Treatment_Cost']
)

plt.title("Patient Treatment Cost")

plt.xlabel("Patient Name")

plt.ylabel("Treatment Cost")

plt.xticks(rotation=45)

plt.show()


# 25. Seaborn - Department analysis

plt.figure(figsize=(9, 5))

sns.barplot(
    data=df,
    x='Department',
    y='Treatment_Cost',
    errorbar=None
)

plt.title("Department Treatment Cost")

plt.show()


# 26. Seaborn - Age distribution

plt.figure(figsize=(8, 5))

sns.histplot(
    data=df,
    x='Age',
    bins=5,
    kde=True
)

plt.title("Patient Age Distribution")

plt.show()


# 27. Seaborn - Scatter plot

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x='Age',
    y='Treatment_Cost',
    hue='Gender',
    s=100
)

plt.title("Age vs Treatment Cost")

plt.show()


# 28. Seaborn - Heatmap

correlation = df[
    ['Age', 'Treatment_Cost', 'Days_Admitted', 'Daily_Cost']
].corr()

plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap='viridis'
)

plt.title("Hospital Data Correlation")

plt.show()


# 29. Final hospital report

print("\n--- HOSPITAL FINAL REPORT ---")

print("Total Patients:", len(df))

print("Average Patient Age:", df['Age'].mean())

print("Total Treatment Cost:", df['Treatment_Cost'].sum())

print("Average Admission Days:", df['Days_Admitted'].mean())

print("Most Expensive Treatment:",
      df.loc[df['Treatment_Cost'].idxmax(), 'Patient_Name'])

print("Most Common Department:",
      df['Department'].mode()[0])

print("\nHOSPITAL ANALYSIS COMPLETED!")
