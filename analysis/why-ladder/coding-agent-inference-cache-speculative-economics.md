# Coding-Agent Economics: Prompt Caching, Prefix Stability & Tiered Routing

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:coding-agent-inference-cache-speculative-economics`
- **Kind:** `course_concept`
- **Source:** `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md`
- **SHA-256:** `e67c2737edc068bd2ce790845b512accf9472502bdf898de3f5f2c54346d7fb5`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Long-horizon coding loops (50–200 turns) replay a growing conversation history on every turn; 2026 harnesses combine KV/prompt caching (~90% read discount), strict prefix stability (never mutating early system prompts/tools mid-session), and tiered routing to cheap/parallel diffusion or fast-apply models (e.g., Mercury 3, Haiku-class, Composer).
2. **Why it helps:** Without prompt caching, a 100-turn session re-pays quadratic input-token cost O(T^2); keeping the prefix byte-identical lets 90%+ of replayed tokens hit the ~10%-cost cache, while routing routine file searches and edits to cheap models cuts wall-clock latency and spend dramatically.
3. **Why that matters (`waiting_or_movement` limit):** It directly addresses the waiting_or_movement limit of transformer inference: re-computing KV states for unchanged repo context on every agent step wastes both compute dollars and wall-clock wait time.
4. **Simple picture:** A baker who leaves a warm oven preheated all morning bakes 50 trays cheaply and fast, whereas turning the oven off and re-heating it from cold before every single cookie triples the gas bill and wait time.
5. **Disproof test:** If mutating the system prompt or tool list on every turn of a 100-turn coding session produced the same API bill and time-to-first-token as keeping an immutable cached prefix, prefix stability would not govern agent economics.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `replay`, `warm`, `break`, `cheap`, `steps`
- **Question & purpose:** Why can two coding agents running the same 80-step task differ by five to ten times in cost and wait time?
- **Plain answer:** On every step, an agent must replay the whole conversation so far. Keeping the opening notes steady keeps memory warm so those replayed words cost a tenth as much. Changing an early note breaks the warm cache and forces full-price replay, while routing routine steps to a cheap fast model saves even more.
- **Answer-changing condition:** On a tiny two-step question, cache setup adds a small upfront fee and tiered routing complexity is not worth the effort.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Think of a librarian who keeps a stack of reference books open on your study table all afternoon instead of reshelving and fetching every volume from the basement before each paragraph you write.
- **What the analogy does NOT preserve:** A human can ignore a tiny sticky note added to page one of a book without losing their place, whereas transformer KV prompt caching is prefix-strict—changing even one timestamp token at the top of the prompt invalidates the entire cached suffix.
- **Unfamiliar transfer puzzle:** A team builds a custom coding agent that injects `current_timestamp` into the very first line of the system prompt on every turn and uses their largest frontier model for simple grep/file-read turns. Monthly bills explode 8x. What two engineering fixes slash cost without hurting quality?
- **Same mechanism:** Both cases hit the waiting_or_movement limit: mutating line 1 destroys KV prompt-cache prefix hits on every turn, and using frontier weights for routine search turns wastes both latency and spend.

### Transfer Rubric

- **Strong:** Removes dynamic per-turn timestamps from the system prompt prefix to restore ~90% prompt-cache hits, and routes routine search/apply turns to a cheaper fast/diffusion model while reserving frontier models for hard planning.
- **Partial:** Identifies switching simple turns to a cheaper model, but misses how the per-turn timestamp on line 1 invalidates the entire prompt cache.
- **Misconception:** Assumes prompt caching works automatically regardless of where dynamic metadata is inserted in the prompt.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **KV Prompt-Cache Prefix Stability** | Keeping the opening system prompt, tools, and earlier turns byte-identical so the provider reuses cached memory at ~10% cost. |
| **Tiered & Diffusion Code Routing** | Dispatching routine search/edit steps to cheap parallel/diffusion or small models (e.g., Mercury 3, Haiku-class) and complex architecture steps to frontier models. |

### Evidence Boundaries

- **Boundaries:** Pricing examples reflect public Nov 2026 provider tables; exact savings depend on provider cache TTL (typically 5–60 minutes) and turn cadence.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - end-to-end-sdlc-multi-lens-survey.md section 5: 2026 provider pricing shows ~90% cached-input discounts ($0.10/M -> $0.01/M on Haiku 5.5 and Inception Mercury 3; ~1.25x cache write surcharge).
  - experiments/run_all.py Lab 5: Deterministic 100-turn session model quantifying quadratic uncached token cost vs. prefix-stable caching and tiered routing.
