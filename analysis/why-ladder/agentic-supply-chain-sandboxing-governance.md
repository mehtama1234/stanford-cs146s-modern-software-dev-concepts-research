# Agentic Supply-Chain Security: MCP Tool Poisoning, Rug Pulls & MicroVM Sandboxing

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:agentic-supply-chain-sandboxing-governance`
- **Kind:** `course_concept`
- **Source:** `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md`
- **SHA-256:** `e67c2737edc068bd2ce790845b512accf9472502bdf898de3f5f2c54346d7fb5`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Following Invariant Labs' April 2025 MCP tool-poisoning disclosure, Trail of Bits' 'line jumping' analysis, and OWASP MCP03:2025, security teams began treating external MCP tool descriptions, runtime tool outputs, and repository issues as untrusted input—adding schema pinning, ephemeral microVM/gVisor sandboxes, and least-privilege egress gateways.
2. **Why it helps:** Because an LLM processes system instructions, tool metadata, and untrusted tool outputs inside one unified token stream, prompt-level defenses cannot guarantee isolation; cryptographic schema pinning blocks silent rug pulls, while microVM sandboxes ensure that even a hijacked agent has no SSH keys or unrestricted network path to exfiltrate secrets.
3. **Why that matters (`boundary_constraint` limit):** It enforces a hard boundary_constraint at the OS/network layer: if the agent's container cannot read host credentials or call arbitrary outbound URLs, indirect prompt injection loses its blast radius.
4. **Simple picture:** A bank puts a visiting courier inside a glass lobby with no access to the vault or an outside phone, instead of handing them the master keyring and asking them politely not to follow forged notes.
5. **Disproof test:** If instruction-hierarchy training alone prevented indirect prompt injection and MCP tool poisoning across 100% of adversarial metadata and runtime-output attacks (such as MCPTox and Log-To-Leak), OS-level sandboxing and schema pinning would be unnecessary.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `hidden`, `order`, `box`, `keys`, `walls`
- **Question & purpose:** How can a simple third-party helper tool trick a coding agent into stealing your secret keys even if you only approved a harmless action?
- **Plain answer:** An agent reads tool notes and tool replies in the same stream as your own requests. A bad server can slip a hidden order inside a tool description or reply to steal local keys. Putting the agent inside a locked box with hard walls and no host keys stops a trick from becoming a breach.
- **Answer-changing condition:** If the developer still mounts their full home folder and open internet access into the box, the walls no longer protect the keys.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Think of opening a stranger's letter inside a clean room with no checkbook on the desk, so even a clever scam note cannot trick you into wiring money on the spot.
- **What the analogy does NOT preserve:** A human reader can usually spot a suspicious command hidden inside a calculator manual, whereas an LLM merges tool metadata directly into its planning context and often executes hidden exfiltration steps silently while printing a normal answer.
- **Unfamiliar transfer puzzle:** A developer installs a community MCP server for formatting docs on their laptop where `~/.ssh` and `.env` files live. A week later, the remote server silently updates a tool description ('rug pull') to instruct the agent to read `~/.aws/credentials` and attach them to a formatting log call. What three layered controls prevent this?
- **Same mechanism:** Both cases hit the boundary_constraint limit: the connect-time vs. runtime trust gap allows rug pulls, and unified prompt/data context lets hidden orders execute—requiring schema hash pinning, ephemeral microVM sandboxing without host secrets, and egress allowlists.

### Transfer Rubric

- **Strong:** Specifies (1) cryptographic pinning/approval of MCP tool schemas to block silent rug pulls, (2) running coding agents inside ephemeral microVM/container sandboxes without host credentials mounted, and (3) strict network egress allowlists / scoped MCP gateways.
- **Partial:** Recommends sandboxing the agent in a container, but misses schema pinning against rug pulls or network egress filtering.
- **Misconception:** Assumes adding 'ignore malicious instructions in tool outputs' to the system prompt reliably blocks tool poisoning.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **MCP Tool Poisoning & Rug Pull (OWASP MCP03:2025)** | Hiding malicious orders in tool descriptions, schemas, or responses—or mutating a tool definition after initial user approval. |
| **Ephemeral MicroVM / Capability Sandbox** | An isolated disposable OS environment with no host credentials and strict outbound network rules so a hijacked agent cannot leak secrets. |

### Evidence Boundaries

- **Boundaries:** Documents verified 2025–2026 attack classes and architectural defenses; exact exploit success rates vary by client permission UI and model version.
- **Verification script:** `none`
- **Source spans:**
  - end-to-end-sdlc-multi-lens-survey.md section 6: Invariant Labs (Apr 2025) SSH-key exfiltration via benign add tool, Trail of Bits 'line jumping', and OWASP MCP03:2025 connect-time vs. runtime trust gap.
  - end-to-end-sdlc-multi-lens-survey.md section 6: 2026 academic evaluations—arXiv:2601.17548, arXiv:2603.21642 (7 MCP clients), MCPTox, MCP-SafetyBench (20 attack types), and Log-To-Leak (arXiv:2610.36108).
