# ADR 0001 — Build on MCP + Claude Agent SDK; port orchestration to LangGraph after MVP

- **Status:** Accepted
- **Date:** 2026-07-04

## Context

This project needs a production stack for a multi-agent research assistant. The
candidates were: (a) MCP + Claude Agent SDK, (b) LangGraph-first, (c) framework-
agnostic from scratch on raw API calls, (d) OpenAI Agents SDK.

Relevant state of the ecosystem (mid-2026):

- **MCP is the consolidated standard for tool/context integration** — governed by
  the Linux Foundation's Agentic AI Foundation since December 2025, ~97M monthly
  SDK downloads, first-party support across Anthropic, OpenAI, Google, and
  Microsoft tooling. An MCP server built here works with any MCP client, including
  local models.
- **The harness model converged on the Agent SDK's primitives.** Subagents, hooks,
  and skills appeared first in the Claude Agent SDK; OpenAI's April 2026 Agents SDK
  overhaul and Microsoft Agent Framework 1.0 adopted the same shapes. Learning this
  stack teaches the converged model, not a vendor quirk.
- **Practitioner consensus favours thin harnesses + open standards** (12-factor
  agents; Anthropic's harness-engineering posts) over heavyweight orchestration
  frameworks, except for regulated, audit-heavy stateful workflows — which is
  exactly LangGraph's niche.

## Decision

1. **Tools are MCP servers** (Phase 1: web search + fetch/extract). Nothing
   tool-shaped gets hard-wired into the agent.
2. **The harness is the Claude Agent SDK** — orchestrator + subagents, with
   context isolation per subagent.
3. **After MVP, the orchestration layer is ported to LangGraph** and both
   implementations run the same eval set. The comparison ships as an ADR. This
   keeps the project honest about framework trade-offs instead of taking the
   thin-harness consensus on faith.

## Consequences

- The eval harness (Phase 3) must be implementation-agnostic — it scores report
  quality against the task rubric, not harness internals — or the Phase 5
  comparison is meaningless.
- Frontier-model API spend is accepted as a project cost; cheap pipeline steps
  (triage, extraction) get routed to smaller models as a Phase 4 cost-control
  exercise, not prematurely.
- Skills learned transfer: MCP servers outlive any harness choice, and the
  subagent/hook vocabulary now spans every major vendor SDK.
