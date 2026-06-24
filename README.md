# AI-Powered Resume Screening System

## Overview

The AI-Powered Resume Screening System is an intelligent recruitment solution developed using Python, Streamlit, MySQL, and Natural Language Processing (NLP). The system automates the resume screening process by extracting candidate information, identifying technical skills, matching resumes against job requirements, and ranking candidates based on their suitability.

The project helps organizations reduce manual screening efforts and improve the accuracy of candidate selection.

---

## Objectives

* Automate resume filtering and candidate screening.
* Extract skills and information from uploaded resumes.
* Match candidate profiles with job requirements.
* Rank candidates based on suitability scores.
* Improve recruitment efficiency through AI-driven analysis.

---

## Features

### Resume Upload & Management

* Upload resumes in PDF format.
* Store candidate information and resume paths in MySQL.
* Maintain a centralized candidate database.

### Resume Text Extraction

* Extract text from PDF resumes using PDFPlumber.
* Process resume content for further analysis.

### Skill Extraction

* Identify technical skills using NLP techniques.
* Extract skills such as Python, Machine Learning, NLP, SQL, Git, MongoDB, MySQL, React, and more.

### Job Management

* Create and manage job descriptions.
* Define required skills for each job role.
* Store job requirements in MySQL.

### Candidate Matching

* Compare extracted candidate skills with job requirements.
* Calculate skill match percentages.
* Classify candidates as Suitable or Not Suitable.

### Candidate Ranking

* Rank applicants according to their match scores.
* Help recruiters identify the most relevant candidates quickly.

### Interactive Dashboard

* User-friendly interface built with Streamlit.
* Real-time screening and candidate evaluation.

---

## Technologies Used

### Frontend

* Streamlit

### Backend

* Python

### Database

* MySQL

### NLP & Machine Learning

* PDFPlumber
* spaCy
* Scikit-learn (TF-IDF)
* Sentence Transformers (Optional BERT-based Matching)

### Additional Libraries

* Pandas
* NumPy

---

## Database Structure

### Candidates Table

Stores candidate information and extracted skills.

### Job Descriptions Table

Stores job roles, descriptions, and required skills.

### Screening Results Table

Stores candidate match scores and screening results.

---

## Workflow

1. Recruiter uploads a candidate resume.
2. Resume text is extracted automatically.
3. Skills are identified using NLP.
4. Recruiter creates a job description.
5. System compares candidate skills with required job skills.
6. Match score is calculated.
7. Candidate is classified as Suitable or Not Suitable.
8. Results are displayed in the dashboard.

---

## Example Output

### Candidate Skills

* Python
* Machine Learning
* Natural Language Processing
* SQL
* Git

### Required Skills

* Python
* Machine Learning
* Natural Language Processing
* SQL
* Git

### Screening Result

* Match Score: 100%
* Status: Suitable

---

## Project Outcome

The system significantly reduces manual resume screening time and improves recruitment efficiency by automatically analyzing resumes and matching candidates with job requirements. It enables faster, more accurate, and data-driven hiring decisions.

---

## Future Enhancements

* Support for DOCX resumes.
* Advanced BERT-based semantic matching.
* Candidate recommendation engine.
* Email notifications for shortlisted candidates.
* PDF report generation.
* Multi-job comparison and analytics dashboard.

---

## Author

**REHAB GAHO**

