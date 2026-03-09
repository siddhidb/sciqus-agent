# from collections import defaultdict

# LOG_STORE = defaultdict(list)

# def add_log(run_id: str, message: str):
#     LOG_STORE[run_id].append(message)

# def get_logs(run_id: str):
#     return LOG_STORE.get(run_id, [])
# A
from collections import defaultdict
from threading import Lock

_logs = defaultdict(list)
_lock = Lock()

def add_log(run_id: str, message: str):
    with _lock:
        _logs[run_id].append(message)

def get_logs(run_id: str):
    with _lock:
        return list(_logs.get(run_id, []))
