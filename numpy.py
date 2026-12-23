# =====================================================
# STUDENT PERFORMANCE ANALYSIS
# =====================================================

# Import libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# =====================================================
# CREATE DATASET
# =====================================================

data = {
    'Name': ['Amit', 'Rahul', 'Priya', 'Sneha', 'Rohan',
             'Neha', 'Karan', 'Pooja', 'Akash', 'Anjali'],

    'Maths': [85, 67, 92, 78, 56, 88, 72, 95, 64, 81],

    'Python': [90, 72, 95, 80, 60, 91, 75, 98, 68, 85],

    'DBMS': [78, 65, 89, 75, 58, 85, 70, 92, 62, 80],

    'English': [82, 70, 88, 76, 65, 90, 73, 94, 69, 84]
}

df = pd.DataFrame(data)

print("ORIGINAL STUDENT DATASET")
print(df)


# =====================================================
# Q.1 CONVERT PYTHON MARKS INTO NUMPY ARRAY
# =====================================================

python_array = np.array(df['Python'])

print("\nFirst five Python marks:")
print(python_array[:5])

print("\nShape of array:")
print(python_array.shape)


# =====================================================
# Q.2 FILTER STUDENTS WITH PYTHON MARKS > 80
# =====================================================

filtered_data = df[df['Python'] > 80]

print("\nStudents scoring above 80 in Python:")
print(filtered_data)

print("\nNumber of students:")
print(len(filtered_data))


# =====================================================
# Q.3 CALCULATE MEAN, MEDIAN AND STANDARD DEVIATION
# =====================================================

numeric_data = df[
    ['Maths', 'Python', 'DBMS', 'English']
]

mean_values = np.mean(numeric_data, axis=0)

median_values = np.median(numeric_data, axis=0)

std_values = np.std(numeric_data, axis=0)

statistics = pd.DataFrame({
    'Mean': mean_values,
    'Median': median_values,
    'Standard Deviation': std_values
})

print("\nSTATISTICAL SUMMARY")
print(statistics)


# =====================================================
# Q.4 FIND SUBJECT-WISE AVERAGE MARKS
# =====================================================

subject_average = numeric_data.mean()

print("\nSubject-wise Average Marks:")
print(subject_average)

highest_subject = subject_average.idxmax()

print("\nHighest Scoring Subject:")
print(highest_subject)


# =====================================================
# Q.5 FIND TOPPER
# =====================================================

df['Total'] = numeric_data.sum(axis=1)

topper = df.loc[df['Total'].idxmax()]

print("\nTOPPER DETAILS:")
print(topper)


# =====================================================
# Q.6 CREATE BAR GRAPH
# =====================================================

plt.bar(
    subject_average.index,
    subject_average.values,
    color=['red', 'green', 'blue', 'orange']
)

plt.title("Subject-wise Average Marks")

plt.xlabel("Subjects")

plt.ylabel("Average Marks")

plt.show()
