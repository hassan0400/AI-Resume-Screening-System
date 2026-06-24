from nlp.extractor import extract_pdf_text

text = extract_pdf_text(
    r"uploads\resumes\REHAB GAHO CV (2).pdf"
)

print(text)