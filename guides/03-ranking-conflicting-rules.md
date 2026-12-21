# Topic 03 of 08: How an AI knows which rule is true when two files in a project disagree

> **Platform:** ForgeOS · **Review status:** Working draft waiting for human review.

## Start From Zero

Real software folders accumulate years of notes, guides, and decision records. Often an older overview document says one thing while a newer engineering decision says the opposite.

## Why Ordinary Setups Break

When an AI reads all files with equal weight, conflicting rules cancel out or pull it toward the oldest, loudest summary. Adding more background files actually lowers accuracy when those files disagree.

## What Fixes It Directly

Provide a short, explicit Rule Map at the top of the project that ranks authority from highest to lowest: live tests and active contracts first, dated accepted decisions second, and older summaries last.

## Measured Before vs. After

**An explicit Rule Map lifts accuracy from 12.6% to 89.7%**  
*Correct rule choices when 30 distracting files are present (Lab 03)*

| Approach | Measured Result |
| :--- | ---: |
| No rule ranking (all files equal) | 12.6% |
| Explicit Rule Map **(Best)** | 89.7% |

Ranking which document outranks the others turns a confusing 30-file folder into a clear 89.7%-accurate workspace.

## What Would Prove This Wrong

This would be wrong if AI assistants consistently picked newer decisions over outdated overview files without being given a ranking.
