# # import pdfplumber

# # def read_pdf(file_path: str) -> str:
# #     text = ""
# #     with pdfplumber.open(file_path) as pdf:
# #         for page in pdf.pages:
# #             content = page.extract_text()
# #             if content:
# #                 text += content + "\n"
# #     return text

# """
# Sciqus Internal Document Reader
# Supports: PDF, TXT, DOCX
# Handles large docs + errors safely
# """

# from pathlib import Path
# import pdfplumber
# from docx import Document


# # ============================================================
# # PDF READER
# # ============================================================
# def read_pdf_text(file_path: str, max_pages: int = 200) -> str:
#     """
#     Extract text from PDF safely.
#     """

#     path = Path(file_path)

#     if not path.exists():
#         raise FileNotFoundError(f"PDF not found: {file_path}")

#     text_parts = []

#     try:
#         with pdfplumber.open(path) as pdf:
#             for i, page in enumerate(pdf.pages):

#                 if i >= max_pages:
#                     break

#                 content = page.extract_text()

#                 if content:
#                     text_parts.append(content)

#     except Exception as e:
#         print(f"[PDF ERROR] {e}")
#         return ""

#     return "\n".join(text_parts).strip()


# # ============================================================
# # DOCX READER
# # ============================================================
# def read_docx_text(file_path: str) -> str:
#     path = Path(file_path)

#     if not path.exists():
#         raise FileNotFoundError(f"DOCX not found: {file_path}")

#     doc = Document(path)
#     return "\n".join(p.text for p in doc.paragraphs if p.text.strip())


# # ============================================================
# # TXT READER
# # ============================================================
# def read_txt_text(file_path: str) -> str:
#     path = Path(file_path)

#     if not path.exists():
#         raise FileNotFoundError(f"TXT not found: {file_path}")

#     return path.read_text(encoding="utf-8", errors="ignore")


# # ============================================================
# # AUTO DETECT READER
# # ============================================================
# def read_document(file_path: str) -> str:
#     """
#     Auto detect file type.
#     """

#     path = Path(file_path)
#     suffix = path.suffix.lower()

#     if suffix == ".pdf":
#         return read_pdf_text(file_path)

#     elif suffix == ".docx":
#         return read_docx_text(file_path)

#     elif suffix in [".txt", ".md"]:
#         return read_txt_text(file_path)

#     else:
#         raise ValueError(f"Unsupported file type: {suffix}")
"""
Sciqus Internal Document Reader
Supports: PDF, DOCX, TXT
Safe for large files + backward compatible
"""

from pathlib import Path
import pdfplumber
from docx import Document


# ============================================================
# PDF READER
# ============================================================
def read_pdf_text(file_path: str, max_pages: int = 200) -> str:
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {file_path}")

    text_parts = []

    try:
        with pdfplumber.open(path) as pdf:
            for i, page in enumerate(pdf.pages):
                if i >= max_pages:
                    break

                content = page.extract_text()
                if content:
                    text_parts.append(content)

    except Exception as e:
        print(f"[PDF ERROR] {e}")
        return ""

    return "\n".join(text_parts).strip()


# ============================================================
# DOCX READER
# ============================================================
def read_docx_text(file_path: str) -> str:
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"DOCX not found: {file_path}")

    doc = Document(path)
    return "\n".join(p.text for p in doc.paragraphs if p.text.strip())


# ============================================================
# TXT READER
# ============================================================
def read_txt_text(file_path: str) -> str:
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"TXT not found: {file_path}")

    return path.read_text(encoding="utf-8", errors="ignore")


# ============================================================
# UNIVERSAL READER
# ============================================================
def read_document(file_path: str) -> str:
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    suffix = path.suffix.lower()

    if suffix == ".pdf":
        return read_pdf_text(file_path)

    elif suffix in [".docx", ".doc"]:
        return read_docx_text(file_path)

    elif suffix in [".txt", ".md"]:
        return read_txt_text(file_path)

    else:
        raise ValueError(f"Unsupported file type: {suffix}")


# ============================================================
# BACKWARD COMPATIBILITY
# ============================================================
def read_pdf(file_path: str) -> str:
    """
    Old code compatibility.
    """
    return read_document(file_path)