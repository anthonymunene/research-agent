# research-agent

A multi-agent research assistant that searches the web, reads sources, and produces
cited reports — built on the [Model Context Protocol](https://modelcontextprotocol.io)
and the [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk), with an
evaluation harness treated as a first-class deliverable, not an afterthought.

> **Status: Phase 0 — scaffolding.** This repo is built in public. Nothing here is
> polished yet; the [build log](docs/adr/) records every design decision as it's made.

## What this will be

- **An orchestrated agent team:** an orchestrator delegating to researcher, analyst,
  and writer subagents via the Claude Agent SDK's subagent primitives.
- **MCP-native tools:** web search and fetch-and-extract exposed as an MCP server,
  usable by this agent or any MCP client.
- **Evaluated, not vibes-checked:** a graded eval set of research tasks with
  LLM-as-judge scoring. Results will be published in this README and regression-gate
  changes.
- **Hardened for untrusted content:** web pages are attacker-controlled input;
  prompt-injection defences are architectural, not conversational.
- **Built twice:** after MVP, the orchestration layer gets ported to LangGraph and
  both implementations run the same eval set — the comparison ships as an ADR.

The full phased plan is in [docs/BRIEF.md](docs/BRIEF.md).

## Getting started

Requires Python 3.13+, [uv](https://docs.astral.sh/uv/), and an Anthropic API key.

```bash
uv sync
cp .env.example .env   # add your ANTHROPIC_API_KEY
uv run python examples/hello_agent.py
```

## Eval results

_No results yet — the eval harness lands in Phase 3. This section will hold the
scored results table and the regression baseline._

## Build log

Design decisions are recorded as ADRs in [docs/adr/](docs/adr/), starting with
[0001 — stack choice](docs/adr/0001-stack-mcp-claude-agent-sdk.md).

## License

[MIT](LICENSE)
