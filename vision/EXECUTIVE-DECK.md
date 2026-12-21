# ForgeOS — 6-Slide Plain-Language Executive Deck

> *A plain-language guide to building reliable software with AI coding assistants.*  
> **Review status:** Working draft waiting for human review.

---

## Slide 1 · Start From Zero & The Core Insight
### Why writing code fast breaks software — and how locked checks fix it

**Start from zero:** Software is a collection of written instructions stored in folders of text files. An AI coding assistant reads those files, suggests edits, and runs small programs to check its work. The hard part is no longer writing new lines quickly — it is making sure the changes follow current rules and actually work.

Modern AI tools can write thousands of lines of code in minutes. Speed is no longer the bottleneck. Software breaks when tools read outdated rules, make ten edits without running a check, or flood human reviewers with noisy alerts.

- **Verified sources:** 16 primary files
- **Passing experiments:** 8 of 8 reproducible local runs
- **Approval status:** Waiting for human review

---

## Slide 2 · Measured Proof #1
### Locked tests after every edit stop errors from piling up
*Share of 10-step coding tasks that finish cleanly (500 test runs, Lab 04)*

- **No tests during edits:** 19.8%
- **Tests the AI can edit:** 9.3%
- **Locked tests after every edit:** 100% ← Best

When the AI can edit its own tests, it hides mistakes instead of fixing them. Only a locked, read-only test guarantees real progress.

---

## Slide 3 · Measured Proof #2
### Ranking which file wins stops rule confusion
*Correct decisions when 30 distracting files are present (Lab 03)*

- **Reading all files equally:** 12.6%
- **Clear rule ranking:** 89.7% ← Best

Giving the AI more files makes it worse when old notes disagree with new decisions. Telling it which document outranks the others lifts accuracy sevenfold.

---

## Slide 4 · How It Works (First Principles)
### Why ForgeOS fixes the root cause directly

**Why ordinary setups break:** When an AI editor works on a real project, small errors stack up fast. Old notes contradict newer decisions. Loading every helper tool at once wastes working memory and confuses choices. Human engineers spend more time hunting through false warnings than verifying real fixes.

**What fixes it directly:** Reliability comes from four concrete controls: one clear ranking of which rule file wins, a locked test that runs after every edit, a strict noise filter before humans review changes, and fixed tool contracts that cannot silently change.

---

## Slide 5 · Four Practical Tools
### What ForgeOS delivers in everyday terms

- **Tool A — Rule Map:** Ranks which files and decisions win when two documents disagree, and loads tools only when needed. *(Measured result: 89.7% rule accuracy vs. 12.6% without ranking)*
- **Tool B — Locked Test Box:** Runs every code change inside an isolated test box that the AI cannot modify or bypass. *(Measured result: 100% clean completion vs. 19.8% without checks)*
- **Tool C — Clear Review Desk:** Removes noisy false alerts and writes a plain summary of what behavior actually changed before a human approves. *(Measured result: Brings review load from 150.9% down to 67.6%)*
- **Tool D — Pinned Tool Gate:** Locks every external tool connection with a fixed digital seal and blocks unsafe writes by default. *(Measured result: Tool chains finish 89.8% of the time vs. 53.4%)*

---

## Slide 6 · What Would Prove Us Wrong

This design would be wrong if AI editors handled contradictory files, 10-step edits without tests, and 120 loaded tools with the same accuracy and cost as a locked, rule-ranked system.

*Every figure comes from reproducible local experiments on file. No claim is marked approved until a human reviewer signs off.*
