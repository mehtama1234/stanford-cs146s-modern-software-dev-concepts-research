---
course: stanford-cs146s-modern-software-dev-concepts-research
fundamental_limit: boundary_constraint
review_status: draft_awaiting_meaning_review
claims_allowed: false
---

# Modern AI Software Development From First Principles

> Shipping real software with AI is a verification and ownership problem — not a typing-speed problem — because unchecked code velocity floods reviewers and breaks stale assumptions.

## Deterministic Guardrails and Ownership Maps Beat Raw Code Volume
<!-- section:core -->
*Doubling pull requests nearly doubles review time unless deterministic hooks, clean authority maps, and noise-free checks filter every edit before a human sees it.*

**The Question:** Why do software teams adopting AI coding tools often watch pull-request queues swell and false security alerts pile up instead of shipping cleanly?

Modern coding agents can write large code changes in seconds. Yet real engineering teams quickly hit a paradox. When pull-request volume nearly doubles, review time climbs almost as fast. Noisy scanners drown engineers in false alarms, and stale design docs steer agents into the wrong files. Teams that actually ship faster wrap models in deterministic guardrails. They load concise instructions only when needed, keep one clear file-ownership map, and run strict automated hooks before human review.

## Five Whys: From Flooded Review Queues Down to Verification Boundaries
<!-- section:whys -->
*Five steps from fast AI code generation down to why deterministic software gates rule.*

1. **Why does generating twice as many pull requests fail to double real team shipping speed?**
   Human review, integration testing, and debugging stay slow, so flooding the queue with unverified drafts simply shifts the bottleneck from typing to reviewing.
2. **Why do automated security scanners often slow teams down instead of protecting them?**
   When roughly four out of five scanner alerts are false alarms, engineers stop trusting the warnings and begin ignoring real vulnerabilities mixed inside the noise.
3. **Why do coding agents frequently break working systems even when given full repository access?**
   Large repositories contain outdated docs and conflicting comments; without a clear authority map naming the single source of truth, agents faithfully follow stale instructions.
4. **Why do deterministic pre-commit hooks and progressive skill loading improve real reliability?**
   Deterministic hooks enforce exact formatting, types, and tests every single time with zero guesswork, while loading only relevant instructions keeps context focused and clean.
5. **What hard limit sits at the bottom?**
   Probabilistic code generation always carries a nonzero error rate; safe software delivery requires deterministic boundary checks and unambiguous ownership around every automated edit.

## Where AI Software Workflows Win — and Where They Stop
<!-- section:boundary -->
*The exact boundary between automated engineering speed and human judgment.*

- **What Works Today:** Deterministic test and type hooks, progressive task-specific instructions, clear repository authority maps, and low-noise security checks verified against real execution paths.
- **Physical Reality:** A strict type checker and automated test suite reject a broken database migration in two seconds every time, whereas asking a language model to promise it wrote safe code still lets silent bugs through.
- **Where This Rule Stops:** Automated hooks verify compliance with known rules and tests, but they cannot invent clean product architecture or resolve ambiguous business tradeoffs across teams.
- **What Would Prove This Wrong:** If teams shipping rapid agent-generated code with zero deterministic hooks, zero authority maps, and raw noisy scanners shipped faster with fewer incidents than gated teams, deterministic guardrails would not matter.

*Draft under human review.*
