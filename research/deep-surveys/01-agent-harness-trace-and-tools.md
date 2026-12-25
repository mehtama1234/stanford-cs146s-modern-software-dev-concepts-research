# The Harness Loop, Not Model Weights Alone, Governs Coding-Agent Reliability

- **review_status:** draft_awaiting_meaning_review
- **claims_allowed:** false
- **Pillar:** 01 of 08 (`01-agent-harness-trace-and-tools`)
- **Fundamental Limit:** `information`
- **Primary Pinned Local Sources:**
  - `raw-material/assignments/fall2026/week1/README.md` (CS146S Week 1: Harness Trace Dissection)
  - `raw-material/assignments/fall2026/week2/README.md` (CS146S Week 2: Production MCP Server + OAuth 2.0)
  - `raw-material/syllabus/cs146s-syllabus-2025-2026.json`
  - `analysis/why-ladder/coding-agent-loop-and-trace-dissection.md`
  - `analysis/why-ladder/mcp-tool-ergonomics-and-oauth.md`
  - `labs/lab01_agent_harness_trace_and_tools.py` & `data/exports/lab-verification-results.json`

---

> **Why do coding agents repeatedly fail with invalid arguments, lost state, or stalled logins even when the underlying language model is highly capable?** Because a coding agent is a deterministic client-side loop exchanging information with a stateless model, and noisy 4,200-text-piece API dumps, free-form inputs, and opaque errors break that information channel.

## 1. Executive Synthesis: The Harness Is the Real Product

A modern coding agent is not a naked language model emitting code in a single forward pass. It is a deterministic **client-side harness loop** wrapped around a stateless next-word-piece model: `assemble prompt + tool catalog -> call LLM -> parse structured tool_use blocks -> execute tools locally -> append tool_result blocks -> repeat until end_turn`. When a coding agent fails in production—looping on syntax errors, truncating context, hallucinating parameters, or stalling on an interactive login prompt—engineers routinely blame "model intelligence." Inspecting the raw HTTP wire traffic reveals a different reality: most failures originate in the **information channel** between the harness and the model.

Stanford CS146S (Fall 2026) opens its entire 10-week curriculum with this premise. Rather than starting with prompt-engineering tricks (as Fall 2025 did), Week 1 forces students to intercept live Claude Code traffic with `mitmweb`, dissect every system prompt and tool schema on the wire, and separate `[OBSERVED]` trace facts from `[INFERRED]` interpretations. Week 2 then flips the perspective from consumer to producer: students build a real Model Context Protocol (MCP) server using FastMCP and OAuth 2.0, designing tool schemas, shaped outputs, structured error payloads, and write brakes specifically for an LLM caller rather than a human REST client.

---

## 2. Wire-Level Anatomy of a Coding Agent (Week 1)

### 2.1 Reverse-Proxy Capture & Sanitization Discipline
To turn the agent harness from an opaque system into an inspectable engineering system, CS146S Week 1 routes Claude Code through a local reverse proxy:

```bash
mitmweb --mode reverse:https://api.anthropic.com -w session.flows
```

Students configure `.claude/settings.json` with `ANTHROPIC_BASE_URL` pointing at the local proxy and toggle `ENABLE_TOOL_SEARCH` to observe how the harness advertises tools dynamically. A valid capture must satisfy four behavioral criteria:
1. **Multi-file editing:** The agent must read and modify multiple files in a real codebase.
2. **Real failure recovery:** At least one tool call or test must fail during the session so the trace exposes how errors flow back into context.
3. **Explicit planning:** The session must include a multi-step plan rather than a one-shot edit.
4. **Owned repository:** Students run on a repository they actually understand so they can verify whether the harness's observations match ground truth.

Because live traces contain credentials, API keys, and private workspace data, Week 1 enforces a strict sanitization contract before any trace is analyzed or shared: `x-api-key` headers, `.env` secrets, and sensitive credentials must be stripped and replaced with explicit `[REDACTED: ...]` placeholders.

### 2.2 What Actually Crosses the Wire
When students inspect the captured HTTP request/response pairs, four structural realities immediately stand out:

1. **Tool Catalog Bloat & "Accumulated Scar Tissue":** A real coding-agent session commonly ships over a hundred tool definitions in the request payload (for example, `117` tools split across `35` built-in harness tools and `82` MCP tools). Crucially, tool descriptions are not clean textbook specifications—they are *accumulated scar tissue* patched over time to prevent specific failure modes (such as warning the model not to run interactive commands, reminding it to read a file before editing, or steering it toward specialized search tools instead of raw shell `grep`).
2. **Mid-Turn `<system-reminder>` Injections:** The harness does not merely set a static system prompt at turn 0. It dynamically injects `<system-reminder>` blocks mid-conversation—for instance, alerting the model when a file changed on disk, reminding it of active task state, or enforcing policy constraints right before the next generation step.
3. **Context Growth & Compaction Pressure:** Every tool result (full file reads, test logs, verbose JSON responses) is appended to the conversation history and re-sent on subsequent turns. Without deliberate output shaping or truncation, a handful of noisy tool outputs rapidly dominates the attention window.
4. **Epistemic Discipline (`[OBSERVED]` vs. `[INFERRED]`):** Week 1 requires students to tag every claim in their trace report as `[OBSERVED]` (directly visible in the HTTP flow, headers, or JSON payload) or `[INFERRED]` (a hypothesis about server-side or model-side behavior not directly proven by the wire trace). This prevents engineers from confusing harness orchestration bugs with mysterious model weights.

---

## 3. Designing Tools for LLM Callers, Not Human REST Clients (Week 2)

A common industry anti-pattern is auto-generating MCP tools by wrapping every endpoint of an existing REST API 1-to-1. Those thin wrappers fail systematically when called by an LLM because REST APIs are optimized for deterministic programs that parse megabytes of nested JSON and handle HTTP status codes via hardcoded retry loops. LLMs operate under finite context windows and probabilistic parameter selection.

CS146S Week 2 specifies five concrete ergonomic invariants for production MCP servers (built with FastMCP + OAuth 2.0):

| Design Dimension | Raw REST Wrapper (Anti-Pattern) | Ergonomic Agent Tool (CS146S Week 2) | Causal Impact on Information Channel |
| :--- | :--- | :--- | :--- |
| **Workflow Granularity** | 20 atomic CRUD endpoints requiring 8 chained calls | 3+ higher-level **composing tools** + at least 1 guarded **write tool** | Cuts multi-hop state tracking and eliminates intermediate ID-copy errors |
| **Parameter Constraints** | Free-form `string` fields explained in 400 words of prose | Strict JSON schema types (`Literal[...]`, enums, required bounds) | Constrains the valid output space at the schema level before execution |
| **Output Shaping** | Raw 4,200-text-piece API dumps full of internal UUIDs and null metadata | Minimal, task-shaped JSON (~380 text pieces) returning only decision-relevant fields | Preserves attention budget and stops context distraction across turns |
| **Error Payloads** | Generic `HTTP 500` or stack traces | Structured, clear next-step errors distinguishing **retryable** vs. **fatal** (e.g., `{"error": "rate limited, retry after 42s"}`) | Tells the agent whether to wait/adjust parameters or abort immediately |
| **Write Safety & Auth** | Unchecked mutations; interactive browser login popups mid-call | Explicit `readOnlyHint` / `dry_run` preview brakes + silent OAuth 2.0 credential refresh | Prevents destructive side effects and eliminates headless agent stalls |

Week 2 further requires a **protocol-level test** exercising the MCP server over the actual protocol transport (not merely unit-testing inner Python helper functions), verifying that schemas serialize cleanly, auth refresh works silently without blocking on a browser prompt, and error branches return structured JSON.

---

## 4. Three-Lens Triangulation

| Lens | Verified Signal | Concrete Anchor |
| :--- | :--- | :--- |
| **Academia** | Formalizes tool-use agents as partially observable decision loops where observation compression and action-space constraints govern sample efficiency and error recovery. | CS146S Fall 2026 Week 1–2 curriculum (`cs146s-syllabus-2025-2026.json`) |
| **Industrial Lab** | Frontier coding harnesses (such as Claude Code) invest heavily in dynamic tool search (`ENABLE_TOOL_SEARCH`), `<system-reminder>` steering, and iterative prompt/tool-description patching rather than relying on base weights alone. | Week 1 `mitmweb` reverse-proxy dissection of live Claude Code traffic |
| **Industry** | Engineering teams wrapping internal Jira, GitHub, Datadog, or Slack REST APIs into MCP servers hit severe reliability cliffs—context blowups, silent auth expiration, and destructive write calls—until they reshape payloads and add `dry_run` brakes. | Week 2 FastMCP + OAuth 2.0 production server specification |
| **Gap Diagnosis** | Teams spend weeks comparing frontier model leaderboards while shipping unshaped 4,200-text-piece REST wrappers and opaque 500 errors. Fixing the tool-to-model information channel often yields a larger reliability jump than switching base models. | `analysis/why-ladder/mcp-tool-ergonomics-and-oauth.md` |

---

## 5. What Measured Trials Show About Tool Schemas and Shaped Outputs

In `labs/lab01_agent_harness_trace_and_tools.py` (500 deterministic Monte Carlo trials comparing a raw REST wrapper against an ergonomic MCP server), tightening the information channel produces the following verified deltas (`data/exports/lab-verification-results.json`):

| Metric | Raw REST Wrapper | Ergonomic MCP Tool | Verified Delta |
| :--- | :---: | :---: | :---: |
| **Multi-step Tool-Chain Completion (500 trials)** | `53.4%` | `89.8%` | **`+36.4 percentage points`** |
| **Per-Call Payload Size** | `4,200 text pieces` | `380 text pieces` | **`-91.0%` payload bloat** |

**Causal Mechanism:** Eliminating free-form string ambiguity via `Literal[...]` schemas cuts invalid-argument retries; shrinking tool responses from `4,200` to `380` text pieces stops later steps from losing earlier state; and returning structured retryable-vs.-fatal errors prevents infinite retry loops on hard failures.

---

## 6. Disproof Condition & Evidence Boundaries

- **Disproof Test:** If a controlled benchmark on the same base model shows that raw 1-to-1 REST wrappers with verbose 4,200-text-piece payloads and generic `HTTP 500` errors achieve the same multi-step completion rate and text-piece cost as typed, shaped, error-structured MCP tools, then tool ergonomics is not the binding `information` bottleneck.
- **Evidence Boundaries:** All curriculum requirements, proxy commands, sanitization rules, and tool-design constraints are pinned directly to `raw-material/assignments/fall2026/week1/README.md` and `week2/README.md`. The `53.4% -> 89.8%` and `4,200 -> 380` figures are deterministic outputs of our local simulation (`labs/lab01_agent_harness_trace_and_tools.py`), illustrating the mechanism rather than claiming a published third-party benchmark.
