from nlp.extractor import extract_pdf_text
from nlp.matcher import calculate_match_score

resume_text = extract_pdf_text(
    r"uploads\resumes\REHAB GAHO CV (2).pdf"
)

job_description = """
Looking for students with Python,
Machine Learning,
Natural Language Processing,
SQL and Git.
"""

score, status = calculate_match_score(
    resume_text,
    job_description
)

print(f"Match Score: {score}%")
print(f"Status: {status}")