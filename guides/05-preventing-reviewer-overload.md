# Topic 05 of 08: Why doubling code speed overwhelms human reviewers — and how noise filters fix it

> **Platform:** ForgeOS · **Review status:** Working draft waiting for human review.

## Start From Zero

Before new code goes live, a senior human engineer must read and approve each proposed bundle of changes. AI tools make it easy to generate twice as many change bundles every day.

## Why Ordinary Setups Break

When change volume doubles and noisy AI bug scanners flag 85% false alarms, reviewer workload jumps past 100% of daily capacity. Overloaded queues grow without bound, and exhausted humans start rubber-stamping risky changes.

## What Fixes It Directly

Run strict rule-based scanners that never invent false alarms, keep every change bundle small, and attach a plain-language summary of what behavior actually changed before a human looks at it.

## Measured Before vs. After

**Strict filtering brings reviewer load from 150.9% back down to 67.6%**  
*Human reviewer load as a percent of safe capacity (Lab 05)*

| Approach | Measured Result |
| :--- | ---: |
| Normal load before AI | 60.6% |
| Double volume + noisy scanner | 150.9% |
| Strict filter + clear summary **(Best)** | 67.6% |

Controlling false alarms and change size keeps human reviewers well below 75% capacity so real bugs get caught.

## What Would Prove This Wrong

This would be wrong if human teams could review double the code volume plus 85% false warnings without queue backlog or missed bugs.
