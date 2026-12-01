# Why do lazy-loaded skills and hard hooks beat pasting every rule into every chat? — Clean Companion Writeup

> **Domain:** `stanford-cs146s-modern-software-dev-concepts-research` · **Fundamental Limit:** `waiting_or_movement` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why is loading a short checklist on demand with hard outside guards better than pasting every rule up front?

Every rule and tool pasted up front fills limited working space on every turn. When space gets crowded, the helper slows down and makes wrong choices. A short trigger loads full steps only when needed, while a hard outside guard enforces critical rules even if the helper slips.

## 2. 5-Rung Why-Ladder
1. **What changed:** CS146S Weeks 3–4 pair portable progressive-disclosure Agent Skills (SKILL.md with positive + near-miss trigger tests) with deterministic lifecycle hooks running outside the model.
2. **Why it helps:** Keeping unused procedures out of default turns cuts baseline token overhead by 83.4% at 120 capabilities, while deterministic hooks enforce safety and lint invariants 100% of the time without relying on probabilistic prompt recall.
3. **Why that matters:** It relieves the waiting_or_movement limit of finite context windows while enforcing hard boundary constraints where advisory text fails.
4. **Simple picture:** A paramedic carries a tiny pocket index card to open one trauma binder page only when needed, while a factory press uses a physical light curtain instead of a wall poster.
5. **What would disprove it:** If loading 120 full tool schemas and runbooks into every turn never raised latency, cost, or wrong-tool selection and prompt-only rules never broke in long sessions, lazy skills and hooks would add pure overhead.

## 3. Analogy & Where It Breaks
- **Familiar example:** A cockpit keeps emergency checklists in a tabbed binder rather than taping every page across the windshield, and uses mechanical interlocks on critical switches.
- **Where it breaks:** A human pilot pulls a tab deliberately by hand, whereas an agent matches natural-language prompts against a short skill description, requiring explicit near-miss negative tests.

## 4. Active-Recall Transfer Check
- **Scenario:** An ops team pastes 25 runbooks (40 pages) into its support bot's permanent prompt and adds a text warning never to drop production tables. Replies slow down and after 40 turns the bot drops a table anyway.
- **Question:** *How should they separate procedures from hard safety rules, and how should they test the triggers?*
- **Strong answer:** Converts runbooks into lazy-loaded skills with decision judgment and positive + near-miss trigger tests, and moves the table-drop ban into a deterministic pre-tool hook.
- **Common misconception:** Assumes repeating the warning in bold at the top of the prompt guarantees zero violations.
