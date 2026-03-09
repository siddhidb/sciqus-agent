from pathlib import Path
from app.utils.pdf_reader import read_pdf_text
from docx import Document


def read_docx_text(path):
    doc = Document(path)
    return "\n".join(p.text for p in doc.paragraphs)


def read_internal_docs(file_path: str):
    """
    Read CRM / support / emails from PDF or DOCX
    """

    try:
        ext = Path(file_path).suffix.lower()

        if ext == ".pdf":
            text = read_pdf_text(file_path)

        elif ext in [".docx", ".doc"]:
            text = read_docx_text(file_path)

        else:
            raise ValueError("Unsupported file type")

        return {"crm_notes": text[:4000]}

    except Exception as e:
        print("Internal doc read error:", e)
        return {}