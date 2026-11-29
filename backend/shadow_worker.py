"""Distinct baseline and shadow worker entry points; selected jobs retain frozen inputs."""
import argparse
from .security import run_job
from .shadow import run_shadow
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('kind',choices=['baseline','candidate']);p.add_argument('id');a=p.parse_args();(run_job if a.kind=='baseline' else run_shadow)(a.id)
