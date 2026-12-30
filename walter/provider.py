"""One configurable Chat Completions endpoint. No automatic retries or redirects."""

import asyncio

import httpx

from .core import Messages, ModelError


class ChatProvider:
    def __init__(self, client: httpx.AsyncClient, url: str, model: str, key: str):
        endpoint = httpx.URL(url)
        if (endpoint.scheme != "https" or not endpoint.host or endpoint.userinfo
                or endpoint.query or endpoint.fragment):
            raise ValueError("Use an HTTPS endpoint without credentials, query or fragment.")
        if not model.strip() or not key.strip() or not key.isascii() or not key.isprintable():
            raise ValueError("A model ID and a valid API key are required.")
        self.client = client
        self.url = endpoint
        self.model = model
        self._key = key.strip()

    async def complete(self, messages: Messages) -> str:
        body = {"model": self.model, "messages": messages,
                "response_format": {"type": "json_object"}}
        try:
            async with asyncio.timeout(60):
                response = await self.client.post(
                    self.url, json=body, follow_redirects=False,
                    headers={"Authorization": f"Bearer {self._key}"},
                    timeout=httpx.Timeout(60, connect=10),
                )
        except (TimeoutError, httpx.TimeoutException):
            raise ModelError("Timed out. The provider may have received the request.") from None
        except httpx.RequestError:
            raise ModelError("Connection failed. Delivery is unconfirmed.") from None

        if not response.is_success:
            reason = {
                400: "Check the model ID and JSON mode support.",
                401: "Check your API key.",
                403: "Check access to the model.",
                404: "Check the endpoint and model ID.",
                429: "Rate limit or quota reached.",
            }.get(response.status_code, "The provider did not complete the request.")
            raise ModelError(f"HTTP {response.status_code}. {reason}")

        try:
            choice = response.json()["choices"][0]
            message = choice["message"]
            if choice.get("finish_reason") != "stop" or message.get("tool_calls"):
                raise ModelError("The model did not finish a text reply. No action was taken.")
            text = message["content"]
            if not isinstance(text, str):
                raise ModelError("The model returned no text.")
            return text
        except (ValueError, KeyError, IndexError, TypeError, AttributeError):
            raise ModelError("Unexpected response from the provider.") from None
