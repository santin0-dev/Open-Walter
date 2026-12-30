"""One conversation. No I/O beyond the supplied provider and approval callback."""

import json
from collections.abc import Callable
from dataclasses import dataclass
from typing import Literal, Protocol

SYSTEM = """You are Walter, a concise engineering collaborator.
Answer the user's question directly. Distinguish evidence from assumptions.
Ask one focused question if a missing detail would materially change the answer.
Use previous answers and failed attempts. Do not repeat a failed fix without new evidence.
You have only this conversation. You cannot inspect files, browse, run code or act on devices.
Never claim to have done so. Say what you cannot verify.
Respond with a single JSON object with exactly two fields:
"kind" ("answer" or "clarify") and "text" (the message to the user)."""

Messages = list[dict[str, str]]


class ModelError(Exception):
    """A failed request or invalid model reply, safe to show in the UI."""


class Provider(Protocol):
    async def complete(self, messages: Messages) -> str: ...


@dataclass(frozen=True)
class Reply:
    kind: Literal["answer", "clarify"]
    text: str


def parse_reply(raw: str) -> Reply:
    try:
        data = json.loads(raw)
    except ValueError:
        raise ModelError("Walter received invalid JSON.") from None
    if (
        not isinstance(data, dict)
        or data.keys() != {"kind", "text"}
        or data["kind"] not in ("answer", "clarify")
        or not isinstance(data["text"], str)
        or not data["text"].strip()
    ):
        raise ModelError("Expected an answer or a clarification with non-empty text.")
    return Reply(data["kind"], data["text"].strip())


class Orchestrator:
    def __init__(self, provider: Provider):
        self.provider = provider
        self.history: Messages = []

    async def turn(self, question: str, approve: Callable[[Messages], bool]) -> Reply | None:
        if not question.strip():
            return None

        user = {"role": "user", "content": question.strip()}
        messages = [{"role": "system", "content": SYSTEM}, *self.history, user]
        if not approve(messages):
            return None

        raw = await self.provider.complete(messages)
        reply = parse_reply(raw)

        # Only commit a complete turn. A clarification stays in context for the next input.
        self.history.extend([user, {"role": "assistant", "content": raw}])
        return reply
