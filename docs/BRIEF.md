# Project Brief — Research Agent

A multi-agent system that conducts research on a topic, analyses and synthesises
findings, and produces a structured, cited report — with follow-up Q&A.

This brief is the successor to an earlier local-LLM capstone stub, rescoped for a
production stack: **MCP for tools, the Claude Agent SDK for the harness**, and an
eval harness as a first-class deliverable.

## What it does

- Search the web and fetch/extract source content (via an MCP server built here)
- Delegate gathering, analysis, and writing to specialised subagents
- Produce structured reports with citation management and executive summaries
- Answer follow-up questions grounded in the gathered sources

## Phases

### Phase 1 — MCP fundamentals
- [ ] MCP server exposing `web_search` and `fetch_extract` tools
- [ ] Wired into Claude clients and into the Agent SDK programmatically
- [ ] Tool descriptions treated as prompt engineering (ADR)

### Phase 2 — Agent core
- [ ] Orchestrator + researcher / analyst / writer subagents on the Agent SDK
- [ ] Context engineering: compaction, subagent context isolation, just-in-time
      retrieval of long documents
- [ ] Structured report output (schema-constrained)

### Phase 3 — Evals & observability
- [ ] Eval set of 50–100 graded research tasks (growing toward 200)
- [ ] LLM-as-judge grading; frontier judge vs local judge agreement measured
- [ ] Step-level tracing of tool calls
- [ ] Results table published in the README; changes regression-gated

### Phase 4 — Guardrails & MVP
- [ ] Prompt-injection hardening ("lethal trifecta" analysis: private data +
      untrusted web content + external actions)
- [ ] Architectural (not conversational) guardrails; tool permissioning
- [ ] Cost controls: per-run token budgets, model routing for cheap steps
- [ ] **MVP ships**

### Phase 5 — LangGraph port & comparison
- [ ] Orchestration layer ported to LangGraph (same MCP tools, same eval set)
- [ ] Both implementations scored on the eval set; comparison published as an ADR

## Report shape (target)

```markdown
# Research Report: {topic}

## Executive Summary
## Key Findings
## Analysis
## Conclusions
## Sources  (every claim traceable to a fetched source)
```

## Non-goals (for now)

Academic-paper ingestion, multi-language research, and a web UI are extension
ideas, not MVP scope.
