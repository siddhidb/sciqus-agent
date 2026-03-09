from app.agents.internal_pdf_agent import extract_internal_signals
from app.internal_signals.report_utils import pretty_print
result = extract_internal_signals(
    # "app/internal_docs/Sciqus (1).docx"
        #  "app/internal_docs/RBIS .docx"
         "app/internal_docs/Nofeck.docx"
)

pretty_print(result)
