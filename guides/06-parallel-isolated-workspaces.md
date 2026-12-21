# Topic 06 of 08: Why running ten AI helpers in one shared folder fails — and why separate clean boxes work

> **Platform:** ForgeOS · **Review status:** Working draft waiting for human review.

## Start From Zero

Teams want to speed up work by running 10 AI assistants in parallel on different tasks at the same time.

## Why Ordinary Setups Break

If parallel helpers share the same workspace or work from vague instructions, they overwrite each other's files, break shared tests, and produce messy changes that human maintainers reject 83% of the time.

## What Fixes It Directly

Give every parallel helper its own temporary, isolated copy of the project and a crisp one-page specification of the exact behavior required.

## Measured Before vs. After

**Isolated workspaces + clear specs lift acceptance from 16.8% to 78.2%**  
*Share of parallel AI changes accepted by human maintainers (Lab 06)*

| Approach | Measured Result |
| :--- | ---: |
| Shared workspace + vague goals | 16.8% |
| Isolated boxes + clear one-page specs **(Best)** | 78.2% |

Clean isolation and clear upfront rules turn chaotic parallel runs into a nearly fivefold higher acceptance rate.

## What Would Prove This Wrong

This would be wrong if 10 parallel agents sharing one workspace with vague instructions matched isolated, spec-guided runs.
