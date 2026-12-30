"""Run from the project directory with python -m walter."""

import asyncio
from getpass import getpass
import json
import os

import httpx

from .core import Messages, ModelError, Orchestrator
from .provider import ChatProvider


def approve(provider: ChatProvider, messages: Messages) -> bool:
    print(f"\nDestination: {provider.url}  |  Model: {provider.model}")
    print(f"Includes Walter's instructions and {(len(messages) - 2) // 2} prior turns.")
    print("New message:", json.dumps(messages[-1]["content"], ensure_ascii=False))
    choice = input("Send? [y/N] or [p]review all messages: ").strip().lower()
    if choice == "p":
        print(json.dumps(messages, indent=2, ensure_ascii=False))
        choice = input("Send? [y/N] ").strip().lower()
    return choice in ("y", "yes")


async def chat(provider: ChatProvider):
    agent = Orchestrator(provider)
    print("Walter | Text only. /reset clears this chat. /exit quits.")
    while True:
        question = input("\nYou > ").strip()
        if not question:
            continue
        if question == "/exit":
            return
        if question == "/reset":
            agent.history.clear()
            print("Chat cleared.")
            continue
        try:
            reply = await agent.turn(question, lambda messages: approve(provider, messages))
        except ModelError as error:
            print(f"Walter > {error} Chat unchanged.")
            continue
        except asyncio.CancelledError:
            print("Stopped. Any request already sent may still finish at the provider.")
            raise
        if reply is None:
            print("Not sent.")
        else:
            label = "Walter asks" if reply.kind == "clarify" else "Walter"
            print(f"{label} > {reply.text}")


async def main():
    url = os.getenv("WALTER_API_URL") or input("Full Chat Completions URL: ").strip()
    model = os.getenv("WALTER_MODEL") or input("Model ID: ").strip()
    key = os.getenv("WALTER_API_KEY") or getpass("API key (hidden): ")
    async with httpx.AsyncClient() as client:
        try:
            provider = ChatProvider(client, url, model, key)
        except (ValueError, httpx.InvalidURL):
            print("Check your HTTPS endpoint, model ID and API key. Nothing was sent.")
            return
        await chat(provider)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, EOFError):
        print("\nSession ended.")
