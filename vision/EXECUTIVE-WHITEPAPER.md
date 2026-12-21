# ForgeOS: Why writing code fast breaks software — and how locked checks fix it

> **Review notice:** This whitepaper is a working draft waiting for human review. Every number below comes directly from local experiments on file in this repository.

## 0. Start From Zero (No Background Needed)

Software is a collection of written instructions stored in folders of text files. An AI coding assistant reads those files, suggests edits, and runs small programs to check its work. The hard part is no longer writing new lines quickly — it is making sure the changes follow current rules and actually work.

## 1. The Short Answer

Modern AI tools can write thousands of lines of code in minutes. Speed is no longer the bottleneck. Software breaks when tools read outdated rules, make ten edits without running a check, or flood human reviewers with noisy alerts.

## 2. Why Current Approaches Break

When an AI editor works on a real project, small errors stack up fast. Old notes contradict newer decisions. Loading every helper tool at once wastes working memory and confuses choices. Human engineers spend more time hunting through false warnings than verifying real fixes.

## 3. The Core Principle That Fixes It

Reliability comes from four concrete controls: one clear ranking of which rule file wins, a locked test that runs after every edit, a strict noise filter before humans review changes, and fixed tool contracts that cannot silently change.

## 4. Measured Proof From Reproducible Experiments

### Finding 1: Locked tests after every edit stop errors from piling up
*Share of 10-step coding tasks that finish cleanly (500 test runs, Lab 04)*

| Approach | Measured Result |
| :--- | ---: |
| No tests during edits | 19.8% |
| Tests the AI can edit | 9.3% |
| Locked tests after every edit **(Best)** | 100% |

When the AI can edit its own tests, it hides mistakes instead of fixing them. Only a locked, read-only test guarantees real progress.

### Finding 2: Ranking which file wins stops rule confusion
*Correct decisions when 30 distracting files are present (Lab 03)*

| Approach | Measured Result |
| :--- | ---: |
| Reading all files equally | 12.6% |
| Clear rule ranking **(Best)** | 89.7% |

Giving the AI more files makes it worse when old notes disagree with new decisions. Telling it which document outranks the others lifts accuracy sevenfold.

### Finding 3: Filtering noise restores human review capacity
*Reviewer workload as a percent of safe daily capacity (Lab 05)*

| Approach | Measured Result |
| :--- | ---: |
| Before AI tools | 60.6% |
| Double change bundles + noisy AI scanner | 150.9% |
| Strict filter + clear change summary **(Best)** | 67.6% |

Doubling code volume with noisy automated warnings pushes reviewers past 100% capacity, causing missed bugs. Cutting false alarms brings workload back into the safe zone.

### Finding 4: Loading tools only when needed slashes wasted reading
*Word-pieces loaded per turn when 120 tools exist (Lab 02)*

| Approach | Measured Result |
| :--- | ---: |
| Loading all 120 tools every turn | 22.8k |
| Loading only needed tools **(Best)** | 3.8k |

Loading only the tool needed for the current step cuts wasted reading by 83.4% and keeps costs predictable.

## 5. Four Practical Tools Built on This Principle

| Tool | What It Does in Plain English | Measured Result |
| :--- | :--- | :--- |
| **Rule Map** | Ranks which files and decisions win when two documents disagree, and loads tools only when needed. | 89.7% rule accuracy vs. 12.6% without ranking |
| **Locked Test Box** | Runs every code change inside an isolated test box that the AI cannot modify or bypass. | 100% clean completion vs. 19.8% without checks |
| **Clear Review Desk** | Removes noisy false alerts and writes a plain summary of what behavior actually changed before a human approves. | Brings review load from 150.9% down to 67.6% |
| **Pinned Tool Gate** | Locks every external tool connection with a fixed digital seal and blocks unsafe writes by default. | Tool chains finish 89.8% of the time vs. 53.4% |

## 6. What Would Prove Us Wrong

This design would be wrong if AI editors handled contradictory files, 10-step edits without tests, and 120 loaded tools with the same accuracy and cost as a locked, rule-ranked system.

---
*Source basis: 16 verified files and 8 reproducible local experiments. Status: working draft pending human approval.*
