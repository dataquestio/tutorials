"""A stand-in for the model client, so checks can run without spending tokens.

The graph's model node only reads a few things from a model response: the
message's content and tool_calls, and the token counts in usage. The small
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
    """Answers every request with "Day processed." and 1,050 tokens.

    fail=True raises ConnectionError instead. alert=True makes the first answer
    of a day a send_alert tool call, and every later answer "Day processed."
    """

    def __init__(self, fail=False, alert=False):
        self.fail = fail
        self.alert = alert
        # The model node calls client.chat.completions.create(...), so both of
        # these attributes point back to this object.
        self.chat = self
        self.completions = self

    def create(self, **request):
        if self.fail:
            raise ConnectionError("The model API couldn't be reached.")
        usage = FakeUsage(1000, 50)
        # A day's conversation starts with two messages: the system prompt and the task.
        if self.alert and len(request["messages"]) == 2:
            args = {"message": "M7.6 earthquake, not yet reviewed.", "event_ids": ["us7000srb1"]}
            return FakeResponse(FakeMessage(None, [FakeToolCall("call_1", "send_alert", args)]), usage)
        return FakeResponse(FakeMessage("Day processed."), usage)
