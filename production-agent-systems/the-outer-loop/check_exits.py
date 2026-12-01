"""Check run_range's exits with the fake model, so it makes no API calls.

The calls share one test folder, at 1,050 tokens per day, so each one starts
where the one before it left off. The last one uses a model that can't be
reached.

Run it from this folder, starting from an empty test folder each time:
    rm -rf test_exits && python check_exits.py
"""

from pathlib import Path

from agent import AgentConfig
from fake_model import FakeModel
from runner import run_range

workspace = Path("test_exits")
config = AgentConfig(model="fake", workspace=workspace, trace_path=workspace / "trace.jsonl")

# Exit Criteria: four calls on the same folder, at 1,050 tokens per day
# TODO:
# - Run June 1 to 3, then June 1 to 5, printing why each call stopped
# - Run June 1 to 9 with a total budget of 7,000 tokens, printing why it stopped
# - Run June 1 to 9 with a model that can't be reached
