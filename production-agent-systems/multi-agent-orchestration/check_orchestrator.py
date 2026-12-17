"""Checks for the orchestrator's parts: its policy, its context measure, its tool, and its subagents.

Each block names the part it checks, and its TODO lines say what to write.
Earlier blocks keep running, so a later change that breaks an earlier part
shows up right away. The fake model stands in for the real one, so these
checks make no API calls.

Run it from this folder, starting from an empty test folder each time:
    rm -rf test_orch && python check_orchestrator.py
"""

from pathlib import Path

import tools
from agent import AgentConfig
from fake_model import FakeModel
from orchestrator import DELEGATE_SCHEMA, REVIEW_POLICY, context_stats, run_orchestrator
from tracing import write_event

workspace = Path("test_orch")
workspace.mkdir(parents=True, exist_ok=True)

# Read-Only Reviews: the rule REVIEW_POLICY gives each of the monitor's tools
# TODO:
# - For each schema in tools.tool_schemas(), print the tool's name and its rule, using "ask" when it has none

# Measuring Context: a made-up trace with two agents, read back with context_stats
trace = workspace / "trace.jsonl"
# TODO:
# - Write two model_call events for run_id "a", step 1 with 1200 input tokens and step 2 with 3400
# - Write one model_call event for run_id "b", step 1 with 2100 input tokens
# - Print context_stats for the whole trace, then for the lines after the first two

# Delegation as a Tool: the schema the orchestrator sends with every model call
# TODO:
# - Print the tool's name and its list of required parameters

# Subagents: an orchestrator run with the fake model, delegating two days
config = AgentConfig(model="fake", workspace=workspace, trace_path=workspace / "orch_trace.jsonl",
                     max_steps=20, policy=dict(REVIEW_POLICY))
# TODO:
# - Run the orchestrator on "Review 2026-06-08 and 2026-06-09." with FakeModel(days=["2026-06-08", "2026-06-09"]), into result
# - Print the answer, the stop reason, and the total tokens
# - Print config.max_steps, then context_stats for the orchestrator's trace from line 0
