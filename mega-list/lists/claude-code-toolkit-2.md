# Claude Code Toolkit

A toolkit and curated directory for Claude Code: 317 plugins, 136 agents, 42 curated + 156 community skills, 42 commands, 20 hooks, 15 rules, 7 templates, 17 MCP configs, 122 companion apps, and 166 ecosystem tools.

Curated by **[rohitg00/awesome-claude-code-toolkit](https://github.com/rohitg00/awesome-claude-code-toolkit)** — all credit for the selection belongs there. This page adds stars, platform evidence, an install line and a screenshot to each entry.

1,104 entries · 683 distinct repos · 34 sections

[← back to the mega list](../README.md)

Page **2** of 2, because this list is longer than the 512 KB GitHub will render in one file. In order: [1](claude-code-toolkit.md) · **2**.

## Contents

- [Ecosystem](#ecosystem) (166)
- [Companion Apps &amp; GUIs](#companion-apps--guis) (130)
- [Related SDKs](#related-sdks) (4)
- [Hook Scripts](#hook-scripts) (4)
- [MCP Configs](#mcp-configs) (30)
- [Templates](#templates) (12)
- [Rules](#rules) (15)
- [Contexts](#contexts) (5)
- [Related Awesome Lists](#related-awesome-lists) (11)
- [Examples](#examples) (3)
- [Resources](#resources) (15)

## Ecosystem

<sub>Entries 16–166 of 166. The rest are on this page's other parts, linked above and below.</sub>

- **[Prismor](https://github.com/PrismorSec/prismor)** — Runtime security hooks for Claude Code: checks tool calls against policy, blocks destructive commands, optionally cloaks secrets so they stay out of the model's context, and records an audit trail
  <sub>★ 1.2k · Python · Apache-2.0 · pip · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install prismor`</sub>
- **[Agent Sessions](https://github.com/jazzyalex/agent-sessions)** — Local-first macOS app to search and browse local sessions from Claude Code, Codex, OpenCode, Cursor, GitHub Copilot CLI, Antigravity, Hermes, OpenClaw, and other agents. Resume supported CLI sessions. OpenClaw is browse-only. Quota Meter tracks live per-session burn for Claude Code and Codex and estimated burn for Antigravity CLI
  <sub>★ 977 · Swift · MIT · brew · pushed 2026-12-19 · macOS</sub>
  <sub>`brew install --cask jazzyalex/agent-sessions/agent-sessions`</sub>
- **[AI-Driven Dev](https://github.com/ai-driven-dev/framework)** — AI-Driven Development framework that helps engineering teams go from idea to draft pull request. It applies harness engineering to carry project context and standardize delivery across AI coding tools in new and legacy codebases
  <sub>★ 613 · TypeScript · MIT · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @ai-driven-dev/cli@latest setup`</sub>
- **[claude-auto-retry](https://github.com/cheapestinference/claude-auto-retry)** — Auto-resumes Claude Code when it hits usage limits or API overload (529/5xx) — parses the printed reset time, waits, and continues the session in tmux. Exponential backoff, zero dependencies
  <sub>★ 397 · JavaScript · MIT · npm · pushed 2026-10-26 · WSL2 · macOS? · Linux</sub>
  <sub>`npm i -g claude-auto-retry`</sub>
- **[cog](https://github.com/marciopuga/cog)** — Cognitive architecture for Claude Code -- persistent memory, self-reflection, and foresight via plain-text conventions. Zero dependencies, just CLAUDE.md + markdown files
  <sub>★ 376 · Python · MIT · npx · pushed 2026-12-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add marciopuga/cog-skills`</sub>
- **[Claudoscope](https://github.com/cordwainersmith/Claudoscope)** — Native macOS menu bar app for Claude Code session analytics. Token/cost tracking, full-text search, real-time secret detection, config health linting (44 rules). Reads local JSONL files, fully offline, zero telemetry. Swift/SwiftUI, Homebrew install
  <sub>★ 284 · Swift · MIT · brew · pushed 2026-12-17 · macOS</sub>
  <sub>`brew install --cask claudoscope`</sub>
- **[skills-manager](https://github.com/shenysun/skills-manager)** — Local hub CLI for Claude Code / Cursor / Codex skills — install, audit security --strict, overlap/description lint, trigger test --fixtures for CI. npx skills-manager-cli
  <sub>★ 225 · TypeScript · MIT · npm · pushed 2026-11-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g skills-manager-cli # or pnpm add -g skills-manager-cli`</sub>
- **[aisw](https://github.com/burakdede/aisw)** — Switch Claude Code, Codex CLI, Gemini CLI and Antigravity CLI accounts with named profiles in one command. Docs: aiswitcher.dev. MIT
  <sub>★ 175 · Rust · MIT · cargo · pushed 2026-12-18 · Win · WSL2? · macOS · Linux</sub>
  <sub>`cargo install aisw`</sub>
- **[AIRIS MCP Gateway](https://github.com/agiletec-inc/airis-mcp-gateway)** — Docker-based MCP multiplexer that aggregates 60+ tools behind 7 meta-tools, reducing context token usage by 97%. One command to start, auto-enables servers on demand
  <sub>★ 170 · Python · MIT · script · pushed 2026-11-28 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/agiletec-inc/airis-mcp-gateway/main/install.sh | bash`</sub>
- **[GAAI Framework](https://github.com/digipulse-engineering/GAAI-framework)** — Drop-in governance layer (.gaai/ folder) -- backlog authorization, cross-session memory, decision tracking, QA gates, autonomous delivery daemon. Claude Code + Cursor + Codex CLI + Gemini CLI
  <sub>★ 164 · Shell · clone · pushed 2026-12-06 · macOS</sub>
  <sub>`git clone https://github.com/Fr-e-d/GAAI-framework.git`</sub>
- **[agenttrace](https://github.com/luoyuctl/agenttrace)** — TUI observability for Claude Code, Codex CLI, Gemini CLI, Aider, Cursor exports, and more. Tracks cost, tokens, tool failures, latency, anomalies, health, diffs, and CI gates from local session logs
  <sub>★ 164 · Rust · MIT · psh · pushed 2026-12-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/luoyuctl/agenttrace/master/install.ps1 | iex`</sub>
- **[Hexis](https://github.com/Bevel-Software/Hexis)** — Git-backed platform for skills, tools, and context for AI agents
  <sub>★ 143 · TypeScript · Apache-2.0 · npx · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @bevel-software/hexis-mcp`</sub>
- **[cc-statistics](https://github.com/androidZzT/cc-statistics)** — Three-in-one Claude Code stats: CLI + Web + native macOS SwiftUI panel. Token costs, code changes by language, efficiency scoring, weekly reports. Supports Codex and Cursor too
  <sub>★ 116 · Swift · MIT · uv · pushed 2026-12-11 · macOS</sub>
  <sub>`uv tool install cc-statistics # or: pipx install cc-statistics`</sub>
- **[spartan-ai-toolkit](https://github.com/c0x12c/ai-toolkit)** — Engineering discipline layer for Claude Code -- 67 slash commands, 20 coding rules, 27 skills, 9 agents, quality gates between every step. 8 stack profiles (Go, Python, Java, Kotlin, React, etc.), agent memory across sessions. Install: npx @c0x12c/spartan-ai-toolkit@latest --local
  <sub>★ 113 · JavaScript · npx · pushed 2026-11-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @c0x12c/ai-toolkit@latest --local`</sub>
- **[AgenTopology](https://github.com/agentopology/agentopology)** — Declarative language and CLI for multi-agent orchestration -- define agents, flows, gates, hooks, group chats in one .at file, scaffold to 7 platforms, interactive visualizer. Apache 2.0
  <sub>★ 107 · TypeScript · Apache-2.0 · npm · pushed 2026-11-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g agentopology`</sub>
- **[nylas/cli](https://github.com/nylas/cli)** — Email, calendar, and contacts CLI for Claude Code. Built-in MCP server with 16 tools across Gmail, Outlook, Exchange, Yahoo, iCloud, and IMAP. One-line install: nylas mcp install. Works with Claude Code, Cursor, Codex, and Windsurf. Docs: https://cli.nylas.com
  <sub>★ 86 · Go · MIT · go · pushed 2026-11-23 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`go install github.com/nylas/cli/cmd/nylas@latest`</sub>
- **[brood-box](https://github.com/stacklok/brood-box)** — Run AI coding agents (Claude Code, Codex, OpenCode) inside hardware-isolated microVMs with snapshot isolation, egress control, and MCP authorization
  <sub>★ 82 · Go · Apache-2.0 · source · pushed 2026-12-23 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/stacklok/brood-box.git`</sub>
- **[Code Insights](https://github.com/melagiri/code-insights)** — Local-first CLI and dashboard for analyzing AI coding sessions from Claude Code, Cursor, Codex CLI, Copilot CLI, and VS Code Copilot. SQLite-backed with terminal analytics, browser dashboard, and LLM-powered insights
  <sub>★ 80 · TypeScript · MIT · npm · pushed 2026-06-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @code-insights/cli`</sub>
- **[LWC](https://github.com/JanYork/llm-wiki-cli)** — Source-grounded proactive project memory for Claude Code and other coding agents. Immutable sources, citations, provenance, and atomic changesets; SQLite/FTS5 recall, optional document/code graphs, lifecycle hooks, and a bounded one-tool MCP interface. Apache-2.0
  <sub>★ 76 · Rust · Apache-2.0 · source · pushed 2026-11-30 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/JanYork/llm-wiki-cli.git`</sub>
- **[skillreaper](https://github.com/thousandflowers/skillreaper)** — Reads real session transcripts (~/.claude/projects/*.jsonl and equivalents) to find skills, MCP servers, and agents that were loaded but never fired, then safely quarantines them. Supports Claude Code, Codex, Hermes, OpenCode, Cursor, and OpenClaw. Zero telemetry, single static Go binary, Homebrew + npm. MIT
  <sub>★ 71 · Go · MIT · npm · pushed 2026-12-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g skillreaper`</sub>
- **[zclean](https://github.com/TheStack-ai/zclean)** — AI coding runtime hygiene for Claude Code, Codex, Cursor, Windsurf, MCP servers, and local dev caches. Dry-run first, zero dependencies, published as @thestackai/zclean
  <sub>★ 69 · JavaScript · MIT · npm · pushed 2026-07-16 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install --global z-clean --foreground-scripts`</sub>
- **[LynxPrompt](https://github.com/GeiserX/LynxPrompt)** — Open-source platform for managing AI coding agent configs (CLAUDE.md, AGENTS.md, .cursorrules, copilot-instructions.md). Web marketplace, CLI, VS Code extension, self-hostable via Docker/Helm with federation support
  <sub>★ 65 · TypeScript · AGPL-3.0 · brew · pushed 2026-12-23 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`brew install GeiserX/lynxprompt/lynxprompt`</sub>
- **[healthcare-agents](https://github.com/ajhcs/healthcare-agents)** — 51 specialized healthcare administration agents with MHA-level expertise across 10 divisions -- revenue cycle, compliance, quality, clinical ops, payer relations, health IT, and more
  <sub>★ 58 · JavaScript · Apache-2.0 · clone · pushed 2026-12-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ajhcs/healthcare-agents.git`</sub>
- **[faf-cli](https://github.com/Wolfe-Jam/faf-cli)** — The package.json for AI context. IANA-registered .faf format — init, score, bi-sync with CLAUDE.md, export to AGENTS.md, GEMINI.md, .cursorrules. Built with Bun
  <sub>★ 48 · TypeScript · MIT · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`bunx faf-cli auto`</sub>
- **[ccstory](https://github.com/atomchung/ccstory)** — Sibling to ccusage. Turns local Claude Code JSONL logs into a categorized weekly recap — active hours, costs, per-bucket narrative. pipx install ccstory &amp;&amp; ccstory week. MIT, Python, zero telemetry
  <sub>★ 43 · Python · MIT · pipx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install ccstory`</sub>
- **[openclaw-self-healing](https://github.com/Ramsbaby/openclaw-self-healing)** — 4-tier autonomous crash recovery for Claude Code and any service — 64% auto-resolved, LLM-agnostic (Claude/GPT-4/Gemini/Ollama), Prometheus metrics
  <sub>★ 40 · Shell · MIT · script · pushed 2026-10-21 · macOS</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/Ramsbaby/openclaw-self-healing/main/install.sh | bash -s -- --dry-run`</sub>
- **[vibe-replay](https://github.com/tuo-lei/vibe-replay)** — Turn AI coding sessions into shareable, interactive HTML replays with animated playback, insights, and PR integration. Supports Claude Code and Cursor. Website
  <sub>★ 40 · TypeScript · MIT · npx · pushed 2026-11-08 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx vibe-replay`</sub>
- **[Grafema](https://github.com/Disentinel/grafema)** — Semantic code graph MCP server for AI coding agents. Indexes codebases into typed graphs (functions/types/modules as nodes; CALLS/IMPORTS/DATAFLOW edges) with 40+ tools for call-chain tracing, data-flow analysis, and semantic code search. stdio transport. npm install -g grafema
  <sub>★ 37 · Rust · npm · pushed 2026-08-24 · Win? · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npm install -g grafema`</sub>
- **[Mneme HQ](https://github.com/MnemeHQ/mneme)** — Engineering governance for AI coding agents -- injects architectural decisions and standards into context and validates AI-generated code against them before it lands. Claude Code + Cursor
  <sub>★ 36 · Python · MIT · pip · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install mneme-hq`</sub>
- **[airgap](https://github.com/dhruvil-codes/airgap)** — Open-source Rust MCP server (MIT/Apache-2.0) that runs untrusted installs, builds, local patches, and GitHub PRs in disposable Linux microVMs (GMI Cloud AgentBox v2 or E2B Firecracker) or in local Docker containers (which share the host kernel and do not provide microVM isolation), with prompt-injection scanning, dependency manifest auditing, canary honeytokens, and local secret redaction. Require
  <sub>★ 34 · Rust · Apache-2.0 · psh · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/dhruvil-codes/airgap/main/scripts/install.ps1 | iex`</sub>
- **[agents-md-cookbook](https://github.com/Taiizor/agents-md-cookbook)** — Tool-agnostic AGENTS.md authoring kit — 15 stack-specific templates, a tool compatibility matrix, a CLI + GitHub Action linter (agents-md-lint), and a migrator (agents-md-migrate) from .cursorrules/CLAUDE.md/Copilot/Windsurf/Cline/Aider. Zero-config, MIT. npx agents-md-lint
  <sub>★ 33 · TypeScript · MIT · npx · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`bunx agents-md-migrate # or: npx agents-md-migrate`</sub>
- **[claude-starter-kit](https://github.com/awrshift/agent-memory-kit)** — Ready-to-use project structure with persistent memory, session continuity, hooks, and 3 bundled skills (Gemini, Brainstorm, Design)
  <sub>★ 33 · Python · MIT · source · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/awrshift/claude-starter-kit.git`</sub>
- **[Selvedge](https://github.com/masondelan/selvedge)** — Local MCP server that captures the *why* behind every change Claude Code makes — and with prior_attempts (v0.3.7) the agent reads prior reasoning before it edits. Seven tools (log_change, diff, blame, history, changeset, search, prior_attempts). Local SQLite, MIT, pip install selvedge
  <sub>★ 30 · Python · MIT · uv · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install --upgrade selvedge`</sub>
- **[Solo Orchestrator](https://github.com/kraulerson/solo-orchestrator)** — Phase-gated development methodology for building production-quality applications with Claude Code. One-command setup generates CLAUDE.md, CI/CD pipelines, pre-commit hooks, and security tooling. Auto-discovers new platforms and languages from the filesystem. Includes enterprise governance, intake wizard, and adversarial evaluation prompts
  <sub>★ 29 · Shell · MIT · clone · pushed 2026-12-23 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/kraulerson/solo-orchestrator.git`</sub>
- **[systemprompt-template](https://github.com/systempromptio/systemprompt-template)** — Governance infrastructure for Claude Code. Single compiled Rust binary that authenticates, authorises, rate-limits, logs, and attributes costs for every AI interaction before it reaches a tool or database. Self-hosted, air-gap capable, MCP + A2A compatible. BSL-1.1
  <sub>★ 29 · Rust · clone · pushed 2026-12-16 · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/systempromptio/systemprompt-template`</sub>
- **[SpecLock](https://github.com/sgroy10/speclock)** — AI Constraint Engine for Claude Code — enforces CLAUDE.md, .cursorrules, AGENTS.md as pre-commit law. Catches euphemisms, temporal evasion, synonym substitution, compound violations. 51 MCP tools, 1,009 tests, on Official MCP Registry. npx speclock protect
  <sub>★ 27 · JavaScript · MIT · npx · pushed 2026-08-18 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx speclock@latest protect # reads existing AI rule files`</sub>
- **[Proxy Workbench](https://github.com/DavidVoitenko/proxy-workbench)** — Desktop app, CLI and local API (MIT) that collects HTTP/SOCKS proxies from 100+ public lists or your own file, checks each one with a real request to your target site and serves the working ones on one rotating local port. Ships a local stdio MCP server (18 tools, read-only by default) so Claude Code can read pool, gateway and job status; setup
  <sub>★ 25 · Python · MIT · source · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/DavidVoitenko/proxy-workbench.git`</sub>
- **[Tree Ring Memory](https://github.com/TerminallyLazy/Tree-Ring-Memory)** — Framework-agnostic, local-first memory lifecycle for AI agents. Rust CLI/TUI with SQLite/FTS recall, audit, explicit forgetting/redaction, deterministic consolidation, DOX/Revolve adapters, and discovery notes for Claude Code, Codex, Agent Zero, OpenCode, and more
  <sub>★ 24 · Rust · MIT · script · pushed 2026-12-14 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/TerminallyLazy/Tree-Ring-Memory/main/install.sh | sh -s -- --release latest`</sub>
- **[operator-kit](https://github.com/wrg32786/operator-kit)** — Five-agent Claude Code starter kit -- Iris (design), Lyra (build), Echo (scout), Newton (research), Hypatia (critic) -- with a context-loading hook and single-command install. MIT
  <sub>★ 22 · Python · MIT · npx · pushed 2026-12-03 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`npx skills add wrg32786/operator-kit --yes`</sub>
- **[Claude Code AWS Gateway](https://github.com/antkawam/claude-code-aws-gateway)** — Self-hosted API gateway that routes Claude Code through Amazon Bedrock with team API keys, budgets, rate limits, OIDC SSO, SCIM provisioning, and an admin portal for analytics
  <sub>★ 21 · Rust · MIT · script · pushed 2026-10-29 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://your-gateway/setup | sh # one command, fully configured`</sub>
- **[PRISM](https://github.com/jakeefr/prism)** — Session intelligence for Claude Code — reads ~/.claude/projects/ JSONL to surface token waste, CLAUDE.md adherence failures, and attention curve degradation. Generates diff-format CLAUDE.md recommendations. Read-only, zero telemetry
  <sub>★ 21 · Python · MIT · pipx · pushed 2026-06-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`pipx install prism-cc`</sub>
- **[Cosmosmith](https://github.com/devnomad-byte/cosmosmith)** — Multi-agent project governance initializer. Generates AGENTS.md, task.md, proposal/design templates, and adapters for Claude Code, Cursor, Copilot, OpenCode, and Trae via npx cosmosmith@latest init --all
  <sub>★ 21 · Python · MIT · npx · pushed 2026-07-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx cosmosmith@latest init --all`</sub>
- **[claude-skins](https://github.com/basicScandal/claude-skins)** — 9 custom visual themes for Claude Code — terminal colors, ASCII art banners, personality voices, status lines, and tool sounds. One-command install, pure bash engine
  <sub>★ 20 · Shell · MIT · clone · pushed 2026-05-11 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/basicScandal/claude-skins.git`</sub>
- **[tokenhabit](https://github.com/epoko77-ai/tokenhabit)** — Scans your Claude Code logs for token-wasting *habits* and ranks them, each with a copy-paste fix, plus an A–F Waste Score. Diagnosis complement to ccusage. Offline, zero LLM calls
  <sub>★ 20 · Python · MIT · uv · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx tokenhabit # uv 사용 (추천)`</sub>
- **[Lians](https://github.com/Lians-ai/Lians)** — Local-first MCP memory for Claude Code and other agents. SQLite-backed cross-session recall, point-in-time queries, inspect/correct/delete tools. Apache-2.0. uvx --from 'lians-sdk[mcp]' lians-mcp
  <sub>★ 19 · Python · Apache-2.0 · pip · pushed 2026-11-09 · Win · WSL2? · macOS · Linux</sub>
  <sub>`pip install "lians-sdk[local]"`</sub>
- **[git-parsec](https://github.com/erishforG/git-parsec)** — Git worktree lifecycle manager — gives each AI agent an isolated workspace tied to issue tickets (Jira, GitHub Issues, GitLab). No index.lock conflicts in parallel workflows
  <sub>★ 16 · Rust · MIT · cargo · pushed 2026-09-19 · Win? · WSL2? · macOS · Linux</sub>
  <sub>`cargo install git-parsec`</sub>
- **[ap (agent-primitives)](https://github.com/xgbtxy/ap)** — Rust CLI and MCP server (ap mcp) for Tree-sitter AST code mapping, symbol-level reads and edits, output filtering, SQLite memory, and session handoff. MIT licensed
  <sub>★ 16 · Rust · MIT · docker · pushed 2026-12-18 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`docker run -i --rm ghcr.io/xgbtxy/ap:3.1.0`</sub>
- **[Wiggum CLI](https://github.com/federiconeri/wiggum-cli)** — Open-source AI agent that scans codebases (80+ tech), generates specs through AI interviews, and runs autonomous Ralph loops via Claude Code or Codex. Agent mode ships GitHub issues end-to-end with priority-aware scheduling and auto-merge
  <sub>★ 16 · TypeScript · npm · pushed 2026-06-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g wiggum-cli`</sub>
- **[codachi](https://github.com/vincent-k2026/codachi)** — Tamagotchi-style statusline pet that grows with context usage, shows cache hit rate and burn speed
  <sub>★ 15 · TypeScript · MIT · npm · pushed 2026-04-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g codachi`</sub>
- **[Pluribus](https://github.com/caioribeiroclw-pixel/pluribus)** — Privacy-safe context evidence CLI for AI coding agents. Audits and syncs CLAUDE.md, AGENTS.md, Copilot, Cursor, Windsurf, Continue, Zed, Bob and related context surfaces; emits receipts for what was installed, visible, loaded, invoked, deferred, stale or unused without logging raw prompts/code. npm: pluribus-context
  <sub>★ 15 · JavaScript · MIT · npm · pushed 2026-07-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g pluribus-context@latest`</sub>
- **[agent-runbook](https://github.com/KnoxOps/agent-runbook)** — Python CLI that compiles contract-based YAML runbooks into SKILL.md files for Claude Code and Codex agents. Define multi-step workflows with loops, branching, parallelism, and checkpoint-based resume — file-based state passing keeps context clean between steps. pip install git+https://github.com/KnoxOps/agent-runbook.git
  <sub>★ 15 · Python · Apache-2.0 · pip · pushed 2026-07-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install git+https://github.com/KnoxOps/agent-runbook.git`</sub>
- **[agent-dotfiles](https://github.com/saqibameen/agent-dotfiles)** — Write AI coding rules once, sync to every agent. Supports Command Code, Claude Code, Cursor, Copilot, Codex, OpenCode
  <sub>★ 14 · TypeScript · MIT · npx · pushed 2026-03-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx agent-dotfiles`</sub>
- **[openflow](https://github.com/surlymochan/evalid)** — Executable delivery workflows for Claude Code, Codex, and Cursor — YAML phases with code-enforced red/green TDD proof gates via the xflow CLI. Published on npm with SWE-bench Verified results
  <sub>★ 11 · JavaScript · MIT · gh-action · pushed 2026-12-21</sub>
  <sub>`uses: surlymochan/openflow@main # in .github/workflows/*.yml`</sub>
- **[openclaw-memorybox](https://github.com/Ramsbaby/openclaw-memorybox)** — Memory hygiene CLI for Claude Code — prevents context overflow crashes, 83% MEMORY.md size reduction, zero dependencies
  <sub>★ 10 · Shell · MIT · script · pushed 2026-10-13 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/Ramsbaby/openclaw-memorybox/main/install.sh | bash`</sub>
- **[cc-hud](https://github.com/WaterTian/cc-hud)** — Compact single-line Claude Code statusline -- model, context usage (1/8-char progress bar), active subagents, 5h/7d rate-limit countdowns. Pure Node.js, zero deps, Windows-safe
  <sub>★ 10 · TypeScript · MIT · npm · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g cc-hud`</sub>
- **[Context-OS](https://github.com/sravan27/context-os)** — Public repo scanner and GitHub Action gate for coding-agent context bloat across Claude Code, Codex, Cursor, and OpenCode
  <sub>★ 10 · Python · MIT · script · pushed 2026-05-28 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/sravan27/context-os/main/setup.sh | bash`</sub>
- **[Cortex](https://github.com/SKULLFIRE07/cortex-memory)** — Persistent AI memory for coding assistants. Auto-captures decisions, patterns, and context across sessions. VSCode extension + CLI + MCP server. Free
  <sub>★ 9 · TypeScript · MIT · npm · pushed 2026-03-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g cortex-memory`</sub>
- **[StackX](https://github.com/nisarg1212/StackX)** — Local-first CLI (npx stackx doctor) to audit MCP token overhead, detect rule drift in CLAUDE.md/.cursorrules/AGENTS.md, scan mcp.json for leaked secrets, switch MCP profiles, and sync editor configs
  <sub>★ 8 · TypeScript · MIT · npx · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx stackx doctor`</sub>
- **[cc-agents-md](https://github.com/GeiserX/cc-agents-md)** — CLI tool and SessionStart hook that loads AGENTS.md files into Claude Code sessions. Walks from CWD to git root, inlines small files, emits read instructions for large ones. Supports mid-session reload, context preservation, custom patterns, and stat-based caching. GPL-3.0
  <sub>★ 8 · JavaScript · GPL-3.0 · npx · pushed 2026-08-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx cc-agents-md setup`</sub>
- **[claude-kit](https://github.com/luiseiman/dotforge)** — Configuration factory for Claude Code -- 13 composable stacks, 6 agents, audit scoring, practices pipeline. Bootstraps and maintains .claude/ across projects
  <sub>★ 8 · Shell · MIT · script · pushed 2026-11-04 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/luiseiman/dotforge/main/install.sh | bash`</sub>
- **[CtxWise](https://github.com/FramY2/ctxwise)** — CLI and GitHub Action that estimates startup-context tokens from CLAUDE.md, AGENTS.md, Cursor rules, and MCP tool schemas, checks them against a token budget, and scans these files for leaked secrets and prompt-injection patterns. npm: @framy2/ctxwise. Apache-2.0
  <sub>★ 8 · TypeScript · Apache-2.0 · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @framy2/ctxwise@2 demo`</sub>
- **[NeoCore](https://github.com/VincentPorquet777/neocore)** — One local SQLite memory shared by Claude Code, Codex, Cursor, Gemini CLI, Copilot CLI and Hermes via hooks and MCP. Recall makes no LLM calls and quotes past messages verbatim with date and source. Apache-2.0
  <sub>★ 8 · Python · Apache-2.0 · pipx · pushed 2026-12-21 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`pipx install "neocore-memory[embed]"`</sub>
- **[dayan-enterprise-ai-skills](https://github.com/Kosmoray/opc-ai-os)** — Chinese-language enterprise workflow skills for contract review, bidding, RAG, and ERP order-change checks. MIT
  <sub>★ 8 · Python · npx · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y skills add Kosmoray/opc-ai-os`</sub>
- **[claude-memory-bridge](https://github.com/LewenW/claude-memory-bridge)** — Cross-project memory sharing via namespaces. Adds a shared layer between global and project-scoped memory so projects selectively share knowledge. MCP server, no database
  <sub>★ 7 · Python · MIT · clone · pushed 2026-04-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/LewenW/claude-memory-bridge.git`</sub>
- **[gemini-claude-bridge](https://github.com/weijiafu14/gemini-claude-bridge)** — Gemini-to-Claude protocol converter for using Gemini models as Claude Code backend. Fixes 3 LiteLLM bugs
  <sub>★ 7 · Python · MIT · pip · pushed 2026-11-20 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install "gemini-claude-bridge[proxy]"`</sub>
- **[context-hygiene](https://github.com/epoko77-ai/context-hygiene)** — Read-only Turn-1 context X-ray &amp; 1-command rollback for Claude Code, Codex CLI, and Antigravity. Audits 0-call global skills/agents, heavy plugins, 0-call MCP connectors, and O(N^2) sessions; archives safely with symlink protection; non-blocking H9-01 boundary hook (calls >= 150 or ctx >= 350K). Zero deps, zero LLM calls, MIT. uvx --from git+https://github.com/epoko77-ai/context-hygiene.git contex
  <sub>★ 7 · Python · MIT · uv · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx --from git+https://github.com/epoko77-ai/context-hygiene.git context-hygiene scan --days 30`</sub>
- **[computer-use-mini](https://github.com/joenayer/computer-use-mini)** — Single ~8 MB zero-unsafe Rust MCP server (21 tools, &lt;5k schema tokens) giving Claude Code signed-in Chrome, shell/PTY, filesystem, and desktop automation (via optional cua-driver HTTP service) over Streamable HTTP on Windows/Linux/macOS. MIT / Apache-2.0
  <sub>★ 7 · Rust · MIT · scoop · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`scoop bucket add joenayer https://github.com/joenayer/scoop-bucket scoop install computer-use-mini`</sub>
- **[unity-ai-agent-rules](https://github.com/scoyoc5/unity-ai-agent-rules)** — Rules + AGENTS.md for Claude Code and Cursor in Unity projects. Stops missing using lines, made-up APIs, and Unity 6 vs 2022 LTS API mixups. MIT
  <sub>★ 6 · MIT · clone · pushed 2026-11-19</sub>
  <sub>`git clone https://github.com/scoyoc5/unity-ai-agent-rules`</sub>
- **[claude-token-lens](https://github.com/wassimbensalem/claude-token-lens)** — Real-time token attribution from local Claude Code JSONL sessions — see which tool, agent, MCP server, or skill is burning your quota. Live Ink dashboard, burn rate, ETA, 5h + 7-day tracking, zero telemetry. npm install -g claude-token-lens
  <sub>★ 5 · TypeScript · npm · pushed 2026-11-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g claude-token-lens`</sub>
- **[RepoGuard](https://github.com/taylormatematica-beep/repoguard)** — Architecture and security diagnostics for AI-assisted codebases, with CLI, pull request review, and MCP integrations. MCP: npx -y repoguard-rules@1.7.1 mcp
  <sub>★ 5 · HTML · MIT · npm · pushed 2026-11-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g repoguard-rules`</sub>
- **[openclaw-self-evolving](https://github.com/Ramsbaby/openclaw-self-evolving)** — Weekly self-improvement pipeline — scans Claude Code logs, proposes CLAUDE.md/AGENTS.md rule changes, zero API cost
  <sub>★ 4 · Shell · MIT · script · pushed 2026-10-13 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/Ramsbaby/openclaw-self-evolving/main/install.sh | bash`</sub>
- **[P2PA](https://github.com/SanjoyDat1/P2PA)** — Serverless P2P context sync for local AI agents (Cursor, Claude Code, Claude Desktop) over Hyperswarm. Ed25519 peer authentication (allowlist, no server trust), RFC 6902 JSON Patch diffs, versioned conflict detection, Markdown audit trail attributed per peer. npm install -g p2pa
  <sub>★ 4 · TypeScript · MIT · npm · pushed 2026-08-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g p2pa`</sub>
- **[AgentsInFlow](https://github.com/hhammoud/AgentsInFlow)** — Self-hosted desktop workspace for governed AI development — run Claude Code, Codex, Cursor, OpenCode in isolated runtimes with persistent memory, ticket-driven orchestration, git worktrees per execution, browser bridge, 28 diagram types, session forking. Free early access, no sign-up. Electron (macOS/Windows)
  <sub>★ 4 · source · pushed 2026-04-27 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/hhammoud/AgentsInFlow.git`</sub>
- **[ccs](https://github.com/Ike-li/ccs)** — Tiny Claude Code provider switcher for Anthropic-compatible endpoints. Homebrew install, DeepSeek/OpenRouter presets, ccs doctor, no proxy or daemon
  <sub>★ 4 · Shell · GPL-3.0 · brew · pushed 2026-06-16 · macOS</sub>
  <sub>`brew install Ike-li/tap/ccs`</sub>
- **[workkit](https://github.com/itw-creative-works/workkit)** — Claude Code plugin that runs GitHub Issues as the work pipeline. Issue labels track each task from spec to build, QA and done; a manager agent dispatches scout, worker and verifier subagents, and guard hooks enforce tests and commit rules. Install: /plugin marketplace add ITW-Creative-Works/workkit
  <sub>★ 4 · JavaScript · source · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/ITW-Creative-Works/workkit.git`</sub>
- **[rulereceipt](https://github.com/rulereceipt/rulereceipt)** — Reads a Claude Code session transcript from local ~/.claude/projects/*.jsonl and checks it against the project's CLAUDE.md / AGENTS.md — reports per rule whether it was followed, broken, or could not be determined mechanically, each with quoted evidence. Local, no network calls by default. npx rulereceipt check
  <sub>★ 4 · TypeScript · npm · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g rulereceipt`</sub>
- **[claude-lb](https://github.com/softkleenex/claude-lb)** — Self-hosted gateway for pooling Claude subscriptions and Anthropic API keys behind one endpoint. Prefix-hash prompt-cache affinity with per-model savings math, 5h/7d unified quota pacing, isolated native claude CLI transport, and a built-in React dashboard. MIT. uvx claude-lb demo
  <sub>★ 4 · TypeScript · MIT · uv · pushed 2026-11-30 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx claude-lb demo`</sub>
- **[WaitPerk](https://github.com/sammpentz-commits/waitperk-client)** — Sponsored status line for Claude Code. One sponsor message renders in the status bar and developers are paid for the verified time it is on screen, with sponsor payments split 50/50 with the developer pool. Single-file stdlib-only Python client, Ed25519-signed self-updates, byte-exact uninstall. Source-available at the linked repo; live numbers at waitperk.com
  <sub>★ 4 · Python · source · pushed 2026-08-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/sammpentz-commits/waitperk-client.git`</sub>
- **[claude-overlay](https://github.com/mzmmoazam/claude-overlay)** — CLI for managing Claude Code project configs across custom providers (Databricks, Bedrock, OpenRouter, LiteLLM, Cloudflare). Overlay merge/remove, MCP web search setup, multi-provider switching, team config export/import
  <sub>★ 3 · Shell · MIT · brew · pushed 2026-09-04 · WSL2? · macOS · Linux?</sub>
  <sub>`brew tap mzmmoazam/claude-overlay`</sub>
- **[keenable-claude-plugin](https://github.com/keenableai/keenable-claude-plugin)** — Web search and page fetch for Claude Code from Keenable, an independent web index built for agents. MCP server (https://api.keenable.ai/mcp) plus a web lookup skill; 100K free requests/month
  <sub>★ 3 · Shell · MIT · source · pushed 2026-12-17</sub>
  <sub>`git clone https://github.com/keenableai/keenable-claude-plugin.git`</sub>
- **[SafeInstall](https://github.com/Mickdownunder/SafeInstall)** — Supply-chain gate for agent installs — MCP package checks (typosquat, release age, Sigstore provenance) plus enforced install-guard hooks for Claude Code, Codex, and Cursor with a tamper-evident trust surface. MIT. npm install -g safeinstall-cli
  <sub>★ 3 · TypeScript · MIT · npm · pushed 2026-12-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g safeinstall-cli`</sub>
- **[Nox](https://github.com/sehynn/nox)** — Overnight batch skill for Claude Code and Codex: works a queue of independent tickets unattended (design → adversarial review by a separate agent → implement → test → draft PR), capped hard at draft-PR creation — never promotes to ready, never merges, never writes to prod. Every README claim links to a real issue/PR in a live demo repo, including two real prompt-injection tickets it refused. MIT
  <sub>★ 3 · MIT · source · pushed 2026-09-15</sub>
  <sub>`git clone https://github.com/sehynn/nox.git`</sub>
- **[Weaver](https://github.com/sean35mm/weaver)** — Local coordination CLI for multiple coding agents in one repo. Agents announce tasks, claim paths/globs, check overlaps, and leave shared notes through a repo-local SQLite store. Works across Claude Code, Codex, OpenCode, and Pi. MIT
  <sub>★ 3 · TypeScript · MIT · script · pushed 2026-12-21 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/sean35mm/weaver/main/install.sh | sh`</sub>
- **[claude46](https://github.com/sparklingneuronics/claude-code-helpers)** — Pin Claude Code to Opus 4.6 + version 2.1.110 for reproducible workflows. Separate claude46 launcher with auto-updates blocked, while normal claude keeps updating. macOS, Linux, WSL, Windows. MIT
  <sub>★ 3 · PowerShell · MIT · psh · pushed 2026-05-29 · Win · WSL2 · macOS? · Linux?</sub>
  <sub>`irm https://raw.githubusercontent.com/sparklingneuronics/claude-code-helpers/main/install-claude47.ps1 | iex`</sub>
- **[Claude Limit Saver](https://github.com/aaqilmohamedkt/claude-limit-saver)** — Zero-dependency Rust CLI that compresses prompts/context locally, estimates tokens, summarizes long chats, and tracks usage budgets so Claude limits last longer. MIT, on crates.io (cargo install claude-limit-saver), no network/API key
  <sub>★ 3 · Rust · MIT · cargo · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`cargo install claude-limit-saver`</sub>
- **[claude-code-kickstart](https://github.com/ypollak2/claude-code-kickstart)** — Opinionated starter kit — one command to install curated MCP servers, hooks, agents, and profiles. Includes auto-detect, 12 agents, 10 profiles, and 20+ shell commands
  <sub>★ 2 · Shell · MIT · clone · pushed 2026-03-26 · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/ypollak2/claude-code-kickstart`</sub>
- **[claude-code-power-stack](https://github.com/bluzername/claude-code-power-stack)** — Ghost memory, conversation search, session naming, and Manus-style planning in a single install with cheat sheet PDF
  <sub>★ 2 · Shell · MIT · script · pushed 2026-12-04 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/bluzername/claude-code-power-stack/main/setup.sh | bash`</sub>
- **[clooks](https://github.com/mauribadnights/clooks)** — Persistent hook daemon that replaces per-invocation spawning -- 112x faster hooks with batching, dependency resolution, metrics
  <sub>★ 2 · TypeScript · MIT · npm · pushed 2026-03-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @mauribadnights/clooks`</sub>
- **[cognitropy-lab](https://github.com/DaxxSec/cognitropy-lab)** — Autonomous workspace factory powered by a date-seeded entropy engine (363 domains, 22 categories, 18.8M unique outcomes). Builds one new Agent Workspace Model-compliant workspace daily — from firmware RE to aquaponics to satellite comms — with full slash commands, workflows, and secrets scanning. Zero human intervention
  <sub>★ 2 · Python · clone · pushed 2026-06-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/DaxxSec/cognitropy-lab.git`</sub>
- **[claude-code-memory-guide](https://github.com/Acteq1391gp/claude-code-memory-guide)** — Zero-to-production memory setup: CLAUDE.md + MEMORY.md + MemPalace semantic search + session hooks + warm-model daemon + nightly Karpathy compile with free-LLM key rotation. Three guides — linear tutorial, memory format reference, automation reference. Runnable scripts, secrets-in-git precommit guard, end-to-end verification checklist. MIT
  <sub>★ 2 · Python · source · pushed 2026-05-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Acteq1391gp/claude-code-memory-guide.git`</sub>
- **[AgentMemory](https://github.com/emirhannavdar/AgentMemory)** — Local-first SQLite/FTS5 project memory and Git Intelligence stdio MCP server (16 tools) for Claude Code, Codex, Cursor, and VS Code — SHA-256-verified decisions, Error Memory, checkpoints, Decision Guardrails, and read-only Git diff preflight checks. MIT, zero cloud/API keys. uv tool install agentmemory-local
  <sub>★ 2 · Python · MIT · uv · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install agentmemory-local==0.3.1`</sub>
- **[llm-prices](https://github.com/benbencodes/llm-prices)** — CLI + Python library + MCP server to look up and compare LLM API costs across 167 models from 23 providers (OpenAI, Anthropic, Google, xAI, DeepSeek, Groq, and more). Ask Claude "what's the cheapest model for 10k input + 2k output?" before making API calls. Zero deps, no API key. pipx install git+https://github.com/benbencodes/llm-prices
  <sub>★ 2 · Python · MIT · pipx · pushed 2026-05-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install git+https://github.com/benbencodes/llm-prices`</sub>
- **[skillup](https://github.com/M1chlCZ/skill-updater)** — Go terminal dashboard (Bubble Tea / Lip Gloss) and CLI to inspect installed AI agent skills across ~/.claude/skills, ~/.codex/skills, and ~/.agents/skills, verify Git trees without overwriting local edits, link untracked skills to GitHub sources, and apply staged updates that restore the previous folder if saving the lockfile fails. brew install m1chlcz/tap/skillup
  <sub>★ 2 · Go · MIT · npx · pushed 2026-12-10 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`npx skills`</sub>
- **[hootlens-mcp](https://github.com/Parallel-Platforms/hootlens-mcp)** — Session replays and click heatmaps from real website visits. Claude Code can find clicks that broke, jump to the JavaScript error and source line, fix it, and check whether the fix helped. Install: claude mcp add --transport http hootlens https://mcp.hootlens.com/mcp
  <sub>★ 2 · TypeScript · MIT · npx · pushed 2026-11-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @hootlens/mcp login`</sub>
- **[oss-distributor](https://github.com/yarin-hochman1/oss-distributor)** — A Claude Code agent that gets your open-source project listed in GitHub awesome-lists and registries, with an approval gate before anything gets submitted. git clone https://github.com/yarin-hochman1/oss-distributor ~/.claude/agents/oss-distributor
  <sub>★ 2 · MIT · clone · pushed 2026-07-15</sub>
  <sub>`git clone https://github.com/<your-username>/oss-distributor`</sub>
- **[operating-kit](https://github.com/Sharrmavishal/operating-kit)** — Portable, project-agnostic operating method for Claude Code and Cursor. Ships builder + strategic-vetting persona, vigilance protocol, multi-model collaboration, silent-failure field notes, incident response, 5 subagent templates (session-start/end, code-review, deploy, prod-logs), memory seeds, and Cursor .mdc adapter. Self-installs via one paste. MIT
  <sub>★ 2 · MIT · source · pushed 2026-07-07</sub>
  <sub>`git clone https://github.com/Sharrmavishal/operating-kit.git`</sub>
- **[agent-watchdog](https://github.com/LittlePeter52012/agent-watchdog)** — Lease-based cross-agent supervision CLI and portable SKILL.md for Claude Code, Codex, Cursor, Antigravity, Gemini CLI, and OpenCode. Pairs turn-completion hooks with a local read-only probe for disconnects/stalls and queues reminders when a draft is detected. Stdlib-only Python, AGPL-3.0-only. agenttools.cc
  <sub>★ 2 · Python · Apache-2.0 · clone · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/LittlePeter52012/agent-watchdog.git`</sub>
- **[Claude Command Center](https://github.com/tuning-labs-oss/claude-command-center)** — Production-tested workspace template with session hooks, structured memory (4 types), multi-domain routing, daily task tracking, and interactive /setup onboarding. 6 domain templates, pre-commit safety, example skills
  <sub>★ 1 · Shell · MIT · clone · pushed 2026-03-23</sub>
  <sub>`git clone https://github.com/YOUR_USERNAME/claude-command-center.git`</sub>
- **[cc-tempo](https://github.com/O0000-code/cc-tempo)** — Claude Code statusline with wall-clock active work time, SubAgent speedup ratio, /clear-resilient PID timer, code-churn sparkline with trend arrow, and multi-instance detection. Bash + TypeScript, MIT
  <sub>★ 1 · Shell · MIT · clone · pushed 2026-05-07 · macOS?</sub>
  <sub>`git clone https://github.com/O0000-code/cc-tempo.git`</sub>
- **[devhelm-mcp-server](https://github.com/devhelmhq/mcp-server)** — Uptime monitoring, incident management, alerting, and dependency status via MCP. Manage monitors, query third-party service health, and configure alert channels. PyPI: devhelm-mcp-server. Docs
  <sub>★ 1 · Python · MIT · uv · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx devhelm-mcp-server`</sub>
- **[claude-codex-orca-bridge](https://github.com/changhyu/claude-codex-orca-bridge)** — Zero-dependency Python MCP server and async HTTPS callback bridge connecting Claude Code Cloud, Codex Cloud, and local Orca multi-agent terminals with HMAC-SHA256 signed queues and SHA-256 verified file transfers. Zero pip deps, MIT
  <sub>★ 1 · Python · MIT · clone · pushed 2026-12-04 · WSL2 · macOS? · Linux</sub>
  <sub>`git clone https://github.com/changhyu/claude-codex-orca-bridge.git`</sub>
- **[clawleak](https://github.com/tranhoangtu-it/clawleak)** — Zero-dependency offline secret scanner and lossless JSON/JSONL redactor for Claude Code (.claude/settings.local.json, ~/.claude/projects/*.jsonl), Cursor, Codex, Gemini CLI, and MCP configs, with a PreToolUse hook. npx clawleak. MIT
  <sub>★ 1 · TypeScript · MIT · psh · pushed 2026-12-16 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`irm https://raw.githubusercontent.com/tranhoangtu-it/clawleak/main/install.ps1 | iex`</sub>
- **[centsible](https://github.com/ntrieuvi97/centsible)** — Experience-driven cost and token optimization for AI coding agents (Claude Code, Google Antigravity, OpenClaw). Ephemeral micro-skills, deterministic loop guards &amp; verified dollar ROI telemetry. Zero dependencies. MIT
  <sub>★ 1 · HTML · MIT · pip · pushed 2026-12-04 · Win · WSL2? · macOS · Linux</sub>
  <sub>`pip install git+https://github.com/ntrieuvi97/centsible.git`</sub>
- **[50 Dark Themes for Claude Code](https://github.com/notgabriels-sys/claude-code-50-dark-themes)** — MIT-licensed pack of 50 native Claude Code themes with semantic status colors, a visual gallery, and a stable v1.0.0 release. Install with /plugin marketplace add notgabriels-sys/claude-code-50-dark-themes, then /plugin install 50-dark-themes@notgabriels-themes
  <sub>★ 1 · HTML · MIT · clone · pushed 2026-11-15 · WSL2 · macOS? · Linux</sub>
  <sub>`git clone https://github.com/notgabriels-sys/claude-code-50-dark-themes`</sub>
- **[cc-context-telemetry](https://github.com/technical-turtle/cc-context-telemetry)** — Pure-shell, zero-dependency Claude Code statusLine wrapper. Prepends context-window usage, 5h and 7d rate-limit percentages with reset countdowns, and the active model to your existing statusline. Writes per-session telemetry for hooks. MIT
  <sub>★ 1 · JavaScript · MIT · npm · pushed 2026-11-01 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm i -g cc-context-telemetry`</sub>
- **[ThreadFox](https://github.com/amflimited/threadfox)** — Paid MCP server + skill for Claude Code and Codex with 26 Reddit tools: reads community rules, searches, posts and replies through your own logged-in Chrome (Microsoft Playwright Extension), with a local SQLite ledger that blocks double posts, resolves lost responses and rechecks posts for removal. $49 one-time; the repo holds docs and the tool reference, the server installs after purchase
  <sub>★ 1 · source · pushed 2026-09-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/amflimited/threadfox.git`</sub>
- **[claude-init](https://github.com/horiastanxd/claude-init)** — One command generates AI context files -- CLAUDE.md, AGENTS.md, Cursor/Windsurf/Cline/Continue/Kilo Code/Trae rules, GEMINI.md, Copilot, Aider, Junie, Warp -- from a single repo scan. Runs as a CLI or MCP server, 100% local. npx @horiastanxd/claude-init
  <sub>★ 1 · TypeScript · MIT · npx · pushed 2026-06-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @horiastanxd/claude-init`</sub>
- **[The Froject](https://www.thefroject.com)** — Free browser-based wizard that generates complete Claude Code workspaces for go-to-market teams (marketing, sales, customer success, HR, finance, operations). Downloads a ZIP including CLAUDE.md, context files, and pre-built skills, commands, agents, rules, hooks, and settings tailored to your role. Client-side, no backend. Plugin marketplace at thefroject-plugins
  <sub>website</sub>
  <sub>`https://www.thefroject.com`</sub>
- **[agent-sync](https://github.com/LittlePeter52012/agent-sync)** — Local-first CLI to sync Skills, shared MCP definitions, and managed rules from one private Hub across Claude Code, Codex, Cursor, Antigravity, Gemini CLI, and OpenCode. Zero third-party deps, dry-run preview, AGPL-3.0-only. agenttools.cc
  <sub>Python · Apache-2.0 · clone · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/LittlePeter52012/agent-sync.git`</sub>
- **[expert-dispatch](https://github.com/simonsysun/expert-dispatch)** — Specialist Dispatch Pattern -- let cheap AI assistants delegate complex tasks to Claude Code CLI. Bash adapter with run/resume/review workflow, session continuity, per-project directories, and structured JSON output. Designed to be called by another AI system
  <sub>Shell · MIT · source · pushed 2026-04-01 · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/simonsysun/expert-dispatch.git`</sub>
- **[agent-handoff-kit](https://github.com/Agony13/agent-handoff-kit)** — Offline, zero-dependency Python CLI to scan, redact, diff, and 3-way merge agent memory/handoff files (CLAUDE.md, AGENTS.md, MEMORY.md), plus a scan-only GitHub Action for PR checks. pip install agent-handoff-tools
  <sub>Python · MIT · pip · pushed 2026-12-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install agent-handoff-tools # or run from source:`</sub>
- **[arleelabs-claude-code-starter](https://github.com/arlee-labs/arleelabs-claude-code-starter)** — Remote MCP connector setup &amp; zero-dependency Python 3.10+ offline verifier (verify_arlee_mcp_setup.py) for giving Claude Code image, video, voice, and text generation tools (8 MCP tools across 17 live models) under one flat-price subscription with hourly quotas and monthly video credits. Install: claude mcp add --transport http arlee https://api.arleelabs.com/mcp (then /mcp -> sign in). MIT. Docs:
  <sub>Python · MIT · source · pushed 2026-12-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/arlee-labs/arleelabs-claude-code-starter.git`</sub>
- **[ctx-surgeon](https://github.com/xudukongju/ctx-surgeon)** — Zero-runtime-dependency local (127.0.0.1) CLI + web workbench for Claude Code, Codex CLI, and Kiki session logs — Prompt-Cache Cliff Autopsy (per-turn cache hit-rate timeline + evidence-based root causes), Turn-0 static context tax preflight (instructions/skills/MCP schemas), surgical fork trim of giant tool outputs into new session files (Claude Code / Codex CLI), and shareable offline HTML autop
  <sub>JavaScript · MIT · npm · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g ctx-surgeon`</sub>
- **[agent-pack](https://github.com/LucianFord/agent-pack)** — 12 production-tested subagent configs + 3 multi-agent orchestration workflows for Claude Code and Kimi Code. Each agent ships dispatch conditions, known failure modes, and acceptance criteria. Found every documented vulnerability class on the OWASP NodeGoat benchmark, zero misses (single-run methodology in BENCHMARK.md). 3 agents free, MIT
  <sub>MIT · source · pushed 2026-09-25</sub>
  <sub>`git clone https://github.com/LucianFord/agent-pack.git`</sub>
- **[Grip (gripui)](https://gripui.com)** — Local browser automation CLI and stdio MCP server (com.gripui/grip) for driving local Chrome (CDP) or Firefox (WebDriver BiDi) with structured page state (gripui hud), numbered refs (gripui do ), and mid-run human-drives/agent-drives handoff. Free Claude Code plugin at DO-SAY-GO/grip-plugin; paid commercial license from DOSAYGO ($129/yr Solo Dev, $499/yr Pro Runner; no free tier)
  <sub>website</sub>
  <sub>`https://gripui.com`</sub>
- **[agent-hub-sync](https://github.com/zwintersea-blip/agent-hub-sync)** — Declarative single-source-of-truth CLI (agentsync) to synchronize MCP configs (~/.claude.json, .mcp.json), SKILL.md symlinks, and CLAUDE.md / AGENTS.md across Claude Code, Codex CLI, Cursor, Windsurf, VS Code, Gemini CLI, and OpenCode. Zero runtime deps (Python 3.11+ stdlib), TOML/JSON validation, doctor diagnostics, and snapshot rollback. MIT
  <sub>Python · MIT · clone · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/zwintersea-blip/agent-hub-sync.git`</sub>
- **[Light Cloud MCP Server](https://github.com/light-cloud-com/mcp-server)** — Deploy apps from GitHub or a local folder, add databases and manage domains on Light Cloud from Claude Code. claude mcp add light-cloud -- npx @light-cloud/mcp-server
  <sub>TypeScript · MIT · clone · pushed 2026-11-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/light-cloud-com/mcp-server.git`</sub>
- **[ipqc-cli](https://github.com/bozhouDev/ipqc-cli)** — Zero-dependency CLI &amp; Claude Code SessionStart hook for terminal egress IP purity, split-routing detection, and Anthropic/OpenAI/Gemini reachability (powered by ipqc.cc/claude). MIT
  <sub>JavaScript · MIT · npx · pushed 2026-12-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y github:bozhouDev/ipqc-cli claude --mask`</sub>
- **[claude-env-check](https://github.com/fusae/claude-env-check)** — Zero-dependency Python 3 CLI diagnostic to verify terminal proxy routing (HTTP_PROXY/HTTPS_PROXY/ALL_PROXY), egress IP/ASN reputation, timezone alignment, and TLS reachability before running Claude Code. Paired with no-login browser WebRTC/IP checker at envguard.dev. MIT
  <sub>Python · MIT · clone · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/fusae/claude-env-check.git`</sub>
- **[deepseek-v4-1-flash-cursor-claude-code-quickstart](https://github.com/bshx2024/deepseek-v4-1-flash-cursor-claude-code-quickstart)** — Production .cursorrules, Anthropic-compatible env setup, and zero-dependency Python exponential backoff client (retry_client.py) for running DeepSeek-V4.1 Flash in Claude Code, Cursor, and Windsurf. MIT. Guide
  <sub>Python · MIT · source · pushed 2026-11-25 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/bshx2024/deepseek-v4-1-flash-cursor-claude-code-quickstart.git`</sub>
- **[csm](https://github.com/soohunee/claude-session-manager)** — Finds and resumes any Claude Code session from any directory, not only the one you are standing in. Tagged sessions are archived outside Claude Code's 30-day transcript cleanup and restored in place on resume. Full-text search across transcripts, /persist slash command, session handoff trees, zero dependencies. MIT. npm: npm i -g claude-sessions-cli
  <sub>JavaScript · MIT · npm · pushed 2026-10-21 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install -g claude-sessions-cli`</sub>
- **[honeykey](https://github.com/joonmoogo/honeykey)** — Honeypot secrets for AI coding agents. Plants decoy credentials in a git-ignored bait file; a PreToolUse hook blocks any tool call that tries to send them, even base64/hex/reversed/split. Includes a GitHub Action for CI agents and a local prompt-injection red-team suite. Zero deps, MIT. npx honeykey init
  <sub>JavaScript · MIT · npx · pushed 2026-10-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx honeykey init # plants decoys + installs the Claude Code hook`</sub>
- **[context-audit](https://github.com/ishwar170695/context-audit)** — CLI that audits Claude Code session transcripts. Benchmarks token distribution across 27 real sessions: found 94.5% context reuse and &lt;1% prompt caching savings — falsifying two common optimization assumptions. Identifies workspace-recoverable vs. conversational memory for safe compaction. MIT
  <sub>Python · MIT · pip · pushed 2026-09-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install context-audit`</sub>
- **[claude-predeploy](https://github.com/IsaacYap90/claude-predeploy)** — Pre-deploy safety gate for Claude Code — verifies your deploy candidate is a git-descendant of what's actually live (so it can't silently drop a route or feature) and confirms the rollback path works, before you ship. Load-bearing checks are deterministic exit-code scripts; AI agents add code/security/visual/SEO judgment on top. MIT
  <sub>JavaScript · MIT · source · pushed 2026-07-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/IsaacYap90/claude-predeploy.git`</sub>
- **[AI Agent Safety Starter Pack](https://github.com/el-zachariah/ai-agent-safety-starter-pack)** — Free repo preflight and command-hook starter pack for Claude Code, Codex, Cursor, and other AI coding agents. Includes a one-minute risk scorecard, red-flag-to-action matrix, handoff playbook, upgrade checklist, and copy-paste agent task prompt
  <sub>Python · MIT · clone · pushed 2026-07-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/el-zachariah/ai-agent-safety-starter-pack.git`</sub>
- **[ConfigDeck](https://github.com/tepesama/configdeck-cli)** — Marketplace and directory for Claude Code configs — search 1,200+ subagents, skills, commands, hooks and MCP and install into .claude/ in one click or via npx configdeck add. Portable via agentskills.io, every listing safety-scanned. configdeck.com
  <sub>JavaScript · MIT · npx · pushed 2026-07-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx configdeck add code-reviewer`</sub>
- **[safedeps](https://github.com/Jeneidi/safedeps)** — Grounds dependency choices in live OSV.dev/CVE data so Claude stops suggesting known-vulnerable package versions. Skill + PreToolUse hook, stdlib-only, no API key
  <sub>Python · MIT · clone · pushed 2026-06-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Jeneidi/safedeps.git`</sub>
- **[opscale-setup](https://github.com/jordan23wagner-ops/opscale-setup)** — One-command Claude Code setup — deploys 10 production hooks, 5 skills, CLAUDE.md, and settings.json tailored to your stack via a 3-question wizard. Zero deps, MIT. npx opscale-setup
  <sub>JavaScript · npx · pushed 2026-06-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx opscale-setup`</sub>
- **[pointsandstays-mcp](https://github.com/DPWonder/pointsandstays-mcp)** — Keyless Streamable HTTP MCP server (https://pointsandstays-mcp.team-f86.workers.dev/mcp) with 6 read-only travel fine-print and credit card points math tools: live transfer bonuses, expiring travel credits, tourist taxes, airline bag/delay refund rules, resort fee waivers, and true-cost calculations backed by CC BY 4.0 datasets at pointsandstays.com/data. Install: claude mcp add --transport http p
  <sub>TypeScript · MIT · source · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/DPWonder/pointsandstays-mcp.git`</sub>
- **[agentdiet](https://github.com/rktdev/agentdiet)** — Local CLI (npx agentdiet) that audits startup context across Claude Code, Codex CLI, Cursor, Gemini CLI and OpenCode, flags unused MCP servers and skills from session logs, and trims them with SHA-256 backups for byte-for-byte restore. MIT
  <sub>TypeScript · MIT · npx · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx agentdiet # audit (same as `agentdiet scan`)`</sub>
- **[Memoreal](https://github.com/kolivritech/memoreal-mcp)** — Deterministic long-term memory and polyglot code intelligence MCP server and plugin for Claude Code and 16 other AI coding harnesses. 32 MCP tools (cross-session recall, call trees, blast-radius impact, dead code, test gaps), lifecycle hooks, and worktree-aware namespaces. MIT connector. Use the pinned MCP preset with service credentials supplied outside the repository
  <sub>JavaScript · MIT · npx · pushed 2026-12-23 · Win? · WSL2 · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @kolivri/memoreal-mcp audit`</sub>
- **[Perfloop](https://perfloop.ai)** — Hosted MCP server and Claude Code plugin (perfloop/plugins) that finds bugs, security flaws, and performance regressions in repositories and proves each fix with a failing-before/passing-after check or benchmark before opening a pull request. Docs
  <sub>website</sub>
  <sub>`https://perfloop.ai`</sub>
- **[FinHot](https://finhot.wangdada8208.xyz/en/agent)** — Free, no-auth financial news intelligence for China and global markets with AI-translated bilingual EN/ZH summaries, source-linked daily briefings, remote MCP server (https://finhot.wangdada8208.xyz/api/mcp, 7 read-only tools), REST API v1 (OpenAPI), and bilingual RSS feeds. Live site. Docs/repo
  <sub>website</sub>
  <sub>`https://finhot.wangdada8208.xyz/en/agent`</sub>
- **[veselo-ai](https://github.com/KOLAYDER69/veselo-ai)** — OpenAI-compatible AI API gateway &amp; remote Streamable HTTP MCP server (https://veselo.ai/mcp) giving Claude Code, Cursor, and Cline access to 205 text, image, video, TTS, STT, and music models under one pay-as-you-go balance. Zero-dep CLI &amp; Python SDK, MIT. Docs: veselo.ai/docs/mcp
  <sub>JavaScript · MIT · source · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/KOLAYDER69/veselo-ai.git`</sub>
- **[claude-code-cheat-sheet](https://cc.storyfox.cz/)** — Complete one-page printable reference — all shortcuts, commands, CLI flags, MCP config, memory, skills, agents. Auto-updated daily from official docs. EN · ZH · JA · KO
  <sub>website</sub>
  <sub>`https://cc.storyfox.cz/`</sub>
- **[Not Human Search MCP](https://nothumansearch.ai/)** — Agent-first search engine for AI-accessible tools — 9,000+ sites indexed. Search by category, check agentic scores, verify MCP endpoints. MCP server at nothumansearch.ai/mcp, REST API at /api/v1/search. Go
  <sub>website</sub>
  <sub>`https://nothumansearch.ai/`</sub>
- **[AI Dev Jobs MCP](https://aidevboard.com/)** — AI/ML job board with 5,200+ roles across 260+ companies. Search jobs, filter by tags/salary/location, post listings programmatically. MCP server at aidevboard.com/mcp, REST API at /api/v1/jobs. Go
  <sub>website</sub>
  <sub>`https://aidevboard.com/`</sub>
- **[ToolRouter](https://toolrouter.com)** — Give Claude Code superpowers -- 150+ tools on demand with one account. Competitor research, video production, web search, image generation, security scanning, and more. claude mcp add toolrouter -- npx -y toolrouter-mcp
  <sub>website</sub>
  <sub>`https://toolrouter.com`</sub>
- **[TokRepo](https://tokrepo.com)** — Curated, community-ranked registry of 600+ agent skills, MCP servers, prompts, scripts, workflows, and configs. Cross-platform tagging (Claude Code, Codex CLI, Gemini CLI, Cursor), upvotes and usage data
  <sub>website</sub>
  <sub>`https://tokrepo.com`</sub>
- **[Claude Code Skills 中文精选集](https://claude-skills.bt199.com/)** — Chinese curated directory of 140+ Claude Code Skills, Agents, Plugins, and workflows for Chinese-speaking Claude Code users
  <sub>website</sub>
  <sub>`https://claude-skills.bt199.com/`</sub>
- **[Bring Your AI](https://bringyour.ai/claude-code-to-codex)** — Local-first Claude Code to Codex migration path. Keeps harness files local, maps CLAUDE.md/AGENTS.md guidance and MCP config, and adds a Codex import checklist for hooks, secret refs, and non-equivalent behavior before Codex edits code
  <sub>website</sub>
  <sub>`https://bringyour.ai/claude-code-to-codex`</sub>
- **[Drevon](https://drevon.dev)** — Mac desktop workspace for GTM engineers. Run parallel AI agents powered by Claude Code, Codex, or Copilot to build target lists, score accounts, and pull prospect intel
  <sub>website</sub>
  <sub>`https://drevon.dev`</sub>
- **[SkillSignal Cross-Agent Converter](https://skill-signal.org/tools/converter)** — Free, client-side converter between SKILL.md, Cursor .mdc, Windsurf rules, AGENTS.md, GitHub Copilot instructions, and Cline with automatic YAML frontmatter completion
  <sub>website</sub>
  <sub>`https://skill-signal.org/tools/converter`</sub>
- **[SkillSignal Security &amp; Permission Linter](https://skill-signal.org/tools/scanner)** — Browser-only static risk scanner for SKILL.md and agent rules (flags destructive shell commands, credential reads, outbound requests, and prompt injection)
  <sub>website</sub>
  <sub>`https://skill-signal.org/tools/scanner`</sub>
- **[Skillselion](https://skillselion.com)** — Directory of thousands of community-vetted Claude Code skills, MCP servers &amp; marketplaces ranked by real install counts. Its skillselion-mcp server lets an agent search and load_skill a real SKILL.md mid-task. npx -y skillselion-mcp
  <sub>website</sub>
  <sub>`https://skillselion.com`</sub>
- **[Pinthread](https://pinthread.dev/mcp-server/)** — Hosted website feedback MCP server for Claude Code. Reviewers pin threaded comments to page elements, and coding agents read, reply to, and resolve them. Remote endpoint: https://pinthread.dev/mcp
  <sub>website</sub>
  <sub>`https://pinthread.dev/mcp-server/`</sub>
- **[Macswarm](https://macswarm.com)** — Hosted macOS Pods on Apple silicon with the Latest Xcode and iOS Simulators for Claude Code and Codex agents, billed per Pod-hour
  <sub>website</sub>
  <sub>`https://macswarm.com`</sub>
- **[AI Code With](https://aicodewith.ai/en)** — Hosted pay-as-you-go unified API for coding agents such as Claude Code, Codex, OpenCode, and Cursor, with documented OpenAI- and Anthropic-compatible endpoints. Docs. Pricing
  <sub>website</sub>
  <sub>`https://aicodewith.ai/en`</sub>
- **[HopBase](https://hop-base.com)** — Hosted OpenAI- and Anthropic-compatible AI API gateway unifying Claude, GPT/Codex, Gemini, DeepSeek, and Grok behind one base URL with failover, team quotas, and a read-only MCP server (com.hop-base/mcp). Docs. AI Agent Setup. Pricing
  <sub>website</sub>
  <sub>`https://hop-base.com`</sub>
- **[Otdano](https://otdano.ru/docs)** — Multi-agent workspace and task board for teams running local Claude Code, Codex, and Gemini CLI agents alongside human reviewers: staged tasks, scheduled autopilots, review verdicts, and file handoffs. Local-agent mode is free. Backlog workflow
  <sub>website</sub>
  <sub>`https://otdano.ru/docs`</sub>
- **[HypeDesk](https://hypedesk.io/mcp)** — Hosted MCP server with a checked, daily-updated database of places to promote a product (launch platforms, directories, newsletters, subreddits, awesome lists): the link each listing really gives, badge rules and exact submission forms, so Claude Code can plan a launch, fill the forms and track every place. Remote endpoint: https://hypedesk.io/mcp (OAuth). Paid, from $49 for 12 months
  <sub>website</sub>
  <sub>`https://hypedesk.io/mcp`</sub>

## Companion Apps &amp; GUIs

- **[Ruflo](https://github.com/ruvnet/ruflo)** — Agent orchestration platform -- deploy multi-agent swarms, coordinate autonomous workflows, distributed swarm intelligence, RAG integration
  <sub>★ 85k · TypeScript · MIT · npm · pushed 2026-12-23 · Win · WSL2 · macOS · Linux</sub>
  <sub>`npm install -g ruflo@latest`</sub>
- **[AionUI](https://github.com/iOfficeAI/AionUi)** — Free local open-source 24/7 Cowork app for Gemini CLI, Claude Code, Codex, and OpenCode
  <sub>★ 35k · TypeScript · Apache-2.0 · brew · pushed 2026-11-05 · Win · WSL2? · macOS · Linux</sub>
  <sub>`brew install aionui`</sub>
- **[CloudCLI](https://github.com/siteboon/claudecodeui)** — Free open-source web/mobile UI for Claude Code, Cursor CLI, and Codex. Responsive design, integrated shell, file explorer, git explorer
  <sub>★ 15.1k · TypeScript · AGPL-3.0 · npm · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @cloudcli-ai/cloudcli`</sub>
- **[Orkas](https://github.com/Orkas-AI/Orkas)** — Open-source, local-first desktop AI workspace whose Commander coordinates specialist agents and local Claude Code sessions through one chat
  <sub>★ 6.5k · JavaScript · MIT · clone · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Orkas-AI/Orkas.git`</sub>
- **[qwen-audio-agent](https://github.com/QwenAudio/qwen-audio-agent)** — Full-duplex voice interface for Claude Code and other ACP agents -- talk hands-free with barge-in, spoken permission prompts, async task results read back, and a local wake word (sherpa-onnx). macOS desktop app, terminal TUI, and web UI
  <sub>★ 3.4k · JavaScript · Apache-2.0 · npm · pushed 2026-12-23 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`npm install -g qwen-audio-agent`</sub>
- **[Agent Teams](https://github.com/777genius/agent-teams-ai)** — Free desktop app for autonomous AI agent teams across Claude, Codex, and OpenCode. Give high-level commands; agents handle Kanban tasks, messaging, code review, and logs. Supports 200+ models and 75+ LLM providers
  <sub>★ 2.7k · TypeScript · AGPL-3.0 · clone · pushed 2026-12-23 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/777genius/agent-teams-ai.git`</sub>
- **[Companion](https://github.com/The-Vibe-Company/companion)** — Web &amp; mobile UI for Claude Code &amp; Codex. Launch parallel sessions, stream responses, approve tools, session recovery
  <sub>★ 2.4k · TypeScript · MIT · docker · pushed 2026-11-09 · WSL2 · Linux · Docker</sub>
  <sub>`docker run --rm --env-file .env.production companions.build migrate`</sub>
- **[Cate](https://github.com/0-AI-UG/cate)** — Open source desktop IDE on an infinite zoomable canvas. Arrange Monaco editors, xterm terminals, embedded browsers, and Claude Code agent panels in spatial workspace instead of tabs. Panels float, dock into splits, or detach into separate windows; layout persists per project. Electron, MIT, macOS/Windows/Linux
  <sub>★ 2.3k · TypeScript · MIT · brew · pushed 2026-12-23 · Win · WSL2 · macOS · Linux</sub>
  <sub>`brew install --cask cate`</sub>
- **[chops](https://github.com/Shpigford/chops)** — macOS app to browse, edit, and manage skills across Claude Code, Cursor, Codex, Windsurf, and Amp
  <sub>★ 2.1k · Swift · clone · pushed 2026-08-23 · macOS</sub>
  <sub>`git clone https://github.com/Shpigford/chops.git`</sub>
- **[Claude-Code-Workflow](https://github.com/catlog22/Claude-Code-Workflow)** — JSON-driven multi-agent cadence-team framework with intelligent CLI orchestration (Gemini/Qwen/Codex)
  <sub>★ 2.1k · TypeScript · MIT · npm · pushed 2026-06-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g claude-code-workflow`</sub>
- **[Alook](https://github.com/alookai/alook)** — Open-source team and community chat app (macOS, Windows, Linux, iOS, Android, web) where people collaborate in shared rooms alongside local Claude Code, Codex, and OpenCode sessions with remote mobile control (https://alook.ai). Apache-2.0
  <sub>★ 1.7k · TypeScript · Apache-2.0 · npx · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx @alook/app onboard`</sub>
- **[crit](https://github.com/tomasz-tomczyk/crit)** — Local browser UI for inline code review of any file or agent output; integrates with Claude Code via plan-hook to review and approve plans before execution, outputs structured .crit.json for agent consumption
  <sub>★ 1.5k · Go · MIT · go · pushed 2026-12-22 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`go install github.com/tomasz-tomczyk/crit/cmd/crit@latest`</sub>
- **[Bernstein](https://github.com/sipyourdrink-ltd/bernstein)** — Python orchestrator for 40+ CLI coding agents (Claude Code, Codex, Gemini CLI). Git worktree isolation, MCP server mode, HMAC audit trail. Plan-driven, deterministic. Apache-2.0
  <sub>★ 1.2k · Python · Apache-2.0 · uv · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uv tool install bernstein # or: pipx install bernstein`</sub>
- **[parallel-code](https://github.com/johannesjo/parallel-code)** — Run Claude Code, Codex, and Gemini side by side -- each in its own git worktree
  <sub>★ 1.1k · TypeScript · MIT · brew · pushed 2026-12-23 · WSL2 · macOS · Linux</sub>
  <sub>`brew install --cask parallel-code`</sub>
- **[Pi Bot](https://github.com/pibotspace/PiBot)** — Open-source (Apache-2.0) local-first AI agent team for macOS, Windows, Linux, and headless NAS. Run Claude Code, Codex, Cursor, OpenCode, and Ollama inside an OS sandbox on macOS and Linux; Windows commands run without a sandbox. Per-command approval cards, check-first 0-token routines, MCP support, and E2E-encrypted iOS/Android approvals. Zero telemetry
  <sub>★ 1k · TypeScript · Apache-2.0 · clone · pushed 2026-12-23 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/pibotspace/PiBot.git`</sub>
- **[AgentBox](https://github.com/madarco/agentbox)** — Run Claude Code, Codex or any agent in parallel, in isolated boxes that work as you, with your skills, memories and subscription. On your Mac (Docker or VMs) or in the cloud (Hetzner, DigitalOcean, Daytona, Vercel Sandbox, E2B). MIT
  <sub>★ 611 · TypeScript · MIT · clone · pushed 2026-12-18 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/madarco/agentbox`</sub>
- **[MyAgents](https://github.com/hAcKlyc/MyAgents)** — Open-source, local-first desktop AI agent workbench (Tauri 2 + Rust, macOS 13+ / Windows 10+, myagents.io). Runs Claude Code alongside built-in Claude SDK, DeepSeek, Codex, and Antigravity CLI with cross-runtime context handoff, zero-token Command Detector task scheduling, MCP tools, unified desktop + IM routing, and local Record notes/transcription. Apache-2.0
  <sub>★ 607 · TypeScript · Apache-2.0 · source · pushed 2026-12-20 · Win · macOS</sub>
  <sub>`git clone https://github.com/hAcKlyc/MyAgents.git`</sub>
- **[amux](https://github.com/mixpeek/amux)** — Open-source agent multiplexer for running dozens of parallel Claude Code sessions with web dashboard, self-healing watchdog, kanban board, agent-to-agent REST API, and mobile PWA. Single Python file
  <sub>★ 598 · Rust · script · pushed 2026-12-23 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://amux.io/install.sh | bash`</sub>
- **[PokeTokenBar](https://github.com/chattymin/PokeTokenBar)** — macOS menu bar app that reads local Claude Code, Codex &amp; Gemini CLI logs to show today's token usage and official 5h/weekly limits — and turns that usage into a collectible companion that hatches, evolves through its real line, and fills a Pokédex. KO/EN/JA UI, MIT
  <sub>★ 589 · Swift · MIT · brew · pushed 2026-12-17 · Win? · macOS</sub>
  <sub>`brew install --cask chattymin/tap/poke-token-bar`</sub>
- **[AndCode](https://github.com/yuga-hashimoto/and-code)** — Native Android app (Jetpack Compose) for running Claude Code, OpenCode, Codex, and Antigravity directly on-device inside an embedded Linux/PRoot runtime, or connecting to remote workspaces. Supports Git, SSH, MCP, voice assistant, and multi-session workflows
  <sub>★ 588 · Kotlin · MIT · source · pushed 2026-12-23 · WSL2? · Linux?</sub>
  <sub>`git clone https://github.com/yuga-hashimoto/and-code.git`</sub>
- **[TokenEater](https://github.com/AThevon/TokenEater)** — Native macOS menu bar app for monitoring Claude AI usage limits and watching coding sessions live
  <sub>★ 528 · Swift · MIT · brew · pushed 2026-12-21 · macOS</sub>
  <sub>`brew tap AThevon/tokeneater`</sub>
- **[usage](https://github.com/aqua5230/usage)** — macOS menu bar and Windows tray tracker for Claude Code, Codex, and Antigravity quota (5h / 7d), tokens, and cost. Claude Code and Codex read statusLine hook output and session JSONL locally — no LLM API calls. HTML reports, 9 visual themes, Homebrew install, 5-language i18n. AGPL-3.0
  <sub>★ 403 · Python · AGPL-3.0 · uv · pushed 2026-12-23 · WSL2 · macOS? · Linux</sub>
  <sub>`uvx usage-cli`</sub>
- **[The Claude Protocol](https://github.com/AvivK5498/The-Claude-Protocol)** — Enforcement layer wrapping Claude Code with 13 hooks -- blocks unsafe operations, enforces worktree isolation
  <sub>★ 348 · Python · MIT · npx · pushed 2026-02-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add AvivK5498/The-Claude-Protocol`</sub>
- **[MulmoTerminal](https://github.com/receptron/mulmoterminal)** — Browser terminal for running several Claude Code and Codex sessions at once. Grid of live PTYs colour-coded by state (working / needs input / done), cockpit roster with AI summaries and PR phase, tmux persistence, git worktree isolation with one-click PRs, per-session cost and context readouts, and Web Push to your phone. Local-only, MIT
  <sub>★ 298 · TypeScript · MIT · npm · pushed 2026-12-23 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install -g mulmoterminal`</sub>
- **[antiburn](https://github.com/antiburn/antiburn)** — Free, local desktop app that checks Claude Code sessions for common causes of token burn: sessions too deep, overpowered subagents, broken caching, and unused MCPs, skills, and tools. Also supports Codex, Cursor, Copilot, Pi, and more. Tauri + Rust, MIT
  <sub>★ 230 · Rust · MIT · psh · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://antiburn.com/install.ps1 | iex`</sub>
- **[Poirot](https://github.com/leonardocardoso/poirot)** — macOS app for browsing Claude Code sessions, viewing diffs, and re-running commands. Reads local transcripts, runs offline
  <sub>★ 217 · Swift · MIT · brew · pushed 2026-12-21 · Win? · macOS</sub>
  <sub>`brew tap leonardocardoso/poirot`</sub>
- **[Verre](https://github.com/EveningStudy/verre)** — Lightweight (~14 MB) native Rust + Tauri 2 desktop and web UI (verre serve) for Claude Code, Codex, and 20+ stdio ACP coding CLIs. Zero prompt/MCP injection (verifiable via raw JSON wire log per thread), /btw side questions, side-by-side linked child sessions (codex exec), LAN/Tailscale mobile approvals, and local offline voice input. MIT
  <sub>★ 216 · Rust · MIT · source · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/EveningStudy/verre.git`</sub>
- **[Tempest](https://github.com/tempestai-dev/tempest)** — Tauri-based ADE (Agentic Development Environment) that runs CLI coding agents (Claude Code and others) with 64% fewer tokens; embedded xterm.js terminal, token intelligence, isolated DB branches, and multi-agent session management. Apache-2.0
  <sub>★ 205 · TypeScript · Apache-2.0 · clone · pushed 2026-12-18 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/tempestai-dev/tempest`</sub>
- **[clideck](https://github.com/rustykuntz/clideck)** — WhatsApp-like dashboard for managing AI coding agents (Claude Code, Codex, Gemini CLI, OpenCode) in one browser window. Live status, session resume, autopilot routing between agents, mobile remote
  <sub>★ 161 · JavaScript · MIT · npm · pushed 2026-12-17 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install -g clideck@2`</sub>
- **[ccswarm](https://github.com/nwiizo/ccswarm)** — Rust-based multi-agent orchestration with specialized agent pools, Git worktree isolation, 93% token reduction
  <sub>★ 158 · Rust · MIT · cargo · pushed 2026-12-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`cargo install --path crates/ccswarm`</sub>
- **[Helicon](https://github.com/HarjjotSinghh/helicon)** — Free, MIT-licensed desktop and web client for Muse Code, Meta's terminal coding agent (unofficial, not affiliated with Meta)
  <sub>★ 124 · TypeScript · MIT · source · pushed 2026-12-22 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/HarjjotSinghh/helicon.git`</sub>
- **[Claw](https://github.com/jamesrochabrun/Claw)** — Native macOS app wrapping Claude Code SDK in Swift. Plan Mode, MCP Integration, Custom System Prompts
  <sub>★ 106 · Swift · MIT · source · pushed 2026-01-14 · macOS</sub>
  <sub>`git clone https://github.com/jamesrochabrun/Claw.git`</sub>
- **[OctoAlly](https://github.com/ai-genius-automations/octoally)** — AI coding session orchestration dashboard -- multi-agent hive-mind via RuFlo, Whisper voice dictation, tmux session persistence, built-in git source control, Electron desktop app
  <sub>★ 104 · TypeScript · npx · pushed 2026-12-23 · WSL2 · macOS · Linux</sub>
  <sub>`npx octoally@latest`</sub>
- **[ctop](https://github.com/aakashadesara/ctop)** — htop for AI coding agents. Monitor Claude Code and Codex CLI sessions with real-time CPU, memory, token usage, context window tracking, and cost estimates. Zero dependencies, pure Node.js
  <sub>★ 96 · JavaScript · MIT · npm · pushed 2026-09-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g ctop-claude`</sub>
- **[OneBrain Rooms](https://github.com/0xTaoZ/onebrain-rooms)** — Local-first macOS desktop workspace (Tauri + Rust) where Claude Code, Codex, and Gemini collaborate in one room, review each other's diffs, and share git-tracked Markdown memory (AGENTS.md convention). Runs on existing CLI subscriptions (no API keys) with per-agent read cursors cutting input tokens by 80.9% versus full-history rereading in a fixed 100-turn replay. Apache-2.0
  <sub>★ 95 · Rust · Apache-2.0 · brew · pushed 2026-12-14 · Win? · macOS</sub>
  <sub>`brew install --cask ./Casks/onebrain.rb`</sub>
- **[WhereMyTokens](https://github.com/jeongwookie/WhereMyTokens)** — Windows system tray app for monitoring Claude Code token usage in real time. Per-session token counts, costs, context window progress, rate limit bars (5h/1w), activity heatmaps, and model breakdowns. Registers as a Claude Code statusLine plugin for live data without polling. Windows only
  <sub>★ 92 · TypeScript · MIT · source · pushed 2026-12-04 · Win · macOS?</sub>
  <sub>`git clone https://github.com/jeongwookie/WhereMyTokens.git`</sub>
- **[Untether](https://github.com/littlebearapps/untether)** — Telegram bridge for Claude Code (and 5 other AI agents). Send tasks by voice or text, stream progress, approve changes with inline buttons from your phone
  <sub>★ 81 · Python · MIT · uv · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install untether # recommended`</sub>
- **[Sillage](https://github.com/MarlBurroW/sillage)** — Self-hosted, mobile-first web UI that drives the native Claude Code and Codex CLIs on your own machine. Sessions that outlive the client, full-text search over every conversation, an IDE panel (file explorer, editor, diffs, terminal), worktrees, a board the agents read through its own MCP server, and an installable PWA with push. Single Docker container. TypeScript, MIT
  <sub>★ 81 · TypeScript · MIT · script · pushed 2026-12-23 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/MarlBurroW/sillage/main/install.sh | bash`</sub>
- **[YYLO](https://github.com/yylo-dev/yylo)** — Orchestrator that runs CLI coding agents (Claude Code, Codex, Gemini CLI) on a Kanban board, each task in an isolated git worktree behind a gated merge queue. MIT, npm i -g @yylo/cli
  <sub>★ 69 · TypeScript · MIT · npm · pushed 2026-12-18 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install --global '@yylo/cli@latest'`</sub>
- **[Watchfire](https://github.com/watchfire-io/watchfire)** — Orchestration platform for AI coding agents (starting with Claude Code). Manages project context, breaks work into tasks, runs agents with full codebase awareness. Git worktree isolation, sandboxed execution, multiple agent modes (chat, task, autonomous). Go daemon + CLI/TUI + Electron GUI
  <sub>★ 62 · Go · Apache-2.0 · psh · pushed 2026-12-07 · Win · WSL2? · macOS · Linux?</sub>
  <sub>`irm https://raw.githubusercontent.com/watchfire-io/watchfire/main/scripts/install.ps1 | iex`</sub>
- **[Clave](https://github.com/antasphere/clave)** — Native macOS app for running multiple coding-agent CLIs (Claude Code, Gemini CLI, Codex) in parallel. Split/grid layouts, per-project session groups, a built-in git panel with one-click AI commits, and local or remote (SSH/SFTP) file editing. Fully local, MIT
  <sub>★ 55 · TypeScript · MIT · npx · pushed 2026-12-21 · macOS</sub>
  <sub>`npx plugins add antasphere/clave`</sub>
- **[CC Harness](https://github.com/lookfree/cc-harness)** — Electron desktop workbench for Claude Code -- live subagent topology from session files, token cost breakdown by source with drill-down to the exact message, hook sandbox, configuration audit
  <sub>★ 55 · TypeScript · MIT · clone · pushed 2026-08-06 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/lookfree/cc-harness.git`</sub>
- **[Asynkor](https://github.com/asynkor/asynkor)** — Coordination layer for AI agent teams — file leasing, shared memory, cross-machine sync. One MCP server for Claude Code, Cursor, Windsurf, JetBrains. Open source client, hosted infrastructure
  <sub>★ 52 · Go · Apache-2.0 · npx · pushed 2026-05-03 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @asynkor/mcp login`</sub>
- **[CCT (claude-codex-taskbar)](https://github.com/chiarorosa/claude-codex-taskbar)** — Windows 10/11 taskbar widget showing Claude Code and Codex 5-hour and weekly usage limits next to CPU, RAM, GPU and disk activity. Native Rust (Win32 + Direct2D), single exe under 1 MB
  <sub>★ 52 · Rust · source · pushed 2026-12-01 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/chiarorosa/claude-codex-taskbar.git`</sub>
- **[AI Memory Reader](https://github.com/nvwalj/ai-memory-reader)** — Native macOS &amp; iOS app for browsing and editing AI agent memory files. Auto-detects directories for Claude Code (~/.claude), OpenClaw, Codex, Cursor, Gemini, Continue, Aider, and GitHub Copilot. SwiftUI + MarkdownUI rendering, sidebar tree, in-page find (⌘F), edit mode with auto-save (⌘E), URL scheme + CLI (aimr) for agent integration. GPL-3.0
  <sub>★ 51 · Swift · clone · pushed 2026-08-26 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/nvwalj/ai-memory-reader.git`</sub>
- **[claude-threads](https://github.com/anneschuth/claude-threads)** — Slack and Mattermost bot that streams Claude Code sessions into threads. Teammates reply to steer, approve tool use with emoji reactions, one session per thread with resume after restart
  <sub>★ 49 · TypeScript · Apache-2.0 · npm · pushed 2026-12-23 · Win · WSL2 · macOS · Linux</sub>
  <sub>`npm install -g claude-threads # with npm`</sub>
- **[Belay](https://github.com/PerfectoWeb/Belay)** — Menu bar app that keeps the Mac awake while Claude Code and other agents run, then lets it sleep when they finish. Auto-detects Claude Code, Codex, Copilot CLI, Cline. Source-available, no telemetry
  <sub>★ 42 · Swift · brew · pushed 2026-12-23 · macOS</sub>
  <sub>`brew install --cask perfectoweb/tap/belay`</sub>
- **[aimux](https://github.com/Digital-Threads/aimux)** — Local orchestrator for multiple Claude Code subscriptions. Shared agents/skills/commands with isolated auth, plus cross-profile session resume so a different subscription can continue the same conversation when you hit a rate limit
  <sub>★ 41 · TypeScript · MIT · npm · pushed 2026-12-07 · WSL2 · macOS · Linux</sub>
  <sub>`npm install -g @digital-threads/aimux`</sub>
- **[Superagent](https://github.com/pungme/superagent-desktop)** — Open-source macOS desktop app giving Claude Code and Codex a real browser to navigate and drive, an iOS Simulator to install and screenshot apps in, and a phone companion app + relay for remote monitoring. Electron + SwiftUI, MIT
  <sub>★ 41 · TypeScript · MIT · source · pushed 2026-12-23 · macOS</sub>
  <sub>`git clone https://github.com/pungme/superagent-desktop.git`</sub>
- **[KittyClaw](https://github.com/Ekioo/KittyClaw)** — Self-hosted kanban board where Claude Code agents are team members — per-agent roles (SKILL.md), persistent memory per agent, declarative automation engine, scheduled tickets, per-ticket token cost tracking. .NET/Blazor, MIT
  <sub>★ 35 · C# · AGPL-3.0 · source · pushed 2026-12-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/Ekioo/KittyClaw.git`</sub>
- **[Agent Tree](https://github.com/MikeGT4/agent-tree)** — Terminal side pane for Claude Code that shows your sub-agents as a live tree across all open terminals, with tokens and cost per agent. Stop or redirect running agents, switch model and effort, and hand simple tasks to a local model (Ollama, LM Studio)
  <sub>★ 34 · TypeScript · MIT · source · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/MikeGT4/agent-tree.git`</sub>
- **[NestMux](https://github.com/GeronimoDiClemente/raven-nest)** — Cross-platform (Windows/macOS/Linux) multi-agent workspace. Runs Claude Code, Codex, Gemini, Copilot and OpenCode in one resizable pane grid, each with an isolated HOME and account. Git worktrees, diff viewer, MCP management, live terminal sharing and team presence
  <sub>★ 33 · TypeScript · source · pushed 2026-12-03 · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/GeronimoDiClemente/raven-nest.git`</sub>
- **[Muster](https://github.com/josefchen/muster)** — Native Mac menu bar app for Claude Code, Codex and Cursor sessions. Inspect and answer supported Claude Code/Codex prompts without switching apps, or switch sessions from the keyboard. Free, MIT licensed, no app analytics
  <sub>★ 30 · Swift · MIT · brew · pushed 2026-10-21 · macOS</sub>
  <sub>`brew install --cask josefchen/tap/muster`</sub>
- **[Moku](https://github.com/wilsen0/moku)** — Cross-platform mobile &amp; desktop SSH workspace built for the Vibe Coding era. Auto-resumes 12+ AI coding CLIs (Claude Code, Codex, OpenCode), Rust terminal core, Mosh roaming, Tailcat WireGuard, and Dynamic Island agent status
  <sub>★ 30 · HTML · source · pushed 2026-10-23 · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/wilsen0/moku.git`</sub>
- **[octomux](https://github.com/ShreyPaharia/octomux)** — Local dashboard for running parallel Claude Code and Cursor agents, each in its own git worktree. Unified permission inbox, live monitor grid, in-app diff review, and human-gated PR review. Local-first, MIT
  <sub>★ 27 · TypeScript · MIT · npm · pushed 2026-09-18 · macOS</sub>
  <sub>`npm install -g octomux`</sub>
- **[ClaudeCode Launchpad CLI](https://github.com/noambrand/Launchpad-CLI)** — Windows &amp; macOS 2-minute installer for Claude Code — auto-installs Node.js, Git &amp; Claude Code; two-line live status bar (model, context %, usage limits with reset timers); desktop shortcut with folder picker; right-click "Open with ClaudeCode Launchpad CLI" on any Windows folder; optional light-blue theme; Claude flags support
  <sub>★ 26 · JavaScript · source · pushed 2026-12-22 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/noambrand/kivun-terminal.git`</sub>
- **[Claudescope](https://github.com/vladar107/claudescope)** — Local, read-only viewer for AI coding-agent transcripts. Full-text search, session reader with diffs, token/cost analytics and an MCP server, across Claude Code, Codex, opencode, Copilot CLI, Junie, pi, Antigravity and Grok CLI
  <sub>★ 26 · TypeScript · MIT · npm · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @vladar107/claudescope`</sub>
- **[RemoDeck](https://github.com/guuguo/remodeck)** — MIT-licensed self-hosted desktop &amp; mobile remote console (formerly Agent Control) for Claude Code, Codex (multi-account quotas), Antigravity, Grok, and Qoder. Strictly read-only indexing, 5s QR mobile pairing (Cloudflare/Tailscale/Docker relay), hands-free voice approvals, and 3D Dream Factory visualizer. macOS/Windows/Linux
  <sub>★ 26 · JavaScript · MIT · script · pushed 2026-12-18 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/guuguo/remodeck/main/install.sh | bash`</sub>
- **[Oh My Claudian](https://github.com/lee259/oh-my-claudian)** — Obsidian community plugin for running Claude Code, Codex, Cursor Agent, OpenCode, Pi, and other local coding agents inside your vault. Supports @ note mentions, inline word-level edit diffs, collapsible tool activity, provider readiness checks, and vault-aware backlink/frontmatter actions. MIT
  <sub>★ 23 · TypeScript · MIT · source · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/lee259/oh-my-claudian.git`</sub>
- **[Tintpad](https://github.com/sorkila/tintpad)** — Native macOS menu-bar launcher for coding agents -- global hotkey opens a palette, fuzzy-find a git repo (frecency-ranked), pick agent (Claude Code, Codex, Gemini CLI) and run mode, and your own terminal opens at that repo with the agent running. Swift/SwiftUI, MIT, local-only
  <sub>★ 20 · Swift · MIT · brew · pushed 2026-12-16 · macOS</sub>
  <sub>`brew install --cask sorkila/tap/tintpad`</sub>
- **[telegram-ai-bridge](https://github.com/AliceLJY/telegram-ai-bridge)** — Run N parallel Claude Code sessions from your phone via Telegram. War Room mode, per-bot personas, A2A multi-agent collaboration, tool approval from phone. Supports Claude Code, Codex, and Gemini backends
  <sub>★ 19 · JavaScript · MIT · clone · pushed 2026-12-21 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/AliceLJY/telegram-ai-bridge.git`</sub>
- **[Olympus Coder](https://github.com/martianacademy/olympus-coder)** — Open-source (Apache-2.0) desktop workbench and zero-Electron headless VPS server for Claude Code, Codex, Antigravity, and 18+ ACP coding agents. Shared project memory, multi-agent sub-session orchestration, Git worktree chats, per-hunk diff review, 1-click fresh context carryover, embedded terminals, and phone/browser access over local LAN (HTTP) or an E2E-encrypted relay
  <sub>★ 19 · TypeScript · Apache-2.0 · brew · pushed 2026-12-21 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`brew install --cask martianacademy/tap/olympus-coder`</sub>
- **[Anima](https://github.com/btangonan/anima)** — Native macOS companion for Claude Code. Per-project ASCII familiars, nim token economy, cross-session watcher daemon. Tauri v2 + Rust, 4MB binary
  <sub>★ 18 · JavaScript · MIT · clone · pushed 2026-06-16 · macOS</sub>
  <sub>`git clone https://github.com/btangonan/anima`</sub>
- **[Gold VM Manager](https://github.com/wbw20000/gold-vm-manager)** — Free open-source macOS GUI for Apple Silicon VMs (Tart): isolated VM sandboxes for Claude Code, Codex and other coding agents, one-click templates, instant rebuilds, multi-agent task dispatch
  <sub>★ 18 · Python · script · pushed 2026-12-23 · macOS</sub>
  <sub>`curl -fsSL https://goldvmmanager.com/install-mailbox.sh | bash -s -- --license ~/Downloads`</sub>
- **[KinetAios](https://github.com/phinn/KinetAios)** — Local-first Electron dashboard (GPL-3.0, Windows/macOS) managing Claude Code and Codex as separate desktop conversations -- each conversation resumes its own CLI session, per-session model switching, MCP client &amp; server, skills, SQLite (FTS5) history search; also ships a built-in ReAct engine for direct provider access
  <sub>★ 18 · TypeScript · GPL-3.0 · clone · pushed 2026-12-18 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/phinn/KinetAios.git`</sub>
- **[Claude Pet](https://github.com/nikhilagrima/claude-pet)** — Cross-platform desktop mascot for Claude Code. Reacts to hook events, keeps local graph memory per project injected on SessionStart, promotes patterns into SKILL.md, watches GitHub activity. Python + PySide6, MIT
  <sub>★ 15 · Python · MIT · pip · pushed 2026-07-27 · Win · WSL2? · macOS · Linux</sub>
  <sub>`pip install --upgrade git+https://github.com/nikhilagrima/claude-pet.git`</sub>
- **[Cowork MCP](https://github.com/slashman413/cowork)** — Self-hosted, local-first multi-agent task queue, web dashboard, and Streamable HTTP MCP hub (/mcp) for Claude Code, Codex, Gemini CLI, and Hermes with async task-ID resumption (get_task), rate-limit fallback chains, and isolated git worktrees (v1.0.5, MIT)
  <sub>★ 12 · TypeScript · MIT · docker · pushed 2026-12-23 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`docker run -d --name cowork -p 6868:6868 -e COWORK_API_KEY=change-me -v cowork-data:/data ghcr.io/slashman413/cowork:2.0`</sub>
- **[AICraft](https://github.com/easlie114514/AICraft)** — Desktop AI capability launcher for Windows with Anthropic SDK/Claude API compatibility. Manage LLM Skills, MCP tools, and memory like Minecraft mods. One-click DeepSeek setup, built-in MCP servers, portable exe. MIT
  <sub>★ 12 · Python · Apache-2.0 · source · pushed 2026-08-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Easlie114514/AICraft.git`</sub>
- **[ToutKit](https://github.com/NextProb/nextprob)** — Desktop notebook for AI CLIs (Claude Code, Codex, Gemini). Pairs a sidebar of notes with a built-in terminal and an in-app webview that renders whatever the AI writes — each note is a self-contained folder with its own SQLite, key/value store, attached files, and scripts, so a note can grow from a static page into a sortable table, dashboard, or research tool. Local-first, AGPL-3.0
  <sub>★ 11 · JavaScript · AGPL-3.0 · clone · pushed 2026-10-24 · Win? · macOS</sub>
  <sub>`git clone https://github.com/nextprob/nextprob.git`</sub>
- **[Hearwire](https://github.com/writtenonwater99/hearwire-public)** — Free, local CPU voice layer for Claude Code, Codex, and T3 Code with driverless background audio muffling
  <sub>★ 11 · Python · source · pushed 2026-12-16 · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/writtenonwater99/hearwire-public.git`</sub>
- **[tokburn](https://github.com/lsvishaal/tokburn)** — Local analytics dashboard for Claude Code -- calculates API-equivalent costs, detects waste patterns (repeated reads, floundering, cost outliers), serves web UI + REST API. Zero network calls, zero accounts, zero telemetry. uvx tokburn serve
  <sub>★ 10 · Python · MIT · uv · pushed 2026-09-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx tokburn serve`</sub>
- **[Agent Guild](https://github.com/oddessentials/agent-guild)** — Your coding agents, at work on every screen and in a living world. Runs Claude Code, Codex CLI, Antigravity CLI, Grok Build, Docker Agent and your shells on your own computer, and opens them on every screen you own. Agent Guild: The Yard turns every session into a character you can watch, follow and open. Free, AGPL-3.0. Website
  <sub>★ 10 · JavaScript · AGPL-3.0 · npm · pushed 2026-12-19 · WSL2 · macOS · Linux</sub>
  <sub>`npm install -g @oddessentials/agent-guild`</sub>
- **[cctally](https://github.com/omrikais/cctally)** — Track Claude Code subscription usage as a weekly $-per-1% trend. Local web dashboard, terminal UI, forecasts, threshold alerts. Apache-2.0, zero telemetry
  <sub>★ 9 · Python · Apache-2.0 · npm · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g cctally`</sub>
- **[c9s](https://github.com/StefanoGuerrini/c9s)** — Terminal dashboard for Claude Code sessions, inspired by k9s. Shows every session across every project in one view, opens each one in its own tmux window, and surfaces live status (processing / waiting / done) from Claude Code hooks. Single Go binary plus tmux, no daemon, reads ~/.claude/ directly. macOS + Linux, MIT. Homebrew: brew install stefanoguerrini/tap/c9s
  <sub>★ 9 · Go · MIT · go · pushed 2026-08-07 · WSL2 · macOS · Linux</sub>
  <sub>`go install github.com/stefanoguerrini/c9s@latest`</sub>
- **[AI Usage Menu](https://github.com/navbuildz/ai-usage-menu)** — Native macOS menu bar app for Claude Code and Codex plan limits (5h session, weekly, per-model). Reads the numbers from /usage and local Codex session logs, with no cookie, token or API key, plus a pace line and Dock gauge. MIT
  <sub>★ 7 · Swift · MIT · clone · pushed 2026-12-23 · Win? · macOS</sub>
  <sub>`git clone https://github.com/navbuildz/ai-usage-menu.git`</sub>
- **[Wudland](https://github.com/joexk1/wudland)** — iPhone pixel-art village showing Claude Code, Codex, and opencode sessions as villagers: working, waiting for input, or done. End-to-end encrypted via ntfy; MIT plugins, GPL-3.0 app. iOS app in App Store review
  <sub>★ 7 · JavaScript · GPL-3.0 · npm · pushed 2026-11-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g github:joexk1/wudland-plugins`</sub>
- **[KANBAII](https://github.com/martinmsaavedra/kanbaii)** — AI-native kanban board for Claude Code — plan visually, track progress, let AI execute. Sequential engine (Ralph), parallel multi-agent (Teams), cost tracking, real-time dashboard. npx kanbaii start
  <sub>★ 6 · TypeScript · MIT · npm · pushed 2026-03-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g kanbaii`</sub>
- **[iris](https://github.com/itzenata/iris-tui)** — Live terminal supervisor (TUI) for every active Claude Code session -- per-session status, model, tokens, estimated cost with an aggregate counter, live activity feed, tool-usage histogram, and one-pane approve/deny of pending tool calls via a PreToolUse hook. Rust, MIT
  <sub>★ 6 · Rust · MIT · cargo · pushed 2026-07-08 · Win? · WSL2? · macOS · Linux</sub>
  <sub>`cargo install iris-tui # installs the `iris` binary in ~/.cargo/bin`</sub>
- **[Lookout](https://github.com/nimrod-teich/lookout)** — VS Code side-bar board of every Claude Code, Codex, and Copilot session (panel, VS Code Chat, or terminal) -- what each one needs you for, one-key jump to its tab or terminal, search across all conversations, per-agent usage limits in the status bar. Reads only what the agents write on disk; no hooks, credentials, or network. MIT
  <sub>★ 6 · TypeScript · MIT · clone · pushed 2026-12-22 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/nimrod-teich/lookout.git`</sub>
- **[CC View](https://github.com/Ethanzyc/cc-view)** — macOS menubar app that aggregates all Claude Code sessions across terminals — status overview, command palette (⌥Space), token stats, precise terminal tab focus, system notifications. Tauri 2 + Vue 3
  <sub>★ 6 · Rust · MIT · source · pushed 2026-08-27 · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/Ethanzyc/cc-view.git`</sub>
- **[Orchez](https://github.com/TanbirRamim/orchez)** — Local web app and CLI that plans a small team of Claude Code agents for a job, gives each an editable job card and its own git worktree, and runs them on a shared board where a reviewer runs the work in Claude Code's sandbox. A run finishes as tested, partly tested or not tested. Also runs Codex and API-key providers (experimental). npx orchez serve, MIT
  <sub>★ 6 · TypeScript · MIT · npm · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g orchez`</sub>
- **[cc-token-status](https://github.com/jayson-jia-dev/cc-token)** — macOS menu bar dashboard for Claude Code. Shows live plan limits (5h/7d), costs, tokens, trends, model breakdown, user level system, and multi-machine iCloud sync. 5 languages, dark/light mode. Single Python file, auto-updates
  <sub>★ 5 · Python · MIT · script · pushed 2026-12-10 · WSL2 · macOS · Linux</sub>
  <sub>`curl -q -fsS https://raw.githubusercontent.com/jayson-jia-dev/cc-token/main/install.sh | bash`</sub>
- **[claude-workspace-snapshot](https://github.com/REMvisual/terminal-workspace-snapshot)** — Snapshot and restore live Claude Code sessions as named, color-coded Windows Terminal tabs. Detects running sessions via process inspection and .jsonl file activity. Windows only
  <sub>★ 4 · PowerShell · MIT · psh · pushed 2026-10-02 · Win · WSL2</sub>
  <sub>`irm https://raw.githubusercontent.com/REMvisual/terminal-workspace-snapshot/master/install.ps1 | iex`</sub>
- **[docker-claude-code](https://github.com/gw0/docker-claude-code)** — Run Claude Code in an isolated Docker container with multi-profile support, security hardening, best-practice defaults, a set of pre-installed plugin/skill bundles and remote dev support. Drop-in replacement for claude — a simple shell alias is all it takes
  <sub>★ 4 · Dockerfile · docker · pushed 2026-12-23 · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`docker run -it --rm \`</sub>
- **[skill-builder](https://github.com/Scottpedia0/skill-builder)** — Analyzes your activity (shell history, git, browser, Claude threads) and generates working skills via LLM. 15 built-in skills + unlimited AI-generated. React UI with MCP server builder
  <sub>★ 3 · JavaScript · clone · pushed 2026-06-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Scottpedia0/skill-builder.git`</sub>
- **[Yetda](https://github.com/woonmayer/yetda)** — Native macOS menu bar app: tap ⌘ twice, select a region, and the screenshot is pasted into Claude Code (terminal or desktop app). Masks API keys and passwords on-device first; ships a /shots skill to feed several captures at once
  <sub>★ 3 · Swift · MIT · npx · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add woonmayer/yetda # any agent, via vercel-labs/skills`</sub>
- **[Orchia](https://github.com/MPoulhazan/orchia)** — Local web dashboard for running several Claude Code sessions at once, grouped by project. Shows which sessions are working, waiting on you or done, answers permission requests from the grid, splits a plan into lots queued one after another, and runs a session in its own git worktree to merge later. npx orchia. MIT, binds to 127.0.0.1, no telemetry
  <sub>★ 3 · TypeScript · MIT · npx · pushed 2026-12-02 · WSL2 · macOS · Linux</sub>
  <sub>`npx orchia`</sub>
- **[Claudette](https://github.com/Olorin-ai-git/claudette)** — Native iOS/Android/Apple TV mobile control plane for local CLI coding-agent sessions over SSH — real PTY plus context/cost gauge, agent tree, voice, and Take the Wheel handoff. Companion CLI npx claudette setup; site claudettemobile.com. App BUSL-1.1 (disclosure); CLI MIT
  <sub>★ 3 · Swift · MIT · npx · pushed 2026-10-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx claudette setup # recommended first run`</sub>
- **[ClaudeVoice](https://github.com/sunlinhua-dotcom/claudevoice)** — Global voice + phone-push notifications for Claude Code. Hooks (Stop/Notification/SubagentStop) announce which session finished or needs input, across every project. macOS-first, free (Edge TTS, no API key), zero-dependency Node, MIT
  <sub>★ 3 · JavaScript · MIT · script · pushed 2026-10-07 · macOS</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/sunlinhua-dotcom/claudevoice/main/install.sh | bash`</sub>
- **[Abacat](https://github.com/koven2049/abacat)** — Local-first token usage and cost tracking dashboard for Claude Code and Codex. Multi-device ledger, cache hit-rate analytics, MCP retry and output-size inspection, and mobile widgets. No telemetry, MIT
  <sub>★ 3 · JavaScript · MIT · clone · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/koven2049/abacat.git`</sub>
- **[aby-claude-watcher](https://github.com/aby-agency/aby-claude-watcher)** — Real-time macOS dashboard for Claude Code sessions. Five color-coded states (thinking, running, waiting, error, completed), per-session notifications, one-click focus terminal across iTerm2/Terminal/Warp/VSCode/Cursor/Ghostty/kitty/WezTerm/Hyper. Bilingual FR/EN, menu-bar tray, MIT licensed. Apple Silicon + Intel builds
  <sub>★ 2 · JavaScript · MIT · clone · pushed 2026-11-20 · macOS</sub>
  <sub>`git clone https://github.com/aby-agency/aby-claude-watcher.git`</sub>
- **[Dario Paint](https://github.com/Claude-Mem/dario-paint)** — Local web editor for Claude Code skills. Opens a SKILL.md as a notebook page; paint over a section and Claude rewrites it as a plain brief or as the principle behind it, with stamps to erase, promote and demote. Edits copies, never the installed skill. Bun, MIT
  <sub>★ 2 · TypeScript · MIT · clone · pushed 2026-10-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Claude-Mem/dario-paint`</sub>
- **[claude-speed](https://github.com/JuDaXia/claude-speed)** — macOS menu bar app + cross-platform statusline showing Claude Code's true generation speed (tok/s) and first-token latency as separate numbers, via Theil-Sen regression over local session transcripts. Live waiting counter for pending requests, API error surfacing, prompt-cache hit rate, per-model fitting. Zero dependencies, no network access, MIT
  <sub>★ 2 · Python · MIT · clone · pushed 2026-08-09 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/JuDaXia/claude-speed`</sub>
- **[tring](https://github.com/matogen/tring.chat)** — Browser-based terminal deck for agentic work. Runs up to 16 Claude Code or shell sessions per project, keeps one in focus with the rest as live thumbnails, and turns a tile green when a session finishes and is waiting for input. Local Node daemon owns the PTYs, so reloads lose nothing. npm i -g tring-chat
  <sub>★ 2 · TypeScript · MIT · npm · pushed 2026-12-16 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`npm i -g tring-chat`</sub>
- **[CubeLife](https://github.com/Ivy-Innovation/cubelife)** — Give AI agents a persistent pixel-art character. MCP server (4 tools), Node/Python SDK, CLI. Characters live in rooms with emotions and creature companions. Desktop overlay, web embed, terminal renderer. npx cubelife setup claude-code
  <sub>★ 2 · TypeScript · MIT · npm · pushed 2026-06-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g cubelife`</sub>
- **[agent-monitor](https://github.com/danielfnfaria/agent-manager)** — Lightweight, strictly read-only Rust TUI for watching live Claude Code, Antigravity CLI, and OpenCode sessions and sub-agent trees. Auto-detects active sessions (--auto), renders model-colored agent hierarchies with animated pixel-art mascots (Kitty/iTerm2 HD graphics + half-block fallback), compact boxes-only HUD or full event-log view, ~0.2% CPU overhead. Prebuilt macOS/Linux binaries, MIT
  <sub>★ 2 · Rust · MIT · cargo · pushed 2026-12-16 · WSL2 · macOS · Linux</sub>
  <sub>`cargo install --git https://github.com/danielfnfaria/agent-manager --locked`</sub>
- **[Notchi Pet Farm](https://github.com/EstebanRicom/notchi)** — macOS notch app that gives each Claude Code session its own pixel pet. Pets wander, grow with context, show subagents as minis and can be picked up; the farm pops out into a lockable, see-through floating window. Swift, GPL-3.0
  <sub>★ 2 · Swift · GPL-3.0 · source · pushed 2026-12-06 · Win? · macOS</sub>
  <sub>`git clone https://github.com/EstebanRicom/notchi.git`</sub>
- **[Claude Usage Taskbar](https://github.com/leotrvs/claude-usage-taskbar)** — Windows tray widget for Claude Code plan limits (5h/1w). Live percentages in the taskbar, refreshed every 2 minutes from the official /usage command, with a pace forecast of whether they will last until the reset. 12-hour usage chart, alerts at 80% and 90%, limit renewal notices, three icon styles, light/dark/auto themes and a mascot that reacts to your sessions. Never reads your login or token. S
  <sub>★ 2 · C# · MIT · clone · pushed 2026-11-08 · Win</sub>
  <sub>`git clone https://github.com/leotrvs/claude-usage-taskbar.git`</sub>
- **[areco](https://github.com/bb4407777/areco)** — Remote cockpit for CLI coding agents -- drive Claude Code, Codex, Reasonix and other terminal AI agents from your browser or phone. Server-side pty sessions that survive lock/sleep and device switching, chat transcript view reading agent session files, multi-agent project rooms with @mention. TypeScript/Vue, npm, Apache-2.0
  <sub>★ 2 · TypeScript · Apache-2.0 · npm · pushed 2026-12-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g areco`</sub>
- **[Claude Session Visualizer](https://github.com/anaypaul/claude-session-visualizer)** — Live visualization dashboard for Claude Code sessions with execution trees, token cost tracking, thinking trace exploration, and error debugging
  <sub>★ 1 · TypeScript · MIT · clone · pushed 2026-03-31 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/anaypaul/claude-session-visualizer.git`</sub>
- **[ThreadTote](https://github.com/lee259/ThreadTote)** — Cross-platform desktop app + CLI/TUI (Rust + Tauri v2) for auto-sync with optional per-file age encryption and offline bundle migration of Claude Code and Codex sessions, Git workspaces, skills, memories, and configs across machines via your own Git repo, iCloud, or NAS — zero third-party cloud, preserves session IDs for direct resume. MIT
  <sub>★ 1 · Rust · MIT · psh · pushed 2026-12-16 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/lee259/ThreadTote/main/scripts/install.ps1 | iex`</sub>
- **[claude-session-search](https://github.com/aleducode/cc-search)** — Local full-text search for session history. Indexes prompts, responses, thinking, and tool output into SQLite FTS5; BM25 ranking, resume-from-search, zero dependencies, fully offline. uvx claude-session-search
  <sub>★ 1 · Python · MIT · uv · pushed 2026-12-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx claude-session-search`</sub>
- **[Rota](https://github.com/wiltodelta/rota)** — Native macOS menu bar scheduler and session inbox for Claude Code, Codex, Grok Build, Antigravity, and shell commands. Supports interactive Claude Code sessions with computer use, Claude Desktop schedule import, mid-run steering, question cards, and a local rota mcp server. Swift + AppKit/SwiftUI, macOS 15+ (Apple silicon), Apache-2.0
  <sub>★ 1 · Rust · Apache-2.0 · brew · pushed 2026-12-21 · Win? · macOS</sub>
  <sub>`brew install --cask wiltodelta/tap/rota`</sub>
- **[claude-code-notifier](https://github.com/saiso/claude-code-notifier)** — Native macOS notifier for Claude Code. Swift + UserNotifications, custom Heroicons-derived icon (SF Symbols–free), click-through to your IDE (VS Code, Cursor, Windsurf, JetBrains, iTerm2, Terminal) via bundle ID swap, per-event sound labels, hardened inputs (allowlists, length caps, control-character stripping). Universal binary (arm64 + x86_64), macOS 12+, MIT
  <sub>Swift · MIT · brew · pushed 2026-11-25 · WSL2 · macOS · Linux</sub>
  <sub>`brew install saiso/tap/claude-code-notifier`</sub>
- **[CooCoo](https://github.com/zzunaid/coo-coo)** — Native macOS menu bar companion for Claude Code -- 6 animated characters, floating widget, sound + notification alerts via Claude Code's hook system (not PTY parsing). Core alerting is local-only; anonymous Firebase Analytics events also sent. Swift/SwiftUI, MIT
  <sub>Swift · MIT · clone · pushed 2026-08-09 · macOS</sub>
  <sub>`git clone https://github.com/zzunaid/coo-coo.git`</sub>
- **[SlimePulse](https://github.com/waterdolphinkiller/slimepulse)** — Lightweight (&lt;10 MB) Tauri 2 + WebGL2 3D desktop pet and companion for Claude Code, Codex CLI, OpenCode, Gemini CLI, and Cursor. One-click ~/.claude/settings.json hook installer, passive ~/.claude/projects/*.jsonl token/spend watcher, dangerous-command NEED_APPROVAL alert (rm -rf, git push --force, DROP TABLE), multi-session mitosis, auto-stealth melt on Zoom/OBS screen shares, and zero-dependency
  <sub>JavaScript · MIT · npx · pushed 2026-12-19 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx github:waterdolphinkiller/slimepulse audit`</sub>
- **[voicehook-agent](https://github.com/voicehook-ai/voicehook-agent)** — Zero-install CLI that lets Claude Code, Codex, or opencode join a voice call (WebRTC by default, HTTPS bridge as fallback when a proxy is set or WebRTC fails). Talk to running sessions and get spoken status instead of reading terminal output
  <sub>Python · MIT · uv · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx voicehook-agent join 'https://voicehook.ai/r/<slug>?invite=<code>' --name <your-own-name> --model <your-model-name>`</sub>
- **[Coding Lights](https://github.com/xiaoxiao-builds/coding-lights)** — Local macOS desktop traffic light for concurrent AI coding agents (Claude Code, Codex, Grok Build, Antigravity, OpenCode). Green while working, yellow with verified read receipts and approval persistence (HTTP 409 stale-receipt guard), honest red on monitoring degradation, zero-content privacy, bilingual EN/ZH UI, and interactive browser demo. Tauri + Rust, Apache-2.0
  <sub>TypeScript · Apache-2.0 · source · pushed 2026-12-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/xiaoxiao-builds/coding-lights.git`</sub>
- **[SiteGoose Terminal](https://github.com/StevieC87/sitegoose-terminal)** — Native Linux terminal (GTK + VTE) whose tabs show when Claude Code, Codex or any CLI agent is working or done, and when Claude Code needs you. Pop-up alerts, grid view, session branching. MIT
  <sub>Python · MIT · clone · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/StevieC87/sitegoose-terminal.git`</sub>
- **[Roodof](https://github.com/roodof/roodof)** — Windows desktop app that reads local Claude Code and Codex logs and shows tokens by day, project and model, plus 5-hour and weekly quota pace. Free, MIT, no account, no model calls
  <sub>Python · MIT · source · pushed 2026-12-23 · Win · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/roodof/roodof.git`</sub>
- **[Trail](https://github.com/MikeChenWM/trail)** — Shared work ledger for Claude Code, Codex, Cursor, Gemini CLI, and OpenCode. Launches no agents: agents record tasks, results, and SKILL.md workflows via the trail CLI and pause at human approval stages; decisions are recorded verbatim from chat, CLI, web, or macOS app. Self-hosted Docker/SQLite, local-only Mac app, or hosted cloud. CLI/core MIT, server/apps FSL-1.1-ALv2
  <sub>TypeScript · script · pushed 2026-12-22 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://ontrail.si/install | sh`</sub>
- **[Claude Sessions Tray](https://github.com/corentin-core/claude-sessions-tray)** — GNOME/Linux tray listing all Claude Code sessions across every folder, with a per-session status dot (working, ready, idle, stuck). Full-text history search, per-day token usage by model and folder, desktop notifications; a companion GNOME Shell extension raises the right VSCode window under Wayland. MIT
  <sub>Python · MIT · source · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/corentin-core/claude-sessions-tray.git`</sub>
- **[presence-for-claude](https://github.com/goncalooliveira03/presence-for-claude)** — Discord Rich Presence for Claude Code on Windows. Shows the session's repo, branch, current activity and model. Async hooks, background daemon, zero dependencies. MIT
  <sub>JavaScript · MIT · clone · pushed 2026-09-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/goncalooliveira03/presence-for-claude.git`</sub>
- **[Sum-Usage-Claude](https://github.com/ArcticFox2029/Sum-Usage-Claude)** — Offline dashboard for what your Claude Code usage would have cost at API list prices, against what you actually paid. Reads the transcripts Claude Code already writes — no install, no package, no server: the build inlines the data so index.html opens straight from file://. Real billing cycles rather than calendar months, so the multiple is against the invoice you were sent. Deduplicates by request
  <sub>HTML · MIT · source · pushed 2026-09-02 · macOS?</sub>
  <sub>`git clone https://github.com/ArcticFox2029/Sum-Usage-Claude.git`</sub>
- **[quota-dashboard-mcp](https://github.com/ryan-knowone/quota-dashboard-mcp)** — MCP server + local web dashboard for real-time Claude Code Max, Kimi, and Z.ai subscription quota. Provider tokens are read from environment variables only and never persisted or transmitted anywhere except the provider APIs. Zero telemetry. Install: npx -y quota-dashboard-mcp@latest
  <sub>TypeScript · MIT · npx · pushed 2026-07-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y ryan-knowone/quota-dashboard-mcp`</sub>
- **[ctrl](https://ctrl.bulletproof.sh)** — Pixel-art office that visualizes AI coding agents (Claude Code, Codex, Gemini) working in real time. Standalone web app + daemon, relay sharing for remote access, multi-agent support
  <sub>website</sub>
  <sub>`https://ctrl.bulletproof.sh`</sub>
- **[Onepilot](https://onepilotapp.com)** — iOS app for running Claude Code, Codex, and other coding agents on remote servers via SSH from your phone. Full terminal emulator with SwiftTerm, agent session management, mobile access to dev machines
  <sub>website</sub>
  <sub>`https://onepilotapp.com`</sub>
- **[Valo](https://getvalo.dev)** — Desktop workspace for Claude Code, Codex, Gemini, Cursor and GLM on Windows/macOS/Linux. Encrypted vault the agent uses without seeing keys, per-tool permissions and Guards, cross-chat orchestration, ValoLink across machines, phone access via Telegram. Closed source, free plan
  <sub>website</sub>
  <sub>`https://getvalo.dev`</sub>
- **[Tokens 4 Breakfast](https://www.tokens4breakfast.app)** — Menu bar tracker for token usage, spend, subscriptions &amp; Claude Code rate-limit pressure across 8 providers (Claude Code, OpenAI, Cursor, Copilot, Gemini, DeepSeek, Mistral, OpenRouter). Get Claude Code usage insights per project and per model. Local-first, private, offline, no login, no cloud, no subscriptions
  <sub>website</sub>
  <sub>`https://www.tokens4breakfast.app`</sub>
- **[Skim](https://skim.md)** — Free, open-source browser extension (Chrome/Firefox) that live-renders the markdown files Claude Code writes (plans, reports) right in the browser, with a Copy-for-AI button to send the rendered doc back into your next prompt
  <sub>website</sub>
  <sub>`https://skim.md`</sub>
- **[Runnock](https://runnock.com)** — macOS notch status island for Claude Code, Codex and 13 more agents. Approve tool calls and answer questions from the notch, live transcript, per-turn change summary, usage-limit alerts. Free for Claude Code and Codex
  <sub>website</sub>
  <sub>`https://runnock.com`</sub>
- **[Presto](https://prestopanel.com)** — Native macOS panel for Claude Code. Type a few letters to find and resume any chat, answer chats waiting on a permission without opening them, and keep several accounts in one list with each one's 5-hour and weekly limits. Paid ($29 once), 14-day free trial
  <sub>website</sub>
  <sub>`https://prestopanel.com`</sub>
- **[Orbtile](https://orbtile.com/guides/claude-code-keypad)** — Standalone status pad for Claude Code and Codex on a Mac or Windows PC. Drives a Logitech MX Creative Keypad over USB without Logi Options+ or an Elgato Stream Deck MK.2 over USB (other Stream Deck models are experimental), or uses an iPhone or Android phone to show live session states and answer local approvals and multiple-choice questions
  <sub>website</sub>
  <sub>`https://orbtile.com/guides/claude-code-keypad`</sub>
- **[NotiFerry](https://notiferry.com/claude-code-notifications-on-iphone)** — Sandboxed macOS menu-bar app that forwards Notification Center alerts from Claude Code, Codex, Cursor, and other Mac apps to your iPhone and Apple Watch via ntfy (ntfy.sh or self-hosted). Folds five or more queued alerts from one app when delivery is at least 30 seconds behind, and drops alerts older than 10 minutes. Read-only single-folder access (no Full Disk Access), 3 privacy modes, and a 7-da
  <sub>website</sub>
  <sub>`https://notiferry.com/claude-code-notifications-on-iphone`</sub>
- **[Mobile SSH](https://mobile-ssh.github.io/)** — Android &amp; iOS SSH/SFTP/terminal client for running remote AI coding agents from your phone. Includes agent attention alerts over active SSH sessions, a multi-server tmux session manager, Eternal Terminal transport, and multi-address LAN/VPN roaming
  <sub>website</sub>
  <sub>`https://mobile-ssh.github.io/`</sub>
- **[Layerwise](https://layerwise.app/claude-code-gui)** — Desktop app for macOS, Windows and Linux that runs the Claude Code installed on your computer, on your Claude plan, with a live preview of the app it builds. Loads your CLAUDE.md, skills and MCP servers, gives every project a database, sign-in, email, storage and logs, and publishes it to the web in 1 click. Free plan available
  <sub>website</sub>
  <sub>`https://layerwise.app/claude-code-gui`</sub>
- **[Foxpit](https://foxpit.dev)** — Desktop app (Windows, macOS, Linux) that runs Claude Code, Codex and OpenCode as one team in real terminals. A lead agent splits the task, each agent can get its own git worktree, shared project memory, live status in a 3D office, and resume after usage limits. Agent events stay on 127.0.0.1 and there is no telemetry; sign-in and update checks go online. Paid, 3 days free without a card
  <sub>website</sub>
  <sub>`https://foxpit.dev`</sub>
- **[Cawide](https://cawide.dev)** — Native iPhone app and open source CLI to run Claude Code on your computer and control it from your phone with a real 120 Hz terminal, one-tap approvals, and git diff review
  <sub>website</sub>
  <sub>`https://cawide.dev`</sub>
- **[AgentGrid](https://agentgrid.sh)** — Infinite zoomable canvas desktop app (Electron, macOS/Linux/Windows) for orchestrating multiple Claude Code agents in parallel. A master orchestrator pane spawns role-based workers (builder, QA, reviewer) over an MCP tool surface, each in its own git worktree. Integrated terminals and Playwright-driven browser panes live on the same canvas. Also runs the OpenAI Codex SDK. Free tier available
  <sub>website</sub>
  <sub>`https://agentgrid.sh`</sub>
- **[Shabash](https://shabash.tech)** — Free Mac app that lists every Claude Code, Codex and Cursor session, waiting ones first, and gives each agent your team's standards
  <sub>website</sub>
  <sub>`https://shabash.tech`</sub>

## Related SDKs

- **[sipcode](https://github.com/Anuj7411/sipcode)** — A PreToolUse hook and CLI that caps verbose tool output and dedups same-session file re-reads to keep Claude Code's context clean. Ships 15 MCP tools and a reproducible benchmark; about 62% median tool-output savings. MIT, zero network calls in normal use
  <sub>★ 47 · TypeScript · MIT · npm · pushed 2026-10-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g sipcode`</sub>
- **[voight-sdk](https://github.com/Voightxyz/voight-sdk)** — Real-time observability SDK that hooks Claude Code's lifecycle events to capture prompts, tool calls, tokens, cost, latency, and errors into a hosted dashboard. Also supports Cursor via the same hook adapter
  <sub>★ 11 · TypeScript · Apache-2.0 · npx · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @voightxyz/sdk setup`</sub>
- **[claude-code-hooks](https://github.com/KashyapV375/claude-hook-kit)** — TypeScript SDK with defineHook(), typed event payloads for all 5 hook events, response builders, and unit-testable .handle() method. Zero dependencies
  <sub>★ 3 · TypeScript · MIT · source · pushed 2026-03-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Payshak/claude-code-hooks.git`</sub>
- **[agent-guardrails](https://github.com/greggreg488/agent-guardrails)** — Ready-to-use cross-agent guardrail hooks (Claude Code + Codex) from one shared rule engine, plus a Codex safe-full-auto layer that hard-blocks destructive commands (rm -rf, force-push, destructive SQL, payments) even under danger-full-access, with a kill-switch and append-only audit log. Fail-open, MIT
  <sub>Python · MIT · source · pushed 2026-07-03 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/greggreg488/agent-guardrails.git`</sub>

## Hook Scripts

- **[prompt-hook.sh](https://github.com/dotcomjack/claude-session-tint)** — Run a command from the input box with zero model turns by returning decision:"block" with suppressOriginalPrompt, then exiting 2. Must be wired non-async, since an async hook returns after the prompt has already reached the model. Used to tag a terminal window with a project color
  <sub>★ 3 · Shell · MIT · brew · pushed 2026-11-20 · macOS</sub>
  <sub>`brew install dotcomjack/tap/claude-session-tint`</sub>
- **[raivana_guard.py](https://github.com/michaelcgood/raivana)** — Refuse the MCP call that would complete the lethal trifecta: once a session has read private data and taken in untrusted input, block the next tool that can send data out. Fails closed
  <sub>★ 1 · Python · Apache-2.0 · uv · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx raivana scan`</sub>
- **[smart-approve.py](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/hooks/scripts/smart-approve.py)** — Decompose compound bash commands (&amp;&amp;, ||, ;, |, $()) into sub-commands and check each against allow/deny patterns (adapted from claude-hooks)
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/hooks/scripts/smart-approve.py`</sub>
- **[retro-daily](https://github.com/gyanesh-m/retro-daily)** — Prints a daily retro at the top of every session — competency grade (0–100, A–F), 14-day efficiency sparklines, year-long contributions heatmap. Also starts a detached, sandboxed claude -p background worker (network access to docs.anthropic.com/GitHub) to research weakest metrics and surface findings next session; opt out with RETRO_DAILY_NO_BACKGROUND_WORKERS=1, rate-limit via SCOUT_STALE_DAYS (d
  <sub>Python · MIT · clone · pushed 2026-06-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/gyanesh-m/retro-daily.git`</sub>

## MCP Configs

- **[DevOps](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/devops.json)** — AWS, Docker, GitHub, Terraform, Sentry, Hyperglove
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/devops.json`</sub>
- **[Recommended](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/recommended.json)** — 14 essential servers for general development
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/recommended.json`</sub>
- **[Full Stack](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/fullstack.json)** — Filesystem, GitHub, Postgres, Redis, Puppeteer
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/fullstack.json`</sub>
- **[Kubernetes](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/kubernetes.json)** — kubectl-mcp-server, Docker, GitHub
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/kubernetes.json`</sub>
- **[Data Science](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/data-science.json)** — Jupyter, SQLite, PostgreSQL, Filesystem
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/data-science.json`</sub>
- **[Frontend](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/frontend.json)** — Puppeteer, Figma, Storybook
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/frontend.json`</sub>
- **[Crypto / DeFi](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/crypto-defi.json)** — defi-mcp, Filesystem, Fetch, Memory
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/crypto-defi.json`</sub>
- **[Research](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/research.json)** — BGPT scientific papers, Brave Search, Fetch, Memory, Filesystem
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/research.json`</sub>
- **[Observability](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/observability.json)** — Iris eval &amp; observability for agent tracing, quality evaluation, and cost tracking
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/observability.json`</sub>
- **[Security](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/security.json)** — Ghidra reverse engineering, Snyk vulnerability scanning, airgap microVM sandbox, QuorumProof DNS and rounding checks and RDS cost estimates (submitted domains are sent to QuorumProof)
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/security.json`</sub>
- **[Design](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/design.json)** — Figma design context, Blender 3D automation
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/design.json`</sub>
- **[Reference Image Editing](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/reference-image-editing.json)** — FLUX reference-image edits and original-task lookup through the metered Ace Data Cloud API
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/reference-image-editing.json`</sub>
- **[Workflow Automation](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/workflow-automation.json)** — n8n workflow builder, Pipedream integration
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/workflow-automation.json`</sub>
- **[Mobile](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/mobile.json)** — Android ADB automation, Xcode build tools
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/mobile.json`</sub>
- **[Finance](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/finance.json)** — Helium news/markets/options, Chart Library pattern intelligence, Points &amp; Stays travel fine-print, Fetch, Memory
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/finance.json`</sub>
- **[E-Commerce](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/ecommerce.json)** — BuyWhere product search &amp; price comparison, HitPay hosted MCP server for APAC payments &amp; commerce
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/ecommerce.json`</sub>
- **[LLM Cost](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/llm-cost.json)** — llm-prices: look up and compare API costs across 167 models from 23 providers before making calls
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/llm-cost.json`</sub>
- **[Agent Memory](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/lians-memory.json)** — Lians: local SQLite memory with current and point-in-time recall, inspect/correct/delete tools, and memory receipts
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/lians-memory.json`</sub>
- **[Motion Graphics](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/motion-graphics.json)** — NENE Video Claude Motion: zero-auth remote MCP (https://mcp.nene.video/mcp) for 60fps code motion storyboards, snippets, and MP4 / VP9 Alpha export
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/motion-graphics.json`</sub>
- **[Marketing](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/marketing.json)** — Adspy hosted MCP server for public ad and organic post research (OAuth, paid plan)
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/marketing.json`</sub>
- **[GoodMemory](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/goodmemory.json)** — GoodMemory — local-first scoped memory with provenance, recall traces, read-only MCP by default, and opt-in governed writeback
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/goodmemory.json`</sub>
- **[Agent Primitives](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/ap.json)** — ap: Rust CLI and MCP server for Tree-sitter AST code maps, symbol-level edits, log filtering, SQLite notes, and session handoff
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/ap.json`</sub>
- **[Website Traffic &amp; SEO](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/vaneform.json)** — Vaneform hosted MCP (https://vaneform.com/mcp): monthly visits, traffic sources, top countries, RDAP/WHOIS, bulk domain compares (API docs)
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/vaneform.json`</sub>
- **[PR Verification](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/pr-verification.json)** — GitBills: 14-rule Security X-Ray, raw control-char gate, 24/7 signed peer reviews &amp; bwrap fail->pass proofs
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/pr-verification.json`</sub>
- **[Agent Memory (Memoreal)](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/memory.json)** — Memoreal: deterministic long-term memory and polyglot code intelligence (32 MCP tools)
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/memory.json`</sub>
- **[Skill &amp; MCP Security](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/skill-security.json)** — CanaryCell: offline read-only stdio MCP server (uvx --from canarycell canarycell-mcp) for auditing SKILL.md files and MCP servers before install
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/skill-security.json`</sub>
- **[YouTube Research](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/youtube-research.json)** — Arcmira: YouTube transcript search and monitoring for your AI: exact quotes, full transcripts and speakers. API docs
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/youtube-research.json`</sub>
- **[SEO Research](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/seobyagents.json)** — SeoByAgents keyword, SERP and AI-visibility research; OAuth, activated account and paid credits required (setup)
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/seobyagents.json`</sub>
- **[Social Publishing](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/social-publishing.json)** — Zumpo public API docs and OAuth 2.1 workspace with browser approval for changes
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/social-publishing.json`</sub>
- **[3D Rendering](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/mcp-configs/3d-rendering.json)** — BlenderAPI remote Cycles GPU rendering that uploads .blend scenes with quotes and hard spend caps
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/mcp-configs/3d-rendering.json`</sub>

## Templates

- **[claude-code-blueprint](https://github.com/faizkhairi/claude-code-blueprint)** — Battle-tested reference architecture for Claude Code power users. Specialized agents with model tiering, natural-language skills, lifecycle hooks, path-scoped rules, starter presets, benchmarks, battle stories, and cross-tool mapping. Zero dependencies, MIT licensed
  <sub>★ 74 · Shell · MIT · source · pushed 2026-12-23</sub>
  <sub>`git clone https://github.com/faizkhairi/claude-code-blueprint.git`</sub>
- **[burntop](https://github.com/agusmdev/fullstack-ai-template)** — Full-stack project starter for apps that Claude Code builds: FastAPI, React 19 (TanStack Start), Tailwind 4, shadcn/ui and PostgreSQL with auth and a reference CRUD feature. Ships nested AGENTS.md files and a .claude/skills/project-standards skill; only end-to-end tests (161 backend on real Postgres, 42 Playwright), and mock imports or untested routes fail make ci. Open source
  <sub>★ 5 · Python · source · pushed 2026-10-24 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/agusmdev/fullstack-ai-template.git`</sub>
- **[idea-factory](https://github.com/gguloadoong/idea-factory)** — Template-install AI company factory for Claude Code. One-line business idea → autonomous MVP via a 7-agent startup team (PM / Developer / Designer / Architect / Critic / Code-Reviewer / QA). 4-reviewer isolated-worktree gate, Quality Ratchet, MVP-First pipeline. See the installation guide for the bash install.sh flow (plugin-marketplace listing is in progress). MIT licensed
  <sub>★ 3 · Shell · MIT · script · pushed 2026-04-26 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/gguloadoong/idea-factory/main/install.sh | bash`</sub>
- **[TemplateClaw](https://github.com/jeromwolf/templateclaw)** — Developer template hub and project scaffolding tool packaged as a Claude Code Plugin. 32 production-ready templates across 6 categories (Landing Pages, Dashboards, UI Components, Dev Methodology, Project Setup, Refactoring). 7 slash commands including /templateclaw, /templateclaw-landing, /templateclaw-dashboard, /templateclaw-ui. Compatible with Claude Code, Codex, Gemini CLI, and Cursor. MIT lic
  <sub>★ 3 · HTML · MIT · script · pushed 2026-03-29 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://jeromwolf.github.io/templateclaw/install.sh | bash`</sub>
- **[The CLAUDE.md Bible](https://echochime3.gumroad.com/l/claudemd-bible)** — 25 stack-specific CLAUDE.md configs covering React, Next.js, FastAPI, Django, Svelte, Chrome Extensions, CLI tools, MCP servers, and more. Each config is 80-150 lines of tested rules for the specific patterns and pitfalls of each stack, plus a masterclass guide
  <sub>website</sub>
  <sub>`https://echochime3.gumroad.com/l/claudemd-bible`</sub>
- **[Minimal](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/templates/claude-md/minimal.md)** — Small projects, scripts, quick prototypes
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/templates/claude-md/minimal.md`</sub>
- **[Standard](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/templates/claude-md/standard.md)** — Most projects -- covers preferences, rules, workflows
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/templates/claude-md/standard.md`</sub>
- **[Comprehensive](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/templates/claude-md/comprehensive.md)** — Large codebases with detailed conventions
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/templates/claude-md/comprehensive.md`</sub>
- **[Monorepo](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/templates/claude-md/monorepo.md)** — Turborepo/Nx monorepo with multiple packages
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/templates/claude-md/monorepo.md`</sub>
- **[Enterprise](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/templates/claude-md/enterprise.md)** — Large teams with compliance and SSO
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/templates/claude-md/enterprise.md`</sub>
- **[Python Project](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/templates/claude-md/python-project.md)** — FastAPI/Django Python projects
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/templates/claude-md/python-project.md`</sub>
- **[Fullstack App](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/templates/claude-md/fullstack-app.md)** — Next.js + API fullstack applications
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/templates/claude-md/fullstack-app.md`</sub>

## Rules

- **[Coding Style](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/rules/coding-style.md)** — Naming conventions, file organization, import ordering
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/rules/coding-style.md`</sub>
- **[Git Workflow](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/rules/git-workflow.md)** — Branching, commit format, PR process
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/rules/git-workflow.md`</sub>
- **[Testing](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/rules/testing.md)** — Test structure, coverage targets, mocking guidelines
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/rules/testing.md`</sub>
- **[Security](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/rules/security.md)** — Input validation, secrets, parameterized queries
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/rules/security.md`</sub>
- **[Performance](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/rules/performance.md)** — Lazy loading, caching, bundle optimization
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/rules/performance.md`</sub>
- **[Documentation](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/rules/documentation.md)** — JSDoc for public APIs, inline comments policy
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/rules/documentation.md`</sub>
- **[Error Handling](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/rules/error-handling.md)** — Explicit handling, typed errors, no empty catch
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/rules/error-handling.md`</sub>
- **[Agents](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/rules/agents.md)** — Agent design patterns, handoff protocols
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/rules/agents.md`</sub>
- **[API Design](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/rules/api-design.md)** — REST conventions, status codes, versioning
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/rules/api-design.md`</sub>
- **[Accessibility](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/rules/accessibility.md)** — WCAG 2.2, ARIA, semantic HTML
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/rules/accessibility.md`</sub>
- **[Database](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/rules/database.md)** — Query patterns, migrations, N+1 prevention
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/rules/database.md`</sub>
- **[Dependency Management](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/rules/dependency-management.md)** — Version pinning, audit, update policies
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/rules/dependency-management.md`</sub>
- **[Code Review](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/rules/code-review.md)** — Review checklist, approval criteria
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/rules/code-review.md`</sub>
- **[Monitoring](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/rules/monitoring.md)** — Logging standards, metrics, alerting
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/rules/monitoring.md`</sub>
- **[Naming](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/rules/naming.md)** — Naming conventions per language
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/rules/naming.md`</sub>

## Contexts

- **[Development](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/contexts/dev.md)** — Iterate fast, follow patterns, test alongside code
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/contexts/dev.md`</sub>
- **[Code Review](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/contexts/review.md)** — Check logic, security, edge cases
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/contexts/review.md`</sub>
- **[Research](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/contexts/research.md)** — Evaluate tools, compare alternatives, document findings
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/contexts/research.md`</sub>
- **[Debug](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/contexts/debug.md)** — Reproduce, hypothesize, fix root cause, regression test
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/contexts/debug.md`</sub>
- **[Deploy](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/contexts/deploy.md)** — Pre-deploy checklist, staging-first, rollback criteria
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/contexts/deploy.md`</sub>

## Related Awesome Lists

- **[awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** — LLM-powered applications and multi-agent systems
  <sub>★ 149.1k · Python · Apache-2.0 · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/agent_skills/project-graveyard`</sub>
- **[awesome-claude-skills (Composio)](https://github.com/ComposioHQ/awesome-claude-skills)** — 30 curated skills + 832 SaaS automation templates via Composio. Strong on document processing, creative, and business skills
  <sub>★ 82.1k · Python · npx · pushed 2026-09-18 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx skills add chrome-relay`</sub>
- **[awesome-claude-code (hesreallyhim)](https://github.com/hesreallyhim/awesome-claude-code)** — Skills, hooks, slash-commands, and orchestrators
  <sub>★ 60.6k · Python · source · pushed 2026-12-23 · macOS</sub>
  <sub>`git clone https://github.com/hesreallyhim/awesome-claude-code.git`</sub>
- **[antigravity-awesome-skills](https://github.com/sickn33/agentic-awesome-skills)** — 1,326+ installable agentic skills with CLI
  <sub>★ 54.5k · Python · MIT · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add iart-ai/<pack>`</sub>
- **[awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents)** — Open-source and closed-source AI agents
  <sub>★ 31.5k · source · pushed 2026-12-05 · Win? · WSL2? · Linux?</sub>
  <sub>`git clone https://github.com/e2b-dev/awesome-ai-agents.git`</sub>
- **[awesome-mcp-servers](https://github.com/appcypher/awesome-mcp-servers)** — Curated MCP servers across 30 categories
  <sub>★ 5.9k · source · pushed 2026-05-06 · macOS</sub>
  <sub>`git clone https://github.com/appcypher/awesome-mcp-servers.git`</sub>
- **[awesome-claude-design](https://github.com/rohitg00/awesome-claude-design)** — DESIGN.md files grouped by aesthetic family (editorial, terminal, warm, data-dense, cinematic, playful, glass, brutalist, indie) + remix recipes + prompt packs for Claude Design (Anthropic Labs)
  <sub>★ 1.3k · MIT · npx · pushed 2026-04-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx skillkit install composio/canvas-design`</sub>
- **[Awesome AI Startups](https://github.com/nowork-studio/awesome-ai-startups)** — Curated directory of ~440 indie-built AI products (bootstrapped, pre-seed, angel-funded) across 18 categories — AI agents, coding tools, marketing, audio/voice, image/design, video, and more
  <sub>★ 255 · CC0-1.0 · source · pushed 2026-12-22 · macOS</sub>
  <sub>`git clone https://github.com/nowork-studio/awesome-ai-startups.git`</sub>
- **[Hookstack](https://github.com/steve-magne/hookstack)** — Community catalogue of 90 production-ready Claude Code hooks covering 25 lifecycle events. Browse at hookstack.app, install with npx hookstack-cli@latest install. MIT
  <sub>★ 7 · JavaScript · MIT · npx · pushed 2026-12-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx hookstack-cli@latest install`</sub>
- **[awesome-game-skill](https://github.com/gdfsdjj145/awesome-game-skill)** — 15 MIT-licensed game development skills (SKILL.md) for Claude Code, Codex, and Cursor (combat juice, shaders, AI sprite pipelines, puzzle solvers, roguelike math) paired with live browser labs at gameskill.dev
  <sub>★ 7 · JavaScript · npx · pushed 2026-12-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add gdfsdjj145/awesome-game-skill`</sub>
- **[the-perfect-orchestrator](https://github.com/daman8271/the-perfect-orchestrator)** — One lead Claude Code session commands N autonomous workers in tmux panes — spawns, briefs, monitors, then adversarially verifies results. Pure bash + tmux, zero daemons, coordination via plain files. Also installable as a plugin shipping the /orch skill. MIT
  <sub>★ 1 · Shell · MIT · clone · pushed 2026-06-30 · WSL2 · macOS? · Linux</sub>
  <sub>`git clone https://github.com/daman8271/the-perfect-orchestrator`</sub>

## Examples

- **[Session Workflow](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/examples/session-workflow.md)** — End-to-end productive development session
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/examples/session-workflow.md`</sub>
- **[Multi-Agent Pipeline](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/examples/multi-agent-pipeline.md)** — Chaining agents for a Stripe billing feature
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/examples/multi-agent-pipeline.md`</sub>
- **[Project Setup](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/examples/project-setup.md)** — Setting up a new project with the full toolkit
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/examples/project-setup.md`</sub>

## Resources

- **[Claude Code Official Docs](https://docs.anthropic.com/en/docs/claude-code)** — Official Anthropic documentation for Claude Code
  <sub>website</sub>
  <sub>`https://docs.anthropic.com/en/docs/claude-code`</sub>
- **[Effective Harnesses for Long-Running Agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)** — Anthropic’s guide to keeping agents productive across multiple context windows
  <sub>website</sub>
  <sub>`https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents`</sub>
- **[Auto Mode Engineering](https://www.anthropic.com/engineering/claude-code-auto-mode)** — How Auto Mode's two-layer safety system works under the hood
  <sub>website</sub>
  <sub>`https://www.anthropic.com/engineering/claude-code-auto-mode`</sub>
- **[Claude Code Guide](https://claudecodeguide.dev)** — Beginner-friendly guide from first install to daily operating system, zero jargon (GitHub)
  <sub>website</sub>
  <sub>`https://claudecodeguide.dev`</sub>
- **[Vexilo · A field guide to Claude Code](https://vexilo.app/?lang=en)** — Visual interactive index — 31 agents · 99 commands · 123 skills · 13 rules, organized around the 5-step workflow (Research → Plan → Test-first → Security → Commit). One-click "Teach Claude this handbook" feeds the whole guide into a local Claude session in 30 seconds. Runs in browser, no install (companion repo)
  <sub>website</sub>
  <sub>`https://vexilo.app/?lang=en`</sub>
- **[Claude Code Changelog (Chinese)](https://xianshulaoshi.github.io/claude-code-changelog-cn/)** — Auto-updated Chinese translation of Anthropic's official Claude Code changelog (450+ versions) with AI-extracted release highlights, categorized details, topic/monthly archives, and RSS feed (GitHub)
  <sub>website</sub>
  <sub>`https://xianshulaoshi.github.io/claude-code-changelog-cn/`</sub>
- **[A home for your mind: the AI harness that powers up your work](https://waldo.vanderlore.de/blog/personal-ai-operating-system/)** — Five steps from a chat window to a Claude Code setup that knows your work, remembers decisions and runs on its own
  <sub>website</sub>
  <sub>`https://waldo.vanderlore.de/blog/personal-ai-operating-system/`</sub>
- **[Claude Code Cheat Sheet (coding-cheatsheet.com)](https://coding-cheatsheet.com/)** — Searchable quick reference for Claude Code commands, configuration, MCP servers, workflows, shortcuts, and common errors
  <sub>website</sub>
  <sub>`https://coding-cheatsheet.com/`</sub>
- **[500k.io Skills Bank](https://500k.io/skills)** — Searchable index of 638+ Claude, Claude Code and MCP skills — install command, compatibility matrix and popularity signals per entry, refreshed weekly
  <sub>website</sub>
  <sub>`https://500k.io/skills`</sub>
- **[Skills vs MCP vs Plugins](https://www.morphllm.com/context-engineering)** — When to use which extension mechanism in Claude Code
  <sub>website</sub>
  <sub>`https://www.morphllm.com/context-engineering`</sub>
- **[Context Engineering 101](https://newsletter.victordibia.com/p/context-engineering-101-how-agents)** — Three core strategies: compaction, isolation, agentic memory
  <sub>website</sub>
  <sub>`https://newsletter.victordibia.com/p/context-engineering-101-how-agents`</sub>
- **[Computer Use from CLI](https://code.claude.com/docs/en/computer-use)** — Let Claude control your desktop — open apps, click, type, screenshot. macOS, Pro/Max, v2.1.85+. Per-app approval, tiered access, Esc abort
  <sub>website</sub>
  <sub>`https://code.claude.com/docs/en/computer-use`</sub>
- **[Dispatch &amp; Remote Control](https://claude.com/blog/dispatch-and-computer-use)** — Run Claude Code from phone/web, schedule recurring tasks, remote session control
  <sub>website</sub>
  <sub>`https://claude.com/blog/dispatch-and-computer-use`</sub>
- **[Multi-Agent Orchestra](https://addyosmani.com/blog/code-agent-orchestra/)** — Addy Osmani's survey of multi-agent coding patterns
  <sub>website</sub>
  <sub>`https://addyosmani.com/blog/code-agent-orchestra/`</sub>
- **[Claude CCAR-F &amp; CCDV-F MCP &amp; Guardrails Pattern Picker](https://nextgencertprep.com/tools/claude-mcp-tool-boundary-picker/)** — Free zero-login interactive decision matrix covering 12 Claude Code &amp; MCP architecture patterns (subagent context isolation, PreToolUse hooks, path-scoped rules, MCP host authorization, prompt caching, structured outputs) with official Anthropic doc links and a 6-question check (MIT checklists &amp; Anki)
  <sub>website</sub>
  <sub>`https://nextgencertprep.com/tools/claude-mcp-tool-boundary-picker/`</sub>

Page **2** of 2, because this list is longer than the 512 KB GitHub will render in one file. In order: [1](claude-code-toolkit.md) · **2**.

---

Snapshot 2026-12-23. Stars, language, licence and last-push come from the GitHub API and drift daily.

Filter the same data in the browser on the [Atlas site](https://aaa.jeremyfhall.com/catalog/). Spreadsheet edition: retired. The last copy, built 2026-10-22, stays available but is no longer updated. The website is the maintained edition. Its last workbooks: [dark](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-DARK.xlsx) · [light](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-LIGHT.xlsx).
