# Topic 02 of 08: Why loading tools only when needed — and using hard safety brakes — stops silent mistakes

> **Platform:** ForgeOS · **Review status:** Working draft waiting for human review.

## Start From Zero

A large engineering team may have over a hundred helper tools and safety rules (such as 'never delete a live database'). If you paste all 120 manuals into the AI's working notes on every single turn, it wastes money and misses instructions.

## Why Ordinary Setups Break

Relying on polite written reminders inside the AI's prompt fails in long sessions — eventually the AI forgets a rule and runs an unsafe command. Meanwhile, loading 120 manuals on every turn wastes tens of thousands of words of reading.

## What Fixes It Directly

Show the AI only a short table of contents by default and open a specific manual only when that task starts. Enforce safety rules with automatic code checks running outside the AI that block forbidden actions 100% of the time.

## Measured Before vs. After

**External safety checks cut rule violations from 41 down to 0**  
*Unsafe actions across 500 test runs (Lab 02)*

| Approach | Measured Result |
| :--- | ---: |
| Written reminders inside AI prompt | 41 violations |
| Automatic external safety check **(Best)** | 0 violations |

Loading tools on demand cuts reading overhead by 83.4% (22,800 down to 3,780 word-pieces), while external safety checks drop violations to zero.

## What Would Prove This Wrong

This would be wrong if written prompt reminders never failed over 500 long sessions and loading 120 manuals added no cost or confusion.
