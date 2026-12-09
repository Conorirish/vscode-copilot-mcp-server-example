from typing import Literal

from mcp.server.fastmcp import FastMCP

server = FastMCP("local-qa-checkpoint")
SAMPLES = {"clear": "ready", "checkpoint": "needs_human"}


@server.tool()
def check_qa_page(fixture: Literal["clear", "checkpoint"]) -> dict[str, str]:
    """Inspect a local synthetic QA case; never connects to a website."""
    status = SAMPLES[fixture]
    return {"status": status, "next_action": "stop_and_notify" if status == "needs_human" else "continue_local_test"}


if __name__ == "__main__":
    server.run(transport="stdio")
