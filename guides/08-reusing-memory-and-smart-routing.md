# Topic 08 of 08: Why long AI sessions get expensive fast — and how reusing identical notes cuts cost by 90%

> **Platform:** ForgeOS · **Review status:** Working draft waiting for human review.

## Start From Zero

Every time an AI takes a new step in an 80-step session, it re-reads the entire conversation from the start. That means total reading grows like a snowball as sessions get longer.

## Why Ordinary Setups Break

If you change even one timestamp or reorder a single rule at the top of the prompt, the server cannot reuse its saved memory and charges you full price to re-read everything from scratch on every turn.

## What Fixes It Directly

Keep the top of the prompt identical down to the last character so the server reuses its saved memory at a steep discount, and route 60% of simple steps to a smaller, faster model.

## Measured Before vs. After

**Stable prompt memory + smart routing cuts 80-turn cost by 89.7%**  
*Total cost for one 80-step coding session (Lab 08)*

| Approach | Measured Result |
| :--- | ---: |
| Re-reading from scratch on large model | 22.88 USD |
| Reused memory + fast routing **(Best)** | 2.36 USD |

Keeping static instructions fixed at the top and routing routine steps to a smaller model slashes session spend from $22.88 to $2.36.

## What Would Prove This Wrong

This would be wrong if re-reading full conversation history on every turn cost the same as reusing identical cached prefixes.
