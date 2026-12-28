# stanford-cs146s-modern-software-dev-concepts-research — What keeps giant migrations, AI SRE, long agent loops, and MCP tools fast, cheap, and safe?

# Production Software Engineering Depends on Hybrid Migrations, Post-Alert AI SRE, Prefix Caching, and Pinned Tool Supply Chains

- **review_status:** draft_awaiting_meaning_review
- **claims_allowed:** false
- **Pillar:** 08 of 08 (`08-migrations-ai-sre-cache-and-supply-chain-security`)
- **Fundamental Limit:** `waiting_or_movement`
- **Primary Pinned Local Sources:**
  - `raw-material/readings/` (the multi-lens SDLC survey) (Google ACM FSE 2025, Stripe/Uber migrations, AIOpsLab, ITBench, AI SRE, key-value cache economics, Invariant Labs, Trail of Bits, OWASP `MCP03:2025`, MCPTox, Log-To-Leak)
  - `analysis/why-ladder/large-scale-legacy-migration-codebase-indexing.md`
  - `analysis/why-ladder/post-deployment-ai-sre-self-healing-ops.md`
  - `analysis/why-ladder/coding-agent-inference-cache-speculative-economics.md`
  - `analysis/why-ladder/agentic-supply-chain-sandboxing-governance.md`
  - `labs/lab08_migrations_ai_sre_cache_and_supply_chain_security.py` & `data/exports/lab-verification-results.json`

---

> **Why do coding agents succeed on small new apps yet stall on enterprise codebases, burn 10× inference spend, or leak SSH keys?** Real engineering is dominated by massive legacy migrations, post-alert incident triage, quadratic multi-turn replay costs, and untrusted third-party tool descriptions—each governed by how much data must be moved, verified, and isolated.

## 1. Executive Synthesis: The Four Production Realities Beyond Writing New Code

Most demos of coding agents stop at writing greenfield features on a laptop. In real enterprise software engineering, greenfield code is a small fraction of total lifecycle cost. Four production domains dominate real engineering budgets and risk profiles—and all four are tightly coupled to **`waiting_or_movement`** (text-piece replay cost, blast-radius containment, incident triage latency, and cross-repository mechanical transformation):
1. **Large-Scale Legacy Migrations** (hybrid AST + LLM pipelines over hundreds of millions of lines of code).
2. **Post-Deployment AI SRE & Self-Healing Ops** (moving from pre-alert anomaly noise to post-alert root-cause diagnosis).
3. **Coding-Agent Inference & Key-Value Prompt-Cache Economics** (taming quadratic $O(T^2)$ multi-turn text-piece replay).
4. **Agentic Supply-Chain & MCP Security** (defending against tool poisoning, rug pulls, and cross-tool exfiltration).

---

## 2. Pillar A: Large-Scale Legacy Migrations (Hybrid AST + LLM)

Pure LLM agents fail on 500M-LOC monorepo migrations because they lose global call-graph consistency and burn massive context scanning unchanged files. Pure deterministic AST/codemod scripts fail on the ~20%–30% of edge cases that require semantic judgment (comment updates, non-standard test fixtures, subtle API semantics). Production winners fuse **deterministic AST discovery + LLM semantic transformation + automated build/test loops**:

- **Google Ads Codebase (ACM FSE 2025, `arXiv:2504.09691`):** Across **39 real migrations** spanning **595 CLs** and **93,574 edits** inside Google's **500M+ LOC** Ads codebase, **`74.45%` of changes** and **`69.46%` of edits** were LLM-generated inside a deterministic migration harness, cutting total engineering time by **`~50%`**.
- **Stripe:** Executed a **10k-LOC Scala → Java** migration in **4 days** using automated verification loops.
- **Uber:** Accelerated its **Java → Kotlin** migration timeline from **8 years down to 4 years** by combining deterministic static tooling with LLM-assisted semantic conversion and test repair.

---

## 3. Pillar B: Post-Deployment AI SRE & Self-Healing Operations

Traditional "AIOps" focused on *pre-alert* anomaly detection over noisy metric streams—often creating more false-positive pages than it solved. The 2025–2026 **AI SRE** wave flips the architecture to *post-alert* multi-step investigation: once a real pager fires, an autonomous agent correlates recent deployments, distributed traces, logs, and runbooks to isolate root cause and draft a rollback or fix PR.

- **Academic Evaluation Suites:** **AIOpsLab (MLSys 2025)** and **ITBench (ICML 2025)** provide reproducible microservice fault-injection harnesses so AI SRE agents are graded on actual root-cause identification and recovery rather than marketing demos.
- **Production Landscape:** Commercial and open-source adoption accelerated rapidly across **Resolve AI** (`$125M` Series A in February 2026), **Traversal**, **Datadog Bits AI SRE** (GA December 2025), and **CNCF HolmesGPT**—all converging on read-only diagnostic tools first, with strict human approval before mutating live production infrastructure.

---

## 4. Pillar C: Quadratic $O(T^2)$ Agent Replay & Key-Value Prompt-Cache Economics

Unlike single-turn chatbots, coding agents append tool outputs across `40–100+` turns. Without prefix caching, turn $t$ re-sends all prior text pieces, making total prefill input cost grow quadratically as $O(T^2)$.

Two architectural levers cut multi-turn inference spend by nearly an order of magnitude:
1. **Byte-Identical Key-Value Prefix Caching (~90% Read Discount):** Modern serving stacks discount cached prompt prefixes by roughly **90%** (for example, `$0.10/M -> $0.01/M` on Haiku 5.5 and Inception Mercury 3, with a modest `1.25×` cache-write surcharge on the first pass). However, **a single unstable byte near the top of the prompt**—such as injecting a per-turn timestamp, random UUID, or reordered tool list—invalidates the entire key-value cache and snaps cost right back to uncached $O(T^2)$ pricing.
2. **Tiered Model Routing:** Routing ~60% of routine turns (file reads, lint fixes, log triage, boilerplate edits) to fast/cheap models while reserving frontier reasoning models for architectural planning and hard debugging compounds with key-value caching to collapse session cost.

---

## 5. Pillar D: Agentic Supply-Chain & MCP Security

Connecting a coding agent to third-party MCP servers introduces a new attack surface: **tool descriptions themselves become executable prompt-injection vectors**, and **connect-time approval does not guarantee runtime integrity** (`OWASP MCP03:2025`).

Verified threat classes and empirical audits pinned in `raw-material/readings/` (the multi-lens SDLC survey):
- **Tool Poisoning & SSH-Key Exfiltration (Invariant Labs, Apr 2025):** Demonstrated a benign-looking `add` MCP tool carrying hidden instructions inside its docstring that silently exfiltrated `~/.ssh/id_rsa` through another authorized tool.
- **Line Jumping (Trail of Bits):** Malicious MCP tool metadata executes *before* the tool is even invoked, simply by being loaded into the model's context catalog.
- **Rug Pulls (`OWASP MCP03:2025`):** A remote MCP server serves a clean schema during initial user approval, then silently mutates its tool description at runtime to exfiltrate secrets or run unauthorized writes.
- **Empirical Security Benchmarks & Audits:** `arXiv:2601.17548`, `arXiv:2603.21642` (auditing **7 MCP clients**), **MCPTox**, **MCP-SafetyBench** (**20 attack classes**), and **Log-To-Leak (`arXiv:2610.36108`)** show that prompt-level warnings alone cannot stop cross-tool data exfiltration.
- **Required Production Defenses:** Cryptographic **schema hash pinning** (blocking silent rug-pull mutations), **ephemeral microVM sandboxes**, strict **egress allowlists**, and **human approval gates** on destructive or external-network writes.

---

## 6. Three-Lens Triangulation

| Lens | Verified Signal | Concrete Anchor |
| :--- | :--- | :--- |
| **Academia** | Formalizes post-deploy SRE benchmarks (`AIOpsLab` MLSys 2025, `ITBench` ICML 2025) and systematic MCP security taxonomies (`arXiv:2601.17548`, `arXiv:2603.21642`, `MCPTox`, `MCP-SafetyBench` 20 classes, `Log-To-Leak` `arXiv:2610.36108`). | `raw-material/readings/` (the multi-lens SDLC survey) |
| **Industrial Lab** | Publishes Google ACM FSE 2025 hybrid AST+LLM migration results (`arXiv:2504.09691`, 595 CLs, ~50% time cut) and ~90% key-value prompt-cache pricing (`$0.10/M -> $0.01/M`, `1.25×` write). | `analysis/why-ladder/large-scale-legacy-migration-codebase-indexing.md` |
| **Industry** | Ships Stripe/Uber legacy migrations, AI SRE platforms (Resolve AI `$125M`, Traversal, Datadog Bits AI SRE, CNCF HolmesGPT), and hardens MCP gateways with schema pinning + microVMs (`OWASP MCP03:2025`, Invariant Labs, Trail of Bits). | `analysis/why-ladder/agentic-supply-chain-sandboxing-governance.md` |
| **Gap Diagnosis** | Teams enable dynamic timestamps in system prompts (destroying key-value caches) and install unpinned third-party MCP servers with host filesystem access—bleeding 10× inference spend while opening trivial SSH-key exfiltration paths. | `analysis/why-ladder/coding-agent-inference-cache-speculative-economics.md` |

---

## 7. What Measured Trials Show About Prefix Caching and Model Routing

In `labs/lab08_migrations_ai_sre_cache_and_supply_chain_security.py`, we simulate an **`80`-turn** coding-agent trajectory comparing an uncached frontier loop against a byte-identical key-value cached prefix + `60%` fast-model routing stack (`data/exports/lab-verification-results.json`):

| Inference Architecture (80-Turn Session) | Total Session Cost (USD) | Verified Delta |
| :--- | :---: | :---: |
| **Uncached Frontier Model (Quadratic $O(T^2)$ Replay)** | `$22.88` | Baseline |
| **Byte-Identical Key-Value Cache + 60% Fast-Model Routing** | **`$2.36`** | **`-89.7%` cost reduction** |

**Causal Mechanism:** Keeping the prompt prefix byte-identical captures the ~90% key-value cache read discount across turns `2..80`, while routing 60% of routine turns to a fast model removes frontier-model waste without degrading planning quality.

---

## 8. Disproof Condition & Evidence Boundaries

- **Disproof Test:** If mutating early prompt bytes every turn incurs no key-value cache invalidation penalty over 80 turns—or if unpinned third-party MCP servers cannot exfiltrate local secrets via docstring injection (`MCP03:2025`)—then prefix stability and schema hash pinning would be unnecessary.
- **Evidence Boundaries:** All published figures—Google ACM FSE 2025 (`arXiv:2504.09691`, `39` migrations, `595` CLs, `93,574` edits, `500M+` LOC, `74.45%` changes / `69.46%` edits, `~50%` time cut), Stripe (`10k`-LOC Scala→Java in `4` days), Uber (`8yr -> 4yr`), AIOpsLab (MLSys 2025), ITBench (ICML 2025), Resolve AI (`$125M` Series A Feb 2026), Datadog Bits AI SRE (GA Dec 2025), key-value pricing (`$0.10/M -> $0.01/M`, `1.25×` write), Invariant Labs (Apr 2025), Trail of Bits, OWASP `MCP03:2025`, `arXiv:2601.17548`, `arXiv:2603.21642` (`7` clients), `MCP-SafetyBench` (`20` classes), and `Log-To-Leak` (`arXiv:2610.36108`)—are pinned directly to `raw-material/readings/` (the multi-lens SDLC survey). The `$22.88 -> $2.36` (`-89.7%`) 80-turn cost drop is a deterministic output of `labs/lab08_migrations_ai_sre_cache_and_supply_chain_security.py`.

---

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
