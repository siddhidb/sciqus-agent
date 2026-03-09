from collections import defaultdict
import queue

# One queue per request
event_streams = defaultdict(queue.Queue)

def push_event(run_id: str, message: str):
    event_streams[run_id].put(message)

def get_event_queue(run_id: str):
    return event_streams[run_id]
