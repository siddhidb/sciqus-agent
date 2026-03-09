# # import logging

# # logging.basicConfig(
# #     level=logging.INFO,
# #     format="%(asctime)s | %(levelname)s | %(message)s"
# # )

# # def log(step: str, message: str):
# #     logging.info(f"[{step}] {message}")
# import logging
# from app.utils.event_stream import push_event
# from datetime import datetime
# from app.utils.log_store import add_log
# logging.basicConfig(
#     level=logging.INFO,
#     format="%(asctime)s | %(levelname)s | [%(name)s] %(message)s",
# )

# def log(tag: str, message: str, run_id: str = None):
#     logger = logging.getLogger(tag)
#     logger.info(message)

#     if run_id:
#         push_event(run_id, f"[{tag}] {message}")


import logging
from app.utils.log_store import add_log

# 🔥 Create a dedicated app logger
app_logger = logging.getLogger("agentic")
app_logger.setLevel(logging.INFO)

# 🔥 Ensure handler exists (VERY IMPORTANT with uvicorn)
if not app_logger.handlers:
    handler = logging.StreamHandler()
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | [%(name)s] %(message)s"
    )
    handler.setFormatter(formatter)
    app_logger.addHandler(handler)

def log(tag: str, message: str, run_id: str = None):
    app_logger.info(f"[{tag}] {message}")

    if run_id:
        add_log(run_id, f"[{tag}] {message}")
