import statistics


def calculate_latency_metrics(latencies: list[int]) -> dict:
    if not latencies:
        return {}

    latencies = sorted(latencies)

    return {
        "avg_latency_ms": int(statistics.mean(latencies)),
        "min_latency_ms": min(latencies),
        "max_latency_ms": max(latencies),
        "p95_latency_ms": latencies[int(len(latencies) * 0.95) - 1]
    }


def calculate_reliability(success: int, total: int) -> dict:
    return {
        "success_rate": round(success / total, 2) if total else 0,
        "failure_rate": round((total - success) / total, 2) if total else 0
    }
