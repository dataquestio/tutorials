"""Check that a day picks up from its last checkpoint after a failure.

Write the block with the model unreachable, so the first run ends with a
ConnectionError traceback partway through the day. Then change fail=True to
fail=False and run it again, without deleting the folder, to see the day
continue from its checkpoint.

Run it from this folder:
    rm -rf test_resume && python check_resume.py   (first run)
    python check_resume.py                         (after the change)
"""

import argparse
from pathlib import Path

from fake_model import FakeModel
from graph_agent import make_graph, run_or_resume_day, thread
from runner import load_state

workspace = Path("test_resume")
state_dir = workspace / "state"
state_dir.mkdir(parents=True, exist_ok=True)
args = argparse.Namespace(model="fake", trace_path=workspace / "trace.jsonl", max_steps=20, max_tokens_per_day=100_000)
run_state = load_state(state_dir, "2026-06-01")

# Resuming from Checkpoints: a day the model can't finish, then the same day once it's back
# TODO:
# - Build the graph with make_graph, args, and FakeModel(fail=True), into graph
# - Run 2026-06-01 with run_or_resume_day and print what it returns
# - Print the steps saved on the day's thread
