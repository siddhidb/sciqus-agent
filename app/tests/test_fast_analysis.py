from app.agents.analysis_agent import analysis_agent

if __name__ == "__main__":
    result = analysis_agent("Sciqus Infotech")

    print("\n=== FAST ANALYSIS OUTPUT ===\n")
    print(result["analysis"])
