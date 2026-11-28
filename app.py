
from pathlib import Path

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px


# --------------------------------------------------
# 1. PAGE SETTINGS
# --------------------------------------------------

st.set_page_config(
    page_title="Adult Census Income Analysis",
    page_icon="📊",
    layout="wide"
)


# --------------------------------------------------
# 2. COLOUR THEME
# --------------------------------------------------

TEAL = "#A8DCD5"
LIGHT_TEAL = "#D5F0EC"
PINK = "#F2C9D5"
LIGHT_PINK = "#F9E8ED"
BLACK = "#000000"
WHITE = "#FFFFFF"

CHART_COLOURS = [TEAL, PINK]


# --------------------------------------------------
# 3. TITLE AND INTRODUCTION
# --------------------------------------------------

st.title("Adult Census Income Analysis")

st.write(
    "An interactive dashboard exploring demographic, "
    "educational and employment-related patterns associated "
    "with income in the Adult Census dataset."
)

st.caption(
    "Dataset: Adult Census Income | Historical US Census data from 1994"
)

st.divider()


# --------------------------------------------------
# 4. LOAD DATA
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

possible_files = [
    BASE_DIR / "data" / "adult_income_cleaned.csv",
    BASE_DIR / "data" / "adult.csv",
    BASE_DIR / "adult_income_cleaned.csv",
    BASE_DIR / "adult.csv"
]

data_file = next(
    (file for file in possible_files if file.exists()),
    None
)

if data_file is None:
    st.error(
        "Dataset file was not found. Please place "
        "'adult_income_cleaned.csv' inside the data folder."
    )
    st.stop()

try:
    df = pd.read_csv(data_file, skipinitialspace=True)
except Exception as e:
    st.error(f"Unable to load the dataset: {e}")
    st.stop()


# --------------------------------------------------
# 5. DATA CLEANING AND PREPARATION
# --------------------------------------------------

df.columns = df.columns.str.strip()

df.replace("?", np.nan, inplace=True)

df.drop_duplicates(inplace=True)

categorical_columns = df.select_dtypes(
    include=["object"]
).columns

for column in categorical_columns:
    df[column] = df[column].fillna("Unknown").astype(str).str.strip()

if "income" not in df.columns:
    st.error("The dataset must contain an 'income' column.")
    st.stop()

df["income"] = (
    df["income"]
    .astype(str)
    .str.strip()
    .str.replace(".", "", regex=False)
)

if "age" in df.columns:
    df["age"] = pd.to_numeric(df["age"], errors="coerce")

if "hours.per.week" in df.columns:
    df["hours.per.week"] = pd.to_numeric(
        df["hours.per.week"], errors="coerce"
    )

if "education.num" in df.columns:
    df["education.num"] = pd.to_numeric(
        df["education.num"], errors="coerce"
    )

if "age" in df.columns:
    df["age_group"] = pd.cut(
        df["age"],
        bins=[0, 25, 35, 45, 55, 65, 100],
        labels=[
            "17-25",
            "26-35",
            "36-45",
            "46-55",
            "56-65",
            "Above 65"
        ],
        include_lowest=True
    )

if "hours.per.week" in df.columns:
    df["hours_group"] = pd.cut(
        df["hours.per.week"],
        bins=[0, 30, 40, 50, np.inf],
        labels=[
            "Up to 30",
            "31-40",
            "41-50",
            "Above 50"
        ],
        include_lowest=True
    )

df["high_income"] = (
    df["income"].str.strip() == ">50K"
).astype(int)

# Ensure the income labels are consistent.
df = df[df["income"].isin(["<=50K", ">50K"])].copy()

if df.empty:
    st.error("No valid income records were found in the dataset.")
    st.stop()


# --------------------------------------------------
# 6. HELPER FUNCTIONS
# --------------------------------------------------

def style_chart(fig, height=400):
    """Apply a consistent, readable chart appearance."""

    fig.update_layout(
        height=height,
        paper_bgcolor=WHITE,
        plot_bgcolor=WHITE,
        font=dict(
            family="Arial",
            color=BLACK,
            size=12
        ),
        title_font=dict(
            color=BLACK,
            size=17
        ),
        legend_title_font=dict(color=BLACK),
        legend_font=dict(color=BLACK),
        margin=dict(l=35, r=25, t=55, b=40)
    )

    fig.update_xaxes(
        title_font=dict(color=BLACK),
        tickfont=dict(color=BLACK),
        gridcolor="#EEEEEE"
    )

    fig.update_yaxes(
        title_font=dict(color=BLACK),
        tickfont=dict(color=BLACK),
        gridcolor="#EEEEEE"
    )

    return fig


def show_chart(fig, height=400):
    st.plotly_chart(
        style_chart(fig, height),
        use_container_width=True
    )


def show_message(message):
    """Display explanatory text without a dark information box."""
    st.write(message)


# --------------------------------------------------
# 7. SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("Dashboard Filters")

st.sidebar.write(
    "Use the filters below to explore different groups "
    "within the dataset."
)

filter_columns = [
    "age_group",
    "sex",
    "education",
    "occupation",
    "workclass",
    "income"
]

filter_labels = {
    "age_group": "Age Group",
    "sex": "Gender",
    "education": "Education",
    "occupation": "Occupation",
    "workclass": "Work Class",
    "income": "Income Category"
}

# Reset filter selections.
if st.sidebar.button("Reset All Filters"):
    for column in filter_columns:
        st.session_state[f"filter_{column}"] = []

filtered_df = df.copy()

for column in filter_columns:

    if column not in df.columns:
        continue

    options = sorted(
        df[column].dropna().astype(str).unique().tolist()
    )

    selected = st.sidebar.multiselect(
        filter_labels[column],
        options,
        default=[],
        key=f"filter_{column}"
    )

    if selected:
        filtered_df = filtered_df[
            filtered_df[column].astype(str).isin(selected)
        ]


# --------------------------------------------------
# 8. FILTERED DATA CHECK
# --------------------------------------------------

if filtered_df.empty:
    st.warning(
        "No records match the selected filters. "
        "Please change or reset your filters."
    )
    st.stop()


# --------------------------------------------------
# 9. KEY PERFORMANCE INDICATORS
# --------------------------------------------------

st.subheader("Dataset Overview")

total_records = len(filtered_df)

high_income_count = (
    filtered_df["income"] == ">50K"
).sum()

low_income_count = (
    filtered_df["income"] == "<=50K"
).sum()

high_income_percentage = (
    high_income_count / total_records * 100
)

low_income_percentage = (
    low_income_count / total_records * 100
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Records",
    f"{total_records:,}"
)

col2.metric(
    "Income ≤50K",
    f"{low_income_count:,}"
)

col3.metric(
    "Income >50K",
    f"{high_income_count:,}"
)

col4.metric(
    "Higher Income Share",
    f"{high_income_percentage:.2f}%"
)

st.caption(
    "The figures above update automatically according to the selected filters."
)

st.divider()


# --------------------------------------------------
# 10. DASHBOARD TABS
# --------------------------------------------------

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Overview",
    "Demographics & Education",
    "Employment & Income",
    "Custom Analysis",
    "Data Explorer"
])


# ==================================================
# TAB 1: OVERVIEW
# ==================================================

with tab1:

    st.header("Income Overview")

    show_message(
        "This section presents the overall income distribution "
        "and basic patterns in the dataset."
    )

    col1, col2 = st.columns(2)

    with col1:

        income_counts = (
            filtered_df["income"]
            .value_counts()
            .rename_axis("Income Category")
            .reset_index(name="Number of People")
        )

        fig = px.pie(
            income_counts,
            names="Income Category",
            values="Number of People",
            title="Income Category Distribution",
            color_discrete_sequence=CHART_COLOURS,
            hole=0.35
        )

        show_chart(fig)

    with col2:

        income_counts = (
            filtered_df["income"]
            .value_counts()
            .reset_index()
        )

        income_counts.columns = [
            "Income Category",
            "Number of People"
        ]

        fig = px.bar(
            income_counts,
            x="Income Category",
            y="Number of People",
            title="Number of People in Each Income Category",
            color="Income Category",
            color_discrete_sequence=CHART_COLOURS,
            text_auto=True
        )

        show_chart(fig)

    st.subheader("Numerical Data Summary")

    numerical_columns = filtered_df.select_dtypes(
        include=np.number
    ).columns.tolist()

    if numerical_columns:
        st.dataframe(
            filtered_df[numerical_columns].describe().round(2),
            use_container_width=True
        )


# ==================================================
# TAB 2: DEMOGRAPHICS & EDUCATION
# ==================================================

with tab2:

    st.header("Demographics & Education")

    show_message(
        "This section explores age groups, gender and educational "
        "attainment, and how these categories relate to income."
    )

    col1, col2 = st.columns(2)

    with col1:

        if "age_group" in filtered_df.columns:

            age_counts = (
                filtered_df["age_group"]
                .value_counts()
                .sort_index()
                .reset_index()
            )

            age_counts.columns = [
                "Age Group",
                "Number of People"
            ]

            fig = px.bar(
                age_counts,
                x="Age Group",
                y="Number of People",
                title="Distribution Across Age Groups",
                color_discrete_sequence=[TEAL],
                text_auto=True
            )

            show_chart(fig)

    with col2:

        if "sex" in filtered_df.columns:

            gender_counts = (
                filtered_df["sex"]
                .value_counts()
                .reset_index()
            )

            gender_counts.columns = [
                "Gender",
                "Number of People"
            ]

            fig = px.pie(
                gender_counts,
                names="Gender",
                values="Number of People",
                title="Gender Distribution",
                color_discrete_sequence=CHART_COLOURS
            )

            show_chart(fig)

    st.subheader("Education Distribution")

    education_counts = (
        filtered_df["education"]
        .value_counts()
        .reset_index()
    )

    education_counts.columns = [
        "Education",
        "Number of People"
    ]

    fig = px.bar(
        education_counts.sort_values(
            "Number of People",
            ascending=True
        ),
        x="Number of People",
        y="Education",
        orientation="h",
        title="Number of People by Education Level",
        color_discrete_sequence=[TEAL]
    )

    show_chart(fig, 550)

    st.subheader("Education Level and Income")

    education_income = pd.crosstab(
        filtered_df["education"],
        filtered_df["income"],
        normalize="index"
    ) * 100

    education_income = education_income.reindex(
        columns=["<=50K", ">50K"],
        fill_value=0
    ).round(2)

    education_income = education_income.sort_values(
        ">50K",
        ascending=False
    )

    education_income_long = (
        education_income
        .reset_index()
        .melt(
            id_vars="education",
            var_name="Income Category",
            value_name="Percentage"
        )
    )

    fig = px.bar(
        education_income_long,
        x="education",
        y="Percentage",
        color="Income Category",
        title="Income Percentage by Education Level",
        barmode="stack",
        color_discrete_sequence=CHART_COLOURS
    )

    fig.update_layout(
        xaxis_title="Education Level",
        yaxis_title="Percentage",
        yaxis_ticksuffix="%"
    )

    show_chart(fig, 500)

    st.write("Education and income percentage table:")

    st.dataframe(
        education_income,
        use_container_width=True
    )

    st.write("Education and income percentage table:")

    st.dataframe(
        education_income,
        use_container_width=True
    )


# ==================================================
# TAB 3: EMPLOYMENT & INCOME
# ==================================================

with tab3:

    st.header("Employment & Income")

    show_message(
        "This section examines the relationship between employment, "
        "working hours and income categories."
    )

    col1, col2 = st.columns(2)

    with col1:

        occupation_income = (
            filtered_df.groupby(
                "occupation",
                observed=True
            )["high_income"]
            .mean()
            .mul(100)
            .sort_values(ascending=False)
            .reset_index()
        )

        occupation_income.columns = [
            "Occupation",
            "Higher Income Percentage"
        ]

        fig = px.bar(
            occupation_income,
            x="Higher Income Percentage",
            y="Occupation",
            orientation="h",
            title="Higher Income Percentage by Occupation",
            color_discrete_sequence=[TEAL]
        )

        fig.update_layout(
            xaxis_title="Percentage",
            xaxis_ticksuffix="%"
        )

        show_chart(fig, 500)

    with col2:

        if "workclass" in filtered_df.columns:

            workclass_counts = (
                filtered_df["workclass"]
                .value_counts()
                .reset_index()
            )

            workclass_counts.columns = [
                "Work Class",
                "Number of People"
            ]

            fig = px.bar(
                workclass_counts,
                x="Work Class",
                y="Number of People",
                title="Distribution by Work Class",
                color_discrete_sequence=[PINK]
            )

            fig.update_layout(
                xaxis_tickangle=-35
            )

            show_chart(fig, 500)

    st.subheader("Working Hours and Income")

    hours_income = (
        filtered_df.groupby(
            "income",
            observed=True
        )["hours.per.week"]
        .agg(["mean", "median"])
        .round(2)
    )

    hours_income.columns = [
        "Average Weekly Hours",
        "Median Weekly Hours"
    ]

    st.dataframe(
        hours_income,
        use_container_width=True
    )

    fig = px.box(
        filtered_df,
        x="income",
        y="hours.per.week",
        color="income",
        title="Weekly Working Hours by Income Category",
        color_discrete_sequence=CHART_COLOURS
    )

    fig.update_layout(
        xaxis_title="Income Category",
        yaxis_title="Hours per Week"
    )

    show_chart(fig)


# ==================================================
# TAB 4: CUSTOM ANALYSIS
# ==================================================

with tab4:

    st.header("Custom Analysis")

    show_message(
        "This section explores combined relationships between "
        "different variables to identify more detailed patterns."
    )

    # Research Question 7:
    # How does age group and education relate to higher income?

    st.subheader(
        "1. Age Group, Education and Higher Income"
    )

    age_education = (
        filtered_df.pivot_table(
            index="education",
            columns="age_group",
            values="high_income",
            aggfunc="mean",
            observed=True
        ) * 100
    )

    age_education = age_education.round(2)

    if not age_education.empty:

        fig = px.imshow(
            age_education,
            text_auto=".1f",
            aspect="auto",
            color_continuous_scale=[
                LIGHT_PINK,
                PINK,
                TEAL
            ],
            title="Higher Income Percentage by Age Group and Education",
            labels={
                "x": "Age Group",
                "y": "Education",
                "color": "Higher Income %"
            }
        )

        show_chart(fig, 550)

        st.write(
            "The table below shows the percentage of people "
            "earning above 50K for each age and education combination."
        )

        st.dataframe(
            age_education,
            use_container_width=True
        )

    # Research Question 8:
    # How do education and working hours relate to income?

    st.divider()

    st.subheader(
        "2. Education, Working Hours and Higher Income"
    )

    education_hours = (
        filtered_df.pivot_table(
            index="education",
            columns="hours_group",
            values="high_income",
            aggfunc="mean",
            observed=True
        ) * 100
    )

    education_hours = education_hours.round(2)

    if not education_hours.empty:

        fig = px.imshow(
            education_hours,
            text_auto=".1f",
            aspect="auto",
            color_continuous_scale=[
                LIGHT_PINK,
                PINK,
                TEAL
            ],
            title="Higher Income Percentage by Education and Working Hours",
            labels={
                "x": "Working Hours Group",
                "y": "Education",
                "color": "Higher Income %"
            }
        )

        show_chart(fig, 550)

        st.write(
            "This table compares higher-income percentages "
            "across education levels and working-hour groups."
        )

        st.dataframe(
            education_hours,
            use_container_width=True
        )

    st.divider()

    st.subheader("Additional Observations")

    st.write(
        "The custom analysis combines multiple variables rather "
        "than examining each variable separately. These relationships "
        "show patterns in the dataset but do not prove that one factor "
        "causes a particular income level."
    )


# ==================================================
# TAB 5: DATA EXPLORER
# ==================================================

with tab5:

    st.header("Data Explorer")

    show_message(
        "Explore the filtered dataset, inspect its structure "
        "and download the records for further analysis."
    )

    st.subheader("Dataset Information")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Rows",
        f"{filtered_df.shape[0]:,}"
    )

    col2.metric(
        "Columns",
        f"{filtered_df.shape[1]:,}"
    )

    col3.metric(
        "Duplicate Rows",
        f"{filtered_df.duplicated().sum():,}"
    )

    st.subheader("Preview of Dataset")

    st.dataframe(
        filtered_df.head(20),
        use_container_width=True
    )

    st.subheader("Column Information")

    column_information = pd.DataFrame({
        "Column Name": filtered_df.columns,
        "Data Type": filtered_df.dtypes.astype(str).values,
        "Missing Values": filtered_df.isnull().sum().values,
        "Unique Values": filtered_df.nunique().values
    })

    st.dataframe(
        column_information,
        use_container_width=True
    )

    st.subheader("Statistical Summary")

    st.dataframe(
        filtered_df.describe(include="all").transpose(),
        use_container_width=True
    )

    st.subheader("Download Data")

    csv_data = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download Filtered Dataset (CSV)",
        data=csv_data,
        file_name="adult_census_filtered_data.csv",
        mime="text/csv"
    )


# --------------------------------------------------
# 11. FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Adult Census Income Analysis | Data Analysis Project"
)

st.caption(
    "Note: This dataset represents historical US Census records "
    "from 1994. The findings describe associations in this dataset "
    "and should not be interpreted as current income trends or "
    "proof of cause and effect."
)
