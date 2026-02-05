import time
from .jobs import run_job

INTERVAL_SECONDS = 60  # 1 minute

if __name__ == "__main__":
    print("[WORKER] Started background worker")
    while True:
        run_job()
        time.sleep(INTERVAL_SECONDS)
