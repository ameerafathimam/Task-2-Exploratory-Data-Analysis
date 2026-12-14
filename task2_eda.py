# ==========================================
# TASK 2: EXPLORATORY DATA ANALYSIS (EDA)
# Dataset: Titanic
# ==========================================

# 1. Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# 2. Load dataset
df = pd.read_csv("data/Titanic.csv")

print("\n========== DATASET INFORMATION ==========")

# 3. Display first five rows
print("\nFirst Five Rows:")
print(df.head())

# 4. Dataset shape
print("\nDataset Shape:")
print(df.shape)

# 5. Column information
print("\nDataset Information:")
df.info()

# 6. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 7. Summary statistics
print("\n========== SUMMARY STATISTICS ==========")

print("\nNumerical Summary:")
print(df.describe())

print("\nMean:")
print(df.select_dtypes(include=np.number).mean())

print("\nMedian:")
print(df.select_dtypes(include=np.number).median())

print("\nStandard Deviation:")
print(df.select_dtypes(include=np.number).std())

print("\nMode:")
print(df.mode().iloc[0])

# Save summary statistics
df.describe().to_csv("outputs/summary_statistics.csv")

# 8. Histograms
print("\nGenerating Histograms...")

plt.figure(figsize=(8, 5))
sns.histplot(df["Age"].dropna(), bins=30, kde=True)
plt.title("Distribution of Passenger Age")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.savefig("outputs/age_histogram.png")
plt.show()

plt.figure(figsize=(8, 5))
sns.histplot(df["Fare"], bins=30, kde=True)
plt.title("Distribution of Passenger Fare")
plt.xlabel("Fare")
plt.ylabel("Frequency")
plt.savefig("outputs/fare_histogram.png")
plt.show()

# 9. Boxplots
print("\nGenerating Boxplots...")

plt.figure(figsize=(8, 5))
sns.boxplot(x=df["Age"])
plt.title("Boxplot of Passenger Age")
plt.savefig("outputs/age_boxplot.png")
plt.show()

plt.figure(figsize=(8, 5))
sns.boxplot(x=df["Fare"])
plt.title("Boxplot of Passenger Fare")
plt.savefig("outputs/fare_boxplot.png")
plt.show()

# 10. Pairplot
print("\nGenerating Pairplot...")

sns.pairplot(
    df[["Survived", "Pclass", "Age", "Fare"]].dropna(),
    hue="Survived"
)
plt.savefig("outputs/pairplot.png")
plt.show()

# 11. Correlation matrix
print("\nGenerating Correlation Matrix...")

numeric_df = df.select_dtypes(include=np.number)

correlation = numeric_df.corr()

print("\nCorrelation Matrix:")
print(correlation)

plt.figure(figsize=(10, 7))
sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Matrix of Titanic Dataset")
plt.savefig("outputs/correlation_heatmap.png")
plt.show()

# 12. Survival analysis by gender
print("\n========== SURVIVAL ANALYSIS ==========")

print("\nSurvival Count:")
print(df["Survived"].value_counts())

print("\nSurvival by Gender:")
print(df.groupby("Sex")["Survived"].mean())

sns.barplot(data=df, x="Sex", y="Survived")
plt.title("Survival Rate by Gender")
plt.ylabel("Survival Rate")
plt.savefig("outputs/survival_by_gender.png")
plt.show()

# 13. Survival by passenger class
print("\nSurvival by Passenger Class:")
print(df.groupby("Pclass")["Survived"].mean())

sns.barplot(data=df, x="Pclass", y="Survived")
plt.title("Survival Rate by Passenger Class")
plt.ylabel("Survival Rate")
plt.savefig("outputs/survival_by_class.png")
plt.show()

# 14. Interactive visualization using Plotly
print("\nGenerating Interactive Graph...")

fig = px.histogram(
    df,
    x="Age",
    color="Survived",
    title="Interactive Age Distribution by Survival",
    labels={"Survived": "Survival Status"}
)

fig.write_html("outputs/interactive_age_distribution.html")

# 15. Final observations
print("\n========== EDA OBSERVATIONS ==========")

print("1. The dataset contains passenger information.")
print("2. The Age column contains missing values.")
print("3. The Fare distribution is right-skewed.")
print("4. Survival rates differ between male and female passengers.")
print("5. Passenger class is associated with survival rates.")

print("\nEDA COMPLETED SUCCESSFULLY!")

