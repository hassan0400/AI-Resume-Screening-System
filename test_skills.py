from nlp.extractor import extract_pdf_text
from nlp.skill_extractor import extract_skills

text = extract_pdf_text(
    r"uploads\resumes\REHAB GAHO CV (2).pdf"
)

skills = extract_skills(text)

print("\nDetected Skills:\n")

for skill in skills:
    print("-", skill)