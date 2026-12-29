# Fall 2026 Public Lecture Transcripts — First-Principles Synthesis

This note synthesizes the three publicly released Fall 2026 lecture transcripts from [themodernsoftware.dev](https://themodernsoftware.dev/), SHA-256 pinned under `raw-material/transcripts/` (`inspection_scope: complete_source_read`).

| Lecture | Local Pinned File | SHA-256 (prefix) | Core Theme |
| :--- | :--- | :--- | :--- |
| **Week 1 Thu (2026-09-24)** | `raw-material/transcripts/9-24-26-transcript.txt` | `c19a16534596` | SOTA coding agent harness anatomy (Claude Code + Opus 5.5) |
| **Week 2 Tue (2026-09-29)** | `raw-material/transcripts/9-29-26-transcript.txt` | `c7ad16183011` | Advanced context engineering, RePPIT, compaction & smart tokens |
| **Week 2 Thu (2026-10-01)** | `raw-material/transcripts/10-1-26-transcript.txt` | `2d9e7eda8f8e` | MCP protocol (`M × N → M + N`), outcome tools & Code Mode |

---

## 1. Week 1 Thu (`9-24-26`) — Inside a Production Harness
- **Minimalist Harness Trend:** Production Claude Code (Opus 5.5) ships roughly **40 built-in tools** (file I/O, Bash, LSP search, planning, subagents, skills, cron), whereas early 2024–2025 MCP servers like GitHub's exposed **110–150 granular tools** that bloated context (`lines 139–196`). Industry is converging on fewer, expressive "Swiss Army knife" primitives (Bash, SQL).
- **System Prompt Shrinkage:** Claude Code's standing system prompt shrunk from **~200–250 lines down to ~50–80 lines** (including an ~8% cut the prior month) as frontier models absorbed Git and task conventions into their weights (`lines 212–234`). Over-specifying `CLAUDE.md`/`AGENTS.md` similarly overconstrains the agent (`lines 291–295`).
- **Flat-File Implicit Memory:** Project-level implicit memory is stored as flat text files on disk; Mihail notes that benchmarks and his own production sales agent favor flat files over RAG/GraphRAG complexity (`lines 218–265`).
- **Context Controls:** Plan mode injects a structured multi-phase prompt that produces a plan artifact (`lines 304–319`); subagents isolate exploration in fresh context windows (`lines 341–345`); compaction summarizes long histories (e.g., 500k → 150k tokens) to keep the model out of the **"dumb zone"** (`lines 347–367`).

## 2. Week 2 Tue (`9-29-26`) — RePPIT, Smart Tokens & Context Clearing
- **OSS Partners & Anti-Slop Standard:** Students match to 15 OSS partners (rotating mid-quarter, targeting ≥4 merged PRs across ≥2 repos); in `10-1-26-transcript.txt` (`lines 11–14`), Mihail sets a hard rule: **AI-slop PRs receive a zero**, deferred to maintainer judgment.
- **RePPIT (Research → Propose → Plan → Implement → Test):**
  1. **Research** documents *only* what exists today (no suggestions), seeding both the agent and the engineer's mental model (`lines 87–124`). When existing repo Markdown docs are stale, starting research from scratch beats ingesting bad docs (`lines 141–145`).
  2. **Propose** generates **two orthogonal solutions** (diminishing returns beyond two, analogous to orthogonal principal components) with trade-offs and open questions (`lines 127–151`).
  3. **Plan** fills a structured design doc with explicit **out-of-scope / future considerations** so the agent does not drift (`lines 167–185`).
  4. **Implement & Test** verifies behavioral contracts (including browser-driven CSV upload checks) followed by specialist code-review agents (`lines 191–217`).
- **Smart Tokens & Proposal-Boundary Clearing:** Only roughly **half to three-quarters** of an advertised 1M window behaves as "smart tokens"; cited compaction studies recommend compressing around **250,000–450,000 tokens** (`lines 227–241`). After choosing one proposal, **clear the context** so unused tokens from the rejected proposal cannot confuse implementation (`lines 233–236`).
- **Model Routing & Process Weight:** Use a **strong model** for Research, Proposals, and Planning, and **lighter models** for Implementation and Testing (`line 237`). Scale process weight to task complexity: vanilla prompting for copy fixes → single Plan mode for multi-file small features → full RePPIT + stacked issues/subagents for medium features and refactors (`lines 245–261`).

## 3. Week 2 Thu (`10-1-26`) — MCP Theory, Ergonomics & Code Mode
- **Protocol Collapse & Tool-Schema Bloat:** MCP reduces `M × N` pairwise connectors to `M + N` JSON/stdio/HTTP implementations (`lines 43–59`), yet default `tools/list` injection loads every tool schema on every turn. In Mihail's live Claude Code trace, **~600–700 lines of conversation** sat inside **~10,000 lines of JSONL** dominated by tool schemas (`lines 103–105`); early GitHub MCP's 120–150 tools exceeded Cursor's early 88-tool cap (`lines 129–131`).
- **Fix 1 — Outcome-Oriented Tools & Strict Contracts:** Design around semantic outcomes (1 `send_payment_to_email` call instead of 3 chained lookup calls), enforce strict Pydantic/typed schemas instead of `*args`/`**kwargs`, and raise specific custom exceptions instead of generic `Exception` (`lines 139–158`).
- **Fix 2 — Code Mode (`search` + `execute`):** Place a meta-MCP server exposing **only two tools** (`search` + `execute`) in front of arbitrary downstream MCP servers (`lines 191–220`). The agent searches lexically or semantically for only the needed tools, then dynamically generates deterministic code executed in a VM to chain cross-service calls (e.g., Jira + Google Drive) — reported to cut token overhead by **>90%**.

## Linked Why-Ladder Packets
- [`analysis/why-ladder/minimalist-harness-and-system-prompt-shrinkage.md`](../why-ladder/minimalist-harness-and-system-prompt-shrinkage.md)
- [`analysis/why-ladder/smart-tokens-compaction-and-context-clearing.md`](../why-ladder/smart-tokens-compaction-and-context-clearing.md)
- [`analysis/why-ladder/mcp-code-mode-and-outcome-tools.md`](../why-ladder/mcp-code-mode-and-outcome-tools.md)
