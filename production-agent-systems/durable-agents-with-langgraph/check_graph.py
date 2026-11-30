"""Checks for the graph's parts: its state, nodes and edges, stop rules, and checkpoints.

Uncomment one block at a time as you reach it. Earlier blocks keep running,
so a later change that breaks an earlier part shows up right away. The fake
model stands in for the real one, so these checks make no API calls.

Run it from this folder, starting from an empty test folder each time:
    rm -rf test_graph && python check_graph.py
"""

import argparse
from pathlib import Path

from agent import AgentConfig
from fake_model import FakeModel
from graph_agent import DayState, build_graph, make_graph, thread

workspace = Path("test_graph")
first = {"day": "2026-06-01", "messages": [{"role": "user", "content": "Process 2026-06-01."}],
         "decisions": {}, "steps": 0, "input_tokens": 0, "output_tokens": 0}

# Graph State: the keys of a day's state, and how an update to messages is merged
# print(list(DayState.__annotations__))
# print(DayState.__annotations__["messages"])

# Nodes and Edges: the compiled graph's nodes, with no checkpointer yet
# config = AgentConfig(model="fake", workspace=workspace, trace_path=workspace / "trace.jsonl")
# graph = build_graph(config, FakeModel(), None)
# print(list(graph.get_graph().nodes))

# Stop Rules: one day through the graph, ending on the model's final answer
# result = graph.invoke(first)
# print(result["steps"], result["input_tokens"] + result["output_tokens"], result["messages"][-1]["content"])

# Checkpointers: the graph make_graph builds, and the database file it opens
# args = argparse.Namespace(model="fake", trace_path=workspace / "trace.jsonl", max_steps=20, max_tokens_per_day=100_000)
# (workspace / "state").mkdir(parents=True, exist_ok=True)
# graph = make_graph(workspace, args, FakeModel())
# print(type(graph.checkpointer).__name__, (workspace / "state" / "checkpoints.sqlite").exists())

# Threads: run a day on its thread, then read it back through a new connection
# print(thread("2026-06-01"))
# make_graph(workspace, args, FakeModel()).invoke(first, thread("2026-06-01"), durability="sync")
# saved = make_graph(workspace, args, FakeModel()).get_state(thread("2026-06-01"))
# print(saved.values["steps"], saved.next, saved.values["messages"][-1]["content"])
