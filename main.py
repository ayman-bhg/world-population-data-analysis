# world_population_analysis.py
# ----------------------------------------------------------
# Author: Ayman Bhg
# Description:
#   A simple data analysis project using Pandas, Seaborn, and Matplotlib
#   to explore and visualize the World Population dataset.
# ----------------------------------------------------------


# Import necessary libraries

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


# Load the dataset

# Replace this path with your local file path or use a relative path
df = pd.read_csv(r".\archivee\world_population.csv")

# Display the first few rows of the dataset
print("Dataset preview:")
print(df.head())


# Check data types of each column
print("\n Column data types:")
print(df.dtypes)

# Get a quick summary of the dataset
print("\n Dataset info:")
print(df.info())

# Get statistical description
print("\n Statistical summary:")
print(df.describe())


# Unique values per column

print("\n Number of unique values per column:")
print(df.nunique())



# Sort countries by 1970 population (desc)
sorted_df = df.sort_values(by='1970 Population', ascending=False).head(10)
print("\n Top 10 countries by 1970 population:")
print(sorted_df[['Country', '1970 Population']])


# Correlation analysis

print("\n Correlation between numerical columns:")
print(df.corr(numeric_only=True))


# Heatmap visualization

plt.figure(figsize=(10, 7))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap - World Population Dataset")
plt.show()


# Grouping by continent

continent_data = df.groupby('Continent').mean(numeric_only=True)
print("\n Average population data per continent:")
print(continent_data)


# Filtering data (example: Oceania)

oceania = df[df['Continent'].str.contains('Oceania', case=False, na=False)]
print("\n Data for Oceania:")
print(oceania)


# Transpose example

df_transposed = df.transpose()
print("\n Transposed DataFrame:")
print(df_transposed.head())


 # Simple plot example

df.plot(title="Simple DataFrame Plot Example", figsize=(8, 5))
plt.xlabel("Index")
plt.ylabel("Values")
plt.show()



