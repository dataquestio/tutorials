"""Check that a day pauses for approval, then carries on with the decision.

The fake model asks for a send_alert call on its first answer, so the day
should pause at the approval node. Uncomment the second block to resume the
paused day with a yes.

Run it from the lesson folder, starting from an empty test folder each time:
    rm -rf test_approval && python check_approval.py
"""

import argparse
from pathlib import Path

from fake_model import FakeModel
from graph_agent import make_graph, run_or_resume_day, thread
from runner import load_state

workspace = Path("test_approval")
state_dir = workspace / "state"
state_dir.mkdir(parents=True, exist_ok=True)
args = argparse.Namespace(model="fake", trace_path=workspace / "trace.jsonl", max_steps=20, max_tokens_per_day=100_000)
run_state = load_state(state_dir, "2026-06-07")
graph = make_graph(workspace, args, FakeModel(alert=True))

# Interrupts: the day stops at the approval node and says what it's waiting for
# print(run_or_resume_day(graph, "2026-06-07", state_dir, run_state))
# saved = graph.get_state(thread("2026-06-07"))
# print(saved.next, saved.interrupts[0].value)

# Approval Decisions: a yes resumes the paused day, and the alert is sent
# print(run_or_resume_day(graph, "2026-06-07", state_dir, run_state, resume=True))
# print((state_dir / "alerts.jsonl").read_text())
