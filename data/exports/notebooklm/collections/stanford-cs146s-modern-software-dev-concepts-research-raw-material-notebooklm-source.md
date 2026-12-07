# stanford-cs146s-modern-software-dev-concepts-research — Collection: raw-material

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-07`) | Files: 31

## Source: `raw-material/assignments/fall2025/README.md`

# Assignments for CS146S: The Modern Software Developer

This is the home of the assignments for [CS146S: The Modern Software Developer](https://themodernsoftware.dev), taught at Stanford University fall 2025.

## Repo Setup
These steps work with Python 3.12.

1. Install Anaconda
   - Download and install: [Anaconda Individual Edition](https://www.anaconda.com/download)
   - Open a new terminal so `conda` is on your `PATH`.

2. Create and activate a Conda environment (Python 3.12)
   ```bash
   conda create -n cs146s python=3.12 -y
   conda activate cs146s
   ```

3. Install Poetry
   ```bash
   curl -sSL https://install.python-poetry.org | python -
   ```

4. Install project dependencies with Poetry (inside the activated Conda env)
   From the repository root:
   ```bash
   poetry install --no-interaction
   ```

## Source: `raw-material/assignments/fall2025/week1/README.md`

## LLM Prompting Playground

Practice core LLM prompting techniques essential to using and understanding coding LLMs. The full assignment description
is provided at [assignment.md](./assignment.md)

## Source: `raw-material/assignments/fall2025/week5/README.md`

# Week 5

Minimal full‑stack starter for experimenting with autonomous coding agents.

- FastAPI backend with SQLite (SQLAlchemy)
- Static frontend (no Node toolchain needed)
- Minimal tests (pytest)
- Pre-commit (black + ruff)
- Tasks to practice agent-driven workflows

## Quickstart

1) Create and activate a virtualenv, then install dependencies

```bash
cd /Users/mihaileric/Documents/code/modern-software-dev-assignments
python -m venv .venv && source .venv/bin/activate
pip install -e .[dev]
```

2) (Optional) Install pre-commit hooks

```bash
pre-commit install
```

3) Run the app (from `week5/`)

```bash
cd week5 && make run
```

Open `http://localhost:8000` for the frontend and `http://localhost:8000/docs` for the API docs.

## Structure

```
backend/                # FastAPI app
frontend/               # Static UI served by FastAPI
data/                   # SQLite DB + seed
docs/                   # TASKS for agent-driven workflows
```

## Tests

```bash
cd week5 && make test
```

## Formatting/Linting

```bash
cd week5 && make format
cd week5 && make lint
```

## Configuration

Copy `.env.example` to `.env` (in `week5/`) to override defaults like the database path.

## Source: `raw-material/assignments/fall2025/week7/README.md`

# Week 7

Slightly enhanced full‑stack starter (copied from Week 5) with a few backend improvements.

- FastAPI backend with SQLite (SQLAlchemy)
- Static frontend (no Node toolchain needed)
- Minimal tests (pytest)
- Pre-commit (black + ruff)
- Enhancements over Week 5:
  - Timestamps on models (`created_at`, `updated_at`)
  - Pagination and sorting for list endpoints
  - Optional filters (e.g., filter action items by completion)
  - PATCH endpoints for partial updates

## Quickstart

1) Create and activate a virtualenv, then install dependencies

```bash
cd /Users/mihaileric/Documents/code/modern-software-dev-assignments
python -m venv .venv && source .venv/bin/activate
pip install -e .[dev]
```

2) (Optional) Install pre-commit hooks

```bash
pre-commit install
```

3) Run the app (from `week6/`)

```bash
cd week7 && make run
```

Open `http://localhost:8000` for the frontend and `http://localhost:8000/docs` for the API docs.

## Structure

```
backend/                # FastAPI app
frontend/               # Static UI served by FastAPI
data/                   # SQLite DB + seed
docs/                   # TASKS for agent-driven workflows
```

## Tests

```bash
cd week7 && make test
```

## Formatting/Linting

```bash
cd week7 && make format
cd week7 && make lint
```

## Configuration

Copy `.env.example` to `.env` (in `week7/`) to override defaults like the database path.

## Source: `raw-material/assignments/fall2026/README.md`

# Assignments for CS146S: The Modern Software Developer

This is the home of the assignments for [CS146S: The Modern Software Developer](https://themodernsoftware.dev), taught at Stanford University fall 2026.

## Repo Setup
These steps work with Python 3.12.

1. Install Anaconda
   - Download and install: [Anaconda Individual Edition](https://www.anaconda.com/download)
   - Open a new terminal so `conda` is on your `PATH`.

2. Create and activate a Conda environment (Python 3.12)
   ```bash
   conda create -n cs146s python=3.12 -y
   conda activate cs146s
   ```

3. Install Poetry
   ```bash
   curl -sSL https://install.python-poetry.org | python -
   ```

4. Install project dependencies with Poetry (inside the activated Conda env)
   From the repository root:
   ```bash
   poetry install --no-interaction
   ```

## Source: `raw-material/assignments/fall2026/week1/assignment.md`

# Week 1: Trace Dissection of a Real Claude Code Session

## Assignment Overview

This week you will put a real Claude Code session behind a proxy, capture the actual HTTP requests it sends, and **dissect them**. You are not building anything new. You are reading someone else's production system at the level of detail where its design decisions become visible.

### Learning Goals

- **Trace** a real coding session from a production-grade coding agent and understand its call structure.
- **Identify** how prompting, tool schemas, and model responses interact during a non-trivial coding task.
- **Reflect** on which behaviors you would replicate, and which you would change, in your own custom agents.

## Materials

- **[Intercepting Claude Code Requests](https://www.ai.moda/en/blog/tutorial-intercepting-claude-code-requests)**: the technique this assignment is built on. Read it first.
- **[Anthropic Messages API reference](https://docs.claude.com/en/api/messages)**: the request shape you will be reading (`system`, `tools`, `messages`).
- **[Claude Code settings reference](https://docs.claude.com/en/docs/claude-code/settings)**: how user-level (`~/.claude/settings.json`) and project-level (`.claude/settings.json`) settings work.

## Setup

**Prerequisite: Claude Code**. Stanford provides access to Claude Code via your SUNet ID. If you haven't activated your account yet, [request access](https://uit.stanford.edu/service/claude), then [install and sign in](https://code.claude.com/docs/en/setup). After your account is approved and you have completed the install, confirm with `claude --version` and record that version in your writeup.

**1. Install mitmproxy:**

- **macOS**: `brew install --cask mitmproxy`.
- **Windows**: run the installer from [mitmproxy.org](https://mitmproxy.org/), which puts `mitmweb` on your `PATH`.
- **Linux, or any platform**: `pip install mitmproxy`, inside the course conda env if you made one.

**2. Start it as a reverse proxy:**

```bash
mitmweb --listen-host 127.0.0.1 --listen-port 58888 \
        --web-open-browser --mode reverse:https://api.anthropic.com \
        -w session.flows
```

Traffic sent to `127.0.0.1:58888` is forwarded to the real API; the inspection UI opens at `http://localhost:8081`. Reverse mode means you point Claude Code at a plain-HTTP local address, so there is no CA certificate to install. `-w session.flows` saves every flow to disk; run the command from a directory **outside** any git repo so the capture file won't be committed by accident.

**3. Point Claude Code at it**: in the repo you will use for Part I, create a **project-level** `.claude/settings.json`:

```json
{
  "env": {
    "ANTHROPIC_BASE_URL": "http://127.0.0.1:58888",
    "ENABLE_TOOL_SEARCH": "true"
  }
}
```

> ⚠️ **Don't put this in `~/.claude/settings.json`!** Otherwise, any Claude Code session on your machine will land in your capture (and sessions won't work once `mitmweb` is stopped).

**4. Verify**: start a new `claude` session, send anything, and confirm a `POST /v1/messages` flow appears in mitmweb.

**5. Post-Assignment**: when you're done, delete the repo's `.claude/settings.json` (or its `env` block) and stop `mitmweb`.

## Part I: Capture a Session (15 pts)

Run **one** session under the proxy meeting all four requirements:

1. **Multi-file**: touches at least two files.
2. **Fails at least once**: you need an error-recovery sequence. Breaking a test on purpose is the reliable way to get one.
3. **Long enough to plan**: the agent should make an explicit plan, not fire a single tool call: a task list, plan mode, or a plan file.
4. **Your own repo**: a scratch project, not this one.

**Task ideas**, if you'd rather not invent one:

- Delete a function that other modules import, then ask Claude to restore full functionality with the tests passing.
- Add an endpoint plus tests to a small web app, then ask it to make the suite pass on a dependency version you don't have installed.
- Rename a module and have it update every import, then run lint and tests.
- Ask for a feature that requires an unfamiliar library, so the agent has to look up the API before it can write anything.

In the mitmweb UI, select a `POST /v1/messages` flow and download the **request body** as JSON. Keep these locally. You are not submitting them, but every later part is graded on evidence drawn from them, so keep enough to support your answers.

If your mitmweb session terminates, you can work from the saved `session.flows` fil

## Source: `raw-material/assignments/fall2026/week1/writeup.md`

# Week 1 Write-up

## Part I: Capture

**Setup** (enough for a reader to reproduce your capture):
```
claude --version:  TODO
mitmproxy version: TODO
proxy command:     TODO
settings file:     TODO (path + env block)
```

**The session.** What task, against what repo, and how many `POST /v1/messages` requests did it produce?
> TODO

| Requirement | Evidence |
|---|---|
| Touched ≥ 2 files | TODO |
| Failed at least once | TODO |
| Long enough to plan | TODO |
| Your own repo | TODO |

**What you redacted** from the excerpts quoted below, and why:
> TODO


## Part II: System Prompt Annotation

**a. Structure.** Major sections in order, one line each on what it does, and why this order.
> TODO

**b. Tone and verbosity.** Quote the controlling instructions, then say what failure mode they defend against.
```
TODO
```
> TODO

**c. When not to act.** Quote the destructive-operation gates, scope limits, or refusal conditions, and what each buys.
```
TODO
```
> TODO

**d. Environment context.** What the agent is told about machine/repo/session, and where it lives in the request (`system` field or a `role: "system"` message).
> TODO

**e. `<system-reminder>`.** Where they appear (cite an example), two distinct purposes you can evidence, and why they are injected mid-conversation rather than stated once.
```
TODO
```
> TODO


## Part III: Tool Design Annotation

**Inventory.** Did the set change across requests? If so, what triggered it?

| Built-in | MCP | Deferred | **Total** | Changed mid-session? |
|---|---|---|---|---|
| TODO | TODO | TODO | **TODO** | TODO |

**Two tools.** Pick tools that differ from each other.

| | Tool 1 | Tool 2 |
|---|---|---|
| Name | TODO | TODO |
| Key schema fields | TODO | TODO |
| Required vs. optional vs. not exposed, and why | TODO | TODO |
| Description is defending against… (quote + the wrong behavior) | TODO | TODO |
| Deliberately does *not* do… and what that implies | TODO | TODO |

Why these two?
> TODO


## Part IV: Behavioral Analysis

**Every answer must be labeled `[OBSERVED]` or `[INFERRED]` and cite its evidence. Unlabeled answers earn no credit.**

**a. Error recovery**: `TODO: label` · evidence: `TODO`

What the agent saw, verbatim:
```
TODO
```
What it tried next, and turns to recover:
> TODO

**b. Planning**: `TODO: label` · evidence: `TODO`
> TODO

**c. Plans and task state**: `TODO: label` · evidence: `TODO` \
How does one get created and advanced? What does the model see about task state each turn, and where does it live in the request:
> TODO

**d. Subagents**: `TODO: label` · evidence: `TODO` \
When the agent delegates, what the subagent is told, and what comes back:
> TODO

**e. Context management**: `TODO: label` · evidence: `TODO` \
What changed in the payloads as the session grew:
> TODO


## Part V: Reflection

**Two decisions you would copy**, and the problem each solves:
1. TODO
2. TODO

**One you would make differently** (engage with why it might be there):
> TODO

**One thing the trace changed** about how you will steer a coding agent:
> TODO


## Submission
1. `Command (⌘) + F` for `TODO`. No results means you're done.
2. Confirm no credentials or `x-api-key` headers made it into your quoted excerpts.
3. Push all changes to your remote repository and submit via Gradescope.
4. Don't forget to remove `ANTHROPIC_BASE_URL` from your repo's `.claude/settings.json`!

## Source: `raw-material/assignments/fall2026/week2/assignment.md`

# Week 2: Build an MCP Server for a Third-Party API

## Assignment Overview

Build an MCP server that exposes a third-party API to your coding agent. The API work is the easy part. What is graded is **agent ergonomics**: whether a model can pick the right tool, call it correctly, and recover when it doesn't. Plus a working **OAuth** flow, because most APIs worth wrapping don't take a static key.

### Learning Goals

- **Design** tool interfaces for a consumer that only ever sees your schemas and descriptions.
- **Implement** OAuth token acquisition, caching, and refresh inside a long-running server.
- **Observe** how your design choices change what the agent actually does.

## Materials

- **[FastMCP](https://github.com/jlowin/fastmcp)**: what you'll build with.
- **[MCP specification](https://modelcontextprotocol.io/)**: tool annotations, transports, error semantics.
- **[Reference MCP servers](https://github.com/modelcontextprotocol/servers)**: read one before writing yours.

## Part I: Build the Server (25 pts)

Pick an API that uses **OAuth 2.0**: GitHub, Google (Gmail/Calendar/Drive), Notion, Linear, Slack, Spotify, and Strava all qualify. Pick something you actually use; you will be a better judge of what the tools should do.

Requirements:

- **At least 3 tools**, and they must **compose**: the output of one feeds another (e.g. `search_x` returns IDs that `get_x(id)` accepts).
- **At least one write tool** that mutates real state.
- Code lives in `week2/`, runs over stdio, and starts from a single documented command.

## Part II: Agent Ergonomics (30 pts)

This is the assignment. Every choice below is about the fact that the agent sees your schemas and docstrings and *nothing else*.

- **Constraints in the schema, not the prose.** `sort: Literal["stars", "forks"]` beats `sort: str` plus a docstring sentence. If the schema and the docstring ever disagree, the agent gets validation failures it cannot explain.
- **Shape your output.** Do not pass raw API JSON through. Pick the fields an agent needs. Raw payloads are token-heavy and couple your contract to someone else's API.
- **Errors are data, not tracebacks.** Return something structured and actionable, and include enough detail for the agent to distinguish *don't retry* (bad ID) from *retry* (rate limit, network blip). A traceback ends the agent's turn; `{"error": "rate limited, retry after 42s"}` doesn't.
- **Docstrings are the contract.** Say where an ID comes from ("the numeric ID from `list_templates`") so tools chain. Use `FastMCP(instructions=...)` for workflow guidance that spans tools.
- **Write tools need a brake.** Use tool annotations (`readOnlyHint` on readers), and give the irreversible tool either a `dry_run` parameter or a preview-then-commit split.

## Part III: OAuth (25 pts)

A real OAuth flow, not a pasted bearer token.

- Full authorization-code exchange, with **cached** tokens and **silent refresh** on expiry.
- **Minimal scopes.** Ask for read-only if you only read, and justify each scope in the writeup.
- **No secrets in the repo.** Read from env from the first commit. Commit `.mcp.json.example`; gitignore the real one.
- **Handle the token dying mid-session.** A long-running server must not try to open a browser during a tool call. Return an actionable error instead.

## Part IV: Integrate and Demonstrate (20 pts)

- Register the server with Claude Code or Cursor and commit the config (`.mcp.json.example`).
- **Show one end-to-end transcript** where the agent chains at least two of your tools to answer a real prompt: the prompt, which tools fired with what arguments, and the result.
- **Show one failure** and how your error design handled it. Provoke it if you have to (bad ID, revoked token).
- At least one test that exercises the server **through the MCP protocol**, not just by calling your Python functions.

## Deliverables

In `week2/`: your server code, `.mcp.json.example`, tests, and a completed `writeup.md`.

## Evaluation Rubric (100 pts total)

| Part | Points | What earns full credit |
|---|---|---|
| I. Server | 25 | 3+ composing tools, one write tool, runs from a documented command |
| II. Agent ergonomics | 30 | Schema-level constraints, shaped output, structured errors, chaining docstrings, a brake on the write tool |
| III. OAuth | 25 | Working code exchange with caching and refresh; minimal justified scopes; no secrets committed; sane mid-session expiry path |
| IV. Integration | 20 | Committed config, a real chained tra

## Source: `raw-material/assignments/fall2026/week2/writeup.md`

# Week 2 Write-up

## Part I: The Server

**API chosen**, and why:
> TODO

**How to run it** (one command):
```
TODO
```

| Tool | What it does | Read/Write | Composes with |
|---|---|---|---|
| TODO | TODO | TODO | TODO |
| TODO | TODO | TODO | TODO |
| TODO | TODO | TODO | TODO |


## Part II: Agent Ergonomics

For each, point at the code (`file:line`) and say what it buys.

| Decision | Where | Why |
|---|---|---|
| Schema-level constraint | TODO | TODO |
| Output shaping (fields kept vs. dropped) | TODO | TODO |
| Structured errors (retry vs. don't-retry) | TODO | TODO |
| Docstring that chains tools together | TODO | TODO |
| Brake on the write tool | TODO | TODO |

**One thing you changed after watching the agent misuse a tool:**
> TODO


## Part III: OAuth

**Flow**: how a token is obtained, cached, and refreshed:
> TODO

**Scopes requested**, and why each is necessary:
> TODO

**Secrets**: what's in env, what's gitignored:
> TODO

**Token dies mid-session**: what the agent sees:
> TODO


## Part IV: Integration

**Registration config** (`.mcp.json.example`) and the client you used:
> TODO

**End-to-end transcript**: the prompt, the tools that fired with their arguments, the result:
```
TODO
```

**A failure, handled**: what you provoked, what the agent saw, what it did next:
```
TODO
```

**Protocol-level test**: what it covers and how to run it:
> TODO


## Submission
1. `Command (⌘) + F` for `TODO`. No results means you're done.
2. Confirm no tokens, client secrets, cached token file, or real `.mcp.json` are committed.
3. Push all changes to your remote repository and submit via Gradescope.
4. Clean up (optional): remove the server from your agent config, delete your cached token, and revoke the OAuth app's access.

## Source: `raw-material/assignments/fall2026/week3/assignment.md`

# Week 3: Author a Skill

## Assignment Overview

A skill is where a repeatable procedure lives: the checklist you would otherwise paste into chat every time. This week you will author one, point it at a real open-source repo, and find out whether it fires when it should and holds up when it runs.

### Learning Goals

- **Identify** a workflow worth encoding rather than re-explaining.
- **Author** a skill whose description triggers reliably and whose body encodes judgment, not just steps.
- **Validate** that it fires when it should and holds up when it runs.

## Materials

- **[agentskills.io](https://agentskills.io)**: the open standard, which most agents now support.
- **[Claude Code skills docs](https://code.claude.com/docs/en/skills)**: one implementation, useful for file layout and frontmatter.
- **[Sample skills](https://github.com/mattpocock/skills)**: read a few before writing yours.

## Repositories

Pick one to target, or use your own.

| Repo |
|---|
| [bigskysoftware/htmx](https://github.com/bigskysoftware/htmx) |
| [iamkun/dayjs](https://github.com/iamkun/dayjs) |
| [slidevjs/slidev](https://github.com/slidevjs/slidev) |
| [pixijs/pixijs](https://github.com/pixijs/pixijs) |
| [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) |
| [AUTOMATIC1111/stable-diffusion-webui](https://github.com/AUTOMATIC1111/stable-diffusion-webui) |
| [TheAlgorithms/Python](https://github.com/TheAlgorithms/Python) |
| [vuejs/vue](https://github.com/vuejs/vue) |
| [react/react](https://github.com/react/react) |

## Part I: Pick the Workflow (15 pts)

Choose something you would run **more than once**, with at least one real decision point in it. A single fixed command is a shell alias, not a skill.

Ideas, if you'd rather not invent one:

| Skill | What it does |
|---|---|
| Issue to implementation plan | Read an issue, inspect the relevant code, surface ambiguities, produce a step-by-step plan |
| PR review | Review a diff against a fixed rubric, citing exact files and lines, separating blockers from suggestions |
| Bug reproduction | Build the smallest reproduction, form hypotheses, run targeted tests, and only then propose a fix |
| Test writer | Decide what behaviors need tests, match the repo's conventions, write them, run them |
| Repo onboarding | Given a task like "add authentication," orient a new developer: architecture, commands, likely change points |
| Codebase migration | Encode detection rules and safe transformation steps for something like Pydantic v1 to v2 |
| Dependency upgrade | Read the changelog, identify breaking changes, apply them, verify |
| Screenshot to implementation | Implement a UI from a screenshot using the repo's existing components, then verify visually |
| Performance investigation | Establish a baseline, profile before changing anything, make one targeted fix, compare |
| Security review | Inspect new code for one focused category, requiring evidence rather than speculative warnings |

Run it manually once first. You cannot encode a procedure you have not done.

## Part II: Author the Skill (60 pts)

Write a `SKILL.md` following the Agent Skills standard, placed wherever your agent discovers skills. Claude Code, Cursor, and others all read the same format; check your agent's docs for the directory it looks in. What earns credit:

- **A description that triggers.** It has to say what the skill does *and when to use it*, in the words someone would actually type. Most skills fail by never firing.
- **Judgment, not just steps.** Say how to decide when the situation is ambiguous, and what not to do. A restatement of the tool documentation teaches nothing.
- **Exact commands** for the deterministic parts.
- **A lean body.** The body loads into context whenever the skill fires, so push long reference material into supporting files in the skill directory and reference them, rather than inlining everything.

## Part III: Test It (25 pts)

- **Triggering**: three prompts that should fire it, and one near-miss that should *not*. Report what actually happened. If the near-miss fired it, your description is too broad.
- **Running**: use it end to end on your chosen repo and show the result.

## Deliverables

In `week3/`: your skill directory (`SKILL.md` plus any supporting files) and a completed `writeup.md`.

## Evaluation Rubric (100 pts total)

| Part | Points | What earns full credit |
|---|---|---|
| I. The workflow | 15 | Genuinely repeatable, has a real decision point, run manually first |
| II. The 

## Source: `raw-material/assignments/fall2026/week3/writeup.md`

# Week 3 Write-up

**Skill name**, and the repo you targeted:
> TODO


## Part I: The Workflow

**What the workflow is**, and why it's worth encoding:
> TODO

**The decision point** in it (what the agent has to judge, not just execute):
> TODO

**What you learned running it manually** that you would not have guessed:
> TODO


## Part II: The Skill

**Your description**, verbatim:
```
TODO
```

**Why it's worded that way** (what a user would type to trigger it):
> TODO

**Judgment encoded in the body** (what it says to do when things are ambiguous, and what not to do):
> TODO

**Supporting files**, if any, and why they aren't inline:

| File | Contents | Why it's separate |
|---|---|---|
| TODO | TODO | TODO |


## Part III: Testing

**Triggering:**

| Prompt | Should fire? | Did it? |
|---|---|---|
| TODO | Yes | TODO |
| TODO | Yes | TODO |
| TODO | Yes | TODO |
| TODO | No (near-miss) | TODO |

**End-to-end run** on your repo, and the result:
```
TODO
```


## Submission
1. `Command (⌘) + F` for `TODO`. No results means you're done.
2. Confirm the skill directory itself is committed under `week3/`.
3. Push all changes to your remote repository and submit via Gradescope.

## Source: `raw-material/assignments/fall2026/week4/assignment.md`

# Week 4: Make a Messy Repo Agent-Ready

## Assignment Overview

Pick an unfamiliar open-source repo and write the agent configuration file it's missing: an `AGENTS.md` or a `CLAUDE.md`, your choice. The point is practicing the **structure and content** of a good one: what belongs in it, what doesn't, and how specific it has to be to actually be useful.

### Learning Goals

- **Orient** in an unfamiliar codebase well enough to describe it accurately.
- **Encode** that knowledge as durable, executable repo context.
- **Judge** what belongs in an agent config file and what is noise.

## Materials

- **[AGENTS.md format](https://agents.md/)**
- **[Writing a Good CLAUDE.md](https://www.hlyr.dev/blog/writing-a-good-claude-md)**
- **[Claude Code best practices](https://code.claude.com/docs/en/best-practices)**

## Sample Repositories

| Repo |
|---|
| [bigskysoftware/htmx](https://github.com/bigskysoftware/htmx) |
| [iamkun/dayjs](https://github.com/iamkun/dayjs) |
| [slidevjs/slidev](https://github.com/slidevjs/slidev) |
| [pixijs/pixijs](https://github.com/pixijs/pixijs) |
| [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) |
| [AUTOMATIC1111/stable-diffusion-webui](https://github.com/AUTOMATIC1111/stable-diffusion-webui) |
| [TheAlgorithms/Python](https://github.com/TheAlgorithms/Python) |
| [vuejs/vue](https://github.com/vuejs/vue) |
| [react/react](https://github.com/react/react) |

You may use your own instead, as long as it's a repo you did **not** write.

## Part I: Explore the Repo (20 pts)

Fork it, then find out how it actually works:

- How is it built, tested, linted, and run? Get the **exact** commands.
- What are the major directories and entry points?
- What conventions does the code follow that nothing states out loud?
- What's generated, vendored, or otherwise off-limits to hand-editing?

Use an agent to help you explore. That's the fastest way to do it.

## Part II: Write the File (55 pts)

Write `AGENTS.md` or `CLAUDE.md` at the root of your fork. Cover at least:

- **What the project is**: a couple of sentences, so the agent knows the domain.
- **Architecture**: key directories, entry points, how the pieces relate.
- **Commands**: build, test, lint, run. Exact and copy-pasteable: `pixi run pytest tests/`, not "run the tests."
- **Conventions**: the testing idiom, style rules, naming patterns the repo actually uses.
- **Guardrails**: what not to touch, and the wrong-but-plausible command or directory worth warning about.

The quality bar: every line should be **specific to this repo**. Generic advice a competent model already follows is padding, and so is restating the README. The file loads into every context, so length is a cost. Keep it around a page.

## Part III: Try It Out (25 pts)

Run two small tasks against the repo with your file in place, something like running the test suite and making a small change.

Report what you saw: did the agent use your commands and follow your conventions? Then name **one thing you'd change** about the file based on watching it get used.

## Deliverables

In `week4/`: your `AGENTS.md` or `CLAUDE.md`, a completed `writeup.md`, and a link to your fork.

## Evaluation Rubric (100 pts total)

| Part | Points | What earns full credit |
|---|---|---|
| I. Exploration | 20 | Accurate account of build/test/lint commands, structure, and conventions |
| II. The file | 55 | All five areas covered, specific to the repo, exact commands, concise |
| III. Trying it | 25 | Two tasks run and reported honestly, plus one grounded improvement |

## SUBMISSION INSTRUCTIONS

1. Make sure you have all changes pushed to your remote repository for grading.
2. **Make sure you've added `mihail911`, `isaackann`, and `vdaita` as collaborators on your assignment repository.**
3. Submit via Gradescope.

## Source: `raw-material/assignments/fall2026/week4/writeup.md`

# Week 4 Write-up

**Repo chosen** and link to your fork:
> TODO

**File you wrote** (`AGENTS.md` or `CLAUDE.md`):
> TODO


## Part I: Exploration

| | Finding |
|---|---|
| Build / run | TODO |
| Test | TODO |
| Lint / format | TODO |
| Key directories and entry points | TODO |
| Unstated conventions | TODO |
| Off-limits (generated, vendored) | TODO |

**How you figured it out**: what you asked the agent, what you had to read yourself:
> TODO


## Part II: The File

**Anything you deliberately left out**, and why:
> TODO

**The hardest call** on what to include:
> TODO


## Part III: Trying It Out

| # | Task | Did the agent use your commands and conventions? |
|---|---|---|
| 1 | TODO | TODO |
| 2 | TODO | TODO |

**One thing you'd change** about the file after watching it get used:
> TODO


## Submission
1. `Command (⌘) + F` for `TODO`. No results means you're done.
2. Push all changes to your remote repository and submit via Gradescope.

## Source: `raw-material/assignments/fall2026/week5/assignment.md`

# Week 5: Agent-Readiness Report

## Assignment Overview

Run Factory's agent-readiness report on three open-source repos, record what it found, then explain the pattern. Generating a report is one command per repo. The work is in **reading three of them side by side** and saying something defensible about where repos fall short.

### Learning Goals

- **Assess** unfamiliar repos against a standard readiness framework.
- **Compare** results across repos to separate the general from the specific.
- **Generalize** from three data points to a claim you can defend.

## Materials

- **[Agent Readiness, Factory](https://factory.ai/news/agent-readiness)**: the framework, its eight pillars (Style & Validation, Build System, Testing, Documentation, Dev Environment, Code Quality, Observability, Security & Governance), and its five maturity levels.
- **[Droid](https://factory.ai/)**: Factory's CLI, which is how you generate the report.

## Repositories

Pick **three** from the week 4 list, or your own. Choose repos that differ in language, size, and age, or your analysis in Part II will have nothing to work with.

## Setup

**Prerequisite: Droid CLI.** See the [Droid quickstart guide](https://docs.factory.ai/cli/getting-started/quickstart) for the install command.

## Part I: Run the Reports (40 pts)

Clone each repo, then run `/readiness-report` in Droid from the repo root. It scores 60+ criteria across the eight pillars automatically and returns a maturity level, a per-criterion pass/fail breakdown, and remediation suggestions.

Record for each repo:

- Maturity level, and which criteria are blocking the next one.
- Per-pillar scores.
- The failed criteria, grouped by pillar.
- The report's own top remediation suggestions.

Include the raw output too, but the point is the summary: three reports in a comparable format is what makes Part II possible.

## Part II: Where Repos Fall Short (60 pts)

The analysis. Answer from your data:

- **Which pillars failed most**, and were the failures consistent across all three repos or specific to one?
- **What explains the pattern?** Test the obvious suspects (age, language, size, single-maintainer vs. corporate-backed) and say what your three repos can and cannot support.
- **The cheapest high-leverage fix.** For each repo, the one change that would most improve an agent's odds, and why that one over the report's own top suggestion.
- **Where the framework falls short.** A pillar that mattered less than its weight suggests, a criterion that doesn't fit the kind of repo you scored, or something it misses that clearly affects agents.

Three repos is a small sample. Scope your claims to what it supports.

## Deliverables

In `week5/`: a completed `writeup.md` with your recorded results and analysis, including the raw report output for each repo.

## Evaluation Rubric (100 pts total)

| Part | Points | What earns full credit |
|---|---|---|
| I. Reports | 40 | Three repos scored, results recorded completely and in a comparable format |
| II. Analysis | 60 | Pattern identified and explained from the data; per-repo fix justified; framework critiqued; claims scoped to the sample |

## SUBMISSION INSTRUCTIONS

1. Make sure you have all changes pushed to your remote repository for grading.
2. **Make sure you've added `mihail911`, `isaackann`, and `vdaita` as collaborators on your assignment repository.**
3. Submit via Gradescope.

## Source: `raw-material/assignments/fall2026/week5/writeup.md`

# Week 5 Write-up

**Repos chosen**, and how they differ:

| Repo | Language | Size | Age / activity |
|---|---|---|---|
| TODO | TODO | TODO | TODO |
| TODO | TODO | TODO | TODO |
| TODO | TODO | TODO | TODO |


## Part I: Report Results

### Summary

| Repo | Maturity level | Blocking the next level | Pillar scores |
|---|---|---|---|
| TODO | TODO | TODO | TODO |
| TODO | TODO | TODO | TODO |
| TODO | TODO | TODO | TODO |

### Failed criteria by pillar

| Pillar | Repo 1 | Repo 2 | Repo 3 |
|---|---|---|---|
| Style & Validation | TODO | TODO | TODO |
| Build System | TODO | TODO | TODO |
| Testing | TODO | TODO | TODO |
| Documentation | TODO | TODO | TODO |
| Dev Environment | TODO | TODO | TODO |
| Code Quality | TODO | TODO | TODO |
| Observability | TODO | TODO | TODO |
| Security & Governance | TODO | TODO | TODO |

### The report's top remediation suggestions

| Repo | Suggestions |
|---|---|
| TODO | TODO |
| TODO | TODO |
| TODO | TODO |

### Raw output

```
TODO
```


## Part II: Analysis

**Which pillars failed most**, and were failures consistent across all three or specific to one?
> TODO

**What explains the pattern?** Which suspects your data supports, and which it cannot distinguish:
> TODO

**Cheapest high-leverage fix**, per repo:

| Repo | The one change | Why this one, over the report's top suggestion |
|---|---|---|
| TODO | TODO | TODO |
| TODO | TODO | TODO |
| TODO | TODO | TODO |

**Where the framework falls short:**
> TODO


## Submission
1. `Command (⌘) + F` for `TODO`. No results means you're done.
2. Push all changes to your remote repository and submit via Gradescope.

## Source: `raw-material/assignments/fall2026/week6/app/CLAUDE.md`

# Switchyard: notes for Claude

The same rules as `AGENTS.md`, kept here because Claude Code loads this file by itself.

- Verify with `bin/evaluate`. Run it before and after your change; you are done when it prints `3 of 3 scenarios pass`.
- Delivery is at most once: one delivery attempt in flight is never repeated. If the outcome of an attempt was not recorded, it is settled as delivered. Do not "fix" this.
- Retry timing is fixed: five attempts, waiting 30 seconds, 2 minutes, 10 minutes and 1 hour.
- `api` assigns event ids and delivery ids. `router` and `worker` never create ids.
- A lease holds one delivery and lasts 60 seconds.
- Service tests: `npm test` in `services/api`, `make test` in `services/router` and `services/worker`.
- `legacy/` is the old dispatcher. It still documents the delivery guarantees best; read `legacy/README.md` if you are unsure what merchants expect.
