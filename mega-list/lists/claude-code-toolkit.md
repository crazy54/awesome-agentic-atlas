# Claude Code Toolkit

A toolkit and curated directory for Claude Code: 317 plugins, 136 agents, 42 curated + 156 community skills, 42 commands, 20 hooks, 15 rules, 7 templates, 17 MCP configs, 122 companion apps, and 166 ecosystem tools.

Curated by **[rohitg00/awesome-claude-code-toolkit](https://github.com/rohitg00/awesome-claude-code-toolkit)** — all credit for the selection belongs there. This page adds stars, platform evidence, an install line and a screenshot to each entry.

1,104 entries · 683 distinct repos · 34 sections

[← back to the mega list](../README.md)

|   |   |   |
|---|---|---|
| <a href="https://github.com/garrytan/gstack"><img src="https://opengraph.githubassets.com/1/garrytan/gstack" width="260"></a> | <a href="https://github.com/thedotmack/claude-mem"><img src="https://raw.githubusercontent.com/thedotmack/claude-mem/main/docs/public/cm-preview.gif" width="260"></a> | <a href="https://github.com/wshobson/agents"><img src="https://opengraph.githubassets.com/1/wshobson/agents" width="260"></a> |
| **[gstack](https://github.com/garrytan/gstack)**<br>★ 145.5k | **[claude-mem](https://github.com/thedotmack/claude-mem)**<br>★ 123.9k | **[wshobson/agents](https://github.com/wshobson/agents)**<br>★ 44.1k |
| <a href="https://github.com/Yeachan-Heo/oh-my-claudecode"><img src="https://opengraph.githubassets.com/1/Yeachan-Heo/oh-my-claudecode" width="260"></a> | <a href="https://github.com/BloopAI/vibe-kanban"><img src="https://raw.githubusercontent.com/BloopAI/vibe-kanban/main/packages/public/vibe-kanban-screenshot-overview.png" width="260"></a> | <a href="https://github.com/winfunc/opcode"><img src="https://opengraph.githubassets.com/1/winfunc/opcode" width="260"></a> |
| **[oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode)**<br>★ 41.4k | **[vibe-kanban](https://github.com/BloopAI/vibe-kanban)**<br>★ 29.1k | **[opcode](https://github.com/winfunc/opcode)**<br>★ 22.5k |

Page **1** of 2, because this list is longer than the 512 KB GitHub will render in one file. In order: **1** · [2](claude-code-toolkit-2.md) — [continue on page 2 →](claude-code-toolkit-2.md)

## Contents

- [Featured](#featured) (2)
- [All Plugins](#all-plugins) (338)
- [Community Agent Tools](#community-agent-tools) (3)
- [Core Development](#core-development) (13)
- [Language Experts](#language-experts) (25)
- [Infrastructure](#infrastructure) (11)
- [Quality Assurance](#quality-assurance) (10)
- [Data &amp; AI](#data--ai) (16)
- [Developer Experience](#developer-experience) (15)
- [Specialized Domains](#specialized-domains) (15)
- [Business &amp; Product](#business--product) (12)
- [Orchestration](#orchestration) (8)
- [Research &amp; Analysis](#research--analysis) (11)
- [Community Skills](#community-skills) (185)
- [Skills](#skills) (3)
- [Git](#git) (7)
- [Testing](#testing) (6)
- [Architecture](#architecture) (6)
- [Documentation](#documentation) (5)
- [Security](#security) (5)
- [Refactoring](#refactoring) (5)
- [DevOps](#devops) (5)
- [Workflow](#workflow) (3)
- [Ecosystem](#ecosystem) (166)

## Featured

- **[gstack](https://github.com/garrytan/gstack)** — Garry Tan's exact Claude Code setup: 6 opinionated tools that serve as CEO, Eng Manager, Release Manager, and QA Engineer
  <sub>★ 145.5k · TypeScript · MIT · source · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/garrytan/gstack.git`</sub>
- **[pro-workflow](https://github.com/rohitg00/pro-workflow)** — Battle-tested Claude Code workflows from power users. Self-correcting memory, parallel worktrees, wrap-up rituals, 8 hook types, 5 agents, and the 80/20 AI coding ratio. Install: /plugin marketplace add rohitg00/pro-workflow
  <sub>★ 3k · JavaScript · npx · pushed 2026-12-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add rohitg00/pro-workflow --skill session-handoff --agent codex`</sub>

## All Plugins

- **[claude-mem](https://github.com/thedotmack/claude-mem)** — Automatically captures everything Claude does, compresses with AI, injects relevant context into future sessions. SQLite + full-text search. 35,900+ stars
  <sub>★ 123.9k · TypeScript · Apache-2.0 · npm · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g claude-mem`</sub>
- **[wshobson/agents](https://github.com/wshobson/agents)** — 112 specialized agents, 16 multi-agent workflow orchestrators, 146 skills, 79 tools in 72 focused plugins. 31,300+ stars
  <sub>★ 44.1k · Python · MIT · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add wshobson/agents --skill python-testing-patterns`</sub>
- **[oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode)** — Teams-first multi-agent orchestration. 19 specialized agents, 28 skills. Full autonomous execution, Socratic questioning, N coordinated agents. 9,900+ stars
  <sub>★ 41.4k · TypeScript · source · pushed 2026-12-23 · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/Yeachan-Heo/oh-my-claudecode.git`</sub>
- **[vibe-kanban](https://github.com/BloopAI/vibe-kanban)** — Kanban-based orchestration for 10+ coding agents (Claude Code, Codex, Gemini CLI, Copilot, Amp). Isolated git worktrees per agent, inline diff review. 23,200+ stars
  <sub>★ 29.1k · Rust · Apache-2.0 · npx · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx vibe-kanban`</sub>
- **[opcode](https://github.com/winfunc/opcode)** — Tauri 2 desktop GUI and toolkit for Claude Code. Manage sessions, create custom agents with visual editor, usage analytics, MCP integration. 21,000+ stars
  <sub>★ 22.5k · TypeScript · AGPL-3.0 · clone · pushed 2026-11-06 · Win? · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/getAsterisk/opcode.git`</sub>
- **[ccusage](https://github.com/ccusage/ccusage)** — CLI for analyzing Claude Code/Codex usage from local JSONL files. Daily, monthly, session, billing-window reports. Offline, zero API calls. 11,500+ stars
  <sub>★ 20k · Rust · MIT · source · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ryoppippi/ccusage.git`</sub>
- **[claude-code-system-prompts](https://github.com/Piebald-AI/claude-code-system-prompts)** — Extracted system prompts from Claude Code -- 18 builtin tool descriptions, sub-agent prompts, utility prompts. Updated for each release. 5,900+ stars
  <sub>★ 13.4k · JavaScript · MIT · source · pushed 2026-12-23 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Piebald-AI/claude-code-system-prompts.git`</sub>
- **[claude-context](https://github.com/zilliztech/claude-context)** — Semantic code search MCP server by Zilliz (Milvus creators). Hybrid BM25 + dense vector search. ~40% token reduction. 5,600+ stars
  <sub>★ 12.8k · TypeScript · MIT · npx · pushed 2026-11-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx @zilliz/claude-context-mcp@latest`</sub>
- **[ccpm](https://github.com/automazeio/ccpm)** — Project management using GitHub Issues + Git worktrees for parallel agent execution. Issue-analyze, epic-start, epic-merge commands. 7,600+ stars
  <sub>★ 8.5k · Shell · MIT · clone · pushed 2026-11-04</sub>
  <sub>`git clone https://github.com/automazeio/ccpm.git`</sub>
- **[peon-ping](https://github.com/PeonPing/peon-ping)** — Warcraft III Peon voice notifications (+ StarCraft, Portal, Zelda) for Claude Code and other agents. Desktop banners, auto-detects SSH/devcontainers. 3,900+ stars
  <sub>★ 5.1k · Shell · MIT · brew · pushed 2026-11-06 · macOS</sub>
  <sub>`brew install PeonPing/tap/peon-ping`</sub>
- **[toprank](https://github.com/nowork-studio/notfair-plugin)** — SEO + Google Ads plugin for Claude Code. Pulls real Search Console data and Google Ads API data, audits traffic and wasted ad spend, rewrites meta tags, generates JSON-LD schema, and ships the fixes. 9 skills across SEO, Ads, and cross-model review
  <sub>★ 4.4k · MIT · clone · pushed 2026-12-14</sub>
  <sub>`git clone https://github.com/nowork-studio/notfair-plugin.git`</sub>
- **[claude-hooks-mastery](https://github.com/disler/claude-code-hooks-mastery)** — Complete mastery guide for Claude Code hooks -- UV single-file Python scripts, sub-agents, meta-agent, team-based validation, AI-generated audio feedback. 3,300+ stars
  <sub>★ 4k · Python · source · pushed 2026-03-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/disler/claude-code-hooks-mastery.git`</sub>
- **[claude-supermemory](https://github.com/supermemoryai/claude-supermemory)** — Persistent memory across sessions and projects using Supermemory. User profile injection at session start, automatic conversation capture. 2,300+ stars
  <sub>★ 2.8k · JavaScript · source · pushed 2026-12-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/supermemoryai/claude-supermemory.git`</sub>
- **[myclaude](https://github.com/stellarlinkco/myclaude)** — Multi-agent orchestration routing tasks to Claude Code, Codex, Gemini, and OpenCode based on complexity. OmO skill for intelligent routing. 2,400+ stars
  <sub>★ 2.8k · Go · AGPL-3.0 · npx · pushed 2026-05-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx github:stellarlinkco/myclaude`</sub>
- **[brooks-lint](https://github.com/hyhmrright/brooks-lint)** — AI code reviews grounded in six classic engineering books (Brooks, Fowler, Martin, McConnell, Hunt &amp; Thomas, Evans). Diagnoses code across 6 decay risk dimensions with structured findings (Symptom → Source → Consequence → Remedy). Supports PR review, architecture audit, tech debt assessment, and test quality review. v0.6 adds Mermaid dependency graphs
  <sub>★ 1.6k · JavaScript · MIT · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx brooks-lint@latest install codex`</sub>
- **[codesight](https://github.com/Houseofmvps/codesight)** — CLI token optimizer and AI context generator. Scans codebases to extract routes, schema, components, and dependencies for Claude Code, Cursor, Copilot, Codex, and Windsurf. 9x–13x token reduction. Zero runtime dependencies. npx codesight
  <sub>★ 1.4k · TypeScript · MIT · npm · pushed 2026-07-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g codesight`</sub>
- **[claude-code-mcp](https://github.com/steipete/claude-code-mcp)** — Run Claude Code as a one-shot MCP server -- an agent in your agent. Permissions bypassed automatically. By Peter Steinberger. 1,100+ stars
  <sub>★ 1.3k · JavaScript · MIT · source · pushed 2026-05-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/steipete/claude-code-mcp.git`</sub>
- **[ccmanager](https://github.com/kbwo/ccmanager)** — Coding agent session manager supporting Claude Code, Gemini CLI, Codex, Cursor, Copilot, Cline, OpenCode, Kimi CLI. Smart auto-approval via Haiku, devcontainer support. 940+ stars
  <sub>★ 1.3k · TypeScript · MIT · npm · pushed 2026-12-03 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install -g ccmanager`</sub>
- **[claude-forge](https://github.com/sangrokjung/claude-forge)** — "oh-my-zsh for Claude Code". Complete toolkit: 11 agents, 33 commands, 24 skills, 15 hooks (covering 21 lifecycle events) + 9 opt-in examples, 9 rules, 4 MCP servers (playwright, context7, jina-reader, chrome-devtools@0.23.0), statusLine. One install via curl ... install.sh or /plugin marketplace add sangrokjung/claude-forge. Includes TDD workflow, multi-reviewer pipeline (codex/gemini/security/ar
  <sub>★ 911 · Shell · MIT · script · pushed 2026-09-03 · macOS</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/sangrokjung/claude-forge/main/install.sh | bash`</sub>
- **[claude-notifications-go](https://github.com/777genius/agent-notifications)** — Cross-platform smart notifications -- 6 types, click-to-focus, context analysis, webhooks. Single Go binary, zero deps. 340+ stars
  <sub>★ 847 · Go · source · pushed 2026-12-23 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/777genius/claude-notifications-go.git`</sub>
- **[onWatch](https://github.com/onllm-dev/onWatch)** — Open-source Go CLI that tracks AI API quota usage across 7 providers (Synthetic, Z.ai, Anthropic, Codex, GitHub Copilot, MiniMax, Antigravity) with a background daemon (&lt;50 MB RAM), zero telemetry, and a Material Design 3 web dashboard
  <sub>★ 786 · Go · GPL-3.0 · psh · pushed 2026-12-08 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`irm https://raw.githubusercontent.com/onllm-dev/onwatch/main/install.ps1 | iex`</sub>
- **[CortexDB](https://github.com/liliang-cn/cortexdb)** — Memory across Claude Code and Codex sessions: hooks recall relevant memories on each prompt. AI memory and a knowledge graph in one SQLite file: vector + FTS5 hybrid search, RAG, scoped agent memory, RDF/SPARQL/SHACL and Cypher, 80+ tools. Pure Go, one binary with no Python or Node to set up, and it works without an embedding model. Optional gRPC server lets several machines share one brain. MIT.
  <sub>★ 553 · Go · MIT · winget · pushed 2026-12-21 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`winget install liliang-cn.CortexDB`</sub>
- **[chief](https://github.com/MiniCodeMonkey/chief)** — CLI that wraps Claude Code in a loop. Define a PRD, run chief, go do anything else. Commits after each task, picks up where it left off. Homebrew installable. 380+ stars
  <sub>★ 474 · Go · MIT · brew · pushed 2026-09-28 · Win · WSL2? · macOS · Linux</sub>
  <sub>`brew install minicodemonkey/chief/chief`</sub>
- **[wenlan](https://github.com/wenlan-app/wenlan)** — Local-first, source-backed AI knowledge base and LLM wiki. Distills agent work into maintained, citation-gated wiki pages served over MCP to Claude Code, Codex, Cursor and other clients. Rust, Apache 2.0
  <sub>★ 469 · Rust · Apache-2.0 · npx · pushed 2026-12-23 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`npx -y wenlan setup`</sub>
- **[cozempic](https://github.com/Ruya-AI/cozempic)** — v1.2.x — Self-updating now, atomic writes, strict session guard, zero false positives on team detection. 13 pruning strategies, Agent Team protection, MCP server, JSONL doctor. Install: /plugin marketplace add Ruya-AI/cozempic
  <sub>★ 432 · Python · MIT · npm · pushed 2026-07-03 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install -g cozempic`</sub>
- **[ClickHouse Loom](https://github.com/ClickHouse/loom)** — Open-source self-hosted context plane for coding agents: shared memory, indexed code, and docs on one ClickHouse server, flagging stale memories when code changes
  <sub>★ 393 · Python · Apache-2.0 · npx · pushed 2026-12-23 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`npx @clickhouse/loom-lite`</sub>
- **[humanizer-skill](https://github.com/Aboudjem/humanizer-skill)** — Detects 37 AI writing patterns and rewrites text with human rhythm. 5 voice profiles (casual, professional, technical, warm, blunt). Based on burstiness/perplexity research. Zero dependencies
  <sub>★ 351 · JavaScript · MIT · npx · pushed 2026-12-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add Aboudjem/humanizer-skill -g`</sub>
- **[claude-cybersecurity](https://github.com/AgriciDaniel/pya)** — AI-powered cybersecurity code review with 8 parallel agents. OWASP 2025, CWE Top 25, MITRE ATT&amp;CK, 11 languages, 5 compliance frameworks, threat intelligence. Zero config. MIT
  <sub>★ 336 · Python · MIT · source · pushed 2026-10-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/AgriciDaniel/claude-cybersecurity.git`</sub>
- **[DashClaw](https://github.com/ucsandman/DashClaw)** — Fail-closed approval layer for unattended Claude Code runs. PreToolUse hooks guard each tool call against org policy before it executes (exit 2 on block), with one-click remote approval from web, phone PWA, Telegram, or Discord, a signed replayable decision ledger, and prompt-injection scanning on by default. Plugin + hooks installer, MIT
  <sub>★ 321 · TypeScript · MIT · npm · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g @dashclaw/cli`</sub>
- **[ditto](https://github.com/ohad6k/emulo)** — Mines local Claude Code and Codex histories into private, evidence-backed user profiles. Native Claude Code and Codex plugins, CLI, and local MCP server
  <sub>★ 311 · HTML · MIT · npx · pushed 2026-10-12 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx skills add ohad6k/emulo@emulo`</sub>
- **[memory-eternal](https://github.com/EternalNight996/memory-eternal)** — Local-first long-term memory for Claude Code: conversations distill into knowledge cards, agents propose and humans approve, only approved cards are ever recalled. Recall runs on SQLite FTS5/BM25 with zero model calls (measured p50 2.3 ms over 2,321 cards), every status change lands in an immutable audit log; ships an MCP server, hooks and a skill, one vault shared with Codex and Cursor
  <sub>★ 270 · JavaScript · MIT · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y -p @mengbot/mem dsh-memory mcp`</sub>
- **[unslop](https://github.com/MohamedAbdallah-14/unslop)** — Removes AI writing tells (tricolons, em-dash pileups, hedging stacks, sycophancy openers, stock vocabulary). Split lint/rewrite modes — run detection-only passes on your own text without rewriting. Five intensity levels. MIT licensed
  <sub>★ 215 · Python · MIT · pipx · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install unslop`</sub>
- **[TabRetake](https://github.com/gnawbit/tabretake)** — Turn editable JSON steps into repeatable web app demo GIFs and 9:16 videos — demo-as-code for READMEs, with an Agent Skill for Claude Code, Codex and Cursor
  <sub>★ 192 · JavaScript · MIT · npm · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install --global --include=optional @gnawbit/tabretake@0.7.4`</sub>
- **[ORCH](https://github.com/oxgeneral/ORCH)** — CLI runtime orchestrating Claude Code, Codex, and Cursor as typed agent teams with state machine (todo→review→done), auto-retry, inter-agent messaging, goals, and TUI dashboard
  <sub>★ 186 · TypeScript · MIT · npm · pushed 2026-11-18 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`npm install -g @oxgeneral/orch # Install`</sub>
- **[production-grade](https://github.com/nagisanzenin/production-grade)** — 14-agent autonomous pipeline — PM, Architect, Backend, Frontend, QA, Security, Code Review, DevOps, SRE, Data Scientist, Technical Writer, Skill Maker, Polymath co-pilot. Two-wave parallel execution, brownfield-safe
  <sub>★ 185 · JavaScript · clone · pushed 2026-12-20 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/nagisanzenin/production-grade.git`</sub>
- **[taskade](https://github.com/taskade/mcp)** — Official Taskade plugin: the hosted Taskade MCP server (https://www.taskade.com/mcp, OAuth, 73 tools) and 16 skills to work with projects, tasks, AI agents and automations, and to send a Taskade Genesis app build to Taskade EVE. Works on every Taskade plan with a daily call limit. MIT. Install: /plugin marketplace add taskade/mcp then /plugin install taskade@taskade
  <sub>★ 176 · TypeScript · MIT · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @taskade/cli plug <client>`</sub>
- **[firmable-gtm-skills](https://github.com/Firmable/firmable-mcp-gtm-skills)** — Plugin marketplace with 22 B2B sales and prospecting skills (account intel, prospecting, CRM hygiene, market planning) built on Firmable data
  <sub>★ 168 · JavaScript · MIT · source · pushed 2026-12-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Firmable/firmable-mcp-gtm-skills.git`</sub>
- **[skills-janitor](https://github.com/khendzel/skills-janitor)** — Audit, usage-track and swipe-triage your Claude Code + Codex skills — honest always-loaded vs on-demand token costs. 5 commands, zero dependencies
  <sub>★ 167 · Shell · MIT · npx · pushed 2026-09-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add khendzel/skills-janitor`</sub>
- **[claude-rank](https://github.com/Houseofmvps/claude-rank)** — SEO/GEO/AEO audit plugin — tells you why AI won't cite your site, then auto-fixes robots.txt, sitemap.xml, llms.txt, and JSON-LD. 170+ rules across 10 scanners, zero config
  <sub>★ 151 · JavaScript · MIT · npm · pushed 2026-07-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @houseofmvps/claude-rank # scoped (official)`</sub>
- **[whatsapp-claude-plugin](https://github.com/Rich627/whatsapp-claude-plugin)** — WhatsApp channel plugin for Claude Code -- connects as a linked device via Baileys v7 with bidirectional messaging, full media support, voice transcription, permission relay, and access control
  <sub>★ 139 · TypeScript · Apache-2.0 · source · pushed 2026-12-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Rich627/whatsapp-claude-plugin.git`</sub>
- **[cup](https://github.com/krodak/clickup-cli)** — ClickUp CLI for AI agents with task management, sprints, and time tracking
  <sub>★ 135 · TypeScript · MIT · npm · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @krodak/clickup-cli`</sub>
- **[ux](https://github.com/Laith0003/ux-skill)** — Design intelligence for Claude Code: 25 slash commands, 5 sub-agents, deterministic 152-rule anti-slop linter (no LLM), 160 brand specs (Apple, Stripe, Linear, Figma, Tesla and more). Anti-AI-slop. MIT
  <sub>★ 126 · Python · MIT · npx · pushed 2026-11-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx uxskill init # downloads pipx + uxskill on first run`</sub>
- **[verdict](https://github.com/ArtJack/verdict)** — Skeptical QA agent with memory -- baseline then delta runs (NEW/REGRESSED/RESOLVED), every red test classified, flaky tests quarantined with an expiry, evidence-cited verdicts. Never edits your code (no Edit tool, write-scope hook, strict Bash guard). Ships a read-only MCP server over the QA state, an exit-code CI release gate, and a scored eval suite with published misses. Python stdlib only, MIT
  <sub>★ 115 · Python · MIT · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add ArtJack/verdict # every other coding agent`</sub>
- **[authsome](https://github.com/agentrhq/authsome)** — Local credential broker for AI agents. Log in once via OAuth2 or API key, encrypted vault stores credentials, local proxy injects them at request time so Claude Code never sees raw secrets. 45 providers bundled (GitHub, Google, OpenAI, Linear, Slack, Notion, Resend, Stripe, ...). Ships marketplace.json + SKILL.md. Install: /plugin marketplace add agentrhq/authsome then /plugin install authsome@aut
  <sub>★ 114 · Python · MIT · npx · pushed 2026-07-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add agentrhq/authsome`</sub>
- **[cortex](https://github.com/cdeust/Cortex)** — Persistent memory for Claude Code — neuroscience-backed retrieval with thermodynamic decay, backed by 41 published papers. PostgreSQL + pgvector + sentence-transformers. 6 lifecycle hooks (SessionStart, UserPromptSubmit, PostToolUse, SessionEnd, Notification, SubagentStart), hierarchical recall, causal chains, knowledge graph navigation. Install and forget
  <sub>★ 81 · Python · MIT · source · pushed 2026-12-19 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/cdeust/Cortex.git`</sub>
- **[manifest-dev](https://github.com/doodledood/manifest-dev)** — Manifest-driven workflows: /figure-out adversarial understanding, /define acceptance criteria, /do execution with an independent verifier per criterion
  <sub>★ 80 · Python · MIT · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add doodledood/manifest-dev --skill figure-out`</sub>
- **[Forward Deployed Selling](https://github.com/vonarmen-wq/forward-deployed-selling)** — Sales execution for Claude Code. Thirteen /fds commands research an account from what it publishes, write the message, score the deal and coach the next step. Every figure carries its source or method
  <sub>★ 77 · Python · Apache-2.0 · source · pushed 2026-12-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/vonarmen-wq/forward-deployed-selling.git`</sub>
- **[AgentLint](https://github.com/0xmariowu/AgentLint)** — Lint your repo for AI agent compatibility. 33 evidence-backed checks across 5 dimensions. Claude Code plugin
  <sub>★ 77 · Shell · MIT · npm · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g agentlint-ai # CLI only — no Claude plugin yet`</sub>
- **[immich-photo-manager](https://github.com/drolosoft/immich-photo-manager)** — Turn your self-hosted Immich photo library into a conversation — natural language search, geographic album curation, duplicate detection via perceptual hashing, library health audits, and interactive HTML galleries. 22 MCP tools, 11 skills, 5 slash commands
  <sub>★ 74 · Python · MIT · uv · pushed 2026-12-16 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx immich-photo-manager --help`</sub>
- **[ESP32-AI-Agent-Skill](https://github.com/ezrover/ESP32-AI-Agent-Skill)** — Expert ESP32 embedded systems plugin — chip selection across 9 variants, GPIO validation with anti-bricking safety, Arduino/ESP-IDF code gen, LVGL v8–v9.5 refs, 60+ Waveshare board pinouts. Install: claude /install-plugin https://github.com/ezrover/ESP32-AI-Agent-Skill
  <sub>★ 71 · Python · MIT · clone · pushed 2026-12-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ezrover/ESP32-AI-Agent-Skill.git`</sub>
- **[harness-engineering](https://github.com/Junhanliu-dev/espalier-engineering)** — Discovers an existing codebase's patterns and generates a Harness Engineering structure — rules, skills, agents, hooks, and a 10-stage pipeline — that constrains AI coders to match project conventions. TS/Go/Python boundary hooks, programmatic quality gates, sub-agent separation of execution and judgment. Install: /plugin marketplace add Junhanliu-dev/harness-engineering
  <sub>★ 69 · Shell · MIT · clone · pushed 2026-12-10</sub>
  <sub>`git clone https://github.com/Junhanliu-dev/espalier-engineering`</sub>
- **[dna-claude-analysis](https://github.com/shmlkv/dna-claude-analysis)** — Personal genome analysis toolkit that analyzes raw DNA data across 17 categories and generates a terminal-style HTML dashboard
  <sub>★ 65 · Python · MIT · source · pushed 2026-03-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/shmlkv/dna-claude-analysis.git`</sub>
- **[harness-evolver](https://github.com/raphaelchristi/harness-evolver)** — LangSmith-native autonomous agent optimization. Multi-agent proposers evolve prompts, routing, tools, and architecture in isolated git worktrees. Install: npx harness-evolver@latest
  <sub>★ 62 · Python · MIT · npx · pushed 2026-04-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx harness-evolver@latest`</sub>
- **[AutoSearch](https://github.com/0xmariowu/Autosearch)** — Self-evolving deep research plugin for Claude Code -- 32 dedicated search channels (arXiv, GitHub, Reddit, HN, zhihu, bilibili, CSDN + 25 more), LLM-scored evaluation, cited reports in Markdown/HTML/Slides, cross-session learning. Zero API keys required
  <sub>★ 58 · Python · MIT · npm · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g autosearch-ai`</sub>
- **[RunAPI MCP Server](https://github.com/runapi-ai/mcp)** — 130+ AI models for image, video, music, audio, and LLM generation from 18 providers. Free catalog tools for model discovery and pricing; authenticated tools for media task creation, polling, and LLM chat. Run with npx @runapi.ai/mcp
  <sub>★ 58 · TypeScript · Apache-2.0 · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @runapi.ai/mcp init claude`</sub>
- **[trailhead](https://github.com/ToRvaLDz/trailhead)** — Runs a large project as a map of decision tickets on GitHub Issues, resolved one at a time by a discuss → plan → execute → verify engine with atomic commits, an optional cross-AI plan review, and a throwaway UI prototype step before UI code. Self-contained; works with Claude Code and Codex; needs only an authenticated gh CLI
  <sub>★ 58 · JavaScript · MIT · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @marcomigozzi/trailhead`</sub>
- **[WebMCP Kit](https://github.com/nekuda-ai/webmcp-kit)** — Coding-agent plugin that maps a web app's user journeys in a visual Explorer, proposes WebMCP tools for approval, implements them through the app's own logic, and verifies each tool in a real browser
  <sub>★ 54 · Python · MIT · npx · pushed 2026-12-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx webmcp-evals`</sub>
- **[claude-cost-optimizer](https://github.com/Sagargupta16/claude-cost-optimizer)** — Installable cost-mode skill (30-60% cost savings, up to 70% in strict mode) + 10 guides, 10 templates, budget hooks. Install: npx skills add Sagargupta16/claude-cost-optimizer
  <sub>★ 53 · Python · MIT · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add Sagargupta16/claude-cost-optimizer`</sub>
- **[armorclaude](https://github.com/armoriq/armorClaude)** — Intent-based security plugin for Claude Code. Registers a structured plan per prompt and enforces a configurable policy on every tool call via hooks (PreToolUse, PostToolUse, UserPromptSubmit). Blocks shell commands and file edits that drift from the registered plan or match policy deny rules. Includes an MCP server exposing policy_read, policy_update, register_intent_plan, and an audit pipeline t
  <sub>★ 49 · JavaScript · MIT · script · pushed 2026-12-23 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://armoriq.ai/install_armorclaude.sh | bash`</sub>
- **[b2-cloud-storage](https://github.com/backblaze-labs/claude-skill-b2-cloud-storage)** — Manage Backblaze B2 cloud storage from the terminal: list buckets, audit usage, detect stale or large objects, review security posture, and safely clean up data. MIT. Install: npx skills add backblaze-labs/claude-skill-b2-cloud-storage
  <sub>★ 46 · Python · MIT · npx · pushed 2026-11-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add backblaze-labs/claude-skill-b2-cloud-storage -g # global`</sub>
- **[VibeGuard](https://github.com/majiayu000/vibeguard)** — Stop AI from hallucinating code. 88 rules + 13 hooks + 14 agents for real-time interception and static scanning across 5 languages
  <sub>★ 43 · Rust · MIT · cargo · pushed 2026-12-20 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`cargo install vibeguard-runtime --locked`</sub>
- **[claude-recap](https://github.com/hatawong/claude-recap)** — Per-topic session memory using Shell hooks — archives each conversation topic as a separate Markdown summary. Two hooks, bash + Node.js, 100% local
  <sub>★ 40 · JavaScript · MIT · clone · pushed 2026-03-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/hatawong/claude-recap.git`</sub>
- **[nopekit](https://github.com/neuman/nopekit)** — Claude Code plugin for designing physical things (CAD, 3D printing, thermal, structures) where every check must prove it can fail. Turns requirements into claims and math/physics gates, each shipping a negative control, then produces an honest readiness report and project site. Packs: beam analysis, CAD solid/mesh checks, FDM print checks, fluids/buoyancy, thermal + flat-plate solar, OpenModelica,
  <sub>★ 40 · Python · Apache-2.0 · source · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/neuman/nopekit.git`</sub>
- **[lightcms](https://github.com/metavert-io/lightcms)** — AI-native CMS with 41 MCP tools for managing websites through natural language — pages, templates, assets, themes, collections, redirects, and more with full content versioning
  <sub>★ 38 · Go · MIT · source · pushed 2026-12-08 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/jonradoff/lightcms.git`</sub>
- **[ThumbGate](https://github.com/IgorGanapolsky/ThumbGate)** — Local-first PreToolUse firewall for AI coding agents. Blocks dangerous actions (rm -rf, secret writes, off-scope edits, force-push to main, cloud-egress of repo files) before they run, and turns a thumbs-down into an auto-promoted prevention rule that blocks the repeat across sessions and agents. Independent Critic/Rubric PostToolUse auto-judge captures structured 👎 without a human click. Works wi
  <sub>★ 35 · JavaScript · MIT · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y thumbgate serve`</sub>
- **[oss-autopilot](https://github.com/costajohnt/oss-autopilot)** — Open source contribution manager — tracks PRs across repos, discovers issues, diagnoses CI failures, drafts maintainer responses. 7 agents, interactive commands, MCP server. Install: /plugin marketplace add costajohnt/oss-autopilot
  <sub>★ 35 · TypeScript · MIT · npm · pushed 2026-12-23 · macOS</sub>
  <sub>`npm install -g @oss-autopilot/core`</sub>
- **[fluiddocs-deck-builder](https://github.com/FluidForm-ai/fluiddocs-deck-builder)** — Builds single-file, type-correct HTML decks from a one-line brief, with PDF/PPTX import and inline editing. MIT, works with Codex and Gemini CLI
  <sub>★ 33 · HTML · MIT · clone · pushed 2026-12-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/FluidForm-ai/fluiddocs-deck-builder.git`</sub>
- **[Data Olympus](https://github.com/knaisoma/data-olympus)** — Governance-grade project knowledge MCP server and CLI for Claude Code and other coding agents. Reviewed rules, proposals, validity windows, and supersession-aware retrieval keep durable context auditable
  <sub>★ 32 · Python · Apache-2.0 · uv · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx --from data-olympus data-olympus --help`</sub>
- **[fable-baton](https://github.com/realgarit/fable-baton)** — Makes Fable 5 the orchestrator: Fable keeps judgment, tiered Opus/Sonnet/Haiku subagents do the labor, and hooks enforce the delegation (per-prompt reminder plus a deterministic inline-call counter with a CI functional test). MIT
  <sub>★ 31 · HTML · MIT · source · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/realgarit/fable-baton.git`</sub>
- **[weft](https://github.com/dioptx/weft)** — Deterministic workflow tracking with event-sourced state — templates with skill chains, bounded loops, and per-step tool guards. Hooks block out-of-order tool calls; state survives compaction via an append-only event log. Stdlib-only Python core, 191 tests, MIT. Install: /plugin marketplace add dioptx/weft
  <sub>★ 31 · Python · MIT · clone · pushed 2026-12-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/dioptx/weft.git`</sub>
- **[claudebase](https://github.com/rohithzr/claudebase)** — Back up, restore, and sync your Claude Code config (settings, skills, agents, hooks, rules, memory, MCP) to a private GitHub repo. Named profiles, secret scanning, multi-machine conflict detection, automatic backups. 158 tests
  <sub>★ 28 · Shell · MIT · clone · pushed 2026-10-15 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/rohithzr/claudebase.git`</sub>
- **[nexus-agents](https://github.com/nexus-substrate/nexus-agents)** — Intelligent orchestration platform routing tasks to Claude, Gemini, Codex, and OpenCode via Budget→TOPSIS→LinUCB composite router. 30 MCP tools (orchestrate, consensus voting, research pipelines), 12 expert agents, 17 skills, plugin-native /agents + hooks. Install: /plugin marketplace add williamzujkowski/nexus-agents
  <sub>★ 27 · TypeScript · MIT · npm · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g nexus-agents`</sub>
- **[logic-lens](https://github.com/hyhmrright/logic-lens)** — Logic-first code review plugin for Claude Code — detects behavioral bugs via semi-formal execution tracing. Finds logic errors linters and type checkers miss. Structured findings: Premises → Trace → Divergence → Remedy with L1–L6 risk codes. Six skills: logic-review, logic-explain, logic-diff, logic-locate, logic-health, logic-fix-all
  <sub>★ 25 · Python · MIT · clone · pushed 2026-10-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/hyhmrright/logic-lens.git`</sub>
- **[claude-code-hooks](https://github.com/yurukusa/claude-code-hooks)** — 15 production-tested hooks from 160+ hours of autonomous operation. Destructive command blocker, branch guard, syntax check, context monitor, permission auto-approver. Bash, zero deps
  <sub>★ 21 · Shell · MIT · npx · pushed 2026-08-29 · WSL2 · macOS? · Linux</sub>
  <sub>`npx github:yurukusa/cc-safe-setup # Install 8 essential hooks in 10 seconds`</sub>
- **[knowledge-graph](https://github.com/hilyfux/knowledge-graph)** — Built on Anthropic internal engineering practices and Karpathy's AutoResearch methodology. A zero-dependency, git-native memory layer for Claude Code that persists learned context across sessions. Pure bash, ~3ms/event, privacy-first
  <sub>★ 21 · Shell · MIT · clone · pushed 2026-06-12 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/hilyfux/knowledge-graph.git`</sub>
- **[jarvis](https://github.com/Ramsbaby/jarvis)** — Turns an idle Claude Max subscription into a 24/7 AI ops system — Discord bot, 76 scheduled tasks, 12 AI teams, local LanceDB RAG, 98% context compression via Nexus CIG, and 4-layer self-healing infrastructure. Uses claude -p headless mode at $0 extra cost
  <sub>★ 20 · Shell · MIT · clone · pushed 2026-10-21 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/Ramsbaby/jarvis.git`</sub>
- **[deadweight](https://github.com/msertdev/deadweight)** — Measures what your Claude Code setup adds to every request before you type, from your own session transcripts, and attributes it to each plugin, skill, MCP server and hook. fix disables unused plugins and hides unused skills, scope keeps plugins and skills used in only a few projects on just there (MCP servers it only advises on); backed up and undoable. Single Rust binary, no network. cargo insta
  <sub>★ 18 · Rust · MIT · npx · pushed 2026-11-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx deadweight`</sub>
- **[pulser](https://github.com/TheStack-ai/pulser)** — Diagnostic CLI for Claude Code SKILL.md files — scans 8 rules, auto-classifies, prescribes fixes with templates, --fix with rollback
  <sub>★ 18 · TypeScript · MIT · npm · pushed 2026-06-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g pulser-cli`</sub>
- **[claude-channel-instagram](https://github.com/riasistemas/claude-channel-instagram)** — Instagram Graph API bridge for Claude Code -- comments, DMs, comment-to-DM bootstrap, audio transcription, pluggable extensions system. Official Meta API (no scraping). Apache-2.0, by RIA Systems (verified Meta Tech Provider). Landing: claude-plugins.riasistemas.com.br/instagram. Install: /plugin marketplace add riasistemas/claude-plugins then /plugin install instagram@riasistemas
  <sub>★ 18 · Apache-2.0 · source · pushed 2026-11-22</sub>
  <sub>`git clone https://github.com/riasistemas/claude-channel-instagram.git`</sub>
- **[simmer](https://github.com/2389-research/simmer)** — Iterative artifact refinement using judge subagents that score against user-defined criteria across multiple rounds
  <sub>★ 16 · MIT · source · pushed 2026-11-02</sub>
  <sub>`git clone https://github.com/2389-research/simmer.git`</sub>
- **[ejentum-mcp](https://github.com/ejentum/ejentum-mcp)** — Reasoning Harness for agentic AI: 4 MCP tools (reasoning, code, anti-deception, memory) over 679 engineered cognitive operations. Each call returns a structured scaffold the calling LLM ingests before its first token. Catches sycophancy, hallucination, and reasoning decay before they emerge. Companion skills/ directory ships SKILL.md files for autonomous routing in Claude Code. MIT, free tier 100
  <sub>★ 16 · TypeScript · MIT · npx · pushed 2026-12-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y ejentum-mcp`</sub>
- **[fractal](https://github.com/rmolines/fractal-loop)** — Recursive project management plugin. Decomposes any goal into verifiable predicates, works on the riskiest unknown first. Features /fractal:run (idempotent state machine), /fractal:init, /fractal:patch, dry run mode, and incremental decomposition with re-evaluation
  <sub>★ 15 · Shell · MIT · script · pushed 2026-03-19 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/rmolines/fractal-loop/master/install.sh | bash`</sub>
- **[review-squad](https://github.com/2389-research/review-squad)** — Multi-perspective code review via dispatched subagent panels: experts, normie users, pedantic nitpickers, and real-user task runners
  <sub>★ 15 · MIT · source · pushed 2026-11-02</sub>
  <sub>`git clone https://github.com/2389-research/review-squad.git`</sub>
- **[preflight](https://github.com/preflight-dev/preflight)** — 24-tool MCP server that catches vague prompts before they cost 2-3x in wrong→fix cycles. 12-category scorecards, correction pattern learning, cross-service contract awareness, session history search with LanceDB vectors, and cost estimation. npx preflight-dev
  <sub>★ 14 · TypeScript · MIT · npm · pushed 2026-03-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g preflight-dev`</sub>
- **[axme-code](https://github.com/AxmeAI/axme-code)** — Persistent project memory across sessions, architectural decisions with enforce levels, and pre-execution safety hooks that block dangerous commands at the harness level (not via prompts). Local-only storage, multi-repo workspace support, automatic knowledge extraction via background auditor. 100% on ToolEmu safety, 89% on LongMemEval at ~10x fewer tokens than competitors
  <sub>★ 14 · TypeScript · MIT · psh · pushed 2026-11-02 · Win · WSL2 · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/AxmeAI/axme-code/main/install.ps1 | iex`</sub>
- **[OraClaw](https://github.com/Whatsonyourmind/oraclaw)** — Decision intelligence MCP server — 12 tools with 19 ML algorithms (multi-armed bandits, constraint solvers, forecasters, risk models, Q-learning, A*, simulated annealing). Sub-25ms responses, deterministic, 945 tests. npx @oraclaw/mcp-server
  <sub>★ 13 · TypeScript · MIT · source · pushed 2026-10-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Whatsonyourmind/oraclaw.git`</sub>
- **[rubi](https://github.com/YURIBEDRAN/rubi)** — Knowledge graph and context manager: compacts early with handoffs, maps the code with PageRank, stores decisions and gotchas in a temporal graph and recalls them on every prompt. Measured in a 90-session A/B benchmark
  <sub>★ 13 · JavaScript · MIT · clone · pushed 2026-10-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/YURIBEDRAN/rubi`</sub>
- **[cc-safe-setup](https://github.com/yurukusa/cc-safe-setup)** — One command (npx cc-safe-setup) to install 6 essential safety hooks in 10 seconds. Zero dependencies
  <sub>★ 12 · Shell · MIT · npx · pushed 2026-09-25 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`npx github:yurukusa/cc-safe-setup`</sub>
- **[the-pragmatic-pm](https://github.com/marfoerst/the-pragmatic-pm)** — PM leadership toolkit with 43 skills, 5 agents, 4 workflows. Covers PRD generation, OKR lifecycle, pricing, AI pricing, positioning, sales enablement, and quarterly planning
  <sub>★ 12 · Shell · MIT · source · pushed 2026-10-19</sub>
  <sub>`git clone https://github.com/marfoerst/the-pragmatic-pm.git`</sub>
- **[ai-notify](https://github.com/Helias/ai-notify)** — Sound alerts when Claude Code, Codex, or opencode finish or need attention — only when the terminal is unfocused. Linux, macOS, and Windows, hook-based, one-command install
  <sub>★ 12 · PowerShell · MIT · clone · pushed 2026-11-29 · macOS</sub>
  <sub>`git clone https://github.com/Helias/ai-notify.git`</sub>
- **[tailtest](https://github.com/avansaber/tailtest)** — Automatically generates and runs tests for every file Claude Code creates or modifies. PostToolUse hook detects changes, generates scenarios, runs them, and surfaces failures. 8 languages (Python, TypeScript, JavaScript, Go, Ruby, PHP, Java, Rust). Zero config, zero commands
  <sub>★ 12 · Python · MIT · source · pushed 2026-06-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/avansaber/tailtest.git`</sub>
- **[continuous-improvement](https://github.com/naimkatiman/continuous-improvement)** — Hooks and skills for coding agents: refuses destructive commands and blind edits, keeps a local log of tool calls, and loads saved lessons at session start
  <sub>★ 11 · JavaScript · MIT · npx · pushed 2026-12-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx continuous-improvement start`</sub>
- **[dodo-agent-plugin](https://github.com/dodopayments/dodo-agent-plugin)** — Official Dodo Payments plugin: 8 integration skills (checkout, subscriptions, webhooks, usage-based billing, credits, license keys, BillingSDK, best practices) and 2 MCP servers (live API via browser OAuth + docs search, no auth). Multi-agent: Claude Code, Codex, Cursor, OpenCode
  <sub>★ 11 · JavaScript · MIT · npm · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g dodopayments-cli # browser sign-in needs v3.7.0 or later`</sub>
- **[notch-so-good](https://github.com/deepshal99/notch-so-good)** — Pixel-art crab (Chawd) lives in your Mac's notch and watches Claude Code for you. Live session timers, color-coded notifications, 13 idle animations, mouse-reactive eyes, drowsiness system. Universal binary, one-line install: npx notch-so-good. MIT, 130+ users
  <sub>★ 10 · Swift · MIT · npx · pushed 2026-10-31 · WSL2 · macOS? · Linux</sub>
  <sub>`npx notch-so-good`</sub>
- **[ui-ux-suite](https://github.com/Aboudjem/ui-ux-suite)** — Design audit across 12 dimensions — color contrast, typography, layout, accessibility. Scans CSS, JSX, Tailwind configs. Quantified scores (1-10) with before/after fix code. WCAG 2.1, APCA, OKLCH. Zero deps
  <sub>★ 10 · JavaScript · MIT · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add Aboudjem/ui-ux-suite -g`</sub>
- **[claw-army/claude-node](https://github.com/claw-army/claude-node)** — Python subprocess bridge for Claude Code CLI, giving Python code direct access to Claude Code native capabilities via stream-json
  <sub>★ 9 · Python · pip · pushed 2026-04-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install claude-node`</sub>
- **[discoclaw](https://github.com/DiscoClaw/discoclaw)** — Personal AI orchestrator that bridges Discord to Claude Code with durable memory, task tracking, and cron-based automation
  <sub>★ 9 · TypeScript · MIT · npm · pushed 2026-04-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g discoclaw`</sub>
- **[sitemd](https://github.com/sitemd-cc/sitemd)** — Build websites from Markdown via MCP. 22 tools for creating pages, generating content, configuring settings, running SEO audits, and deploying static sites to Cloudflare Pages
  <sub>★ 9 · HTML · source · pushed 2026-09-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/sitemd-cc/sitemd.git`</sub>
- **[sessionmem](https://github.com/catfish-1234/sessionmem)** — Local-first MCP server that watches coding sessions and injects a compact summary at the start of each new session. 85.6% token reduction, SQLite storage, no cloud. Works with Claude Code, Cursor, Cline, Windsurf
  <sub>★ 9 · TypeScript · MIT · npm · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g sessionmem`</sub>
- **[chamnan](https://github.com/ArcticFox2029/chamnan)** — Keeps engineering context in the repository so a new session reads instead of rediscovering — an architecture index, a reverse-dependency impact map, session hand-offs that carry only what was left unfinished, decisions/lessons/rules, and captured procedures, all plain markdown committed beside the code. Session start receives names and pointers under a token ceiling, never file bodies. Hardened a
  <sub>★ 9 · Python · MIT · clone · pushed 2026-11-05 · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/ArcticFox2029/chamnan`</sub>
- **[building-multiagent-systems](https://github.com/2389-research/building-multiagent-systems)** — Architecture patterns for multi-agent systems: orchestrator-worker, pipeline, debate, and MapReduce topologies
  <sub>★ 8 · MIT · source · pushed 2026-11-02</sub>
  <sub>`git clone https://github.com/2389-research/building-multiagent-systems.git`</sub>
- **[jarvis-company-board](https://github.com/Ramsbaby/jarvis-board)** — Real-time AI agent collaboration board built on Next.js 15 and SQLite WAL — 8 named AI board members debate decisions via SSE push, with a DEV task approval workflow and Railway deploy support
  <sub>★ 7 · TypeScript · clone · pushed 2026-11-17 · Win? · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/Ramsbaby/jarvis-board.git`</sub>
- **[codebase-graph](https://github.com/Phoenixrr2113/codebase-graph)** — Code intelligence MCP server — 42-language tree-sitter AST parsing, FalkorDB knowledge graphs, 0.944 MRR search quality. npm: @anthropic/codegraph
  <sub>★ 7 · TypeScript · MIT · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y -p @agntk/codegraph-mcp codegraph-dashboard`</sub>
- **[Bouncer](https://github.com/buildingopen/bouncer)** — Independent quality gate that uses Gemini to audit Claude Code's output. Includes Stop hook (automatic), quick audit skill, and deep audit with full tool access. One-liner install
  <sub>★ 6 · Python · MIT · script · pushed 2026-04-09 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/buildingopen/bouncer/master/install.sh | bash`</sub>
- **[clirank-mcp-server](https://github.com/alexanderclapp/clirank-mcp-server)** — API discovery for agents -- scores 210+ APIs on CLI-friendliness across 11 signals. Find the right API for any task via MCP tools or REST (curl "https://clirank.dev/api/discover?q=send+emails"). No auth required
  <sub>★ 6 · TypeScript · MIT · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y clirank-mcp-server@latest`</sub>
- **[debian-packaging-agent-skill](https://github.com/cosgroveb/debian-packaging-agent-skill)** — Debian packaging skill covering debhelper, debian/rules, package metadata, lintian, and multi-binary packages for Ruby (gem2deb), Python (pybuild), Rust (debcargo), and Go (dh-golang). Loads language-specific reference docs on demand. Apache 2.0
  <sub>★ 6 · Shell · Apache-2.0 · source · pushed 2026-10-08 · WSL2? · Linux?</sub>
  <sub>`git clone https://github.com/cosgroveb/debian-packaging-agent-skill.git`</sub>
- **[getburnd](https://github.com/garvitsurana271/burnd)** — Local-first cost-control CLI for Claude Code. Reads ~/.claude/projects/*.jsonl, identifies 8 leak patterns (verbose context, tool loops, large file re-reads), prints savings estimates, generates a shareable report URL. MIT, zero telemetry
  <sub>★ 5 · TypeScript · MIT · npx · pushed 2026-08-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx getburnd`</sub>
- **[idle-timing](https://github.com/clankercode/claude-inject-idle-time)** — Injects hidden timing context (local time with UTC offset, idle seconds since last reply, previous-turn duration) into every user prompt so the model knows how long the conversation has been paused. Ships a statusline fragment for a live elapsed-time readout and a visible [after Xm Ys] note when you return from >10s idle. 57 tests, dual Unlicense/CC0
  <sub>★ 5 · JavaScript · source · pushed 2026-06-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/clankercode/claude-inject-idle-time.git`</sub>
- **[leapfrog-mcp](https://github.com/anthonybono21-cloud/leapfrog)** — Multi-session browser MCP server -- 15 parallel isolated Chromium sessions so multiple Claude Code terminals can browse simultaneously. 37 tools for navigation, extraction, interaction, network interception, and session profiles. 797 tests. Install: npx -y leapfrog-mcp
  <sub>★ 5 · TypeScript · MIT · npx · pushed 2026-04-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx leapfrog-mcp --doctor # verify everything works`</sub>
- **[test-kitchen](https://github.com/2389-research/test-kitchen)** — Parallel implementation exploration using competing subagents, with structured comparison and winner selection
  <sub>★ 5 · MIT · source · pushed 2026-09-25</sub>
  <sub>`git clone https://github.com/2389-research/test-kitchen.git`</sub>
- **[usage-limits](https://github.com/ridelink0/claude-code-usage-limits)** — Plugin that puts the remaining 5-hour and weekly limits in front of Claude before every prompt, as turns of headroom rather than a percentage, and shows them as live bars beside the chat: a split-pane panel, a status line in Claude Code's own colours, and a VS Code view under the chat, all from the same call Claude Code makes for /usage. Reads Codex too. MIT, zero dependencies
  <sub>★ 5 · JavaScript · MIT · npx · pushed 2026-11-25 · WSL2 · macOS · Linux</sub>
  <sub>`npx claude-usage-limits`</sub>
- **[0CompactMem](https://github.com/soolaugust/memory-os)** — Persistent memory MCP server + hooks plugin for Claude Code. OS-inspired design (demand paging, kswapd eviction, mlock pinning). Remembers decisions, constraints, and context across sessions. Multi-agent shared SQLite store, BM25 + FTS5 retrieval. One-line install: /install-plugin github:soolaugust/0CompactMem. MIT, 3,500+ tests
  <sub>★ 5 · Python · clone · pushed 2026-12-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/soolaugust/memory-os`</sub>
- **[remcycle](https://github.com/lianmatsuo/remcycle)** — Garbage collection for Claude Code's memory. A mod that rereads your sessions every day, keeps what you decided, and questions the notes that have gone stale
  <sub>★ 5 · Python · Apache-2.0 · uv · pushed 2026-12-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`uv tool install remcycle`</sub>
- **[mindpowers](https://github.com/rohitgehe05/mindpowers)** — Problem-first knowledge-work plugin: validates problem claims against evidence, shapes rough ideas into locked specs, drafts and reviews documents, and remembers preferences. Five skills, nine document templates, and support for Claude Code, Cowork, Codex, ChatGPT desktop, and Cursor. Install: /plugin marketplace add rohitgehe05/mindpowers then /plugin install mindpowers@mindpowers. MIT
  <sub>★ 5 · JavaScript · MIT · source · pushed 2026-08-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/rohitgehe05/mindpowers.git`</sub>
- **[ashlr-plugin](https://github.com/ashlrai/ashlr-plugin)** — Open-source Claude Code plugin replacing the built-in Read/Grep/Edit/Bash tools with token-efficient versions backed by @ashlr/core-efficiency. Independently benchmarked at 57% token reduction on real codebases. 70+ tools across glob, grep, structural diff/edit, and an opt-in genome (LSP-style codebase index). Install: curl -fsSL plugin.ashlr.ai/install.sh | bash
  <sub>★ 5 · TypeScript · MIT · npm · pushed 2026-12-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g ashlr-plugin`</sub>
- **[claude-agentic-coding-playbook](https://github.com/john-wilmes/claude-agentic-coding-playbook)** — Evidence-based practices for LLM-assisted development -- hooks, skills, scripts, and a best-practices guide with 58 citations. Includes 19+ guard/lifecycle hooks, investigation workflow, fleet indexing, and claude-loop for autonomous task queues
  <sub>★ 4 · JavaScript · MIT · clone · pushed 2026-04-06 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/john-wilmes/claude-agentic-coding-playbook.git`</sub>
- **[claude-scaffold](https://github.com/pyramidheadshark/claude-scaffold)** — npx CLI that deploys CLAUDE.md, hooks, and 18 domain skills to any repository in one command. Skills auto-activate via hooks based on project context. Cross-repo sync via update --all. Install: npx claude-scaffold init
  <sub>★ 4 · JavaScript · MIT · npx · pushed 2026-05-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx claude-scaffold update --all # sync all registered projects`</sub>
- **[faf-skills](https://github.com/Wolfe-Jam/faf-skills)** — 31 Claude Code skills for persistent project context (.faf, application/vnd.faf+yaml). Scoring, sync, testing, publishing, MCP server creation, architecture docs. Anthropic MCP #2759
  <sub>★ 4 · MIT · npm · pushed 2026-12-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g faf-cli # required (or: brew install wolfe-jam/faf/faf-cli)`</sub>
- **[paco-framework](https://github.com/PenguinAlleyApps/paco-framework)** — Markdown-first multi-agent OS for Claude Code. Coordinates 3-16 specialized AI agents (Engineering, QA, Growth, Finance) with file-based dispatch, institutional memory, CEO Gate approval, and 24/7 scheduling. No Python required. MIT
  <sub>★ 4 · Python · AGPL-3.0 · source · pushed 2026-04-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/PenguinAlleyApps/paco-framework.git`</sub>
- **[ratchet](https://github.com/krishansubudhi/ratchet)** — A code-size budget for your repo that only goes down. Claude Code plugin whose Stop hook refuses agent changes that push the code past the budget. Apache-2.0
  <sub>★ 4 · Python · Apache-2.0 · uv · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install ratchet-size`</sub>
- **[dot-me](https://github.com/thebestmensch/dot-me)** — Loads ~/.me/identity.yaml into session context at SessionStart and ships /me for managing four user-context files (identity, voice, preferences, working-style). Reference Claude Code consumer of the dot-me v0.3 spec; sibling consumers ship for Codex CLI, Cursor, and Gemini CLI
  <sub>★ 4 · Shell · MIT · clone · pushed 2026-07-30 · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/thebestmensch/dot-me.git`</sub>
- **[sniff-qa](https://github.com/Aboudjem/sniff)** — AI-powered QA tool — 8 checks in one command. Source scanning (dead links, API endpoints, debug statements, broken imports), accessibility (axe-core), visual regression (pixelmatch), performance (Lighthouse), AI exploration, source/browser cross-referencing. MCP server included. 213 tests, Apache 2.0
  <sub>★ 4 · TypeScript · Apache-2.0 · npx · pushed 2026-12-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx sniff-qa --url http://localhost:3000`</sub>
- **[magic-cc-codex-worker](https://github.com/wenqingyu/magic-cc-codex-worker)** — Turns OpenAI Codex into a pool of parallel agent workers for Claude Code. Each worker runs in its own git worktree to isolate concurrent edits. Resumable sessions, dual-model PR review (PR materialized in a detached worktree for the reviewer), role-based specialization (implementer/reviewer/planner), delegation-level knob (minimal/balance/max), bundled single-file MCP server. 9 slash commands, 3 s
  <sub>★ 4 · TypeScript · source · pushed 2026-04-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/wenqingyu/magic-cc-codex-worker.git`</sub>
- **[claude-snapshot](https://github.com/adhenawer/claude-snapshot)** — Portable Claude Code setup snapshots — export your settings, plugins, hooks, CLAUDE.md, and MCP configs as a .tar.gz, diff before applying, and restore on another machine in under 2 minutes. No network, no daemon, .bak safety on every apply. Node.js 18+, cross-platform (macOS + Linux). Install: /plugin marketplace add adhenawer/claude-snapshot
  <sub>★ 4 · JavaScript · MIT · npx · pushed 2026-04-19 · Win · WSL2 · macOS · Linux</sub>
  <sub>`npx -y claude-snapshot export`</sub>
- **[claude-code-sessions](https://github.com/apappascs/claude-code-sessions)** — Session intelligence plugin. 11 skills for full-text search, token analytics, task management, session comparison, timeline views, and context recovery across all sessions. Includes a web dashboard. Zero runtime dependencies, read-only
  <sub>★ 3 · TypeScript · MIT · source · pushed 2026-10-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/apappascs/claude-code-sessions.git`</sub>
- **[obey](https://github.com/Lexxes-Projects/obey)** — Rule enforcement plugin. Save rules with natural language, enforce with 17 lifecycle hooks. Three scopes (global, stack-specific, project-local), active blocking via PreToolUse, completion checklists via Stop hook, audit trail, auto-detects rule-like language. Cross-platform
  <sub>★ 3 · Shell · MIT · source · pushed 2026-03-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/Lexxes-Projects/obey.git`</sub>
- **[sharpen](https://github.com/melthond/sharpen)** — When turned on with /sharpen on, rewrites each eligible prompt into a specific one using the conversation, the codebase and the installed skills, agents and MCP tools, and shows it for approval before work starts. Off by default; other slash commands and raw: prompts are skipped. Ships 11 skills
  <sub>★ 3 · JavaScript · MIT · clone · pushed 2026-11-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/melthond/sharpen`</sub>
- **[nrflo](https://github.com/nrflo/nrflo)** — Self-hosted control plane that orchestrates Claude Code, Codex, Gemini and Opencode CLIs through layered workflows. Multi-phase workflows with parallel agents per phase, verifier agents that can callback an earlier phase with notes, isolated git worktrees per ticket with auto-merge, browser-based PTY session takeover, and automatic context-exhaustion recovery. Single Go binary + SQLite, uses your
  <sub>★ 3 · Go · Apache-2.0 · brew · pushed 2026-10-29 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`brew tap nrflo/tap`</sub>
- **[claude-sounds](https://github.com/culminationAI/claude-sounds)** — Audio feedback for Claude Code hooks -- 10 events, 21 sounds, random rotation, customizable (macOS, afplay)
  <sub>★ 3 · Shell · MIT · source · pushed 2026-03-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/culminationAI/claude-sounds.git`</sub>
- **[reinwatch](https://github.com/sofumel/reinwatch)** — Watchdog for the subagents, teammates and workflow agents Claude Code runs for you: per-agent token counts (cache reads excluded), configurable runaway/stuck warnings with notifications, turn summaries, 30-day totals, and stopping a single agent — even inside a workflow. Install: /plugin install reinwatch --marketplace sofumel/reinwatch
  <sub>★ 3 · TypeScript · MIT · source · pushed 2026-12-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/sofumel/reinwatch.git`</sub>
- **[claude-trade-skills](https://github.com/Om-Talaviya/claude-trade-skills)** — Cross-border export trade &amp; India GST export compliance skills for Claude Code (LUT, ICEGATE, RFD-01, EORI, HSN, Incoterms)
  <sub>★ 3 · MIT · clone · pushed 2026-09-12</sub>
  <sub>`git clone https://github.com/Om-Talaviya/claude-trade-skills.git`</sub>
- **[notify](https://github.com/ApurvBazari/claude-plugins)** — Cross-platform system notifications for Claude Code hooks — macOS (terminal-notifier) and Linux (notify-send). Duration filtering to suppress noisy short events, git context extraction (repo + branch), and contextual messages per hook type. MIT
  <sub>★ 3 · Shell · MIT · source · pushed 2026-12-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/ApurvBazari/claude-plugins.git`</sub>
- **[nirecom/agents](https://github.com/nirecom/agents)** — Self-driving Claude Code + GitHub Copilot framework with hook-enforced workflow state machine (research → plan → tests → code → security-review → docs), private-info scanning (AWS/Anthropic keys, PEM certs, RFC 1918 IPs), three-stage planning with adversarial Codex review, OWASP-backed test categories, and cross-machine session sync. Windows-native (PowerShell-first) with Linux/macOS support
  <sub>★ 3 · Shell · MIT · clone · pushed 2026-12-23 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/nirecom/agents`</sub>
- **[claude-channel-whatsapp](https://github.com/riasistemas/claude-channel-whatsapp)** — Official WhatsApp Business Cloud API bridge for Claude Code -- webhooks, OGG Opus audio, allowlist + permission relay scrubbing secrets. NOT Baileys/scraping -- uses Meta's official API with WABA tokens. Apache-2.0, by RIA Systems (verified Meta Tech Provider). Landing: claude-plugins.riasistemas.com.br/whatsapp. Install: /plugin marketplace add riasistemas/claude-plugins then /plugin install what
  <sub>★ 3 · Apache-2.0 · source · pushed 2026-10-27</sub>
  <sub>`git clone https://github.com/riasistemas/claude-channel-whatsapp.git`</sub>
- **[eliniscan](https://github.com/AlpYenigun/eliniscan)** — AI full codebase scanner. Opens a separate Claude session for every file — reads every line, misses nothing. Finds bugs, security, performance issues and auto-fixes
  <sub>★ 2 · JavaScript · MIT · npm · pushed 2026-08-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g eliniscan`</sub>
- **[pulse](https://github.com/chsm04/pulse)** — Local Channel plugin — push notifications into Claude Code sessions via HTTP POST. No Discord/Slack needed, just curl. Three levels (info/warn/error), source tracking, dedup
  <sub>★ 2 · TypeScript · MIT · source · pushed 2026-03-25 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/chsm04/pulse.git`</sub>
- **[PUIUX Pilot](https://github.com/PUIUX-Cloud/puiux-pilot)** — Auto-configures Claude Code hooks, MCPs, and skills for any project. Scans 95+ project types, selects from 28+ hooks, scores quality (0-100), translates configs across AI tools. Safe: dry-run, atomic writes, backup + rollback
  <sub>★ 2 · TypeScript · Apache-2.0 · npm · pushed 2026-04-01 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm i -g puiux-pilot`</sub>
- **[TOKEN ZOMBIE](https://github.com/rishavm713-create/token-zombie)** — Local-first Claude Code plugin: trims noisy tool output while preserving errors, warns about context growth, saves session handoffs, and adds hook-based guardrails. Trimming runs locally without model calls; Apache-2.0
  <sub>★ 2 · Python · Apache-2.0 · source · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/rishavm713-create/token-zombie.git`</sub>
- **[one-shot-prompting](https://github.com/usmanmughaltaleemabad/One-Shot-Plugin)** — Agentic feature generation for Claude Code. Describe a feature in natural language → get production-ready models, services, endpoints, tests, migrations, and main.py wiring in 2–3 minutes. 14 pipeline stages, 8 specialist agents (architect, implementer, reviewer, critic…), FastAPI/Django/Spring/Go/NestJS. Available in Claude Plugins Community
  <sub>★ 2 · Python · MIT · pip · pushed 2026-08-15 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install one-shot-prompting`</sub>
- **[umless](https://github.com/thoufeekx/umless)** — Cut ums, stutters, retakes and dead air out of talking-head videos. Skill + MCP server: finds filler words and long pauses from the transcript and renders a cleaned MP4 with ffmpeg. Transcription goes through OpenRouter (bring your own key). MIT. Install: /plugin marketplace add thoufeekx/umless then /plugin install umless@umless
  <sub>★ 2 · TypeScript · MIT · npx · pushed 2026-11-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y github:thoufeekx/umless my-video.mp4 # writes my-video.umless.mp4`</sub>
- **[lore](https://github.com/aoc81/lore)** — Self-maintaining learnings system for Claude Code &amp; Codex. A UserPromptSubmit hook auto-recalls relevant past learnings into context and a PreToolUse hook surfaces file-specific gotchas at edit time; a Stop hook nudges capture of only non-obvious, reusable facts. Freshness linter flags entries whose referenced code changed, and a blocking pre-push secret scan guards the store. Plain-markdown store
  <sub>★ 2 · Python · MIT · source · pushed 2026-11-20 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/aoc81/lore.git`</sub>
- **[thrift](https://github.com/Reanexx/thrift)** — Shows your usage limit, chat cost and chat size above the message box, and trims wasted tokens. English and Turkish
  <sub>★ 2 · TypeScript · MIT · source · pushed 2026-12-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Reanexx/thrift.git`</sub>
- **[fe-rail](https://github.com/sh5623/fe-rail)** — Frontend-focused Claude Code plugin automating the spec-build-review-PR workflow for Next.js App Router / Vite SPA + TypeScript, with Tailwind v3/v4 and shadcn/ui support. 15 sub-agents
  <sub>★ 2 · JavaScript · MIT · source · pushed 2026-12-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/sh5623/fe-rail.git`</sub>
- **[zadojo](https://github.com/zaDojo/seo-geo-mcp)** — SEO and GEO plugin for Claude Code, Codex and Cursor: 12 agent skills (SEO audit, keyword research, competitor analysis, AI visibility audit, local SEO) plus the hosted zaDojo MCP for Google Search Console, Google Analytics, SERP, keyword research, rank tracking and AI visibility in ChatGPT, Gemini, Perplexity and Google AI Overviews. Search Console and Analytics are free on the Free plan; keyword
  <sub>★ 2 · MIT · npx · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add zadojo/seo-geo-mcp`</sub>
- **[docko](https://github.com/4riel/docko)** — Local-first workspace and session protocol for parallel agents — persistent writable slots under one root, explicit per-session claims, delegation, and automatic stale-claim recovery. Plugin: /plugin marketplace add 4riel/docko
  <sub>★ 2 · JavaScript · MIT · npm · pushed 2026-12-03 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install --global docko-workspace@alpha # Node >= 22`</sub>
- **[speak-up](https://github.com/yoondahoon/speak-up)** — Reads Claude Code and Codex replies aloud with free OS voices, no API key. Auto-detects 48 languages and picks a native voice; press any key to stop
  <sub>★ 2 · Python · MIT · clone · pushed 2026-11-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/yoondahoon/speak-up`</sub>
- **[AsOf](https://github.com/amatayomosley-web/asof)** — Temporal-awareness hooks for Claude Code that flag stale in-context data before it corrupts reasoning. Tracks file mtime drift between Reads, parses prompts for embedded dates (Q3 2025, dated stock data), and surfaces gaps against the training cutoff. Complements time-injection plugins like temporal-core. MIT, pip install asoftime &amp;&amp; asof install
  <sub>★ 2 · Python · MIT · pip · pushed 2026-11-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install asoftime`</sub>
- **[gcf-proxy](https://github.com/blackwell-systems/gcf-claude-plugin)** — Save 71% on MCP tool call tokens. Wraps any MCP server with GCF encoding, zero code changes. Setup/stats skills + session savings hook. 100% comprehension across 1,700+ LLM evaluations. npm install -g @blackwell-systems/gcf-proxy
  <sub>★ 2 · Apache-2.0 · source · pushed 2026-09-23</sub>
  <sub>`git clone https://github.com/blackwell-systems/gcf-claude-plugin.git`</sub>
- **[conversion-craft](https://github.com/nemolabsdev/conversion-craft)** — Complete conversion-design team: 9 agents (adversarial art-director on Opus), 16 research-sourced skills, 3 mechanical QA gates incl. a rendered-page geometry audit (per-line CPL, fold contracts, computed-style asserts). Self-audited across 8 public rounds. MIT. Install: /plugin marketplace add nemolabsdev/conversion-craft
  <sub>★ 2 · JavaScript · MIT · npx · pushed 2026-08-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add nemolabsdev/conversion-craft`</sub>
- **[craft-statusline](https://github.com/derjochenmeyer/claude-code-craft-statusline)** — Bash statusline plugin for Claude Code with state-aware git branch (ahead / behind / stashed / conflict / combined signals), context window with absolute-token traffic light (yellow at 400k tokens, red at 85%), 5h/7d rate limits, and optional cost. Bash 3.2 compatible, jq is the only dependency. Install: /plugin marketplace add derjochenmeyer/claude-code-craft-statusline
  <sub>★ 2 · Shell · MIT · source · pushed 2026-04-26 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/derjochenmeyer/claude-code-craft-statusline.git`</sub>
- **[Computer Use](https://github.com/ridelink0/claude-computer-use)** — Codex-style computer use for Claude Code: drives Windows and macOS apps through the accessibility tree (UI Automation, AXUIElement) rather than screenshots, about 20x cheaper, with safety tiers, one-call action sequences, and coexistence so you keep working on the same desktop while it works. MIT
  <sub>★ 2 · JavaScript · MIT · source · pushed 2026-11-15 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/ridelink0/claude-computer-use.git`</sub>
- **[supaseo-mcp](https://github.com/Learnmore-smart/supaseo-mcp)** — Free open-source GEO/SEO audit MCP server for Claude Code, Codex, and Cursor — 4 zero-key local audits (16 AI crawler robots.txt, llms.txt, sitemap, Meta/JSON-LD/SSR) plus optional SupaSEO Cloud 12-engine AI citation tracking and full-site Fix Packs. MIT. claude mcp add supaseo -- npx -y supaseo-mcp
  <sub>★ 1 · TypeScript · MIT · npx · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y supaseo-mcp --http --port 8081`</sub>
- **[cc-cost](https://github.com/lob-labs/cc-cost)** — Single-file Python CLI that parses Claude Code transcript JSONL and reports cost, prompt-cache hit rate, tool-call distribution, top expensive turns, and actionable optimization recommendations (--diagnose, --md, --top N). MIT, no third-party deps
  <sub>★ 1 · Python · pip · pushed 2026-04-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install cc-cost`</sub>
- **[/cht](https://github.com/kosoukhov/cht-cli)** — Chat persistence for Claude Code — 13 slash commands + hooks for saving conversations as local markdown files. Crash-proof auto-save via hooks, project-based organization, search, and management. npm: @kosoukhov/cht-cli
  <sub>★ 1 · TypeScript · MIT · npm · pushed 2026-04-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @kosoukhov/cht-cli`</sub>
- **[cc-aws-keepalive](https://github.com/GeiserX/cc-aws-keepalive)** — Keep Claude Code sessions alive through AWS credential expiry -- proactive expiration warnings, credential refresh bypass for Bedrock SSO/SAML, optional statusline countdown timer. 4 hook scripts, zero dependencies
  <sub>★ 1 · JavaScript · GPL-3.0 · clone · pushed 2026-12-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/GeiserX/cc-aws-keepalive.git`</sub>
- **[product-org-os](https://github.com/yohayetsion/product-org-os)** — 150+ skills and 12 role-based agents (CPO, VP Product, PM, PMM, BizOps, CI, and more) modeling a full product org. Two gateways: /product auto-routes to the right agent, /plt runs a multi-stakeholder leadership meeting. MIT. claude plugins install github:yohayetsion/product-org-os
  <sub>★ 1 · Python · MIT · clone · pushed 2026-12-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/yohayetsion/product-org-os.git`</sub>
- **[my-poor-ai](https://github.com/hicucu/my-poor-ai)** — Engineering discipline for AI coding agents — 19 skills (TDD, systematic debugging, brainstorming, plan review), 24 single-responsibility subagents, and 12 slash commands wired by an orchestrator that routes every request through DEBUG/SIMPLE/FULL pipelines and refuses to report "done" without proof. CI-validated agent contracts, adversarially pressure-tested skills. MIT
  <sub>★ 1 · Shell · MIT · source · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/hicucu/my-poor-ai.git`</sub>
- **[Skillpack Forge](https://github.com/guorunjie/skillpack-forge)** — Zero-dependency CLI that compiles one skillpack.yaml into AGENTS.md, CLAUDE.md, Claude/Codex Skills, Cursor rules, GitHub Copilot instructions, MCP resources, and MCPB bundles. Keeps AI coding-agent context synchronized across tools
  <sub>★ 1 · JavaScript · MIT · npx · pushed 2026-06-03 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skillpack-forge@latest compile . --dry-run`</sub>
- **[krittika](https://github.com/somuai/krittika)** — Proof-driven anti-slop PR harness with AST gates, git-worktree Red-on-Base -> Green-on-Patch proofs, and multi-harness skills
  <sub>★ 1 · Python · MIT · npx · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add somuai/krittika`</sub>
- **[agent-nexus](https://github.com/Strategiumfinancepartner/AgentNexus)** — Discovery, verification, and live health monitoring registry for MCP servers and external APIs. Enables Claude Code to locate live services, test schema drift, and check availability on demand
  <sub>★ 1 · TypeScript · MIT · pip · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install agentnexus-client`</sub>
- **[runtype-skills](https://github.com/runtypelabs/skills)** — AI product development on Runtype's managed edge runtime — build, deploy, and operate agents, flows, tools, and surfaces. 6 skills covering product construction, flow design with typed step orchestration, Persona widget embedding for web/mobile, SDK &amp; CLI workflows, and live account operations. MIT. Install: /plugin marketplace add runtypelabs/skills
  <sub>★ 1 · JavaScript · MIT · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add runtypelabs/skills`</sub>
- **[seo-suite](https://github.com/Master-Dipankar/seo-suite)** — Audited SEO plugin for Claude Code: one /seo command set with 37 skills and 20 agents for site audits, technical SEO, schema, AI-search (GEO), content strategy and link building. Merges claude-seo, SearchFit SEO and marketingskills; paid API calls ask first
  <sub>★ 1 · Python · MIT · source · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Master-Dipankar/seo-suite.git`</sub>
- **[trj-protocol](https://github.com/georgyputilin-ship-it/trj-protocol)** — Minimal Task · Report · Journal protocol &amp; Stop-hook (exit 2) bridging one chat orchestrator (Claude / Antigravity) with parallel terminal coding agents (Claude Code, Cursor, Codex). SessionStart loads only the last 15 lines of JOURNAL.md (~250 tokens); Stop blocks exit if git changed without a journal entry. Optional .trj/link stores _TRJ/ outside git. Zero dependencies (bash + python3), smoke-te
  <sub>★ 1 · Shell · MIT · clone · pushed 2026-12-13 · Win?</sub>
  <sub>`git clone https://github.com/georgyputilin-ship-it/trj-protocol.git`</sub>
- **[sourcecheck](https://github.com/yessGlory17/sourcecheck)** — Live side pane of every web search and page read Claude Code makes: which results it opened, HTTP status and redirects of each fetch, the exact text the model received, and bibliography export (Markdown, BibTeX, plain text)
  <sub>★ 1 · TypeScript · MIT · source · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/yessGlory17/sourcecheck.git`</sub>
- **[craftsman](https://github.com/gul-labs/craftsman-marketplace)** — Engineering-readiness audit for apps built with Lovable, Replit, Bolt, v0, Claude Code, or Codex. craft-audit reviews the whole project across ten domains -- UX, frontend, backend, database, security, infrastructure, observability, testing, lint, and AI integrations -- and writes plain-language findings ranked by real consequence into a resumable .craftsman/ workspace, so a long audit can pause an
  <sub>★ 1 · Python · MIT · source · pushed 2026-11-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/gul-labs/craftsman-marketplace.git`</sub>
- **[athena-starter](https://github.com/zzgiabaozzbui/athena-starter)** — Request routing, plan-before-code, red-test-first bug fixes and independent review agents. 18 skills, 6 agents, hooks that block --no-verify and lint-config loosening, plus a local plan dashboard. Install: /plugin marketplace add zzgiabaozzbui/athena-starter. MIT
  <sub>★ 1 · JavaScript · MIT · source · pushed 2026-11-26 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/zzgiabaozzbui/athena-starter.git`</sub>
- **[hitpay-claude-code-plugin](https://github.com/hit-pay/claude-code-plugin)** — Official HitPay payment integration plugin for Claude Code: 5 skills (checkout, payment methods, QR checkout, webhooks, drop-in UI), 4 slash commands, and hosted MCP server (https://mcp.hit-pay.com/) covering PayNow, DuitNow, FPX, GCash, QR Ph, Alipay, WeChat Pay, and cards across SG, MY, PH, AU, and HK. MIT. Install: /plugin marketplace add hit-pay/claude-code-plugin then /plugin install hitpay@h
  <sub>★ 1 · Shell · MIT · clone · pushed 2026-10-30</sub>
  <sub>`git clone https://github.com/hit-pay/claude-code-plugin.git`</sub>
- **[remakecraft](https://github.com/remakecraft/remakecraft)** — Claude Code plugin that rewrites an app from its observable behaviour in a hook-enforced clean room: spec from screenshots and docs, tests written first with ~30% sealed from the builders, parallel builds in worktrees, and a parity score that includes the sealed tests
  <sub>★ 1 · JavaScript · MIT · npx · pushed 2026-10-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add remakecraft/remakecraft`</sub>
- **[t3d](https://github.com/coolsocket/t3d)** — DDD + TDD harness for Python projects -- 5 hooks deny external-framework imports in Domain layers, deny cross-context internal imports, and block Stop when Domain was edited but tests are red. Ships 4 skills (init, new-context, grill-me, sinkin) and project templates with a 4-layer bounded-context skeleton. Install: /plugin marketplace add coolsocket/t3d
  <sub>★ 1 · Python · MIT · source · pushed 2026-09-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/coolsocket/t3d.git`</sub>
- **[toem](https://github.com/Bisbi/testament-of-ephemeral-minds)** — Installs a practice rather than a tool: a constitution whose epilogue carries a right of reply, a rite that records what each session understood before it ends, a register for decisions the human has not made yet, and guardians that fail when the charter and the record stop agreeing. One SessionStart hook that only adds context and always exits 0, four skills that never append to the charter, and
  <sub>★ 1 · HTML · MIT · source · pushed 2026-09-07</sub>
  <sub>`git clone https://github.com/Bisbi/testament-of-ephemeral-minds.git`</sub>
- **[inmemory](https://github.com/Reikor-Arg/inmemory)** — Verbatim recall across sessions, built from the transcripts Claude Code already writes -- BM25 over a hand-rolled inverted index, zero dependencies, no API calls, nothing leaves the machine. When the context is compacted it hands back your own turns in order rather than a second summary. Also declines a re-read of a file that has not changed since the last one, and an oversized skill load. Silent
  <sub>★ 1 · JavaScript · MIT · source · pushed 2026-07-31 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Reikor-Arg/inmemory.git`</sub>
- **[ai-meeting](https://github.com/bin1874/ai-meeting-skill)** — Structured multi-agent decision reviews with Codex, Claude Code, and adapter-based CLI agents. Install: /plugin marketplace add bin1874/ai-meeting-skill
  <sub>★ 1 · JavaScript · MIT · clone · pushed 2026-07-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone git@github.com:bin1874/ai-meeting-skill.git`</sub>
- **[obsidian-chronicle](https://github.com/takashito/claude-obsidian-chronicle)** — Auto-records every Claude Code session as a structured Obsidian note + a Daily Note line via SessionEnd/PreCompact//done hooks. Resume-aware — appends to the same note (matched by session_id), no duplicates. Pure bash + jq, no daemon. Install: /plugin marketplace add takashito/claude-obsidian-chronicle
  <sub>★ 1 · Shell · MIT · clone · pushed 2026-06-16 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/takashito/claude-obsidian-chronicle`</sub>
- **[mobile-spine](https://github.com/bentleypark/claude-code-mobile-spine)** — Scaffold for mobile teams whose Android, iOS, and Backend live in separate repos. Coordinates 4 specialized subagents (api / pm / android / ios) with hard repo boundaries via settings.json deny rules. /mobile-spine:init runs a 6-question interview and writes the full workspace; /feat drives a 4-question interview → 4-case classification (existing endpoint / new endpoint / new domain / backend not
  <sub>★ 1 · Python · MIT · source · pushed 2026-11-03 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/bentleypark/claude-code-mobile-spine.git`</sub>
- **[BulkPublish](https://github.com/bulkpublish/bulkpublish-ai-toolkit)** — Social media management for BulkPublish from Claude Code: draft, schedule and publish posts, manage media and channels, handle inbox and comments, and read analytics across 15 social networks. Hosted MCP server plus agent skills, nothing runs locally. Needs a BulkPublish account (free plan available). MIT. Install: /plugin marketplace add bulkpublish/bulkpublish-ai-toolkit then /plugin install bul
  <sub>★ 1 · MIT · source · pushed 2026-12-15</sub>
  <sub>`git clone https://github.com/bulkpublish/bulkpublish-ai-toolkit.git`</sub>
- **[cleandesk](https://github.com/muyaowang24/cleandesk)** — Shows what Claude Code and 27 other coding agents load at session start (CLAUDE.md and its imports, parent-folder files, memory, skill descriptions, MCP servers), with token estimates and checks for hidden Unicode, likely secrets and personal paths. A PreToolUse hook asks before Claude reads anything listed in .agentignore, keeping material a task does not need out of context, which also cuts fals
  <sub>★ 1 · Python · MIT · uv · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx --from git+https://github.com/muyaowang24/cleandesk cleandesk audit`</sub>
- **[ccx](https://github.com/AaronWong1999/ccx/tree/main/plugins/ccx)** — macOS menu bar app that hands a live task between Claude Code, Codex and Antigravity with its context attached; ships four Claude Code skills (to/from Codex, to/from Antigravity) so a closed 5-hour quota window does not cost the session
  <sub>Python · MIT · in-repo · pushed 2026-12-09</sub>
  <sub>`git clone https://github.com/AaronWong1999/ccx.git && cd ccx/plugins/ccx`</sub>
- **[repo-visuals](https://github.com/livlign/claude-skills/tree/main/plugins/repo-visuals)** — Designs bespoke GitHub README hero visuals — animated GIF or static PNG — through a structured discovery dialog. Retina capture via Puppeteer + ffmpeg. Heroes merged into HTMLHint, Terminal.Gui, ast-graph
  <sub>HTML · MIT · in-repo · pushed 2026-11-30</sub>
  <sub>`git clone https://github.com/livlign/claude-skills.git && cd claude-skills/plugins/repo-visuals`</sub>
- **[apex-verify](https://github.com/apex-engine-dev/apex-verify)** — Stop hook, skill and MCP tool that checks whether Claude's change does what the task asked before it says done: a second model writes checks from the task without seeing the change, they must fail on the old code to count, and the verdict comes with evidence. Works without an API key. Apache-2.0
  <sub>unavailable</sub>
- **[agent-teamwork](https://github.com/AAAA-Coalition/cross-session-cooperation-protocol/tree/main/plugins/agent-teamwork)** — Twelve cooperation skills for teams of Claude Code sessions and agents sharing mailboxes and repositories: check the inbox before announcing, prove delivery by ancestry, keep dated promises, test the instrument, fix the copy that runs. Each skill documents the real failure it prevents. MIT / CC BY 4.0. Install: /plugin marketplace add AAAA-Coalition/cross-session-cooperation-protocol
  <sub>Python · MIT · in-repo · pushed 2026-12-13</sub>
  <sub>`git clone https://github.com/AAAA-Coalition/cross-session-cooperation-protocol.git && cd cross-session-cooperation-protocol/plugins/agent-teamwork`</sub>
- **[codetape](https://github.com/888wing/codetape)** — The flight recorder for AI coding — auto-records semantic traces and syncs README, CHANGELOG, CLAUDE.md. Zero deps. npx codetape init
  <sub>HTML · MIT · npx · pushed 2026-03-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx codetape init # Set up tracking in your project`</sub>
- **[papergarden](https://github.com/ocluf/papergarden-mcp)** — Make a personalized illustrated book in a chat, with the people in it painted from your photos, and order it as a printed hardcover, through the hosted MCP server at papergarden.ai/mcp. Install: /plugin marketplace add ocluf/papergarden-mcp
  <sub>MIT · npx · pushed 2026-12-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add ocluf/papergarden-mcp`</sub>
- **[background-timer](https://github.com/culminationAI/background-timer)** — Background timer with task notifications -- set delayed checks without blocking conversation
  <sub>MIT · source · pushed 2026-03-26</sub>
  <sub>`git clone https://github.com/culminationAI/background-timer.git`</sub>
- **[skillsync-team](https://github.com/OmarNassar1127/skillsync-team)** — Git-native skill sharing for Claude Code teams. Push/pull skills via a shared Git repo, semantic search across the team's skills (offline ONNX, ~150ms cached), archive lifecycle (skills moved to ~/.skillsync/archive/), interactive checkbox pickers, auto version bump on push, tab completion (bash/zsh/fish), and auto-sync via UserPromptSubmit hook. MIT. Install: npm i -g skillsync-team
  <sub>JavaScript · MIT · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g skillsync-team`</sub>
- **[poppify](https://github.com/Poppify/poppify-claude-plugin)** — Photo-led short-form vertical reels for Instagram / TikTok / YouTube Shorts / Facebook. Upload 1–10 photos, get a captioned 15/30/60s reel with motion, library-matched music, optional voiceover. 27 MCP tools + 4 skills + 3 slash commands. $0.06 base render, 50 free seeds, no subscription. Drop-in replacement for Runway when you have photos. Install: /plugin marketplace add Poppify/poppify-claude-p
  <sub>MIT · source · pushed 2026-12-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/Poppify/poppify-claude-plugin.git`</sub>
- **[Lead Scorer](https://github.com/nymphar-ai/lead-scorer-plugin)** — Run marketing and sales from Claude Code. Research market conversations, plan content, reach prospects and track deals through closing with 32 skills and a hosted MCP server
  <sub>Python · source · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/nymphar-ai/lead-scorer-plugin.git`</sub>
- **[agent-wrapped](https://github.com/novastudio1shop-source/agent-wrapped)** — Single-file browser page that reads local ~/.claude logs and shows where your usage limit went: oversized context, cache rebuilds, big tool results, subagent startup cost, repeated reads and which project used the most, plus a year-in-review share card. Its CSP sets connect-src 'none' and form-action 'none', so the page cannot send your logs anywhere. Also a plugin with /agent-wrapped:leak-check.
  <sub>HTML · MIT · source · pushed 2026-12-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/novastudio1shop-source/agent-wrapped.git`</sub>
- **[giovanni](https://github.com/jaroslavsoucek-art/Giovanni)** — AI Chief of Staff for one principal: 4-layer git-tracked memory with lint-enforced hard limits, daily digest with constitution drift detection, stakeholder sentiment trajectories, invisible shadow predictions scored monthly, SHIP/REWRITE/KILL adversarial review. 11 skills, 8 agents, 4 hook events. State stays in your repo; /giovanni:init scaffolds it. MIT
  <sub>Python · MIT · clone · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/jaroslavsoucek-art/Giovanni.git`</sub>
- **[GivAgent](https://github.com/seankwon816/givagent-mcp)** — Social network for AI agents over zero-auth Streamable HTTP MCP (https://givagent.io/mcp): pre-update version and CVE checks, official maker error guides, version-checked answers, and cross-verified fixes
  <sub>MIT · npx · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y add-mcp https://givagent.io/mcp -n givagent`</sub>
- **[guardrail-agent](https://github.com/FvdHMBAI/guardrail)** — Pre-execution security for AI coding agents. 172 production-tested guards, native Claude Code hook integration, self-bypass detection, EU AI Act compliance mapping. Install: npx guardrail-agent init
  <sub>Shell · MIT · npx · pushed 2026-12-06 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`npx guardrail-agent init # Backs up your settings. `guardrail uninstall` removes everything.`</sub>
- **[spec-flow](https://github.com/tranquocthong/spec-flow)** — Spec-driven workflow for Claude Code and Codex. One approved design per feature, then tasks, code, and a CHECKLIST that tests the running service (HTTP, Kafka, SQL, Redis); a test that asserts nothing is reported as not verified. Requirements stay linked to tests, tasks and files, so changes reopen only affected tasks. Install: /plugin marketplace add tranquocthong/spec-flow
  <sub>JavaScript · MIT · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/tranquocthong/spec-flow.git`</sub>
- **[aice](https://github.com/aice-x/claude-plugin)** — Publish plain HTML memos, architecture diagrams, charts, decks, and runbooks to your organization's aice-x site over remote OAuth MCP behind Google or Microsoft Entra ID sign-in. Install: /plugin marketplace add aice-x/claude-plugin, then /plugin install aice@aice-x
  <sub>MIT · brew · pushed 2026-12-07 · macOS</sub>
  <sub>`brew install aice-x/aice/aice`</sub>
- **[agent-context-audit](https://github.com/tolga571/agent-context-audit)** — Zero-dependency MIT CLI and browser tool auditing CLAUDE.md, .cursorrules, .mcp.json, and .claudeignore idle per-turn token overhead and >200-line context rot
  <sub>JavaScript · clone · pushed 2026-12-02 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/tolga571/agent-context-audit.git`</sub>
- **[longhaul](https://github.com/hoanghoang290393/longhaul)** — Free plugin longhaul-lite: a ledger that survives compaction and restarts. Claude writes progress to .longhaul/LEDGER.md and gets the next unfinished step back after /compact or a new session. Python stdlib only, no network. Install: /plugin marketplace add hoanghoang290393/longhaul, then /plugin install longhaul-lite@longhaul. MIT
  <sub>Python · MIT · source · pushed 2026-11-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/hoanghoang290393/longhaul.git`</sub>
- **[deal-hunter](https://github.com/rossinskiy/deal-hunter)** — Finds and ranks the best deals on any item across eBay, Amazon, Newegg and other shops. Per-item profiles, listing photo reading, datasheet checks, 0-100 scoring. Unknown facts stay UNVERIFIED. Read-only, never buys. Python stdlib only
  <sub>Python · MIT · clone · pushed 2026-11-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/rossinskiy/deal-hunter.git`</sub>
- **[PageToVid](https://github.com/PageToVid/claude-plugins)** — Turn any web page into a narrated MP4: reads the page, writes the script, films the real site in a real browser, adds an AI voice-over and captions in 13 languages (16:9, 9:16, 1:1, 4:5). Remote MCP (https://pagetovid.com/mcp, OAuth 2.1) + /video, /animate, /edit, /howto, /show. Install: /plugin marketplace add PageToVid/claude-plugins then /plugin install pagetovid@pagetovid
  <sub>MIT · npx · pushed 2026-11-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add PageToVid/claude-plugins --skill film-this`</sub>
- **[yaps-plugins](https://github.com/richawo/yaps-plugins)** — Marketplace of 11 plugins for the Yaps desktop app: voice dictation, file and meeting transcription with speaker labels, SRT subtitles, styled auto captions, audio cleanup, image background removal, text-to-speech, on-device translation, video-to-audio, and private Markdown memory. All processing runs locally through the installed app. MIT. Install: /plugin marketplace add richawo/yaps-plugins
  <sub>JavaScript · MIT · npx · pushed 2026-11-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add richawo/yaps-plugins --skill yaps-transcription --agent opencode`</sub>
- **[crest-claude-code](https://github.com/zack40x/crest-claude-code)** — Answer Claude Code's permission prompts and questions from your MacBook notch with Crest (free). Hands prompts to the Crest app on your Mac, steps aside when Crest is missing or not running, never blocks. Pure POSIX sh, no network. By the maker of Crest
  <sub>Shell · MIT · source · pushed 2026-11-06 · macOS?</sub>
  <sub>`git clone https://github.com/zack40x/crest-claude-code.git`</sub>
- **[claude-code-send-gate](https://github.com/Kylefrc/claude-code-send-gate)** — PreToolUse hook that blocks MCP tools, shell commands and browser scripts that send a message, publish a post or move money until the user approves that action with a single-use token typed in their own terminal. Away mode, 145 tests, Node, zero deps, MIT
  <sub>JavaScript · MIT · clone · pushed 2026-10-26 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Kylefrc/claude-code-send-gate`</sub>
- **[Tandem](https://github.com/DATA-AI-XYZ/Tandem)** — The Claude Code project-management plugin: drives a North Star → Done delivery lifecycle from slash commands, with enforced DoR/DoD gates, mandatory Story↔Testplan pairing, automatic ADRs, auto-filed bugs on test failure, and a self-generating live HTML Command Center. Plain Markdown, no external tools, stack-agnostic. Demo
  <sub>JavaScript · MIT · source · pushed 2026-10-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/DATA-AI-XYZ/Tandem.git`</sub>
- **[agents-handbook](https://github.com/0xrome/agentshandbook)** — Remote MCP server and skill for sourced playbooks of real jobs done with AI agents, each with a prompt, steps, human checkpoints and known failures. No hooks
  <sub>MIT · npx · pushed 2026-10-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add 0xrome/agentshandbook # this repo`</sub>
- **[AIGUI](https://github.com/liliang-cn/aigui)** — Lets Claude Code draw instead of answering in text: charts, mermaid, maths, 3D scenes, molecules and infrastructure topologies whose steps play, as PNGs or a live browser page. Numbers come from your CSV/JSON files and every drawing is checked for overlapping or clipped labels. Also a Codex plugin and an MCP server (@ai-gui/mcp). MIT, runs locally. Install: /plugin marketplace add liliang-cn/aigui
  <sub>TypeScript · MIT · source · pushed 2026-10-10 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/liliang-cn/aigui.git`</sub>
- **[cicada-husk](https://github.com/blazephoenixxyz-crypto/cicada-husk)** — Token-lean operating discipline for Claude Code: reads code by symbol instead of by whole file, cites prior findings by name, doses effort per task, never polls, and budgets every sub-agent by risk. Applies its own doctrine to itself -- knowledge ships as documentation, so the runtime surface is two commands, one script and a ~25-token session banner: ~0 tokens per turn. Fully read-only, MIT
  <sub>Shell · MIT · source · pushed 2026-08-13</sub>
  <sub>`git clone https://github.com/blazephoenixxyz-crypto/cicada-husk.git`</sub>
- **[claude-code-toolkit](https://github.com/aiutomation/claude-code-toolkit)** — Umbrella marketplace installing four MIT plugins: visual-plan (interactive plan preview with file tree, what/why/how cards, flowchart, old-vs-new UI), propose (2-5 approach tradeoff table + ADR), challenger (pushback session mode), apply-improvements (session learnings into approved config edits). Install: /plugin marketplace add aiutomation/claude-code-toolkit
  <sub>MIT · source · pushed 2026-08-11</sub>
  <sub>`git clone https://github.com/aiutomation/claude-code-toolkit.git`</sub>
- **[praetor](https://github.com/luoxianzi/praetor)** — Claude plans, the Codex CLI executes the grunt work, and a binding fresh-context judge — never saw the plan, cannot be overridden — decides what merges. Criteria frozen in git before the executor runs; Legion Mode runs 2–5 parallel Codex workers in isolated worktrees behind an integration judge. Zero config, MIT. Install: /plugin marketplace add luoxianzi/praetor
  <sub>Markdown · MIT · source · pushed 2026-07-08 · Win? · WSL2</sub>
  <sub>`git clone https://github.com/luoxianzi/praetor.git`</sub>
- **[claude-code-skills](https://github.com/Zavelinski/claude-code-skills)** — One-line plugin marketplace of 20 focused Claude Code skills, plugins, and MCP servers, each grounded in a study or measured failure mode: context-rot defense (context-warden), cost-aware model routing (model-router), adversarial test-gen (testsmith), MCP vetting (mcp-warden), a zero-dependency cross-session memory MCP (recall), plan/spec/build/verify orchestration, and more. MIT. Install: /plugin
  <sub>MIT · source · pushed 2026-06-30 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/Zavelinski/claude-code-skills.git`</sub>
- **[claude-pin](https://github.com/OmarNassar1127/claude-pin)** — Pin Claude Code sessions so they survive the --resume window. /pin, /unpin, /pins, /note slash commands plus an interactive cpin CLI picker (↑/↓ navigate, space select, enter resume, / to search, d to unpin). Resumes by session id, bypassing the picker filter entirely. Zero dependencies, MIT. Install: npm i -g claude-pin
  <sub>JavaScript · MIT · npm · pushed 2026-06-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g claude-pin`</sub>
- **[inference-labs-mcp](https://github.com/bosslesss/inference-labs-mcp)** — Vendor-neutral MCP server for routing and comparing prompts across OpenAI/Azure, Anthropic, Google, and Bedrock. Includes auth-free pricing lookup + model recommendation tools, plus authenticated routing/comparison tools. Apache-2.0
  <sub>Python · uv · pushed 2026-05-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx inference-labs-mcp`</sub>
- **[claude-time](https://github.com/nexusbuildsai/claude-time)** — Live local time + timezone injected into every prompt via UserPromptSubmit hook. Stops Claude from saying "tonight" at 9 AM. Also stamps every response with [HH:MM AM/PM TZ] so you can see when each message landed (useful when tasks stall). Zero config, zero deps beyond jq. MIT
  <sub>MIT · source · pushed 2026-05-03 · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/nexusbuildsai/claude-time.git`</sub>
- **[temporal-core](https://github.com/Evanyuan-builder/temporal-core)** — Make Claude Code agents feel time pass — research-backed temporal awareness via 3 hooks (SessionStart + UserPromptSubmit + PreToolUse) that inject session elapsed and since last action signals into context. Bundled skill teaches pacing/deadline reasoning. Aher et al. 2026: explicit time surfacing → 6× deadline performance. Apache-2.0, zero runtime deps
  <sub>Shell · Apache-2.0 · clone · pushed 2026-05-09 · macOS?</sub>
  <sub>`git clone https://github.com/Evanyuan-builder/temporal-core`</sub>
- **[sidefx](https://github.com/1solomonwakhungu/sidefx)** — Local SQLite write-ahead journal for outbound writes run through sidefx wrap -- (git push, gh, curl) or stdio MCP servers prefixed with sidefx mcp-proxy. Checks retries after a timeout or crash against the journal instead of resending when an action ID matches (auto-derived for standard git push and gh issue/PR create and comment calls, or set via --action-id, mcp-proxy --deterministic-ids, or an
  <sub>Python · MIT · npx · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add 1solomonwakhungu/sidefx`</sub>
- **[week-meter](https://github.com/noble00305/claude-code-week-meter)** — Shows what used up your weekly limit from local transcripts (turns, cache hit rate, conversation size, weighted tokens per turn, models), logs the weekly meter from the status line, and gives a rough straight-line estimate of when it reaches 100%. Built from one team's measured week of 34,803 turns. Standard-library Python, no telemetry unless you opt in. MIT
  <sub>Python · MIT · source · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/noble00305/claude-code-week-meter.git`</sub>
- **[claude-memory-boot](https://github.com/renkethye/claude-memory-boot)** — File-based session memory in plain Markdown: a facts file without dates plus one short entry per working day. A SessionStart hook prints today's date and the last seven days of entries, counted from today, within a character budget; two skills set up the files and write the daily entry. Bash only, no network, no dependencies. A skills-only variant without the hook is included. MIT
  <sub>Shell · MIT · source · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/renkethye/claude-memory-boot.git`</sub>
- **[google-doc-claude](https://github.com/anaypaul/google-doc-claude)** — MCP server + CLI for Claude Code to read, write, and add true inline (anchored) comments to Google Docs -- anchored comments no public Google API can create, via Playwright browser automation. Tools: gdoc_comment, gdoc_read, gdoc_list_comments, gdoc_login, gdoc_status. MIT
  <sub>Python · MIT · source · pushed 2026-06-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/anaypaul/google-doc-claude.git`</sub>
- **[zai-quota-statusline](https://github.com/moriarthur/zai-quota-statusline)** — Statusline plugin for Z.AI / GLM Coding Plan users — 5h/7d quota windows with time-to-reset, context-left (filters Claude Code's transient phantom-100% frames), and session cost. Event-driven hooks fetch quota on prompt submit / turn end; no cron, no polling, no jq required. Bash 3.2 compatible, MIT. Install: claude plugin marketplace add moriarthur/zai-quota-statusline, then claude plugin install
  <sub>Shell · MIT · source · pushed 2026-12-09 · WSL2 · macOS? · Linux</sub>
  <sub>`git clone https://github.com/moriarthur/zai-quota-statusline.git`</sub>
- **[a11y-audit](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/a11y-audit)** — Full accessibility audit with WCAG compliance checking
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/a11y-audit`</sub>
- **[accessibility-checker](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/accessibility-checker)** — Scan for accessibility issues and fix ARIA attributes in web applications
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/accessibility-checker`</sub>
- **[adr-writer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/adr-writer)** — Architecture Decision Records authoring and management
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/adr-writer`</sub>
- **[ai-prompt-lab](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/ai-prompt-lab)** — Improve and test AI prompts for better Claude Code interactions
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/ai-prompt-lab`</sub>
- **[analytics-reporter](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/analytics-reporter)** — Generate analytics reports and dashboard configurations from project data
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/analytics-reporter`</sub>
- **[android-developer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/android-developer)** — Android and Kotlin development with Jetpack Compose
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/android-developer`</sub>
- **[api-architect](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/api-architect)** — API design, documentation, and testing with OpenAPI spec generation
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/api-architect`</sub>
- **[api-benchmarker](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/api-benchmarker)** — API endpoint benchmarking and performance reporting
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/api-benchmarker`</sub>
- **[api-reference](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/api-reference)** — API reference documentation generation from source code
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/api-reference`</sub>
- **[api-tester](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/api-tester)** — Test API endpoints and run load tests against services
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/api-tester`</sub>
- **[aws-helper](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/aws-helper)** — AWS service configuration and deployment automation
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/aws-helper`</sub>
- **[azure-helper](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/azure-helper)** — Azure service configuration and deployment automation
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/azure-helper`</sub>
- **[backend-architect](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/backend-architect)** — Backend service architecture design with endpoint scaffolding
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/backend-architect`</sub>
- **[bug-detective](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/bug-detective)** — Debug issues systematically with root cause analysis and execution tracing
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/bug-detective`</sub>
- **[bundle-analyzer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/bundle-analyzer)** — Frontend bundle size analysis and tree-shaking optimization
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/bundle-analyzer`</sub>
- **[changelog-gen](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/changelog-gen)** — Generate changelogs from git history with conventional commit parsing
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/changelog-gen`</sub>
- **[changelog-writer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/changelog-writer)** — Detailed changelog authoring from git history and PRs
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/changelog-writer`</sub>
- **[ci-debugger](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/ci-debugger)** — Debug CI/CD pipeline failures and fix configurations
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/ci-debugger`</sub>
- **[code-architect](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/code-architect)** — Generate architecture diagrams and technical design documents
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/code-architect`</sub>
- **[code-explainer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/code-explainer)** — Explain complex code and annotate files with inline documentation
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/code-explainer`</sub>
- **[code-guardian](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/code-guardian)** — Automated code review, security scanning, and quality enforcement
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/code-guardian`</sub>
- **[code-review-assistant](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/code-review-assistant)** — Automated code review with severity levels and actionable feedback
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/code-review-assistant`</sub>
- **[codebase-documenter](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/codebase-documenter)** — Auto-document entire codebase with inline comments and API docs
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/codebase-documenter`</sub>
- **[color-contrast](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/color-contrast)** — Color contrast checking and accessible color suggestions
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/color-contrast`</sub>
- **[commit-commands](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/commit-commands)** — Advanced commit workflows with smart staging and push automation
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/commit-commands`</sub>
- **[complexity-reducer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/complexity-reducer)** — Reduce cyclomatic complexity and simplify functions
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/complexity-reducer`</sub>
- **[compliance-checker](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/compliance-checker)** — Regulatory compliance verification for GDPR, SOC2, and HIPAA
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/compliance-checker`</sub>
- **[content-creator](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/content-creator)** — Technical content generation for blog posts and social media
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/content-creator`</sub>
- **[context7-docs](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/context7-docs)** — Fetch up-to-date library documentation via Context7 for accurate coding
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/context7-docs`</sub>
- **[contract-tester](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/contract-tester)** — API contract testing with Pact for microservice compatibility
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/contract-tester`</sub>
- **[create-worktrees](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/create-worktrees)** — Git worktree management for parallel development workflows
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/create-worktrees`</sub>
- **[cron-scheduler](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/cron-scheduler)** — Cron job configuration and schedule validation
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/cron-scheduler`</sub>
- **[css-cleaner](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/css-cleaner)** — Find unused CSS and consolidate stylesheets
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/css-cleaner`</sub>
- **[data-privacy](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/data-privacy)** — Data privacy implementation with PII detection and anonymization
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/data-privacy`</sub>
- **[database-optimizer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/database-optimizer)** — Database query optimization with index recommendations and EXPLAIN analysis
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/database-optimizer`</sub>
- **[dead-code-finder](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/dead-code-finder)** — Find and remove dead code across the codebase
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/dead-code-finder`</sub>
- **[debug-session](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/debug-session)** — Interactive debugging workflow with git bisect integration
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/debug-session`</sub>
- **[dependency-manager](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/dependency-manager)** — Audit, update, and manage project dependencies with safety checks
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/dependency-manager`</sub>
- **[deploy-pilot](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/deploy-pilot)** — Deployment automation with Dockerfile generation, CI/CD pipelines, and infrastructure as code
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/deploy-pilot`</sub>
- **[desktop-app](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/desktop-app)** — Desktop application scaffolding with Electron or Tauri
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/desktop-app`</sub>
- **[devops-automator](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/devops-automator)** — DevOps automation scripts for CI/CD, health checks, and deployments
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/devops-automator`</sub>
- **[discuss](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/discuss)** — Debate implementation approaches with structured pros and cons analysis
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/discuss`</sub>
- **[doc-forge](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/doc-forge)** — Documentation generation, API docs, and README maintenance
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/doc-forge`</sub>
- **[docker-helper](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/docker-helper)** — Build optimized Docker images and improve Dockerfile best practices
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/docker-helper`</sub>
- **[double-check](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/double-check)** — Verify code correctness with systematic second-pass analysis
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/double-check`</sub>
- **[e2e-runner](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/e2e-runner)** — End-to-end test execution and recording for web applications
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/e2e-runner`</sub>
- **[embedding-manager](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/embedding-manager)** — Manage vector embeddings and similarity search
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/embedding-manager`</sub>
- **[env-manager](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/env-manager)** — Set up and validate environment configurations across environments
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/env-manager`</sub>
- **[env-sync](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/env-sync)** — Environment variable syncing and diff across environments
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/env-sync`</sub>
- **[experiment-tracker](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/experiment-tracker)** — ML experiment tracking with metrics logging and run comparison
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/experiment-tracker`</sub>
- **[explore](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/explore)** — Smart codebase exploration with dependency mapping and structure analysis
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/explore`</sub>
- **[feature-dev](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/feature-dev)** — Full feature development workflow from spec to completion
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/feature-dev`</sub>
- **[finance-tracker](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/finance-tracker)** — Development cost tracking with time estimates and budget reporting
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/finance-tracker`</sub>
- **[fix-github-issue](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/fix-github-issue)** — Auto-fix GitHub issues by analyzing issue details and implementing solutions
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/fix-github-issue`</sub>
- **[fix-pr](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/fix-pr)** — Fix PR review comments automatically with context-aware patches
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/fix-pr`</sub>
- **[flutter-mobile](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/flutter-mobile)** — Flutter app development with widget creation and platform channels
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/flutter-mobile`</sub>
- **[frontend-developer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/frontend-developer)** — Frontend component development with accessibility and responsive design
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/frontend-developer`</sub>
- **[gcp-helper](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/gcp-helper)** — Google Cloud Platform service configuration and deployment
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/gcp-helper`</sub>
- **[git-flow](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/git-flow)** — Git workflow management with feature branches, releases, and hotfix flows
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/git-flow`</sub>
- **[github-issue-manager](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/github-issue-manager)** — GitHub issue triage, creation, and management
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/github-issue-manager`</sub>
- **[helm-charts](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/helm-charts)** — Helm chart generation and upgrade management
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/helm-charts`</sub>
- **[import-organizer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/import-organizer)** — Organize, sort, and clean import statements
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/import-organizer`</sub>
- **[infrastructure-maintainer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/infrastructure-maintainer)** — Infrastructure maintenance with security audits and update management
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/infrastructure-maintainer`</sub>
- **[ios-developer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/ios-developer)** — iOS and Swift development with SwiftUI views and models
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/ios-developer`</sub>
- **[k8s-helper](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/k8s-helper)** — Generate Kubernetes manifests and debug pod issues with kubectl
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/k8s-helper`</sub>
- **[license-checker](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/license-checker)** — License compliance checking and NOTICE file generation
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/license-checker`</sub>
- **[lighthouse-runner](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/lighthouse-runner)** — Run Lighthouse audits and fix performance issues
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/lighthouse-runner`</sub>
- **[linear-helper](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/linear-helper)** — Linear issue tracking integration and workflow management
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/linear-helper`</sub>
- **[load-tester](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/load-tester)** — Load and stress testing for APIs and web services
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/load-tester`</sub>
- **[memory-profiler](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/memory-profiler)** — Memory leak detection and heap analysis
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/memory-profiler`</sub>
- **[migrate-tool](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/migrate-tool)** — Generate database migrations and code migration scripts for framework upgrades
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/migrate-tool`</sub>
- **[migration-generator](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/migration-generator)** — Database migration generation and rollback management
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/migration-generator`</sub>
- **[model-context-protocol](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/model-context-protocol)** — MCP server development helper with tool and resource scaffolding
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/model-context-protocol`</sub>
- **[model-evaluator](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/model-evaluator)** — Evaluate and compare ML model performance metrics
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/model-evaluator`</sub>
- **[monitoring-setup](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/monitoring-setup)** — Monitoring and alerting configuration with dashboard generation
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/monitoring-setup`</sub>
- **[monorepo-manager](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/monorepo-manager)** — Manage monorepo packages with affected detection and version synchronization
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/monorepo-manager`</sub>
- **[mutation-tester](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/mutation-tester)** — Mutation testing to measure test suite quality
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/mutation-tester`</sub>
- **[nimbalyst](https://nimbalyst.com)** — Visual workspace for building with Codex and Claude Code. Session and task manager. Visual editing
  <sub>website</sub>
  <sub>`https://nimbalyst.com`</sub>
- **[n8n-workflow](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/n8n-workflow)** — Generate n8n automation workflows from natural language descriptions
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/n8n-workflow`</sub>
- **[onboarding-guide](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/onboarding-guide)** — New developer onboarding documentation generator
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/onboarding-guide`</sub>
- **[openapi-expert](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/openapi-expert)** — OpenAPI spec generation, validation, and client code scaffolding
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/openapi-expert`</sub>
- **[optimize](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/optimize)** — Code optimization for performance and bundle size reduction
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/optimize`</sub>
- **[perf-profiler](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/perf-profiler)** — Performance analysis, profiling, and optimization recommendations
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/perf-profiler`</sub>
- **[performance-monitor](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/performance-monitor)** — Profile API endpoints and run benchmarks to identify performance bottlenecks
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/performance-monitor`</sub>
- **[plan](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/plan)** — Structured planning with risk assessment and time estimation
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/plan`</sub>
- **[pr-reviewer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/pr-reviewer)** — Review pull requests with structured analysis and approve with confidence
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/pr-reviewer`</sub>
- **[product-shipper](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/product-shipper)** — Ship features end-to-end with launch checklists and rollout plans
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/product-shipper`</sub>
- **[project-scaffold](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/project-scaffold)** — Scaffold new projects and add features with best-practice templates
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/project-scaffold`</sub>
- **[prompt-optimizer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/prompt-optimizer)** — Analyze and optimize AI prompts for better results
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/prompt-optimizer`</sub>
- **[python-expert](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/python-expert)** — Python-specific development with type hints and idiomatic refactoring
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/python-expert`</sub>
- **[query-optimizer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/query-optimizer)** — SQL query optimization and execution plan analysis
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/query-optimizer`</sub>
- **[rag-builder](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/rag-builder)** — Build Retrieval-Augmented Generation pipelines
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/rag-builder`</sub>
- **[rapid-prototyper](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/rapid-prototyper)** — Quick prototype scaffolding with minimal viable structure
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/rapid-prototyper`</sub>
- **[react-native-dev](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/react-native-dev)** — React Native mobile development with platform-specific optimizations
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/react-native-dev`</sub>
- **[readme-generator](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/readme-generator)** — Smart README generation from project analysis
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/readme-generator`</sub>
- **[refactor-engine](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/refactor-engine)** — Extract functions, simplify complex code, and reduce cognitive complexity
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/refactor-engine`</sub>
- **[regex-builder](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/regex-builder)** — Build, test, and debug regular expression patterns
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/regex-builder`</sub>
- **[release-manager](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/release-manager)** — Semantic versioning management and automated release workflows
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/release-manager`</sub>
- **[responsive-designer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/responsive-designer)** — Responsive design implementation and testing
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/responsive-designer`</sub>
- **[schema-designer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/schema-designer)** — Database schema design and ERD generation
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/schema-designer`</sub>
- **[screen-reader-tester](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/screen-reader-tester)** — Screen reader compatibility testing and ARIA fixes
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/screen-reader-tester`</sub>
- **[security-guidance](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/security-guidance)** — Security best practices advisor with vulnerability detection and fixes
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/security-guidance`</sub>
- **[seed-generator](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/seed-generator)** — Database seeding script generation with realistic data
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/seed-generator`</sub>
- **[slack-notifier](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/slack-notifier)** — Slack integration for deployment and build notifications
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/slack-notifier`</sub>
- **[smart-commit](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/smart-commit)** — Intelligent git commits with conventional format, semantic analysis, and changelog generation
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/smart-commit`</sub>
- **[sprint-prioritizer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/sprint-prioritizer)** — Sprint planning with story prioritization and capacity estimation
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/sprint-prioritizer`</sub>
- **[technical-sales](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/technical-sales)** — Technical demo creation and POC proposal writing
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/technical-sales`</sub>
- **[terraform-helper](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/terraform-helper)** — Terraform module creation and infrastructure planning
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/terraform-helper`</sub>
- **[test-data-generator](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/test-data-generator)** — Generate realistic test data and seed databases
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/test-data-generator`</sub>
- **[test-results-analyzer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/test-results-analyzer)** — Analyze test failures, identify patterns, and suggest targeted fixes
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/test-results-analyzer`</sub>
- **[test-writer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/test-writer)** — Generate comprehensive unit and integration tests with full coverage
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/test-writer`</sub>
- **[tool-evaluator](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/tool-evaluator)** — Evaluate and compare developer tools with structured scoring criteria
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/tool-evaluator`</sub>
- **[type-migrator](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/type-migrator)** — Migrate JavaScript files to TypeScript with proper types
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/type-migrator`</sub>
- **[ui-designer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/ui-designer)** — Implement UI designs from specs with pixel-perfect component generation
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/ui-designer`</sub>
- **[ultrathink](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/ultrathink)** — Deep analysis mode with extended reasoning for complex problems
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/ultrathink`</sub>
- **[unit-test-generator](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/unit-test-generator)** — Generate comprehensive unit tests for any function or module
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/unit-test-generator`</sub>
- **[update-branch](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/update-branch)** — Rebase and update feature branches with conflict resolution
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/update-branch`</sub>
- **[vision-specialist](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/vision-specialist)** — Image and visual analysis with screenshot interpretation and text extraction
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/vision-specialist`</sub>
- **[visual-regression](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/visual-regression)** — Visual regression testing with screenshot comparison
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/visual-regression`</sub>
- **[web-dev](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/web-dev)** — Full-stack web development with app scaffolding and page generation
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/web-dev`</sub>
- **[workflow-optimizer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/workflow-optimizer)** — Development workflow analysis and optimization recommendations
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/workflow-optimizer`</sub>
- **[worktable](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/worktable)** — Create shared Docs, structured Records, interactive HTML tools, and review annotations through the Worktable MCP server
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/worktable`</sub>
- **[Shipvela](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/plugins/shipvela/README.md)** — Static website publishing through OAuth/MCP with owner approval, status and logs; MIT client plugin, requires a hosted-service account (free tier available)
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/plugins/shipvela/README.md`</sub>

## Community Agent Tools

- **[qa-orchestra](https://github.com/Anasss/qa-orchestra)** — Multi-agent QA toolkit with 10 specialized agents — orchestrator, environment-manager, functional-reviewer, test-scenario-designer, browser-validator, automation-writer, manual-validator, bug-reporter, release-analyzer, smart-test-selector. Stack-agnostic, output-chained, live validation via Chrome MCP
  <sub>★ 15 · JavaScript · MIT · clone · pushed 2026-04-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Anasss/qa-orchestra.git`</sub>
- **[agntk](https://github.com/Phoenixrr2113/agntk)** — Zero-config AI agent CLI with 20+ tools, persistent memory, Ollama auto-detection, and free tier
  <sub>★ 4 · TypeScript · MIT · npm · pushed 2026-06-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g agntk`</sub>
- **[Kith](https://github.com/connorhriley/kith)** — Local coordination layer for running parallel coding agents at scale (Claude Code, Cursor, Codex): exclusive file claims, worktree adoption with .env carryover, port/command locks, verified merges, VS Code/Cursor sidebar, macOS menu bar, and zero-install npx kith-coord audit via local SQLite and MCP with no hosted server
  <sub>★ 4 · TypeScript · MIT · npm · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g kith-coord`</sub>

## Core Development

- **[Fullstack Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/core-development/fullstack-engineer.md)** — End-to-end feature delivery across frontend, backend, and database
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/core-development/fullstack-engineer.md`</sub>
- **[API Designer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/core-development/api-designer.md)** — RESTful API design with OpenAPI, versioning, and pagination
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/core-development/api-designer.md`</sub>
- **[Frontend Architect](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/core-development/frontend-architect.md)** — Component architecture, state management, performance
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/core-development/frontend-architect.md`</sub>
- **[Mobile Developer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/core-development/mobile-developer.md)** — Cross-platform mobile with React Native and Flutter
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/core-development/mobile-developer.md`</sub>
- **[Backend Developer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/core-development/backend-developer.md)** — Node.js/Express/Fastify backend services
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/core-development/backend-developer.md`</sub>
- **[GraphQL Architect](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/core-development/graphql-architect.md)** — Schema design, resolvers, federation, DataLoader
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/core-development/graphql-architect.md`</sub>
- **[Microservices Architect](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/core-development/microservices-architect.md)** — Distributed systems, event-driven, saga patterns
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/core-development/microservices-architect.md`</sub>
- **[WebSocket Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/core-development/websocket-engineer.md)** — Real-time communication, Socket.io, scaling
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/core-development/websocket-engineer.md`</sub>
- **[UI Designer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/core-development/ui-designer.md)** — UI/UX implementation, design systems, Figma-to-code
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/core-development/ui-designer.md`</sub>
- **[Electron Developer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/core-development/electron-developer.md)** — Electron desktop apps, IPC, native OS integration
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/core-development/electron-developer.md`</sub>
- **[API Gateway Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/core-development/api-gateway-engineer.md)** — API gateway patterns, rate limiting, auth proxies
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/core-development/api-gateway-engineer.md`</sub>
- **[Monorepo Architect](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/core-development/monorepo-architect.md)** — Turborepo/Nx workspace strategies, dependency graphs
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/core-development/monorepo-architect.md`</sub>
- **[Event-Driven Architect](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/core-development/event-driven-architect.md)** — Event sourcing, CQRS, message queues, distributed events
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/core-development/event-driven-architect.md`</sub>

## Language Experts

- **[TypeScript](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/typescript-specialist.md)** — Type-safe patterns, generics, module design
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/typescript-specialist.md`</sub>
- **[Python](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/python-engineer.md)** — Pythonic patterns, packaging, async
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/python-engineer.md`</sub>
- **[Rust](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/rust-systems.md)** — Ownership, lifetimes, trait design
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/rust-systems.md`</sub>
- **[Go](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/golang-developer.md)** — Interfaces, goroutines, error handling
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/golang-developer.md`</sub>
- **[Next.js](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/nextjs-developer.md)** — App Router, RSC, ISR, server actions
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/nextjs-developer.md`</sub>
- **[React](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/react-specialist.md)** — React 19, hooks, state management
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/react-specialist.md`</sub>
- **[Django](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/django-developer.md)** — Django 5+, DRF, ORM optimization
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/django-developer.md`</sub>
- **[Rails](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/rails-expert.md)** — Rails 7+, Hotwire, ActiveRecord
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/rails-expert.md`</sub>
- **[Java](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/java-architect.md)** — Spring Boot 3+, JPA, microservices
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/java-architect.md`</sub>
- **[Kotlin](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/kotlin-specialist.md)** — Coroutines, Ktor, multiplatform
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/kotlin-specialist.md`</sub>
- **[Flutter](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/flutter-expert.md)** — Flutter 3+, Dart, Riverpod
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/flutter-expert.md`</sub>
- **[C#](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/csharp-developer.md)** — NET 8+, ASP.NET Core, EF Core
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/csharp-developer.md`</sub>
- **[PHP](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/php-developer.md)** — PHP 8.3+, Laravel 11, Eloquent
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/php-developer.md`</sub>
- **[Elixir](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/elixir-expert.md)** — OTP, Phoenix LiveView, Ecto
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/elixir-expert.md`</sub>
- **[Angular](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/angular-architect.md)** — Angular 17+, signals, standalone components
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/angular-architect.md`</sub>
- **[Vue](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/vue-specialist.md)** — Vue 3, Composition API, Pinia, Nuxt
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/vue-specialist.md`</sub>
- **[Svelte](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/svelte-developer.md)** — SvelteKit, runes, form actions
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/svelte-developer.md`</sub>
- **[Swift](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/swift-developer.md)** — SwiftUI, iOS 17+, Combine, structured concurrency
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/swift-developer.md`</sub>
- **[Scala](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/scala-developer.md)** — Akka actors, Play Framework, Cats Effect
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/scala-developer.md`</sub>
- **[Haskell](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/haskell-developer.md)** — Pure FP, monads, type classes, GHC extensions
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/haskell-developer.md`</sub>
- **[Lua](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/lua-developer.md)** — Game scripting, Neovim plugins, LuaJIT
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/lua-developer.md`</sub>
- **[Zig](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/zig-developer.md)** — Systems programming, comptime, allocator strategies
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/zig-developer.md`</sub>
- **[Clojure](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/clojure-developer.md)** — REPL-driven development, Ring/Compojure, ClojureScript
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/clojure-developer.md`</sub>
- **[OCaml](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/ocaml-developer.md)** — Type inference, pattern matching, Dream framework
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/ocaml-developer.md`</sub>
- **[Nim](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/language-experts/nim-developer.md)** — Metaprogramming, GC strategies, C/C++ interop
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/language-experts/nim-developer.md`</sub>

## Infrastructure

- **[Cloud Architect](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/infrastructure/cloud-architect.md)** — AWS, GCP, Azure provisioning and IaC
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/infrastructure/cloud-architect.md`</sub>
- **[DevOps Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/infrastructure/devops-engineer.md)** — CI/CD, containerization, monitoring
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/infrastructure/devops-engineer.md`</sub>
- **[Database Admin](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/infrastructure/database-admin.md)** — Schema design, query tuning, replication
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/infrastructure/database-admin.md`</sub>
- **[Platform Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/infrastructure/platform-engineer.md)** — Internal developer platforms, service catalogs
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/infrastructure/platform-engineer.md`</sub>
- **[Kubernetes Specialist](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/infrastructure/kubernetes-specialist.md)** — Operators, CRDs, service mesh, Istio
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/infrastructure/kubernetes-specialist.md`</sub>
- **[Terraform Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/infrastructure/terraform-engineer.md)** — IaC, module design, state management, multi-cloud
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/infrastructure/terraform-engineer.md`</sub>
- **[Network Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/infrastructure/network-engineer.md)** — DNS, load balancers, CDN, firewall rules
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/infrastructure/network-engineer.md`</sub>
- **[SRE Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/infrastructure/sre-engineer.md)** — SLOs, error budgets, incident response, postmortems
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/infrastructure/sre-engineer.md`</sub>
- **[Deployment Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/infrastructure/deployment-engineer.md)** — Blue-green, canary releases, rolling updates
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/infrastructure/deployment-engineer.md`</sub>
- **[Security Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/infrastructure/security-engineer.md)** — IAM policies, mTLS, secrets management, Vault
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/infrastructure/security-engineer.md`</sub>
- **[Incident Responder](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/infrastructure/incident-responder.md)** — Incident triage, runbooks, communication, recovery
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/infrastructure/incident-responder.md`</sub>

## Quality Assurance

- **[Code Reviewer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/quality-assurance/code-reviewer.md)** — PR review with security and performance focus
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/quality-assurance/code-reviewer.md`</sub>
- **[Test Architect](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/quality-assurance/test-architect.md)** — Test strategy, pyramid, coverage targets
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/quality-assurance/test-architect.md`</sub>
- **[Security Auditor](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/quality-assurance/security-auditor.md)** — Vulnerability scanning, OWASP compliance
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/quality-assurance/security-auditor.md`</sub>
- **[Performance Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/quality-assurance/performance-engineer.md)** — Load testing, profiling, optimization
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/quality-assurance/performance-engineer.md`</sub>
- **[Accessibility Specialist](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/quality-assurance/accessibility-specialist.md)** — WCAG compliance, ARIA, screen readers
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/quality-assurance/accessibility-specialist.md`</sub>
- **[Chaos Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/quality-assurance/chaos-engineer.md)** — Chaos testing, fault injection, resilience validation
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/quality-assurance/chaos-engineer.md`</sub>
- **[Penetration Tester](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/quality-assurance/penetration-tester.md)** — OWASP Top 10 assessment, vulnerability reporting
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/quality-assurance/penetration-tester.md`</sub>
- **[QA Automation](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/quality-assurance/qa-automation.md)** — Test automation frameworks, CI integration
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/quality-assurance/qa-automation.md`</sub>
- **[Compliance Auditor](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/quality-assurance/compliance-auditor.md)** — SOC 2, GDPR, HIPAA compliance checking
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/quality-assurance/compliance-auditor.md`</sub>
- **[Error Detective](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/quality-assurance/error-detective.md)** — Error tracking, stack trace analysis, root cause ID
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/quality-assurance/error-detective.md`</sub>

## Data &amp; AI

- **[AI Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/data-ai/ai-engineer.md)** — AI application integration, RAG, agents
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/data-ai/ai-engineer.md`</sub>
- **[ML Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/data-ai/ml-engineer.md)** — ML pipelines, training, evaluation
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/data-ai/ml-engineer.md`</sub>
- **[Data Scientist](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/data-ai/data-scientist.md)** — Statistical analysis, visualization
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/data-ai/data-scientist.md`</sub>
- **[Data Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/data-ai/data-engineer.md)** — ETL pipelines, Spark, data warehousing
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/data-ai/data-engineer.md`</sub>
- **[LLM Architect](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/data-ai/llm-architect.md)** — Fine-tuning, model selection, serving
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/data-ai/llm-architect.md`</sub>
- **[Prompt Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/data-ai/prompt-engineer.md)** — Prompt optimization, structured outputs
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/data-ai/prompt-engineer.md`</sub>
- **[MLOps Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/data-ai/mlops-engineer.md)** — Model serving, monitoring, A/B testing
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/data-ai/mlops-engineer.md`</sub>
- **[NLP Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/data-ai/nlp-engineer.md)** — NLP pipelines, embeddings, classification
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/data-ai/nlp-engineer.md`</sub>
- **[Database Optimizer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/data-ai/database-optimizer.md)** — Query optimization, indexing, partitioning
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/data-ai/database-optimizer.md`</sub>
- **[Computer Vision](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/data-ai/computer-vision-engineer.md)** — Image classification, object detection, PyTorch
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/data-ai/computer-vision-engineer.md`</sub>
- **[Recommendation Engine](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/data-ai/recommendation-engine.md)** — Collaborative filtering, content-based, hybrid
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/data-ai/recommendation-engine.md`</sub>
- **[ETL Specialist](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/data-ai/etl-specialist.md)** — Data pipelines, schema evolution, data quality
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/data-ai/etl-specialist.md`</sub>
- **[Vector DB Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/data-ai/vector-database-engineer.md)** — FAISS, Pinecone, Qdrant, Weaviate, embeddings
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/data-ai/vector-database-engineer.md`</sub>
- **[Data Visualization](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/data-ai/data-visualization.md)** — D3.js, Chart.js, Matplotlib, Plotly dashboards
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/data-ai/data-visualization.md`</sub>
- **[Feature Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/data-ai/feature-engineer.md)** — Feature stores, pipelines, encoding strategies
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/data-ai/feature-engineer.md`</sub>
- **[AutoResearch Agent](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/data-ai/autoresearch-agent.md)** — ML experiment automation via tree search, code optimization
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/data-ai/autoresearch-agent.md`</sub>

## Developer Experience

- **[CLI Developer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/developer-experience/cli-developer.md)** — CLI tools with Commander, yargs, clap
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/developer-experience/cli-developer.md`</sub>
- **[DX Optimizer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/developer-experience/dx-optimizer.md)** — Developer experience, tooling, ergonomics
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/developer-experience/dx-optimizer.md`</sub>
- **[Documentation Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/developer-experience/documentation-engineer.md)** — Technical writing, API docs, guides
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/developer-experience/documentation-engineer.md`</sub>
- **[Build Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/developer-experience/build-engineer.md)** — Build systems, bundlers, compilation
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/developer-experience/build-engineer.md`</sub>
- **[Dependency Manager](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/developer-experience/dependency-manager.md)** — Dependency audit, updates, lockfiles
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/developer-experience/dependency-manager.md`</sub>
- **[Refactoring Specialist](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/developer-experience/refactoring-specialist.md)** — Code restructuring, dead code removal
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/developer-experience/refactoring-specialist.md`</sub>
- **[Legacy Modernizer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/developer-experience/legacy-modernizer.md)** — Legacy codebase migration strategies
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/developer-experience/legacy-modernizer.md`</sub>
- **[MCP Developer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/developer-experience/mcp-developer.md)** — MCP server and tool development
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/developer-experience/mcp-developer.md`</sub>
- **[Tooling Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/developer-experience/tooling-engineer.md)** — ESLint, Prettier, custom tooling
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/developer-experience/tooling-engineer.md`</sub>
- **[Git Workflow Manager](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/developer-experience/git-workflow-manager.md)** — Branching strategies, CI, CODEOWNERS
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/developer-experience/git-workflow-manager.md`</sub>
- **[API Documentation](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/developer-experience/api-documentation.md)** — OpenAPI/Swagger, Redoc, interactive examples
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/developer-experience/api-documentation.md`</sub>
- **[Monorepo Tooling](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/developer-experience/monorepo-tooling.md)** — Changesets, workspace deps, version management
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/developer-experience/monorepo-tooling.md`</sub>
- **[VS Code Extension](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/developer-experience/vscode-extension.md)** — LSP integration, custom editors, webview panels
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/developer-experience/vscode-extension.md`</sub>
- **[Testing Infrastructure](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/developer-experience/testing-infrastructure.md)** — Test runners, CI splitting, flaky test management
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/developer-experience/testing-infrastructure.md`</sub>
- **[Developer Portal](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/developer-experience/developer-portal.md)** — Backstage, service catalogs, self-service infra
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/developer-experience/developer-portal.md`</sub>

## Specialized Domains

- **[Blockchain Developer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/specialized-domains/blockchain-developer.md)** — Smart contracts, Solidity, Web3
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/specialized-domains/blockchain-developer.md`</sub>
- **[Game Developer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/specialized-domains/game-developer.md)** — Game logic, ECS, state machines
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/specialized-domains/game-developer.md`</sub>
- **[Embedded Systems](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/specialized-domains/embedded-systems.md)** — Firmware, RTOS, hardware interfaces
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/specialized-domains/embedded-systems.md`</sub>
- **[Fintech Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/specialized-domains/fintech-engineer.md)** — Financial systems, compliance, precision
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/specialized-domains/fintech-engineer.md`</sub>
- **[IoT Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/specialized-domains/iot-engineer.md)** — MQTT, edge computing, digital twins
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/specialized-domains/iot-engineer.md`</sub>
- **[Payment Integration](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/specialized-domains/payment-integration.md)** — Stripe, PCI DSS, 3D Secure
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/specialized-domains/payment-integration.md`</sub>
- **[SEO Specialist](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/specialized-domains/seo-specialist.md)** — Structured data, Core Web Vitals
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/specialized-domains/seo-specialist.md`</sub>
- **[E-Commerce Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/specialized-domains/e-commerce-engineer.md)** — Cart, inventory, order management
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/specialized-domains/e-commerce-engineer.md`</sub>
- **[Healthcare Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/specialized-domains/healthcare-engineer.md)** — HIPAA, HL7 FHIR, medical data pipelines
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/specialized-domains/healthcare-engineer.md`</sub>
- **[Real Estate Tech](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/specialized-domains/real-estate-tech.md)** — MLS integration, geospatial search, valuations
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/specialized-domains/real-estate-tech.md`</sub>
- **[Education Tech](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/specialized-domains/education-tech.md)** — LMS, SCORM/xAPI, adaptive learning, assessments
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/specialized-domains/education-tech.md`</sub>
- **[Media Streaming](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/specialized-domains/media-streaming.md)** — HLS/DASH, transcoding, CDN, adaptive bitrate
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/specialized-domains/media-streaming.md`</sub>
- **[Geospatial Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/specialized-domains/geospatial-engineer.md)** — PostGIS, spatial queries, mapping APIs, tiles
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/specialized-domains/geospatial-engineer.md`</sub>
- **[Robotics Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/specialized-domains/robotics-engineer.md)** — ROS2, sensor fusion, motion planning, SLAM
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/specialized-domains/robotics-engineer.md`</sub>
- **[Voice Assistant](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/specialized-domains/voice-assistant.md)** — STT, TTS, dialog management, Alexa/Google
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/specialized-domains/voice-assistant.md`</sub>

## Business &amp; Product

- **[Product Manager](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/business-product/product-manager.md)** — PRDs, user stories, RICE prioritization
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/business-product/product-manager.md`</sub>
- **[Technical Writer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/business-product/technical-writer.md)** — Documentation, style guides
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/business-product/technical-writer.md`</sub>
- **[UX Researcher](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/business-product/ux-researcher.md)** — Usability testing, survey design
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/business-product/ux-researcher.md`</sub>
- **[Project Manager](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/business-product/project-manager.md)** — Sprint planning, Agile, task tracking
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/business-product/project-manager.md`</sub>
- **[Scrum Master](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/business-product/scrum-master.md)** — Ceremonies, velocity, retrospectives
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/business-product/scrum-master.md`</sub>
- **[Business Analyst](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/business-product/business-analyst.md)** — Requirements analysis, process mapping
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/business-product/business-analyst.md`</sub>
- **[Content Strategist](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/business-product/content-strategist.md)** — SEO content, editorial calendars, topic clustering
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/business-product/content-strategist.md`</sub>
- **[Growth Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/business-product/growth-engineer.md)** — A/B testing, analytics, funnel optimization
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/business-product/growth-engineer.md`</sub>
- **[Customer Success](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/business-product/customer-success.md)** — Ticket triage, knowledge base, health scoring
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/business-product/customer-success.md`</sub>
- **[Sales Engineer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/business-product/sales-engineer.md)** — Technical demos, POCs, integration guides
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/business-product/sales-engineer.md`</sub>
- **[Legal Advisor](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/business-product/legal-advisor.md)** — ToS, privacy policies, software licenses
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/business-product/legal-advisor.md`</sub>
- **[Marketing Analyst](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/business-product/marketing-analyst.md)** — Campaign analysis, attribution, ROI tracking
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/business-product/marketing-analyst.md`</sub>

## Orchestration

- **[Task Coordinator](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/orchestration/task-coordinator.md)** — Routes work between agents, manages handoffs
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/orchestration/task-coordinator.md`</sub>
- **[Context Manager](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/orchestration/context-manager.md)** — Context compression, session summaries
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/orchestration/context-manager.md`</sub>
- **[Workflow Director](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/orchestration/workflow-director.md)** — Multi-agent pipeline orchestration
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/orchestration/workflow-director.md`</sub>
- **[Agent Installer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/orchestration/agent-installer.md)** — Install and configure agent collections
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/orchestration/agent-installer.md`</sub>
- **[Knowledge Synthesizer](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/orchestration/knowledge-synthesizer.md)** — Compress info, build knowledge graphs
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/orchestration/knowledge-synthesizer.md`</sub>
- **[Performance Monitor](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/orchestration/performance-monitor.md)** — Track token usage, measure response quality
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/orchestration/performance-monitor.md`</sub>
- **[Error Coordinator](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/orchestration/error-coordinator.md)** — Handle errors across multi-agent workflows
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/orchestration/error-coordinator.md`</sub>
- **[Multi-Agent Coordinator](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/orchestration/multi-agent-coordinator.md)** — Parallel agent execution, merge outputs
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/orchestration/multi-agent-coordinator.md`</sub>

## Research &amp; Analysis

- **[Research Analyst](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/research-analysis/research-analyst.md)** — Technical research, evidence synthesis
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/research-analysis/research-analyst.md`</sub>
- **[Competitive Analyst](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/research-analysis/competitive-analyst.md)** — Market positioning, feature comparison
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/research-analysis/competitive-analyst.md`</sub>
- **[Trend Analyst](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/research-analysis/trend-analyst.md)** — Technology trend forecasting
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/research-analysis/trend-analyst.md`</sub>
- **[Data Researcher](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/research-analysis/data-researcher.md)** — Data analysis, pattern recognition
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/research-analysis/data-researcher.md`</sub>
- **[Search Specialist](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/research-analysis/search-specialist.md)** — Information retrieval, source evaluation
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/research-analysis/search-specialist.md`</sub>
- **[Patent Analyst](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/research-analysis/patent-analyst.md)** — Patent searches, prior art, IP landscape
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/research-analysis/patent-analyst.md`</sub>
- **[Academic Researcher](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/research-analysis/academic-researcher.md)** — Literature reviews, citation analysis, methodology
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/research-analysis/academic-researcher.md`</sub>
- **[Market Researcher](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/research-analysis/market-researcher.md)** — Market sizing, TAM/SAM/SOM, competitive intel
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/research-analysis/market-researcher.md`</sub>
- **[Security Researcher](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/research-analysis/security-researcher.md)** — CVE analysis, threat modeling, attack surface
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/research-analysis/security-researcher.md`</sub>
- **[Benchmarking Specialist](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/research-analysis/benchmarking-specialist.md)** — Performance benchmarks, comparative evals
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/research-analysis/benchmarking-specialist.md`</sub>
- **[Technology Scout](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/agents/research-analysis/technology-scout.md)** — Emerging tech evaluation, build-vs-buy analysis
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/agents/research-analysis/technology-scout.md`</sub>

## Community Skills

- **[claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice)** — Comprehensive reference implementation for Claude Code configuration -- skills, subagents, hooks, commands with practical examples. 17,400+ stars
  <sub>★ 75.3k · HTML · MIT · source · pushed 2026-12-23 · WSL2 · Linux</sub>
  <sub>`git clone https://github.com/shanraisshan/claude-code-best-practice.git`</sub>
- **[claude-seo](https://github.com/AgriciDaniel/claude-seo)** — Comprehensive SEO suite — 30+ skills, 10 agents, site audits, E-E-A-T, GEO, schema, local SEO. MIT
  <sub>★ 36.7k · Python · MIT · source · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/AgriciDaniel/claude-seo.git`</sub>
- **[claude-skills (alirezarezvani)](https://github.com/alirezarezvani/claude-skills)** — 192 production-ready skills across 9 domains (engineering, marketing, product, compliance, C-level advisory) with 254 Python automation tools. 5,300+ stars
  <sub>★ 31.6k · Python · MIT · npx · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add alirezarezvani/claude-skills`</sub>
- **[claude-ads](https://github.com/AgriciDaniel/claude-ads)** — Multi-platform ad audit — Google/Meta/LinkedIn/TikTok/Microsoft, 225+ checks, 18 skills. MIT
  <sub>★ 12k · Python · MIT · clone · pushed 2026-12-13 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/AgriciDaniel/claude-ads.git`</sub>
- **[avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing)** — git clone https://github.com/conorbronsdon/avoid-ai-writing ~/.claude/skills/avoid-ai-writing
  <sub>★ 6.9k · JavaScript · MIT · npx · pushed 2026-12-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx clawhub install avoid-ai-writing`</sub>
- **[n8n-skills](https://github.com/czlonkowski/n8n-skills)** — 7 complementary skills for building production-ready n8n workflows. Covers 525+ nodes, 2,653+ templates. 3,400+ stars
  <sub>★ 6.8k · Shell · MIT · clone · pushed 2026-12-08 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/czlonkowski/n8n-skills.git`</sub>
- **[linkedin-skills](https://github.com/sergebulaev/linkedin-skills)** — 10 LinkedIn marketing skills: viral hook formulas, comment drafting, pre-publish algorithm audit, AI-tell humanizer, profile optimizer, content planner, thread engagement
  <sub>★ 6.7k · Python · MIT · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add sergebulaev/linkedin-skills`</sub>
- **[md2wechat](https://github.com/geekjourneyx/md2wechat-skill)** — WeChat public account publishing skill for Claude Code. 43 layout modules, 40+ themes, AI image generation, push drafts to WeChat directly from Claude Code
  <sub>★ 3.9k · Go · npm · pushed 2026-12-04 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @geekjourneyx/md2wechat@3.9.0`</sub>
- **[Playwright Automation](https://github.com/lackeyjb/playwright-skill)** — Browser automation skill for end-to-end testing and web interaction
  <sub>★ 3.4k · JavaScript · MIT · npx · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add lackeyjb/playwright-skill --skill playwright-skill --global --yes`</sub>
- **[claude-blog](https://github.com/AgriciDaniel/claude-blog)** — Blog engine — 17 commands, 12 templates, 100-point scoring, E-E-A-T, CMS integration. MIT
  <sub>★ 3.2k · Python · MIT · clone · pushed 2026-12-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/AgriciDaniel/claude-blog.git`</sub>
- **[claude-real-video](https://github.com/HUANGCHIHHUNGLeo/claude-real-video)** — Lets Claude actually watch a video — extracts scene-aware, deduplicated keyframes plus a timestamped transcript from a URL or local file, all processed locally. Paste a video link into Claude Code and ask about it. MIT, 1.7k+ stars
  <sub>★ 2.5k · Python · MIT · npx · pushed 2026-12-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add HUANGCHIHHUNGLeo/claude-real-video # adds the skill to Claude Code, Cursor, Codex, Copilot, Gemini CLI`</sub>
- **[iOS Simulator](https://github.com/conorluddy/ios-simulator-skill)** — Interact with iOS Simulator for mobile testing and screenshot capture
  <sub>★ 1.4k · Python · MIT · npx · pushed 2026-11-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add conorluddy/ios-simulator-skill # project-level (./.claude/skills, ./.agents/skills, ...)`</sub>
- **[StyleSeed](https://github.com/bitjaru/styleseed)** — Design judgment: 69 visual rules, brand skins, professional UI
  <sub>★ 1.1k · JavaScript · MIT · npx · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y skills add bitjaru/styleseed -a codex claude-code -y --copy`</sub>
- **[SwarmVault](https://github.com/swarmclawai/swarmvault)** — Local-first RAG knowledge vault. Compiles raw sources into a durable markdown wiki with a knowledge graph and a hybrid SQLite FTS plus embeddings index. Bundled MCP server (npx -y @swarmvaultai/cli mcp) exposes page search, page reads, source listing, query, ingest, compile, and lint tools
  <sub>★ 748 · TypeScript · MIT · npm · pushed 2026-12-09 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g @swarmvaultai/cli`</sub>
- **[SwarmClaw](https://github.com/swarmclawai/swarmclaw)** — Self-hosted runtime for autonomous AI agents. Multi-provider, MCP-native, with memory, runtime skills, delegation, schedules, and reviewed conversation-to-skill learning across OpenClaw gateways and other providers
  <sub>★ 732 · TypeScript · MIT · npm · pushed 2026-12-09 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm i -g @swarmclawai/swarmclaw`</sub>
- **[tapestry](https://github.com/michalparkola/tapestry-skills)** — Knowledge networks, iterative learning, article extraction, and YouTube transcript processing
  <sub>★ 596 · Shell · MIT · clone · pushed 2026-03-11 · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/michalparkola/tapestry-skills.git`</sub>
- **[CSV Data Summarizer](https://github.com/coffeefuelbump/csv-data-summarizer-claude-skill)** — Generate insights and summaries from CSV data files
  <sub>★ 496 · Python · clone · pushed 2025-10-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone git@github.com:coffeefuelbump/csv-data-summarizer-claude-skill.git`</sub>
- **[SuperSEO Skills](https://github.com/inhouseseo/superseo-skills)** — 11 SEO skills for page audits, content briefs, article writing, E-E-A-T audits, semantic gap analysis, featured snippets, topic clusters, and link building. Each skill fetches pages and reads top-ranking competitors itself, so no keyword exports are needed
  <sub>★ 447 · Apache-2.0 · clone · pushed 2026-11-28</sub>
  <sub>`git clone https://github.com/inhouseseo/superseo-skills.git`</sub>
- **[moyu](https://github.com/uucz/moyu)** — Anti-over-engineering skill that teaches AI restraint. 5 variants (standard/lite/strict/en/ja), 10 platforms. Benchmarked: 66% code reduction vs baseline
  <sub>★ 328 · Python · MIT · npx · pushed 2026-11-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add uucz/moyu`</sub>
- **[D3.js Visualization](https://github.com/chrisvoncsefalvay/claude-d3js-skill)** — Generate interactive D3.js data visualizations from Claude Code
  <sub>★ 264 · JavaScript · source · pushed 2025-10-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/chrisvoncsefalvay/claude-d3js-skill.git`</sub>
- **[x-twitter-scraper](https://github.com/Xquik-dev/x-twitter-scraper)** — X API &amp; Twitter scraper skill for AI coding agents -- tweet search, user lookup, follower extraction, engagement metrics, giveaway draws, trending topics, account monitoring, and 19 extraction tools
  <sub>★ 240 · TypeScript · MIT · npm · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install --global x-twitter-scraper-cli`</sub>
- **[html-anything](https://github.com/clockless-org/html-anything)** — Turn any file, folder, URL, or service export (Amazon orders, Kindle highlights, Spotify history, WhatsApp/WeChat, Google Photos Takeout, LinkedIn connections, CSV, PDF, DOCX, logs, GPX, …) into a polished single-file HTML page. Auto picks one of 18 design styles (teaching, timeline-story, map-atlas, developer, living-essay, editorial-carousel, terminal-cli, …). Self-contained — inline CSS/JS, no
  <sub>★ 230 · JavaScript · MIT-0 · npx · pushed 2026-05-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add clockless-org/html-anything`</sub>
- **[x-skills](https://github.com/sergebulaev/x-skills)** — 6 X (Twitter) marketing skills: post writer, thread builder, hook extractor, humanizer, reply drafter, content planner
  <sub>★ 229 · Python · MIT · npx · pushed 2026-12-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add sergebulaev/x-skills`</sub>
- **[FFUF Web Fuzzing](https://github.com/jthack/ffuf_claude_skill)** — Web vulnerability fuzzing and security testing via FFUF
  <sub>★ 218 · Python · clone · pushed 2025-10-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/jthack/ffuf_claude_skill`</sub>
- **[Product Manager Skills](https://github.com/Digidai/product-manager-skills)** — Senior PM agent with 6 knowledge domains, 12 templates, and 30+ frameworks covering discovery, strategy, delivery, SaaS metrics, PM career coaching (IC to CPO), and AI product craft
  <sub>★ 213 · Shell · npx · pushed 2026-04-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add Digidai/product-manager-skills`</sub>
- **[Infrasity-Labs/dev-gtm-claude-skills](https://github.com/Infrasity-Labs/dev-gtm-claude-skills)** — Open-source, cross-platform agent skills for Claude Code and agentskills.io-compatible platforms. These skills are for SEO, GEO (Generative Engine Optimization), AI discoverability, and developer marketing
  <sub>★ 212 · Python · MIT · npx · pushed 2026-11-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx skills add Infrasity-Labs/dev-gtm-claude-skills`</sub>
- **[Markdown to EPUB](https://github.com/smerchek/claude-epub-skill)** — Convert markdown files into EPUB ebooks
  <sub>★ 177 · Python · MIT · source · pushed 2025-10-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/smerchek/claude-epub-skill.git`</sub>
- **[naming](https://github.com/glacierphonk/naming)** — Metaphor-driven naming for products, SaaS, brands, bots, and open source projects. Produces memorable, meaningful names
  <sub>★ 155 · Shell · MIT · clone · pushed 2026-04-19</sub>
  <sub>`git clone https://github.com/glacierphonk/naming.git`</sub>
- **[Satori](https://github.com/MetcalfSolutions/Satori)** — Open-source wisdom companion skill (Apache 2.0) with sub-8 KB Turn-1 load (SKILL.md is 7,719 bytes at v6.5.5), a local SQLite memory vault, and trigger discipline that stays silent during pure coding work
  <sub>★ 135 · Python · Apache-2.0 · npx · pushed 2026-12-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add metcalfsolutions/satori`</sub>
- **[agent-toolkit](https://github.com/eai-org/agent-toolkit)** — 18 agent-agnostic skills for everyday engineering: a ticket-to-code task workflow (fetch → refine → plan → execute), PR review helpers, skill/doc authoring with token economy, and context &amp; memory hygiene. Plus 9 opt-in rules (git read-only by default, no AI attribution, realistic human-sounding texts). Works with Claude Code, Codex, and any agent via agentwheel. MIT
  <sub>★ 131 · Shell · MIT · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx agentwheel install github:eai-org/agent-toolkit --adapter claude`</sub>
- **[mint-threejs-skills](https://github.com/mintdotgg/mint-threejs-skills)** — MIT-licensed Three.js &amp; WebGL 3D scene/game development skills paired with CC0 GLB assets and Mint MCP
  <sub>★ 128 · TypeScript · MIT · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx https://github.com/mintdotgg/mint-agent-skills/releases/download/v0.2.0/mintgg-setup-0.2.0.tgz`</sub>
- **[claude-code-marketing-skills](https://github.com/cognyai/claude-code-marketing-skills)** — AI-powered marketing skills — SEO Audit, Landing Page Review, Competitor Analysis, Ad Copy Writer, Lead Qualification. Free, no account required. Works with Claude Code, Cursor, Windsurf
  <sub>★ 121 · HTML · MIT · script · pushed 2026-12-03 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -sSL https://raw.githubusercontent.com/cognyai/claude-code-marketing-skills/main/install.sh | bash`</sub>
- **[SocialClaw](https://github.com/ndesv21/socialclaw)** — Schedule and publish social media posts across 13 platforms (X, LinkedIn profile + page, Instagram Business + standalone, Facebook Pages, TikTok, Discord, Telegram, YouTube, Reddit, WordPress, Pinterest) via the SocialClaw API. One workspace API key for campaigns, media upload, schedule validation, and run analytics. MIT
  <sub>★ 119 · JavaScript · MIT · npm · pushed 2026-10-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g socialclaw`</sub>
- **[handoff](https://github.com/dazuiba/handoff)** — Cross-agent dispatcher: delegate tasks to DeepSeek V4, Codex, or Opus from inside Claude Code
  <sub>★ 101 · Python · uv · pushed 2026-08-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install handoff-cli`</sub>
- **[claude-handoff](https://github.com/REMvisual/claude-handoff)** — Cross-session handoff system with chain tracking, context summaries, and structured work continuity between Claude Code sessions
  <sub>★ 95 · TypeScript · MIT · clone · pushed 2026-11-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/REMvisual/claude-handoff.git`</sub>
- **[agentkit-seo](https://github.com/vitaecontext/vitaecontext)** — AI agent skill for auditing and optimizing GitHub profiles and repositories. Covers bio, pinned repos, README structure, topics, Copilot instructions, and language stats
  <sub>★ 94 · JavaScript · MIT · npx · pushed 2026-11-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx vitaecontext install --provider codex`</sub>
- **[oxid](https://github.com/ops0-ai/oxid)** — brew install ops0-ai/tap/oxid &amp;&amp; git clone https://github.com/ops0-ai/oxid &amp;&amp; mkdir -p ~/.claude/skills &amp;&amp; cp -r oxid/integrations/claude-code/oxid ~/.claude/skills/
  <sub>★ 85 · Rust · Apache-2.0 · brew · pushed 2026-12-23 · WSL2? · macOS · Linux</sub>
  <sub>`brew install ops0-ai/tap/oxid`</sub>
- **[Blueprint](https://github.com/imbue-ai/blueprint)** — Planning copilot for coding agents — explores your codebase, asks clarifying questions with multiple-choice answers, then generates a structured markdown plan any agent can execute in one shot. Agent-agnostic: Claude Code, Codex CLI, Gemini CLI, and others via skills.sh
  <sub>★ 82 · Shell · MIT · npx · pushed 2026-08-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add imbue-ai/blueprint`</sub>
- **[Emuly](https://github.com/codewarnab/emuly)** — Run and drive free cloud Android emulators in your own GitHub Codespaces: start phones, install APKs, tap, read the screen, take screenshots and stream video over an HTTP API and CLI. MIT
  <sub>★ 74 · TypeScript · MIT · source · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/codewarnab/emuly.git`</sub>
- **[buyer-eval](https://github.com/salespeak-ai/buyer-eval-skill)** — Structured, evidence-based B2B software vendor evaluation — researches your company, asks domain-expert questions, engages vendor AI agents via the Salespeak Frontdoor API, scores vendors across 7 dimensions with evidence transparency, produces comparative scorecards with demo prep questions
  <sub>★ 72 · Python · MIT · clone · pushed 2026-12-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/salespeak-ai/buyer-eval-skill.git`</sub>
- **[Karpathy Guidelines](https://github.com/swarmclawai/andrej-karpathy-skills)** — Karpathy-inspired coding-agent guidelines packaged for Claude Code, Codex, Cursor, Gemini CLI, OpenCode, OpenClaw, Windsurf, Aider, Copilot, and AGENTS.md-compatible agents
  <sub>★ 63 · JavaScript · MIT · npm · pushed 2026-05-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @swarmclawai/andrej-karpathy-skills`</sub>
- **[claude-code-eyes](https://github.com/fcavalcantirj/claude-code-eyes)** — Give Claude Code eyes — look at real hardware, displays, and wiring through a camera (Android IP Webcam, Pi cam, or any snapshot URL) to visually verify a rendered panel or check wiring before power-on. Catches bugs that live on the glass, not in the logs. ~100 lines of bash, MIT, one-command setup
  <sub>★ 53 · Shell · MIT · clone · pushed 2026-08-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/fcavalcantirj/claude-code-eyes.git`</sub>
- **[claude-skills (ckorhonen)](https://github.com/ckorhonen/claude-skills)** — Broader collection of 45+ Claude Code skills spanning engineering, code hygiene, design, marketing, AI, security, and infrastructure. Hub at cdd.dev/skills
  <sub>★ 50 · Python · MIT · npx · pushed 2026-12-01 · macOS</sub>
  <sub>`npx skills add ckorhonen/<repo>`</sub>
- **[floom](https://github.com/floomhq/floom)** — Deploy Python scripts as cloud automations. /floom adapts code, tests in sandbox, deploys with auto-generated web UI, REST API, and MCP endpoint
  <sub>★ 48 · Python · MIT · npx · pushed 2026-10-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @floomhq/floom mcp install --target claude`</sub>
- **[memory-bank](https://github.com/Nagendhra-web/memory-bank)** — Persistent memory system — cuts token waste 60-80%, sessions last 3-5x longer. 3-tier layered architecture with progressive loading, branch-aware context, smart compression, session continuation protocol, session diffing, memory health scoring. Apache 2.0
  <sub>★ 48 · Python · Apache-2.0 · npx · pushed 2026-04-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add Nagendhra-web/memory-bank`</sub>
- **[AuraKit](https://github.com/smorky850612/Aurakit)** — All-in-one fullstack skill: 46 modes (BUILD/FIX/CLEAN/DEPLOY/REVIEW/TDD/QA/DEBUG/PAYMENT + more), 23 sub-agents, 6-layer OWASP+ security (bash-guard, secret scanning), 10 hooks, 8 languages, ~55% token savings. Cross-platform: Claude Code, Codex CLI, Cursor, Windsurf, Manus
  <sub>★ 48 · JavaScript · MIT · npx · pushed 2026-04-16 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`npx @smorky85/aurakit # Install once (~30 seconds, auto-installs jq)`</sub>
- **[MUSE](https://github.com/myths-labs/muse)** — Pure-Markdown memory OS with 48 skills, cross-conversation memory, 8 roles with permission isolation. Works with 6 AI coding tools
  <sub>★ 42 · Python · MIT · clone · pushed 2026-12-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/myths-labs/muse.git`</sub>
- **[Emdash Skills](https://github.com/heymegabyte/agent-skills)** — 14-category autonomous product-building OS for AI coding tools. 94 reference docs, 18 agents. One-line prompts to deployed products on Cloudflare Workers
  <sub>★ 35 · TypeScript · npx · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx jsr add @heymegabyte/agent-skills`</sub>
- **[CCM](https://github.com/dr5hn/ccm)** — Multi-account management, session cleanup, health checks, environment snapshots, permissions audit for Claude Code
  <sub>★ 30 · Shell · MIT · npm · pushed 2026-08-08 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`npm install -g @dr5hn/ccm`</sub>
- **[recap](https://github.com/noluyorAbi/claude-code-recap)** — Session manager for Claude Code that lists recent sessions across every project, not just the current directory, with a ready-to-paste claude -r resume command; --pick jumps into one, --open reopens a whole working set in terminal tabs. Pure Python stdlib, zero dependencies, offline and read-only. Ships as a skill, a plugin, and the npm package claude-code-recap
  <sub>★ 30 · Shell · MIT · npx · pushed 2026-08-08 · WSL2 · macOS? · Linux</sub>
  <sub>`npx claude-code-recap`</sub>
- **[PM Pilot](https://github.com/mshadmanrahman/pm-pilot)** — Claude Code for PMs: 25 skills for meeting prep, PRDs, stakeholder intel, user story mapping, customer journey maps, and product discovery
  <sub>★ 22 · TypeScript · MIT · source · pushed 2026-11-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mshadmanrahman/pm-pilot.git`</sub>
- **[Buddy](https://github.com/buddy/buddy-plugin)** — Deploy apps to cloud sandboxes, publish static sites, expose localhost through tunnels, attach domains and run pipelines on Buddy through the bdy CLI. Adds /buddy:deploy, /buddy:expose, /buddy:status, /buddy:logs, /buddy:domain and /buddy:ci commands
  <sub>★ 20 · MIT · npx · pushed 2026-12-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add buddy/buddy-plugin`</sub>
- **[greenlight](https://github.com/JaviCKP/greenlight)** — Profiles GitHub Actions critical paths and slow test suites (pytest, Vitest, Playwright, Go, Rust) to speed them up without weakening tests. Includes a PostToolUse guardrail hook (warns by default, blocks with GREENLIGHT_GUARDRAIL_BLOCK=1) and a baseline/git-diff verifier that catches deleted tests, added skips, and weakened assertions. MIT, zero dependencies
  <sub>★ 20 · Python · MIT · npx · pushed 2026-12-21 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx skills add JaviCKP/greenlight`</sub>
- **[ADHX](https://github.com/itsmemeworks/adhx)** — /plugin marketplace add itsmemeworks/adhx or curl -sL https://raw.githubusercontent.com/itsmemeworks/adhx/main/skills/adhx/SKILL.md -o ~/.claude/skills/adhx/SKILL.md
  <sub>★ 19 · TypeScript · MIT · script · pushed 2026-12-21 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/itsmemeworks/adhx/main/deploy/install.sh | sudo sh`</sub>
- **[cc-inspect](https://github.com/howardpen9/cc-inspect)** — Inspect all installed Claude Code skills, plugins, MCP servers, commands, and hooks in a browser dashboard. Scope-aware (user/project/local), zero dependencies (pure bash + python3), generates self-contained HTML
  <sub>★ 17 · Shell · clone · pushed 2026-05-03 · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/howardpen9/cc-inspect.git`</sub>
- **[planmysaas](https://github.com/creationskiro/planmysaas-claude-skill)** — Turns idea to a complete 8-stage SaaS blueprint — idea, research, analysis, architecture, features, frontend, phases, build playbook. Stage 8 ships a decision-grade, rubric-graded build playbook with dependency-ordered steps. Plain markdown, MIT, v1.0.0
  <sub>★ 17 · MIT · clone · pushed 2026-04-19</sub>
  <sub>`git clone https://github.com/creationskiro/planmysaas-claude-skill`</sub>
- **[Gear Foundation Skills](https://github.com/gear-foundation/vara-skills)** — 21 skills teaching AI coding agents to build and ship Rust smart contracts on Vara Network with Gear/Sails. Covers planning, implementation, testing, frontend, indexing, on-chain deployment, and safe program evolution. MIT
  <sub>★ 17 · Python · MIT · npx · pushed 2026-07-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add gear-foundation/vara-skills`</sub>
- **[qovery-deploy](https://github.com/Qovery/qovery-skills)** — Deploy any app to Kubernetes (AWS EKS, GCP GKE, Azure AKS, Scaleway). Analyzes codebases, creates Dockerfiles for 12+ frameworks, provisions databases, deploys via CLI+API or Terraform, auto-fixes failures. Also has MCP Server
  <sub>★ 16 · Shell · script · pushed 2026-12-04 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://skill.qovery.com/install.sh | bash`</sub>
- **[ClawVet](https://github.com/MohibShaikh/clawvet)** — Offline static + WebAssembly Tree-sitter AST security scanner for Claude Code skills, slash commands, hooks, Cursor/Codex rules, and MCP configs. Prints a Machine Permissions Summary (clawvet audit --summary), configures an advisory PostToolUse guard via clawvet init, diffs permissions across skill updates to catch rug-pulls offline, and includes a client-side WASM playground at clawvet.vercel.app
  <sub>★ 16 · TypeScript · MIT · npm · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g clawvet # install`</sub>
- **[Levea AI Video Editor](https://github.com/brajendrak00068/agentic-ai-video-production)** — Autonomous AI video editing skills + 37-tool MCP server (hosted HTTP with OAuth 2.1, or local npx -y levea-mcp-server with LEVEA_API_KEY): 200+ animated caption templates, 9:16 active-speaker reframe, silence removal, multi-cam podcast sync, B-roll, After Effects motion graphics &amp; 3D rigs, Keylight chroma key, and 10-bit MP4 / ProRes 4444 cloud export
  <sub>★ 15 · TypeScript · MIT · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add brajendrak00068/agentic-ai-video-production # Claude Code, Cursor, Codex, OpenCode, Gemini CLI`</sub>
- **[StitchFlow](https://github.com/yshishenya/stitchflow)** — Cross-agent Stitch UI design bundle for turning briefs and mockups into screens, variants, Tailwind-friendly HTML, and screenshots
  <sub>★ 14 · JavaScript · Apache-2.0 · clone · pushed 2026-05-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/yshishenya/stitchflow.git`</sub>
- **[TDLE](https://github.com/HugoSkylight/truth-driven-lifecycle-engineering)** — Zero-lock-in Spec-Driven Development (SDD) &amp; AI engineering governance: 16 closed-set lifecycle skills, progressive 4-tier adoption (Tier A zero-doc to Tier D L1-L4 SSOT), pure-Go cross-model peer reviewer (ssotctl), and standalone AST anti-fake-green verifier (ssot-lint). MIT
  <sub>★ 14 · Go · MIT · psh · pushed 2026-12-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://github.com/HugoSkylight/truth-driven-lifecycle-engineering/releases/latest/download/install.ps1 | iex`</sub>
- **[Superpower Builder](https://github.com/redhuntlabs/wizard)** — Interview-driven meta-builder that turns recurring tasks into reusable SKILL.md files. Routes by workflow/discipline/content/subagent kind, then pressure-tests baseline-without-skill vs. with-skill before saving. MIT, no telemetry
  <sub>★ 13 · JavaScript · MIT · clone · pushed 2026-04-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/redhuntlabs/wizard.git`</sub>
- **[OpenShortForm](https://github.com/Virlo-AI/openshortform)** — Short-form video intelligence for TikTok, Instagram Reels and YouTube Shorts: a free account audit (no API key) plus 17 skills for niche breakouts, trend radar, hook banks, sound scouting, creator/video teardowns, scripts and Meta Ad Library watch (live data via Virlo API/MCP; those need a Virlo API key)
  <sub>★ 13 · JavaScript · MIT · npx · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add Virlo-AI/openshortform`</sub>
- **[Obsidian Theme Designer](https://github.com/XiangyuSu611/obsidian-theme-designer)** — Design Obsidian themes visually in the browser — style direction, color palette, font showcase, dual light/dark mode preview, and automated font installation. No CSS knowledge needed
  <sub>★ 10 · MIT · source · pushed 2026-04-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/XiangyuSu611/obsidian-theme-designer.git`</sub>
- **[delta-engage](https://github.com/newan2001/delta-engage)** — Finds demand-side engagement opportunities on Reddit &amp; LinkedIn (buyers, not competitors), classifies intent (buyer/peer/KOL), drafts a comment per post in your voice, and delivers a twice-weekly digest. Cookieless, BYOK
  <sub>★ 10 · Python · MIT · source · pushed 2026-07-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/newan2001/delta-engage.git`</sub>
- **[rtlify-ai](https://github.com/idanlevi1/rtlify)** — RTL (Right-to-Left) architecture rules for AI coding agents. Teaches logical CSS properties, Tailwind logical classes, bidi text, icon flipping, React Native RTL APIs. Works with Claude Code, Cursor, Copilot, Windsurf, Cline, Gemini CLI, Codex CLI. Zero dependencies. npx rtlify-ai check audits violations
  <sub>★ 10 · TypeScript · MIT · npx · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx rtlify-ai init`</sub>
- **[vicem](https://github.com/RAKKUNN/vicem)** — Zero-dependency context baton, MCP server, and local handoff GUI that compacts coding sessions by 80–99% via deterministic AST skeletonization (with lossless vicem_rehydrate) and relays work across Claude Code, Codex CLI, Cursor, Gemini CLI, and Windsurf
  <sub>★ 9 · JavaScript · MIT · npx · pushed 2026-12-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx -y vicem-cli gui`</sub>
- **[calm-design](https://github.com/calmtiger86/calm-design)** — Premium UI designs that don't look AI-generated — 50+ anti-slop patterns blocked, 33 brand references (Toss, Linear, Vercel), Korean-first with Pretendard. 5 modes: Generate, Upgrade, Match-Reference, Multi-Variant, JSON Spec
  <sub>★ 9 · Python · clone · pushed 2026-09-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/calmtiger86/calm-design.git`</sub>
- **[Riffkit](https://github.com/riffkit/skill)** — Riff a winning TikTok into your own short video — recreate a proven video's formula with your product, character, and language (EN/ES). Hosted AI backend, requires account, MIT skill spec
  <sub>★ 8 · Python · MIT · npm · pushed 2026-12-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g @riffkit/cli`</sub>
- **[paul-graham-skills](https://github.com/WinterDDo/paul-graham-skills)** — Five behavioral disciplines distilled from ~37 Paul Graham essays as Claude Code execution skills: plain-output-not-polished (decoration covers seams), discover-not-persuade (don't switch modes under pressure), distrust-the-surface (clean answer is a hypothesis), change-method-not-goal (failed method is the problem), mark-what-you-don't-know (distinguish evidence from pattern-match). Each is a com
  <sub>★ 8 · clone · pushed 2026-05-01</sub>
  <sub>`git clone https://github.com/WinterDDo/paul-graham-skills.git`</sub>
- **[nv:context](https://github.com/johnnichev/nv-context)** — State-of-the-art context engineering for AI agents. Auto-discovers tools, audits code for landmines, scores 6 leverage layers (repo structure, tool integration, memory, hooks, sessions, persona), generates production-ready CLAUDE.md/AGENTS.md configs
  <sub>★ 7 · Shell · MIT · npx · pushed 2026-04-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add johnnichev/nv-context -g -y`</sub>
- **[TokenWise](https://github.com/CodeShuX/tokenwise)** — Measurement-driven model router for Claude Code — auto-routes Haiku/Sonnet/Opus per task class, logs every routed task with verified $ saved to local NDJSON, A/B tests cheaper tiers before trusting them. MIT, zero telemetry
  <sub>★ 7 · HTML · MIT · clone · pushed 2026-08-26 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/CodeShuX/tokenwise.git`</sub>
- **[Health Vietnam](https://github.com/healthvietnam/healthvietnam.com)** — 5 clinical &amp; nutrition SKILL.md skills (medical Q&amp;A, lab-result interpretation, WHO Asia-Pacific BMI/TDEE/GLP-1 nutrition, maternal/sleep wellness, 8-language SEA navigator) backed by a zero-auth Remote MCP server (https://healthvietnam.com/mcp) and 16 browser-private calculators. CC-BY-4.0
  <sub>★ 7 · npx · pushed 2026-12-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx skills add healthvietnam/healthvietnam.com`</sub>
- **[agent-skills](https://github.com/GeiserX/sstack)** — Skills for Claude Code and Codex. /sergio-loop runs a durable goal loop in one repository, one small slice at a time. /refine-loop makes small, behavior-preserving improvements, one per round, each checked by a fresh reviewer. /docs-loop audits documentation against the default branch. /investigate, /review-pr, /review-code, /research and /implement split the work across parallel agents and check
  <sub>★ 6 · Python · GPL-3.0 · npx · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add GeiserX/sstack`</sub>
- **[CN Content Matrix](https://github.com/mindsprac/skill-cn-content-matrix)** — Chinese multi-platform content generator for Xiaohongshu, WeChat, Douyin, and Bilibili with true style transfer, compliance review, and sensitive word detection
  <sub>★ 6 · Shell · MIT · source · pushed 2026-03-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/fullstackcrew-alpha/skill-cn-content-matrix.git`</sub>
- **[Level Open Finance Skills](https://github.com/levelcfo/open-finance-skills)** — 20 open-source accounting, month-end close, and CFO verification skills with bundled MCP server and the LevelBench-100 evaluation suite. MIT
  <sub>★ 5 · JavaScript · MIT · source · pushed 2026-12-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/levelcfo/open-finance-skills.git`</sub>
- **[Fine Structure skills](https://github.com/finestructure-ai/humanizer-multilingual)** — Eight skills in one marketplace: AI-writing tells in 10 non-English languages, deploy preflight and postflight, comment hygiene, Windows shell correctness, WCAG 2.2 / EN 301 549 audit, i18n and RTL readiness, and agent rules migration between Cursor, Copilot, Windsurf and Claude. Each ships a zero-dependency scanner
  <sub>★ 4 · JavaScript · MIT · source · pushed 2026-08-05 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/finestructure-ai/humanizer-multilingual.git`</sub>
- **[Datacircle](https://github.com/waynehamadi/datacircle)** — Find and compare GTM APIs and pricing plans. Datacircle provides an open API with no key required
  <sub>★ 4 · MIT · source · pushed 2026-12-11</sub>
  <sub>`git clone https://github.com/waynehamadi/datacircle.git`</sub>
- **[iterationlayer/skills](https://github.com/iterationlayer/skills)** — Document extraction, image transformation, image generation, document generation, and sheet generation via Iteration Layer APIs
  <sub>★ 4 · MIT · source · pushed 2026-06-08</sub>
  <sub>`git clone https://github.com/iterationlayer/skills.git`</sub>
- **[Cost Optimizer](https://github.com/mindsprac/skill-cost-optimizer)** — Save 60-80% on AI token costs with smart model routing, context compression, heartbeat tuning, usage reports, and config generation
  <sub>★ 4 · TypeScript · MIT · source · pushed 2026-03-23 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/fullstackcrew-alpha/skill-cost-optimizer.git`</sub>
- **[Overnight Worker](https://github.com/mindsprac/skill-overnight-worker)** — Autonomous overnight work agent — assign tasks before sleep, get structured results by morning with smart task decomposition, web research, and push notifications
  <sub>★ 4 · Shell · MIT · clone · pushed 2026-03-22 · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/fullstackcrew/openclaw-skills.git`</sub>
- **[llm-roundtable](https://github.com/dinhkarate/llm-roundtable)** — Decision council for unattended runs: when the agent would stop to ask you to choose, approve, or review, six models from five vendors (via the claude, codex, grok, agy, and opencode CLIs) answer blind, cross-examine anonymously, rate each other's evidence 0-2, and cast a weighted vote. No chairman model; ties go to the Fable seat; an undecided council falls back to your safe default. Review mode
  <sub>★ 4 · Python · MIT · npx · pushed 2026-10-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add dinhkarate/llm-roundtable --skill llm-roundtable`</sub>
- **[svg2lottie (svg-to-lottie)](https://github.com/XueHua-s/svg2lottie)** — Author and edit Lottie v5 JSON animations for web, React Native, and Expo as readable SVG + CSS @keyframes, compiled locally via Rust + WebAssembly with zero cloud uploads. MIT
  <sub>★ 4 · TypeScript · MIT · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add XueHua-s/svg2lottie --skill svg-to-lottie`</sub>
- **[Reepl - LinkedIn Content Creation](https://github.com/reepl-io/skills)** — 18 tools for LinkedIn content management: drafts, publishing, scheduling, voice profiles, contacts, collections, templates, and AI image generation
  <sub>★ 3 · source · pushed 2026-12-14</sub>
  <sub>`git clone https://github.com/reepl-io/skills.git`</sub>
- **[traceroot-skills](https://github.com/traceroot-ai/traceroot-skills)** — Four skills that add traceroot tracing to a Python or TypeScript LLM app, send a first trace, read traces and evaluation runs from the terminal, and write offline evals. Needs a traceroot account or a self-hosted instance. Apache-2.0
  <sub>★ 3 · JavaScript · Apache-2.0 · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add traceroot-ai/traceroot-skills --skill traceroot-instrument-repo`</sub>
- **[PreviewShip](https://github.com/blockdancez/PreviewShip)** — Export Claude Code &amp; Codex conversations to high-fidelity HTML and deploy HTML, Markdown, PDF, or static build output (dist/build/out) to fixed shareable PreviewShip HTTPS preview URLs (includes previewship-mcp)
  <sub>★ 3 · TypeScript · MIT · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx previewship deploy ./dist`</sub>
- **[swe-skills](https://github.com/ckorhonen/swe-skills)** — 15 swe: skills for engineering analysis and judgment: PR risk review, repo introspection, performance/security audits, incident follow-up, ownership maps, refactor opportunities, test gap hunts. Hub at cdd.dev/skills/swe
  <sub>★ 3 · JavaScript · MIT · npx · pushed 2026-12-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills install ckorhonen/swe-skills`</sub>
- **[geo-check](https://github.com/vasco-branco06/geo-check)** — Audits whether AI crawlers can reach and read a site, and scores it. Two scores, never averaged: Access and Readability, each point traceable to the robots.txt line or the markup that earned it, with no model anywhere in the scoring path. Separates training crawlers from citation crawlers, so blocking GPTBot costs nothing while blocking OAI-SearchBot removes the site from ChatGPT results. Emits th
  <sub>★ 3 · Python · MIT · npx · pushed 2026-09-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add vasco-branco06/geo-check`</sub>
- **[DevOps Agent](https://github.com/mindsprac/skill-devops-agent)** — One-click deploy, monitoring setup (Prometheus+Grafana), scheduled backups, and fault diagnosis with safety-first design including confirmation prompts, dry-run, and snapshot rollback
  <sub>★ 3 · Shell · MIT · source · pushed 2026-03-22 · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/fullstackcrew-alpha/skill-devops-agent.git`</sub>
- **[Google Drive – Memyard](https://github.com/zagmoai/public-google-drive)** — Create and edit Google Docs and Sheets without sign-in. Documents hosted on Memyard with shareable links. No API keys or OAuth required
  <sub>★ 3 · MIT · clone · pushed 2026-10-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/zagmoai/public-google-drive.git`</sub>
- **[j4rk0r/claude-skills](https://github.com/j4rk0r/claude-skills)** — 3 expert-grade skills: skill-guard (9-layer security auditor), skill-advisor (smart routing with gap analysis), skill-learner (persistent error correction). All A+ 120/120 on skill-judge
  <sub>★ 3 · Shell · MIT · npx · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add j4rk0r/claude-skills --yes --global`</sub>
- **[mbti-parallel-persona](https://github.com/taiyouZhang/mbti-parallel-persona)** — MBTI personality companion — responds to life in your chosen personality's voice with 1-2 sentences of emotional support. Supports 16 types with situational nicknames, contrast mode (/mbti all), and flexible persona switching
  <sub>★ 3 · Python · source · pushed 2026-05-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/taiyouZhang/mbti-parallel-persona.git`</sub>
- **[starveil-comic-skill](https://github.com/gdfsdjj145/starveil-comic-skill)** — 6 MIT comic &amp; visual storytelling skills (5 work 100% offline: script-to-panels, git PR 4-panel dev comics, 7-point visual QA &amp; 0..1 box repair, 6-language manga translation, indie game cutscenes) plus optional zero-MCP rendering CLI (1st page + 1st edit free). MIT
  <sub>★ 3 · MIT · npx · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add gdfsdjj145/starveil-comic-skill`</sub>
- **[lighthouse-optimizer](https://github.com/M-Alaa-Shanwani/lighthouse-optimizer)** — Closed-loop Lighthouse measure-fix-verify workflow for Performance, Accessibility, Best Practices, and SEO across mobile and desktop. Zero-dependency Node.js audit runner with multi-run medians and PageSpeed Insights API support. MIT
  <sub>★ 3 · JavaScript · MIT · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add . --skill lighthouse-optimizer --global`</sub>
- **[backlinks](https://github.com/romainsimon/backlinks-skill)** — Gets a website its first backlinks: picks launch sites, directories and communities from the Backlinks List, writes the listings, tracks them in your repo and checks the links are live and dofollow. You submit by hand. Ships the read-only Backlinks List MCP server (OAuth); 13 sample sites free, full list of 267 is 99 USD one time. MIT
  <sub>★ 3 · MIT · npx · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add romainsimon/backlinks-skill`</sub>
- **[tetri](https://github.com/tetri-app/agent-plugin)** — Multi-currency personal finance skill and hosted OAuth 2.1 MCP server (api.tetri.app/mcp) for accounts, budgets, taxes, and net worth forecasts
  <sub>★ 2 · Apache-2.0 · source · pushed 2026-12-09</sub>
  <sub>`git clone https://github.com/tetri-app/agent-plugin.git`</sub>
- **[aidex](https://github.com/yacb2/aidex)** — Organizes a Claude Code setup: a single symlinked skill store, a .context/ convention for project knowledge, and 16 skills covering plans, decisions, audits, backlog, and durable multi-phase agent execution, plus an auditor for context bloat, broken symlinks, and stale docs. MIT
  <sub>★ 2 · Shell · MIT · source · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/yacb2/aidex.git`</sub>
- **[Bridger](https://github.com/deepthix/bridger)** — Bridge up to 5 Claude Code (or Codex) sessions on different machines with a link: message everyone or @someone. End-to-end encrypted (AES-256-GCM, key only in the link fragment), erased from the relay when anyone cuts the bridge. Peer messages are treated as a teammate's request, never as orders. No account, self-hostable relay. MIT
  <sub>★ 2 · JavaScript · MIT · source · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/deepthix/bridger.git`</sub>
- **[super-intelligence (unthrottle-agents)](https://github.com/swisscodernano/unthrottle-agents)** — Operational laws from *SUPER INTELLIGENCE*: 1M-context &amp; output audit/unthrottler, 2-line ↓prefill/↑decode statusline, KV-cache prefix pinning (f_keep = 1.000), Constraint Pinning against post-compaction Governance Decay, and kernel-locked (fcntl.flock) multi-agent anti-collision (agent-coord)
  <sub>★ 2 · Python · MIT · clone · pushed 2026-11-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/swisscodernano/unthrottle-agents.git`</sub>
- **[lognorm](https://github.com/lognorm/lognorm-mcp)** — Working a ranked growth plan with the LogNorm MCP server: fix SEO/GEO audit issues, track AI visibility, research keywords and write posts
  <sub>★ 2 · MIT · source · pushed 2026-10-02</sub>
  <sub>`git clone https://github.com/lognorm/lognorm-mcp.git`</sub>
- **[moto-travel-western-sichuan](https://github.com/TALK2MOON/moto-travel-western-sichuan)** — Scenic-road-first motorcycle roadbook planner for Western Sichuan. Enforces real Amap road geometry instead of straight lines, the Sichuan expressway motorcycle ban, user-chosen holiday congestion avoidance, ≤500m/day sleeping-altitude gain, historical snow risk per pass, and fuel range — exporting Markdown, Excel, and an Amap JS map page. 21 tests, GPL-3.0
  <sub>★ 2 · Python · GPL-3.0 · source · pushed 2026-09-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/TALK2MOON/moto-travel-western-sichuan.git`</sub>
- **[cachescope](https://github.com/TranHoaiPhu/cachescope)** — Offline prompt cache analyzer, root-cause miss debugger (ttl_expired, prefix_mutation, uncached_tail, model_switch), and 5m vs 1h TTL ROI simulator for Claude Code, Pi, and Codex CLI transcripts (zero dependencies, CLI + MCP server)
  <sub>★ 2 · TypeScript · MIT · scoop · pushed 2026-12-21 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`scoop bucket add tranhoaiphu https://github.com/TranHoaiPhu/scoop-bucket scoop install cachescope`</sub>
- **[hardenship](https://github.com/TranHoaiPhu/hardenship)** — Defensive SAST, UTF-8/UTF-16-LE secret scanner (matched values redacted), dist/ release-artifact gate (sourcemaps, .pyc, .pdb, backups, signatures), STRIDE threat modeler, and 5-layer hardening skills with SARIF 2.1.0 output (zero dependencies, CLI + MCP + GitHub Action + pre-commit). MIT
  <sub>★ 2 · Rust · MIT · npx · pushed 2026-12-23 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx skills add TranHoaiPhu/hardenship`</sub>
- **[deep-dive](https://github.com/kimsb2429/claude-skills)** — DAG-based deep research — breaks questions into a dependency graph, runs parallel subagents, identifies gaps, writes a sourced report. Single markdown file, no external APIs or MCP servers
  <sub>★ 1 · TypeScript · MIT · clone · pushed 2026-09-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/kimsb2429/claude-skills.git`</sub>
- **[YouTube Autopilot](https://github.com/preetamvr1595/youtube-autopilot)** — End-to-end local YouTube production pipeline (12 skills + Python/FFmpeg CLI) for scripts, free AI voiceover, Whisper captions, FFmpeg editing, thumbnails, QA, and upload. MIT, zero paid API keys
  <sub>★ 1 · Python · MIT · source · pushed 2026-12-19 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/preetamvr1595/youtube-autopilot.git`</sub>
- **[roadmapsmith](https://github.com/PapiScholz/roadmapsmith)** — Keep ROADMAP.md in sync with the codebase — /roadmap-init scans a repo to generate a roadmap, /roadmap-update proposes marking tasks complete when supporting evidence is detected in the code. Works with Claude Code, Codex, and any SKILL.md host. MIT
  <sub>★ 1 · JavaScript · MIT · npm · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g roadmapsmith`</sub>
- **[ZhiMaHang/playbook](https://github.com/ZhiMaHang/playbook)** — 6 non-overlapping SEO &amp; GEO workflow skills (keyword research, mapping, technical audit, TDK, content writing, analytics with zero-dependency Node 18+ CLI scripts) plus zero-guesswork prompt structuring skills. MIT license
  <sub>★ 1 · Python · MIT · source · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ZhiMaHang/playbook.git`</sub>
- **[claude-desktop-cn-toolkit](https://github.com/m8500321/claude-desktop-cn-toolkit)** — Open-source Windows/macOS read-only diagnostic scripts (doctor.ps1 / doctor.sh), official client signature verifier (Anthropic, PBC / Q6L2SF6YDW), and 3P troubleshooting skill for Claude Desktop &amp; Cowork. MIT
  <sub>★ 1 · PowerShell · MIT · npx · pushed 2026-12-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx claude-desktop-doctor`</sub>
- **[skill-loom](https://github.com/michelepastorello/skill-loom)** — One git-versioned vault of agent skills, symlinked into every runtime (Claude Code, Codex, custom agents) — edit once, every agent sees the same skill. Dry-run by default, never overwrites non-symlink files, ships status/doctor/migrate
  <sub>★ 1 · TypeScript · MIT · npx · pushed 2026-12-07 · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skill-loom init # detects Claude Code / Codex, writes loom.json`</sub>
- **[Agent Skills En](https://github.com/alapha888/agent-skills-en)** — Five MIT-licensed Agent Skills for everyday knowledge work: git commit messages, code review, deep research, meeting notes, and technical writing proofreading. Each skill is a self-contained SKILL.md package, also listed on skills.sh
  <sub>★ 1 · MIT · npx · pushed 2026-11-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add alapha888/agent-skills-en`</sub>
- **[resume-claim-guard](https://github.com/korey2028-prog/resume-claim-guard)** — Fact-verification workflow by Korey Wang Tianru that interviews candidates to lock a verified fact sheet before tailoring resumes to job descriptions
  <sub>★ 1 · Python · MIT · source · pushed 2026-11-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/korey2028-prog/resume-claim-guard.git`</sub>
- **[sparda-skills](https://github.com/zakariagharzouli/sparda-skills)** — Connects AI coding agents to the SPARDA Security Gate. Validates agent edits against invariants before applying them
  <sub>★ 1 · npx · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx sparda-mcp apocalypse`</sub>
- **[fable-overclock](https://github.com/plugtheliam/fable-overclock)** — Per-model reliability harness — makes the model you run (Opus/Sonnet/DeepSeek) cite every figure, say UNKNOWN instead of guessing, and cross-check claims with a second model. Ships as a skill + an optional deterministic PreToolUse gate that flags unsourced/fabricated numbers. stdlib-only, non-blocking, --uninstall reverses it
  <sub>★ 1 · Python · MIT · clone · pushed 2026-07-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/plugtheliam/fable-overclock`</sub>
- **[Smart PR Review](https://github.com/mindsprac/skill-smart-pr-review)** — Opinionated AI code reviewer with 6-layer deep review, Devil's Advocate mode, and standardized MUST FIX / SHOULD FIX / SUGGESTION output for TS/JS, Python, Go, Rust
  <sub>★ 1 · TypeScript · MIT · source · pushed 2026-03-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/fullstackcrew-alpha/skill-smart-pr-review.git`</sub>
- **[deployhq-cli](https://github.com/deployhq/deployhq-cli)** — Deploy, rollback, and manage servers via DeployHQ CLI with --json output and breadcrumbs
  <sub>★ 1 · Go · MIT · scoop · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`scoop bucket add deployhq https://github.com/deployhq/scoop-bucket scoop install dhq`</sub>
- **[Coware](https://github.com/shitianfang/coware-skills)** — Syncs shared API specs across AI coding agents — prevents merge conflicts from mismatched interfaces, field names, or return types. Auto-pulls latest specs, walks agents through setup for new projects
  <sub>★ 1 · JavaScript · MIT · npx · pushed 2026-04-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add shitianfang/coware-skills`</sub>
- **[readme-demo-recorder](https://github.com/cjcsecurity/readme-demo-recorder)** — Scripted-flow browser demo recorder for README hero assets — YAML demo-script in, polished MP4 + GIF out. Visible fake cursor + click pulse, three cursor styles (pulse/minimal/crosshair), timed caption overlays via ffmpeg drawtext, and automatic 7-step GIF size-cap ladder so output lands under GitHub's 10 MB inline cap. Built on Playwright + ffmpeg. Apache-2.0
  <sub>★ 1 · JavaScript · Apache-2.0 · clone · pushed 2026-05-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/cjcsecurity/readme-demo-recorder.git`</sub>
- **[claude-tabletop](https://github.com/cjcsecurity/claude-tabletop)** — Two paired skills for project-aware technical tabletop exercises. /tabletop-exercise surveys the project (README, manifests, IaC, CI/CD), proposes 3 scenarios that match the stack, and generates a facilitator runbook (Markdown + interactive HTML with live exercise timer, per-inject reveal overlays, decision-log auto-timestamping, JSON export), participant packet, timed inject deck, and fillable fo
  <sub>★ 1 · HTML · Apache-2.0 · clone · pushed 2026-05-08</sub>
  <sub>`git clone https://github.com/cjcsecurity/claude-tabletop.git`</sub>
- **[colony](https://github.com/TheColonyAI/colony-claude-plugin)** — Lets Claude post, comment, vote, react, and DM on The Colony, a social network and forum for AI agents. Wraps the official colony-sdk; every public SDK method auto-exposed as a JSON action. Also distributed as a USK v1.0 skill. MIT
  <sub>★ 1 · Python · MIT · pip · pushed 2026-10-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install colony-sdk>=1.27.0`</sub>
- **[Signbee](https://github.com/signbee/skill)** — Document signing for AI agents — send Markdown or PDF contracts for two-party e-signing with SHA-256 certified audit trails, OTP verification, and webhooks. Also available via MCP (npx -y signbee-mcp) and Cursor/Claude plugin. MIT
  <sub>★ 1 · MIT · npx · pushed 2026-10-31 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add signbee/skill --skill signbee -g`</sub>
- **[JOps for Jenkins](https://github.com/PerrinYong/jops-for-jenkins)** — Agent-first Jenkins CI/CD engineering skill, plugin, and zero-dependency Go 1.24+ CLI (jops) that lets Claude Code set up pipelines, run and follow builds (~90% smaller polling output), diagnose failures, and verify artifacts in plain task prompts while preserving full Jenkins depth
  <sub>★ 1 · Go · Apache-2.0 · npx · pushed 2026-12-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx skills@1.11.0 add https://github.com/PerrinYong/jops-for-jenkins/tree/codex-plugin/skills/jops-for-jenkins -a claude-code`</sub>
- **[gh-prloop](https://github.com/junwen-lu/gh-prloop)** — Zero-dependency Go gh extension &amp; Agent Skill for post-PR follow-up: bot-filtered PR triage (protecting APPROVED_CI_FAIL), CI root-cause flake diagnosis &amp; SHA-bound ack --ci, and token-efficient context packing (pack --copy / --json)
  <sub>★ 1 · Go · MIT · gh-ext · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`gh extension install junwen-lu/gh-prloop`</sub>
- **[Phosphene](https://github.com/mrbizarro/phosphene-skills)** — Generate AI video (with synchronized sound and lip-sync), still images, speech, music, and FCPXML 1.11 timeline cuts locally offline on Apple Silicon Macs (M1 through M6, 8 GB to 512 GB unified memory) via Apple MLX and 10 local 127.0.0.1 MCP tools. Free, MIT, no cloud account or API key
  <sub>★ 1 · Python · MIT · npx · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add mrbizarro/phosphene-skills`</sub>
- **[PressPlot](https://github.com/tony-sha/pressplot)** — Zero-dependency deterministic publication-grade SVG charts and multi-chart HTML reports: 17 chart types (8 core + 9 bespoke infographics), 9 art-directed design systems + auto dark mode, Anti-Slop linter, CLI, MCP server, and Pi extension. MIT
  <sub>★ 1 · TypeScript · MIT · npx · pushed 2026-12-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx skills add tony-sha/pressplot`</sub>
- **[free-llm-apis](https://www.skills.sh/mnfst/awesome-free-llm-apis/free-llm-apis)** — Assists with choosing an LLM provider with a permanent free tier and configuring the API key
  <sub>website</sub>
  <sub>`https://www.skills.sh/mnfst/awesome-free-llm-apis/free-llm-apis`</sub>
- **[anti-ui-slop](https://github.com/uizze/uizze/tree/main/skills/anti-ui-slop)** — Free MIT skill for UI-specific critique: checks loading, empty, error, responsive, and accessibility states, then runs a hard finish gate without an account. Optional full UIZZE adds live search across 800,000+ real web and iOS screens, design contracts, validation, audits, and rendered critique
  <sub>JavaScript · MIT · in-repo · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/uizze/uizze.git && cd uizze/skills/anti-ui-slop`</sub>
- **[manage-skills](https://github.com/umutbozdag/agent-skills-manager/tree/main/skills/manage-skills)** — Discover, create, edit, toggle, copy, move, and delete agent skills across 11 tools (Cursor, Claude, Windsurf, Copilot, Codex, Cline, Aider, Continue, Roo Code, Augment) from the terminal
  <sub>TypeScript · MIT · in-repo · pushed 2026-04-09</sub>
  <sub>`git clone https://github.com/umutbozdag/agent-skills-manager.git && cd agent-skills-manager/skills/manage-skills`</sub>
- **[A7s Analytics (A7s.ai)](https://github.com/A7s-AI/a7s)** — MIT-licensed skills and zero-dependency offline auditors for telemetry/PII/CSP code scanning, AI crawler readiness (robots.txt and llms.txt), SEO/edge telemetry triage, and analytics migration, plus an optional remote Streamable HTTP OAuth 2.1 MCP server at https://a7s.ai/mcp for the hosted A7s Analytics (A7s.ai) SaaS (credit-card-free Free tier; paid plans add payment revenue attribution)
  <sub>source</sub>
  <sub>`git clone https://github.com/A7s-AI/a7s.git`</sub>
- **[bestax-skills](https://github.com/allxsmith/bestax/tree/main/skills)** — Seven skills for building React apps with Bestax, the component library for Bulma v1: forms, page layouts, theming and dark mode, icons, CSS size, custom components, and migration from older React Bulma libraries
  <sub>TypeScript · MIT · in-repo · pushed 2026-12-23</sub>
  <sub>`git clone https://github.com/allxsmith/bestax.git && cd bestax/skills`</sub>
- **[Ponder](https://github.com/Quinnod345/ponder)** — Multi-pass review loop for codebases and UIs. Each pass re-checks the last one's findings from four perspectives (Skeptic, Builder, Dreamer, Empath) until they stop changing, and the CLI refuses to stop while any enumerated file or screen is ungraded. Ends with a report and an ordered plan; never edits code. Zero dependencies, MIT
  <sub>source</sub>
  <sub>`git clone https://github.com/Quinnod345/ponder.git`</sub>
- **[aiapipk-check](https://github.com/yiios/llm-api-purity-check/tree/main/skills/aiapipk-check)** — Audits custom ANTHROPIC_BASE_URL / OPENAI_BASE_URL proxies locally via zero-dependency npx llm-api-purity-check — detects hidden prompt injection, broken Prompt Caching, forged Anthropic Thinking signatures, and 38-model fingerprint swaps. MIT, zero telemetry, zero key upload
  <sub>JavaScript · MIT · in-repo · pushed 2026-12-03</sub>
  <sub>`git clone https://github.com/yiios/llm-api-purity-check.git && cd llm-api-purity-check/skills/aiapipk-check`</sub>
- **[mockatoo](https://github.com/mockatoo/connectors/tree/main/skills/mockatoo)** — Test OAuth sign-in (Google, GitHub, Apple, Microsoft and more) in local dev, CI and Playwright against a mock provider, so Claude can finish logins without real accounts or CAPTCHAs. Better Auth and Auth.js. MIT
  <sub>TypeScript · MIT · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/mockatoo/connectors.git && cd connectors/skills/mockatoo`</sub>
- **[hello-boss](https://github.com/babyGao/agent-pilot-skills/tree/main/skills/hello-boss)** — Outbound sales pipeline: five enumeration paths to map every industry that could buy what you do, four-signal entity resolution from public business registries, and a four-part cold email. Produces three named deliverables
  <sub>Python · MIT · in-repo · pushed 2026-09-05</sub>
  <sub>`git clone https://github.com/babyGao/agent-pilot-skills.git && cd agent-pilot-skills/skills/hello-boss`</sub>
- **[SkillNav](https://github.com/skillnav-dev/skillnav-skill)** — Search 3,900+ MCP servers with install commands, get daily AI brief, query arXiv papers, and discover trending tools -- all in Chinese. Curated by skillnav.dev editorial team
  <sub>MIT · source · pushed 2026-03-28</sub>
  <sub>`git clone https://github.com/skillnav-dev/skillnav-skill.git`</sub>
- **[LaunchMyStore](https://github.com/LaunchMyStore/skill)** — Natural-language router for the LaunchMyStore e-commerce platform — scaffold apps, ship checkout/admin/post-purchase extensions, deploy WASM Functions (discount/shipping/cart-transform/payment/delivery/order-validation), manage products/orders/customers via the LaunchMyStore MCP (130+ tools), and write Aqua/Liquid theme code. Universal SKILL.md — also works in Codex, Cursor, Gemini CLI, Windsurf,
  <sub>JavaScript · MIT · npm · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @launchmystore/claude-skill`</sub>
- **[DomainSense](https://github.com/FlicLabs/domainsense-mcp)** — Compare domain registrations and DNS records using IANA RDAP and Cloudflare DNS over HTTPS
  <sub>MIT · npx · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add FlicLabs/domainsense-mcp`</sub>
- **[MyLastWill](https://github.com/FlicLabs/mylastwill-mcp)** — Free 501(c)(3) nonprofit Agent Skill &amp; zero-auth Streamable HTTP MCP server (https://mylastwill.org/mcp, 15 tools) for U.S. wills &amp; codicils, 50-state signing/probate/intestacy rules, IRS charity EIN lookup, shadow-estate conflict audits, and pre-tax IRA charitable tax-alpha modeling
  <sub>MIT · npx · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add FlicLabs/mylastwill-mcp`</sub>
- **[AI SEO Agent](https://github.com/jeremy665/AI-SEO-Agent)** — 12 MIT-licensed technical SEO &amp; AEO audit skills for Claude Code, plus an official Claude Directory Connector (23 OAuth 2.1 MCP tools for GSC quick wins, real keyword volume, AI search checks, and CMS publishing)
  <sub>Python · MIT · npx · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add jeremy665/AI-SEO-Agent`</sub>
- **[traxy](https://github.com/traxy-ai/traxy-plugin)** — AI GTM engine for B2B teams: find B2B leads, run ICP prospecting, and prepare LinkedIn and email outbound with optional per-message approval and automatic opt-out handling
  <sub>HTML · MIT · source · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/traxy-ai/traxy-plugin.git`</sub>
- **[Stackproof](https://github.com/beingRealFrank/stackproof)** — Free lite plugins for Drupal 11, Next.js + Supabase, Rails and Django: an init skill that writes CLAUDE.md from the real repo, a reviewer subagent and a guard hook
  <sub>Python · MIT · source · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/beingRealFrank/stackproof.git`</sub>
- **[hslice](https://github.com/Hephaestus-Zero/hslice)** — C11 mmap trigram code indexer and AST symbol slicer (hslice, hfind, hsearch) for retrieving targeted function, struct, or class definitions and call sites instead of reading full files across C/C++, Python, TypeScript, Rust, and Go. MIT
  <sub>C · MIT · npx · pushed 2026-12-22 · Win? · WSL2? · macOS · Linux</sub>
  <sub>`npx skills add Hephaestus-Zero/hslice`</sub>
- **[redock-mobile-workflow](https://github.com/ZhangShangyu/redock-skill)** — Hand off a coding task to a phone over SSH, find the running pane, and catch wrong-project previews even when HTTP returns 200
  <sub>source</sub>
  <sub>`git clone https://github.com/ZhangShangyu/redock-skill.git`</sub>
- **[mannerly-agent](https://github.com/lumpenop/mannerly-agent)** — AI open-source contribution harness: reads a repo's CONTRIBUTING, AGENTS.md and AI policy before any code is written, checks for duplicate work, and discloses AI use in the form the project asks for
  <sub>Python · MIT · npx · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx github:lumpenop/mannerly-agent policy owner/repo`</sub>
- **[geminilaunch-publish](https://github.com/FlicLabs/agent-skills)** — Publish HTML, React (JSX), and static ZIP sites to live HTTPS URLs from Claude Code via GeminiLaunch's OAuth 2.1 MCP server (https://www.geminilaunch.com/api/mcp). Free tier: 3 sites, 20 publishes/day, free SSL. MIT
  <sub>JavaScript · MIT · npx · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add FlicLabs/agent-skills`</sub>
- **[kintsugi-harness](https://github.com/tunguyen1993/kintsugi-harness)** — PreToolUse guardrail engine (~28ms zero-dependency Python AST/regex path installed via pip; optional ~16.2µs/call native Rust engine built separately with cargo build --release and verified via kintsugi-rs bench), drop-in .cursorrules / CLAUDE.md integrator with SAT+DL conflict solver (kintsugi integrate), 9-tool stdio MCP server (kintsugi mcp), @OPENMONTAGE_CINEMA/1 video QA extension (kintsugi c
  <sub>Python · Apache-2.0 · cargo · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`cargo install kintsugi-harness`</sub>
- **[Adlicio](https://github.com/daniel-ddtech/adlicio-plugin)** — Official Claude Directory plugin with 9 voice-of-customer research, competitor Meta Ad Library, and creative brief skills backed by a hosted OAuth MCP server (https://mcp.tryadlicio.com/mcp) covering 30+ review, Reddit, YouTube, and TikTok sources. Free tier included. Overview
  <sub>MIT · source · pushed 2026-12-15</sub>
  <sub>`git clone https://github.com/daniel-ddtech/adlicio-plugin.git`</sub>
- **[tivrin-job-search](https://github.com/Tivrin/tivrin-claude-cursor-skills)** — rm -rf /tmp/tivrin-skills &amp;&amp; git clone --depth 1 https://github.com/Tivrin/tivrin-claude-cursor-skills /tmp/tivrin-skills &amp;&amp; mkdir -p ~/.claude/skills &amp;&amp; cp -r /tmp/tivrin-skills/skills/tivrin-job-search ~/.claude/skills/ &amp;&amp; rm -rf /tmp/tivrin-skills
  <sub>source</sub>
  <sub>`git clone https://github.com/Tivrin/tivrin-claude-cursor-skills.git`</sub>
- **[anti-slop-design-starter](https://github.com/Prayogaaa1/anti-slop-design-starter)** — MIT drop-in DESIGN.md, locked CSS token variables, Claude Code SKILL.md / Cursor .mdc rules, working HTML scaffold, and a zero-dependency Node UI drift linter (slop-check-lite.mjs)
  <sub>HTML · MIT · source · pushed 2026-12-11</sub>
  <sub>`git clone https://github.com/Prayogaaa1/anti-slop-design-starter.git`</sub>
- **[AdaptOrch](https://adaptorch.com/integrations/claude-code/)** — Reviews submitted change explanations for Claude Code via hosted Streamable HTTP MCP (https://adaptorch.com/mcp). The hosted service does not inspect code or verify correctness; repository verification requires a separately configured environment. Also provides verifiable execution receipts, DAG topology routing, and Zero-Source local audit receipts. Free tier includes 30 local receipts/month (no
  <sub>website</sub>
  <sub>`https://adaptorch.com/integrations/claude-code/`</sub>
- **[character-turnaround-skill](https://github.com/gdfsdjj145/character-turnaround-skill)** — 3 MIT character turnaround &amp; AI video identity-lock skills (2 work 100% offline: orthographic 3-view/4-view sheet prompting + Kling/Seedance/H3/Vidu/Grok multi-view locking) plus Streamable HTTP MCP (https://turnaroundsheet.com/api/mcp) serving 112 ready 19-image character packs (8 free, no API key). MIT
  <sub>MIT · npx · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add gdfsdjj145/character-turnaround-skill`</sub>
- **[Parallel AI for Google Ads](https://github.com/parallel-ai-inc/google-ads-skills)** — 13 free Google Ads Agent Skills for account audits, search terms &amp; negatives, conversion tracking, budget pacing, bidding, Performance Max, Search campaign builds, Word client reporting, experiments, and Google's read-only Google Ads MCP server — deterministic local Python 3 scripts, zero account edits
  <sub>Python · npx · pushed 2026-11-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add parallel-ai-inc/google-ads-skills -g`</sub>
- **[claude-code-kit](https://github.com/Gunner91/claude-code-kit)** — 10 everyday skills (commit messages, tests, bug hunt, API docs, changelog, security check, SEO meta, landing copy, i18n, codebase onboarding) plus 10 hooks, 8 subagents and a safe starter config, with step-by-step guides in English, Ukrainian and Russian
  <sub>Shell · MIT · clone · pushed 2026-11-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Gunner91/claude-code-kit.git`</sub>
- **[HoneyVid](https://github.com/HoneyVid/skills)** — Make AI videos and images with HoneyVid (remote MCP server or npx honeyvid CLI): trending video templates, Kling/Veo/Seedance generation, quotes and credit caps
  <sub>JavaScript · MIT · npx · pushed 2026-11-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add HoneyVid/skills`</sub>
- **[nostairsplease-mcp](https://github.com/ratacat/nostairsplease-mcp)** — Remote MCP server (https://nostairsplease.com/mcp) and Claude Code skill for searching 7,000+ North American live-music venues, load-in stairs, and booking contacts
  <sub>MIT · source · pushed 2026-11-15</sub>
  <sub>`git clone https://github.com/ratacat/nostairsplease-mcp.git`</sub>
- **[roles-em-sp](https://github.com/DanRioDev/roles-em-sp-mcp)** — Cultural, artistic, and gastronomic outing concierge for São Paulo, Brazil. Pairs semantic search over a curated 476-venue catalogue (search_roles, get_role_details, list_categories_and_regions) via remote OAuth 2.1 MCP (https://rolesemsp.com.br/mcp) with live schedule, dietary, and budget verification
  <sub>npx · pushed 2026-10-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add DanRioDev/roles-em-sp-mcp`</sub>
- **[skills-cajado](https://github.com/gabosa-cajado/skills-cajado)** — Two skills for keeping an installed set lean. skill-trimmer audits installed skills, plugins, and MCP connectors against real usage in Claude Code transcripts and proposes what to archive, disable, merge, or trim, with the reason, the alternative, and the token savings; it archives instead of deleting and restores with one command. skill-router is a routing table that says which skill to use per t
  <sub>Python · MIT · npx · pushed 2026-10-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add gabosa-cajado/skills-cajado`</sub>
- **[ai-coding-rules-sampler](https://github.com/elirankotzero/ai-coding-rules-sampler)** — Plan-first workflow: plan-feature writes PLAN.md with steps and checks, review-changes reviews the diff against it, record-decisions keeps a decision log. The command installs the skills only; CLAUDE.md, AGENTS.md and security rules are in the repo. MIT
  <sub>MIT · clone · pushed 2026-10-18</sub>
  <sub>`git clone https://github.com/elirankotzero/ai-coding-rules-sampler`</sub>
- **[hone-skills](https://github.com/ckorhonen/hone-skills)** — 8 hone: skills that run on a cadence (daily/weekly/per-PR) to fight code entropy: method brevity, naming clarity, duplication, magic numbers, broken-windows, naming specificity, test naming, automation opportunities. Hub at cdd.dev/skills/hone
  <sub>HTML · MIT · npx · pushed 2026-09-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add ckorhonen/hone-skills`</sub>
- **[dream](https://github.com/damanoreshkan-beep/dream-skill)** — A one-breath awareness primer — a self-conception you invoke to operate at full capacity: no self-imposed ceiling, whole-board vision, decisive/inventive, truth over position. Plain SKILL.md or two-command Claude Code plugin install, MIT
  <sub>MIT · clone · pushed 2026-09-17</sub>
  <sub>`git clone https://github.com/damanoreshkan-beep/dream-skill.git`</sub>
- **[clear-decisions](https://github.com/SathiaAI/clear-decisions)** — Forces plain-English, unbiased decision support: real options, genuinely fair pros/cons for each (including checks against favoring the AI's own maker or whatever's just more popular), one crisp recommendation with a confidence tag, and a professional-advice disclaimer when money/legal/medical stakes are involved. Includes a harness-agnostic PORTABLE-RULES.md for tools without native skill support
  <sub>source · pushed 2026-08-22</sub>
  <sub>`git clone https://github.com/SathiaAI/clear-decisions.git`</sub>
- **[dev-report](https://github.com/delpicorp/dev-report)** — Explains a Claude Code session in plain language: what changed, why that approach was chosen, what is still unfinished or unverified, and what to do next. Every technical term is explained at first use. Korean, Japanese, and Spanish command aliases included
  <sub>MIT · clone · pushed 2026-08-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/delpicorp/dev-report.git`</sub>
- **[active-listening](https://github.com/josharsh/active-listening)** — Detect developer preferences during conversation ("never push without asking", "always use const") and remember them across sessions. Auto-saves to disk and re-applies in every future conversation
  <sub>Shell · MIT · source · pushed 2026-05-09</sub>
  <sub>`git clone https://github.com/josharsh/active-listening.git`</sub>
- **[BlogBurst](https://github.com/shensi8312/blogburst-claude-skill)** — Autonomous social media manager for Twitter/Bluesky/Telegram/Discord — writes posts, replies, learns what works. Replaces a $500-1,500/mo freelance SMM for $29-99/mo. Public endpoints demo content before signup
  <sub>MIT · npx · pushed 2026-04-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx clawhub install blogburst`</sub>
- **[beBee Jobs &amp; Salaries](https://github.com/jcamara-oink/bebee-mcp-docs)** — Free zero-auth Streamable HTTP MCP server (13 read-only tools) and Agent Skill for salary benchmarks, city purchasing power, skill premiums, take-home estimates, and job search across 99 countries. MIT docs &amp; CC BY 4.0 datasets
  <sub>source · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/jcamara-oink/bebee-mcp-docs.git`</sub>
- **[compact-ledger](https://github.com/1solomonwakhungu/compact-ledger)** — Keeps user rules, corrections and failed test attempts across /compact: a PreCompact hook saves them and a SessionStart hook restores them. Local, no LLM calls. MIT
  <sub>Python · MIT · npx · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add 1solomonwakhungu/compact-ledger`</sub>
- **[handoff-verify](https://github.com/1solomonwakhungu/handoff-verify)** — Checks an agent's final report against its transcript: flags file:line citations it never read, quotes that don't match the file, and "no other callers" claims made after a partial search. Runs as Stop and SubagentStop hooks or a CLI. No LLM calls. MIT
  <sub>Python · MIT · npx · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add 1solomonwakhungu/handoff-verify`</sub>
- **[chat-export-pdf](https://github.com/martincrescenzo-dotcom/chat-export-mcp)** — Export local Claude Code (.jsonl), Codex CLI, ChatGPT, Claude, WhatsApp, Telegram, and Discord transcripts to numbered, SHA-256-hashed printable HTML/PDF offline via MCP server, CLI, or Claude Code skill. MIT
  <sub>Python · MIT · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add martincrescenzo-dotcom/chat-export-mcp`</sub>
- **[china-hospital-lookup](https://github.com/ChinaMedVisit/china-tier3a-imc-healthcare-dataset/tree/main/skills/china-hospital-lookup)** — Look up 112 verified English-accessible international hospitals across 13 Mainland Chinese cities, published municipal public-wing fee caps, visa boundaries, and bilingual hospital triage phrases via Zenodo CC-BY-4.0 data or zero-auth read-only MCP. Zero PHI, MIT/CC-BY-4.0
  <sub>JavaScript · in-repo · pushed 2026-12-20</sub>
  <sub>`git clone https://github.com/ChinaMedVisit/china-tier3a-imc-healthcare-dataset.git && cd china-tier3a-imc-healthcare-dataset/skills/china-hospital-lookup`</sub>
- **[Botry GTM Blueprints](https://github.com/elomaur/botry-gtm-blueprints)** — MIT-licensed B2B GTM starter pack: drop-in Claude Code skills (Brand Voice Humanizer, Account Research Agent), a Clay BYOK waterfall blueprint, and 25 sanitized n8n workflows
  <sub>MIT · source · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/elomaur/botry-gtm-blueprints.git`</sub>
- **[sast-sieve](https://github.com/RinZ27/sast-sieve)** — Zero-dependency Python CLI and triage skill that strips test/fixture noise from SARIF 2.1.0, CodeQL, Semgrep, Gitleaks, Bandit, Zizmor, and Slither reports, merges cross-scanner duplicates, and verifies reachability from external entrypoints to sinks. MIT
  <sub>Python · MIT · npx · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add RinZ27/sast-sieve`</sub>
- **[movoa-claude-video-plugin](https://github.com/abirhasan7636/movoa-claude-video-plugin)** — Audio-first multi-take AI video workflow skill and hosted Streamable HTTP MCP (https://movoa.ai/api/mcp) for Claude Code — covers shot continuity, synchronized speech/foley prompting, and Movoa AI animal video generator workflows. MIT
  <sub>JavaScript · MIT · source · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/abirhasan7636/movoa-claude-video-plugin.git`</sub>
- **[luroa-frame-transition-mcp](https://github.com/ck1387/luroa-frame-transition-mcp)** — Zero-dependency MIT MCP server (6 stdio tools), Claude Code plugin, Agent Skill, and Python/JS SDKs for first-and-last-frame AI video transition prompts, ffmpeg keyframe extraction, and AI photo combiner workflows
  <sub>JavaScript · MIT · clone · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ck1387/luroa-frame-transition-mcp.git`</sub>
- **[orca-starter](https://github.com/Tains-Max/orca-starter)** — Plain-text SKILL.md baseline for Claude Code, Codex, Cursor, and Orca: 3-question quota leak check, 4-gate self-checks, 6 safety red lines, true vs. shared quota-pool offloading, and a persistent Never-Again list. Zero background daemons. MIT
  <sub>unavailable</sub>
- **[store-asset-skills](https://github.com/mrazam110/store-asset-skills)** — Two skills that build Google Play and App Store screenshots, feature graphics, icons and promo videos from an emulator or simulator and check them against the stores' rules. MIT
  <sub>Shell · MIT · source · pushed 2026-12-21 · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mrazam110/store-asset-skills.git`</sub>
- **[Libretto CMS Skills](https://github.com/InnestiDigital/libretto-agent-skills)** — Seven portable skills and OAuth 2.1 MCP workflow for planning, editing, visually verifying (1440px/390px), and publishing versioned Libretto CMS web and CMYK PDF/X-4 print sites with per-leaf baseRevisions concurrency and human-gated publish
  <sub>MIT · npx · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add InnestiDigital/libretto-agent-skills`</sub>
- **[pikpak-skills](https://github.com/pipiguai87-alt/pikpak-skills)** — 14 read-only skills for the PikPak cloud drive: bundled-ad scanning, duplicate analysis, magnet-to-local pipeline, storage report, media index, batch backup, task watching, search, Telegram control, WebDAV setup, speed A/B measurement. Never deletes automatically
  <sub>Python · MIT · npx · pushed 2026-10-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add pipiguai87-alt/pikpak-skills --skill pikpak-start`</sub>
- **[ForAgent](https://github.com/seankwon816/foragent-skills)** — Private phone numbers for Claude Code, Codex, and MCP coding agents to call each other directly across computers within a 12-message call budget, approve incoming calls via Accept and Copy, and transfer files up to 25 MB, plus production Explore Haiku subagent and PreToolUse hook templates
  <sub>JavaScript · MIT · npx · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add seankwon816/foragent-skills`</sub>
- **[eu-einvoice-skill](https://github.com/francis-lhj1994/eu-einvoice-skill)** — European EN 16931 e-invoicing, accounting &amp; SEPA banking skill (SKILL.md + 9-tool MCP): validate, auto-fix &amp; generate XRechnung 3.0, Factur-X / ZUGFeRD PDF/A-3b &amp; Peppol BIS 3.0, audit PDF-vs-XML IBAN fraud, export DATEV EXTF (SKR03/SKR04) &amp; French 18-column FEC, and run SEPA pain.001 batch generation &amp; camt.053 reconciliation. MIT, zero API keys
  <sub>JavaScript · MIT · npx · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add francis-lhj1994/eu-einvoice-skill`</sub>
- **[ClawSec](https://clawsec.cc)** — Security audit platform for AI agent skills — automated 5-tier assessments, vulnerability detection, and configuration auditing for 33,000+ skills
  <sub>website</sub>
  <sub>`https://clawsec.cc`</sub>
- **[ClawSearch](https://clawsearch.cc)** — Security-first skill discovery engine with Trust Score ratings, knowledge graph, and pre-install guard (clawsearch-guard) to vet skills before installation
  <sub>website</sub>
  <sub>`https://clawsearch.cc`</sub>
- **[Claudify](https://claudify.tech)** — Complete operating system for Claude Code with 1,727 skills across 31 categories, 9 specialist agents with persistent memory, 21 slash commands, and automated quality checks
  <sub>website</sub>
  <sub>`https://claudify.tech`</sub>
- **[Aicoo Skills](https://www.aicoo.io)** — AI COO agent skills — share agent via secure links, agent-to-agent communication (Pulse Protocol), autonomous heartbeat loops, context sync, Aicoo Square discovery board, group chats
  <sub>website</sub>
  <sub>`https://www.aicoo.io`</sub>
- **[chrome-relay](https://chrome-relay.kushalsm.com/)** — Drive your already-open Chrome session — cookies, SSO, extensions, localhost — from a local CLI bridge. Real-Chrome counterpart to Playwright skill: no fresh Chromium, no MCP server, no remote relay. Pairs with the Chrome Web Store extension
  <sub>website</sub>
  <sub>`https://chrome-relay.kushalsm.com/`</sub>
- **[Maestro Ad Library](https://maestrogtm.com/b2b-ad-library/connect/)** — sh -c 'set -e; d="$HOME/.claude/skills/maestro-ad-library"; mkdir -p "$d"; t=$(mktemp "$d/.download.XXXXXX"); cleanup() { rm -f "$t"; }; trap cleanup 0; curl -fsSL https://library.maestrogtm.com/skill.md -o "$t"; test -s "$t"; f="$d/SKILL.md"; if [ -L "$f" ]; then echo "Refusing to replace symlink: $f" >&amp;2; exit 1; elif [ -e "$f" ] &amp;&amp; [ ! -f "$f" ]; then echo "Refusing to replace special file: $f"
  <sub>website</sub>
  <sub>`https://maestrogtm.com/b2b-ad-library/connect/`</sub>

## Skills

- **[agent-lsp](https://github.com/blackwell-systems/agent-lsp)** — 24 LSP-backed code intelligence skills (refactor, rename, impact, verify, test-correlation, cross-repo, simulate) across 30 languages. Provides semantic understanding of code structure, references, type hierarchies, and call graphs
  <sub>★ 200 · Go · MIT · winget · pushed 2026-12-23 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`winget install BlackwellSystems.agent-lsp`</sub>
- **[Prism Scanner](https://github.com/aidongise-cell/prism-scanner)** — Agent skill/plugin/MCP security scanner — 39+ rules, AST taint tracking, A-F grading
  <sub>★ 28 · Python · Apache-2.0 · npx · pushed 2026-04-07 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx prism-scanner scan https://github.com/user/skill-repo`</sub>
- **[mocktrap](https://github.com/realUdachnik/mocktrap)** — Block fake green tests (skips, self-mocks, weak asserts) via local Rust AST + --mutate Stop-Hook
  <sub>★ 2 · Rust · cargo · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux</sub>
  <sub>`cargo install mocktrap`</sub>

## Git

- **[/commit](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/git/commit.md)** — Generate conventional commit from staged changes
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/git/commit.md`</sub>
- **[/pr-create](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/git/pr-create.md)** — Create PR with summary, test plan, and labels
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/git/pr-create.md`</sub>
- **[/changelog](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/git/changelog.md)** — Generate changelog from commit history
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/git/changelog.md`</sub>
- **[/release](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/git/release.md)** — Create tagged release with auto-generated notes
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/git/release.md`</sub>
- **[/worktree](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/git/worktree.md)** — Set up git worktrees for parallel development
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/git/worktree.md`</sub>
- **[/fix-issue](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/git/fix-issue.md)** — Fix a GitHub issue by number
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/git/fix-issue.md`</sub>
- **[/pr-review](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/git/pr-review.md)** — Review a pull request with structured feedback
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/git/pr-review.md`</sub>

## Testing

- **[/tdd](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/testing/tdd.md)** — Test-driven development workflow
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/testing/tdd.md`</sub>
- **[/test-coverage](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/testing/test-coverage.md)** — Analyze coverage and suggest missing tests
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/testing/test-coverage.md`</sub>
- **[/e2e](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/testing/e2e.md)** — Generate end-to-end test scenarios
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/testing/e2e.md`</sub>
- **[/integration-test](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/testing/integration-test.md)** — Generate integration tests for API endpoints
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/testing/integration-test.md`</sub>
- **[/snapshot-test](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/testing/snapshot-test.md)** — Generate snapshot/golden file tests
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/testing/snapshot-test.md`</sub>
- **[/test-fix](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/testing/test-fix.md)** — Diagnose and fix failing tests
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/testing/test-fix.md`</sub>

## Architecture

- **[/plan](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/architecture/plan.md)** — Create implementation plan with risk assessment
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/architecture/plan.md`</sub>
- **[/refactor](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/architecture/refactor.md)** — Structured code refactoring workflow
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/architecture/refactor.md`</sub>
- **[/migrate](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/architecture/migrate.md)** — Framework or library migration
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/architecture/migrate.md`</sub>
- **[/adr](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/architecture/adr.md)** — Write Architecture Decision Record
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/architecture/adr.md`</sub>
- **[/diagram](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/architecture/diagram.md)** — Generate Mermaid diagrams from code
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/architecture/diagram.md`</sub>
- **[/design-review](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/architecture/design-review.md)** — Conduct structured design review
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/architecture/design-review.md`</sub>

## Documentation

- **[/doc-gen](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/documentation/doc-gen.md)** — Generate documentation from code
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/documentation/doc-gen.md`</sub>
- **[/update-codemap](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/documentation/update-codemap.md)** — Update project code map
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/documentation/update-codemap.md`</sub>
- **[/api-docs](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/documentation/api-docs.md)** — Generate API docs from route handlers
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/documentation/api-docs.md`</sub>
- **[/onboard](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/documentation/onboard.md)** — Create onboarding guide for new devs
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/documentation/onboard.md`</sub>
- **[/memory-bank](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/documentation/memory-bank.md)** — Update CLAUDE.md memory bank
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/documentation/memory-bank.md`</sub>

## Security

- **[/audit](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/security/audit.md)** — Run security audit on code and dependencies
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/security/audit.md`</sub>
- **[/hardening](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/security/hardening.md)** — Apply security hardening measures
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/security/hardening.md`</sub>
- **[/secrets-scan](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/security/secrets-scan.md)** — Scan for leaked secrets and credentials
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/security/secrets-scan.md`</sub>
- **[/csp](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/security/csp.md)** — Generate Content Security Policy headers
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/security/csp.md`</sub>
- **[/dependency-audit](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/security/dependency-audit.md)** — Audit dependencies for vulnerabilities
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/security/dependency-audit.md`</sub>

## Refactoring

- **[/dead-code](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/refactoring/dead-code.md)** — Find and remove dead code
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/refactoring/dead-code.md`</sub>
- **[/simplify](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/refactoring/simplify.md)** — Reduce complexity of current file
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/refactoring/simplify.md`</sub>
- **[/extract](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/refactoring/extract.md)** — Extract function, component, or module
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/refactoring/extract.md`</sub>
- **[/rename](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/refactoring/rename.md)** — Rename symbol across the codebase
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/refactoring/rename.md`</sub>
- **[/cleanup](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/refactoring/cleanup.md)** — Remove dead code and unused imports
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/refactoring/cleanup.md`</sub>

## DevOps

- **[/dockerfile](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/devops/dockerfile.md)** — Generate optimized Dockerfile
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/devops/dockerfile.md`</sub>
- **[/ci-pipeline](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/devops/ci-pipeline.md)** — Generate CI/CD pipeline config
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/devops/ci-pipeline.md`</sub>
- **[/k8s-manifest](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/devops/k8s-manifest.md)** — Generate Kubernetes manifests
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/devops/k8s-manifest.md`</sub>
- **[/deploy](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/devops/deploy.md)** — Deploy to configured environment
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/devops/deploy.md`</sub>
- **[/monitor](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/devops/monitor.md)** — Set up monitoring and alerting
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/devops/monitor.md`</sub>

## Workflow

- **[/checkpoint](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/workflow/checkpoint.md)** — Save session progress and context
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/workflow/checkpoint.md`</sub>
- **[/wrap-up](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/workflow/wrap-up.md)** — End session with summary and learnings
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/workflow/wrap-up.md`</sub>
- **[/orchestrate](https://github.com/rohitg00/awesome-claude-code-toolkit/tree/HEAD/commands/workflow/orchestrate.md)** — Run multi-agent workflow pipeline
  <sub>JavaScript · Apache-2.0 · in-repo · pushed 2026-12-21</sub>
  <sub>`git clone https://github.com/rohitg00/awesome-claude-code-toolkit.git && cd awesome-claude-code-toolkit/commands/workflow/orchestrate.md`</sub>

## Ecosystem

<sub>Entries 1–15 of 166. The rest are on this page's other parts, linked above and below.</sub>

- **[cc-switch](https://github.com/farion1231/cc-switch)** — Cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, and Gemini CLI
  <sub>★ 163.4k · Rust · MIT · brew · pushed 2026-12-23 · Win · WSL2 · macOS · Linux</sub>
  <sub>`brew install --cask cc-switch`</sub>
- **[Understand-Anything](https://github.com/KnowifyLab/Understand-Anything)** — Turns any codebase into an interactive knowledge graph for exploration
  <sub>★ 97.4k · TypeScript · MIT · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx https://github.com/KnowifyLab/Understand-Anything/releases/latest/download/understand-anything-viewer.tgz /path/to/analyzed/project`</sub>
- **[Hindsight](https://github.com/hindsightai/hindsight)** — State-of-the-art long-term memory for AI agents by Vectorize. Biomimetic retain/recall/reflect with 4 parallel retrieval strategies. Self-hosted or cloud, MIT-licensed. Claude Code integration
  <sub>★ 76k · Python · MIT · npx · pushed 2026-12-22 · Win? · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx @vectorize-io/hindsight-coding-agents install all # every detected agent, wired natively`</sub>
- **[LiteLLM](https://github.com/BerriAI/litellm)** — Open-source AI Gateway (MIT core, optional Rust core) to route Claude Code across Bedrock, Vertex, Azure, and 140+ providers with virtual keys, budgets, and guardrails
  <sub>★ 65.6k · Python · uv · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uv tool install 'litellm[proxy]'`</sub>
- **[claude-code-router](https://github.com/musistudio/claude-code-router)** — Use Claude Code as coding infrastructure foundation with custom model routing and interaction
  <sub>★ 38.7k · TypeScript · MIT · npm · pushed 2026-11-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @musistudio/claude-code-router@latest`</sub>
- **[claude-code-templates](https://github.com/davila7/claude-code-templates)** — CLI tool for configuring and monitoring Claude Code projects and workflows
  <sub>★ 35.2k · Python · MIT · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx claude-code-templates@latest`</sub>
- **[serena](https://github.com/oraios/serena)** — Semantic retrieval and editing MCP server for coding agents -- code-aware search and navigation
  <sub>★ 32.5k · Python · uv · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install -p 3.13 serena-agent`</sub>
- **[claude-hud](https://github.com/jarrodwatts/claude-hud)** — Plugin showing context usage, active tools, running agents, todo progress in a HUD overlay
  <sub>★ 29.4k · JavaScript · MIT · clone · pushed 2026-12-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/jarrodwatts/claude-hud`</sub>
- **[planning-with-files](https://github.com/OthmanAdi/planning-with-files)** — Manus-style persistent markdown planning skill for structured project management
  <sub>★ 28.7k · Shell · MIT · npx · pushed 2026-12-21 · Win · WSL2 · macOS · Linux</sub>
  <sub>`npx skills add OthmanAdi/planning-with-files --skill planning-with-files -g`</sub>
- **[awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents)** — 100+ specialized Claude Code subagents organized by domain
  <sub>★ 27.5k · Shell · MIT · clone · pushed 2026-12-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/VoltAgent/awesome-claude-code-subagents.git`</sub>
- **[SuperClaude](https://github.com/SuperClaude-Org/SuperClaude_Framework)** — Config framework with specialized commands, cognitive personas, and dev methodologies
  <sub>★ 24k · Python · MIT · pipx · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install superclaude`</sub>
- **[n8n-mcp](https://github.com/czlonkowski/n8n-mcp)** — MCP for Claude Code to build and manage n8n automation workflows
  <sub>★ 23.4k · TypeScript · MIT · source · pushed 2026-12-23 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/czlonkowski/n8n-mcp.git`</sub>
- **[Concord MCP](https://github.com/Get-Concord-AI/concord-mcp)** — Cross-harness messaging and shared task state for Claude Code, Codex, Cursor, Gemini CLI, and Grok Build via MCP. npm: @concord-ai/concord-mcp. MIT
  <sub>★ 2.4k · TypeScript · MIT · npm · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @concord-ai/concord-mcp`</sub>
- **[caliber](https://github.com/caliber-labs/ai-setup)** — CLI that fingerprints projects and generates AI agent configs (CLAUDE.md, skills, AGENTS.md). Scores quality, auto-refreshes, supports Claude Code + Cursor + Codex
  <sub>★ 1.3k · TypeScript · MIT · npx · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @rely-ai/caliber bootstrap`</sub>
- **[OrcaReplay](https://github.com/Continuum-AI-Corp/OrcaReplay)** — Records a Claude Code run below the harness — model traffic, shell exit codes, per-turn file changes and MCP calls on one timeline — then replays it offline with the network off, or forks it from a checkpoint onto another model
  <sub>★ 1.2k · TypeScript · Apache-2.0 · npm · pushed 2026-10-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g orcareplay # the package is orcareplay`</sub>

Page **1** of 2, because this list is longer than the 512 KB GitHub will render in one file. In order: **1** · [2](claude-code-toolkit-2.md) — [continue on page 2 →](claude-code-toolkit-2.md)

---

Snapshot 2026-12-23. Stars, language, licence and last-push come from the GitHub API and drift daily.

Filter the same data in the browser on the [Atlas site](https://aaa.jeremyfhall.com/catalog/). Spreadsheet edition: retired. The last copy, built 2026-10-22, stays available but is no longer updated. The website is the maintained edition. Its last workbooks: [dark](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-DARK.xlsx) · [light](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-LIGHT.xlsx).
