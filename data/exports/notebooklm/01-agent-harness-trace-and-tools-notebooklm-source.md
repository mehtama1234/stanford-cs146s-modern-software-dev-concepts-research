# stanford-cs146s-modern-software-dev-concepts-research — Why does inspecting raw HTTP traces and tool schemas beat guessing at chat prompts?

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

---

# Why does inspecting raw HTTP traces and tool schemas beat guessing at chat prompts?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** hidden, wire, shapes, errors, brakes

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** When a coding helper goes off track, why is reading raw wire notes and clean tool shapes better than rewriting chat replies?

A chat screen hides the long notes, tool shapes, and reminders sent over the wire on every turn. Raw service dumps and crash traces stall the helper cold. Inspecting real wire steps, shaping tool inputs and errors clearly, and putting brakes on writes keep the loop reliable.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** CS146S Weeks 1–2 replace black-box prompting with reverse-proxy HTTP trace dissection (mitmweb) and agent-ergonomic MCP contracts (typed Literal schemas, shaped outputs, structured retryable errors, write brakes, and silent OAuth refresh).
2. **Why it helps:** Reading exact request payloads separates harness scaffolding bugs from model errors, while typed schemas and structured errors give the loop concrete recovery paths without flooding context or crashing on tracebacks.
3. **Why that matters:** It removes the information bottleneck at both the prompt and tool boundaries—making invisible control injections visible and turning opaque API failures into actionable structured signals.
4. **Simple picture:** A pilot checks the flight-data recorder and uses notched cockpit switches with red safety covers instead of guessing from a passenger's story after landing.
5. **What would disprove it:** If raw JSON dumps, Python tracebacks, and uninspected system prompts produced the same multi-turn recovery rate and token usage as trace-audited ergonomic MCP tools, harness ergonomics would not matter.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A kitchen order ticket with checkboxes for valid toppings and clear out-of-stock notes instead of a blank slip and silent walk-outs.
- **Where the analogy breaks:** A human cook can step out and ask a waiter to clarify an odd order, whereas a long-running MCP server cannot open an interactive browser mid-call and must handle OAuth refresh and errors programmatically.
- **Boundary / counterexample:** Raw HTTP captures contain credentials and private code from tool results and must be sanitized before sharing or committing.
- **Transfer puzzle:** A data team wraps its warehouse API for an internal assistant using free-text flags, 400-column raw JSON dumps, and raw HTTP 401 exceptions when tokens expire. *Which four interface fixes stop the assistant from looping and stalling?*
  - *Strong answer:* Specifies typed enum/Literal schemas, shaped minimal outputs, structured retryable vs. fatal errors, write brakes, and cached silent OAuth refresh.
  - *Common misconception:* Assumes adding longer prose instructions to the system prompt fixes raw JSON dumps and crashing exceptions.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Reverse-Proxy Trace Dissection (mitmweb)** (recording raw wire notes between harness and model), **MCP Agent Ergonomics & Silent OAuth** (notched tool shapes, structured errors, write brakes, and quiet sign-in renewal)
- **Source:** `research/deep-surveys/01-agent-harness-trace-and-tools.md` (SHA-256: `9f89d4084544ee09…`)
- **What proof does not establish:** Synthesizes inspected local course assignments, syllabus metadata, and pinned 2025-2026 empirical citations; does not claim live proprietary telemetry beyond cited sources.
