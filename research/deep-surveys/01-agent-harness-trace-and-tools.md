# Deep Survey 01: Coding Agent Internals, Trace Dissection & MCP Tool Ergonomics

## Verified Local Sources
- `raw-material/assignments/fall2026/week1/assignment.md` (Trace Dissection of a Real Claude Code Session)
- `raw-material/assignments/fall2026/week2/assignment.md` (Build an MCP Server for a Third-Party API)
- `analysis/why-ladder/coding-agent-loop-and-trace-dissection.json`
- `analysis/why-ladder/mcp-tool-ergonomics-and-oauth.json`

## Evidence-Pinned Findings
1. **Harness Transparency Over Chat Guessing (`week1/assignment.md`):** CS146S Fall 2026 opens Day 1 by placing Claude Code behind a local `mitmweb` reverse proxy (`POST /v1/messages`) to dissect system blocks, mid-turn `<system-reminder>` injections, exact tool inventories (built-in vs. MCP vs. deferred), and multi-turn error recovery. Students must tag every claim `[OBSERVED]` vs. `[INFERRED]` and sanitize secrets (`.env`, headers, tool outputs).
2. **Agent Ergonomics Over Raw API Plumbing (`week2/assignment.md`):** Because a coding agent sees only tool schemas, docstrings, and return payloads, Week 2 enforces five design rules:
   - Constraints in typed schemas (`Literal[...]`), never contradicting prose.
   - Shaped minimal outputs instead of raw vendor JSON dumps.
   - Structured retryable vs. non-retryable error payloads instead of Python tracebacks.
   - Chaining docstrings naming where IDs originate.
   - Write-tool brakes (`readOnlyHint`, `dry_run`) plus cached silent OAuth 2.0 refresh with no browser popups mid-call.

## Evidence Boundaries
Directly verified from Fall 2026 Weeks 1–2 assignment specs in `raw-material/assignments/fall2026/`. Does not disclose any proprietary Anthropic system prompt text.
