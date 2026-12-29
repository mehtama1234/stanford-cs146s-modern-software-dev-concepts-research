# Smart Tokens, Context Compaction & Proposal-Clearing in RePPIT

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:smart-tokens-compaction-and-context-clearing`
- **Kind:** `course_concept`
- **Source:** `raw-material/transcripts/9-29-26-transcript.txt`
- **SHA-256:** `c7ad161830111a6c599abb60634e88406d0a506ccf323ca480f1c4e601ce1704`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** In Week 2's live RePPIT workflow (Research, Propose two orthogonal solutions, Plan, Implement, Test), practitioners treat only ~250k-450k tokens (roughly half to three-quarters of a 1M window) as useful 'smart tokens', compact proactively before hitting that ceiling, clear the session after picking one proposal so rejected alternatives do not linger, and route strong models to early design stages while using lighter models for implementation and testing.
2. **Why it helps:** Writing the chosen spec to disk and opening a clean session removes abandoned design branches and stale exploration turns that otherwise pull attention away from the winning plan; matching heavy models to architecture and lighter models to well-specified edits concentrates reasoning budget where ambiguity actually lives.
3. **Why that matters (information limit):** It removes the information and feedback-or-delay limits caused by stale working memory: an advertised 1M window still degrades past its smart-token threshold, and leftover rejected proposals silently steer implementation toward the wrong branch.
4. **Simple picture:** After comparing two kitchen blueprints on a table, you roll up the rejected drawing and lock it in a drawer before the builder starts cutting cabinets from the chosen sheet.
5. **Disproof test:** If keeping both accepted and rejected design proposals plus 800,000 tokens of raw exploration history in one uninterrupted session produced the same implementation accuracy and cost as clearing context after proposal selection and compacting at 250k-450k tokens, context clearing would add no value.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `table`, `choice`, `draft`, `fresh`, `mixup`
- **Question & purpose:** If a coding model claims a million-token window, why should you clear the chat right after choosing a design plan?
- **Plain answer:** Not every word in a huge window stays sharp. Once you pick one draft, leaving the rejected draft on the table invites a mixup during building. Saving the winning choice to a file and starting fresh keeps the work focused on one clear path.
- **Answer-changing condition:** For a tiny single-file copy tweak or one-line fix, spinning up separate research, proposal, and fresh-session steps costs more time than a direct one-turn edit.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Picture a movie director who auditions three script endings, then prints only the chosen ending on fresh paper for the camera crew so nobody shoots a scene from an old draft.
- **What the analogy does NOT preserve:** A human crew can usually recognize a crossed-out page as rejected, whereas a language model still attends to rejected proposal tokens sitting in the same conversation history.
- **Unfamiliar transfer puzzle:** An engineer uses one long 600,000-token chat to investigate a billing bug, debate three database migration options, pick Option B, and ask the agent to code it. The resulting patch accidentally mixes column names from Option A and Option B. What workflow change prevents this?
- **Same mechanism:** Both cases hit the information limit: past the smart-token band (~250k-450k tokens) and with rejected alternatives still live in history, stale tokens bleed into generation.

### Transfer Rubric

- **Strong:** Writes the chosen Option B design and explicit non-goals to a clean plan file, clears/resets the session before implementation so Option A is absent from context, and uses a strong model for planning with a lighter model for bounded edits.
- **Partial:** Suggests reminding the agent in a new message to ignore Option A, without clearing the bloated 600k-token session.
- **Misconception:** Believes that because the model supports 1,000,000 tokens, keeping the entire debate in one thread gives the model richer context.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Smart Tokens vs. Dumb Zone** | The usable portion of a context window (roughly 250k-450k tokens, or half to three-quarters of an advertised 1M window) before extra history starts hurting reasoning. |
| **RePPIT (Research, Propose, Plan, Implement, Test)** | A five-stage spec-driven workflow where the agent first documents current code, proposes two orthogonal options, writes a scoped design plan, then implements and verifies. |
| **Proposal-Boundary Context Clearing** | Persisting the chosen proposal to disk and starting a fresh agent session so discarded alternatives cannot confuse downstream implementation. |

### Evidence Boundaries

- **Boundaries:** Grounded in Mihail Eric's Week 2 Tuesday live RePPIT demonstration and cited compaction study range (250k-450k tokens); exact thresholds vary by model generation and task complexity.
- **Verification script:** `none`
- **Source spans:**
  - 9-29-26-transcript.txt lines 51-57 & 227-241: Effective 'smart tokens' are roughly half to three-quarters of advertised 1M capacity; compaction studies recommend compressing around 250,000-450,000 tokens.
  - 9-29-26-transcript.txt lines 127-151 & 233-236: Propose two orthogonal solutions (diminishing returns past two), then clear context after selecting one so unused tokens from the rejected proposal do not confuse the agent.
  - 9-29-26-transcript.txt lines 237-255: Use a strong model for Research/Propose/Plan and lighter models for Implement/Test; scale process weight from vanilla prompting (copy fixes) to full RePPIT (medium features and refactors).
