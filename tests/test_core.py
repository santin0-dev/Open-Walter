"""Run with python -m unittest discover -s tests. No provider account required."""

import asyncio
import json
import unittest
from unittest.mock import AsyncMock, patch

import httpx

from walter.__main__ import chat
from walter.core import ModelError, Orchestrator, Reply, parse_reply
from walter.provider import ChatProvider


URL = "https://model.invalid/v1/chat/completions"


def response(kind, text):
    content = json.dumps({"kind": kind, "text": text})
    return httpx.Response(200, json={"choices": [
        {"finish_reason": "stop", "message": {"content": content}}
    ]})


class LoopTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.requests = []
        self.responses = []

        def serve(request):
            self.requests.append(request)
            return self.responses.pop(0)

        client = httpx.AsyncClient(transport=httpx.MockTransport(serve))
        self.addAsyncCleanup(client.aclose)
        self.provider = ChatProvider(client, URL, "test-model", "test-key")
        self.agent = Orchestrator(self.provider)

    async def test_clarification_and_follow_up(self):
        self.responses = [
            response("clarify", "Which revision?"),
            response("answer", "The difference is 20 ms."),
        ]
        first = await self.agent.turn("1220 minus 1200. What units?", bool)
        self.assertEqual(first, Reply("clarify", "Which revision?"))
        second = await self.agent.turn("Revision 2 uses ms.", bool)
        self.assertEqual(second.text, "The difference is 20 ms.")
        body = json.loads(self.requests[1].content)
        self.assertEqual([m["role"] for m in body["messages"]],
                         ["system", "user", "assistant", "user"])
        self.assertIn("Which revision?", body["messages"][2]["content"])
        self.assertEqual(body["model"], "test-model")
        self.assertNotIn("tools", body)
        self.assertNotIn("test-key", str(body))

    async def test_decline_and_empty_input_send_nothing(self):
        for question in ("private note", "   "):
            self.assertIsNone(await self.agent.turn(question, lambda _: False))
        self.assertEqual(self.requests, [])
        self.assertEqual(self.agent.history, [])

    async def test_rejected_responses_are_not_retried_or_saved(self):
        self.responses = [
            httpx.Response(429, text="private error"),
            httpx.Response(307, headers={"location": "https://other.invalid"}),
            httpx.Response(200, json={"choices": []}),
            httpx.Response(200, json={"choices": [{"finish_reason": "length", "message": {}}]}),
            response("tool_call", "run something"),
        ]
        for n in range(1, 6):
            with self.assertRaises(ModelError) as error:
                await self.agent.turn("question", bool)
            self.assertNotIn("private error", str(error.exception))
            self.assertEqual(len(self.requests), n)
            self.assertEqual(self.agent.history, [])

    async def test_cancellation_and_timeout_preserve_context(self):
        self.responses = [response("answer", "Earlier finding")]
        await self.agent.turn("First", bool)
        before = self.agent.history.copy()
        with patch.object(self.provider.client, "post", new_callable=AsyncMock) as post:
            post.side_effect = [httpx.ReadTimeout("timeout"), asyncio.CancelledError()]
            with self.assertRaises(ModelError):
                await self.agent.turn("Second", bool)
            with self.assertRaises(asyncio.CancelledError):
                await self.agent.turn("Third", bool)
        self.assertEqual(self.agent.history, before)

    async def test_terminal_recovers_after_error_and_reset(self):
        self.responses = [httpx.Response(401), response("answer", "OK"), response("answer", "Done")]
        entries = ["one", "y", "two", "p", "y", "/reset", "three", "y", "/exit"]
        with patch("builtins.input", side_effect=entries), patch("builtins.print") as output:
            await chat(self.provider)
        self.assertIn("HTTP 401", str(output.call_args_list))
        self.assertNotIn("test-key", str(output.call_args_list))
        for request in self.requests:
            self.assertEqual(len(json.loads(request.content)["messages"]), 2)

    def test_reject_bad_output(self):
        for raw in ('bad', '[]', '{}', '{"kind":"answer","text":" "}',
                    '{"kind":"answer","text":"x","action":"execute"}'):
            with self.assertRaises(ModelError):
                parse_reply(raw)

    def test_reject_unsafe_endpoints(self):
        for url in ("http://model.invalid", URL + "?key=secret", "https://user:pass@model.invalid"):
            with self.assertRaises(ValueError):
                ChatProvider(self.provider.client, url, "test", "key")
