
import fitz
from docx import Document
from io import BytesIO


def extract_text_from_pdf(uploaded_file):

    pdf_document = fitz.open(
        stream=uploaded_file.getvalue(),
        filetype="pdf"
    )

    extracted_text = ""

    for page in pdf_document:
        extracted_text += page.get_text()

    pdf_document.close()

    return extracted_text


def extract_text_from_docx(uploaded_file):

    document = Document(BytesIO(uploaded_file.getvalue()))

    extracted_text = ""

    for paragraph in document.paragraphs:
        extracted_text += paragraph.text + "\n"

    return extracted_text
