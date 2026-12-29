# MCP Code Mode (Search + Execute) & Outcome-Oriented Tools

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mcp-code-mode-and-outcome-tools`
- **Kind:** `course_concept`
- **Source:** `raw-material/transcripts/10-1-26-transcript.txt`
- **SHA-256:** `2d9e7eda8f8e8659d34ad4ae38cbbf19373517468fd8550b76f014e0cba3cd03`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Modern MCP design replaces naive 1-to-1 REST-to-tool wrappers (which dumped 120-150 granular tools per server and ~9,300 lines of schemas into a 10,000-line trace) with two patterns: outcome-oriented tool consolidation (strict Pydantic types + specific error classes) and 'code mode', a meta-MCP server exposing only two tools—search and execute—that discovers relevant tools on demand and runs generated deterministic code inside a sandboxed VM.
2. **Why it helps:** Consolidating three chained lookup-and-pay calls into one outcome tool eliminates multi-turn round trips and argument mismatches, while code mode keeps the full multi-server tool catalog out of the model's context window and lets deterministic VM code chain cross-service calls—cutting tool-definition token overhead by over 90%.
3. **Why that matters (waiting or movement limit):** It removes the waiting-or-movement and information limits simultaneously: instead of paying to ship hundreds of unused JSON schemas across the wire on every turn and waiting on serial LLM round trips for trivial glue steps, the agent fetches only matching schemas and executes the multi-step glue in one deterministic pass.
4. **Simple picture:** Instead of carrying the entire hardware store catalog in your backpack on every errand, you carry a pocket search card to look up the two parts you need and a single work order that assembles them in one trip.
5. **Disproof test:** If exposing 150 raw 1-to-1 REST endpoints directly in an agent's context window achieved equal task accuracy, latency, and token cost as a two-tool search-and-execute code-mode gateway across five connected services, code mode would provide no net benefit.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `menu`, `search`, `run`, `trips`, `goal`
- **Question & purpose:** When an agent connects to dozens of company apps, how can it use hundreds of actions without drowning in giant tool menus?
- **Plain answer:** Loading every button from every app into one giant menu fills the agent's head before work begins. Instead, give it goal-shaped actions or just two buttons: search and run. It searches for the few actions it needs, then runs one short script to finish in fewer trips.
- **Answer-changing condition:** If your agent only talks to one tiny service with three simple actions, adding a search-and-run code gateway adds extra moving parts without saving meaningful space.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Think of a librarian who hands you an index terminal to locate three exact books rather than wheeling all ten thousand library shelves into your study room.
- **What the analogy does NOT preserve:** A library index only finds books for you to read, whereas code mode also generates and runs a sandboxed script that chains multiple remote services together in one pass.
- **Unfamiliar transfer puzzle:** An internal engineering assistant connects to Jira, GitHub, Slack, PagerDuty, and Google Drive, loading 210 individual API tools into every chat turn. Users complain that simple cross-app tasks take 8 slow turns and frequently fail with wrong argument types. How should the platform team redesign the MCP layer?
- **Same mechanism:** Both cases hit the waiting-or-movement and information limits: shipping 210 granular schemas on every turn wastes tokens and causes argument confusion, whereas outcome-level tools plus a search-and-execute code-mode layer cut schema overhead and serial round trips.

### Transfer Rubric

- **Strong:** Replaces the 210 always-loaded endpoints with a code-mode meta-MCP layer (search + execute in a sandboxed VM) or consolidated outcome tools with strict typed schemas and specific custom error types.
- **Partial:** Suggests hiding some tools behind search, but keeps loose untyped kwargs or still forces the model to orchestrate every single API hop in separate chat turns.
- **Misconception:** Assumes every REST endpoint in Jira, GitHub, and Drive must be mapped 1-to-1 to an always-loaded MCP tool so the model has full coverage.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **MCP Code Mode (Search + Execute)** | A meta-MCP pattern exposing only two tools—search to locate relevant tool definitions and execute to run dynamically generated code in a VM—reported to cut token usage by over 90%. |
| **Outcome-Oriented Tool Consolidation** | Wrapping multi-step API plumbing (e.g., user ID -> email -> account -> payment) into a single semantic tool with strict Pydantic types and specific exception classes. |
| **M x N to M + N Protocol Collapse** | Standardizing client-server tool interfaces over JSON (stdio or HTTP) so each host and service implements MCP once instead of building pairwise custom connectors. |

### Evidence Boundaries

- **Boundaries:** Captures Mihail Eric's Week 2 Thursday lecture on MCP architecture, live trace measurements, and code-mode mechanics; the '>90% token reduction' figure is cited from studies referenced in lecture rather than benchmarked in this repo's labs.
- **Verification script:** `none`
- **Source spans:**
  - 10-1-26-transcript.txt lines 43-59 & 103-131: MCP collapses M x N connectors to M + N, but naive 1-to-1 wrappers (e.g., GitHub's 120-150 tools vs. Cursor's early 88-tool limit) inflated a live trace to ~10,000 JSONL lines for ~600-700 lines of conversation.
  - 10-1-26-transcript.txt lines 139-158: Option 1 designs tools around outcomes (1 payment call vs. 3 granular lookups), uses strict Pydantic/type annotations instead of *args/**kwargs, and raises specific custom exceptions.
  - 10-1-26-transcript.txt lines 191-220: Option 2 ('code mode') puts a meta-MCP server exposing only search and execute in front of arbitrary servers, dynamically generating VM-executed code for >90% token reduction.
