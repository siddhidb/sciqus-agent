def evaluate_run(run_data):
    agents = run_data["agents"]

    total_agents = len(agents)
    success_agents = sum(
        1 for a in agents.values() if a["status"] == "success"
    )

    avg_latency = sum(
        a["latency_ms"] for a in agents.values()
    ) / total_agents

    return {
        "agents_triggered": total_agents,
        "success_rate": round(success_agents / total_agents, 2),
        "avg_agent_latency_ms": int(avg_latency),
        "total_latency_ms": run_data["total_latency_ms"]
    }
