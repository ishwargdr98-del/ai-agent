import time
from datetime import datetime

def run_job():
    now = datetime.utcnow().isoformat()
    print(f"[JOB] Background job ran at {now}")
    # yahin future me AI / DB / email ka kaam aayega
