# # # from typing import TypedDict, List
# # # from app.agents.analysis_agent import analyze

# # # class SciqusState(TypedDict):
# # #     query: str
# # #     google_results: List[str]
# # #     news_results: List[str]
# # #     final_summary: str


# # # from typing import TypedDict, Optional

# # # class SciqusState(TypedDict):
# # #     query: str
# # #     google_result: Optional[list]
# # #     news_result: Optional[list]
# # #     linkedin_posts: Optional[str]
# # #     final_summary: Optional[str]
# # #     job_results:Optional[dict]


# # # from typing import TypedDict, List, Optional

# # # class SciqusState(TypedDict, total=False):
# # #     query: str
# # #     google_results: list
# # #     linkedin_posts: list
# # #     job_results: list
# # #     news_results: list
# # #     glassdoor_info: list
# # #     final_summary: str

# # from typing import TypedDict, Optional, List, Dict, Any


# # class SciqusState(TypedDict, total=False):
# #     # ------------------
# #     # Core Input
# #     # ------------------
# #     query: str                     # User query
# #     company: str                   # Extracted company name
# #     confidence_score: int
# #     confidence_breakdown: dict
# #     confidence_justification: str
# #     # ------------------
# #     # User-provided APIs
# #     # ------------------
# #     api_keys: Dict[str, str]       # SERP, NEWS, LLM, etc.

# #     # ------------------
# #     # Agent Outputs
# #     # ------------------
# #     google_results: List[Any]
# #     news_results: List[Any]
# #     jobs_results: List[Any]
# #     linkedin_results: List[Any]
# #     glassdoor_results: List[Any]

# #     # ------------------
# #     # Final Output
# #     # ------------------
# #     final_summary: Optional[str]


# from typing import TypedDict, Optional, List, Dict, Any


# class SciqusState(TypedDict, total=False):
#     # ==========================
#     # Core Input
#     # ==========================
#     query: str                     # User query (raw input)
#     company: str                   # Company name resolved from query

#     # ==========================
#     # UI / Runtime Controls
#     # ==========================
#     selected_agents: Dict[str, bool]   # google/news/jobs/glassdoor/analysis
#     api_keys: Dict[str, str]           # serpapi, groq, etc.

#     # ==========================
#     # Agent Outputs (RAW DATA)
#     # ==========================
#     google_results: Any
#     news_results: List[Any]
#     jobs_results: List[Any]
#     linkedin_results: List[Any]
#     glassdoor_results: List[Any]

#     # ==========================
#     # Analysis Output
#     # ==========================
#     final_summary: Optional[str]

#     # ==========================
#     # Confidence Agent Output
#     # ==========================
#     confidence_score: int
#     confidence_breakdown: Dict[str, Any]
#     confidence_justification: str

from typing import TypedDict, Optional, Dict, Any


class SciqusState(TypedDict, total=False):
    company: str
    decision: Dict[str, Any]

    # Core evidence
    google_results: Optional[Dict[str, Any]]
    jobs_results: Optional[Dict[str, Any]]
    news_results: Optional[Dict[str, Any]]
    glassdoor_results: Optional[Dict[str, Any]]

    # Expansion & tech signals
    adzuna_results: Optional[Dict[str, Any]]
    expansion_signal_results: Optional[Dict[str, Any]]
    builtwith_results: Optional[Dict[str, Any]]
    hn_forum_results: Optional[Dict[str, Any]]

    # Output
    final_summary: Optional[str]
    confidence_score: Optional[int]
    confidence_justification: Optional[str]
