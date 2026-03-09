from app.utils.pdf_reader import read_pdf

text = read_pdf("app/internal_docs/infosys.pdf")
print(text[:500])