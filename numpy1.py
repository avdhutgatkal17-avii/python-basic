# =====================================================
# AUTOMOBILE SALES ANALYSIS
# =====================================================

# Import libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# =====================================================
# CREATE DATASET
# =====================================================

data = {
    'Car': ['Swift', 'Creta', 'Baleno', 'Thar', 'Nexon',
            'Venue', 'Fortuner', 'Ertiga', 'Scorpio', 'i20'],

    'Brand': ['Maruti', 'Hyundai', 'Maruti', 'Mahindra',
              'Tata', 'Hyundai', 'Toyota', 'Maruti',
              'Mahindra', 'Hyundai'],

    'Price': [7, 15, 8, 18, 12, 11, 40, 10, 22, 9],

    'Mileage': [22, 17, 23, 15, 20, 18, 12, 19, 14, 21],

    'Sales': [120, 90, 110, 60, 85, 75, 40, 95, 55, 100]
}

df = pd.DataFrame(data)

print("ORIGINAL AUTOMOBILE DATASET")
print(df)


# =====================================================
# Q.1 CONVERT PRICE INTO NUMPY ARRAY
# =====================================================

price_array = np.array(df['Price'])

print("\nFirst five car prices:")
print(price_array[:5])

print("\nShape of array:")
print(price_array.shape)


# =====================================================
# Q.2 FILTER CARS WHERE PRICE > 12
# =====================================================

filtered_data = df[df['Price'] > 12]

print("\nCars having price above 12 lakhs:")
print(filtered_data)

print("\nBrand Count:")
print(filtered_data['Brand'].value_counts())


# =====================================================
# Q.3 CALCULATE MEAN, MEDIAN AND STANDARD DEVIATION
# =====================================================

numeric_data = df[
    ['Price', 'Mileage', 'Sales']
]

mean_values = np.mean(numeric_data, axis=0)

median_values = np.median(numeric_data, axis=0)

std_values = np.std(numeric_data, axis=0)

statistics = pd.DataFrame({
    'Mean': mean_values,
    'Median': median_values,
    'Standard Deviation': std_values
})

print("\nSTATISTICAL SUMMARY:")
print(statistics)


# =====================================================
# Q.4 GROUP DATA ACCORDING TO BRAND
# =====================================================

brand_analysis = df.groupby('Brand')[
    ['Price', 'Mileage', 'Sales']
].mean()

print("\nBRAND-WISE AVERAGE:")
print(brand_analysis)


# =====================================================
# Q.5 FIND BRAND WITH HIGHEST AVERAGE PRICE
# =====================================================

highest_brand = brand_analysis['Price'].idxmax()

print("\nBrand with highest average car price:")
print(highest_brand)


# =====================================================
# Q.6 CALCULATE TOTAL SALES BRAND-WISE
# =====================================================

total_sales = df.groupby('Brand')['Sales'].sum()

print("\nTOTAL SALES BRAND-WISE:")
print(total_sales)


# =====================================================
# Q.7 CREATE BAR GRAPH
# =====================================================

avg_price = df.groupby('Brand')['Price'].mean()

plt.bar(
    avg_price.index,
    avg_price.values,
    color=['red', 'green', 'blue', 'orange']
)

plt.title("Average Car Price Brand-wise")

plt.xlabel("Car Brand")

plt.ylabel("Average Price (Lakhs)")

plt.xticks(rotation=30)

plt.show()
