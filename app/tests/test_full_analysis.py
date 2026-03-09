from app.agents.analysis_agent import analysis_agent

result = analysis_agent("Sciqus Infotech")

print("\n=== FINAL OUTPUT ===\n")
print(result["analysis"])
print("\nConfidence Score:", result["confidence_score"])
