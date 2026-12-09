### TL;DR

- Register a local Python MCP server with GitHub Copilot in VS Code.
- Use one tool to test what an agent should do when an owned QA workflow reports a verification checkpoint.
- Run a real MCP protocol smoke test without signing in to Copilot.
- The demo uses synthetic inputs and performs no browser or CAPTCHA-solving operations.

## Introduction

When a coding agent runs a QA workflow, it needs a clear signal for when to stop and ask a person for help. This example gives VS Code Copilot a small MCP tool that returns that decision as structured data. [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=vscode-copilot-mcp-server-example&utm_content=repository-readme) is relevant to separate, explicitly authorized CAPTCHA QA workflows; it is not a built-in Copilot tool and the example does not call it.

## Install and test the MCP server

Use Python 3.10 or newer. These shell commands are for macOS and Linux. On Windows, use the virtual environment's `Scripts/python.exe` in both the shell and MCP configuration.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python smoke.py
```

The smoke test launches the server over stdio, discovers the tool, checks both supported scenarios, and rejects invalid inputs.

## Connect GitHub Copilot in VS Code

Open the folder in VS Code and review the server command in the workspace configuration before starting it. The [VS Code workspace MCP setup](https://code.visualstudio.com/docs/agent-customization/mcp-servers) describes how to start a configured server and enable its tools in Chat. A Copilot-enabled environment is required for this UI step; the smoke test does not exercise it.

Ask Copilot: “Use the `check_qa_page` tool with the `checkpoint` fixture, and tell me what action it recommends.”

The fixture returns `needs_human` and `stop_and_notify`. Treat this as the end of the automated step, with no retry or external request.

## FAQ

### Does the tool open a live page?

No. It maps a named synthetic case to a fixed status so you can test the agent's decision in isolation.

### Is a Copilot account needed for the test?

No. Only the VS Code Chat walkthrough requires a working Copilot setup.

### Is a CAPTCHA solving service required?

No. The demo does not send data to [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=vscode-copilot-mcp-server-example&utm_content=repository-readme) or any other CAPTCHA service.

### Is this an official GitHub Copilot integration?

No. It is a standalone example using VS Code's documented MCP configuration.
