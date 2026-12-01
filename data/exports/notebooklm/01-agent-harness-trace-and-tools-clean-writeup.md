# Why does inspecting raw HTTP traces and tool schemas beat guessing at chat prompts? — Clean Companion Writeup

> **Domain:** `stanford-cs146s-modern-software-dev-concepts-research` · **Fundamental Limit:** `information` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** When a coding helper goes off track, why is reading raw wire notes and clean tool shapes better than rewriting chat replies?

A chat screen hides the long notes, tool shapes, and reminders sent over the wire on every turn. Raw service dumps and crash traces stall the helper cold. Inspecting real wire steps, shaping tool inputs and errors clearly, and putting brakes on writes keep the loop reliable.

## 2. 5-Rung Why-Ladder
1. **What changed:** CS146S Weeks 1–2 replace black-box prompting with reverse-proxy HTTP trace dissection (mitmweb) and agent-ergonomic MCP contracts (typed Literal schemas, shaped outputs, structured retryable errors, write brakes, and silent OAuth refresh).
2. **Why it helps:** Reading exact request payloads separates harness scaffolding bugs from model errors, while typed schemas and structured errors give the loop concrete recovery paths without flooding context or crashing on tracebacks.
3. **Why that matters:** It removes the information bottleneck at both the prompt and tool boundaries—making invisible control injections visible and turning opaque API failures into actionable structured signals.
4. **Simple picture:** A pilot checks the flight-data recorder and uses notched cockpit switches with red safety covers instead of guessing from a passenger's story after landing.
5. **What would disprove it:** If raw JSON dumps, Python tracebacks, and uninspected system prompts produced the same multi-turn recovery rate and token usage as trace-audited ergonomic MCP tools, harness ergonomics would not matter.

## 3. Analogy & Where It Breaks
- **Familiar example:** A kitchen order ticket with checkboxes for valid toppings and clear out-of-stock notes instead of a blank slip and silent walk-outs.
- **Where it breaks:** A human cook can step out and ask a waiter to clarify an odd order, whereas a long-running MCP server cannot open an interactive browser mid-call and must handle OAuth refresh and errors programmatically.

## 4. Active-Recall Transfer Check
- **Scenario:** A data team wraps its warehouse API for an internal assistant using free-text flags, 400-column raw JSON dumps, and raw HTTP 401 exceptions when tokens expire.
- **Question:** *Which four interface fixes stop the assistant from looping and stalling?*
- **Strong answer:** Specifies typed enum/Literal schemas, shaped minimal outputs, structured retryable vs. fatal errors, write brakes, and cached silent OAuth refresh.
- **Common misconception:** Assumes adding longer prose instructions to the system prompt fixes raw JSON dumps and crashing exceptions.
