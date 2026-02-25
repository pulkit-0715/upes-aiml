import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Step 1: Load dataset (replace with Lab-4 dataset name)
data = pd.read_csv("/Users/pulkitsingh/Documents/B.Tech/AIML/dataset/nba_all_elo.csv")

print("Original Dataset:")
print(data.head())

# ---------------------------------------------------
# Step 2: Check Missing Values
# ---------------------------------------------------
print("\nMissing values before preprocessing:")
print(data.isnull().sum())
# ---------------------------------------------------
# Step 3: Handle Missing Values (FINAL FIX)
# ---------------------------------------------------

for column in data.columns:
    data[column] = pd.to_numeric(data[column], errors='coerce')

numeric_cols = data.select_dtypes(include=['int64', 'float64'])
for column in numeric_cols.columns:
    data[column] = data[column].fillna(data[column].mean())

categorical_cols = data.select_dtypes(include=['object'])

for column in categorical_cols.columns:
    if data[column].isnull().all():
        data[column] = data[column].fillna("Unknown")
    else:
        data[column] = data[column].fillna(data[column].mode()[0])

# ---------------------------------------------------
# Step 4: Boxplot BEFORE Outlier Handling
# ---------------------------------------------------
numeric_cols = data.select_dtypes(include=['int64', 'float64'])

plt.figure()
numeric_cols.boxplot()
plt.title("Boxplot Before Outlier Handling")
plt.xlabel("Features")
plt.ylabel("Values")
plt.show()

# ---------------------------------------------------
# Step 5: Handle Outliers using IQR Method
# ---------------------------------------------------
for column in numeric_cols.columns:
    Q1 = data[column].quantile(0.25)
    Q3 = data[column].quantile(0.75)
    IQR = Q3 - Q1
    
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    # Cap the outliers
    data[column] = np.where(data[column] > upper_bound, upper_bound,
                   np.where(data[column] < lower_bound, lower_bound, data[column]))

# ---------------------------------------------------
# Step 6: Boxplot AFTER Outlier Handling
# ---------------------------------------------------
plt.figure()
data[numeric_cols.columns].boxplot()
plt.title("Boxplot After Outlier Handling")
plt.xlabel("Features")
plt.ylabel("Values")
plt.show()

# ---------------------------------------------------
# Step 7: Save Cleaned Dataset
# ---------------------------------------------------
data.to_csv("cleaned_dataset.csv", index=False)

print("\nPreprocessing completed successfully!")
print("Cleaned dataset saved as 'cleaned_dataset.csv'")