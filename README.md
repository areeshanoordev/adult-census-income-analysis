
# Adult Census Income Analysis

## Project Overview
This project explores demographic, educational, and employment-related patterns associated with income using the Adult Census Income dataset.

The main objective is to understand how factors such as age, education, occupation, gender, and working hours are associated with income categories.

## Dataset Information
- Dataset: Adult Census Income Dataset
- Source: UCI Machine Learning Repository
- Original data year: 1994
- Records in the original file used: 32,561
- Columns: 15
- Income categories: <=50K and >50K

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
The following steps were performed:
- Checked the dataset structure and data types.
- Replaced '?' markers with missing values.
- Filled missing categorical values with 'Unknown'.
- Removed 24 duplicate records.
- Checked potential outliers.
- Created age groups and working-hour groups.
- Prepared the income category for analysis.

The cleaned dataset contains 32,537 records.

## Research Questions
1. What is the overall distribution of income categories?
2. Which age group has the highest number of individuals?
3. What is the distribution of educational qualifications?
4. How is income associated with education level?
5. How does gender distribution look in the dataset?
6. Which occupations have a higher percentage of individuals earning above 50K?
7. How do age group and education level relate to higher income?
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

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Important Note
This dataset represents historical US Census records from 1994. The analysis identifies associations within the dataset and does not establish causation or represent current income trends.

ends.
