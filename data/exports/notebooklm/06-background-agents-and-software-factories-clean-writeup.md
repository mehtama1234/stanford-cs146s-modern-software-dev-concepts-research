# What separates a background coding fleet that merges real PRs from one that floods teams with slop? — Clean Companion Writeup

> **Domain:** `stanford-cs146s-modern-software-dev-concepts-research` · **Fundamental Limit:** `feedback_or_delay` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** When agents run in parallel cloud workshops from issue to pull request, what keeps them from flooding maintainers with unwanted code?

Each helper needs its own isolated room to boot the app and run tests without colliding with others. Yet a fast fleet with vague goals only floods reviewers with broken work. A human owner must set a clear goal, own the automated gate, and align with real maintainers before shipping.

## 2. 5-Rung Why-Ladder
1. **What changed:** CS146S Weeks 8–10 move from synchronous laptop chat to isolated background agent workspaces (Stripe Minions, Monaco), human-on-the-loop Software Factories, and real merged PRs into 15 OSS partner repos.
2. **Why it helps:** Per-agent sandboxes eliminate local file/database collisions and let agents verify runtime behavior asynchronously, while real OSS maintainer gates enforce intent alignment and codebase fit.
3. **Why that matters:** It resolves the feedback_or_delay and waiting limits of single-threaded laptop coding only when paired with clear specs and external quality bars.
4. **Simple picture:** A modern bottling plant lets machines fill thousands of bottles in separate lanes while engineers own the pressure sensors and reject gates—and the supermarket still refuses any crate that leaks.
5. **What would disprove it:** If unreviewed autonomous agent fleets running on shared staging environments with vague tickets achieved high merge rates into mature OSS repositories, isolated sandboxes and human-on-the-loop intent alignment would be unnecessary.

## 3. Analogy & Where It Breaks
- **Familiar example:** A test kitchen gives each cook a separate station with identical stoves and ingredients, while the head chef approves the menu and tastes every dish before service.
- **Where it breaks:** Kitchen stations do not face git merge conflicts or credential-egress rules when parallel agents touch overlapping modules in the same repository.

## 4. Active-Recall Transfer Check
- **Scenario:** A startup launches 10 overnight background agents against one shared staging database on vague tickets. By morning tests cross-contaminate and 9 of 10 PRs conflict or miss the real need.
- **Question:** *What two prerequisites were missing before scaling fleet concurrency?*
- **Strong answer:** Identifies missing per-agent environment/database isolation and underspecified tickets, recommending ephemeral sandboxes plus crisp executable specs and human-on-the-loop intent gates.
- **Common misconception:** Assumes higher agent concurrency automatically increases merged feature throughput.
