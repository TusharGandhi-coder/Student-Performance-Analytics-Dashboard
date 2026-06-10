import streamlit as st
import pandas as pd

st.set_page_config( page_title="Student Performance Dashboard", layout="wide")

st.title("Student Performance Analytics Dashboard")

df = pd.read_csv(r"C:\Users\gandh\OneDrive\Desktop\Student_Performance_Analytics\Data.csv")

st.sidebar.header("Dashboard Filters")

gender_filter = st.sidebar.selectbox(
    "Gender",
    ["All"] + list(df["gender"].unique())
)

prep_filter = st.sidebar.selectbox(
    "Preparation Course",
    ["All"] + list(df["test preparation course"].unique())
)

if gender_filter != "All":
    df = df[df["gender"] == gender_filter]

if prep_filter != "All":
    df = df[df["test preparation course"] == prep_filter]

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", len(df))
col2.metric("Avg Math", round(df["math score"].mean(), 2))
col3.metric("Avg Reading", round(df["reading score"].mean(), 2))
col4.metric("Avg Writing", round(df["writing score"].mean(), 2))

st.divider()


# Row 1
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("📈 Average Subject Scores")
    st.image("../images/avg_scores.png")

with col2:
    st.subheader("👨 Gender Analysis")
    st.image("../images/gender_analysis.png")

with col3:
    st.subheader("👨 Parental Education Analysis")
    st.image("../images/impact_of_parent_edu.png")

# Row 2
col1, col2 = st.columns(2)

with col1:
    st.subheader("📚 Test Preparation Analysis")
    st.image("../images/test_preparation.png")

with col2:
    st.subheader("🥧 Performance Category Distribution")
    st.image("../images/performance_category.png")
    st.image("../images/performance_category_pie.png")



# Row 3
col1, col2 = st.columns(2)

with col1:
    st.subheader("🔥 Correlation Heatmap")
    st.image("../images/correlation_heatmap.png")

with col2:
    st.subheader("📊 Score Distribution")
    st.image("../images/score_distribution.png")

st.divider()

st.header("🎯 Student Performance Predictor")
math_score = st.number_input(
    "Math Score",
    min_value=0,
    max_value=100
)

reading_score = st.number_input(
    "Reading Score",
    min_value=0,
    max_value=100
)

writing_score = st.number_input(
    "Writing Score",
    min_value=0,
    max_value=100
)
if st.button("Predict Performance"):

    total_score = (
        math_score
        + reading_score
        + writing_score
    )

    if total_score <= 150:
        category = "Poor"
        recommendation = """
        • Daily practice required
        • Focus on basic concepts
        • Attend extra support sessions
        """

    elif total_score <= 220:
        category = "Average"
        recommendation = """
        • Increase study consistency
        • Attempt weekly mock tests
        • Improve weaker subjects
        """

    else:
        category = "Excellent"
        recommendation = """
        • Maintain current performance
        • Solve advanced problems
        • Continue regular revision
        """

    scores = {
        "Math": math_score,
        "Reading": reading_score,
        "Writing": writing_score
    }

    strongest = max(scores, key=scores.get)
    weakest = min(scores, key=scores.get)

    st.success(f"Total Score: {total_score}")
    st.info(f"Performance Category: {category}")

    st.write(f"🏆 Strongest Subject: {strongest}")
    st.write(f"📚 Weakest Subject: {weakest}")

    st.subheader("Recommendations")
    st.write(recommendation)

    report = f"""
    Student Performance Report

    Math Score: {math_score}
    Reading Score: {reading_score}
    Writing Score: {writing_score}

    Total Score: {total_score}

    Performance Category: {category}

    Strongest Subject: {strongest}
    Weakest Subject: {weakest}

    Recommendations:
        {recommendation}
        """

    st.download_button(
        label="📥 Download Report",
        data=report,
        file_name="student_report.txt",
        mime="text/plain"
    )
st.subheader("Dataset Preview")

st.dataframe(df.head())