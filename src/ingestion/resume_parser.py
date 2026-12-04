import pdfplumber
import docx
import os

def extract_text_from_pdf(path):
    text = ""
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

def extract_text_from_docx(path):
    doc = docx.Document(path)
    return "\n".join([para.text for para in doc.paragraphs])

def parse_resume(file_path):
    if file_path.endswith(".pdf"):
        return extract_text_from_pdf(file_path)
    elif file_path.endswith(".docx"):
        return extract_text_from_docx(file_path)
    else:
        return ""

def load_all_resumes(folder_path):
    resumes = []
    for file in os.listdir(folder_path):
        full_path = os.path.join(folder_path, file)
        text = parse_resume(full_path)
        resumes.append({
            "filename": file,
            "text": text
        })
    return resumes