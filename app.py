import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime, timedelta

# Page Config
st.set_page_config(
    page_title="AI Study Planner",
    page_icon="📘",
    layout="wide"
)

st.title("AI Powered Smart Study Planner")
st.write("Personalized Learning Assistant")

# Progress File
PROGRESS_FILE = "progress.json"
if not os.path.exists(PROGRESS_FILE):
    with open(PROGRESS_FILE, "w") as f:
        json.dump([], f)

# Sidebar
st.sidebar.header("Student Details")
student_name = st.sidebar.text_input("Student Name", "Harish")
study_hours = st.sidebar.slider("Study Hours Per Day", 1, 10, 2)
exam_date = st.sidebar.date_input("Exam Date")

# Subjects
st.header("Subjects")
subjects = st.text_area("Enter Subjects (comma separated)", "Python, Statistics, Data Analytics")
subject_list = [s.strip() for s in subjects.split(",") if s.strip()]

# Generate Timetable
st.header("Study Timetable")
if st.button("Generate Timetable"):
    today = datetime.today().date()
    days_left = (exam_date - today).days

    if days_left <= 0:
        st.error("Please choose a future exam date.")
    else:
        plan = []
        current_date = today
        index = 0

        while current_date <= exam_date:
            plan.append({
                "Date": current_date,
                "Subject": subject_list[index % len(subject_list)],
                "Hours": study_hours
            })
            current_date += timedelta(days=1)
            index += 1

        df = pd.DataFrame(plan)
        st.success("Timetable Generated Successfully!")
        st.dataframe(df)

        csv = df.to_csv(index=False)
        st.download_button("📥 Download Timetable", csv, "study_plan.csv", "text/csv")

# Progress Tracking
st.header("Progress Tracker")
completed_topic = st.text_input("Completed Topic")

if st.button("Save Progress"):
    if completed_topic:
        with open(PROGRESS_FILE, "r") as f:
            progress = json.load(f)
        progress.append(completed_topic)
        with open(PROGRESS_FILE, "w") as f:
            json.dump(progress, f)
        st.success("Progress Saved!")

# Show Progress
with open(PROGRESS_FILE, "r") as f:
    progress = json.load(f)

st.subheader("Completed Topics")
if progress:
    for topic in progress:
        st.write("✔️", topic)
else:
    st.info("No topics completed yet.")

# Recommendation Agent
st.header("AI Recommendation Agent")
learning_path = [
    "Variables", "Operators", "Conditional Statements", "Loops",
    "Functions", "Lists", "Tuples", "Dictionary", "File Handling", "OOP"
]

next_topic = None
for topic in learning_path:
    if topic not in progress:
        next_topic = topic
        break

if next_topic:
    st.success(f"Recommended Next Topic: {next_topic}")
else:
    st.balloons()
    st.success("🎉 Congratulations! Course Completed.")

# Quiz Generator
st.header("Quiz Generator")
quiz_data = {
    "Python": ["What is a variable?", "What is a list?", "What is a function?"],
    "Statistics": ["What is Mean?", "What is Median?", "What is Mode?"],
    "Data Analytics": ["What is Data Cleaning?", "What is ETL?", "What is Power BI?"]
}

quiz_subject = st.selectbox("Select Subject", list(quiz_data.keys()))
if st.button("Generate Quiz"):
    st.subheader("Questions")
    for i, q in enumerate(quiz_data[quiz_subject], start=1):
        st.write(f"{i}. {q}")

# Dashboard Metrics
st.header("Learning Dashboard")
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Subjects", len(subject_list))
with col2:
    st.metric("Completed Topics", len(progress))
with col3:
    st.metric("Study Hours/Day", study_hours)

# Footer
st.markdown("---")
st.write(f"Developed for {student_name}")