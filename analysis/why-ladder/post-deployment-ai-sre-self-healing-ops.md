# Post-Deployment AI SRE, Observability & Bounded Incident Remediation

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:post-deployment-ai-sre-self-healing-ops`
- **Kind:** `course_concept`
- **Source:** `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md`
- **SHA-256:** `e67c2737edc068bd2ce790845b512accf9472502bdf898de3f5f2c54346d7fb5`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Operations split cleanly into pre-alert AIOps (statistical alert deduplication) and post-alert AI SRE agents (Resolve AI, Datadog Bits AI SRE, HolmesGPT, evaluated on AIOpsLab/ITBench) that invoke read-only infrastructure tools (kubectl, logs, traces, deploy diffs) to investigate root causes and draft remediations.
2. **Why it helps:** During a 3 a.m. outage, an agent can query ten telemetry sources and correlate recent commits in seconds—collapsing mean-time-to-investigate—while keeping production mutations behind human approval or reversible runbooks.
3. **Why that matters (`feedback_or_delay` limit):** It compresses the feedback_or_delay limit of incident diagnosis without crossing the boundary_constraint of irreversible production blast radius from a hallucinated root cause.
4. **Simple picture:** An ER triage nurse pulls lab results, past charts, and vital trends onto one clipboard in 60 seconds so the doctor can decide whether to operate, rather than starting surgery automatically.
5. **Disproof test:** If AI SRE agents diagnosed root causes no faster than manual dashboard paging, or if autonomous write-remediation never caused secondary outages from misdiagnosed alerts, the read-only investigation vs. gated-remediation boundary would not hold.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `clues`, `fast`, `wrong`, `damage`, `gate`
- **Question & purpose:** When a live service crashes at night, why do teams let AI agents investigate right away yet hesitate to let them run production fixes alone?
- **Plain answer:** An agent can gather logs, metrics, and recent deploys far faster than a sleepy human, putting the right clues on one screen in minutes. Yet a wrong guess during an outage can cause huge damage. Keeping investigation fast and automatic while holding a human gate on live changes gives speed without reckless risk.
- **Answer-changing condition:** If a fix is strictly bounded and reversible—like rolling back a single failed canary deploy—automated remediation can run safely without waiting for a human.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Think of a fire-alarm panel that pinpoints the exact floor and sensor that tripped in seconds, while still requiring a firefighter to shut off the building's main gas valve.
- **What the analogy does NOT preserve:** A smoke sensor rarely hallucinates a plausible story, whereas an AI SRE can weave real log snippets into a convincing but wrong causal explanation unless every claim is anchored to raw evidence.
- **Unfamiliar transfer puzzle:** A cloud team connects an AI SRE agent with full write permissions to Kubernetes. During a database latency spike, the agent misreads timeout logs as a memory leak and restarts all primary pods, turning a slowdown into a full outage. How should permissions and workflows be redesigned?
- **Same mechanism:** Both cases balance feedback_or_delay against boundary_constraint: keep read-only telemetry investigation automated for speed, require evidence-backed confidence links, and restrict write actions to reversible guardrailed playbooks or human approval.

### Transfer Rubric

- **Strong:** Separates read-only investigation (logs/traces/deploys with cited evidence) from write remediation, restricts autonomous actions to pre-approved reversible steps (e.g., canary rollback), and requires human sign-off on high-blast-radius changes.
- **Partial:** Removes Kubernetes write permissions from the agent, but misses evidence-citation requirements or safe reversible automation boundaries.
- **Misconception:** Assumes a smarter model eliminates the need for read/write privilege separation in production.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **AIOps vs. AI SRE** | Statistical alert noise-reduction before a page (AIOps) versus multi-step tool-calling incident investigation after a page (AI SRE). |
| **AIOpsLab / ITBench** | Academic benchmarks (MLSys 2025 / ICML 2025) evaluating autonomous cloud incident diagnosis and remediation agents. |

### Evidence Boundaries

- **Boundaries:** Reflects 2025–2026 academic benchmarks and commercial AI SRE architectures; exact MTTR reductions vary widely by telemetry hygiene.
- **Verification script:** `none`
- **Source spans:**
  - end-to-end-sdlc-multi-lens-survey.md section 4: AIOpsLab (MLSys 2025) and ITBench (ICML 2025) benchmarks; clean industry separation between pre-alert AIOps and post-alert AI SRE (Resolve AI, Traversal, Datadog Bits AI SRE, HolmesGPT).
  - cs146s-syllabus-2025-2026.json fall_2025.weeks[8]: Resolve AI guest lecture on post-deployment operations and multi-agent troubleshooting.
