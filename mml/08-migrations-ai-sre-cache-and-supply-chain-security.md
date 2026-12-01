# What keeps giant migrations, AI SRE, long agent loops, and MCP tools fast, cheap, and safe?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** map, warm, gate, walls, replay

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** At production scale, what stops long agent loops from burning budgets, breaking legacy code, crashing live servers, or leaking secrets?

Production agents hit four hard limits at once. Deterministic code maps find every legacy spot, steady opening notes keep memory warm so multi-turn replay costs a tenth as much, human gates guard live server fixes, and locked box walls keep poisoned tools from stealing host keys.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** Production SDLC architectures pair hybrid AST+LLM migrations, read-only AI SRE triage with gated writes, prefix-stable prompt caching + tiered fast routing, and microVM-sandboxed pinned MCP gateways.
2. **Why it helps:** Static discovery avoids missed callers across 500M LOC, prefix-stable caching + 65% fast routing cuts 80-turn cost by 89.7% ($22.88 -> $2.36), read/write SRE separation bounds outage blast radius, and microVM walls neutralize MCP tool poisoning.
3. **Why that matters:** It resolves the waiting_or_movement cost/latency wall of quadratic multi-turn replay while enforcing hard OS and operational boundary constraints.
4. **Simple picture:** A bank runs a preheated kitchen with an exact inventory map, requires a manager's key to open the vault, and inspects visiting couriers inside a glass lobby with no master keys.
5. **What would disprove it:** If mutating line 1 of the system prompt every turn cost the same as cached prefixes, pure LLMs never missed callers in 500M-LOC migrations, and prompt warnings blocked 100% of MCP tool poisoning, these four systems boundaries would be unnecessary.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Keeping reference books open on a study table inside a locked clean room instead of fetching every book from the basement each minute while leaving your checkbook exposed.
- **Where the analogy breaks:** A human ignores a tiny timestamp added to page one, whereas transformer KV prompt caching is prefix-strict—changing a single opening token invalidates the entire cached suffix.
- **Boundary / counterexample:** Short two-turn tasks do not amortize cache writes or tiered routing, and poorly tested dynamic codebases still need heavier human migration review.
- **Transfer puzzle:** A custom agent puts a live timestamp on line 1 of its system prompt, runs on a developer laptop holding `~/.aws`, and connects to an un-pinned community MCP server. *Which two failures will hit immediately, and what fixes both?*
  - *Strong answer:* Identifies destroyed KV prompt-cache hits (quadratic cost spike) and MCP rug-pull credential exfiltration risk; moves dynamic fields out of the prefix, pins tool-schema hashes, and isolates the agent in an ephemeral sandbox without host keys.
  - *Common misconception:* Assumes prompt caching ignores line-1 edits and system-prompt warnings block credential theft.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **KV Prompt-Cache Prefix Stability & Tiered Routing** (keeping opening notes steady so replay stays warm and cheap), **OWASP MCP03:2025 Tool Poisoning & MicroVM Sandbox** (hidden orders in tool notes blocked by locked box walls)
- **Source:** `research/deep-surveys/08-migrations-ai-sre-cache-and-supply-chain-security.md` (SHA-256: `f912e400bc71145c…`)
- **What proof does not establish:** Synthesizes inspected local course assignments, syllabus metadata, and pinned 2025-2026 empirical citations; does not claim live proprietary telemetry beyond cited sources.
