import streamlit as st
from database.job_db import add_job

st.title("💼 Job Management")

title = st.text_input("Job Title")

description = st.text_area(
    "Job Description"
)

required_skills = st.text_area(
    "Required Skills (comma separated)"
)

if st.button("Save Job"):

    add_job(
        title,
        description,
        required_skills
    )

    st.success("Job Saved Successfully")