# import argparse
# import uuid

# from app.evaluation.metrics import metrics_store
# from app.evaluation.evaluator import evaluate_run
# from app.evaluation.reporter import print_terminal_report

# # 👉 Import your main workflow / analysis agent
# from app.agents.analysis_agent import analysis_agent


# def main():
#     parser = argparse.ArgumentParser(description="Run Agent Evaluation")
#     parser.add_argument("--query", required=True, help="User query")
#     args = parser.parse_args()

#     # 🔑 Unique run id
#     run_id = str(uuid.uuid4())

#     # 1️⃣ Start metrics tracking
#     metrics_store.start_run(run_id)

#     # 2️⃣ Run your workflow
#     analysis_agent(
#         company=args.query,
#         run_id=run_id
#     )

#     # 3️⃣ End run
#     metrics_store.end_run(run_id)

#     # 4️⃣ Evaluate
#     run_data = metrics_store.runs[run_id]
#     summary = evaluate_run(run_data)

#     # 5️⃣ Print terminal report
#     print_terminal_report(run_id, run_data, summary)


# if __name__ == "__main__":
#     main()
import argparse
import uuid
from collections import defaultdict

from app.evaluation.metrics import metrics_store
from app.evaluation.evaluator import evaluate_run
from app.evaluation.reporter import print_terminal_report
from app.graphs.state import SciqusState
from app.agents.analysis_agent import analysis_agent


def main():
    print("✅ evaluate_run started")

    parser = argparse.ArgumentParser(description="Run Agent Evaluation")
    parser.add_argument("--query", required=True, help="User query")
    args = parser.parse_args()

    run_id = str(uuid.uuid4())

    # ==============================
    # 🟢 START RUN
    # ==============================
    metrics_store.start_run(run_id)

    # ==============================
    # 🧠 INITIAL STATE
    # ==============================
    state = SciqusState(
        company=args.query,
        google_results={},
        jobs_results={},
        news_results={},
        glassdoor_results={}
    )

    # ==============================
    # ▶ RUN ANALYSIS AGENT
    # ==============================
    analysis_agent(state, run_id=run_id)

    # ==============================
    # 🟢 END RUN
    # ==============================
    metrics_store.end_run(run_id)

    # ==============================
    # 📊 RUN-LEVEL SUMMARY
    # ==============================
    run_data = metrics_store.runs[run_id]
    summary = evaluate_run(run_data)

    print_terminal_report(run_id, run_data, summary)

    # ==============================
    # 📐 AGENT-WISE EVALUATION METRICS
    # ==============================
    agent_latencies = defaultdict(list)
    agent_success = defaultdict(int)
    agent_total = defaultdict(int)

    for agent_name, agent in run_data["agents"].items():
        agent_latencies[agent_name].append(agent["latency_ms"])
        agent_total[agent_name] += 1
        if agent["status"] == "success":
            agent_success[agent_name] += 1

    print("\n📊 AGENT-WISE EVALUATION METRICS")
    print("=" * 60)

    for agent in agent_latencies:
        latencies = agent_latencies[agent]
        avg_latency = int(sum(latencies) / len(latencies))
        min_latency = min(latencies)
        max_latency = max(latencies)

        success_rate = round(agent_success[agent] / agent_total[agent], 2)
        failure_rate = round(1 - success_rate, 2)

        print(f"\n🔹 Agent: {agent}")
        print(f"  Runs           : {agent_total[agent]}")
        print(f"  Success Rate   : {success_rate * 100}%")
        print(f"  Failure Rate   : {failure_rate * 100}%")
        print(f"  Avg Latency ms : {avg_latency}")
        print(f"  Min Latency ms : {min_latency}")
        print(f"  Max Latency ms : {max_latency}")

    print("\n✅ evaluate_run finished")


if __name__ == "__main__":
    main()
