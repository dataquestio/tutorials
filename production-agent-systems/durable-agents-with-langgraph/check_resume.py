"""Check that a day picks up from its last checkpoint after a failure.

The fake model starts out unreachable, so the first run ends with a
ConnectionError traceback partway through the day. Change fail=True to
fail=False and run it again, without deleting the folder, to see the day
continue from its checkpoint.

Run it from the lesson folder:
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

# graph = make_graph(workspace, args, FakeModel(fail=True))
# print(run_or_resume_day(graph, "2026-06-01", state_dir, run_state))
# print(graph.get_state(thread("2026-06-01")).values["steps"])
