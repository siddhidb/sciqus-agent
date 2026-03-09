from docx import Document


def read_docx(path: str) -> str:
    """Extract text from DOCX file"""

    doc = Document(path)
    text = []

    for para in doc.paragraphs:
        if para.text.strip():
            text.append(para.text)

    return "\n".join(text)