def supervisor_node(state):
    """
    Supervisor decides workflow.
    """

    company = state["company"]

    return {
        "company": company
    }