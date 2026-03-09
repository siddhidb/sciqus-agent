# import json
# import time
# import langextract as lx


# ALL_SIGNALS = [
#     "hiring_signal",
#     "expansion_signal",
#     "news_sentiment",
#     "developer_sentiment",
#     "tech_maturity",
#     "funding_signal",
#     "market_momentum",
# ]


# def langextract_node(state):

#     evidence = state.get("evidence", {})

#     print("\n==============================")
#     print("UNSTRUCTURED TOOL EVIDENCE")
#     print("==============================")
#     print(json.dumps(evidence, indent=2))

#     hiring = evidence.get("Hiring", {})
#     news = evidence.get("News", {})
#     tech = evidence.get("Technology", {})
#     developer = evidence.get("Developer", {})
#     expansion = evidence.get("Expansion", {})

#     # 🔹 Reduce size to avoid Gemini rate issues
#     tech_samples = tech.get("website_samples", [])[:2]

#     text = f"""
# Company intelligence report.

# STRICT RULES:
# Only infer signals using provided evidence.
# Do not assume missing information.
# If no evidence exists return UNKNOWN.

# Hiring Evidence:
# {hiring}

# News Evidence:
# {news}

# Technology Evidence:
# {tech_samples}

# Developer Evidence:
# {developer}

# Expansion Evidence:
# {expansion}
# """

#     # limit input length for Gemini
#     text = text[:2000]

#     examples = [

#         lx.data.ExampleData(
#             text="The company is hiring aggressively with open roles",
#             extractions=[
#                 lx.data.Extraction(
#                     extraction_class="hiring_signal",
#                     extraction_text="open roles",
#                     attributes={"hiring_signal": "HIGH"},
#                 )
#             ],
#         ),

#         lx.data.ExampleData(
#             text="Company expanding to Pune with new offices",
#             extractions=[
#                 lx.data.Extraction(
#                     extraction_class="expansion_signal",
#                     extraction_text="expanding to Pune",
#                     attributes={"expansion_signal": "HIGH"},
#                 )
#             ],
#         ),

#         lx.data.ExampleData(
#             text="News coverage shows positive company growth",
#             extractions=[
#                 lx.data.Extraction(
#                     extraction_class="news_sentiment",
#                     extraction_text="positive growth",
#                     attributes={"news_sentiment": "POSITIVE"},
#                 )
#             ],
#         ),

#         lx.data.ExampleData(
#             text="Developers report good engineering culture",
#             extractions=[
#                 lx.data.Extraction(
#                     extraction_class="developer_sentiment",
#                     extraction_text="good engineering culture",
#                     attributes={"developer_sentiment": "POSITIVE"},
#                 )
#             ],
#         ),

#         lx.data.ExampleData(
#             text="Company products use AI, machine learning and cloud infrastructure",
#             extractions=[
#                 lx.data.Extraction(
#                     extraction_class="tech_maturity",
#                     extraction_text="AI machine learning",
#                     attributes={"tech_maturity": "HIGH"},
#                 )
#             ],
#         ),

#         lx.data.ExampleData(
#             text="Startup raised $200M in Series C funding",
#             extractions=[
#                 lx.data.Extraction(
#                     extraction_class="funding_signal",
#                     extraction_text="$200M funding",
#                     attributes={"funding_signal": "HIGH"},
#                 )
#             ],
#         ),

#         lx.data.ExampleData(
#             text="Company gaining strong market traction and adoption",
#             extractions=[
#                 lx.data.Extraction(
#                     extraction_class="market_momentum",
#                     extraction_text="market traction",
#                     attributes={"market_momentum": "HIGH"},
#                 )
#             ],
#         ),
#     ]

#     # 🔹 Handle Gemini rate limits
#     try:

#         annotated_doc = lx.extract(
#             text,
#             examples=examples,
#             max_workers=1
#         )

#     except Exception as e:

#         if "RESOURCE_EXHAUSTED" in str(e):

#             print("\n⏳ Gemini quota exceeded. Waiting 40 seconds...\n")
#             time.sleep(40)

#             annotated_doc = lx.extract(
#                 text,
#                 examples=examples,
#                 max_workers=1
#             )

#         else:
#             raise e

#     structured_signals = {}

#     if annotated_doc and annotated_doc.extractions:

#         for extraction in annotated_doc.extractions:

#             if not extraction:
#                 continue

#             attrs = getattr(extraction, "attributes", None)

#             if attrs:
#                 structured_signals.update(attrs)

#     # ensure all signals exist
#     for signal in ALL_SIGNALS:
#         structured_signals.setdefault(signal, "UNKNOWN")

#     print("\n==============================")
#     print("STRUCTURED SIGNALS")
#     print("==============================")
#     print(json.dumps(structured_signals, indent=2))

#     return {
#         "structured_signals": structured_signals
#     }

import json
import time
import langextract as lx


ALL_SIGNALS = [
    "hiring_signal",
    "expansion_signal",
    "news_sentiment",
    "developer_sentiment",
    "tech_maturity",
    "funding_signal",
    "market_momentum",
]


def langextract_node(state):

    evidence = state.get("evidence", {})

    print("\n==============================")
    print("UNSTRUCTURED TOOL EVIDENCE")
    print("==============================")
    print(json.dumps(evidence, indent=2))

    hiring = evidence.get("Hiring", {})
    news = evidence.get("News", {})
    tech = evidence.get("Technology", {})
    developer = evidence.get("Developer", {})
    expansion = evidence.get("Expansion", {})

    # Convert structured evidence → readable reasoning text
    hiring_text = hiring.get("summary", "")
    news_text = news.get("summary", "")
    developer_text = developer.get("summary", "")
    expansion_text = expansion.get("summary", "")

    tech_samples = tech.get("website_samples", [])[:2]
    tech_text = " ".join(tech_samples)

    text = f"""
Company intelligence report.

Use only the following evidence to infer company signals.

Hiring Evidence:
{hiring_text}

News Evidence:
{news_text}

Developer Evidence:
{developer_text}

Expansion Evidence:
{expansion_text}

Technology Evidence:
{tech_text}

Rules:
If no evidence exists return UNKNOWN.
"""

    # keep prompt small
    text = text[:2000]

    examples = [

        lx.data.ExampleData(
            text="The company currently has 25 open job positions",
            extractions=[
                lx.data.Extraction(
                    extraction_class="hiring_signal",
                    extraction_text="25 open job positions",
                    attributes={"hiring_signal": "HIGH"},
                )
            ],
        ),

        lx.data.ExampleData(
            text="The company recently opened new offices in Singapore and London",
            extractions=[
                lx.data.Extraction(
                    extraction_class="expansion_signal",
                    extraction_text="opened new offices",
                    attributes={"expansion_signal": "HIGH"},
                )
            ],
        ),

        lx.data.ExampleData(
            text="Recent news articles highlight strong company growth and partnerships",
            extractions=[
                lx.data.Extraction(
                    extraction_class="news_sentiment",
                    extraction_text="strong company growth",
                    attributes={"news_sentiment": "POSITIVE"},
                )
            ],
        ),

        lx.data.ExampleData(
            text="Employees on Glassdoor report a positive engineering culture",
            extractions=[
                lx.data.Extraction(
                    extraction_class="developer_sentiment",
                    extraction_text="positive engineering culture",
                    attributes={"developer_sentiment": "POSITIVE"},
                )
            ],
        ),

        lx.data.ExampleData(
            text="The company builds products using AI, machine learning and cloud infrastructure",
            extractions=[
                lx.data.Extraction(
                    extraction_class="tech_maturity",
                    extraction_text="AI machine learning cloud",
                    attributes={"tech_maturity": "HIGH"},
                )
            ],
        ),

        lx.data.ExampleData(
            text="The startup raised $200M in funding",
            extractions=[
                lx.data.Extraction(
                    extraction_class="funding_signal",
                    extraction_text="$200M funding",
                    attributes={"funding_signal": "HIGH"},
                )
            ],
        ),

        lx.data.ExampleData(
            text="The company is experiencing strong adoption and market traction",
            extractions=[
                lx.data.Extraction(
                    extraction_class="market_momentum",
                    extraction_text="market traction",
                    attributes={"market_momentum": "HIGH"},
                )
            ],
        ),
    ]

    # Gemini call with rate limit protection
    try:

        annotated_doc = lx.extract(
            text,
            examples=examples,
            max_workers=1
        )

    except Exception as e:

        if "RESOURCE_EXHAUSTED" in str(e):

            print("\n⏳ Gemini quota exceeded. Waiting 40 seconds...\n")
            time.sleep(40)

            annotated_doc = lx.extract(
                text,
                examples=examples,
                max_workers=1
            )

        else:
            raise e

    structured_signals = {}

    if annotated_doc and annotated_doc.extractions:

        for extraction in annotated_doc.extractions:

            if not extraction:
                continue

            attrs = getattr(extraction, "attributes", None)

            if attrs:
                structured_signals.update(attrs)

    # ensure all signals exist
    for signal in ALL_SIGNALS:
        structured_signals.setdefault(signal, "UNKNOWN")

    print("\n==============================")
    print("STRUCTURED SIGNALS")
    print("==============================")
    print(json.dumps(structured_signals, indent=2))

    return {
        "structured_signals": structured_signals
    }