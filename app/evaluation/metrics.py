import time
from collections import defaultdict

class MetricsStore:
    def __init__(self):
        self.runs = {}

    def start_run(self, run_id):
        self.runs[run_id] = {
            "start_time": time.time(),
            "agents": {},
            "errors": []
        }

    def start_agent(self, run_id, agent_name):
        # ✅ SAFETY CHECK (THIS FIXES THE ERROR)
        if run_id not in self.runs:
            self.start_run(run_id)

        self.runs[run_id]["agents"][agent_name] = {
            "start": time.time(),
            "end": None,
            "latency_ms": None,
            "status": "running"
        }


    def end_agent(self, run_id, agent_name, status="success"):
        agent = self.runs[run_id]["agents"][agent_name]
        agent["end"] = time.time()
        agent["latency_ms"] = int((agent["end"] - agent["start"]) * 1000)
        agent["status"] = status

    def end_run(self, run_id):
        self.runs[run_id]["end_time"] = time.time()
        self.runs[run_id]["total_latency_ms"] = int(
            (self.runs[run_id]["end_time"] - self.runs[run_id]["start_time"]) * 1000
        )

metrics_store = MetricsStore()
