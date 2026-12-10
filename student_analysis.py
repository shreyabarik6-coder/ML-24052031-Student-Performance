# Student Performance Data Analysis

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from ucimlrepo import fetch_ucirepo

# Step 1: Fetch Student Performance Dataset
student_performance = fetch_ucirepo(id=320)

# Step 2: Create DataFrame
X = student_performance.data.features
y = student_performance.data.targets
df = pd.concat([X, y], axis=1)

# Display dataset information
print("First 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
df.info()

# Step 3: Remove Duplicate Values
df.drop_duplicates(inplace=True)
print("\nDuplicates Removed Successfully!")

# Step 4: Handle Missing Values
for col in df.columns:
    if df[col].isnull().any():
        if df[col].dtype == "object":
            mode_values = df[col].mode()
            if not mode_values.empty:
                df[col] = df[col].fillna(mode_values[0])
        else:
            df[col] = df[col].fillna(df[col].median())

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Step 5: Set Graph Style
sns.set_style("whitegrid")

# Step 6: Graph 1 - Distribution of Final Grades
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="G3", bins=15, kde=True)
plt.title("Distribution of Final Grades")
plt.xlabel("Final Grade")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# Step 7: Graph 2 - Study Time vs Final Grade
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="studytime", y="G3")
plt.title("Study Time vs Final Grade")
plt.xlabel("Study Time")
plt.ylabel("Final Grade")
plt.tight_layout()
plt.show()

# Step 8: Graph 3 - Gender vs Final Grade
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="sex", y="G3")
plt.title("Gender vs Final Grade")
plt.xlabel("Gender")
plt.ylabel("Final Grade")
plt.tight_layout()
plt.show()

# Step 9: Graph 4 - Absences vs Final Grade
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="absences", y="G3")
plt.title("Absences vs Final Grade")
plt.xlabel("Absences")
plt.ylabel("Final Grade")
plt.tight_layout()
plt.show()

# Step 10: Graph 5 - Correlation Heatmap
plt.figure(figsize=(12, 8))
sns.heatmap(
    df.select_dtypes(include="number").corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

# Step 11: Graph 6 - Previous Grade vs Final Grade
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="G2", y="G3")
plt.title("Previous Grade vs Final Grade")
plt.xlabel("Previous Grade")
plt.ylabel("Final Grade")
plt.tight_layout()
plt.show()

# Step 12: Save Cleaned Dataset
df.to_csv("student_performance_cleaned.csv", index=False)
print("\nCleaned Dataset Saved Successfully!")
print("Data Analysis Completed!")
