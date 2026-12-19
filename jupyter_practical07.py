
# =====================================================
# CASE STUDY: ELECTRIC VEHICLE ANALYSIS
# =====================================================

# 1. Import libraries

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import re


# 2. Create dataset

vehicles = {
    'Brand': ['Tesla', 'Tata', 'MG', 'BYD', 'Mahindra',
              'Hyundai', 'Kia', 'Tata'],

    'Model': ['Model 3', 'Nexon EV', 'ZS EV', 'Atto 3',
              'XUV400', 'Ioniq 5', 'EV6', 'Tiago EV'],

    'Range': [500, 325, 461, 420, 375, 631, 528, 315],

    'Battery': [75, 40, 50, 60, 39, 72, 77, 24],

    'Price': [4500000, 1600000, 2300000, 3400000,
              1700000, 4600000, 6500000, 900000]
}

df = pd.DataFrame(vehicles)

print("\n--- EV DATASET ---")
print(df)


# 3. NumPy operations

range_np = df['Range'].to_numpy()

print("\n--- NUMPY OPERATIONS ---")

print("Range Array:", range_np)
print("Average Range:", np.mean(range_np))
print("Maximum Range:", np.max(range_np))
print("Minimum Range:", np.min(range_np))


# 4. Pandas Series

price_series = pd.Series(df['Price'])

print("\n--- PRICE SERIES ---")
print(price_series)


# 5. Calculate battery efficiency

df['Efficiency'] = df['Range'] / df['Battery']

print("\n--- BATTERY EFFICIENCY ---")
print(df[['Model', 'Efficiency']])


# 6. Filter vehicles

high_range = df[df['Range'] > 400]

print("\n--- VEHICLES ABOVE 400 KM RANGE ---")
print(high_range)


# 7. Grouping

brand_group = df.groupby('Brand')['Range'].mean()

print("\n--- BRAND WISE RANGE ---")
print(brand_group)


# 8. Sorting

sorted_vehicles = df.sort_values(
    by='Range',
    ascending=False
)

print("\n--- VEHICLES SORTED BY RANGE ---")
print(sorted_vehicles)


# 9. Regex - Grouping

text = "Vehicle ID: EV-2026-105"

pattern = r"EV-(\d{4})-(\d{3})"

result = re.search(pattern, text)

if result:
    print("\n--- REGEX GROUPING ---")
    print("Complete ID:", result.group(0))
    print("Year:", result.group(1))
    print("Number:", result.group(2))


# 10. Regex - Findall

text = "Vehicle ranges are 300, 450, 500, 600 KM"

result = re.findall(r"\d+", text)

print("\n--- FINDALL ---")
print(result)


# 11. Regex - Substitute

text = "Tesla is expensive. Tesla is popular."

result = re.sub("Tesla", "EV", text)

print("\n--- SUBSTITUTE ---")
print(result)


# 12. Regex - Split

text = "Tesla,Tata,MG,BYD,Mahindra"

result = re.split(r",", text)

print("\n--- SPLIT ---")
print(result)


# 13. Regex - Greedy matching

text = "<brand>Tata</brand><model>Nexon</model>"

result = re.findall(r"<.*>", text)

print("\n--- GREEDY MATCHING ---")
print(result)


# 14. Regex - Non-greedy matching

result = re.findall(r"<.*?>", text)

print("\n--- NON GREEDY MATCHING ---")
print(result)


# 15. Regex - Lookahead

text = "500 KM 300 Miles 600 KM"

result = re.findall(r"\d+(?=\sKM)", text)

print("\n--- LOOKAHEAD ---")
print(result)


# 16. Regex - Lookbehind

text = "KM500 Miles300 KM600"

result = re.findall(r"(?<=KM)\d+", text)

print("\n--- LOOKBEHIND ---")
print(result)


# 17. Matplotlib - Bar graph

plt.figure(figsize=(9, 5))

plt.bar(df['Model'], df['Range'])

plt.title("Electric Vehicle Range")
plt.xlabel("Vehicle Model")
plt.ylabel("Range in KM")

plt.xticks(rotation=45)

plt.show()


# 18. Matplotlib - Line graph

plt.figure(figsize=(9, 5))

plt.plot(
    df['Model'],
    df['Battery'],
    marker='o'
)

plt.title("EV Battery Capacity")
plt.xlabel("Vehicle Model")
plt.ylabel("Battery in kWh")

plt.xticks(rotation=45)

plt.show()


# 19. Seaborn - Scatter plot

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x='Battery',
    y='Range',
    hue='Brand',
    s=100
)

plt.title("Battery vs Vehicle Range")

plt.show()


# 20. Seaborn - Heatmap

correlation = df[
    ['Range', 'Battery', 'Price', 'Efficiency']
].corr()

plt.figure(figsize=(8, 5))

sns.heatmap(
    correlation,
    annot=True,
    cmap='coolwarm'
)

plt.title("EV Performance Correlation")

plt.show()


# 21. Final report

print("\n--- FINAL EV REPORT ---")

print("Total Vehicles:", len(df))

print("Average Range:", df['Range'].mean())

print("Average Price:", df['Price'].mean())

print("Best Range Vehicle:",
      df.loc[df['Range'].idxmax(), 'Model'])

print("Most Expensive Vehicle:",
      df.loc[df['Price'].idxmax(), 'Model'])

print("\nEV ANALYSIS COMPLETED!")
