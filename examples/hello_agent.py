"""Phase 0 smoke test: verifies the Claude Agent SDK is installed and authenticated.

Usage:
    uv run python examples/hello_agent.py

Reads ANTHROPIC_API_KEY from the environment (set it in .env and `source` it,
or export it directly).
"""

import asyncio

from claude_agent_sdk import ClaudeAgentOptions, query


async def main() -> None:
    options = ClaudeAgentOptions(model="claude-opus-4-8")
    async for message in query(
        prompt="In one sentence, confirm you can hear me and say which model you are.",
        options=options,
    ):
        print(message)


if __name__ == "__main__":
    asyncio.run(main())
