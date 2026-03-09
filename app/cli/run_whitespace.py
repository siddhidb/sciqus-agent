import os
from app.agentic.run_agentic_flow import run_agentic_flow
from signals.internal_doc_reader import read_internal_docs
from signals.internal_signal_llm import extract_internal_signals_llm
# from signals.whitespace_scoring import compute_whitespace_score
from dotenv import load_dotenv
load_dotenv()

print("SERP KEY DEBUG =", os.getenv("SERP_API_KEY"))

def main():
    print("\n===== SCIQUS WHITE-SPACE ANALYZER =====")

    # ---- External Query ----
    query = input("\nEnter company research query: ")

    # ---- Internal Docs ----
    pdf_path = input("\nEnter internal PDF path (or skip): ").strip()

    internal_data = {}

    if pdf_path and os.path.exists(pdf_path):
        internal_data = read_internal_docs(pdf_path)

    # ---- Run External Flow ----
    result = run_agentic_flow(query)

    external = result["external_signals"]

    # ---- Internal Signals ----
    internal = extract_internal_signals_llm(
        result["decision"]["company"],
        internal_data
    )

    # ---- WhiteSpace Score ----
    # score, reasoning = compute_whitespace_score(internal, external)

    # print("\n==============================")
    # print("WhiteSpace Score:", score)
    # print("Reasoning:", reasoning)
    # print("==============================\n")


if __name__ == "__main__":
    main()