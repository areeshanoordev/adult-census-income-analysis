# Adult Census Income Analysis

## Project Overview

This project explores demographic, educational, and employment-related patterns associated with income using the Adult Census Income dataset.

The main objective is to understand how factors such as age, education, occupation, gender, and working hours are associated with different income categories.

## Dataset Information

- **Dataset:** Adult Census Income Dataset
- **Source:** UCI Machine Learning Repository
- **Original data year:** 1994
- **Records used:** 32,561
- **Columns:** 15
- **Target variable:** Income
- **Income categories:** `<=50K` and `>50K`

## Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Google Colab

## Data Cleaning

The following preprocessing steps were performed:

- Examined the dataset structure, columns, and data types.
- Replaced `?` markers with missing values.
- Filled missing categorical values with `Unknown`.
- Removed 24 duplicate records.
- Checked potential outliers.
- Created age groups and working-hour groups.
- Prepared income categories for analysis.

After cleaning, the dataset contained **32,537 records** with no remaining missing values or duplicate rows.

## Research Questions

1. What is the overall distribution of income categories?
2. Which age group has the highest number of individuals?
3. What is the distribution of educational qualifications?
4. How is income associated with education level?
5. How is gender distributed across the dataset?
6. Which occupations have a higher percentage of individuals earning above 50K?
7. How are age group and education level associated with higher income?
8. How are education level and working hours associated with higher income?

## Dashboard Features

- Interactive sidebar filters.
- Income distribution charts.
- Demographic and education analysis.
- Employment and working-hour analysis.
- Custom heatmaps.
- Dataset preview and statistical summary.
- Filtered dataset download.

## Project Structure

```text
adult-census-income-analysis/
├── Adult_Census_Income_EDA.ipynb
├── adult_income_cleaned.csv
├── app.py
├── requirements.txt
└── README.md
```

## How to Run the Dashboard

First, install the required libraries:

```bash
pip install -r requirements.txt
```

Then, run the Streamlit application:

```bash
streamlit run app.py
```

## Important Note

This dataset represents historical US Census records from 1994. The analysis identifies associations within the dataset and does not establish causation or represent current income trends. The findings should be interpreted within the context of this historical US dataset.
