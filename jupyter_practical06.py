
# Movie Rating Analysis System

# 1. Import libraries
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import re

# 2. Create dataset
movies = {
    'Movie': ['Avatar', 'Titanic', 'Jawan', 'Pathaan', 'Dangal'],
    'Year': [2009, 1997, 2023, 2023, 2016],
    'Rating': [8.5, 9.0, 7.2, 7.0, 8.4],
    'Collection': [1000, 2200, 650, 1050, 900]
}

df = pd.DataFrame(movies)

print("\n--- MOVIE DATASET ---")
print(df)

# 3. NumPy operations
rating_np = df['Rating'].to_numpy()

print("\n--- NUMPY ---")
print("Ratings:", rating_np)
print("Average:", np.mean(rating_np))
print("Highest:", np.max(rating_np))
print("Lowest:", np.min(rating_np))

# 4. Pandas Series
rating_series = pd.Series(df['Rating'])

print("\n--- PANDAS SERIES ---")
print(rating_series)

# 5. Filter movies
print("\n--- MOVIES ABOVE 8 RATING ---")
print(df[df['Rating'] > 8])

# 6. Grouping
print("\n--- YEAR WISE MOVIES ---")
print(df.groupby('Year')['Rating'].mean())

# 7. Regular Expression - Grouping
text = "Movie ID: MOV-2026-105"

pattern = r"MOV-(\d{4})-(\d{3})"

result = re.search(pattern, text)

if result:
    print("\n--- REGEX GROUPING ---")
    print(result.group(0))
    print(result.group(1))
    print(result.group(2))

# 8. Find all numbers
text = "Movie ratings are 8, 9, 7, 10"

result = re.findall(r"\d+", text)

print("\n--- FINDALL ---")
print(result)

# 9. Replace text
text = "I love old movies"

result = re.sub("old", "new", text)

print("\n--- SUBSTITUTE ---")
print(result)

# 10. Greedy matching
text = "<movie>Avatar</movie><rating>8.5</rating>"

print("\n--- GREEDY ---")
print(re.findall(r"<.*>", text))

# 11. Non-greedy matching
print("\n--- NON GREEDY ---")
print(re.findall(r"<.*?>", text))

# 12. Lookahead
text = "500 USD 700 INR 900 USD"

print("\n--- LOOKAHEAD ---")
print(re.findall(r"\d+(?=\sUSD)", text))

# 13. Lookbehind
text = "USD500 INR700 USD900"

print("\n--- LOOKBEHIND ---")
print(re.findall(r"(?<=USD)\d+", text))

# 14. Matplotlib bar graph
plt.bar(df['Movie'], df['Rating'])

plt.title("Movie Ratings")
plt.xlabel("Movies")
plt.ylabel("Ratings")

plt.xticks(rotation=30)
plt.show()

# 15. Seaborn scatter plot
sns.scatterplot(
    data=df,
    x='Rating',
    y='Collection',
    s=100
)

plt.title("Movie Rating vs Collection")
plt.show()

# 16. Final report
print("\n--- FINAL REPORT ---")

print("Total Movies:", len(df))
print("Average Rating:", df['Rating'].mean())

print("Best Movie:",
      df.loc[df['Rating'].idxmax(), 'Movie'])

print("Highest Collection:",
      df.loc[df['Collection'].idxmax(), 'Movie'])

print("\nPROGRAM COMPLETED!")
