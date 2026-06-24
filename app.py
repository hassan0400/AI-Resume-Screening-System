import streamlit as st
import os
from database.candidate_db import add_candidate

st.set_page_config(
    page_title="AI Resume Screening System",
    layout="wide"
)

st.title("🤖 AI Resume Screening System")

st.subheader("Upload Candidate Resume")

name = st.text_input("Candidate Name")
email = st.text_input("Email")
phone = st.text_input("Phone")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)

if st.button("Submit Candidate"):

    if uploaded_file is not None:

        save_path = os.path.join(
            "uploads",
            "resumes",
            uploaded_file.name
        )

        with open(save_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        try:
            add_candidate(
                name,
                email,
                phone,
                save_path
            )

            st.success("Candidate Added Successfully")
            st.success(f"Saved to {save_path}")

        except Exception as e:
            st.error(f"Database Error: {e}")

    else:
        st.error("No file selected")