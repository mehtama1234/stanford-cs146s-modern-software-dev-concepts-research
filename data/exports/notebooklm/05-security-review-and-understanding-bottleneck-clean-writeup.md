# Why does doubling AI pull requests double review time while noisy AI scanners get ignored? — Clean Companion Writeup

> **Domain:** `stanford-cs146s-modern-software-dev-concepts-research` · **Fundamental Limit:** `incentive_or_proxy_gap` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** When AI writes clean-looking code twice as fast, why do reviews stall and security alarms lose trust?

Sending twice as many diffs into the same human review queue makes work pile up. Noisy AI security tools raise four false alarms for every real flaw, which breaks trust and pushes tired people to skim neat diffs. Steady rule checks, smaller diffs, and short proof quizzes protect quality.

## 2. 5-Rung Why-Ladder
1. **What changed:** CS146S Weeks 6–7 pair deterministic SAST/SCA blocking gates with evidence-filtered adversarial AI review, smaller scoped PRs, and active comprehension checks (explain-diff).
2. **Why it helps:** Moving deterministic low-noise checks to the blocking gate removes 82–86% false-alarm triage, shrinking diffs relieves queueing congestion, and behavioral quizzes expose uncomprehended side effects before merge.
3. **Why that matters:** It directly confronts the incentive_or_proxy_gap: neat AI syntax and noisy proxy scanners create false confidence and rubber-stamping unless anchored by deterministic checks and real human understanding.
4. **Simple picture:** A smoke alarm that screams five times a day over burnt toast gets unplugged, and doubling assembly-line speed with one inspector creates a pile of unchecked boxes.
5. **What would disprove it:** If uncalibrated LLM security scanners ran deterministically below 5% false positives and doubling AI PR volume never raised human review wait times or escaped defects, review and security noise would not bottleneck delivery.

## 3. Analogy & Where It Breaks
- **Familiar example:** An airport checkpoint doubles incoming bags while setting the metal detector so loosely that four in five bags beep falsely; lines stall and guards wave bags through.
- **Where it breaks:** A metal detector beeps consistently on the same object, whereas an LLM scanner is non-deterministic and can flag different lines across reruns of identical code.

## 4. Active-Recall Transfer Check
- **Scenario:** A team adds coding agents (PRs double) and a blocking LLM security bot. Review time doubles, 80% of alerts are false positives, and developers start adding bypass tags.
- **Question:** *How should they redesign the CI and review pipeline?*
- **Strong answer:** Uses deterministic SAST/SCA + locked tests as blocking gates, moves LLM review to evidence-gated advisory triage, enforces small atomic diffs, and adds explain-diff comprehension checks.
- **Common misconception:** Assumes stricter prompt instructions make LLM security scanning deterministic.
