"""A stand-in for the model client, so checks can run without spending tokens.

run_agent and run_orchestrator only read a few things from a model response:
the message's content and tool_calls, and the token counts in usage. The small
classes below build a response with exactly those attributes.
"""

import json


class FakeFunction:
    def __init__(self, name, arguments):
        self.name = name
        self.arguments = arguments


class FakeToolCall:
    def __init__(self, call_id, name, args):
        self.id = call_id
        self.function = FakeFunction(name, json.dumps(args))


class FakeMessage:
    def __init__(self, content, tool_calls=None):
        self.content = content
        self.tool_calls = tool_calls


class FakeUsage:
    def __init__(self, prompt_tokens, completion_tokens):
        self.prompt_tokens = prompt_tokens
        self.completion_tokens = completion_tokens


class FakeChoice:
    def __init__(self, message):
        self.message = message


class FakeResponse:
    def __init__(self, message, usage):
        self.choices = [FakeChoice(message)]
        self.usage = usage


class FakeModel:
    """Answers like a model that reviews one day per subagent.

    A request that offers only the delegate tool comes from the orchestrator.
    Its first answer delegates one review for each day in days, and its next
    answer combines the reports. Any other request comes from a subagent, which
    answers at once. Each request counts 1,000 prompt tokens per message in the
    conversation, plus 50 output tokens, so a longer conversation costs more.
    """

    def __init__(self, days=()):
        self.days = list(days)
        # The code calls client.chat.completions.create(...), so both of
        # these attributes point back to this object.
        self.chat = self
        self.completions = self

    def create(self, **request):
        messages = request["messages"]
        usage = FakeUsage(1000 * len(messages), 50)
        tool_names = [tool["function"]["name"] for tool in request["tools"]]
        if tool_names == ["delegate"]:
            if len(messages) == 2 and self.days:
                calls = [FakeToolCall(f"call_{i}", "delegate", {"instructions": f"Review {day}."})
                         for i, day in enumerate(self.days, start=1)]
                return FakeResponse(FakeMessage(None, calls), usage)
            reports = [m for m in messages if isinstance(m, dict) and m["role"] == "tool"]
            return FakeResponse(FakeMessage(f"Combined {len(reports)} reports."), usage)
        return FakeResponse(FakeMessage(f"Report for: {messages[1]['content']}"), usage)
