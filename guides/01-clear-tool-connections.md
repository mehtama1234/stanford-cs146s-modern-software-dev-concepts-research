# Topic 01 of 08: Why clean tool connections beat guessing at chat instructions

> **Platform:** ForgeOS · **Review status:** Working draft waiting for human review.

## Start From Zero

An AI coding helper does not just chat with you. Behind the scenes, a wrapper program sends hidden notes, calls external tools (like file readers or issue trackers), and feeds the raw answers back into the AI.

## Why Ordinary Setups Break

When external tools return giant, messy walls of raw text or crash messages, they fill up the AI's working notes and leave it guessing what went wrong. Without clear input rules and safety locks on write actions, multi-step tasks stall.

## What Fixes It Directly

Inspect the exact messages passing between the wrapper and the AI, trim tool outputs down to only the needed fields, return clear error instructions that tell the AI whether to retry, and lock dangerous write actions behind an explicit check.

## Measured Before vs. After

**Clean tool outputs lift multi-step completion from 53.4% to 89.8%**  
*Share of multi-step tool tasks completed cleanly (500 runs, Lab 01)*

| Approach | Measured Result |
| :--- | ---: |
| Raw messy tool dumps (4,200 word-pieces) | 53.4% |
| Clean shaped outputs (380 word-pieces) **(Best)** | 89.8% |

Shrinking each tool reply by 91% and returning clear, structured error notes lifts task completion by 36.4 percentage points.

## What Would Prove This Wrong

This would be wrong if raw crash messages and giant unsorted replies completed multi-step tool chains just as reliably as clean, compact outputs.
