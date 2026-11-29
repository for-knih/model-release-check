"""Run a locally queued security job. No user-supplied identity or document payload."""
import argparse
from .security import run_job
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('job_id');run_job(p.parse_args().job_id)
