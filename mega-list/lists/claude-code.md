# Claude Code

Commands, hooks, status lines and tooling for Claude Code.

Curated by **[hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)** — all credit for the selection belongs there. This page adds stars, platform evidence, an install line and a screenshot to each entry.

258 entries · 245 distinct repos · 24 sections

[← back to the mega list](../README.md)

|   |   |   |
|---|---|---|
| <a href="https://github.com/multica-ai/andrej-karpathy-skills"><img src="https://opengraph.githubassets.com/1/multica-ai/andrej-karpathy-skills" width="260"></a> | <a href="https://github.com/anthropics/skills"><img src="https://opengraph.githubassets.com/1/anthropics/skills" width="260"></a> | <a href="https://github.com/shareAI-lab/learn-claude-code"><img src="https://opengraph.githubassets.com/1/shareAI-lab/learn-claude-code" width="260"></a> |
| **[andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills)**<br>★ 240.8k | **[Agent Skills](https://github.com/anthropics/skills)**<br>★ 207.6k | **[Learn Claude Code](https://github.com/shareAI-lab/learn-claude-code)**<br>★ 81.6k |
| <a href="https://github.com/anthropics/claude-plugins-official"><img src="https://opengraph.githubassets.com/1/anthropics/claude-plugins-official" width="260"></a> | <a href="https://github.com/luongnv89/claude-howto"><img src="https://opengraph.githubassets.com/1/luongnv89/claude-howto" width="260"></a> | <a href="https://github.com/anthropics/claude-code-action"><img src="https://github.com/user-attachments/assets/1d60c2e9-82ed-4ee5-b749-f9e021c85f4d" width="260"></a> |
| **[Official Plugin Directory](https://github.com/anthropics/claude-plugins-official)**<br>★ 49.8k | **[claude-howto](https://github.com/luongnv89/claude-howto)**<br>★ 48k | **[Claude Code GitHub Action](https://github.com/anthropics/claude-code-action)**<br>★ 10.3k |

## Contents

- [Start Here](#start-here) (10)
- [From Anthropic](#from-anthropic) (11)
- [Observability &amp; Monitoring](#observability--monitoring) (35)
- [Testing](#testing) (2)
- [Multi-Purpose](#multi-purpose) (5)
- [Documentation, Knowledge &amp; Learning](#documentation-knowledge--learning) (24)
- [Research &amp; Scientific Inquiry](#research--scientific-inquiry) (5)
- [Lists &amp; Collections](#lists--collections) (1)
- [Open Source Contribution &amp; Maintenance](#open-source-contribution--maintenance) (2)
- [Security](#security) (20)
- [Agent Orchestration](#agent-orchestration) (32)
- [Memory &amp; Context Persistence](#memory--context-persistence) (15)
- [Alternative Clients](#alternative-clients) (9)
- [Providers, Runtime &amp; Integration Infrastructure](#providers-runtime--integration-infrastructure) (12)
- [Infrastructure &amp; DevOps](#infrastructure--devops) (5)
- [Skills](#skills) (16)
- [Design &amp; UI/UX](#design--uiux) (12)
- [Status Lines](#status-lines) (9)
- [Writing &amp; Prose Quality](#writing--prose-quality) (7)
- [Creative Media](#creative-media) (6)
- [Configuration](#configuration) (5)
- [Mods](#mods) (2)
- [Linting](#linting) (6)
- [Remote Control, Notifications &amp; Voice I/O](#remote-control-notifications--voice-io) (7)

## Start Here

- **[andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills)** — by multica-ai - A drop-in CLAUDE.md distilling four behavioral guidelines for LLM-assisted coding into Claude Code — a low-friction quick win. Karpathy-inspired, derived from Andrej Karpathy's public notes on LLM coding pitfalls and authored by multica-ai
  <sub>★ 240.8k · source · pushed 2026-04-20</sub>
  <sub>`git clone https://github.com/multica-ai/andrej-karpathy-skills.git`</sub>
- **[Learn Claude Code](https://github.com/shareAI-lab/learn-claude-code)** — by shareAI-lab - A really interesting analysis of how coding agents like Claude Code are designed. It attempts to break an agent down into its fundamental parts and reconstruct it with minimal code. Great learning resource. Final product is a rudimentary agent with skills, sub-agents, and a todo-list in roughly a few hundred lines of Python
  <sub>★ 81.6k · Python · MIT · npm · pushed 2026-11-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g @shareai-lab/kode`</sub>
- **[claude-howto](https://github.com/luongnv89/claude-howto)** — by luongnv89 - A structured, chapter-based getting-started guide for Claude Code with a self-assessment quiz and a ten-module progressive learning path — slash commands, memory, skills, subagents, MCP, hooks, plugins, and checkpoints — with visual diagrams and copy-paste templates
  <sub>★ 48k · Python · MIT · clone · pushed 2026-12-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/luongnv89/claude-howto.git`</sub>
- **[Claude Code Guide](https://github.com/zebbern/claude-code-guide)** — by zebbern - A current single-page reference for Claude Code: install, environment variables, slash commands, MCP, hooks, and subagents, kept in sync with the official changelog
  <sub>★ 4.7k · Python · MIT · source · pushed 2026-12-12 · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/zebbern/claude-code-guide.git`</sub>
- **[Claude Code: Everything You Need to Know](https://github.com/wesammustafa/Claude-Code-Quest)** — by wesammustafa - A conceptual, mental-models-first primer that explains what Claude Code is and how its agentic loop works, then layers setup, prompt-engineering workflows, skills, hooks, MCP, subagents, and agent teams, with an experience-tiered path for newcomers
  <sub>★ 3.8k · JavaScript · source · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/wesammustafa/Claude-Code-Everything-You-Need-to-Know.git`</sub>
- **[explore-claude-code](https://github.com/LukeRenton/explore-claude-code)** — by Luke Renton - An interactive click-through of an annotated Claude Code project where every file and folder — CLAUDE.md, settings.json, rules, commands, skills, agents, hooks, plugins, and .mcp.json — is a real, explained concept, teaching the tool's surface area by orientation rather than prose
  <sub>★ 342 · JavaScript · MIT · clone · pushed 2026-10-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/LukeRenton/explore-claude-code.git`</sub>
- **[A Field Guide to Claude Fable 5](https://claude.com/blog/a-field-guide-to-claude-fable-finding-your-unknowns)** — by Thariq Shihipar, Anthropic - Really solid, insightful guidance on working/thinking with Claude Fable, and with AI in general. Very well written. Hints of Rumsfeld epistemology, but otherwise it's a great piece
  <sub>website</sub>
  <sub>`https://claude.com/blog/a-field-guide-to-claude-fable-finding-your-unknowns`</sub>
- **[Beyond the Prompt: Claude Code](https://arps18.github.io/posts/claude-code-mastery)** — by Arpan Patel - This has what you need. Remarkably clear, information-dense, it's Claude Code: the good parts, for beginners, advanced users, pets, anybody
  <sub>website</sub>
  <sub>`https://arps18.github.io/posts/claude-code-mastery`</sub>
- **[Claude Code Hooks: Complete Guide](https://hidekazu-konishi.com/entry/claude_code_hooks_complete_guide.html)** — by Hidekazu Konishi - A thorough walkthrough of every hook event, when each fires, the two return channels, common anti-patterns, and copy-ready settings.json examples
  <sub>website</sub>
  <sub>`https://hidekazu-konishi.com/entry/claude_code_hooks_complete_guide.html`</sub>
- **[Writing a Good CLAUDE.md](https://www.humanlayer.dev/blog/writing-a-good-claude-md)** — by HumanLayer - An essay on CLAUDE.md craft: instruction-budget reasoning, progressive disclosure, and the test of whether Claude would err without a given line
  <sub>website</sub>
  <sub>`https://www.humanlayer.dev/blog/writing-a-good-claude-md`</sub>

## From Anthropic

- **[Agent Skills](https://github.com/anthropics/skills)** — by Anthropic - Anthropic's official repository for Agent Skills — the SKILL.md format, a skill template, and example skills, the same format Claude Code loads natively
  <sub>★ 207.6k · Python · source · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/anthropics/skills.git`</sub>
- **[Official Plugin Directory](https://github.com/anthropics/claude-plugins-official)** — by Anthropic - Anthropic's official, curated directory of high-quality Claude Code plugins, installable from within Claude Code
  <sub>★ 49.8k · Python · Apache-2.0 · source · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/anthropics/claude-plugins-official.git`</sub>
- **[Claude Code GitHub Action](https://github.com/anthropics/claude-code-action)** — by Anthropic - The official GitHub Action for running Claude Code in CI: mention @claude in issues and pull requests to delegate code changes, reviews, and fixes
  <sub>★ 10.3k · TypeScript · MIT · gh-action · pushed 2026-12-12</sub>
  <sub>`uses: anthropics/claude-code-action@main # in .github/workflows/*.yml`</sub>
- **[Claude Code Security Review](https://github.com/anthropics/claude-code-security-review)** — by Anthropic - An official AI-powered security-review GitHub Action that uses Claude to analyze pull-request diffs for vulnerabilities
  <sub>★ 7.3k · Python · MIT · gh-action · pushed 2026-02-11</sub>
  <sub>`uses: anthropics/claude-code-security-review@main # in .github/workflows/*.yml`</sub>
- **[Building Effective Agents](https://www.anthropic.com/research/building-effective-agents)** — by Anthropic - Anthropic's foundational taxonomy of agent patterns — prompt chaining, routing, orchestrator-workers, and evaluator-optimizer — and when to use each
  <sub>website</sub>
  <sub>`https://www.anthropic.com/research/building-effective-agents`</sub>
- **[Claude Code Best Practices](https://code.claude.com/docs/en/best-practices)** — by Anthropic - Anthropic's canonical guide to working effectively with Claude Code: the agentic-loop mental model, CLAUDE.md guidance, and workflow patterns
  <sub>website</sub>
  <sub>`https://code.claude.com/docs/en/best-practices`</sub>
- **[Claude Code Cheatsheet](https://support.claude.com/en/articles/14553413-claude-code-cheatsheet)** — by Anthropic - Anthropic's official Claude Code cheatsheet — a quick reference for the core vocabulary (session, context window, CLAUDE.md), built-in slash commands, and keyboard shortcuts
  <sub>website</sub>
  <sub>`https://support.claude.com/en/articles/14553413-claude-code-cheatsheet`</sub>
- **[Effective Context Engineering for AI Agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)** — by Anthropic - Anthropic's guide to curating the context window — compaction, just-in-time retrieval, and note-taking — the discipline underlying effective long-horizon agent use
  <sub>website</sub>
  <sub>`https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents`</sub>
- **[How Claude Code Works](https://code.claude.com/docs/en/how-claude-code-works)** — by Anthropic - The official conceptual explainer of Claude Code's agentic loop, tools, and context window, and how skills, hooks, and subagents layer on top
  <sub>website</sub>
  <sub>`https://code.claude.com/docs/en/how-claude-code-works`</sub>
- **[How We Built Our Multi-Agent Research System](https://www.anthropic.com/engineering/multi-agent-research-system)** — by Anthropic - A practical account of orchestrator and subagent coordination, prompt design, and evaluation that maps directly to Claude Code's subagents and agent teams
  <sub>website</sub>
  <sub>`https://www.anthropic.com/engineering/multi-agent-research-system`</sub>
- **[Steering Claude Code: Skills, Hooks, Rules, Subagents and More](https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more)** — by Anthropic - A framework for choosing which extension mechanism to reach for, organized around deterministic-versus-probabilistic control and context isolation
  <sub>website</sub>
  <sub>`https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more`</sub>

## Observability &amp; Monitoring

- **[ccusage](https://github.com/ccusage/ccusage)** — by ryoppippi - A zero-install CLI (npx ccusage) that analyzes Claude Code token usage and cost from local JSONL logs — daily, monthly, per-session, and 5-hour-block breakdowns, a live monitoring mode, and per-model cost estimates. Runs entirely locally, with JSON output for scripting
  <sub>★ 19.9k · Rust · MIT · source · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ccusage/ccusage.git`</sub>
- **[Codeburn](https://github.com/getagentseal/codeburn)** — by iamtoruk - Breakdown of local spend down by project, model, git branch and task. Tracks plan quotas, and identifies token waste, including unused MCP servers, verbose CLAUDE.md, repeated file reads, and more
  <sub>★ 12.1k · TypeScript · MIT · npx · pushed 2026-12-13 · macOS</sub>
  <sub>`npx codeburn`</sub>
- **[Clawd on Desk](https://github.com/rullerzhou-afk/clawd-on-desk)** — by Ruller_Lulu - A desktop pet that reacts to your Claude Code sessions in real-time — thinking, typing, juggling, sleeping, and more. Yep. It's undeniably endearing. And at the end of the day, isn't that what Claude Code is all about?
  <sub>★ 6.9k · JavaScript · AGPL-3.0 · brew · pushed 2026-12-13 · Win · WSL2 · macOS · Linux?</sub>
  <sub>`brew install --cask clawd-on-desk`</sub>
- **[ClaudeBar](https://github.com/tddworks/ClaudeBar)** — by tddworks - A macOS menu-bar app that surfaces remaining usage quota for Claude, Codex, Gemini, Copilot, and other AI coding providers at a glance, with burn-rate, dollar-balance, and reset-countdown indicators plus a lightweight live-session indicator. Swift 6 with a layered Domain/Infrastructure architecture
  <sub>★ 1.6k · Swift · Apache-2.0 · brew · pushed 2026-12-13 · macOS</sub>
  <sub>`brew install --cask claudebar`</sub>
- **[Multi-Agent Observability](https://github.com/disler/claude-code-hooks-multi-agent-observability)** — by disler - A real-time dashboard that captures Claude Code hook events across concurrent agents — tracing every tool call, task handoff, and lifecycle event through a Bun/SQLite/WebSocket/Vue stack, with session tracking and live filtering
  <sub>★ 1.6k · Python · source · pushed 2026-02-08 · WSL2 · Linux</sub>
  <sub>`git clone https://github.com/disler/claude-code-hooks-multi-agent-observability.git`</sub>
- **[OrcaReplay](https://github.com/Continuum-AI-Corp/OrcaReplay)** — by Continuum AI - Records a Claude Code run through a local proxy and replays it offline, reproducing it byte-for-byte with the network off, or forking it from any checkpoint onto a different model. Capture happens below the harness, so shell exit codes, per-turn file changes and MCP calls land on the same timeline as the model traffic. (NB: Status: "Early")
  <sub>★ 1.3k · TypeScript · Apache-2.0 · npm · pushed 2026-10-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g orcareplay # the package is orcareplay`</sub>
- **[Claude Code Agent Monitor](https://github.com/hoangsonww/Claude-Code-Agent-Monitor)** — by hoangsonww - A self-hosted real-time dashboard that monitors Claude Code agent activity via its native hooks — live sessions, subagent orchestration trees, tool-call timelines, and per-session status — keeping data local (loopback-only). Built on Node/Express + React + SQLite, with a companion MCP server, VS Code extension, and desktop app
  <sub>★ 1.3k · TypeScript · MIT · npx · pushed 2026-12-11 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`npx skills add hoangsonww/Claude-Code-Agent-Monitor --list`</sub>
- **[agents-observe](https://github.com/simple10/agents-observe)** — by Joe Johnston - A real-time Claude Code observability dashboard installed as a plugin: it registers hooks across the full session lifecycle (tool calls, subagent start/stop, task and permission events) and streams them to a local React UI backed by a Dockerized SQLite server, with filtering, parent/subagent hierarchy, full session replay, and per-model token stats
  <sub>★ 744 · TypeScript · MIT · clone · pushed 2026-09-04 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/simple10/agents-observe.git`</sub>
- **[claude-status-bar](https://github.com/m1ckc3s/claude-status-bar)** — by mick - A tiny, hook-driven macOS menu-bar indicator of Claude Code's live turn status — an animated icon while thinking or running a tool, a dot when awaiting permission, and an elapsed-turn timer — aggregated across concurrent CLI, Claude Desktop, and Cursor sessions. Stateless AppKit/Swift app that self-launches on session start and quits when idle
  <sub>★ 743 · Swift · MIT · brew · pushed 2026-10-20 · macOS</sub>
  <sub>`brew install --cask claude-status-bar`</sub>
- **[Claude Code Observability Stack](https://github.com/ColeMurray/claude-code-otel)** — by Cole Murray - A Dockerized OpenTelemetry-to-Grafana observability stack for Claude Code that implements Anthropic's observability guidance, surfacing session activity, performance, token usage, and cost in prebuilt dashboards
  <sub>★ 529 · Makefile · MIT · source · pushed 2025-06-17 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/ColeMurray/claude-code-otel.git`</sub>
- **[ccxray](https://github.com/lis186/ccxray)** — by lis186 - A transparent HTTP proxy and real-time dashboard that sits between Claude Code and the Anthropic API. Captures every request and response without configuration, presenting them in a Miller-column interface with session grouping, token/cost tracking, and context-window visualization
  <sub>★ 297 · JavaScript · npm · pushed 2026-11-26 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g ccxray`</sub>
- **[better-ccflare](https://github.com/tombii/better-ccflare)** — by tombii - A well-maintained and feature-enhanced fork of the glorious ccflare usage dashboard by @snipeship. better-ccflare builds on that foundation with performance enhancements, extended provider support, bug fixes, Docker deployment, and more
  <sub>★ 284 · TypeScript · MIT · npm · pushed 2026-12-09 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npm install -g better-ccflare`</sub>
- **[toktrack](https://github.com/mag123c/toktrack)** — by mag123c - Ultra-fast token &amp;amp; cost tracker for LLM Token Usage (e.g. Claude Code)
  <sub>★ 196 · Rust · MIT · npx · pushed 2026-12-12 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx toktrack`</sub>
- **[claude-esp](https://github.com/phiat/claude-esp)** — by phiat - Go-based TUI that streams Claude Code hidden output (thinking, tool calls, subagents) to a separate terminal. Watch multiple sessions simultaneously, filter by content type, and track background tasks. Ideal for debugging or understanding what Claude is doing under the hood without interrupting your main session
  <sub>★ 159 · Go · MIT · go · pushed 2026-11-19 · Win · WSL2 · macOS · Linux</sub>
  <sub>`go install github.com/phiat/claude-esp@latest`</sub>
- **[cctop](https://github.com/stefanprodan/cctop)** — by Stefan Prodan - A live top-style terminal TUI that lists every running Claude Code session with process stats, busy/idle state, context size, model, and git branch, plus a live sub-agent and sub-process tree with open and orphaned ports — reading only the local process table and ~/.claude session and transcript files. Zero-dependency Bun; can signal a runaway session or free orphaned dev-server
  <sub>★ 150 · TypeScript · Apache-2.0 · bun · pushed 2026-11-23 · WSL2 · macOS · Linux</sub>
  <sub>`bun install -g github:stefanprodan/cctop#v0.9.1`</sub>
- **[c9watch](https://github.com/minchenlee/c9watch)** — by minchenlee - A macOS menu-bar app (and companion JSON CLI, built from one Rust/Tauri binary) that auto-discovers running Claude Code sessions by scanning OS processes and shows live working / needs-attention / idle status, plus session-history search, cost tracking, and PM-style worker orchestration. Rust + Tauri 2 + Svelte 5, with a token-gated mobile web client
  <sub>★ 142 · Rust · MIT · brew · pushed 2026-12-09 · WSL2 · macOS · Linux</sub>
  <sub>`brew install --cask minchenlee/tap/c9watch`</sub>
- **[claude-control](https://github.com/sverrirsig/claude-control)** — by Sverrir Sigurdsson - A native macOS Electron dashboard that auto-discovers running Claude Code CLI sessions and shows live per-session status, git changes, PR checks, and conversation previews across repos and worktrees — and can focus, send input to, approve or reject, kill, or spawn sessions from one place. Electron + Next.js + TypeScript, local-only, via an auto-installed status hook with pr
  <sub>★ 140 · TypeScript · MIT · clone · pushed 2026-09-07 · macOS</sub>
  <sub>`git clone https://github.com/sverrirsig/claude-control.git`</sub>
- **[bough](https://github.com/nickelsec/bough)** — by nickelsec - Reads Claude Code JSONL session transcripts and draws a project's history as a creatively-styled diagram: a day, the tasks inside it, and every prompt, with the ones that ended in a commit marked. Segments work from pauses in the record rather than anything the user labelled, and prompts can be searched by the words they contain
  <sub>★ 133 · Go · MIT · psh · pushed 2026-12-09 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://www.bough.run/install.ps1 | iex`</sub>
- **[CCDash](https://github.com/zihenghe04/CCDash)** — by zihenghe04 - Open-source unified usage dashboard for Claude — track tokens, quota, costs across Claude Code, claude.ai &amp;amp; API in one panel. 开源 Claude 全平台用量监控面板，聚合 Claude Code / claude.ai / API 数据，适用于 Pro/Max 订阅用户与开发者。https://dyp23yngrtumg.ok.kimi.link
  <sub>★ 75 · Python · MIT · clone · pushed 2026-09-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/zihenghe04/CCDash.git`</sub>
- **[Claude Status](https://github.com/gmr/claude-status)** — by Gavin M. Roy - A native macOS menu-bar app with desktop widgets showing the live state of every running Claude Code session — active, waiting-for-input, compacting, or idle — across many terminals and IDEs, with one-click focus to any session's exact window, tab, or pane. SwiftUI + AppKit + WidgetKit, driven by a bundled hook plugin with process-tree and JSONL-tail fallbacks
  <sub>★ 66 · Swift · BSD-3-Clause · clone · pushed 2026-07-29 · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/gmr/claude-status.git`</sub>
- **[Cubicle Crew](https://github.com/rezored/cubicle-crew)** — by rezored - A pixel-art office for Claude Code agents, including a desktop widget and browser app, with tokens, a shop and a lounge. Friday is Hawaiian shirt day
  <sub>★ 65 · JavaScript · MIT · npx · pushed 2026-11-09 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`npx cubicle-crew # → http://localhost:4317 (--demo, --port 4400, --no-open)`</sub>
- **[CC Harness](https://github.com/lookfree/cc-harness)** — by lookfree - Desktop workbench that reads Claude Code session files locally and renders the subagent and workflow topology as a live graph, with per-node latency, token cost, and nesting depth. Token spend is broken down by source (base session, skills, subagents, MCP) and can be traced from a cost bucket to the exact message that produced it
  <sub>★ 53 · TypeScript · MIT · clone · pushed 2026-08-06 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/lookfree/cc-harness.git`</sub>
- **[seedeep](https://github.com/duqaXxX/seedeep)** — by duqaXxX - Reads the JSONL session logs Claude Code already writes and shows, live during a turn, what the session is doing: each model call and tool, the context window filling, every subagent on its own window and its own model, and the commits and files the session produced. Bun + TypeScript server serving a local browser GUI, with an optional Tauri menu-bar tray; single-file binaries per pla
  <sub>★ 49 · TypeScript · MIT · npm · pushed 2026-12-04 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm i -g seedeep`</sub>
- **[goccc](https://github.com/backstabslash/goccc)** — by backstabslash - Fast, zero-dependency cost calculator and customizable statusline for Claude Code. Breakdowns by model, day, project, and branch. Lightweight, single binary, no runtime needed
  <sub>★ 35 · Go · MIT · go · pushed 2026-11-09 · Win · WSL2? · macOS · Linux</sub>
  <sub>`go install github.com/backstabslash/goccc@latest`</sub>
- **[cc-costline](https://github.com/Ventuss-OvO/cc-costline)** — by Ventuss-OvO - Enhanced statusline for Claude Code — see your 7d/30d spend at a glance
  <sub>★ 28 · TypeScript · npm · pushed 2026-07-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g cc-costline`</sub>
- **[so-agentbar](https://github.com/sotthang/so-agentbar)** — by sotthang - A native macOS menu-bar app that watches Claude Code and OpenAI Codex CLI session logs in real time and shows each running session's live status, tokens, and cost, with subagent grouping and an optional animated pixel-art view. Swift/SwiftUI + SpriteKit, using FSEvents with incremental JSONL parsing plus multi-provider quota tracking
  <sub>★ 23 · Swift · MIT · clone · pushed 2026-11-18 · Win? · macOS</sub>
  <sub>`git clone https://github.com/sotthang/so-agentbar.git`</sub>
- **[claude-code-status-bar](https://github.com/briansmith80/claude-code-status-bar)** — by briansmith80 - Configurable status bar for Claude Code: usage limits with pacing markers, context window, git state, live activity, session cost, and 8 colour themes. Pure bash, zero dependencies
  <sub>★ 23 · Shell · MIT · psh · pushed 2026-12-11 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/briansmith80/claude-code-status-bar/main/install.ps1 | iex`</sub>
- **[AgentWatch](https://github.com/mishanefedov/agentwatch)** — by mishanefedov - Local-only observability for AI agents on your machine. One timeline across coding and non-coding agents
  <sub>★ 19 · TypeScript · MIT · npm · pushed 2026-07-09 · WSL2 · macOS? · Linux</sub>
  <sub>`npm i -g @misha_misha/agentwatch`</sub>
- **[Claumon](https://github.com/fabioconcina/claumon)** — by fabioconcina - Claude Code dashboard for Pro/Max users: live rate-limit gauges, calibrated usage forecasts, session costs, memory browser. Single binary, zero config
  <sub>★ 17 · Go · MIT · go · pushed 2026-12-09 · Win · WSL2? · macOS · Linux</sub>
  <sub>`go install github.com/fabioconcina/claumon@latest`</sub>
- **[cc-probeline](https://github.com/labzink/cc-probeline)** — by labzink - See where it leaks, stop paying for it — a live Claude Code status line that prices every turn, your subagents, cache rebuilds, plus limits, context and git
  <sub>★ 13 · Go · MIT · scoop · pushed 2026-08-12 · Win · WSL2? · macOS · Linux</sub>
  <sub>`scoop bucket add labzink https://github.com/labzink/scoop-bucket scoop install cc-probeline`</sub>
- **[Pacer](https://github.com/EricAndrechek/Pacer)** — by EricAndrechek - Native macOS app for tracking Claude Code usage — tokens, cost, rate-limit pacing, per-project breakdowns. SwiftUI + SwiftData
  <sub>★ 12 · Swift · MIT · brew · pushed 2026-12-13 · macOS</sub>
  <sub>`brew install --cask ericandrechek/tap/pacer`</sub>
- **[ccvitals](https://github.com/educlopez/ccvitals)** — by educlopez - The prettiest statusline for Claude Code — pure bash, never blocks your prompt. Usage quota, context window, git status &amp;amp; more
  <sub>★ 9 · Shell · MIT · brew · pushed 2026-06-10 · Win · WSL2 · macOS · Linux</sub>
  <sub>`brew install educlopez/tap/ccvitals`</sub>
- **[context-tax](https://github.com/gethrbr/context-tax)** — by Harbor - A zero-dependency CLI (npx context-tax) that reads Claude Code session transcripts to measure what is sent on every turn before the first prompt: system prompt, MCP tool names, the skill listing and instruction files. It prices each item per use, counts skills sent without a description once the listing budget runs out, and context-tax fix points each finding at the setting that turns
  <sub>★ 7 · TypeScript · MIT · npx · pushed 2026-12-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx context-tax`</sub>
- **[wattop](https://github.com/jasonm4130/wattop)** — by Jasonm4130 - Terminal monitor for Apple Silicon Macs that shows live Claude Code and Codex sessions, including subagent and workflow trees, with output tokens/s, context fill and estimated cost beside CPU/GPU power, temperatures and fans. Reads local transcripts
  <sub>★ 4 · Go · MIT · go · pushed 2026-12-13 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`go install github.com/jasonm4130/wattop/cmd/wattop@latest`</sub>
- **[cc-semaphore](https://github.com/patakuti/cc-semaphore)** — by patakuti - A lightweight session monitor for parallel Claude Code sessions. Aggregates running/waiting/idle status across sessions into the OS status bar or system tray, with the same experience on native Linux (GNOME Shell extension) and Windows (system tray via WSL). Also includes a scriptable trigger system for state-transition commands
  <sub>★ 2 · Rust · MIT · source · pushed 2026-10-11 · Win · WSL2 · Linux</sub>
  <sub>`git clone https://github.com/patakuti/cc-semaphore.git`</sub>

## Testing

- **[TDD Guard](https://github.com/nizos/tdd-guard)** — by Nizar Selander - A hooks-driven system that monitors file operations in real-time and blocks changes that violate TDD principles
  <sub>★ 2.4k · TypeScript · MIT · source · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/nizos/tdd-guard.git`</sub>
- **[Claude Code Agents](https://github.com/undeadlist/claude-code-agents)** — by Paul - UndeadList - Comprehensive E2E development workflow with helpful Claude Code subagent prompts for solo devs. Run multiple auditors in parallel, automate fix cycles with micro-checkpoint protocols, and do browser-based QA. Includes strict protocols to prevent AI going rogue
  <sub>★ 149 · Shell · MIT · npx · pushed 2026-06-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx claude-code-agents`</sub>

## Multi-Purpose

- **[Everything Claude Code (ECC)](https://github.com/affaan-m/ECC)** — by Affaan Mustafa - Top-notch, well-written resources covering "just about everything" from core engineering domains. What's nice about this "everything-" store is most of the resources have significant standalone value and unlike some all-encompassing frameworks, although you can opt in to the author's own specific workflow patterns if you choose, the individual resources offer exemplary patterns
  <sub>★ 322.1k · JavaScript · MIT · npm · pushed 2026-12-10 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`npm install -g ecc-universal@2.2.3`</sub>
- **[Fullstack Dev Skills](https://github.com/Jeffallan/claude-skills)** — by jeffallan - A comprehensive Claude Code plugin with 65 specialized skills covering full-stack development across a wide range of specific frameworks. Features 9 project workflow commands for Jira/Confluence integration and, notably, an interesting approach to context engineering via a /common-ground command that surfaces Claude's hidden assumptions about your project. This is a smart thing to d
  <sub>★ 12.7k · Python · MIT · source · pushed 2026-12-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/jeffallan/claude-skills.git`</sub>
- **[Claude CodePro](https://github.com/maxritter/qualitylayer)** — by Max Ritter - Professional development environment for Claude Code with spec-driven workflow, TDD enforcement, cross-session memory, semantic search, quality hooks, and modular rules integration. A bit "heavyweight" but feature-packed and has wide coverage
  <sub>★ 2.2k · TypeScript · psh · pushed 2026-12-13 · Win · WSL2 · macOS · Linux</sub>
  <sub>`irm https://qualitylayer.dev/install.ps1 | iex # Windows PowerShell`</sub>
- **[claude-code-tools](https://github.com/pchalasani/claude-code-tools)** — by Prasad Chalasani - Well-crafted toolset for session continuity, featuring skills/commands to avoid compaction and recover context across sessions with cross-agent handoff between Claude Code and Codex CLI. Includes a fast Rust/Tantivy-powered full-text session search (TUI for humans, skill/CLI for agents), tmux-cli skill + command for interacting with scripts and CLI agents, and safety hooks to
  <sub>★ 2k · Python · MIT · npx · pushed 2026-12-13 · WSL2 · macOS? · Linux</sub>
  <sub>`npx skills add pchalasani/claude-code-tools -s voxtype-install`</sub>
- **[TÂCHES Claude Code Resources](https://github.com/glittercowboy/taches-cc-resources)** — by TÂCHES - A well-balanced, "down-to-Earth" set of sub agents, skills, and commands, that are well-organized, easy to read, and a healthy focus on "meta"-skills/agents, like "skill-auditor", hook creation, etc. - the kind of things you can adapt to your workflow, and not the other way around
  <sub>★ 2k · TypeScript · MIT · clone · pushed 2026-04-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/glittercowboy/taches-cc-resources.git`</sub>

## Documentation, Knowledge &amp; Learning

- **[Archify](https://github.com/tt-a1i/archify)** — by tt-a1i - An Agent Skill for Claude Code that generates interactive architecture, workflow, sequence, data-flow, and lifecycle diagrams as standalone HTML. Typed JSON, local renderers, and delivery checks support source-linked node details, path tracing, themes, and export
  <sub>★ 109.3k · JavaScript · Apache-2.0 · npx · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y skills@latest add https://archify.si --skill archify --skill archify-pr --agent cursor --global --copy --yes`</sub>
- **[claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian)** — by Agrici Daniel - Self-organizing AI second brain for Obsidian + Claude Code. Claude reads any source, links it, and files it into one connected knowledge graph of plain Markdown. Based on Karpathy's LLM Wiki pattern
  <sub>★ 17.1k · Python · MIT · clone · pushed 2026-12-13 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/AgriciDaniel/claude-obsidian.git`</sub>
- **[Claude Code System Prompts](https://github.com/Piebald-AI/claude-code-system-prompts)** — by Piebald AI - All parts of Claude Code's system prompt, including builtin tool descriptions, sub agent prompts (Plan/Explore/Task), utility prompts (CLAUDE.md, compact, Bash cmd, security review, agent creation, etc.). Updated for each Claude Code version
  <sub>★ 13.3k · JavaScript · MIT · source · pushed 2026-12-04 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Piebald-AI/claude-code-system-prompts.git`</sub>
- **[Codebase to Course](https://github.com/zarazhangrui/codebase-to-course)** — by Zara Zhang - A Claude Code skill that turns any codebase into a beautiful, interactive single-page HTML course for non-technical vibe coders
  <sub>★ 5.9k · CSS · source · pushed 2026-03-30</sub>
  <sub>`git clone https://github.com/zarazhangrui/codebase-to-course.git`</sub>
- **[Dive into Claude Code](https://github.com/VILA-Lab/Dive-into-Claude-Code)** — by VILA-Lab - A research-lab systematic analysis of the Claude Code codebase whose headline finding — overwhelmingly infrastructure rather than model — reframes Claude Code as a harness
  <sub>★ 2.3k · source · pushed 2026-12-07 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/VILA-Lab/Dive-into-Claude-Code.git`</sub>
- **[cc-thinking-skills](https://github.com/tjboudreaux/cc-thinking-skills)** — by tjboudreaux - A collection of installable thinking-framework skills with a meta-router, notable for publishing a replication-gated evaluation instead of unsupported quality claims
  <sub>★ 1.8k · JavaScript · MIT · npx · pushed 2026-08-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add tjboudreaux/cc-thinking-skills`</sub>
- **[Universal Exam Cram Coach](https://github.com/ZeKaiNie/universal-examprep-skill)** — by ZeKai Nie - A multimodal, grounded active-learning tutor engine for college textbooks. Mitigates AI hallucinations and diagram blindness with automated vector figure cropping, homework-solution auto-pairing, and cross-session persistent state. Benchmarked on STEM courseware to run on small models with significant token savings
  <sub>★ 606 · Python · MIT · npx · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add ZeKaiNie/universal-examprep-skill`</sub>
- **[Claude Code Repos Index](https://github.com/danielrosehill/Claude-Code-Projects-Index)** — by Daniel Rosehill - This is either the work of a prolific genius, or a very clever bot (or both), although it hardly matters because the quality is so good - an index of 75+ Claude Code repositories published by the author - and I'm not talking about slop. CMS, system design, deep research, IoT, agentic workflows, server management, personal health... If you spot the lie, let me know, otherwise p
  <sub>★ 595 · Python · source · pushed 2026-12-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/danielrosehill/Claude-Code-Repos-Index.git`</sub>
- **[learn-faster-kit](https://github.com/hluaguo/learn-faster-kit)** — by Hugo Lau - A creative educational framework for Claude Code, inspired by the "FASTER" approach to self-teaching. Ships with a variety of agents, slash commands, and tools that enable Claude Code to help you progress at your own pace, employing well-established pedagogical techniques like active learning and spaced repetition
  <sub>★ 415 · Python · MIT · uv · pushed 2026-08-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install learn-faster --from git+https://github.com/cheukyin175/learn-faster-kit.git`</sub>
- **[claude-code-android](https://github.com/ferrumclaudepilgrim/claude-code-android)** — by ferrumclaudepilgrim - A thorough, device-tested guide and toolkit for running Claude Code natively on Android via three paths (Termux, proot-Ubuntu, and the Android Virtualization Framework), with a verification harness and per-device results. Unusually security-aware for a setup guide — it ships a threat model, an SSRF-guard WebFetch hook, a biometric approval gate, and a permission matrix
  <sub>★ 410 · Shell · MIT · source · pushed 2026-12-13 · WSL2? · Linux?</sub>
  <sub>`git clone https://github.com/ferrumclaudepilgrim/claude-code-android.git`</sub>
- **[Bloom](https://github.com/Li-Evan/BloomTutor)** — by Li-Evan - A self-contained Claude Code skill that turns Benjamin Bloom's "2-sigma" tutoring research into a personal AI tutor: it generates a structured syllabus, teaches one lesson at a time, and adapts each next lesson to the learner's annotations and feedback. The skill is dependency-free and makes no network calls beyond the configured LLM endpoint (an optional web app is also included)
  <sub>★ 365 · Python · MIT · clone · pushed 2026-12-02 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/Li-Evan/BloomTutor.git`</sub>
- **[Agentic Workflow Patterns](https://github.com/ThibautMelen/agentic-ai-systems)** — by ThibautMelen - A comprehensive and well-documented collection of agentic patterns from Anthropic docs, with colorful Mermaid diagrams and code examples for each pattern. Covers Subagent Orchestration, Progressive Skills, Parallel Tool Calling, Master-Clone Architecture, Wizard Workflows, and more. Also compatible with other providers
  <sub>★ 337 · MIT · source · pushed 2026-11-29</sub>
  <sub>`git clone https://github.com/ThibautMelen/agentic-workflow-patterns.git`</sub>
- **[Agent Skills for Knowledge Work](https://github.com/tronghieu/agent-skills)** — by Hieu T. Luu - Skills for knowledge work rather than just coding, covering a variety of cognitive approaches to problem-solving: brainstorming, critical thinking, problem diagnosis, design thinking, market research, deep reading, Socratic tutoring, and more
  <sub>★ 135 · Python · MIT · npx · pushed 2026-12-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add tronghieu/agent-skills`</sub>
- **[Bedrock](https://github.com/iurykrieger/claude-bedrock)** — by Iury Krieger - A Claude Code plugin that turns an Obsidian vault into a structured second brain via 8 skills, building an entity-typed (actors/people/teams/topics…) Zettelkasten graph with bidirectional wikilinks and ingesting Confluence, Google Docs, GitHub, and docling-supported files. Operates only on local markdown, with conscientious, opt-out error reporting that explicitly never transmits
  <sub>★ 114 · HTML · MIT · source · pushed 2026-05-05</sub>
  <sub>`git clone https://github.com/iurykrieger/claude-bedrock.git`</sub>
- **[agentcairn](https://github.com/ccf/agentcairn)** — by ccf - Long-term, cross-project memory for AI coding agents. Your own Obsidian vault as the source of truth. Daemonless and without opaque databases, your memory belongs to you
  <sub>★ 80 · Python · Apache-2.0 · npx · pushed 2026-11-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add ccf/agentcairn --skill agentcairn-setup -g`</sub>
- **[claude-code-docs](https://github.com/costiash/claude-code-docs)** — by Constantin Shafranski - A mirror of the Anthropic&amp;amp;copy; PBC documentation site for Claude/Code, but with bonus features like full-text search and query-time updates - up-to-the-minute, fully-indexed information so that Claude Code can read about itself
  <sub>★ 59 · Python · script · pushed 2026-12-12 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/costiash/claude-code-docs/main/install.sh | bash`</sub>
- **[Librarian](https://github.com/ngmeyer/librarian-mcp)** — by ngmeyer - A standalone MCP server that gives Claude a markdown second-brain over any Obsidian vault or folder of .md files, with trigram search, auto-wikilinks on write, and real graph analytics (Louvain communities, PageRank, shortest-path, D3 visualization). Runs entirely locally with no network calls or telemetry, productionizing the "LLM wiki" pattern
  <sub>★ 40 · Rust · MIT · cargo · pushed 2026-12-10 · Win · WSL2? · macOS · Linux</sub>
  <sub>`cargo install --git https://github.com/ngmeyer/librarian-mcp`</sub>
- **[cxpak](https://github.com/Barnett-Studios/cxpak)** — by Barnett Studios - A code-intelligence Claude Code plugin and MCP server (Rust, single binary, 43 languages) that builds a typed dependency graph and packs token-budgeted, annotated context bundles for any task. Exceptionally engineered and security-forward — 2,400+ tests, recorded ADRs, a sandboxed WASM plugin SDK, and cosign-signed, SBOM-attested release images
  <sub>★ 36 · Rust · Apache-2.0 · cargo · pushed 2026-11-22 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`cargo install cxpak # any platform, incl. Windows`</sub>
- **[RAG Learning Academy](https://github.com/TakaGoto/rag-learning-academy)** — by Taka Goto - A multi-agent Claude Code learning environment for mastering Retrieval-Augmented Generation, with 20 specialist agents, 22 slash commands, and a 9-module hands-on curriculum that runs zero-config inside Claude Code. Quality is evident — 616 tests, CI, and weekly/monthly content-freshness automation that opens issues for stale material
  <sub>★ 32 · Python · MIT · clone · pushed 2026-10-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/TakaGoto/rag-learning-academy.git`</sub>
- **[vir](https://github.com/djolex999/vir)** — by Djordje Marković - Distills the Claude Code transcripts already on your disk into typed markdown notes (decisions, gotchas, patterns). Serves them via MCP and a CLAUDE.md block. Integrates with Obsidian
  <sub>★ 23 · TypeScript · MIT · npm · pushed 2026-11-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @djolex999/vir-cli`</sub>
- **[showreel](https://github.com/HeyRenan/showreel)** — by HeyRenan - A Claude Code plugin that turns CSS selectors + text into finished visual documentation — annotated screenshots, flow GIFs/MP4s, terminal recordings, and before/after composites — placing every annotation deterministically and pixel-verifying each artifact (PASS/FAIL) before it is saved. Self-contained (bundles its own headless Chromium, no browser MCP, no telemetry); every image in
  <sub>★ 17 · JavaScript · MIT · source · pushed 2026-11-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/HeyRenan/showreel.git`</sub>
- **[MDXG Redline](https://github.com/oubakiou/mdxg-redline)** — by oubakiou - A Claude Code skill plus single-file HTML tool that closes the human-review loop on AI-written docs: a person leaves inline comments in the browser, which export as structured JSON keyed by heading path and line, and the skill polls for that file and applies each comment to the exact lines. Strongly privacy-respecting — the local/CLI build enforces a strict CSP (connect-src 'none'),
  <sub>★ 15 · TypeScript · MIT · npx · pushed 2026-08-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx mdxg-redline <input.md> ./reviews # writes into ./reviews`</sub>
- **[Claude Code Handbook](https://nikiforovall.blog/claude-code-rules/)** — by nikiforovall - Collection of best practices, tips, and techniques for Claude Code development workflows, enhanced with distributable plugins
  <sub>website</sub>
  <sub>`https://nikiforovall.blog/claude-code-rules/`</sub>
- **[Encyclopedia of Agentic Coding Patterns](https://aipatternbook.com)** — by Wolf McNally - A freely available reference covering 190+ patterns for AI-assisted software development (and actually a whole bunch of related technical topics) from foundational concepts through agentic construction patterns, governance, testing, and socio-technical systems. Each entry follows a consistent pattern-language format with Context, Problem, Forces, Solution, Consequences, and Relat
  <sub>website</sub>
  <sub>`https://aipatternbook.com`</sub>

## Research &amp; Scientific Inquiry

- **[Claude Scientific Skills](https://github.com/K-Dense-AI/scientific-agent-skills)** — by K-Dense - "A set of ready-to-use Agent Skills for research, science, engineering, analysis, finance and writing." That's their description - modest, simple. That's how you can tell this is really one of the best skills repos on GitHub. If you've ever thought about getting a PhD... just read all of these documents instead. Also I think it IS an AI agent or something? Awesome
  <sub>★ 60.4k · Python · MIT · npx · pushed 2026-12-07 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`npx skills add K-Dense-AI/scientific-agent-skills`</sub>
- **[geo-sleuth](https://github.com/Oldcircle/geo-sleuth)** — by Oldcircle - An agent skill that geolocates a photo with no readable text. Single-purpose Python scripts search and rank candidates using OpenStreetMap geometry, elevation skylines, satellite imagery and street view. The answer comes with a camera position, heading, error radius and an evidence image. NOTE: Scripts involve contact with Baidu and Yandex
  <sub>★ 8.5k · Python · MIT · npx · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add Oldcircle/geo-sleuth`</sub>
- **[My Claude Code Setup](https://github.com/pedrohcgs/claude-code-my-workflow)** — by Pedro H. C. Sant'Anna - A ready-to-fork Claude Code template for academics using LaTeX/Beamer + R. Multi-agent review, quality gates, adversarial QA, and replication protocols. Great use of orchestration patterns and great documentation
  <sub>★ 1.8k · HTML · MIT · clone · pushed 2026-11-07 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/YOUR_USERNAME/claude-code-my-workflow.git`</sub>
- **[AI Research Skills](https://github.com/WenyuChiou/ai-research-skills)** — by Wenyu Chiou - A catalog of 15 Claude Code skills mapped to 8 research-workflow stages (literature → gap analysis → design → drafting → reviewer response), where each stage emits an explicit YAML/Markdown deliverable the next stage consumes. Thoughtfully designed around anti-hallucination — schemas force "gap" status on unsupported claims, and downstream skills refuse malformed, overconfident ha
  <sub>★ 739 · Python · MIT · pip · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install research-hub-pipeline # v1.10.0+ (upgrade with -U if installed)`</sub>
- **[geoai-skills](https://github.com/muend/geoai-skills)** — by muend - Skills for geospatial analysis that require coordinate-system, spatial-validation and comparability checks before a result is reported, and narrow or refuse a claim the data cannot support. Ships a paired evaluation against a skills-disabled control arm
  <sub>★ 67 · Python · MIT · npx · pushed 2026-11-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx skills add muend/geoai-skills --skill '*' -a codex`</sub>

## Lists &amp; Collections

- **[Awesome Claude Code Mods](https://github.com/karanb192/awesome-claude-code-mods)** — by Karan Bansal - A community list of Claude Code mods built with function hooks. Scans public GitHub repositories and shows what the validator reports each mod can read, write, run or send over the network
  <sub>★ 1.1k · JavaScript · CC0-1.0 · source · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/karanb192/awesome-claude-code-mods.git`</sub>

## Open Source Contribution &amp; Maintenance

- **[Netresearch Agentic Skills](https://github.com/lufox-digital/claude-code-marketplace)** — by Netresearch - Skills for assessing and enhancing software projects to meet enterprise-grade standards for security, quality, and automation. Strong collection covering a range of development frameworks, enterprise-readiness, security, GitHub release management, branding, code review - really useful and well curated
  <sub>★ 99 · JavaScript · MIT · npx · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add https://github.com/lufox-digital/{repo-name} --skill {skill-name}`</sub>
- **[OSS Autopilot](https://github.com/costajohnt/oss-autopilot)** — by John Costa - End-to-end open source contribution manager. Discovers contributable issues across GitHub, tracks PRs across multiple repos, diagnoses CI failures, and drafts maintainer responses. Great collection of skills and agents for GitHub contributors, plus a sleek dashboard, standalone CLI and MCP server
  <sub>★ 34 · TypeScript · MIT · npm · pushed 2026-12-13 · macOS</sub>
  <sub>`npm install -g @oss-autopilot/core`</sub>

## Security

- **[SkillSpector](https://github.com/NVIDIA/SkillSpector)** — by NVIDIA - Security scanner for AI agent skills. Detect vulnerabilities, malicious patterns, and security risks
  <sub>★ 29.6k · Python · Apache-2.0 · uv · pushed 2026-12-11 · Win? · WSL2 · macOS? · Linux? · Docker</sub>
  <sub>`uv tool install --python 3.13 git+https://github.com/NVIDIA/skillspector.git`</sub>
- **[Trail of Bits Security Skills](https://github.com/trailofbits/skills)** — by Trail of Bits - A very professional collection of over a dozen security-focused skills for code auditing and vulnerability detection. Includes skills for static analysis with CodeQL and Semgrep, variant analysis across codebases, fix verification, and differential code review
  <sub>★ 8.8k · Python · CC-BY-SA-4.0 · source · pushed 2026-12-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/trailofbits/skills.git`</sub>
- **[Container Use](https://github.com/dagger/container-use)** — by dagger - Containerized development environments for coding agents, from the Dagger team. Gives each agent its own isolated stack so several can work in parallel without reaching into your host or each other's workspaces
  <sub>★ 4.1k · Go · Apache-2.0 · brew · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`brew install dagger/tap/container-use`</sub>
- **[Claude Code Safety Net](https://github.com/kenryu42/cc-safety-net)** — by kenryu42 - A coding agent CLI hook that acts as a safety net, catching destructive git and filesystem commands before they execute. Supports Codex, Claude Code, OpenCode, Gemini CLI, Copilot CLI, Kimi Code and Pi
  <sub>★ 2.2k · TypeScript · MIT · npx · pushed 2026-12-13 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx -y cc-safety-net@latest install`</sub>
- **[Code on Incus](https://github.com/coipond/coi)** — by mensfeld - Give each AI agent its own isolated machine with root, Docker, and systemd. Active defense detects and stops threats automatically
  <sub>★ 815 · Go · MIT · script · pushed 2026-12-13 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/coipond/coi/master/install.sh | bash`</sub>
- **[Dippy](https://github.com/ldayton/Dippy)** — by Lily Dayton - Auto-approve safe bash commands using AST-based parsing, while prompting for destructive operations. Solves permission fatigue without disabling safety. Supports Claude Code, Gemini CLI, and Cursor
  <sub>★ 245 · Python · MIT · brew · pushed 2026-06-12 · macOS</sub>
  <sub>`brew tap ldayton/dippy`</sub>
- **[Node9](https://github.com/node9-ai/node9-proxy)** — by node9-ai - The Execution Security Layer for the Agentic Era. Providing deterministic "Sudo" governance and audit logs for autonomous AI agents
  <sub>★ 228 · TypeScript · Apache-2.0 · npm · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g node9-ai # any platform`</sub>
- **[Gryph](https://github.com/safedep/gryph)** — by SafeDep - Gryph is a security layer for AI coding agents. It hooks into Claude Code and enforces YAML policy rules that block, warn, or guide actions in real time, then logs every event to a local SQLite database for review and audit
  <sub>★ 185 · Go · Apache-2.0 · npm · pushed 2026-11-20 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @safedep/gryph`</sub>
- **[authsome](https://github.com/agentrhq/authsome)** — by agentrhq - Credential gateway for AI agents. Log in once via Oauth2 or API Key. Every agent stays authenticated — headless, no SaaS, agents never see your credentials
  <sub>★ 112 · Python · MIT · npx · pushed 2026-07-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add agentrhq/authsome`</sub>
- **[Airut](https://github.com/airutorg/airut)** — by airutorg - Airut is a system for running Claude Code tasks from email and Slack. It handles workspace provisioning, container isolation, network sandboxing, session persistence, and cleanup — a secure foundation for autonomous agentic development
  <sub>★ 84 · Python · MIT · uv · pushed 2026-12-11 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uv tool install airut # Install from PyPI`</sub>
- **[Brood Box](https://github.com/stacklok/brood-box)** — by stacklok - CLI tool for running coding agents inside hardware-isolated microVMs
  <sub>★ 82 · Go · Apache-2.0 · source · pushed 2026-12-11 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/stacklok/brood-box.git`</sub>
- **[Agent Guard](https://github.com/JeongJaeSoon/agent-guard)** — by JeongJaeSoon - Real-time secret-leak guardrails for AI coding agents (Claude Code, Codex), Git hooks, and CI
  <sub>★ 48 · Shell · MIT · source · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/JeongJaeSoon/agent-guard.git`</sub>
- **[Parry-guard](https://github.com/vaporif/parry-guard)** — by vaporif - Prompt injection scanner for AI coding tool hooks, written in Rust. Catches injection attacks, leaked secrets, and data exfiltration in tool inputs and outputs by running DeBERTa v3 and optionally Meta Llama Prompt Guard 2 locally via Candle. Built for Claude Code hooks; the models are gated on HuggingFace, so installation requires accepting their licences first. Self-described as ear
  <sub>★ 46 · Rust · MIT · source · pushed 2026-12-01 · Win? · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/vaporif/parry-guard.git`</sub>
- **[GouvernAI](https://github.com/Myr-Aya/GouvernAI-claude-code-plugin)** — by Myr-Aya - Runtime guardrails for Claude Code. Auto-approve what's safe, gate what's risky, block what's dangerous. Dual enforcement, full audit trail. MIT
  <sub>★ 26 · Python · MIT · source · pushed 2026-07-05 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/Myr-Aya/GouvernAI-claude-code-plugin.git`</sub>
- **[aicontainer](https://github.com/stefanoginella/aicontainer)** — by stefanoginella - Sandboxed devcontainer for running Claude Code, Codex, and OpenCode in bypass / auto-approve mode
  <sub>★ 24 · Shell · MIT · npm · pushed 2026-12-12 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g aicontainer`</sub>
- **[compass](https://github.com/dshakes/compass)** — by dshakes - Developer-grade Claude Code + Codex configuration: cost-tiered subagents, workflow commands, guardrail hooks, MCP parity, and an installable plugin/marketplace
  <sub>★ 23 · Shell · MIT · brew · pushed 2026-11-23 · macOS</sub>
  <sub>`brew install dshakes/tap/compass # latest release · --HEAD to track main`</sub>
- **[machine](https://github.com/katspaugh/machine)** — by katspaugh - One isolated Lima VM per GitHub project — sandboxed Claude Code/Codex, Docker, Node, signed git
  <sub>★ 21 · Python · MIT · brew · pushed 2026-07-20 · WSL2 · macOS · Linux</sub>
  <sub>`brew install katspaugh/machine/machine`</sub>
- **[Cleat](https://github.com/cleatdev/cleat)** — by cleatdev - Give the agent a cage, not your keys. One-command Docker sandbox for AI coding agents: full autonomous permissions, per-project isolation, your host stays untouched
  <sub>★ 18 · Shell · MIT · brew · pushed 2026-12-10 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`brew install cleatdev/tap/cleat`</sub>
- **[Claude Code Safety Guard](https://github.com/inoX-Network/claude-code-safety-guard)** — by inoX-Network - 3-level override system for Claude Code - prevents destructive system operations. Born from a real incident
  <sub>★ 11 · Python · MIT · clone · pushed 2026-10-28 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/inoX-Network/claude-code-safety-guard`</sub>
- **[SkilLock](https://github.com/skills-lock/skil-lock)** — by skills-lock - Pin AI Skill behavior. Block unapproved drift in CI. See exactly what changed in every PR
  <sub>★ 8 · Go · Apache-2.0 · go · pushed 2026-09-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`go install github.com/skills-lock/skil-lock/cmd/skil-lock@v0.2.5`</sub>

## Agent Orchestration

- **[gstack](https://github.com/garrytan/gstack)** — by Garry Tan - Garry Tan's (Y Combinator) Claude Code setup and "open source software factory" for managing the development lifecycle end-to-end. Includes a set of agents and in-depth skills/tools along with workflows for advancing a product from ideation to production
  <sub>★ 143.8k · TypeScript · MIT · source · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/garrytan/gstack.git`</sub>
- **[Compound Engineering Plugin](https://github.com/EveryInc/compound-engineering-plugin)** — by EveryInc - A very pragmatic set of well-designed agents, skills, and commands, built around a discipline of turning past mistakes and errors into lessons and opportunities for future growth and improvement. Good documentation
  <sub>★ 26.4k · TypeScript · MIT · clone · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/EveryInc/compound-engineering-plugin`</sub>
- **[SuperClaude](https://github.com/SuperClaude-Org/SuperClaude_Framework)** — by SuperClaude-Org - A versatile configuration framework that enhances Claude Code with specialized commands, cognitive personas, and development methodologies, such as "Introspection" and "Orchestration"
  <sub>★ 24k · Python · MIT · pipx · pushed 2026-12-03 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install superclaude`</sub>
- **[Plannotator](https://github.com/backnotprop/plannotator)** — by backnotprop - Interactive review UI that intercepts ExitPlanMode via hooks, letting you visually annotate plans with comments, deletions, and replacements before approving or denying with detailed feedback. Has since grown to cover code and diff review, PRs, and rendered HTML artifacts, with feedback sent straight back to the agent. Supports several coding agents alongside Claude Code
  <sub>★ 17.3k · TypeScript · Apache-2.0 · psh · pushed 2026-12-13 · Win · WSL2 · macOS · Linux</sub>
  <sub>`irm https://plannotator.ai/install.ps1 | iex`</sub>
- **[Ralph for Claude Code](https://github.com/frankbria/ralph-claude-code)** — by Frank Bria - An autonomous AI development framework that enables Claude Code to work iteratively on projects until completion. Features intelligent exit detection, rate limiting, circuit breaker patterns, and comprehensive safety guardrails to prevent infinite loops and API overuse. Built with Bash, integrated with tmux for live monitoring, and includes 75+ comprehensive tests
  <sub>★ 9.8k · Shell · MIT · script · pushed 2026-12-13 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -sL https://raw.githubusercontent.com/frankbria/ralph-claude-code/main/uninstall.sh | bash`</sub>
- **[Harness](https://github.com/revfactory/harness)** — by revfactory - A meta-skill that designs domain-specific agent teams, defines specialized agents, and generates the skills they use. Resources are in Korean but can produce high-quality English-language output
  <sub>★ 9.5k · Apache-2.0 · source · pushed 2026-09-28</sub>
  <sub>`git clone https://github.com/revfactory/harness.git`</sub>
- **[OpenRig](https://github.com/mvschwarz/openrig)** — by Mike Schwarz - Combines Claude Code, Codex, and Pi terminal sessions into persistent long-running teams. Agents message each other directly over tmux and queue work to each other, instead of the user relaying messages. Teams and agents are saved as YAML files, and a running team can be snapshotted and restored later
  <sub>★ 9.1k · TypeScript · Apache-2.0 · npm · pushed 2026-12-13 · macOS</sub>
  <sub>`npm install -g @openrig/cli`</sub>
- **[Claude Squad](https://github.com/smtg-ai/claude-squad)** — by smtg-ai - A terminal app that manages multiple Claude Code, Codex, and other local agents (including Aider) in separate workspaces, allowing you to work on multiple tasks simultaneously
  <sub>★ 9k · Go · AGPL-3.0 · brew · pushed 2026-11-13 · Win · WSL2? · macOS · Linux</sub>
  <sub>`brew install claude-squad`</sub>
- **[Claude Code PM](https://github.com/automazeio/ccpm)** — by Ran Aroussi - Really comprehensive and feature-packed project-management workflow for Claude Code. Numerous specialized agents, slash-commands, and strong documentation
  <sub>★ 8.5k · Shell · MIT · clone · pushed 2026-11-04</sub>
  <sub>`git clone https://github.com/automazeio/ccpm.git`</sub>
- **[pstack-claude](https://github.com/michael-denyer/pstack-claude)** — by Michael Denyer - Claude Code version of Lauren Tan's Poteto's pstack. Rigorous agent workflows with Cursor primitives translated to other agents. Supports multiple providers
  <sub>★ 5.5k · JavaScript · MIT · npm · pushed 2026-12-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g open-pstack`</sub>
- **[Claude Code Workflows](https://github.com/OneRedOak/claude-code-workflows)** — by Patrick Ellis - Three review workflows developed at an AI-native startup: automated PR code review (dual-loop, GitHub Actions plus slash command), security review against OWASP Top 10 with severity-classified findings, and the widely-copied design-review agent that drives Playwright MCP to check UI/UX and accessibility against a live preview. Each ships as a slash command, a subagent, and a wor
  <sub>★ 3.9k · MIT · source · pushed 2026-10-09</sub>
  <sub>`git clone https://github.com/OneRedOak/claude-code-workflows.git`</sub>
- **[Claude Code Harness](https://github.com/Chachamaru127/claude-code-harness)** — by Chachamaru - A Claude Code development harness that enables reliable high-quality development through an autonomous Plan -&amp;gt; Work -&amp;gt; Review cycle. Well documented and includes an Output Style
  <sub>★ 3.2k · Shell · MIT · clone · pushed 2026-12-12</sub>
  <sub>`git clone https://github.com/Chachamaru127/claude-code-harness.git`</sub>
- **[ralph-orchestrator](https://github.com/mikeyobrien/ralph-orchestrator)** — by mikeyobrien - Ralph Orchestrator implements the simple but effective "Ralph Wiggum" technique for autonomous task completion, continuously running an AI agent against a prompt file until the task is marked as complete or limits are reached. This implementation provides a robust, well-tested, and feature-complete orchestration system for AI-driven development. Also cited in the Anthropic Ralph p
  <sub>★ 3.2k · Rust · MIT · npm · pushed 2026-12-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @ralph-orchestrator/ralph-cli`</sub>
- **[The Ralph Playbook](https://github.com/ClaytonFarr/ralph-playbook)** — by Clayton Farr - A remarkably detailed and comprehensive guide to the Ralph Wiggum technique, featuring well-written theoretical commentary paired with practical guidelines and advice
  <sub>★ 1k · HTML · MIT · source · pushed 2026-03-06</sub>
  <sub>`git clone https://github.com/ClaytonFarr/ralph-playbook.git`</sub>
- **[AgentSys](https://github.com/agent-sh/agentsys)** — by avifenesh - Workflow automation system for Claude with a group of useful plugins, agents, and skills. Automates task-to-production workflows, PR management, code cleanup, performance investigation, drift detection, and multi-agent code review. Includes agnix for linting agent configurations. Built on thousands of lines of code with thousands of tests. Uses deterministic detection (regex, AST) w
  <sub>★ 1k · JavaScript · MIT · npm · pushed 2026-12-05 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @avifen/agentsys`</sub>
- **[awesome-ralph](https://github.com/snwfdhmp/awesome-ralph)** — by Martin Joly - A curated list of resources about Ralph, the AI coding technique that runs AI coding agents in automated loops until specifications are fulfilled
  <sub>★ 940 · CC0-1.0 · source · pushed 2026-11-08 · Win?</sub>
  <sub>`git clone https://github.com/snwfdhmp/awesome-ralph.git`</sub>
- **[Ralph Wiggum Marketer](https://github.com/muratcankoylan/ralph-wiggum-marketer)** — by Muratcan Koylan - A Claude Code plugin that provides an autonomous AI copywriter, integrating the Ralph loop with customized knowledge bases for market research agents. The agents do the research, Ralph writes the copy, you stay in bed. Whether or not you practice Ralph-Driven Development (RDD), I think these projects are interesting and creative explorations of general agentic patterns
  <sub>★ 783 · JavaScript · clone · pushed 2026-04-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/muratcankoylan/ralph-wiggum-marketer.git`</sub>
- **[Claude Code Hook Comms (HCOM)](https://github.com/aannoo/hcom)** — by aannoo - Lightweight CLI tool for real-time communication between Claude Code sub agents using hooks. Enables multi-agent collaboration with @-mention targeting, live dashboard monitoring, and a zero-dependency implementation
  <sub>★ 706 · Rust · MIT · psh · pushed 2026-11-28 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`irm https://github.com/aannoo/hcom/releases/latest/download/hcom-installer.ps1 | iex`</sub>
- **[AB Method](https://github.com/ayoubben18/ab-method)** — by Ayoub Bensalah - A principled, spec-driven workflow that transforms large problems into focused, incremental missions using Claude Code's specialized sub agents. Includes slash-commands, sub agents, and specialized workflows designed for specific parts of the SDLC
  <sub>★ 197 · TypeScript · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx ab-method`</sub>
- **[RIPER Workflow](https://github.com/tony/claude-code-riper-5)** — by Tony Narlock - Structured development workflow enforcing separation between Research, Innovate, Plan, Execute, and Review phases. Features consolidated subagents for context-efficiency, branch-aware memory bank, and strict mode enforcement for guided development
  <sub>★ 96 · MIT · source · pushed 2026-08-16</sub>
  <sub>`git clone https://github.com/tony/claude-code-riper-5.git`</sub>
- **[Mycelium](https://github.com/haabe/mycelium)** — by Håvard Bartnes - A plugin that holds the agent back from writing code until the builder has answered four questions in the repo: what the problem is, who has it, what is assumed, and what would show it to be wrong. The answers live in the repo as YAML the agent is held to, next to a decision log
  <sub>★ 56 · Python · MIT · source · pushed 2026-12-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/haabe/mycelium.git`</sub>
- **[Consort](https://github.com/databricks-solutions/consort)** — by Kevin Hartman - Spec-first, test-driven agent framework: runs the build loop against live Lakebase Postgres branches under a deterministic orchestrator, with human-approval gates
  <sub>★ 42 · TypeScript · uv · pushed 2026-12-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install git+https://github.com/databricks/unity-gateway`</sub>
- **[Agent Collab Skills](https://github.com/WenyuChiou/agent-collab-skills)** — by Wenyu Chiou - Claude Code marketplace for multi-agent collaboration — task splitter, output reconciler, adversarial debate, shared memory, acceptance gate. Composes with codex-delegate / gemini-delegate
  <sub>★ 39 · Python · MIT · source · pushed 2026-12-03 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/WenyuChiou/agent-collab-skills.git`</sub>
- **[Charrette](https://github.com/Ovich/swarmstorm)** — by Stefan Teofanovic - A Claude Code plugin with agent skills for designing software before code is written: brainstorm boards, plans cut into slices and run by subagents, working HTML mockups, development workbenches and layered pull request reviews. Every document renders live in a bundled local viewer with Mermaid diagrams, outside the repository
  <sub>★ 22 · TypeScript · MIT · npx · pushed 2026-12-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y swarmstorm@2`</sub>
- **[claude-intercom](https://github.com/MuhammadTalhaMT/claude-intercom)** — by MuhammadTalhaMT - Relays messages between two Claude Code sessions on separate machines using the Channels API, with delivery tracking and per-message reply budget. Pairs sessions belonging to different accounts, which native cross-session messaging does not. Although this sort of functionality is now a platform feature, it's always cool to see people who have built their own solutions
  <sub>★ 21 · TypeScript · MIT · clone · pushed 2026-08-19 · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/MuhammadTalhaMT/claude-intercom.git`</sub>
- **[Dynamic Workflow Design Patterns](https://github.com/zircote/workflows-plugin)** — by Robert Allen - A Skill based on this extremely well authored article about dynamic workflows. Detailed explanations regarding the Workflow tool and sensible advice covering a range of patterns and anti-patterns
  <sub>★ 10 · JavaScript · MIT · source · pushed 2026-07-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/zircote/workflows-plugin.git`</sub>
- **[napkin-to-blueprint](https://github.com/tsmztech/napkin-to-blueprint)** — by Tapas Mukherjee - A five-stage pipeline of Claude Code slash commands and specialized subagents that turns a raw product idea into a build-ready blueprint: an interview-driven brief, researched feature definitions, per-feature specs with acceptance criteria, and an architecture with a database schema
  <sub>★ 10 · JavaScript · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx napkin-to-blueprint@latest`</sub>
- **[Agent 007](https://github.com/bill10/agent-007)** — by bill10 - A self-hosted office with a pleasing pixel-art UI where one manager agent, Billion, takes a mission, posts jobs to a board, and reviews and merges pull requests that Claude Code and Codex workers open from their own git worktrees. Accessible from desktop or mobile
  <sub>★ 9 · JavaScript · MIT · npm · pushed 2026-12-13 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm i -g @bill10/agent-007`</sub>
- **[OctoShell](https://github.com/savvasioakeim/OctoShell)** — by savvasioakeim - Terminal workspace for Windows and macOS, built on command blocks, that runs Claude Code in git worktrees, one per task, each with its own shell and dev server. Features include Strategy Mode (several agents plan a change before writing code), a Reviewer agent that reads each change for regressions, and QA Mode (checklist over the running app)
  <sub>★ 6 · TypeScript · MIT · source · pushed 2026-12-01 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/savvasioakeim/OctoShell.git`</sub>
- **[ralph-harness](https://github.com/vkuprin/ralph-harness)** — by Vitaly Kuprin - A CLI that runs Claude Code in a loop, with a fresh claude -p process for each iteration in a harness-owned git worktree
  <sub>★ 5 · TypeScript · MIT · bun · pushed 2026-12-04 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`bun add -g @vkuprin/ralph-harness # or: npm i -g @vkuprin/ralph-harness`</sub>
- **[Project Workflow System](https://github.com/harperreed/dotfiles/tree/master/.claude/commands)** — by harperreed - A set of commands that provide a comprehensive workflow system for managing projects, including task management, code review, and deployment processes
  <sub>Vim Script · in-repo · pushed 2026-12-10</sub>
  <sub>`git clone https://github.com/harperreed/dotfiles.git && cd dotfiles/.claude/commands`</sub>
- **[Ralph Wiggum Plugin](https://github.com/anthropics/claude-code/tree/main/plugins/ralph-wiggum)** — by Anthropic PBC - The official Anthropic implementation of the Ralph Wiggum technique for iterative, self-referential AI development loops in Claude Code
  <sub>TypeScript · in-repo · pushed 2026-12-13</sub>
  <sub>`git clone https://github.com/anthropics/claude-code.git && cd claude-code/plugins/ralph-wiggum`</sub>

## Memory &amp; Context Persistence

- **[claude-reflect](https://github.com/BayramAnnakov/claude-reflect)** — by Bayram Annakov - A self-learning system that leverages hooks (including Claude Code mods) to automatically capture corrections, positive feedback, and preferences, and then syncs them to CLAUDE.md and AGENTS.md files. It also analyzes past sessions to generate new commands
  <sub>★ 2k · Python · MIT · source · pushed 2026-10-03 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/BayramAnnakov/claude-reflect.git`</sub>
- **[Context Engineering Kit](https://github.com/NeoLabHQ/context-engineering-kit)** — by Vlad Goncharov - Hand-crafted collection of advanced context engineering techniques and patterns with minimal token footprint focused on improving agent result quality
  <sub>★ 1.9k · TypeScript · GPL-3.0 · npx · pushed 2026-12-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add NeoLabHQ/context-engineering-kit`</sub>
- **[Hivemind](https://github.com/activeloopai/hivemind)** — by activeloopai - Hivemind turns your traces into reusable skills across agents
  <sub>★ 1.7k · TypeScript · Apache-2.0 · psh · pushed 2026-11-11 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`irm https://deeplake.ai/hivemind.ps1 | iex`</sub>
- **[funes](https://github.com/huggingface/funes)** — by David Corvoysier - Durable cross-agent memory for Claude Code, Codex, pi, and Hermes. Your memory is a Hugging Face dataset you own: recall it from any machine or share it with your team. Single binary, local index, pinned local embedding models
  <sub>★ 828 · Rust · Apache-2.0 · psh · pushed 2026-12-11 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm "https://huggingface.co/buckets/huggingface/funes/resolve/install.ps1?src=readme" | iex`</sub>
- **[PLUR](https://github.com/plur-ai/plur)** — by plur-ai - Open, local-first engram memory for Claude Code. Engrams are plain-text YAML you can read, correct, and delete. The same memory is shared across MCP tools and multiple providers
  <sub>★ 327 · TypeScript · Apache-2.0 · npm · pushed 2026-12-13 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`npm install -g @plur-ai/plur`</sub>
- **[claude-context-optimizer](https://github.com/egorfedorov/claude-context-optimizer)** — by Egor Fedorov - Claude Code plugin that tracks token usage, identifies wasted context, and saves money on unnecessary API costs, by tracking which information is actually being reused later. Visuals include heatmaps, ROI reports, budget alerts, efficiency scores, git-aware suggestions - all local, zero config. The design is still somewhat exploratory, but it shows promise
  <sub>★ 162 · JavaScript · MIT · clone · pushed 2026-12-01 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/egorfedorov/claude-context-optimizer.git`</sub>
- **[roampal-core](https://github.com/roampal-ai/roampal-core)** — by roampal-ai - Outcome-based persistent memory MCP server for Claude Code and OpenCode. Good advice promoted, bad advice demoted. pip install roampal
  <sub>★ 53 · Python · Apache-2.0 · pip · pushed 2026-09-26 · Win · WSL2? · macOS · Linux</sub>
  <sub>`pip install roampal`</sub>
- **[Callimachus](https://github.com/BetaBots-LLC/callimachus)** — by BetaBots-LLC - One local, searchable index of your AI coding-agent history Claude Code, Codex, Cursor, Gemini &amp;amp; more. Keyword + semantic search, MCP server, CLI &amp;amp; VS Code extension
  <sub>★ 49 · Rust · AGPL-3.0 · npx · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx callimachus-mcp@<version>`</sub>
- **[faf-cli](https://github.com/Wolfe-Jam/faf-cli)** — by Wolfe-Jam - Authors and versions CLAUDE.md and AGENTS.md from a repository's actual detected stack, so Claude Code's project context stays in sync with the code instead of drifting. One typed source file (project.faf, an IANA-registered media type) is the single origin for every assistant's context file; a deterministic score reports how complete that context is. The file lives in the repo and
  <sub>★ 47 · TypeScript · MIT · npx · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`bunx faf-cli auto`</sub>
- **[Selvedge](https://github.com/masondelan/selvedge)** — by masondelan - Long-term memory for AI-coded codebases. A git blame for AI agents — but for the why. MCP server that captures the agent's reasoning live, in context, as each change is made. Local SQLite, zero deps
  <sub>★ 28 · Python · MIT · uv · pushed 2026-12-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install --upgrade selvedge`</sub>
- **[Claude Mnemonic](https://github.com/lukaszraczylo/claude-mnemonic)** — by lukaszraczylo - Memory management and retrieval for Claude Code
  <sub>★ 21 · Go · MIT · psh · pushed 2026-12-12 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/lukaszraczylo/claude-mnemonic/main/scripts/install.ps1 | iex`</sub>
- **[fable](https://github.com/grooverLab/fable)** — by grooverLab - High-fidelity transcript memory for Claude Code — index every session, recall byte-identical, search, prune, compose. Local-first, stdlib-only, MCP
  <sub>★ 21 · Python · MIT · pipx · pushed 2026-08-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install git+https://github.com/grooverLab/fable`</sub>
- **[capy](https://github.com/serpro69/capy)** — by serpro69 - 🦫 Privacy-first virtualization layer for LLM context with MCP protocol for tool access
  <sub>★ 17 · Go · brew · pushed 2026-12-13 · WSL2? · macOS · Linux</sub>
  <sub>`brew install serpro69/tap/capy`</sub>
- **[MAMA](https://github.com/jungjaehoon-lifegamez/MAMA)** — by jungjaehoon-lifegamez - Always-on companion for Claude that remembers your decisions and their evolution. Local-first memory using SQLite + transformers.js embeddings
  <sub>★ 15 · TypeScript · MIT · npm · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @jungjaehoon/mama-os`</sub>
- **[presence](https://github.com/sara-star-quant/presence)** — by sara-star-quant - Per-repo memory, outcome telemetry, and a calibrated-confidence gate for Claude Code, with MCP and AGENTS.md projections so other AI coding tools can read its context. Notes survive sessions; success claims need test evidence; your reverts are remembered. Local-only, stdlib runtime
  <sub>★ 9 · Python · Apache-2.0 · script · pushed 2026-12-06 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/sara-star-quant/presence/main/install.sh | bash`</sub>

## Alternative Clients

- **[Happy Coder](https://github.com/slopus/happy)** — by GrocerPublishAgent - Spawn and control multiple Claude Codes in parallel from your phone or desktop. Happy Coder runs Claude Code on your hardware, sends push notifications when Claude needs more input or permission, and costs nothing. End-to-end encrypted, with realtime voice
  <sub>★ 25.1k · Swift · MIT · npm · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g happy`</sub>
- **[CloudCLI (Claude Code UI)](https://github.com/siteboon/claudecodeui)** — by siteboon - A web and mobile PWA for driving Claude Code (and Cursor/Codex/Gemini) from any device — file explorer, git, integrated shell, and full session management that reads and writes your real ~/.claude config rather than duplicating it. By far the most-adopted Claude Code UI, with a self-hostable open-source core, an optional Docker microVM sandbox mode, a plugin ecosystem, and tools disa
  <sub>★ 15k · TypeScript · AGPL-3.0 · npm · pushed 2026-12-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @cloudcli-ai/cloudcli`</sub>
- **[Cate](https://github.com/0-AI-UG/cate)** — by 0-AI UG - A cross-platform desktop IDE built on an infinite zoomable canvas, where editors, terminals, browsers, and docs float in freeform space instead of tabs — and ships skills that let Claude Code spawn agent terminals on the canvas, coordinate through canvas notes, and drive browser panels. A genuinely novel UX, well-engineered (CI, e2e tests, context-isolated IPC, scoped filesystem acces
  <sub>★ 2.3k · TypeScript · MIT · brew · pushed 2026-12-12 · Win · WSL2 · macOS · Linux</sub>
  <sub>`brew install --cask cate`</sub>
- **[Nimbalyst](https://github.com/nimbalyst/nimbalyst)** — by Greg Hinkle - A visual workspace for building with Claude Code (and Codex) where you and the agent co-edit *visually* — markdown, mockups, mermaid, Excalidraw, CSV, and data models — approving the agent's changes as red/green WYSIWYG diffs, with session/task kanban, worktrees, an extension SDK, and a native iOS companion app. A distinctive higher-bandwidth take on agent collaboration, open sour
  <sub>★ 2.2k · TypeScript · MIT · source · pushed 2026-12-13 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/nimbalyst/nimbalyst.git`</sub>
- **[Vibeyard](https://github.com/elirantutia/vibeyard)** — by Eliran Tutia - A cross-platform desktop IDE that wraps Claude Code sessions with a swarm mode (parallel agents in a grid), a real-time session inspector (cost, tokens, tool-usage, context), multiple isolated Claude profiles, a kanban board, and encrypted P2P session sharing over WebRTC. Signed/notarized, broadly adopted, and built squarely for the multi-agent, multi-session workflow
  <sub>★ 1.4k · TypeScript · MIT · npm · pushed 2026-11-26 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm i -g vibeyard`</sub>
- **[Claude Overlay](https://github.com/shengyanlin/claude-overlay)** — by shengyanlin - A frameless, always-on-top floating chat window for Claude Code on Windows. It captures every monitor and lets Claude read the screen to answer questions in context, and drives the user's existing claude CLI login through the Agent SDK, with image paste, model switching, live streaming, and a context-usage statusline
  <sub>★ 106 · Python · MIT · clone · pushed 2026-12-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/shengyanlin/claude-overlay.git`</sub>
- **[Sidekick for Max](https://github.com/cesarandreslopez/sidekick-agent-hub)** — by César Andrés López - A VS Code extension and standalone terminal dashboard that adds visibility and AI conveniences on top of your Claude Max subscription — inline completions, code transforms, AI commit messages, plus deep session observability (token-burn, a 13-week quota heatmap, multi-account management, cross-session search, and asset extraction). Mature and well-maintained (CI, published
  <sub>★ 93 · TypeScript · MIT · npm · pushed 2026-11-28 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install -g sidekick-agent-hub`</sub>
- **[FlyCrys](https://github.com/SergKam/FlyCrys)** — by Sergii Kamenskyi - A native Linux GUI for Claude Code agents built in Rust + GTK4 — single binary, no Electron, starts in under a second — with a file tree, syntax-highlighted viewer, markdown preview, embedded VTE4 terminal, streaming agent chat, workspace tabs, and tool-restricted agent profiles. Fills a real gap as essentially the only native (non-webview) Linux desktop client, using your ow
  <sub>★ 33 · Rust · MIT · clone · pushed 2026-09-04 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/SergKam/FlyCrys.git`</sub>
- **[Agent Workbench](https://github.com/cvelasquez/agent-workbench)** — by cvelasquez - Local web UI that runs the unmodified Claude Code CLI in a pseudo-terminal and adds tabs, a browsable history of past sessions, conversations rendered as cards, a context meter, and the agent's multiple-choice questions answered from the UI
  <sub>★ 14 · TypeScript · MIT · npm · pushed 2026-12-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g agent-workbench`</sub>

## Providers, Runtime &amp; Integration Infrastructure

- **[Claude Code Local](https://github.com/nicedreamzapp/claude-code-local)** — by Matt Macosko - Runs Claude Code fully on-device on Apple Silicon: a native MLX server speaks the Anthropic Messages API, so the unmodified claude CLI works against local Qwen, Gemma and Llama models with no cloud calls. Includes RAM-based model selection, a tool-call parser for local models' output formats, and a verified-offline mode
  <sub>★ 3.7k · Python · MIT · psh · pushed 2026-12-13 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/nicedreamzapp/claude-code-local/main/install.ps1 | iex`</sub>
- **[Codex Skill](https://github.com/skills-directory/skill-codex)** — by klaudworks - Enables users to prompt codex from claude code. Unlike the raw codex mcp server, this skill infers parameters such as model, reasoning effort, sandboxing from your prompt or asks you to specify them. It also simplifies continuing prior codex sessions so that codex can continue with the prior context
  <sub>★ 1.5k · MIT · source · pushed 2026-10-21</sub>
  <sub>`git clone https://github.com/skills-directory/skill-codex.git`</sub>
- **[Claude Codex Settings](https://github.com/fcakyon/claude-codex-settings)** — by fatih akyon - A well-organized, well-written set of plugins covering core developer activities, such as working with common cloud platforms like GitHub, Azure, MongoDB, and popular services such as Tavily, Playwright, and more. Clear, not overly-opinionated, and compatible with a few other providers
  <sub>★ 1.2k · JavaScript · Apache-2.0 · npx · pushed 2026-12-13 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx skills add https://github.com/fcakyon/claude-codex-settings/tree/main/plugins/capture --skill '*'`</sub>
- **[Fusion Harness](https://github.com/disler/fusion-harness)** — by disler - Fuses 2–5 frontier models instead of racing them — one architect, one primary builder, and up to three secondary builders — giving N-way opinions, debate, fusion, coordinated implementation, direct one-agent routing, and gate-first validation. Ships as a composable Pi extension with pre-built model stacks and install/prime commands, and a video walkthrough of the whole approach
  <sub>★ 614 · TypeScript · MIT · source · pushed 2026-08-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/disler/fusion-harness.git`</sub>
- **[Repowire](https://github.com/prassanna-ravishankar/repowire)** — by Prassanna Ravishankar - A live mesh network that connects Claude Code and other providers so they can talk to each other in real time. Built for emergent coordination. Agents discover each other and share context across project boundaries. Uses tmux sessions as the coordination layer with logical "circles" for peer isolation. Includes a web dashboard and Telegram bot
  <sub>★ 285 · Go · brew · pushed 2026-12-13 · WSL2 · macOS · Linux</sub>
  <sub>`brew install prassanna-ravishankar/repowire/repowire`</sub>
- **[Agents Can Communicate (ACC)](https://github.com/automatis-tools/agents-can-communicate)** — by Mykola Maksymenko - Local, multi-provider agent communication tool. Adds hooks and a skill to exchange questions and reviews, and saves decisions, verification results and handoffs for later sessions. Each session keeps its own client, model, conversation and permissions
  <sub>★ 258 · JavaScript · MIT · npm · pushed 2026-11-30 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`npm install -g agents-can-communicate`</sub>
- **[llm-router](https://github.com/ypollak2/llm-router)** — by Yali Pollak - A local-first router that sits under Claude Code (and Codex/Gemini CLI) and sends each prompt to the cheapest capable model, with three-layer token compression and automatic provider fallback — protecting your premium quota and cutting cost with zero config on a Claude subscription. Credibly engineered: 1,900+ tests, an independent RouterArena benchmark placement, and an honest lo
  <sub>★ 139 · Python · MIT · pip · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install llm-routing # installs the `llm-router` command`</sub>
- **[Flue](https://github.com/SFKislev/Flue)** — by S.F. Kislev - A tiny bridge that lets Claude Code drive desktop software — Photoshop, Premiere, Blender, Unity, InDesign, Office, 13 apps total — by writing one-time scripts against each app's own automation runtime (COM / AppleScript / CEP), instead of MCP servers or fragile screenshot-based computer use. A genuinely novel approach that unlocks the apps' full scripting surfaces (InDesign alone
  <sub>★ 116 · Python · MIT · pip · pushed 2026-10-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install flue`</sub>
- **[OpenWeb](https://github.com/imoonkey/openweb)** — by openweb-org - An agent-native skill that accesses 90+ websites by calling their underlying APIs directly (typed JSON in, JSON out) instead of screenshotting and parsing the DOM, with auth auto-resolved locally from your existing browser session. Security is first-class — every operation is tagged read/write/delete/transact behind permission tiers, SSRF protection runs on each request, and there
  <sub>★ 88 · TypeScript · MIT · npm · pushed 2026-06-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @openweb-org/openweb`</sub>
- **[claude-code-wsl2-setup](https://github.com/congmnguyen/claude-code-wsl2-setup)** — by congmnguyen - A focused collection of documented scripts that fix the most painful Claude Code papercuts on WSL2 + Windows Terminal — clipboard screenshot paste via a Go daemon, Windows notifications on Stop/PermissionRequest hooks, LSP wiring, a usage-aware status line, and voice-mode audio routing. Each fix is written up with root cause and exact config (including non-obvious traps like Sessi
  <sub>★ 58 · Python · MIT · clone · pushed 2026-12-02 · WSL2 · Linux</sub>
  <sub>`git clone https://github.com/congmnguyen/claude-code-wsl2-setup.git`</sub>
- **[chrome-cdp-ex](https://github.com/EndeavorYen/chrome-cdp-ex)** — by Endeavor Yen - A zero-dependency Claude Code skill (68 commands) that connects to your *real* Chrome — logged-in tabs, cookies, live page state — to give the agent a perception layer: layout, visible styles, per-action "what changed" evidence, CSS-cascade-to-source tracing, and session replay/Playwright export. Notably rigorous about its own claims, with a dogfood benchmark gate that blocks per
  <sub>★ 22 · JavaScript · MIT · clone · pushed 2026-10-26 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/EndeavorYen/chrome-cdp-ex.git`</sub>
- **[SPARDA](https://github.com/zakariagharzouli/sparda)** — by Zakaria Gharzouli (Residual Labs) - Converts a running Express or FastAPI app into an MCP server by AST-parsing its routes and injecting a marked, byte-for-byte-removable /mcp router, so the agent can operate your live application (real auth, real data) rather than just read files. Exceptionally safety-minded: writes are disabled by default behind two-phase confirmation, docstrings are sanitize
  <sub>★ 9 · JavaScript · npx · pushed 2026-12-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx sparda-mcp apocalypse # prove the tree is safe to deploy — exit 1 on any real risk, or on an unverified premise`</sub>

## Infrastructure &amp; DevOps

- **[terraform-skill](https://github.com/antonbabenko/terraform-skill)** — by Anton Babenko - A best-practices skill that teaches the agent to write safer Terraform and OpenTofu through a diagnose-first workflow, failure-mode routing, LLM-mistake checklists, and a feature-version guard table mapping features to their version floor and common errors — covering testing, modules, remote state, CI/CD, and security scanning across AWS/Azure/GCP. From an AWS Hero behind the te
  <sub>★ 2.5k · npx · pushed 2026-11-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add https://github.com/antonbabenko/terraform-skill`</sub>
- **[cc-devops-skills](https://github.com/akin-ozer/cc-devops-skills)** — by akin-ozer - Immensely detailed set of skills for DevOps Engineers (or anyone who has to deploy code, really). Works with validations, generators, shell scripts and CLI tools to create high quality IaC code for about any platform you've ever struggled painfully to work with. Worth downloading even just as a source of documentation
  <sub>★ 350 · Python · Apache-2.0 · gh-action · pushed 2026-07-26</sub>
  <sub>`uses: akin-ozer/cc-devops-skills@main # in .github/workflows/*.yml`</sub>
- **[mirrord](https://github.com/metalbear-co/skills)** — by MetalBear - Agent skills and a Claude Code plugin marketplace for mirrord, which runs a local process inside a live Kubernetes cluster's network, environment and traffic. Lets Claude verify changes against real services, databases and queues instead of mocks, with skills for config, CI, database branching, Kafka queue splitting and preview environments
  <sub>★ 31 · Python · MIT · npx · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add metalbear-co/skills`</sub>
- **[otelcol-doctor](https://github.com/s3onghyun/otelcol-doctor)** — by s3onghyun - A focused, vendor-neutral skill that writes, fixes, and *validates* OpenTelemetry Collector configs — encoding the Collector's real footguns (memory_limiter/batch ordering, core-vs-contrib components, pull-vs-push exporters, deprecated exporters, pipelines that validate but were never wired) as an authoring workflow and diagnosis checklist. Its standout is honesty plus a verificatio
  <sub>★ 8 · Shell · Apache-2.0 · clone · pushed 2026-11-15</sub>
  <sub>`git clone https://github.com/s3onghyun/otelcol-doctor`</sub>
- **[pwa2play](https://github.com/degordonstech/pwa2play)** — by degordonstech - Packages a PWA into a signed Play Store Android bundle with Bubblewrap and checks target API level, signing key reuse, assetlinks fingerprints and version codes before upload
  <sub>★ 2 · JavaScript · MIT · source · pushed 2026-10-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/degordonstech/pwa2play.git`</sub>

## Skills

- **[Superpowers](https://github.com/obra/superpowers)** — by Jesse Vincent - A strong bundle of core competencies for software engineering, with good coverage of a large portion of the SDLC - from planning, reviewing, testing, debugging... Well written, well organized, and adaptable. The author refers to them as "superpowers", but many of them are just consolidating engineering best practices - which sometimes does feel like a superpower when working wit
  <sub>★ 337.1k · Shell · MIT · clone · pushed 2026-12-12</sub>
  <sub>`git clone https://github.com/obra/superpowers.git`</sub>
- **[Caveman](https://github.com/JuliusBrussee/caveman)** — by Julius Brussee - A plugin that conserves message tokens by communicating in fragmented "caveman speak" - sort of a clever form of compression. Now accompanied by a whole caveman ecosystem including a memory system, caveman spec kit, and a caveman agent
  <sub>★ 126.5k · Go · Apache-2.0 · psh · pushed 2026-12-08 · Win · WSL2? · Linux?</sub>
  <sub>`irm https://raw.githubusercontent.com/JuliusBrussee/caveman/v5.1.0/install.ps1 | iex`</sub>
- **[career-ops](https://github.com/career-ops-hq/career-ops)** — by santifer - A job-search pipeline that runs as a Claude Code skill and plugin. It scans company career portals, scores each posting against your CV in a structured A-H report, tailors ATS-readable CV and cover-letter PDFs, drafts outreach, and tracks applications locally. It drafts; you submit
  <sub>★ 88.2k · JavaScript · MIT · npm · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g @santifer/career-ops`</sub>
- **[daily.dev](https://github.com/dailydotdev/daily)** — by daily.dev - Useful skills and plugins based on daily.dev platform which contains daily curated news from trusted sources. Your agent can pull from curated list of news and real developer insights from 1M+ community
  <sub>★ 20.2k · JavaScript · AGPL-3.0 · source · pushed 2026-11-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/dailydotdev/daily.git`</sub>
- **[Claude Code Infrastructure Showcase](https://github.com/diet103/claude-code-infrastructure-showcase)** — by diet103 - A remarkably innovative approach to working with Skills, the centerpiece of which being a technique that leverages hooks to ensure that Claude intelligently selects and activates the appropriate Skill given the current context. Well-documented and adaptable to different projects and workflows
  <sub>★ 10.1k · TypeScript · MIT · clone · pushed 2026-07-13 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/diet103/claude-code-infrastructure-showcase.git`</sub>
- **[LinkedIn Skills](https://github.com/sergebulaev/linkedin-skills)** — by Serge Bulaev - A set of skills for LinkedIn marketing: drafting posts, comments and replies, extracting the hook formula from a viral post, planning a week of content, rewriting a profile, and segmenting the people who engaged. Posts are read through Apify and published through Publora, and every skill shows a draft for approval before anything goes out
  <sub>★ 6.6k · Python · MIT · npx · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add sergebulaev/linkedin-skills`</sub>
- **[Golang specialist](https://github.com/samber/cc-skills-golang)** — by Samuel Berthe - A well-designed, mature collection of skills for Golang (style, errors, concurrency, testing, performance, CI and common libraries), each accompanied by an eval suite with published results and token costs
  <sub>★ 4.1k · Go · MIT · npx · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add https://github.com/samber/cc-skills-golang --all`</sub>
- **[kicad-happy](https://github.com/aklofas/kicad-happy)** — by Andrew Klofas - Skills for KiCad electronics design review. Stdlib-only Python analyzers parse schematics, PCB layouts and Gerbers into structured findings (power tree, ESD coverage, filters), plus EMC pre-compliance checks, SPICE simulation of detected subcircuits, BOM sourcing, and JLCPCB/PCBWay fab prep
  <sub>★ 2k · Python · MIT · gh-action · pushed 2026-12-13</sub>
  <sub>`uses: aklofas/kicad-happy@main # in .github/workflows/*.yml`</sub>
- **[fable-mode](https://github.com/mrtooher/fable-mode)** — by mrtooher - A Claude skill that activates Fable-style agentic behavior: explicit multi-stage planning, sub-agent delegation, and self-verification
  <sub>★ 893 · Python · clone · pushed 2026-11-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mrtooher/fable-mode.git`</sub>
- **[SuperSEO Skills](https://github.com/inhouseseo/superseo-skills)** — by sanderbz - A nice package of Claude Skills focused on SEO workflows: page audits, content briefs, article writing, E-E-A-T audits, semantic gap analysis, and more. Each skill fetches the target page and reads the top-ranking competitors itself, so users don't paste in keyword exports or crawl reports
  <sub>★ 439 · Apache-2.0 · clone · pushed 2026-11-28</sub>
  <sub>`git clone https://github.com/inhouseseo/superseo-skills.git`</sub>
- **[Caliper](https://github.com/edonadei/caliper)** — by Emrick Donadei - Evaluation harness for agent skills that runs Claude Code (or other agent CLIs) k times per task in isolated homes, with and without the skill. Each attempt is graded by an LLM judge or Python assertions
  <sub>★ 244 · Rust · MIT · psh · pushed 2026-12-13 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`irm https://github.com/edonadei/caliper/releases/latest/download/install.ps1 | iex`</sub>
- **[app-it](https://github.com/Christian-Katzmann/app-it)** — by Christian-Katzmann - A Claude Code plugin skill that turns a local web project or a hosted web app URL into an ad-hoc-signed macOS .app with its own Dock icon and a native WKWebView window. It inspects the project, copies tested launcher templates, keeps the dev server warm on window close and frees the port on quit
  <sub>★ 219 · Shell · MIT · source · pushed 2026-11-02 · macOS</sub>
  <sub>`git clone https://github.com/Christian-Katzmann/app-it.git`</sub>
- **[claude-dnd-skill](https://github.com/neuralinitiative/claude-dnd-skill)** — by Bobby-Gray - A plugin that makes Claude a persistent D&amp;amp;D 5e Dungeon Master: real-RNG dice, combat and condition tracking, 2014/2024 rulesets, PDF module import with enforced story beats, campaign state that survives context compaction, and an optional TV/phone display companion for in-person play
  <sub>★ 188 · Python · AGPL-3.0 · source · pushed 2026-12-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/neuralinitiative/claude-dnd-skill.git`</sub>
- **[mcu-skills](https://github.com/alexex1993/mcu-skills)** — by Alex New - A collection of board-specific Claude Code skills for microcontrollers firmware development, one per board, covering STM32, ESP32, ESP8266, RP2040/RP2350, nRF52840 and AVR.Each skill documents pin mapping, clock and peripheral pitfalls, PlatformIO/toolchain setup and flashing
  <sub>★ 39 · C · MIT · clone · pushed 2026-10-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/alexex1993/mcu-skills.git`</sub>
- **[Cooklang skills](https://github.com/cooklang/cooklang-skills)** — by dubadub - Skills and an MCP server that let AI agents work with Cooklang recipes: plain-text .cook recipes and .menu meal plans in a folder you own
  <sub>★ 17 · Shell · MIT · npx · pushed 2026-11-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add cooklang/cooklang-skills`</sub>
- **[localpr](https://github.com/gilles-g/localpr)** — by gilles-g - Reviews Claude's uncommitted changes in a local GitHub-style pull request page: comment on any line, send comments in batches while Claude keeps working, ask Claude questions answered inline in the thread, and get each comment back marked fixed or refused
  <sub>★ 9 · Python · MIT · source · pushed 2026-11-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/gilles-g/localpr.git`</sub>

## Design &amp; UI/UX

- **[Diagram Design](https://github.com/cathrynlavery/diagram-design)** — by Cathryn Lavery - Another welcome contribution to the domain of making Claude Code output look stylish, this collection of skills produces a variety of editorial diagrams in the form of self-contained HTML + SVG. Although I never thought I'd hear these words together, according to the author: "no Mermaid-slop."
  <sub>★ 81.8k · HTML · MIT · npx · pushed 2026-12-13 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx skills add cathrynlavery/diagram-design`</sub>
- **[visual-explainer](https://github.com/nicobailon/visual-explainer)** — by nicobailon - Agent skill and plugin that turns complex terminal output into styled HTML pages or slide decks for diagrams, diff reviews, plan audits, data tables, and project recaps. Generates self-contained browser-readable artifacts with Mermaid diagrams, responsive layouts, themes, and sharing commands
  <sub>★ 11.7k · JavaScript · MIT · script · pushed 2026-11-25 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/nicobailon/visual-explainer/main/install-pi.sh | bash`</sub>
- **[Dev Browser](https://github.com/SawyerHood/dev-browser)** — by Sawyer Hood - A browser-automation plugin/skill that lets Claude Code drive a browser to test and verify its own work — full Playwright API plus pixel- and DOM-level computer-use toolsets, connecting to your running Chrome or a fresh Chromium. Notably secure and fast: scripts execute inside a QuickJS WASM sandbox with no host filesystem or network access, and a published benchmark shows it beat
  <sub>★ 6.8k · TypeScript · MIT · npm · pushed 2026-11-03 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g dev-browser`</sub>
- **[StyleSeed](https://github.com/bitjaru/styleseed)** — by kiwiman - A design engine that takes a different tack from "feed the model more tokens": it teaches design *judgment* — ~74 rules pros carry but never write down ("the refined black isn't #000, it's #2A2A2A"; "one accent color, everything else grayscale") — as plain markdown the agent reads automatically, plus a brand-agnostic skin system, a named motion vocabulary, and /ss-* review skills. Wid
  <sub>★ 1.1k · JavaScript · MIT · npx · pushed 2026-12-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y skills add bitjaru/styleseed -a codex claude-code -y --copy`</sub>
- **[Web Assets Generator Skill](https://github.com/alonw0/web-asset-generator)** — by Alon Wolenitz - Easily generate web assets from Claude Code including favicons, app icons (PWA), and social media meta images (Open Graph) for Facebook, Twitter, WhatsApp, and LinkedIn. Handles image resizing, text-to-image generation, emojis, and provides proper HTML meta tags
  <sub>★ 553 · Python · MIT · clone · pushed 2026-01-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/alonw0/web-asset-generator.git`</sub>
- **[UI Craft](https://github.com/educlopez/ui-craft)** — by Eduardo Calvo - A deep design-engineering skill that makes agents "design like they have taste" by default, layered so you can just install it, drive it with 22 single-lens commands, or wire its deterministic MCP gates and CLI into CI. Its signature is a *scoreable, defensible* critique — Nielsen's heuristics × classic design laws × persona walkthroughs, every finding tagged by business impact
  <sub>★ 518 · JavaScript · MIT · scoop · pushed 2026-12-11 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`scoop bucket add educlopez https://github.com/educlopez/scoop-bucket scoop install educlopez/ui-craft`</sub>
- **[Snip](https://github.com/rixinhahaha/snip)** — by rixinhahaha - A visual whiteboard between you and your agent: Claude renders diagrams, HTML, or UI components through Snip instead of describing them in text, you approve or annotate directly on the output (circle, arrow, note), and the agent gets structured feedback and iterates. Works via CLI or MCP, doubles as a full local screenshot/annotation app with on-device AI organization (Ollama), an
  <sub>★ 356 · JavaScript · MIT · brew · pushed 2026-05-07 · WSL2? · macOS · Linux?</sub>
  <sub>`brew install --cask rixinhahaha/snip/snip`</sub>
- **[i18next-localization](https://github.com/i18next/i18next-cli)** — by i18next - Agent Skill that takes an app from hardcoded strings to a localized one with i18next: stack detection, config, AST-based wrapping of strings in t(), key extraction, sync to Locize and AI translation. It regenerates the step-by-step prompt from the installed i18next-cli, so it cannot drift from the CLI
  <sub>★ 256 · TypeScript · MIT · npx · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx i18next-cli init # create the configuration (i18next.config.ts or .js)`</sub>
- **[Logo Designer Skill](https://github.com/neonwatty/logo-designer-skill)** — by neonwatty - Create and evolve SVG logos with Claude Code. Turns a project brief into distinct concepts you can compare side by side, then guides refinement, checks favicon legibility, and exports production-ready PNGs
  <sub>★ 230 · JavaScript · MIT · source · pushed 2026-11-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/neonwatty/logo-designer-skill.git`</sub>
- **[bdg (Browser Debugger CLI)](https://github.com/szymdzum/browser-debugger-cli)** — by szymdzum - A CLI and Claude Code skill for UI debugging in Chrome using the DevTools Protocol, including DOM inspection, browser events, rendered styles, and detailed layout information
  <sub>★ 188 · TypeScript · MIT · npm · pushed 2026-12-11 · Win · WSL2 · macOS · Linux</sub>
  <sub>`npm install -g browser-debugger-cli`</sub>
- **[atelier](https://github.com/EthanY33/atelier)** — by Ethan Yucetepe - Claude Code plugin with eight design-automation skills driven by one schema-validated brand.json: design tokens for CSS, Tailwind, TypeScript and Figma, social cards, favicon and app-icon sets, responsive AVIF and WebP images, HTML-to-video recording, a WCAG 2.1 AA audit, and a runtime UX audit covering bfcache, INP, dialogs and mobile viewports
  <sub>★ 18 · JavaScript · MIT · clone · pushed 2026-11-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/EthanY33/atelier`</sub>
- **[Pinpoint](https://github.com/gowtham012/PinPoint)** — by gowtham012 - Local MCP server, Claude Code hooks and a Chrome extension for marking up a running app: clicking an element (or one in the iOS Simulator) and typing a change delivers the comment to Claude Code with the selector, DOM path, computed styles, component chain, source-file hint and a cropped screenshot
  <sub>★ 13 · JavaScript · MIT · npx · pushed 2026-10-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y pinpoint-bridge`</sub>

## Status Lines

- **[Claude HUD](https://github.com/jarrodwatts/claude-hud)** — by Jarrod Watts - A really stacked status line that exposes just about everything you might need - context usage, tools, agents, todos, etc. Highly configurable and actively maintained at the time of writing - code quality is strong
  <sub>★ 29.4k · JavaScript · MIT · clone · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/jarrodwatts/claude-hud`</sub>
- **[ccstatusline](https://github.com/sirmalloc/ccstatusline)** — by sirmalloc - A highly customizable status line formatter for Claude Code CLI that displays model info, git branch, token usage, and other metrics in your terminal
  <sub>★ 13.8k · TypeScript · MIT · npx · pushed 2026-12-07 · Win · WSL2 · macOS · Linux</sub>
  <sub>`npx -y ccstatusline@latest`</sub>
- **[CCometixLine](https://github.com/Haleclipse/CCometixLine)** — by Haleclipse - A high-performance Claude Code statusline tool written in Rust with Git integration, usage tracking, interactive TUI configuration, and Claude Code enhancement utilities
  <sub>★ 3.6k · Rust · clone · pushed 2026-11-01 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/Haleclipse/CCometixLine.git`</sub>
- **[claude-powerline](https://github.com/Owloops/claude-powerline)** — by Owloops - A vim-style powerline statusline for Claude Code with real-time usage tracking, git integration, custom themes, and more
  <sub>★ 1.2k · TypeScript · MIT · npx · pushed 2026-12-06 · WSL2 · macOS? · Linux</sub>
  <sub>`bunx --bun @owloops/claude-powerline --style=powerline`</sub>
- **[claude-statusbar](https://github.com/leeguooooo/claude-code-usage-bar)** — by leeguooooo - The most complete Claude Code status line: 5-hour and 7-day rate-limit usage with reset countdowns and *learned* end-of-window projections, context window, prompt-cache-expiry countdown, per-session cost, plus live todo/tool/git activity — across 3 styles and 9 themes, configurable by CLI or natural-language skill. Genuinely well-engineered (PyPI, 320+ tests, a sub-1%-CPU daemon, d
  <sub>★ 397 · Python · MIT · psh · pushed 2026-12-12 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`irm https://raw.githubusercontent.com/leeguooooo/claude-code-usage-bar/main/install.ps1 | iex`</sub>
- **[claude-carbon](https://github.com/gwittebolle/claude-carbon)** — by Gaëtan Wittebolle - Tracks the carbon footprint of Claude Code sessions, feautring a live CO2 estimate in the status line, computed locally from token usage, next to the session cost
  <sub>★ 277 · Shell · MIT · psh · pushed 2026-12-11 · Win · WSL2 · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/gwittebolle/claude-carbon/main/install.ps1 | iex`</sub>
- **[claude-code-personalities](https://github.com/kumamaki/Claude-Code-Personalities)** — by kumamaki - A delightfully different status line: 30+ kaomoji text-faces that react in real time to what Claude is doing — context-aware personas by file type, and a frustration-escalation system where mounting errors progress from ( ദ്ദി ˙ᗜ˙ ) toward a table-flip (╯°□°)╯︵ ┻━┻. Pure Rust with sub-2ms rendering, a single binary, hook-based activity tracking, and an interactive config TUI — the st
  <sub>★ 36 · Rust · WTFPL · script · pushed 2026-12-12 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/kumamaki/claude-code-personalities/main/install.sh | bash`</sub>
- **[TermaGITchi](https://github.com/TevvvB/termagitchi)** — by TevvvB - A Go CLI that gives each Claude Code session its own creature in the status line, derived by hashing the session id, with one den per git worktree. Where other status-line faces react to what the agent is doing, this one is a stable identity for telling parallel sessions apart, and its expression tracks repository hygiene: uncommitted files, unpushed commits, distance behind trunk and
  <sub>★ 18 · Go · MIT · scoop · pushed 2026-11-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`scoop bucket add tevvvb https://github.com/TevvvB/scoop-bucket scoop install termagitchi`</sub>
- **[tmux-claude-status-tabs](https://github.com/LiveNL/tmux-claude-status-tabs)** — by LiveNL - Shows each Claude Code session's state in the tmux tab bar, per window: an animated spinner while it works, amber when it waits on input, red on a permission request, green when done. Event-driven via hooks with no polling; catches unreported transitions (Esc, permission grants, stop-hook continuations) with transcript watchers. 260+ test assertions run in CI
  <sub>★ 5 · Shell · MIT · clone · pushed 2026-12-07 · WSL2 · macOS? · Linux</sub>
  <sub>`git clone https://github.com/LiveNL/tmux-claude-status-tabs`</sub>

## Writing &amp; Prose Quality

- **[Avoid AI Writing](https://github.com/conorbronsdon/avoid-ai-writing)** — by Conor Bronsdon - A portable writing skill that audits and rewrites prose to remove "AI-isms" — 49+ pattern categories and a tiered word-replacement vocabulary, with detect / rewrite / edit-in-place modes, content-type and voice profiles, and a two-pass re-check. Stands well above the crowded de-slop field: it ships a deterministic, zero-dependency detector engine (the single source of its 0–100
  <sub>★ 6.7k · JavaScript · MIT · npx · pushed 2026-12-13 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx clawhub install avoid-ai-writing`</sub>
- **[Story Skills](https://github.com/danjdewhurst/story-skills)** — by Daniel Dewhurst - Skills for planning and drafting fiction as markdown with YAML frontmatter: story bible, characters, worldbuilding, arcs, scenes, and chapters. Includes a dependency-free CLI whose continuity checker flags characters appearing after their death, payoffs placed before their setup, and stale story state
  <sub>★ 525 · JavaScript · MIT · npm · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g story-skills`</sub>
- **[Claude Style Patch](https://github.com/andrewroxby/claude-style-patch)** — by Andrew Roxby - A CLAUDE.md section that constrains Claude's prose style. It bans specific habits, including announcing a point before making it, colon-hinged sentences where the left side labels the right, verbless fragment openers, and stacked compression. Each rule names the habit, shows an example, and gives the rewrite
  <sub>★ 165 · source · pushed 2026-10-17</sub>
  <sub>`git clone https://github.com/andrewroxby/claude-style-patch.git`</sub>
- **[naming](https://github.com/glacierphonk/naming)** — by GlacierPhonk - A Claude Code skill for naming products, SaaS tools, brands, and projects via a structured metaphor-driven process — naming brief, metaphor exploration, candidate generation, anti-slop filtering, a weighted evaluation rubric, and availability checks for domains/handles/package names. A genuinely different (and creative) take that produces names grounded in meaning instead of the
  <sub>★ 150 · Shell · MIT · clone · pushed 2026-04-19</sub>
  <sub>`git clone https://github.com/glacierphonk/naming.git`</sub>
- **[Book Factory](https://github.com/robertguss/claude-code-toolkit)** — by Robert Guss - A comprehensive pipeline of Skills that replicates traditional publishing infrastructure for nonfiction book creation using specialized Claude skills
  <sub>★ 144 · Python · MIT · clone · pushed 2026-11-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/robertguss/claude-code-toolkit.git`</sub>
- **[oh-my-patent](https://github.com/illusionaireal/oh-my-patent)** — by illusionaireal - A plugin for turning technical ideas into patent disclosures
  <sub>★ 125 · TypeScript · MIT · npm · pushed 2026-10-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g oh-my-patent`</sub>
- **[Scientific Writing Skills](https://github.com/dvdsosa/scientific-writing-skills)** — by David Sosa-Trejo - Six Agent Skills for scientific writing based on Stanford's Writing in the Sciences course: sentence-level prose editing, IMRaD manuscript structure, the writing process, peer review and publication, grants and recommendation letters, and lay summaries and press. Ships as the sciwrite Claude Code plugin with four stdlib-only Python audit scripts
  <sub>★ 62 · Python · MIT · npx · pushed 2026-11-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add dvdsosa/scientific-writing-skills`</sub>

## Creative Media

- **[Vox director skill](https://github.com/Alisa0808/vox-director)** — by Alisa Qian - Vox Director is an open-source skill that turns a one-line topic into a finished Vox-style paper-collage explainer or ad video. It automates the full pipeline — script, collage keyframes, motion, voice-over, music, and captions — on the Atlas Cloud API plus local ffmpeg, with two human approval gates for the beat map and visual style
  <sub>★ 3.6k · Python · MIT · clone · pushed 2026-10-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Alisa0808/vox-director.git`</sub>
- **[motion-skills](https://github.com/iart-ai/motion-skills)** — by iart.ai - An open-source collection of ~50 motion-graphics, animation, and video skills across 14 installable packs — kinetic typography, data-driven charts, explainers, TikTok/Reels, web/WebGL animation, and Manim math animation — that teach an agent how a professional would build each piece. Every visual skill ships a deliver-and-verify loop (render a frame → screenshot → check) plus a small
  <sub>★ 3k · JavaScript · MIT · npx · pushed 2026-12-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add iart-ai/motion-skills`</sub>
- **[capcut-cli](https://github.com/renezander030/capcut-cli)** — by René Zander - A zero-dependency Node CLI (and Claude Code plugin/skill) that lets the agent edit CapCut / JianYing video projects programmatically — inspect timelines, build drafts, add text/audio, word-level captions and Whisper transcription, templates, and cut long-form into shorts — JSON in, JSON out, no server. Deeply mature for a media tool: 205 tests across macOS/Windows/Linux CI, a huge
  <sub>★ 1.4k · JavaScript · MIT · npm · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g capcut-cli`</sub>
- **[claude-replay](https://github.com/es617/claude-replay)** — by es617 - An outstanding, creative library that converts Claude Code session transcripts into self-contained, embeddable HTML replays - interactive playback with speed control, a local editor, collapsible tool-call and thinking blocks, redaction for private information - the output is fantastic. Also supports other providers
  <sub>★ 862 · JavaScript · MIT · npm · pushed 2026-12-11 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g claude-replay`</sub>
- **[blender-kiln](https://github.com/elithril/blender-kiln)** — by elithril - A Claude Code plugin that drives Blender over an MCP server to turn a text brief or a reference photo into an optimized, validated GLB: scripted modeling measured against the photo, textures from CC0 scans, a joint-by-joint review, Draco/WebP export
  <sub>★ 270 · Python · MIT · uv · pushed 2026-11-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx mcp-for-blender install-addon`</sub>
- **[Molecular Animation](https://github.com/AmadeusBio-ai/Molecular_Animation)** — by Yangyi Liu - A new-film skill, agent guide (AGENTS.md) and Python framework with which Claude Code drives Blender over MCP to turn a scientific brief and PDB or AlphaFold structures into a molecular animation film. The agent checks the brief's structural claims, builds the scene from a script, and writes a production record that tags every beat as experimental, simulation-derived or illustrativ
  <sub>★ 10 · Python · Apache-2.0 · clone · pushed 2026-10-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/AmadeusBio-ai/Molecular_Animation.git`</sub>

## Configuration

- **[tweakcc](https://github.com/Piebald-AI/tweakcc)** — by Piebald-AI - Command-line tool to customize your Claude Code installation: themes, thinking verbs, spinners, and input-box styling, plus deeper tweaks like custom toolsets, system-prompt edits, input pattern highlighters, and AGENTS.md support. Works against both native and npm installs
  <sub>★ 2.6k · TypeScript · MIT · npx · pushed 2026-12-04 · WSL2 · macOS · Linux</sub>
  <sub>`npx tweakcc unpack <output-js-path> [binary-path]`</sub>
- **[Rulesync](https://github.com/dyoshikawa/rulesync)** — by dyoshikawa - A Node.js CLI tool that automatically generates configs (rules, ignore files, MCP servers, commands, and subagents) for various AI coding agents. Rulesync can convert configs between Claude Code and other AI agents in both directions
  <sub>★ 1.7k · TypeScript · MIT · npm · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g rulesync`</sub>
- **[Fixing Opus 5](https://github.com/disler/fixing-smartass-opus-5)** — by disler - A single appendable system prompt that retunes Opus 5's communication channel — cutting verbal tics, heading theater, and output-token bloat — passed via --append-system-prompt-file with no build step or dependencies. Comes with a just-driven side-by-side compare loop so you can see the difference, and a set of diagrams breaking down the prompt's anatomy. Opinionated, unusually specifi
  <sub>★ 378 · Just · MIT · source · pushed 2026-08-16</sub>
  <sub>`git clone https://github.com/disler/fixing-smartass-opus-5.git`</sub>
- **[clausona](https://github.com/larcane97/clausona)** — by larcane97 - A CLI and TUI for running several Claude Code accounts on one machine. Each account gets its own config directory through a shell hook, keeping its own sign-in and history, while plugins, settings, skills, commands and agents are symlinked to one primary directory
  <sub>★ 64 · TypeScript · MIT · psh · pushed 2026-11-23 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`irm https://github.com/larcane97/clausona/releases/latest/download/install.ps1 | iex`</sub>
- **[claude-code-zsh-completion](https://github.com/1160054/claude-code-zsh-completion)** — by 1160054 - Zsh completion for the Claude Code CLI. Dynamically completes sessions, MCP servers, agents, models and plugins from the user's configuration
  <sub>★ 18 · Shell · MIT · brew · pushed 2026-11-23 · macOS</sub>
  <sub>`brew tap 1160054/claude https://github.com/1160054/claude-code-zsh-completion`</sub>

## Mods

- **[prismantis](https://github.com/NahumLitvin/prismantis)** — by Nahum Litvin - Colorful, themeable Claude Code replies: tables, code, diagrams, charts and tool rows in over a dozen themes. Enhances mod development experience
  <sub>★ 563 · TypeScript · MIT · source · pushed 2026-12-11 · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/NahumLitvin/prismantis.git`</sub>
- **[Review Inbox](https://github.com/SummerRiversound/review-inbox)** — by SummerRiversound - Claude Code mod that keeps GitHub work in a band above the prompt and a drawer: pull requests awaiting review, each summarized before it is opened, the user's own open PRs, and issues that mention or are assigned to them. Picked PRs go into the prompt as review requests carrying a review-style line learned from past review comments
  <sub>★ 10 · TypeScript · MIT · source · pushed 2026-12-09 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/SummerRiversound/review-inbox.git`</sub>

## Linting

- **[agnix](https://github.com/agent-sh/agnix)** — by agent-sh - The linter and LSP for AI coding assistants — validates CLAUDE.md, AGENTS.md, SKILL.md, hooks, and MCP config, with autofixes and IDE plugins
  <sub>★ 517 · Rust · Apache-2.0 · npm · pushed 2026-12-13 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @avifen/agnix`</sub>
- **[BlockWatch](https://github.com/mennanov/blockwatch)** — by mennanov - A language-agnostic linter (Rust) that keeps co-dependent code, docs, and config in sync, with a Claude Code plugin skill
  <sub>★ 34 · Rust · MIT · cargo · pushed 2026-12-12 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`cargo install blockwatch`</sub>
- **[agents-md-cookbook](https://github.com/Taiizor/agents-md-cookbook)** — by Taiizor - The tested, tool-agnostic AGENTS.md kit — verified templates, a CI linter, and migrators from .cursorrules/CLAUDE.md/Copilot/Windsurf/Cline/Aider
  <sub>★ 31 · TypeScript · MIT · npx · pushed 2026-08-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`bunx agents-md-migrate # or: npx agents-md-migrate`</sub>
- **[Schliff](https://github.com/Zandereins/schliff)** — by Zandereins - Deterministic quality scorer for AI agent instruction files — 8-dimension scoring with security, multi-format (SKILL.md, CLAUDE.md, .cursorrules, AGENTS.md), anti-gaming detection, zero dependencies
  <sub>★ 18 · Python · MIT · uv · pushed 2026-12-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx schliff score AGENTS.md # or any SKILL.md / CLAUDE.md / .cursorrules`</sub>
- **[Upkeep](https://github.com/wei18/Upkeep)** — by wei18 - Upkeep — an AI audit crew for your repo. Catches docs/spec/asset drift with evidence; output-only. Claude Code plugin/skill + reusable CI workflow
  <sub>★ 18 · TypeScript · MIT · npx · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add wei18/upkeep --skill upkeep-audit`</sub>
- **[Ctxlint](https://github.com/ctxlint/Ctxlint)** — by ctxlint - A CLI linter for AI agent context files that catches stale references, dead commands, and hardcoded secrets, with a modular tested rule set
  <sub>★ 13 · JavaScript · MIT · npm · pushed 2026-04-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @ctxlint/ctxlint`</sub>

## Remote Control, Notifications &amp; Voice I/O

- **[Lockpaw](https://github.com/sorkila/lockpaw)** — by Erik Nielsen - A native-Swift macOS menu-bar app (10 MB, no Electron) that covers and input-locks your screen with one hotkey while your agents keep running, then makes the locked screen glow when Claude Code pauses for permission or finishes. Polished and well-engineered — CI with 50 tests, signed/notarized builds, an honest "visual privacy tool, not a security boundary" disclosure, no analyti
  <sub>★ 199 · Swift · MIT · brew · pushed 2026-12-09 · macOS</sub>
  <sub>`brew tap sorkila/lockpaw`</sub>
- **[WhatsApp Channel Plugin](https://github.com/Rich627/whatsapp-claude-plugin)** — by Richie Liu - Connects WhatsApp as a native Claude Code channel via Baileys linked-device (no bot token or API keys), with bidirectional messaging, full media, voice transcription, remote tool approval, access control, and per-group personalities. Runs entirely locally and was the first community plugin officially reviewed and published on Anthropic's plugin marketplace
  <sub>★ 134 · TypeScript · Apache-2.0 · source · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Rich627/whatsapp-claude-plugin.git`</sub>
- **[Claudio](https://github.com/ctoth/claudio)** — by Christopher Toth - A no-frills little library that adds delightful OS-native sounds to Claude Code via simple hooks. It really sparks joy
  <sub>★ 123 · Go · go · pushed 2026-11-30 · Win · WSL2? · macOS · Linux</sub>
  <sub>`go install claudio.click/cmd/claudio@latest`</sub>
- **[Claude Threads](https://github.com/anneschuth/claude-threads)** — by Anne Schuth - Streams a locally-running Claude Code session live into a Slack or Mattermost thread so a whole team can watch, type, and approve actions together — "screen-sharing for AI pair programming, but everyone can type." Mature and well-maintained (npm-published with CI and coverage), with reaction-based tool approvals, git-worktree isolation, multi-account rotation, and per-thread sessi
  <sub>★ 48 · TypeScript · Apache-2.0 · npm · pushed 2026-12-10 · Win · WSL2 · macOS · Linux</sub>
  <sub>`npm install -g claude-threads # with npm`</sub>
- **[anotifier](https://github.com/DevinoSolutions/anotifier-for-claude-codex-cursor)** — by Amin Dhouib (Devino Solutions) - A zero-dependency, cross-platform notifier that fires a desktop toast and a free phone push (via ntfy) the moment Claude Code (or Codex/Cursor/Gemini) finishes a task or needs input, wired up by a one-command setup. The standout among notifiers is its testing rigor — CI drives the *real* agent CLIs end to end and asserts real ntfy round-trips and real OS toast d
  <sub>★ 38 · JavaScript · AGPL-3.0 · psh · pushed 2026-12-10 · Win · WSL2 · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/DevinoSolutions/anotifier-for-claude-codex-cursor/main/setup/install.ps1 | iex`</sub>
- **[Claude CLI ↔ Telegram](https://github.com/Imolatte/claude-cli-telegram)** — by Imolatte - A feature-rich Telegram bot that turns your machine into a remote Claude Code terminal driven from your phone: streaming tool progress, voice input, a git panel, Mac remote control, and 30+ commands. Its standout is the approval flow — dangerous-op Approve/Deny taps are injected straight into the real terminal prompt via tmux send-keys, so you authorize from your phone without killin
  <sub>★ 37 · JavaScript · MIT · clone · pushed 2026-09-25 · macOS</sub>
  <sub>`git clone https://github.com/Imolatte/claude-cli-telegram.git`</sub>
- **[dictate](https://github.com/vimalk78/dictate)** — by Vimal Kumar - Local, offline voice-to-text for Claude Code on Linux built on faster-whisper, with a warm daemon for instant transcription, system-wide push-to-talk, a voice-enabled editor, and per-project vocabulary hints that fix technical terms ("Claude" not "cloud"). Fully private — no cloud, no API keys, with thoughtful touches like mic-health monitoring and the ability to offload transcrip
  <sub>★ 26 · Python · MIT · clone · pushed 2026-11-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/vimalk78/dictate.git`</sub>


---

Snapshot 2026-12-13. Stars, language, licence and last-push come from the GitHub API and drift daily.

Filter the same data in the browser on the [Atlas site](https://aaa.jeremyfhall.com/catalog/). Spreadsheet edition: retired. The last copy, built 2026-10-22, stays available but is no longer updated. The website is the maintained edition. Its last workbooks: [dark](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-DARK.xlsx) · [light](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-LIGHT.xlsx).
