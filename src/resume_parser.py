from pypdf import PdfReader
from io import BytesIO


def extract_text(uploaded_file):
    file_name = uploaded_file.name.lower()

    if file_name.endswith(".txt"):
        return uploaded_file.read().decode("utf-8", errors="ignore")

    if file_name.endswith(".pdf"):
        pdf = PdfReader(BytesIO(uploaded_file.read()))
        text = ""

        for page in pdf.pages:
            text += page.extract_text() or ""

        return text

    return ""


def clean_text(text):
    return " ".join(text.split())
