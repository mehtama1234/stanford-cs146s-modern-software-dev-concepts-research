# Deep Survey 08: Legacy Migrations, AI SRE, Prompt-Cache Economics & MCP Supply-Chain Security

## Verified Local Sources
- `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md` (Sections 3–6)
- `analysis/why-ladder/large-scale-legacy-migration-codebase-indexing.json`
- `analysis/why-ladder/post-deployment-ai-sre-self-healing-ops.json`
- `analysis/why-ladder/coding-agent-inference-cache-speculative-economics.json`
- `analysis/why-ladder/agentic-supply-chain-sandboxing-governance.json`
- `experiments/results/summary.json` (`lab_5_prompt_cache_economics`)

## Evidence-Pinned Findings
1. **Hybrid AST + LLM Migrations (`end-to-end-sdlc-multi-lens-survey.md`):** Google's ACM FSE 2025 study (`arXiv:2504.09691`) across **39 migrations (595 CLs, 93,574 edits)** in a 500M+ LOC Ads codebase generated **74.45%** of changes via LLM and cut total migration time by **~50%**—relying on deterministic static discovery + LLM local edits + compiler/test checks.
2. **Post-Deployment AI SRE:** Clean split between pre-alert AIOps and post-alert AI SRE (`AIOpsLab`, `ITBench`, Resolve AI, Datadog Bits AI SRE, HolmesGPT)—automating read-only telemetry investigation while gating high-blast-radius production writes.
3. **Prompt-Cache Prefix Stability & Tiered Routing (`lab_5_prompt_cache_economics`):** Over an 80-turn session (`4.44M` cumulative input tokens), keeping a byte-identical cached prefix (~90% read discount) plus 65% fast/diffusion model routing cuts session cost by **89.7%** (`$22.88 -> $2.36`).
4. **MCP Supply-Chain Security (`OWASP MCP03:2025`):** Invariant Labs (SSH-key exfiltration via benign `add` tool), Trail of Bits ("line jumping"), MCPTox, and Log-To-Leak (`arXiv:2610.36108`) expose the connect-time vs. runtime trust gap—requiring schema hash pinning, ephemeral microVM sandboxes without host secrets, and egress allowlists.

## Evidence Boundaries
Verified from pinned 2025–2026 primary sources in `end-to-end-sdlc-multi-lens-survey.md` and deterministic `lab_5_prompt_cache_economics`.
