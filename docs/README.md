# Walter

The first working part is a text conversation in a terminal. It uses one cloud request per approved message. Tools, project files, web search and persistent memory are outside this build.

## Run

From the Open-Walter project root in PowerShell, use Python 3.11 or newer.

```powershell
python -m pip install -r requirements.txt
python -m walter
```

Walter asks for the full HTTPS Chat Completions URL, model ID and a hidden API key. Use a provider and model that support bearer authentication and JSON object mode. For example, an endpoint might look like `https://your-provider.example/v1/chat/completions`. This example is a placeholder. You can also set `WALTER_API_URL`, `WALTER_MODEL` and `WALTER_API_KEY` in the process environment. Keep keys out of project files.

At the send prompt, press `p` to see all outgoing messages, `y` to approve, or Enter to decline. The provider receives the system instructions, earlier successful turns since the last reset and your new message. Use `/reset` to clear local conversation history and `/exit` to quit. Ctrl+C stops the local session. A request already sent may still complete remotely.

## Read the loop

Start with [Orchestrator.turn](../walter/core.py). It builds context, asks for approval, calls the [model provider](../walter/provider.py) and accepts only an answer or a clarification. Both return control to the [terminal](../walter/__main__.py). A follow-up uses the same history. Failed requests leave it unchanged.

## Check without a key

```powershell
python -m unittest discover -s tests -v
```

The tests use simulated HTTP responses. They check conversation flow and request handling, not a live model’s accuracy.
