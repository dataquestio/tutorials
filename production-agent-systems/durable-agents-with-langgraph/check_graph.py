"""Checks for the graph's parts: its state, nodes and edges, stop rules, and checkpoints.

Each block names the part it checks, and its TODO lines say what to write.
Earlier blocks keep running, so a later change that breaks an earlier part
shows up right away. The fake model stands in for the real one, so these
checks make no API calls.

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

# Graph State: the keys of a day's state, and the reducer on messages
# TODO:
# - Print the list of keys in DayState.__annotations__
# - Print the annotation on messages

# Nodes and Edges: the compiled graph's nodes, with no checkpointer yet
config = AgentConfig(model="fake", workspace=workspace, trace_path=workspace / "trace.jsonl")
# TODO:
# - Build the graph from config and FakeModel(), with no checkpointer, into a variable named graph
# - Print the list of the graph's nodes

# Stop Rules: one day through the graph, ending on the model's final answer
# TODO:
# - Run graph from first and keep the final state as result
# - Print the day's steps, its total tokens, and its last message's content

# Checkpointers: the graph make_graph builds, and the database file it opens
args = argparse.Namespace(model="fake", trace_path=workspace / "trace.jsonl", max_steps=20, max_tokens_per_day=100_000)
(workspace / "state").mkdir(parents=True, exist_ok=True)
# TODO:
# - Build the graph with make_graph, args, and FakeModel(), into graph
# - Print the class name of the graph's checkpointer and whether state/checkpoints.sqlite exists

# Threads: run a day on its thread, then read it back through a new connection
# TODO:
# - Print the config thread builds for 2026-06-01
# - Run graph from first on that thread, saving each step before the next
# - Build a second graph with make_graph, then print the day's saved steps, next, and last message
