# Task 2 – Exploratory Data Analysis (EDA)

## Objective
To understand and analyze a dataset using statistical methods and visualizations. Exploratory Data Analysis helps identify patterns, trends, relationships, and anomalies in data.

## Dataset
- **Dataset:** Titanic Dataset
- **Source:** Kaggle Titanic Dataset (DataScienceDojo GitHub repository)
- **Total Records:** 891
- **Total Columns:** 12
- **File:** Titanic.csv

## Tools and Libraries Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly

## Steps Performed

### 1. Data Loading and Exploration
- Imported the Titanic dataset using Pandas.
- Displayed the first five rows.
- Checked dataset shape and column information.
- Identified missing values.

### 2. Summary Statistics
Calculated:
- Mean
- Median
- Mode
- Standard Deviation
- Minimum and Maximum values

Saved the summary statistics as a CSV file.

### 3. Data Visualization
Created the following visualizations:
- Age Distribution Histogram
- Fare Distribution Histogram
- Age Boxplot
- Fare Boxplot
- Pairplot
- Correlation Heatmap

### 4. Pattern and Relationship Analysis
Analyzed:
- Survival rates based on gender.
- Survival rates based on passenger class.
- Relationships between numerical features.
- Age and fare distributions.

### 5. Interactive Visualization
Created an interactive histogram using Plotly to explore age distribution based on survival status.

## Key Findings
- The dataset contains 891 passenger records and 12 columns.
- The Age column contains 177 missing values.
- The Cabin column contains 687 missing values.
- The Embarked column contains 2 missing values.
- The average passenger age is approximately 29