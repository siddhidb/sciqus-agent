from typing import TypedDict, Dict, Any


class SignalState(TypedDict):

    company: str

    tool_results: Dict[str, Any]

    structured_data: Dict[str, Any]

    external_signals: Dict[str, Any]

    final_output: Dict[str, Any]