"""Checks for the runner's parts: the clock, state, the day's task, and the approver.

Each block names the part it checks, and its TODO lines say what to write.
Earlier blocks keep running, so a later change that breaks an earlier function
shows up right away.

Run it from this folder, starting from an empty test folder each time:
    rm -rf test_state && python check_parts.py
"""

from pathlib import Path

import permissions
from agent import DEFAULT_POLICY
from runner import build_day_task, load_state, next_day, queue_for_human, save_state


# Simulated Clocks: the clock's tick, and comparing days
# TODO:
# - Print the day after 2026-06-30 and the day after 2026-12-31
# - Print whether 2026-08-31 comes before 2026-09-01
# - Print whether 2026-9-30 comes before 2026-10-1, written without zero padding

# Persistent State: load a fresh state
# TODO:
# - Load the state from test_state, starting at 2026-06-01, into a variable named state
# - Print it

# Atomic Writes: save a change and load it back
# TODO:
# - Mark 2026-06-01 done in state and move its current day to 2026-06-02
# - Save state to test_state
# - Assert that loading test_state gives back the same state
# - Print a line saying the round trip worked

# Fresh Context per Run: the task for June 7, from an 18-line sample log
folder = Path("test_day_task")
folder.mkdir(exist_ok=True)
lines = [f"note {n}" for n in range(1, 19)]
(folder / "progress.md").write_text("\n".join(lines), encoding="utf-8")
done = ["2026-06-01", "2026-06-02", "2026-06-03", "2026-06-04", "2026-06-05", "2026-06-06"]
sample = {"current_day": "2026-06-07", "completed_days": done, "tokens_used_total": 0, "pending_approvals": []}
# TODO:
# - Print the task for 2026-06-07 built from sample and folder

# Closures: an alert request through your approver, with nobody watching and no model
queued = {"current_day": "2026-06-07", "completed_days": [], "tokens_used_total": 0, "pending_approvals": []}
# TODO:
# - Point permissions.APPROVER at queue_for_human for queued and 2026-06-07
# - Print the policy's decision for a send_alert request
# - Print the queued requests
