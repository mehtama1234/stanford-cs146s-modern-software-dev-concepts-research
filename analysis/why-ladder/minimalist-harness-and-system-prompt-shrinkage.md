# Minimalist Harnesses, System Prompt Shrinkage & Flat-File Memory

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:minimalist-harness-and-system-prompt-shrinkage`
- **Kind:** `course_concept`
- **Source:** `raw-material/transcripts/9-24-26-transcript.txt`
- **SHA-256:** `c19a165345967e2668c0273345e2eac2b42cc9386eede015ce6a0c36c5f5549b`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Production coding harnesses like Claude Code (Opus 5.5) shrunk their system prompt from 200-250 lines down to roughly 50-80 lines, consolidated around ~40 native tools anchored by general primitives like Bash and SQL instead of 110+ narrow API wrappers, and store project-level implicit memory in flat text files rather than heavy RAG or GraphRAG pipelines.
2. **Why it helps:** Every hidden system instruction and tool schema is re-sent in every request before the user's first word; trimming boilerplate the model already learned during training frees working space for actual code, avoids overconstraining the model onto rigid scripts, and lets flat-file reads match retrieval benchmarks without extra indexing layers.
3. **Why that matters (information limit):** It relieves the information limit inside the fixed working window: bloated standing instructions and 100+ narrow tool schemas push the model into the dumb zone where irrelevant tokens drown out the real task.
4. **Simple picture:** A mechanic clears a workbench covered in a hundred single-purpose gadgets and a thick rulebook, leaving only a sturdy wrench set, a clean notepad, and the broken engine part right in front of them.
5. **Disproof test:** If adding 150 lines of boilerplate Git rules and 110 granular tool definitions to a coding agent harness matched or beat a 50-line prompt with 5 general CLI tools on multi-file coding tasks at equal token cost, minimalist harness design would be unnecessary.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `desk`, `rules`, `tools`, `space`, `notes`
- **Question & purpose:** Why are modern coding agent builders cutting their hidden instruction files and tool lists shorter instead of packing in more rules?
- **Plain answer:** Every hidden rule and tool card sits on the helper's desk on every single turn. When a thick stack of rules fills the desk before you even speak, there is less space left for your real problem. Keeping only a few general tools and short flat notes leaves room to think.
- **Answer-changing condition:** If an older or smaller model truly does not know basic shell or version-control steps from training, cutting those explicit rules out of the prompt will cause basic command failures.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Consider a short kitchen prep card posted above a seasoned chef's station that lists only tonight's specials instead of a fifty-page manual explaining how to boil water.
- **What the analogy does NOT preserve:** A human chef can ignore a poster on the wall without losing mental space, whereas an agent re-reads every standing instruction and tool card into its active window on every turn.
- **Unfamiliar transfer puzzle:** A support team builds an agent with a 300-line policy prompt, 95 narrow CRM tools, and a custom graph database for customer history. After upgrading to a newer frontier model, accuracy drops and answers miss obvious details from the customer's latest message. What should the team simplify first?
- **Same mechanism:** Both cases hit the information limit: oversized standing prompts and dozens of narrow tool schemas crowd out the live user evidence, while simpler general tools and flat-file notes preserve attention for the actual ticket.

### Transfer Rubric

- **Strong:** Trims rules the upgraded model already follows by default, consolidates the 95 narrow CRM tools into a few general query/action primitives, and tests flat-file notes against the graph index on real tickets.
- **Partial:** Suggests shortening the prompt or removing a few tools, but leaves the 95-tool catalog or unbenchmarked retrieval layer intact.
- **Misconception:** Assumes adding even more explicit instructions and edge-case warnings to the system prompt will force the model to pay closer attention.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **System Prompt Shrinkage** | Cutting standing harness instructions (e.g., 200-250 lines down to ~50-80 lines in Claude Code with Opus 5.5) as frontier models internalize routine workflows in their weights. |
| **Swiss Army Knife Tools** | General, expressive primitives like Bash and SQL that replace dozens of narrow single-endpoint wrappers without bloating the active tool list. |
| **Flat-File Implicit Memory** | Storing learned project-level notes as plain text files on disk that the agent reads directly instead of maintaining a separate vector or graph retrieval stack. |

### Evidence Boundaries

- **Boundaries:** Captures Mihail Eric's live Week 1 Thursday lecture dissection of a Claude Code (Opus 5.5) trace and industry observations; exact internal Anthropic prompt-pruning benchmarks are not published in the transcript.
- **Verification script:** `none`
- **Source spans:**
  - 9-24-26-transcript.txt lines 188-196: Roughly 40 native tools in Claude Code vs. ~110 tools in early GitHub MCP servers; industry trend toward fewer Swiss Army knife tools like Bash and SQL.
  - 9-24-26-transcript.txt lines 212-234: Opus 5.5 system prompt shrunk from ~200-250 lines to ~50-80 lines (including an ~8% cut the prior month) to reduce hidden token overhead and avoid overconstraining the model.
  - 9-24-26-transcript.txt lines 253-265: Project-level implicit memory stored as flat files; Mihail notes benchmarks and his own production sales agent favor flat files over RAG/GraphRAG complexity.
