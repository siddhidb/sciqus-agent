from tabulate import tabulate


def print_terminal_report(run_id, run_data, summary):
    print("\n🧠 AGENTIC AI EVALUATION REPORT")
    print("=" * 50)
    print(f"Run ID: {run_id}")
    print(f"Total Latency: {summary['total_latency_ms']} ms")
    print(f"Success Rate: {summary['success_rate'] * 100}%")
    print()

    table = []
    for name, agent in run_data["agents"].items():
        table.append([
            name,
            agent["status"],
            agent["latency_ms"]
        ])

    if not table:
        print("⚠️ No agents were recorded for this run.")
        return

    print(tabulate(
        table,
        headers=["Agent", "Status", "Latency (ms)"],
        tablefmt="github"
    ))
