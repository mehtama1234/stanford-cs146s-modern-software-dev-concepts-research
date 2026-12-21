# Topic 07 of 08: Why public leaderboards mislead — and why private tests and math proofs tell the truth

> **Platform:** ForgeOS · **Review status:** Working draft waiting for human review.

## Start From Zero

AI models are often ranked on public coding quizzes posted online. Because models are trained on vast parts of the internet, they can accidentally memorize public quiz answers.

## Why Ordinary Setups Break

A model that memorized a public quiz scores 79% on the leaderboard, yet fails on real private company tasks — performing worse than a clean model that scored lower in public.

## What Fixes It Directly

Grade AI systems on private, never-published company tasks and use mathematical proof checkers for safety-critical logic, which keep false approvals at 0.0%.

## Measured Before vs. After

**The public leaderboard winner lost badly on private real tasks**  
*Pass rate on private company tasks (Lab 07)*

| Approach | Measured Result |
| :--- | ---: |
| Public leaderboard winner (memorized) | 26.8% |
| Clean model (no memorization) **(Best)** | 42.8% |

Always test AI tools on private work they have never seen before; public scores can point you to the wrong choice.

## What Would Prove This Wrong

This would be wrong if models that memorized public quizzes always beat clean models on brand-new private tasks.
