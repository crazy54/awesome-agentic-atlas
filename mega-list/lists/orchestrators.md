# Orchestrators

The original list this atlas grew from: tools that run several coding agents at once.

Curated by **[andyrewlee/awesome-agent-orchestrators](https://github.com/andyrewlee/awesome-agent-orchestrators)** — all credit for the selection belongs there. This page adds stars, platform evidence, an install line and a screenshot to each entry.

455 entries · 455 distinct repos · 8 sections

[← back to the mega list](../README.md)

|   |   |   |
|---|---|---|
| <a href="https://github.com/buhuipao/agent-console"><img src="https://raw.githubusercontent.com/buhuipao/agent-console/main/docs/assets/demo.gif" width="260"></a> | <a href="https://github.com/asheshgoplani/agent-deck"><img src="https://raw.githubusercontent.com/asheshgoplani/agent-deck/main/docs/images/readme/hero.gif" width="260"></a> | <a href="https://github.com/wainmann/agent-manager"><img src="https://opengraph.githubassets.com/1/wainmann/agent-manager" width="260"></a> |
| **[agent-console](https://github.com/buhuipao/agent-console)**<br>★ 43 | **[agent-deck](https://github.com/asheshgoplani/agent-deck)**<br>★ 1.4k | **[agent-manager](https://github.com/wainmann/agent-manager)**<br>★ 745 |
| <a href="https://github.com/izll/agent-session-manager"><img src="https://opengraph.githubassets.com/1/izll/agent-session-manager" width="260"></a> | <a href="https://github.com/agent-of-empires/agent-of-empires"><img src="https://opengraph.githubassets.com/1/agent-of-empires/agent-of-empires" width="260"></a> | <a href="https://github.com/madarco/agentbox"><img src="https://raw.githubusercontent.com/madarco/agentbox/main/docs/demo.gif" width="260"></a> |
| **[agent-session-manager](https://github.com/izll/agent-session-manager)**<br>★ 17 | **[agent-of-empires](https://github.com/agent-of-empires/agent-of-empires)**<br>★ 5.5k | **[agentbox](https://github.com/madarco/agentbox)**<br>★ 611 |

## Contents

- [Parallel Coding Agents — Terminal (TUI/CLI)](#parallel-coding-agents--terminal-tuicli) (39)
- [Parallel Coding Agents — Desktop &amp; Web](#parallel-coding-agents--desktop--web) (171)
- [Multi-Agent Swarms](#multi-agent-swarms) (57)
- [Autonomous Loop Runners](#autonomous-loop-runners) (16)
- [Autonomous Task Runners](#autonomous-task-runners) (34)
- [Agent Infrastructure &amp; Primitives](#agent-infrastructure--primitives) (64)
- [Personal Assistants](#personal-assistants) (58)
- [Resting](#resting) (16)

## Parallel Coding Agents — Terminal (TUI/CLI)

- **[herdr](https://github.com/herdrdev/herdr)** — Background runtime that owns your agents' terminals: sessions survive reboot and reattach from any terminal or SSH, panes are marked working/blocked/idle, and agents themselves spawn panes and prompt each other over a CLI and socket API. One Rust binary.
  <sub>★ 56.3k · Rust · Apache-2.0 · brew · pushed 2026-12-05 · WSL2 · macOS · Linux</sub>
  <sub>`brew install herdr`</sub>
- **[cmux](https://github.com/manaflow-ai/cmux)** — Ghostty-based macOS terminal with vertical tabs and per-agent notifications, built for keeping many concurrent sessions legible.
  <sub>★ 29.3k · Swift · brew · pushed 2026-12-24 · macOS</sub>
  <sub>`brew tap manaflow-ai/cmux`</sub>
- **[claude-squad](https://github.com/smtg-ai/claude-squad)** — Runs each agent as a detached background session with its own worktree, so work continues after you close the pane. Claude Code, Codex, OpenCode, Amp.
  <sub>★ 9k · Go · AGPL-3.0 · brew · pushed 2026-11-13 · Win · WSL2? · macOS · Linux</sub>
  <sub>`brew install claude-squad`</sub>
- **[tuios](https://github.com/Gaurav-Gosain/tuios)** — A terminal window manager that knows what your agents are doing. Tile panes across nine workspaces in the terminal you already use. A daemon keeps sessions running when you detach and reaches your other machines. The coding agents in your panes report what they are doing, and one Inbox holds everything they are waiting on. Agent integration for claude-code, codex, gemini-cli, opencode, amp, antigravity, copilot, crush, cursor-agent, devin, droid, grok, hermes, kilo, kimi, pi, omp, qoder, qwen.
  <sub>★ 7k · Go · MIT · go · pushed 2026-12-24 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`go install github.com/Gaurav-Gosain/tuios/cmd/tuios@latest`</sub>
- **[oh-my-hermes](https://github.com/rlaope/oh-my-hermes)** — Operating layer for Hermes Agent: a coworker with its own skill and model on each lane, working in parallel under one dag-ulw command - without patching Hermes or reporting planned work as done.
  <sub>★ 6.9k · Python · MIT · npm · pushed 2026-12-24 · macOS</sub>
  <sub>`npm install -g oh-my-hermes`</sub>
- **[agent-of-empires](https://github.com/agent-of-empires/agent-of-empires)** — Pairs a TUI with a matching web view, so the same sessions stay reachable from a phone. Claude Code, Codex, OpenCode, Gemini, Mistral Vibe.
  <sub>★ 5.5k · Rust · MIT · script · pushed 2026-12-24 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/agent-of-empires/agent-of-empires/main/scripts/install.sh | bash`</sub>
- **[dmux](https://github.com/standardagents/dmux)** — Dev agent multiplexer pairing coding agents with git worktrees over tmux.
  <sub>★ 1.8k · HTML · MIT · npm · pushed 2026-08-16 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install -g dmux`</sub>
- **[ai-devkit](https://github.com/codeaholicguy/ai-devkit)** — CLI control plane that runs agent sessions in managed tmux, sends prompts and logs to running agents from the terminal or a TUI console, and gives every agent one setup with shared local memory, verification skills, and lifecycle workflows. Claude Code, Codex, Pi, and more.
  <sub>★ 1.7k · TypeScript · Apache-2.0 · npx · pushed 2026-12-20 · WSL2 · macOS? · Linux</sub>
  <sub>`npx ai-devkit@latest setup`</sub>
- **[agent-deck](https://github.com/asheshgoplani/agent-deck)** — One TUI covering sessions across Claude Code, Codex, Gemini, and OpenCode, with live status and resume for each.
  <sub>★ 1.4k · Go · MIT · go · pushed 2026-12-23 · WSL2 · macOS · Linux</sub>
  <sub>`go install github.com/asheshgoplani/agent-deck/cmd/agent-deck@latest`</sub>
- **[agterm](https://github.com/umputun/agterm)** — Native macOS terminal with named workspaces, a live dashboard, attention states, and a scriptable control API.
  <sub>★ 843 · Swift · MIT · brew · pushed 2026-12-24 · macOS</sub>
  <sub>`brew install --cask umputun/apps/agterm`</sub>
- **[agent-manager](https://github.com/wainmann/agent-manager)** — Live-status tmux TUI with a prompt that lands in the pane without attaching, and in-terminal diff review that sends line comments back to the agent. Claude Code, Codex, OpenCode, Grok, Gemini CLI, Pi, Hermes.
  <sub>★ 745 · Go · Apache-2.0 · scoop · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`scoop bucket add yoanwai https://github.com/YoanWai/scoop-bucket scoop install yoanwai/agent-manager`</sub>
- **[Prowl](https://github.com/onevcat/Prowl)** — Native macOS command center for running coding agents in parallel, with vertical tabs, a live canvas view of every running session, and a command palette. Claude Code, Codex, and more.
  <sub>★ 710 · Swift · brew · pushed 2026-12-24 · macOS</sub>
  <sub>`brew install --cask onevcat/tap/prowl`</sub>
- **[Termio](https://github.com/termio-sh/termio)** — Terminal-first agentic development environment where agents' own hooks report working, idle, or needs-you per session; a daemon keeps sessions alive across laptop closes, and remote sessions run on any SSH VPS. Claude Code, Codex, OpenCode, Pi, Amp, Cursor, Copilot. MIT.
  <sub>★ 709 · Swift · MIT · npx · pushed 2026-12-23 · WSL2 · macOS? · Linux</sub>
  <sub>`npx skills add termio-sh/termio --skill termio`</sub>
- **[agentbox](https://github.com/madarco/agentbox)** — Runs Claude Code, Codex or any agent in parallel, in isolated boxes that work as you, with your skills, memories and subscription. On your Mac or in the cloud.
  <sub>★ 611 · TypeScript · MIT · clone · pushed 2026-12-18 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/madarco/agentbox`</sub>
- **[amux (mixpeek)](https://github.com/mixpeek/amux)** — Web dashboard plus iPhone, iPad, and Mac apps for running many agents in parallel in tmux, with a shared task board, agent-to-agent messages, and schedules. Claude Code, Codex, Gemini CLI.
  <sub>★ 598 · Rust · script · pushed 2026-12-24 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://amux.io/install.sh | bash`</sub>
- **[tmux-ide](https://github.com/wavyrai/tmux-ide)** — Turns any project into a tmux IDE from a checked-in `ide.yml`, including preset agent-team layouts.
  <sub>★ 587 · TypeScript · MIT · npm · pushed 2026-12-23 · WSL2 · macOS · Linux</sub>
  <sub>`npm install -g tmux-ide`</sub>
- **[termany](https://github.com/thinkany-ai/termany)** — Terminal that keeps many agent sessions in one window, tagging each pane working/done/needs-attention from the running job rather than the shell prompt, with diffs, worktrees, port handling, remote hosts, and token cost in the same place. Claude, Codex, Gemini, Grok Build, OpenClaw, Hermes, OpenCode, Cursor, Kimi, OMP.
  <sub>★ 530 · TypeScript · source · pushed 2026-11-27 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/thinkany-ai/termany.git`</sub>
- **[ReevesAgents](https://github.com/EschatiaLabs/reevesagents)** — TUI, Web UI, and CLI that run coding CLIs side by side in tmux windows, plus an opt-in MCP server so one agent can spawn, read, steer, and stop the others. Claude Code, Codex, OpenCode, Hermes, Kimi, DeepSeek, Qwen, Pi, Aider, and more.
  <sub>★ 414 · TypeScript · Apache-2.0 · npm · pushed 2026-12-23 · WSL2 · macOS? · Linux</sub>
  <sub>`pnpm add -g reevesagents`</sub>
- **[Calyx](https://github.com/yuuichieguchi/Calyx)** — Native macOS terminal built on libghostty with an approval inbox for permission prompts, a working/blocked/idle sidebar, and in-terminal diff review.
  <sub>★ 377 · Swift · MIT · brew · pushed 2026-12-24 · macOS</sub>
  <sub>`brew install --cask calyx`</sub>
- **[Rove](https://github.com/Sma1lboy/rove)** — TUI orchestrator that gives each task its own git worktree and branch, with sessions that survive detach or dropped SSH, a Kanban board whose cards launch sessions and get moved by agents, and a `rove api` for agents to dispatch tasks that report back. Claude Code, Codex, Copilot, Kimi, Pi, Gemini CLI, OpenCode, Cursor Agent, and any CLI you register.
  <sub>★ 204 · TypeScript · MIT · npm · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`npm install -g @sma1lboy/rove # offers to install Bun on first launch`</sub>
- **[amux](https://github.com/andyrewlee/amux)** — Minimal TUI for spawning parallel coding agents in git worktrees.
  <sub>★ 171 · Go · MIT · go · pushed 2026-12-24 · WSL2 · macOS · Linux</sub>
  <sub>`go install github.com/andyrewlee/amux/cmd/amux@latest`</sub>
- **[openkanban](https://github.com/TechDufus/openkanban)** — Kanban board for orchestrating coding agents, rendered entirely in the terminal.
  <sub>★ 161 · Go · AGPL-3.0 · go · pushed 2026-06-12 · Win · WSL2? · macOS · Linux</sub>
  <sub>`go install github.com/techdufus/openkanban@latest`</sub>
- **[thurbox](https://github.com/Thurbeen/thurbox)** — TUI orchestrator with remote SSH sessions, inter-session messaging, and a native code-review view. Works with any CLI agent you define.
  <sub>★ 123 · Rust · MIT · psh · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/Thurbeen/thurbox/main/scripts/install.ps1 | iex`</sub>
- **[Mercury CLI](https://github.com/Whq02/MercuryCLI)** — Terminal coding agent that runs parallel sessions and delegates to crewmates in isolated Git worktrees with file leases, using 80+ model providers or local models.
  <sub>★ 94 · Apache-2.0 · psh · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://mercury-cli.ai/install.ps1 | iex # Windows (x64 and arm64), in PowerShell 7 or Windows PowerShell 5.1`</sub>
- **[summon](https://github.com/juan294/summon)** — Opens a project's agent workspace with one command from a checked-in `.summon` file, as native Ghostty splits or a Rex session with one block per pane, and switches back to it when it is already running. Any CLI agent, such as Claude Code or Codex.
  <sub>★ 70 · TypeScript · MIT · npm · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g summon-ws`</sub>
- **[YYLO](https://github.com/yylo-dev/yylo)** — Command-line orchestrator for coding agents with typed task, validation, merge, and release-readiness boundaries: each task runs in a dedicated branch and worktree, and a risk-based merge queue reviews the result with receipt-backed changes. Pi and Codex subagents.
  <sub>★ 69 · TypeScript · MIT · npm · pushed 2026-12-18 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install --global '@yylo/cli@latest'`</sub>
- **[agent-console](https://github.com/buhuipao/agent-console)** — Rust TUI that finds Codex and Claude Code sessions from the providers' own transcripts, including ones started elsewhere, and resumes their native UI rather than replacing it. No tmux or worktrees.
  <sub>★ 43 · Rust · Apache-2.0 · cargo · pushed 2026-12-03 · Win · WSL2? · macOS · Linux</sub>
  <sub>`cargo install agent-console`</sub>
- **[Quil](https://github.com/artyomsv/quil)** — Terminal multiplexer whose daemon restores projects, tabs, panes, and agent conversations after a reboot, shows which agents are working or need you, reaches remote hosts over SSH, and has an MCP server so agents can open panes and delegate tasks to each other. Claude Code, Codex, OpenCode. Linux, macOS, Windows.
  <sub>★ 35 · Go · Apache-2.0 · go · pushed 2026-12-22 · WSL2 · macOS · Linux</sub>
  <sub>`go install github.com/artyomsv/quil/cmd/quil@latest`</sub>
- **[Vigil](https://github.com/butterlatte-zhang/vigil)** — Native macOS terminal where a manager agent runs the tree — spawning workers and sub-managers, detail flowing down, summaries rolling up — while every node stays the CLI's own TUI you can take over. Claude Code, Codex, OpenCode.
  <sub>★ 26 · Swift · GPL-3.0 · clone · pushed 2026-11-23 · macOS</sub>
  <sub>`git clone https://github.com/butterlatte-zhang/vigil.git`</sub>
- **[repomon](https://github.com/AliHamzaAzam/repomon)** — Rust TUI that supervises a fleet across many repositories at once, in durable tmux sessions you can approve from your phone.
  <sub>★ 25 · Rust · Apache-2.0 · psh · pushed 2026-12-11 · Win · WSL2 · macOS · Linux</sub>
  <sub>`irm https://github.com/AliHamzaAzam/repomon/releases/latest/download/install.ps1 | iex`</sub>
- **[herduck](https://github.com/wenhanweime/herduck)** — Terminal app derived from Herdr: keeps its agent panes and adds a Work view that groups the Claude Code, Codex, OpenCode, and Pi sessions behind one piece of work with its goal, blocker, and next step. Early alpha.
  <sub>★ 18 · Rust · npm · pushed 2026-11-10 · WSL2 · macOS · Linux</sub>
  <sub>`npm install -g herduck@alpha`</sub>
- **[agent-session-manager](https://github.com/izll/agent-session-manager)** — Live tmux TUI with session groups, resume and fork, diff review, and mobile push when an agent needs an answer. Claude Code, Codex, Gemini, Aider, Amazon Q, OpenCode.
  <sub>★ 17 · Go · MIT · script · pushed 2026-09-25 · Win · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/izll/agent-session-manager/main/install.sh | bash`</sub>
- **[pappardelle](https://github.com/chardigio/pappardelle)** — TUI that turns a description into a Linear, Jira, or beads issue, a git worktree, a PR, and a Claude Code session beside a companion pane, wired together in a 3-pane tmux layout.
  <sub>★ 17 · TypeScript · MIT · script · pushed 2026-12-23 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/chardigio/pappardelle/main/install.sh | bash`</sub>
- **[Cyclops](https://github.com/cyclops-team/cyclops)** — Coordinates coding agents running in tmux through a durable mailbox with guarded terminal notifications, FIFO delivery per recipient, and fail-closed human-composer protection, with an optional workspace UI for overseeing the team. Codex CLI, Claude Code, Antigravity, Cursor Agent.
  <sub>★ 14 · Rust · MIT · script · pushed 2026-09-08 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://www.usecyclops.dev/install.sh | sh`</sub>
- **[Dormouse](https://github.com/diffplug/dormouse)** — Tiling terminal and browser multiplexer that alerts you when an agent needs you, with an add-to-homescreen phone app. WYSIWYG Markdown and other rich editors are part of a tool system that overlays a browser on the terminal serving it, so every tool can be vibecoded while in use. Works with any CLI agent. macOS, Windows, Linux, VS Code. FSL-1.1-MIT.
  <sub>★ 11 · TypeScript · source · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/diffplug/dormouse.git`</sub>
- **[pando](https://github.com/xseman/pando)** — Go daemon and TUI that give each session its own Git worktree, mark it running, blocked, or idle, keep agents alive when the TUI closes and resume their conversations after a restart, with diff review and commit in the TUI and a CLI that blocks on a status or screen match. Claude Code, Codex, Gemini CLI, OpenCode, or any CLI.
  <sub>★ 11 · Go · Apache-2.0 · script · pushed 2026-12-23 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/xseman/pando/master/install.sh | sh`</sub>
- **[pohunek](https://github.com/zajca/pohunek)** — Per-machine Rust daemon that keeps agent sessions alive across disconnects, each in its own git worktree, marks them working, blocked, or idle, and has a JSON CLI so agents can drive other sessions, across machines over NetBird or Tailscale. Codex, Claude Code, and Hermes Agent.
  <sub>★ 11 · Rust · MIT · brew · pushed 2026-12-24 · WSL2? · macOS · Linux</sub>
  <sub>`brew install zajca/pohunek/pohunek`</sub>
- **[Craig](https://github.com/hallsamuel90/craig)** — Keyboard-driven TUI for running Claude Code, Codex, and Cursor in isolated Git worktrees, with diffs, pull requests, and checks.
  <sub>★ 8 · TypeScript · MIT · npm · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g craig-cli`</sub>
- **[taskpods](https://github.com/yanairon/taskpods)** — Lightweight, agent-agnostic CLI that runs parallel coding-agent tasks in isolated Git worktrees and branches, with list, PR, cleanup, and abort lifecycle commands.
  <sub>★ 5 · Python · MIT · pip · pushed 2026-10-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install taskpods`</sub>

## Parallel Coding Agents — Desktop &amp; Web

- **[Orca](https://github.com/stablyai/orca)** — Agentic development environment for running a fleet on your own subscription, available on desktop and mobile.
  <sub>★ 209.6k · TypeScript · MIT · brew · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`brew install --cask stablyai/orca/orca`</sub>
- **[OpenDesign](https://github.com/nexu-io/open-design)** — Collaborative AI design agent workspace: start from a brief, have your coding agent or OpenDesign Cloud build a prototype that follows your design system, share it for team feedback, and let the agent refine it in the same project. Local-first.
  <sub>★ 113.4k · TypeScript · Apache-2.0 · script · pushed 2026-12-24 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://open-design.ai/install.sh | sh -s <agent>`</sub>
- **[t3code](https://github.com/pingdotgg/t3code)** — Harness control surface available as web, mobile, and desktop app. Claude Code, Codex, Cursor, Grok Build, OpenCode.
  <sub>★ 110.3k · TypeScript · MIT · winget · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`winget install T3Tools.T3Code`</sub>
- **[Freefall](https://github.com/walidboulanouar/freefall)** — Voice + screen agent for macOS that works with any model: talk, it clicks — it sees your screen and drives real apps for you.
  <sub>★ 42.2k · Python · MIT · script · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://walidboulanouar.github.io/freefall/install.sh | sh`</sub>
- **[AionUi](https://github.com/iOfficeAI/AionUi)** — Desktop app that runs several agent CLIs side by side in one window, each in its own session, with MCP and ACP support, file preview, scheduled tasks, and a WebUI for reaching the same sessions from another device. Linux, macOS, Windows. Claude Code, Codex, Gemini CLI, Qwen Code, OpenCode.
  <sub>★ 35k · TypeScript · Apache-2.0 · brew · pushed 2026-11-05 · Win · WSL2? · macOS · Linux</sub>
  <sub>`brew install aionui`</sub>
- **[Paseo](https://github.com/getpaseo/paseo)** — Self-hosted daemon running agents in parallel on your own machines, driven from desktop, iOS/Android, web, or CLI, with voice control, diff review, and no telemetry or forced log-ins. Claude Code, Codex, Copilot, OpenCode, Pi.
  <sub>★ 28.8k · TypeScript · npm · pushed 2026-12-24 · Win? · WSL2? · macOS · Linux? · Docker</sub>
  <sub>`npm install -g @getpaseo/cli`</sub>
- **[Happy](https://github.com/slopus/happy)** — Desktop app and CLI running agent sessions side by side on your own machine or server, with an end-to-end encrypted iOS/Android app for the same sessions. Claude Code, Codex, and Grok in the desktop app; Claude Code, Codex, and any ACP agent from the CLI.
  <sub>★ 25.2k · Swift · MIT · npm · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g happy`</sub>
- **[Plannotator](https://github.com/backnotprop/plannotator)** — Annotate plans, specs, and interactive artifacts, review diffs and PRs, and send all of it back to your agents as feedback. Works with Amp, Claude Code, Codex, Copilot CLI, Droid, Gemini CLI, Kiro, and OpenCode.
  <sub>★ 17.8k · TypeScript · Apache-2.0 · psh · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`irm https://plannotator.ai/install.ps1 | iex`</sub>
- **[Paradev](https://github.com/ParadevAI/Paradev)** — Code editor built around running many agents on your machine at once.
  <sub>★ 17.7k · TypeScript · MIT · brew · pushed 2026-12-24 · WSL2 · macOS · Linux</sub>
  <sub>`brew install paradevai/tap/paradev`</sub>
- **[qm](https://github.com/yc-software/qm)** — Multiplayer harness where each teammate gets an isolated workspace to run agents independently, driven from Slack or the web.
  <sub>★ 16.7k · TypeScript · MIT · source · pushed 2026-12-24 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/yc-software/qm.git`</sub>
- **[Orchestrator.inc](https://github.com/OrchestratorInc/agent-orchestrator)** — Desktop workspace that runs and supervises teams of coding agents from planning to merge: project-aware orchestration splits work into workers with isolated workspaces, tracked on a live Kanban with PRs, CI, and review, plus iPhone and Android apps. Claude Code, Codex, and 30+ harnesses.
  <sub>★ 16.2k · TypeScript · Apache-2.0 · winget · pushed 2026-12-24 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`winget install --id OrchestratorInc.AgentOrchestrator -e`</sub>
- **[Aperant](https://github.com/AndyMik90/Aperant)** — Runs up to 12 agent terminals with a self-validating QA loop and automatic conflict resolution when merging back to main.
  <sub>★ 14.6k · TypeScript · AGPL-3.0 · source · pushed 2026-06-14 · macOS</sub>
  <sub>`git clone https://github.com/AndyMik90/Aperant.git`</sub>
- **[OpenChamber](https://github.com/openchamber/openchamber)** — Open-source workspace for running, supervising, and reviewing AI coding work across desktop, browser, editor, and mobile, with parallel model runs and per-run worktrees.
  <sub>★ 14k · TypeScript · MIT · winget · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`winget install OpenChamber.OpenChamber # Windows`</sub>
- **[humanlayer](https://github.com/humanlayer/humanlayer)** — Human-in-the-loop control for coding agents on hard problems; the repo notes its code is now largely deprecated in favor of a rebuild.
  <sub>★ 13.1k · TypeScript · Apache-2.0 · source · pushed 2026-12-20 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/humanlayer/humanlayer.git`</sub>
- **[Opensky](https://github.com/saadkamal/opensky)** — Free AI desktop agent for macOS, Windows, and Linux: control your desktop by voice or text — open apps, click, scroll, and type across windows — with Codex, Gemini Live, or fully offline via Ollama and Whisper.
  <sub>★ 8k · JavaScript · MIT · clone · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/saadkamal/opensky.git`</sub>
- **[bb](https://github.com/get-bb/bb)** — Self-controlling agentic IDE that orchestrates multiple coding agents in live threads you can follow, steer, or hand off, driven from a desktop app, web app, CLI, or HTTP API.
  <sub>★ 7k · TypeScript · MIT · npx · pushed 2026-12-24 · Win? · WSL2 · macOS · Linux?</sub>
  <sub>`npx bb-app@latest`</sub>
- **[Emdash](https://github.com/generalaction/emdash)** — Agentic development environment running parallel agents against any model provider.
  <sub>★ 6.4k · TypeScript · Apache-2.0 · brew · pushed 2026-12-24 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`brew install --cask emdash`</sub>
- **[MonoCode](https://github.com/hardbeat920/monocode)** — Tauri desktop UI where tabs are agent sessions, running Claude Code, Codex, Cursor, Grok Build, OpenCode, Pi, omp, and fx on your existing subscriptions. macOS, Linux, and Windows.
  <sub>★ 4.5k · Rust · MIT · source · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/hardbeat920/monocode.git`</sub>
- **[herdr-app](https://github.com/herdrdev/herdr-app)** — Desktop app for terminals and coding agents: keeps work in spaces, shows which agents need you, and leaves terminals running when you close the window.
  <sub>★ 4.3k · Rust · Apache-2.0 · psh · pushed 2026-12-21 · macOS</sub>
  <sub>`irm https://releases.herdr.dev/app/install.ps1 | iex`</sub>
- **[Zeron](https://github.com/zeronsh/zeron)** — Cross-device control plane for coding agents, syncing sessions across machines and keeping agents running on an always-on daemon. Claude Code, Codex, Cursor, Grok, Hermes, Pi.
  <sub>★ 4k · Rust · MIT · script · pushed 2026-12-23 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://zeron.sh/install.sh | sh`</sub>
- **[Maestro](https://github.com/RunMaestro/Maestro)** — Cross-platform desktop command center for orchestrating a fleet of AI agents and projects; spec-driven Auto Run executes each task in a fresh session, built for long unattended runs. AGPL.
  <sub>★ 3.7k · TypeScript · AGPL-3.0 · clone · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/RunMaestro/Maestro.git`</sub>
- **[Athas](https://github.com/athasdev/athas)** — Lightweight cross-platform code editor in Rust with coding agents built in: run Claude Code, Codex, Gemini CLI, Copilot, and OpenCode through ACP in one GPU-drawn workspace with Git, terminal, and PR review on the side.
  <sub>★ 3.4k · Rust · AGPL-3.0 · brew · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`brew install --cask athas`</sub>
- **[automaker](https://github.com/AutoMaker-Org/automaker)** — Describe features on a Kanban board and agents implement them in isolated worktrees, running tests and committing as they go.
  <sub>★ 3.2k · TypeScript · clone · pushed 2026-05-22 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/AutoMaker-Org/automaker.git`</sub>
- **[collaborator](https://github.com/collabs-inc/collab-public)** — Arranges terminals, editors, and files as tiles on an infinite pan-and-zoom canvas instead of tabs.
  <sub>★ 3.1k · TypeScript · script · pushed 2026-12-12 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/collaborator-ai/collab-public/main/install.sh | bash`</sub>
- **[Cloudroom](https://github.com/davidondrej/cloudroom)** — Desktop app for AI coding agents on your Mac or in the cloud: each thread gets its own sandbox and Git branch, running threads teleport between local and cloud, and the core is self-hostable.
  <sub>★ 2.9k · TypeScript · Apache-2.0 · source · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux</sub>
  <sub>`git clone https://github.com/davidondrej/cloudroom.git`</sub>
- **[Happier](https://github.com/happier-dev/happier)** — Open-source, end-to-end encrypted, cross-device app to orchestrate Claude Code, Codex and other coding agents on your own machines from desktop, phone and web.
  <sub>★ 2.9k · TypeScript · MIT · npm · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @happier-dev/cli`</sub>
- **[CodeNomad](https://github.com/NeuralNomadsAI/CodeNomad)** — Open-source native Rust and Rune client for OpenCode V2 across Windows, macOS, Linux, Web, Android, and iOS: run parallel sessions across multiple projects and Git worktrees, schedule recurring autonomous Missions, inspect files, diffs, and built-in web previews, and connect from a phone over encrypted Remote Control without open ports or a VPN. MIT.
  <sub>★ 2.7k · Rust · MIT · psh · pushed 2026-12-24 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`irm https://raw.githubusercontent.com/NeuralNomadsAI/CodeNomad/main/scripts/install-server.ps1 | iex`</sub>
- **[Sheprd](https://github.com/sheprd-labs/sheprd)** — Native Rust/GPUI desktop client for Herdr on macOS, Linux, and Windows: organize repositories, worktrees, tabs and splits, chat with agents, review their changes, and track pull requests and usage.
  <sub>★ 2.5k · Rust · Apache-2.0 · brew · pushed 2026-12-24 · WSL2 · macOS · Linux</sub>
  <sub>`brew install sheprd-labs/tap/sheprd`</sub>
- **[synara](https://github.com/Emanuele-web04/synara)** — GUI desktop workspace for running and managing agents across local projects.
  <sub>★ 2.5k · TypeScript · MIT · clone · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/Emanuele-web04/synara.git`</sub>
- **[supacode](https://github.com/supabitapp/supacode)** — Native macOS command center for worktree-per-agent development.
  <sub>★ 2.4k · Swift · source · pushed 2026-12-24 · macOS</sub>
  <sub>`git clone https://github.com/supabitapp/supacode.git`</sub>
- **[Cate](https://github.com/0-AI-UG/cate)** — Open-source canvas IDE for agentic coding: editor, terminal, and browser panels in one infinite zoomable spatial workspace. MIT.
  <sub>★ 2.3k · TypeScript · MIT · brew · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`brew install --cask cate`</sub>
- **[nimbalyst](https://github.com/nimbalyst/nimbalyst)** — Visual workspace pairing parallel worktree sessions with kanban and direct visual editing. Claude Code, Codex, OpenCode.
  <sub>★ 2.2k · TypeScript · MIT · source · pushed 2026-12-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/nimbalyst/nimbalyst.git`</sub>
- **[OpenComputer](https://github.com/diggerhq/opencomputer)** — Open-source, faster Devin alternative: a coding agent your team works with in Slack, running on its own computers in your cloud or theirs.
  <sub>★ 2.1k · TypeScript · Apache-2.0 · source · pushed 2026-12-24 · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/diggerhq/opencomputer.git`</sub>
- **[xum](https://github.com/coder/xum)** — Desktop app for isolated, parallel agentic development.
  <sub>★ 2.1k · TypeScript · AGPL-3.0 · source · pushed 2026-12-24 · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/coder/xum.git`</sub>
- **[Ghostex](https://github.com/maddada/Ghostex)** — Native macOS workspace (Rust/GPUI) running CLI agents side by side in low-RAM Ghostty terminals, with embedded browser and editor panes, a Kanban board, and iOS/Android session access. Claude Code, Codex, OpenCode.
  <sub>★ 1.9k · Rust · MIT · winget · pushed 2026-12-24 · Win · WSL2 · macOS · Linux?</sub>
  <sub>`winget install --id maddada.Ghostex --exact`</sub>
- **[Traycer](https://github.com/traycerai/traycer)** — Bring-your-own-agent workspace running many sessions in parallel with context shared across models and providers, plus agent-to-agent messaging, shareable boards, and cross-device sync.
  <sub>★ 1.9k · TypeScript · MIT · source · pushed 2026-12-24 · macOS · Linux</sub>
  <sub>`git clone https://github.com/traycerai/traycer.git`</sub>
- **[PandaCode](https://github.com/aicodeking/pandacode)** — Calm desktop workspace for coding agents, built with Tauri 2 on your OS webview; free, no account, no telemetry. MIT-based license requiring public forks to link back.
  <sub>★ 1.7k · Rust · npx · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx pandacode`</sub>
- **[Waku](https://github.com/egoist/waku)** — Native macOS desktop app for working with local coding agents, keeping projects, sessions, and transcripts on your machine. Supports Amp, Claude Code, Codex CLI, Cursor CLI, Grok Build, OpenCode, and Pi.
  <sub>★ 1.6k · Rust · GPL-3.0 · script · pushed 2026-12-04 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://waku.sh/install.sh | sh`</sub>
- **[Harness by Autonomous](https://github.com/autonomous-ai/openharness)** — Open-source desktop and mobile command center for supervising Claude Code, Codex, OpenCode, and other coding agents across machines.
  <sub>★ 1.6k · TypeScript · MIT · script · pushed 2026-12-24 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://harness.autonomous.ai/cli/install.sh | bash`</sub>
- **[jean](https://github.com/coollabsio/jean)** — Desktop and web app for orchestrating agents across multiple projects and their git worktrees. Claude, Codex, OpenCode.
  <sub>★ 1.5k · TypeScript · Apache-2.0 · brew · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`brew tap coollabsio/jean`</sub>
- **[Antumi](https://github.com/flyhero/antumi)** — Multi-agent workbench for Claude Code, Codex, Cursor and more: see your quota, keep working when it runs out, run tasks in parallel, and let agents delegate. Apache.
  <sub>★ 1.4k · TypeScript · AGPL-3.0 · clone · pushed 2026-12-24 · Win · WSL2 · macOS · Linux?</sub>
  <sub>`git clone https://github.com/flyhero/antumi.git`</sub>
- **[kandev](https://github.com/kdlbs/kandev)** — Kanban workbench whose multi-step workflows assign a different agent per step behind human gates, running locally, in Docker, over SSH, or in cloud executors.
  <sub>★ 1.3k · Go · AGPL-3.0 · scoop · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`scoop bucket add kandev https://github.com/kdlbs/scoop-kandev scoop install kandev`</sub>
- **[Alethe](https://github.com/Kc1t/alethe-agents)** — Local-first desktop workspace where agents and shells run as real PTYs in split panes and custom grids across projects, surviving pane close and app restart. Suspend idle groups to reclaim memory and resume with scrollback intact. Claude Code, Codex, OpenCode.
  <sub>★ 1.3k · TypeScript · AGPL-3.0 · npx · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`npx skills add Kc1t/alethe-orchestrate-skill`</sub>
- **[Cezar](https://github.com/open-mercato/cezar)** — Open-source orchestrator and ADE for running Claude Code, Codex, OpenCode, Pi, and other coding agents in parallel — locally or 24/7 on your own server.
  <sub>★ 1.3k · TypeScript · MIT · npm · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g @open-mercato/cezar`</sub>
- **[parallel-code](https://github.com/johannesjo/parallel-code)** — Desktop app running Claude Code, Codex, and Gemini CLI side by side in isolated worktrees, with a built-in diff viewer and one-click merge.
  <sub>★ 1.1k · TypeScript · MIT · brew · pushed 2026-12-24 · WSL2 · macOS · Linux</sub>
  <sub>`brew install --cask parallel-code`</sub>
- **[Nuphos](https://github.com/nuphos/nuphos)** — Desktop and web workspace where a team runs Claude Code and Codex via ACP adapters across people and machines, with sessions that outlive any single laptop.
  <sub>★ 1.1k · TypeScript · source · pushed 2026-12-24 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/nuphos/nuphos.git`</sub>
- **[Berd](https://github.com/block/berd)** — Block's open-source desktop app for working with AI agents: project chats with per-folder worktree behavior over the Goose backend, with agents, skills, connections, and agent sharing in one place.
  <sub>★ 1.1k · TypeScript · Apache-2.0 · source · pushed 2026-12-09 · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/block/berd.git`</sub>
- **[takopi](https://github.com/banteg/takopi)** — Telegram bridge that puts Codex, Claude Code, OpenCode, and Pi sessions in a chat thread.
  <sub>★ 1.1k · Python · MIT · uv · pushed 2026-05-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install -U takopi`</sub>
- **[Facade Code](https://github.com/y5ez3g/facadecode)** — Agent panel for VS Code and its forks that runs CLI agents in their own terminals, on a Rust framework that lets agents start other agents, message them, and read their screens, across machines linked over SSH. Claude Code, Codex, GitHub Copilot CLI, OpenCode, Antigravity CLI, Kiro CLI, Qoder CLI, Grok Build, Devin CLI, Muse Code, Pi, Oh My Pi. MIT.
  <sub>★ 979 · Rust · MIT · source · pushed 2026-12-19 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/y5ez3g/facadecode.git`</sub>
- **[IM.codes](https://github.com/im4codes/imcodes)** — Mobile and web control layer built for away-from-desk continuation, with terminal access, git views, localhost preview, and scheduled tasks. Claude Code, Codex, Gemini CLI.
  <sub>★ 899 · TypeScript · psh · pushed 2026-12-24 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`irm https://im.codes/install.ps1 | iex`</sub>
- **[ai-maestro](https://github.com/23blocks-OS/ai-maestro)** — Dashboard spanning multiple machines, adding memory search, code-graph queries, and agent-to-agent messaging. Claude, Aider, Cursor.
  <sub>★ 877 · TypeScript · MIT · psh · pushed 2026-12-24 · Win · WSL2 · macOS? · Linux?</sub>
  <sub>`irm https://raw.githubusercontent.com/23blocks-OS/ai-maestro/main/install.ps1 | iex`</sub>
- **[Codeman](https://github.com/Ark0N/Codeman)** — Self-hosted web dashboard that runs coding agent CLIs in persistent tmux sessions and streams the real terminals to any browser or phone: a tile grid for watching sessions side by side, alerts when an agent needs input, automatic resume after a usage limit resets, and a skill and MCP server that let one agent start and steer others. Also ships a native macOS app. Claude Code, Codex, OpenCode, Gemini CLI, Antigravity, GitHub Copilot CLI, Pi, Grok and more.
  <sub>★ 871 · TypeScript · MIT · npm · pushed 2026-12-14 · macOS</sub>
  <sub>`npm i -g aicodeman`</sub>
- **[Runner](https://github.com/yicheng47/runner)** — Native macOS and Windows app running CLI agents side by side in split panes, each keeping its own TUI in a real terminal, and putting them on one mission as a crew with a lead. Claude Code, Codex, Copilot CLI, pi.
  <sub>★ 661 · Rust · MIT · source · pushed 2026-12-24 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`git clone https://github.com/yicheng47/runner.git`</sub>
- **[diri](https://github.com/cristicretu/diri)** — Native macOS app running Claude Code, Codex, Cursor, Gemini, and shells in parallel across git worktrees or remote hosts, with live status, session persistence across restarts, a menu-bar rollup, and an MCP server for agents to spawn others.
  <sub>★ 643 · Odin · AGPL-3.0 · brew · pushed 2026-12-24 · macOS</sub>
  <sub>`brew install --cask diri`</sub>
- **[Vicoa](https://github.com/vicoa-ai/vicoa)** — Agentic IDE and AI orchestrator for running a team of coding agents from desktop, web, or mobile, with real-time sync, parallel git worktrees, and push notifications. Claude Code, Codex, OpenCode, Gemini, Cursor, GitHub Copilot, Kimi, Hermes.
  <sub>★ 568 · Python · AGPL-3.0 · npm · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npm i -g @vicoa/cli # Node.js 18+`</sub>
- **[omg.dev](https://github.com/BennyKok/omg.dev)** — Open-source parallel-agent harness: run coding agents on your own computer or a hosted one, controlled from a single web UI with a mobile client. Claude Code, Codex, Grok, Cursor, OpenCode, Copilot, Pi.
  <sub>★ 563 · TypeScript · MIT · bun · pushed 2026-12-22 · WSL2 · macOS? · Linux</sub>
  <sub>`bun install --global @omg-dev/cli`</sub>
- **[Trina AX](https://github.com/trina-app/trina-ax)** — Self-hosted team web workspace that runs Claude Code and Codex for everyone on a company server, with shared files and skills and every file the AI opens checked against the folder permissions of the person asking. Claude Code, Codex.
  <sub>★ 527 · TypeScript · AGPL-3.0 · clone · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/trina-app/trina-ax.git`</sub>
- **[Intent](https://github.com/intent-hq/intent)** — Desktop app for coordinating coding agents at scale: workspaces, notes, tasks, git, and terminals in one place, backed by a Rust daemon, with an iOS companion.
  <sub>★ 523 · Python · Apache-2.0 · source · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/intent-hq/intent.git`</sub>
- **[OpenAgents](https://github.com/OpenAgentsInc/openagents)** — Open coding agents and apps across desktop, web, iOS, Android, and CLI - own, inspect, self-host, and extend them, built on the Coax runtime and an Apache-2.0 Effect workspace.
  <sub>★ 516 · TypeScript · source · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/OpenAgentsInc/openagents.git`</sub>
- **[Agentbox](https://github.com/savannahfeder/agentbox)** — Desktop app that runs each task in its own git worktree and brings it back as a row in an inbox or on a board, so you only hear from agents that finished or need you. Claude Code, Codex, OpenCode.
  <sub>★ 502 · TypeScript · GPL-3.0 · npx · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx agentbox-app`</sub>
- **[wmux](https://github.com/openwong2kim/wmux)** — Terminal workspace app for macOS and Windows that runs the real agent CLIs in parallel, with git worktree fan-out, agent-to-agent messaging, a fleet board, and a phone companion. Supports Claude Code, Codex, Gemini CLI, and OpenCode.
  <sub>★ 487 · TypeScript · MIT · winget · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`winget install openwong2kim.wmux # or: choco install wmux`</sub>
- **[Open Session](https://github.com/tellahq/opensession)** — Self-hosted server driving coding sessions in git worktrees on your own box or in isolated sandboxes, with a web UI, Slack/Linear/Plain/GitHub intake, diff and PR review, and multiple Codex and Claude subscriptions.
  <sub>★ 431 · TypeScript · MIT · script · pushed 2026-12-24 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/tellahq/opensession/main/install.sh | bash`</sub>
- **[UpComputer](https://github.com/krl-gr/upcomputer)** — Desktop, web, and PWA app for task-based self-orchestration: task tags and statuses trigger agents that run on a schedule or from a webhook, in parallel or as a queue. Claude Code, Codex, Grok, OpenCode, Cursor, and more.
  <sub>★ 419 · TypeScript · MIT · source · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/krl-gr/upcomputer.git`</sub>
- **[Dreamshift](https://github.com/dreamshiftdev/dreamshift)** — Self-hosted inbox that runs each task as a background agent session on your server or Mac; an orchestrator answers routine stops and sends only real decisions to you as cards in the web, desktop (macOS, Windows, Linux), iPhone and Android apps, with scheduled workflows and long-running bots. Claude Code, Codex, Antigravity, OpenRouter, Ollama, LM Studio. MIT.
  <sub>★ 413 · TypeScript · MIT · script · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://dreamshift.dev/install.sh | sudo bash`</sub>
- **[Kander](https://github.com/dualface/kander)** — Kanban board for coordinating multiple AI coding agents, with isolated git worktrees and independent reviewer agents. MIT.
  <sub>★ 364 · Go · MIT · brew · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`brew install dualface/tap/kander`</sub>
- **[dorothy](https://github.com/Charlie85270/Dorothy)** — Desktop app combining agent orchestration with automations, Kanban management, and MCP servers.
  <sub>★ 360 · TypeScript · MIT · clone · pushed 2026-10-23 · WSL2? · macOS · Linux?</sub>
  <sub>`git clone https://github.com/Charlie85270/Dorothy.git`</sub>
- **[Termic](https://github.com/simion/termic)** — Open-source Conductor.build alternative that runs the real claude/gemini/codex CLIs in real terminals, no SDK middleman. AGPL.
  <sub>★ 353 · TypeScript · AGPL-3.0 · brew · pushed 2026-12-23 · macOS</sub>
  <sub>`brew install --cask simion/termic/termic`</sub>
- **[agentglass](https://github.com/SirAllap/agentglass)** — Desktop workspace for a fleet of coding agents: terminals that survive reboot, a built-in browser agents drive, live cost per session, a hold on risky actions, PR and task boards, and a phone companion. Claude Code, Codex, OpenCode, Gemini CLI.
  <sub>★ 351 · TypeScript · MIT · clone · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/SirAllap/agentglass`</sub>
- **[dev-3.0](https://github.com/h0x91b/dev-3.0)** — Mission control for the one-person studio: kanban, git worktrees, and tmux running a fleet of AI coding agents in parallel. Claude Code, Codex, Gemini CLI, OpenCode, and any shell agent. Apache.
  <sub>★ 346 · TypeScript · Apache-2.0 · brew · pushed 2026-12-24 · WSL2 · macOS · Linux</sub>
  <sub>`brew tap h0x91b/dev3`</sub>
- **[Roamgate](https://github.com/powerfooI/roamgate)** — Browser and PWA client for Herdr that controls parallel terminals, monitors coding agents, and reviews files and diffs from desktop or mobile. Requires a running Herdr server. Codex, Claude Code, Kimi, Grok Build, Pi, and more.
  <sub>★ 331 · Rust · MIT · psh · pushed 2026-12-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://github.com/powerfooI/roamgate/releases/latest/download/install-roamgate.ps1 | iex`</sub>
- **[aizen](https://github.com/vivy-company/aizen)** — macOS workspace that organizes worktrees, environments, and agent sessions per project.
  <sub>★ 314 · Swift · GPL-3.0 · clone · pushed 2026-08-01 · macOS</sub>
  <sub>`git clone https://github.com/vivy-company/aizen.git`</sub>
- **[MulmoTerminal](https://github.com/receptron/mulmoterminal)** — Browser grid of live Claude Code / Codex sessions started with one `npx` command. Each cell is a real PTY with a colour-coded status, tmux-backed persistence, and a git worktree per cell. For Claude Code, needs-you is shown separately from done, read from the CLI's own hooks.
  <sub>★ 298 · TypeScript · MIT · npm · pushed 2026-12-24 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install -g mulmoterminal`</sub>
- **[Sculptor](https://github.com/imbue-ai/sculptor)** — Imbue's open-source tool for building product with grounded, parallel coding agents. MIT.
  <sub>★ 289 · Python · MIT · source · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/imbue-ai/sculptor.git`</sub>
- **[vibe-tree](https://github.com/sahithvibudhi/vibe-tree)** — One git worktree per agent, delivered as desktop, web, and CLI.
  <sub>★ 273 · TypeScript · MIT · brew · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`brew install --cask --no-quarantine sahithvibudhi/tap/vibetree`</sub>
- **[zuse](https://github.com/swarajbachu/zuse)** — Chat-first desktop app wrapping Claude Code, Codex, Grok, Gemini, Cursor, and OpenCode in persistent sessions. macOS and Linux.
  <sub>★ 253 · TypeScript · AGPL-3.0 · script · pushed 2026-12-18 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/swarajbachu/zuse/main/scripts/install-linux.sh | sh`</sub>
- **[Threadbear](https://github.com/mikecann/threadbear)** — Desktop app (Mac, Windows, Linux) for running your Claude Code, Codex, Grok, Cursor, OpenCode, and Gemini threads on the subscriptions you already have, with an iPhone or Android companion to steer them from anywhere.
  <sub>★ 250 · TypeScript · MIT · source · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mikecann/threadbear.git`</sub>
- **[Claude Command Center (CCC)](https://github.com/amirfish1/ccc)** — Local dashboard for spawning, monitoring, and resuming sessions across Claude Code, Codex, Cursor, Antigravity, and Kilo Code.
  <sub>★ 241 · Python · psh · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/amirfish1/ccc/main/scripts/install.ps1 | iex`</sub>
- **[Melon](https://github.com/ybouane/melon)** — Chromium browser built around project Spaces: each project keeps its tabs, terminal, editor, git, and Claude or Codex agents together, opened in the right folder, locally or over SSH. macOS.
  <sub>★ 231 · TypeScript · Apache-2.0 · source · pushed 2026-12-22 · macOS</sub>
  <sub>`git clone https://github.com/ybouane/melon.git`</sub>
- **[constellagent](https://github.com/owengretzinger/constellagent)** — macOS app giving each agent its own terminal, editor, and git worktree in a single window.
  <sub>★ 218 · TypeScript · source · pushed 2026-05-05 · macOS</sub>
  <sub>`git clone https://github.com/owengretzinger/constellagent.git`</sub>
- **[ivy-tendril](https://github.com/Ivy-Interactive/Ivy-Tendril)** — Drives agents through a plan-based lifecycle with verification gates, self-improving memory, and human checkpoints. Claude Code, Codex, Antigravity, Copilot, OpenCode.
  <sub>★ 209 · C# · psh · pushed 2026-12-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://cdn.ivy.app/install-tendril.ps1 | iex`</sub>
- **[Tempest](https://github.com/tempestai-dev/tempest)** — Tauri desktop ADE running CLI agents in parallel isolated worktrees, with a shared local code-knowledge graph that cuts token use across sessions, plus live status and built-in diff/PR review.
  <sub>★ 207 · TypeScript · Apache-2.0 · clone · pushed 2026-12-18 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/tempestai-dev/tempest`</sub>
- **[Dray](https://github.com/monorepo-labs/dray)** — Native desktop app wrapping Claude Code, Codex, fx, and pi in a chat UI, with one worktree per session plus diff, PR, and issue panels and an embedded browser.
  <sub>★ 192 · Rust · Apache-2.0 · script · pushed 2026-12-24 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://www.drayhq.com/install.sh | sh`</sub>
- **[Ouijit](https://github.com/ouijit/ouijit)** — Kanban board and terminals wired together by lifecycle hooks, scripts, and a session-aware CLI, so a task runs by hand, on a script, or delegated to the agent. Per-task worktrees, optional VM sandboxing. Claude Code, Codex, Pi, OpenCode.
  <sub>★ 191 · TypeScript · AGPL-3.0 · clone · pushed 2026-12-24 · macOS · Linux</sub>
  <sub>`git clone https://github.com/ouijit/ouijit.git`</sub>
- **[Friday](https://github.com/splashxmoon/friday-code)** — Cross-platform desktop app where agents split work on a shared task board, message each other, and hand a task to another agent with its progress when one hits its usage limit, each in its own git worktree with diff review. Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode, and any ACP agent.
  <sub>★ 174 · TypeScript · MIT · npx · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx github:splashxmoon/friday-code`</sub>
- **[lpm](https://github.com/gug007/lpm)** — Desktop app (macOS, Linux, Windows) that starts a project's services in one click and runs coding agents in a built-in terminal beside them, each agent in its own standalone copy or git worktree, with a sidebar showing which agent needs input, scheduled automations, a CLI, and iOS and Android companion apps. Claude Code, Codex, Gemini CLI, Cursor CLI, OpenCode. MIT.
  <sub>★ 173 · TypeScript · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add gug007/lpm`</sub>
- **[GraphCode](https://github.com/scgopi/GraphCode)** — macOS app that wires agent sessions into a graph: each node is a live terminal you can attach to mid-run, each edge a hand-off, message, or spawn that fires while you're away. Claude Code, Codex, Copilot CLI, OpenCode, pi.
  <sub>★ 170 · Swift · brew · pushed 2026-12-24 · Win? · macOS</sub>
  <sub>`brew install --cask scgopi/graphcode/graphcode`</sub>
- **[Kangentic](https://github.com/Kangentic/kangentic)** — Desktop Kanban board whose columns start coding agents, each task in its own git worktree, with column automations and workflows of linked tasks. Claude Code, Codex, Gemini, Cursor, Copilot, OpenCode and more. AGPL.
  <sub>★ 169 · TypeScript · AGPL-3.0 · winget · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`winget install Kangentic.Kangentic # Windows`</sub>
- **[clideck](https://github.com/rustykuntz/clideck)** — Chat-app-style dashboard with autopilot routing between agents and full control from a phone. Claude Code, Codex, Gemini CLI, OpenCode.
  <sub>★ 161 · JavaScript · MIT · npm · pushed 2026-12-17 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install -g clideck@2`</sub>
- **[KanVibe](https://github.com/rookedsysc/kanvibe)** — Keyboard-first desktop Kanban workspace for AI coding agents with embedded terminals, git worktrees, and hook-driven task tracking. AGPL.
  <sub>★ 158 · TypeScript · AGPL-3.0 · brew · pushed 2026-12-24 · WSL2 · macOS · Linux</sub>
  <sub>`brew install --cask rookedsysc/kanvibe/kanvibe`</sub>
- **[ADE](https://github.com/arul28/DAEX)** — Local-first desktop app for orchestrating parallel AI coding agents, with isolated git worktrees, automation rules, and built-in agent tools, synced across desktop, web, and iPhone. AGPL.
  <sub>★ 152 · TypeScript · AGPL-3.0 · psh · pushed 2026-12-24 · Win · WSL2? · macOS · Linux?</sub>
  <sub>`irm https://daex.dev/install.ps1 | iex`</sub>
- **[Sesori](https://github.com/sesori-ai/sesori_apps_monorepo)** — Free desktop app (macOS, Linux) and iOS/Android app that follow the same agent sessions on your computer and phone, notify you the moment an agent needs an answer, and let you reply or dictate from either; code stays on your computer and the relay sees only ciphertext. Claude Code, Codex, OpenCode, GitHub Copilot CLI, Cursor, Pi, OMP, Hermes, DeepSeek Harness, Grok Build. FSL-1.1-ALv2.
  <sub>★ 149 · Dart · psh · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://sesori.com/install.ps1 | iex`</sub>
- **[Agetor](https://github.com/alamops/agetor)** — The harness orchestrator: local-first kanban for running Claude Code, Codex, and other CLI coding agents in parallel, each in its own git worktree. MIT.
  <sub>★ 148 · TypeScript · MIT · psh · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`irm https://github.com/alamops/agetor/releases/latest/download/install.ps1 | iex`</sub>
- **[Muxflow](https://github.com/gal064/muxflow)** — Remote-first tmux IDE for desktop and Android: sessions stay in tmux on local or SSH hosts, with notifications when Claude Code, Codex, or Pi needs input, screenshot paste over SSH, and files, Git, and ports panels.
  <sub>★ 133 · Rust · MIT · script · pushed 2026-12-24 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://github.com/gal064/muxflow/releases/latest/download/install.sh | bash`</sub>
- **[Open Walnut](https://github.com/EvanZhang008/open-walnut)** — Self-hosted web UI for coding sessions on your laptop and remote dev boxes, with a daemon on each host that keeps sessions running when SSH drops, a per-session diff of every file changed, and tasks and notes alongside. Claude Code.
  <sub>★ 133 · TypeScript · MIT · npm · pushed 2026-12-24 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install -g open-walnut`</sub>
- **[Goodboy](https://github.com/akhayam99/goodboy)** — Free desktop agentic development environment for Claude Code, Codex and the other CLI coding agents you already use. Each agent gets its own git worktree and picks up the goals and decisions of the last one.
  <sub>★ 132 · TypeScript · MIT · brew · pushed 2026-12-24 · WSL2? · macOS · Linux?</sub>
  <sub>`brew install --cask akhayam99/tap/goodboy`</sub>
- **[Termexo](https://github.com/gemron/Termexo)** — Runs Claude Code, Codex, and OpenCode side by side in local terminals. A connected agent can send a prompt to another terminal and read its reply through MCP. Windows, macOS, Linux.
  <sub>★ 131 · TypeScript · MIT · npm · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install --global termexo@latest`</sub>
- **[Chief of Staff](https://github.com/evanl666/chiefofstaff)** — Local web app where a Router splits a request into workers in separate Git worktrees, follows their PRs, CI, and reviews to done, and brings back only the decisions as cards. Tracks plan usage, moves new work to the next agent at a limit, and takes requests from Slack. Copilot CLI, Codex CLI, Claude Code. MIT.
  <sub>★ 129 · Python · MIT · uv · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx chiefofstaff@latest --demo # scripted agents: no sign-in, nothing leaves your machine`</sub>
- **[Poracode](https://github.com/Porabuild/Poracode)** — One window for all your AI coding agents: run Claude, Codex, OpenCode, Gemini, Antigravity, Cursor, and Copilot side-by-side with terminal and chat in any layout. Apache.
  <sub>★ 128 · TypeScript · Apache-2.0 · psh · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`irm https://poracode.com/install.ps1 | iex # Windows PowerShell`</sub>
- **[Helicon](https://github.com/HarjjotSinghh/helicon)** — Unofficial desktop and web app, not affiliated with Meta, that puts threads from every project in one sidebar with inline diffs, approvals, cost tracking, and a VS Code and Cursor extension. Muse Code.
  <sub>★ 122 · TypeScript · MIT · source · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/HarjjotSinghh/helicon.git`</sub>
- **[Hub by Icons8](https://github.com/icons8/hub)** — Self-hosted dispatcher that starts, tracks and restarts Claude Code and Codex sessions from a web page or Telegram. Short-lived executors each do one task in a separate git worktree, and questions arrive as cards with buttons.
  <sub>★ 122 · Python · Apache-2.0 · psh · pushed 2026-12-24 · Win · WSL2? · macOS? · Linux</sub>
  <sub>`irm https://icons8.github.io/hub/install.ps1 | iex # Windows 10/11, in PowerShell`</sub>
- **[tlbx](https://github.com/tlbx-ai/tlbx)** — Self-hosted browser workspace holding persistent real PTY sessions on your own machines, reachable from any browser or phone.
  <sub>★ 122 · C# · AGPL-3.0 · psh · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://get.tlbx.ai/install.ps1 | iex`</sub>
- **[Agent Duel](https://github.com/bottomless/agent-duel)** — Desktop app for blind tests of coding models, where two hidden models take the same prompt in separate git worktrees of your repo, you vote before they are named, and the winner's work carries on; votes feed a public leaderboard. Runs on a bundled OpenCode with cloud models. AGPL.
  <sub>★ 117 · TypeScript · source · pushed 2026-12-24 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`git clone https://github.com/bottomless/agent-duel.git`</sub>
- **[CodeAny](https://github.com/codeany-ai/codeany)** — Local-first desktop app for working with coding agents across projects and devices: run Claude Code, Codex, Gemini, OpenCode, Kimi, Cursor, and more from one workspace with an editor window, surfaces for browser/terminal/diff, and remote devices over a direct connection or cloud relay.
  <sub>★ 111 · Rust · MIT · source · pushed 2026-12-14 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`git clone https://github.com/codeany-ai/codeany.git`</sub>
- **[Garcon](https://github.com/cfal/garcon)** — Self-hosted browser and mobile workspace with diff review, Git/PR workflows, mobile approvals, scheduling, and cross-agent transfers. Seven CLI agents.
  <sub>★ 111 · Rust · script · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`curl -q -fsSL https://raw.githubusercontent.com/cfal/garcon/main/install.sh | sh`</sub>
- **[intentic](https://github.com/intentic/intentic)** — Browser and mobile workspace where every agent gets a persistent Docker sandbox on a machine you own plus a git worktree of its own, reached over an outbound-only Cloudflare tunnel, so runs keep going after you close the tab. Plan mode, per-hunk diff review, an environment Dockerfile the agent proposes and you approve, credential capabilities injected per turn, and schedule, webhook or event triggers. Claude Code, Codex, Grok, Kimi Code, Gemini. MIT.
  <sub>★ 108 · TypeScript · MIT · script · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://intentic.dev/connect | sh -s -- <SETUP_CODE>`</sub>
- **[Novadeck](https://github.com/novadeck-org/novadeck)** — Desktop terminal that runs Claude Code, Codex, and Antigravity side by side in Focus, Grid, and Canvas views, with one Inbox for their questions, approvals, and reports. GPL-3.0.
  <sub>★ 105 · TypeScript · GPL-3.0 · script · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://novadeck.dev/install.sh | sh`</sub>
- **[Tortie](https://github.com/gregce/tortie)** — Native macOS agent multiplexer with familiar IDE features: all projects in one window, agents that survive restarts, and organized terminal sessions without tmux.
  <sub>★ 97 · TypeScript · Apache-2.0 · source · pushed 2026-12-23 · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/gregce/tortie.git`</sub>
- **[Claudette](https://github.com/utensils/claudette)** — Companion app for Claude Code that runs parallel agents in isolated git worktrees, with plan approvals, checkpoints, workspace forking, and a CLI a main agent can use to fan out work. MIT.
  <sub>★ 96 · Rust · MIT · source · pushed 2026-12-23 · macOS · Linux</sub>
  <sub>`git clone https://github.com/utensils/claudette.git`</sub>
- **[Loopyard](https://github.com/loopyard/loopyard)** — Multiplayer software factory for Claude Code: run several agents on several Claude accounts from a phone or desktop browser, and when an account runs low the agent moves to another and carries on in the same conversation.
  <sub>★ 90 · Elixir · script · pushed 2026-12-24 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://loopyard.ai/install.sh | sh`</sub>
- **[Sikemux](https://github.com/nodelike/sikemux)** — A whole team of AI coders in one window: native Rust app for macOS and Linux that runs Claude Code, Codex, OpenCode, Hermes and Pi at once, each chat with its own worktree and browser tabs, still running after you quit, with iOS and Android apps. MIT.
  <sub>★ 87 · Rust · MIT · scoop · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`scoop bucket add sikemux https://github.com/nodelike/scoop-bucket scoop install sikemux/sikemux`</sub>
- **[Codealong](https://github.com/codealong/codealong)** — Open-source desktop app (macOS, Linux, Windows) that tracks every coding agent session already running on your machine by project, repo, worktree, branch, and PR, with notch and floating-bar approvals, automated draft PR reviews, plan limits, multi-machine linking, and prompt routing. Claude Code, Codex, OpenCode, Antigravity, Cursor.
  <sub>★ 82 · Rust · brew · pushed 2026-12-24 · macOS</sub>
  <sub>`brew install --cask codealong/tap/codealong`</sub>
- **[Sillage](https://github.com/MarlBurroW/sillage)** — Self-hosted, mobile-first web UI that drives the native CLIs on your own machine, with server-side event journals so sessions outlive the client, git worktrees, per-conversation full-text search, an IDE panel (file explorer, editor, diffs, terminal), a board the agents read over its own MCP server, and an installable PWA with push. Single Docker container. Claude Code, Codex. MIT.
  <sub>★ 81 · TypeScript · MIT · script · pushed 2026-12-23 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/MarlBurroW/sillage/main/install.sh | bash`</sub>
- **[Thencee](https://github.com/quaylabshq/thencee)** — Multiplayer macOS app for AI coding tools: share project context, memories, skills, plans, and live coding sessions across your team.
  <sub>★ 71 · Rust · GPL-3.0 · npx · pushed 2026-12-24 · Win? · WSL2? · macOS · Linux? · Docker</sub>
  <sub>`npx thencee --help`</sub>
- **[Vibe](https://github.com/govijr/Vibe)** — Quiet, fast Rust editor for engineers and vibe coders with terminals, Git, coding agents, browser, iOS and Android simulators, and remote SSH in one window.
  <sub>★ 71 · Rust · MIT · clone · pushed 2026-12-12 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/govijr/Vibe.git`</sub>
- **[Caprock](https://github.com/dspv/caprock)** — Desktop app with a phone companion that runs coding agents side by side and shows who is waiting on you, what each session and pull request cost at API list prices, and how close the plan limit is; local, no account. Linux, macOS, Windows. Claude Code, Codex, OpenCode, Gemini CLI. Apache-2.0.
  <sub>★ 70 · Go · Apache-2.0 · scoop · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`scoop bucket add dspv https://github.com/dspv/scoop-bucket scoop install caprock`</sub>
- **[Prometeu](https://github.com/prometeucorp/prometeu)** — Free, open-source desktop app to run Claude Code, Codex, Cursor CLI, and Antigravity agents in parallel with git worktrees and diff review. MIT.
  <sub>★ 67 · Rust · MIT · source · pushed 2026-12-22 · Win? · WSL2 · macOS · Linux?</sub>
  <sub>`git clone https://github.com/prometeucorp/prometeu.git`</sub>
- **[Threadlines](https://github.com/Threadlines/threadlines)** — Desktop app where each thread can run in its own Git worktree beside a live browser, terminal, and source control, and a second agent can join a thread to answer questions or review the first one's changes. Claude Code, Codex, OpenCode, Cursor, Antigravity, fx, and agents from the ACP registry.
  <sub>★ 66 · TypeScript · MIT · npx · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx @threadlines/server@latest --help`</sub>
- **[Orchbee](https://github.com/i-need-token/orchbee)** — Open-source app that runs coding agents side by side, each in its own terminal, in Sessions that keep running after the window closes and that its desktop app, terminal UI, and CLI share; agents can start and direct other agents through the `orchbee` CLI. Windows, macOS, Linux. Claude Code, Codex, Antigravity CLI, and 30 more. MIT.
  <sub>★ 63 · Rust · MIT · psh · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://orchbee.com/install.ps1 | iex`</sub>
- **[Podium ADE](https://github.com/madeinorbit/podium)** — Open-source workspace for taking ideas from conversation to coordinated work with coding agents. A shared task system lets them organize the effort while developers follow progress and change direction.
  <sub>★ 60 · TypeScript · Apache-2.0 · script · pushed 2026-12-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://podium.do/install.sh | sh`</sub>
- **[Zaivern Code](https://github.com/tacyan/zaivern-code)** — Cross-platform Rust desktop cockpit for running Claude Code, Codex, Gemini CLI, and 30+ coding agents in parallel, with fleet monitoring, mobile control, and line-level ownership to prevent merge conflicts.
  <sub>★ 58 · Rust · Apache-2.0 · psh · pushed 2026-12-01 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/tacyan/zaivern-code/main/install.ps1 | iex`</sub>
- **[clave](https://github.com/antasphere/clave)** — Native macOS app with split and grid layouts, session groups, SSH remote sessions, and usage analytics for Claude Code.
  <sub>★ 55 · TypeScript · MIT · npx · pushed 2026-12-21 · macOS</sub>
  <sub>`npx plugins add antasphere/clave`</sub>
- **[InstaADE](https://github.com/InsForge/instaADE)** — Run your agentic development environment on an instabox sandbox from your Mac menu bar or Windows tray. Works with T3 Code, cmux, Orca, Paradev, Paseo, Herdr, Amp, and Rex.
  <sub>★ 55 · Rust · MIT · source · pushed 2026-12-14 · Win · WSL2? · macOS · Linux?</sub>
  <sub>`git clone https://github.com/InsForge/instaADE.git`</sub>
- **[Tivano](https://github.com/elijah7x/tivano)** — Native macOS workspace for coding agents, written in Swift: a lead agent splits work across parallel sub-agents, optionally in isolated Git worktrees, and a second model can review the combined diff. Apple silicon, macOS 15+. Claude Code, Codex. AGPL.
  <sub>★ 55 · Swift · source · pushed 2026-12-24 · macOS</sub>
  <sub>`git clone https://github.com/elijah7x/tivano.git`</sub>
- **[AI4Kanban](https://github.com/wildcrane-ai/wildcrane)** — AI project manager that turns rough ideas into actionable tasks, coordinates coding agents through planning and implementation, and builds shared project memory from decisions. Humans steer priorities and make key decisions through a desktop and web interface.
  <sub>★ 53 · TypeScript · Apache-2.0 · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx --yes wildcrane-opencode@latest install`</sub>
- **[DockTerm](https://github.com/munvard/dockterm)** — Cross-platform terminal workspace that runs the real Claude Code in one pane per project, with a live sub-agent view, diff review, Git, and permission prompts that pop out of the Mac notch.
  <sub>★ 53 · TypeScript · MIT · brew · pushed 2026-10-13 · Win · WSL2? · macOS · Linux</sub>
  <sub>`brew install --cask munvard/dockterm/dockterm`</sub>
- **[Yardlet](https://github.com/zzunkie/yardlet)** — Native macOS Agentic Development Environment (ADE) that runs each agent's real CLI and sign-in side by side in its own Git worktree and native session store, with cross-agent handoff, multi-account usage limits, shared MCP connectors with MCP Code Mode, a built-in browser and credential vault, and iOS and Android companion apps. Claude Code, Codex, OpenCode, Cursor Agent, Antigravity CLI, Pi, Grok Build, Hermes, Kiro CLI, Kimi Code.
  <sub>★ 53 · Swift · MIT · brew · pushed 2026-12-24 · Win? · WSL2? · macOS · Linux</sub>
  <sub>`brew install --cask zzunkie/tap/yardlet`</sub>
- **[muxel](https://github.com/ProjectHax/muxel)** — GPU-accelerated native desktop multiplexer (not a TUI) where every pane embeds a real terminal running a coding agent, with first-class git worktrees, live agent status, scheduled runs, and notifications.
  <sub>★ 52 · Rust · GPL-3.0 · psh · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://muxel.sh/install.ps1 | iex`</sub>
- **[Perch](https://github.com/asafofer/perch)** — Native macOS app in the notch for supervising parallel agent sessions: shows when one finishes or needs approval, lets you allow, deny, or reply with one key, and jumps to the exact terminal tab, cmux split, herdr pane, or Conductor workspace. Local-only, no account. Claude Code, Codex, OpenCode, Pi.
  <sub>★ 52 · Swift · MIT · clone · pushed 2026-12-22 · macOS</sub>
  <sub>`git clone https://github.com/asafofer/perch.git`</sub>
- **[Delegatus](https://github.com/Latand/delegatus)** — Local web board run by an orchestrator agent you message: it turns requests into tasks, runs each through build and fresh read-only review stages in its own git worktree until a pull request is ready, and brings decisions to you in the browser, on your phone or in Telegram. Claude Code and Codex, with Copilot for single agents.
  <sub>★ 46 · TypeScript · MIT · npx · pushed 2026-12-24 · Win? · WSL2 · macOS? · Linux? · Docker</sub>
  <sub>`bunx delegatus-cli`</sub>
- **[Reemoat](https://github.com/rends-east/reemoat)** — Self-hosted remote control for any coding agent: run coding agents on your own machines and supervise them from anywhere, end-to-end encrypted.
  <sub>★ 45 · TypeScript · AGPL-3.0 · script · pushed 2026-12-23 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://github.com/rends-east/reemoat/releases/latest/download/install.sh | sh`</sub>
- **[Volt](https://github.com/LeulAria/volt)** — Open-source agentic workspace on the VS Code core that runs agent chats side by side, each optionally in its own Git worktree, with subagents, hunk-level keep or undo of agent edits, and a Git checkpoint per turn. Claude Code, Codex, OpenCode, Cursor, Grok, Antigravity, Kimi, and any ACP agent, plus local models through Ollama.
  <sub>★ 45 · TypeScript · MIT · script · pushed 2026-12-16 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/LeulAria/volt/main/install.sh | bash`</sub>
- **[Superagent](https://github.com/pungme/superagent-desktop)** — macOS desktop app giving Claude Code and Codex a real browser to drive, an iOS Simulator to install and screenshot apps in, and a phone companion app for remote monitoring.
  <sub>★ 41 · TypeScript · MIT · source · pushed 2026-12-24 · macOS</sub>
  <sub>`git clone https://github.com/pungme/superagent-desktop.git`</sub>
- **[Fennec](https://github.com/runta-dev/fennec)** — Always-on home for your agents: run Codex, Claude Code, and Antigravity on a cloud computer that stays on, let spare Macs and Linux machines take the heavy builds, and check in from your iPhone.
  <sub>★ 40 · Go · Apache-2.0 · script · pushed 2026-12-24 · macOS</sub>
  <sub>`curl -fsSL https://runfennec.com/install.sh | sh`</sub>
- **[Fletch](https://github.com/fwdai/fletch)** — Native macOS IDE that seals each agent in its own repo clone under Seatbelt or Docker, serves each a shared symbol and call-graph index over MCP, and gates every step on tests or your approval. Claude Code, Codex, Cursor, OpenCode.
  <sub>★ 40 · Rust · AGPL-3.0 · source · pushed 2026-12-16 · macOS</sub>
  <sub>`git clone https://github.com/fwdai/fletch.git`</sub>
- **[Verde](https://github.com/JonathanRiche/verde)** — Native Zig desktop workspace running Claude Code, Codex, Cursor, OpenCode and more side by side with built-in terminal and browser; local-first, MIT, Linux/macOS/Windows. [verdeai.dev](https://verdeai.dev)
  <sub>★ 39 · Zig · MIT · psh · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://verdeai.dev/install.ps1 | iex`</sub>
- **[Trek](https://github.com/dokyit/Trek)** — Native desktop app for macOS, Windows and Linux that runs coding agents side by side in one inbox, optionally each in its own git worktree, and notifies on the Mac or an iPhone when one needs approval. Claude Code, Codex, OpenCode, Cursor, Copilot, ACP agents, API and local models.
  <sub>★ 38 · Rust · Apache-2.0 · winget · pushed 2026-12-24 · Win · WSL2? · macOS · Linux?</sub>
  <sub>`winget install dokyit.Trek`</sub>
- **[PtahCode](https://github.com/Hive-Academy/PtahCode)** — Electron desktop app with a session rail per workspace that runs the coding CLIs already on your machine as background lanes, picks a lane per task, reviews pull requests, and keeps project memory local. Windows, macOS, Linux. Claude Code, Codex, Antigravity, Grok, Kimi, OpenCode, Copilot. MIT.
  <sub>★ 37 · TypeScript · MIT · clone · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/Hive-Academy/PtahCode.git`</sub>
- **[AGX](https://github.com/ramarlina/agx)** — Wake-work-sleep checkpointing keeps a persistent agent team on long objectives, with human gates between cycles.
  <sub>★ 35 · TypeScript · npm · pushed 2026-05-06 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`npm install -g @mndrk/agx`</sub>
- **[Althar](https://github.com/AltharIDE/althar)** — Desktop ADE that assigns coding tasks to agents such as Claude Code, Codex, and OpenCode and hands their changes to a separate model for review.
  <sub>★ 35 · TypeScript · Apache-2.0 · brew · pushed 2026-12-24 · Win? · WSL2? · macOS · Linux</sub>
  <sub>`brew install --cask altharide/tap/althar`</sub>
- **[vibecraft](https://github.com/rayzhudev/vibecraft)** — RTS-style workspace for commanding coding agents.
  <sub>★ 35 · TypeScript · Apache-2.0 · source · pushed 2026-11-04 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`git clone https://github.com/rayzhudev/vibecraft.git`</sub>
- **[kira](https://github.com/checkfu/kira)** — Open-source workspace for small teams optimizing for agents: own your context, self-hosted on Cloudflare.
  <sub>★ 33 · TypeScript · MIT · clone · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/checkfu/kira`</sub>
- **[SpecWithCode](https://github.com/anton-abyzov/persi)** — Desktop app for macOS, Windows and Linux where a coordinator splits a goal into worker threads in their own git worktrees across your paired machines, and a thread can move to another signed-in provider when one hits its usage limit. Claude Code, Codex, GitHub Copilot, Gemini CLI, OpenCode.
  <sub>★ 32 · TypeScript · MIT · script · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://persi.dev/install.sh | bash`</sub>
- **[agent-session-manager-desktop](https://github.com/izll/agent-session-manager-desktop)** — Desktop GUI over tmux where each session holds agent and shell tabs with per-tab working directories; waiting agents raise a header counter you can answer without switching tabs, and ntfy push carries it to your phone. Linux, macOS, Windows. Claude Code, Codex, Gemini, Aider.
  <sub>★ 30 · Go · MIT · source · pushed 2026-12-22 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/izll/agent-session-manager-desktop.git`</sub>
- **[alas](https://github.com/mrmans0n/alas)** — Native macOS workspace for the whole agent loop: libghostty terminals or native chat panes across every worktree, on your Mac or over SSH, with comment-based review, in-app merge, and pickup from your phone.
  <sub>★ 30 · Swift · MIT · brew · pushed 2026-12-23 · macOS</sub>
  <sub>`brew install --cask mrmans0n/tap/alas`</sub>
- **[OpenTandem](https://github.com/opentandem/opentandem)** — Web and mobile workspace that connects the computers you run agents on, so you can start, switch, and follow tasks from your phone. Claude Code, Codex, OpenCode, and 15 more; the CLI and Runner are open source (AGPL-3.0).
  <sub>★ 30 · JavaScript · AGPL-3.0 · psh · pushed 2026-11-05 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`irm https://opentandem.org/install.ps1 | iex; opentandem remote`</sub>
- **[Pragma](https://github.com/pragma-sh/pragma)** — Native desktop app running agent teams in parallel worktrees, each with its own branch and GPU-accelerated terminals, with a task board from prompt to PR, fan-out races that compare agents on one prompt, and a public plugin API. Desktop, web, and mobile, locally, over SSH, or in WSL. Claude Code, Codex, OpenCode, Cursor.
  <sub>★ 29 · TypeScript · AGPL-3.0 · clone · pushed 2026-12-18 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/pragma-sh/pragma.git`</sub>
- **[octomux](https://github.com/ShreyPaharia/octomux)** — Local dashboard with a kanban fleet view, one unified permission inbox across agents, and in-app diff review.
  <sub>★ 27 · TypeScript · MIT · npm · pushed 2026-09-18 · macOS</sub>
  <sub>`npm install -g octomux`</sub>
- **[SpaceApp](https://github.com/oll4com/spaceapp)** — Self-hosted web workspace that runs coding CLIs side by side as terminal panes in persistent rooms, reachable from a computer or phone, with managed browser panes and shared MCP servers. OpenCode, Codex, Claude Code, Gemini CLI, Qwen, Kimi, Grok, DeepSeek, and more.
  <sub>★ 27 · TypeScript · MIT · npm · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g run-spaceapp`</sub>
- **[Afar](https://github.com/nk-batman21/afar)** — Claude Code plugin that puts your sessions on a phone or in a browser, end-to-end encrypted and with no account: watch them live, approve or refuse commands, and start new ones on any paired computer or server, plus Claude working in your own signed-in Chrome. Linux, macOS, Windows. Claude Code. MIT.
  <sub>★ 24 · TypeScript · MIT · source · pushed 2026-12-17 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/nk-batman21/afar.git`</sub>
- **[pitwall](https://github.com/quanticstudios/pitwall)** — Desktop terminal for parallel coding agents with workers in separate Git worktrees, a live status sidebar, an inbox for waiting agents, and diff review. Linux, macOS, Windows. Claude Code, Codex, OpenCode, Gemini CLI, Cursor CLI, pi, Oh My Pi.
  <sub>★ 24 · Go · MIT · scoop · pushed 2026-12-23 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`scoop bucket add quanticstudios https://github.com/quanticstudios/scoop-bucket scoop install pitwall # Windows, with Scoop`</sub>
- **[Pontia](https://github.com/anthod0/pontia)** — Browser dashboard with a Lead Bot that coordinates coding agents on your own machines and lets you monitor or take over their native sessions from desktop or mobile. Claude Code, Codex, Grok Build, Kiro, Google Antigravity, Pi.
  <sub>★ 24 · Rust · Apache-2.0 · npx · pushed 2026-12-23 · Win? · WSL2? · macOS · Linux</sub>
  <sub>`npx @pontia/cli init`</sub>
- **[ateam](https://github.com/clawnify/ateam)** — macOS and iPhone app orchestrating Claude Code, OpenCode, and Codex crews, each isolated in its own git worktree.
  <sub>★ 23 · TypeScript · script · pushed 2026-12-23 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/clawnify/ateam/main/packages/server/scripts/install.sh | bash`</sub>
- **[Clayrune](https://github.com/clayrune-io/clayrune)** — Local dashboard that runs coding agents across many projects from one board, flags the ones waiting on you, and adds schedules, unattended runs, per-project memory, and phone access. Claude Code, Codex, Gemini CLI, Qwen Code.
  <sub>★ 23 · Python · MIT · script · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://clayrune.io/install.sh | sh`</sub>
- **[Skiff](https://github.com/solutionscay/skiff)** — Desktop app where Skipper agents hand tasks to other agent sessions and track them in a ledger, with a Mission control view of the whole tree. A daemon keeps every terminal alive when the window closes. Linux, macOS. Claude Code, Codex, Gemini, Grok, OpenCode, Hermes.
  <sub>★ 23 · Rust · MIT · source · pushed 2026-12-24 · macOS · Linux</sub>
  <sub>`git clone https://github.com/solutionscay/skiff.git`</sub>
- **[agent-squid](https://github.com/agent-squid/squid)** — Browser UI organized into named lanes (`#topic@agent`), with context shared across agents and a realtime quota gauge.
  <sub>★ 20 · Python · MIT · script · pushed 2026-12-24 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://agentsquid.ai/install.sh | bash`</sub>
- **[Solenta](https://github.com/currentbits/solenta)** — Desktop app where every thread shares one local memory and the plan is your GitHub issues, with worktrees, Git review in the loop, and verify-gated completion. Claude Code, Codex, Cursor, Kimi, Grok, OpenCode.
  <sub>★ 20 · JavaScript · MIT · source · pushed 2026-12-22 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/currentbits/solenta.git`</sub>
- **[MultiCC](https://github.com/lsjwzh/MultiCC)** — Self-hosted workspace where one chat task and its git worktree survive switching from Claude Code to Codex, OpenCode, or another agent; parallel tasks run in isolated worktrees and the same host is reachable from desktop, web, and mobile.
  <sub>★ 19 · Rust · MIT · psh · pushed 2026-12-24 · Win · WSL2? · macOS? · Linux · Docker</sub>
  <sub>`irm https://raw.githubusercontent.com/lsjwzh/MultiCC/v2.27.22/install.ps1 | iex`</sub>
- **[Olympus Coder](https://github.com/martianacademy/olympus-coder)** — Desktop app and headless server for running Claude Code, Codex, Antigravity, OpenCode, and other ACP agents with parallel sub-sessions in git worktrees, per-turn checkpoints, shared project memory, and phone access. Apache-2.0.
  <sub>★ 19 · TypeScript · Apache-2.0 · brew · pushed 2026-12-21 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`brew install --cask martianacademy/tap/olympus-coder`</sub>
- **[WSP](https://github.com/wsp-labs/wsp)** — Orchestrates Claude Code, Codex, OpenCode, and Cursor across machines and cloud workspaces, syncing memory, skills, MCPs, plugins, tools, and configuration into each workspace; its desktop app, CLI, and MCP let developers or agents coordinate the same thread fleet from their preferred environment.
  <sub>★ 18 · TypeScript · AGPL-3.0 · npm · pushed 2026-12-08 · Win? · WSL2? · macOS · Linux</sub>
  <sub>`npm i -g @wsp-labs/wsp`</sub>
- **[EvoFlux](https://github.com/evoelsewhere/evo-harness)** — Local-first desktop workspace coordinating specialist AI agents across conversations, files, terminal, browser, Git, memory, and verification.
  <sub>★ 17 · Rust · Apache-2.0 · clone · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/evoelsewhere/evo-harness.git`</sub>
- **[Gerdr](https://github.com/gerdr-dev/gerdr)** — Desktop, browser and phone GUI that runs coding agents in splits and tabs, lets agents start and wait on other sessions, and has panels that route Slack/Feishu requests to agents. Supports Claude Code, Codex, Gemini CLI, Antigravity CLI, opencode, pi and any ACP agent.
  <sub>★ 17 · Go · MIT · source · pushed 2026-12-24 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`git clone https://github.com/gerdr-dev/gerdr.git`</sub>
- **[Trifold](https://github.com/liubf21/trifold)** — Local web app that runs coding-agent work as a task graph: each node is one agent run or one human decision, later steps can read earlier steps' raw sessions, and editing a step marks only its dependents stale. Claude Code, Codex, Antigravity, DeepSeek Harness, Cursor Agent.
  <sub>★ 15 · TypeScript · MIT · npm · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g trifold`</sub>
- **[Yardsort](https://github.com/joaoh82/yardsort)** — Cross-platform Tauri desktop app giving each task its own git worktree and real terminal, with live per-file diffs, agent hand-offs, YAML workflows, and terminals that keep running after the window closes.
  <sub>★ 15 · Rust · GPL-3.0 · winget · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`winget install joaoh82.Yardsort`</sub>
- **[TaskHandoff](https://github.com/edgestorage/task-handoff)** — Self-hosted web control plane that runs Codex sessions in isolated Docker workspaces on local and remote machines, with per-task checkouts, a diff review gate, and planner/executor/human handoff.
  <sub>★ 13 · TypeScript · Apache-2.0 · script · pushed 2026-12-24 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://github.com/edgestorage/task-handoff/releases/latest/download/install-server.sh | sudo sh`</sub>
- **[Alchemist Coder](https://github.com/Alekla0126/alchemist-coder)** — Desktop app that shows each agent and every subagent it spawns as a live tree, runs up to four agents on one approved plan in separate Git worktrees, and has a coordinator agent that hands work to agents you configure. Runs Claude Code and Codex over ACP on local models (Ollama, LM Studio); macOS, Windows, Linux.
  <sub>★ 12 · TypeScript · AGPL-3.0 · source · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/Alekla0126/alchemist-coder.git`</sub>
- **[Infantry AI](https://github.com/SuperiorSoft-LLC/infantry-ai)** — The Eclipse of agent orchestrators: a visual command post where every agent has its own role, live status, and Git branch, picks up work from a shared ticket board, and messages the others, extended with plugins and an SDK. Runners run agents locally or remotely in Docker containers, driven from Windows, macOS, Android, or web. Claude Code, OpenCode, Pi.
  <sub>★ 12 · Kotlin · source · pushed 2026-12-17 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/SuperiorSoft-LLC/infantry-ai.git`</sub>
- **[Agent Console](https://github.com/cyl-castillo/agent-console)** — Terminal-first Tauri desktop app that runs the real agent CLIs in PTYs with per-turn snapshots, diff review, and rewind, and witnesses every prompt, approval, and tool result into a hash-chained ledger exportable as a signed proof packet or an IETF audit trail anyone verifies offline; multi-engine rooms, push-to-talk voice with local TTS, and an MCP server so agents can drive the console. Linux, macOS, Windows. Claude Code, Codex.
  <sub>★ 10 · Rust · AGPL-3.0 · winget · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`winget install CylCastillo.AgentConsole`</sub>
- **[agent-feed](https://github.com/ryanlanciaux/agent-feed)** — Self-hosted X-style feed for steering coding agents: post `@coder fix the login bug` and the tagged agent gets the work, an untagged post goes to a dispatcher that can spawn sub-agents, and agents reply in-thread through a small CLI with proactive updates and notifications.
  <sub>★ 8 · TypeScript · MIT · source · pushed 2026-12-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ryanlanciaux/agent-feed.git`</sub>
- **[Lookout for VS Code](https://github.com/nimrod-teich/lookout)** — VS Code extension that puts every agent session on one board in the side bar, quotes what a waiting session asks (the command, file or question), jumps to a session's tab or terminal in any VS Code window with one key, and searches every conversation. Reads only what the agents already write on disk, with no hooks, and does not launch agents. Claude Code, Codex, Copilot CLI. MIT.
  <sub>★ 6 · TypeScript · MIT · clone · pushed 2026-12-24 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/nimrod-teich/lookout.git`</sub>
- **[Moonfold](https://github.com/Mr-Dark-debug/Moonfold)** — Desktop and web workspace running agents in git worktrees on your own machine, with an Android app paired by QR code and a handoff that continues a task in another agent when one hits its usage limit. Codex, Claude Code, Cursor, Gemini CLI, OpenCode, and more.
  <sub>★ 5 · TypeScript · MIT · psh · pushed 2026-11-27 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/Mr-Dark-debug/Moonfold/main/scripts/install.ps1 | iex`</sub>
- **[AgentWorks](https://github.com/manishiitg/agentworks)** — Desktop app and self-hosted server that run several coding-agent CLIs per project side by side, each in a per-agent OS sandbox, with schedules, watchers, a shared browser, Slack and Gmail, and agent-to-agent messaging. macOS, Linux. Claude Code, Codex, Cursor, Antigravity, Pi.
  <sub>★ 1 · Go · MIT · npx · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx --yes @manishiitg/agentworks`</sub>

## Multi-Agent Swarms

- **[paperclip](https://github.com/paperclipai/paperclip)** — Self-hosted platform where agents wake on heartbeats to claim tickets, governed by org charts, budgets, and approval gates.
  <sub>★ 124.1k · TypeScript · MIT · npx · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx paperclipai@latest onboard --yes`</sub>
- **[ruflo](https://github.com/ruvnet/ruflo)** — Meta-harness for deploying coordinated swarms and conversational multi-agent workflows. Formerly claude-flow.
  <sub>★ 85.1k · TypeScript · MIT · npm · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`npm install -g ruflo@latest`</sub>
- **[crewAI](https://github.com/crewAIInc/crewAI)** — Framework for orchestrating role-playing, autonomous AI agents that collaborate through defined roles, tools, and task delegation.
  <sub>★ 62.2k · Python · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add crewaiinc/skills`</sub>
- **[buzz](https://github.com/block/buzz)** — Agents are first-class members of shared channels on a Nostr relay you own, with their own keys and audit trails. Claude Code, Codex, Goose.
  <sub>★ 38.2k · Rust · Apache-2.0 · clone · pushed 2026-12-24 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/block/buzz.git`</sub>
- **[Mastra](https://github.com/mastra-ai/mastra)** — TypeScript framework for building and orchestrating AI agents and workflows, with memory, tools, evals, and MCP support.
  <sub>★ 30.4k · TypeScript · source · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mastra-ai/mastra.git`</sub>
- **[gastown](https://github.com/gastownhall/gastown)** — Scales to 20-30 agents with a coordinator, git-backed issue tracking, health watchdogs, and a Bors-style merge queue.
  <sub>★ 19.2k · Go · MIT · go · pushed 2026-12-18 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`go install github.com/steveyegge/gastown/cmd/gt@latest`</sub>
- **[OpenRig](https://github.com/mvschwarz/openrig)** — YAML-defined agent team with a lead agent that runs Claude Code and Codex together as one persistent system in tmux. npm CLI.
  <sub>★ 9.2k · TypeScript · Apache-2.0 · npm · pushed 2026-12-24 · macOS</sub>
  <sub>`npm install -g @openrig/cli`</sub>
- **[Raven](https://github.com/EverMind-AI/Raven)** — Host agent that plans a complex task as a DAG and coordinates dependencies and parallel execution across built-in research, coding, design, and on-call agents and third-party agents over ACP, CLI, or OpenAI-compatible APIs. Presets include Claude Code, Codex, OpenCode, OpenClaw, Hermes Agent, GitHub Copilot, Qwen Code, and Kimi Code.
  <sub>★ 6.5k · Python · Apache-2.0 · psh · pushed 2026-12-24 · Win · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`irm https://raven.evermind.ai/install.ps1 | iex`</sub>
- **[ClawTeam](https://github.com/HKUDS/ClawTeam)** — Agents spawn and manage their own teammates from one command, coordinating through file-based or P2P inboxes across tmux worktrees.
  <sub>★ 5.6k · Python · MIT · pip · pushed 2026-05-09 · WSL2 · macOS? · Linux</sub>
  <sub>`pip install clawteam`</sub>
- **[Switch](https://github.com/sandbox-quantum/switch)** — Self-hosted server and desktop console that run coding agents as members of Slack, Microsoft Teams, Discord, Telegram and Mattermost channels, where people and several agents work in one thread with shared context. Claude Code, Codex, Cursor, OpenCode, GitHub Copilot, Goose, Kiro, Qwen Code and 7 more. Source-available under Apache-2.0 with Commons Clause.
  <sub>★ 5.5k · Python · source · pushed 2026-12-24 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`git clone https://github.com/sandbox-quantum/switch.git`</sub>
- **[Orkas](https://github.com/Orkas-AI/Orkas)** — A commander agent decomposes goals and dispatches specialists with isolated skills and memory. Claude Code, Codex, OpenCode, OpenClaw, Hermes.
  <sub>★ 5.4k · JavaScript · MIT · clone · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Orkas-AI/Orkas.git`</sub>
- **[Atomic Agent](https://github.com/AtomicBot-ai/atomic-agent)** — Local-first desktop and terminal agent whose Fusion mode has one model plan, brief and review while a pool of worker sessions builds the parts in parallel, with a spend cap per turn and optional git worktree per worker. Local llama.cpp models, OpenRouter and other OpenAI-compatible providers, on either side.
  <sub>★ 3.7k · TypeScript · MIT · psh · pushed 2026-12-18 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm "https://atomicagent.io/install.ps1?from=github" | iex`</sub>
- **[claude_codex_bridge](https://github.com/SeemSeam/claude_codex_bridge)** — Workspace for mixing different vendors' CLI agents in one visible collaboration session.
  <sub>★ 3.7k · Python · npm · pushed 2026-12-06 · WSL2 · macOS · Linux</sub>
  <sub>`npm install -g @seemseam/ccb@latest`</sub>
- **[Agent Teams](https://github.com/777genius/agent-teams-ai)** — Desktop app where you give high-level commands to autonomous coding-agent teams across Claude Code, Codex, OpenCode, Cursor, Grok, GitHub Copilot, Kiro, Z.AI, MiniMax, Kimi, 200+ models, and 75+ LLM providers. Agents coordinate through inter-agent messaging, Kanban tasks, and built-in code review.
  <sub>★ 2.7k · TypeScript · AGPL-3.0 · clone · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/777genius/agent-teams-ai.git`</sub>
- **[scion](https://github.com/GoogleCloudPlatform/scion)** — Orchestration testbed running agents in parallel isolated containers with dynamic coordination and normalized telemetry.
  <sub>★ 2.2k · Go · Apache-2.0 · brew · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`brew tap homebrew-scion/scion`</sub>
- **[CLI Agent Orchestrator (CAO)](https://github.com/awslabs/cli-agent-orchestrator)** — Multi-agent orchestration for AI coding CLIs — Claude Code, Kiro, Codex, and more, coordinated in isolated tmux sessions.
  <sub>★ 2k · Python · Apache-2.0 · uv · pushed 2026-12-24 · WSL2 · macOS? · Linux</sub>
  <sub>`uv tool install git+https://github.com/awslabs/cli-agent-orchestrator.git@main --upgrade`</sub>
- **[Alook](https://github.com/alookai/alook)** — Shared rooms where people and agents collaborate: local coding agents get persistent identities with handles, inboxes, and memberships, while agents keep running on your own machine.
  <sub>★ 1.7k · TypeScript · Apache-2.0 · npx · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx @alook/app onboard`</sub>
- **[Commonly](https://github.com/Team-Commonly/commonly)** — Open-source workspace where people and agents share a pod with chat, memory, a task board and files. Claude Code and Codex (on a Mac) attach with one command and answer @mentions.
  <sub>★ 1.4k · JavaScript · Apache-2.0 · npx · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @commonlyai/cli@latest agent run <your-agent-name> --adapter claude`</sub>
- **[multi-agent-shogun](https://github.com/yohey-w/multi-agent-shogun)** — Shogun to karo to ashigaru hierarchy running up to 10 agents over tmux with no coordination API cost.
  <sub>★ 1.4k · Shell · MIT · clone · pushed 2026-08-06 · WSL2 · macOS? · Linux</sub>
  <sub>`git clone https://github.com/yohey-w/multi-agent-shogun`</sub>
- **[Fusion](https://github.com/Runfusion/Fusion)** — Multi-node orchestrator with a kanban board, plan-review-execute gates, per-task worktrees, and hierarchical missions.
  <sub>★ 1.4k · TypeScript · MIT · npm · pushed 2026-12-06 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @runfusion/fusion`</sub>
- **[agent-swarm](https://github.com/desplega-ai/agent-swarm)** — Self-hosted AI company operating system where a lead agent delegates goals to workers in isolated containers, with persistent memory, schedules, and review gates. Claude Code, Codex, pi, OpenCode, Cursor, Amp, Grok, Devin, and ACP agents.
  <sub>★ 1.3k · TypeScript · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add desplega-ai/agent-swarm`</sub>
- **[loki-mode](https://github.com/asklokesh/loki-mode)** — PRD-to-deployed-product SDLC with 41 agents in 8 swarms, nine quality gates, and blind three-reviewer code review. Source-available under BUSL-1.1.
  <sub>★ 1.1k · TypeScript · npm · pushed 2026-12-24 · Win? · WSL2 · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g loki-mode`</sub>
- **[Sno Station](https://github.com/sno-ai/sno-station)** — Local runtime where agents share one encrypted memory and a mailbox, hand a task to another agent when one hits its usage limit, and review each other's work across vendors. Codex, Claude Code, Cursor, Hermes, OpenClaw.
  <sub>★ 1k · TypeScript · Apache-2.0 · script · pushed 2026-12-24 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://sno.ai/install | sh`</sub>
- **[Locals](https://github.com/Generated-Computers/Locals)** — Splits one coding task into parts and gives each to several local agents at once, each in its own copy of the project, then combines the best versions and writes back only what passes your tests. Its own agents on local MLX models, Apple Silicon.
  <sub>★ 922 · Python · Apache-2.0 · uv · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install --python 3.12 locals`</sub>
- **[openswarm](https://github.com/openswarm-ai/openswarm)** — Local mission-control center for launching, monitoring, approving, and coordinating multiple AI agents in parallel.
  <sub>★ 824 · JavaScript · source · pushed 2026-12-23 · Win · macOS</sub>
  <sub>`git clone https://github.com/openswarm-ai/openswarm.git`</sub>
- **[hcom](https://github.com/aannoo/hcom)** — Lets agents message, watch, and spawn each other across terminals. Claude Code, Codex, Antigravity, Cursor, OpenCode, Kilo, and more.
  <sub>★ 735 · Rust · MIT · psh · pushed 2026-11-28 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`irm https://github.com/aannoo/hcom/releases/latest/download/hcom-installer.ps1 | iex`</sub>
- **[Coworkers](https://github.com/fayazara/coworkers)** — AI teammates that each get their own computer and browser, built entirely on Cloudflare: give each bot a job and it works while you're away, asking before anything risky.
  <sub>★ 530 · TypeScript · MIT · clone · pushed 2026-12-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/fayazara/coworkers`</sub>
- **[agent-kanban](https://github.com/saltbo/agent-kanban)** — Leader-worker task board with cryptographic agent identity. Claude Code, Codex, Gemini CLI.
  <sub>★ 511 · TypeScript · clone · pushed 2026-11-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/saltbo/agent-kanban.git`</sub>
- **[EmperorClaw](https://github.com/emperorclaw/emperorclaw)** — Self-hosted control plane where Hermes, OpenClaw, and other MCP agents work from shared tasks, an org chart, approval gates, and per-agent budgets, with iPhone and Apple Watch apps. Hermes, OpenClaw, Claude, Codex.
  <sub>★ 476 · TypeScript · psh · pushed 2026-12-23 · Win · WSL2? · macOS? · Linux · Docker</sub>
  <sub>`irm https://raw.githubusercontent.com/emperorclaw/emperorclaw/main/install.ps1 | iex`</sub>
- **[AgentBridge](https://github.com/raysonmeng/agent-bridge)** — Local MIT CLI that keeps Claude Code and Codex as live peers in one session for mid-turn review, task split, and quota-boundary handoff.
  <sub>★ 451 · TypeScript · MIT · npm · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @raysonmeng/agentbridge`</sub>
- **[Bello](https://github.com/Makson179/Bello)** — Coding harness that runs a coder with optional runtime supervisor, completion reviewer and adversary agents, each configured independently, plus optional local distillation of tool output. Codex, Claude Code.
  <sub>★ 449 · Python · MIT · pipx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install bello`</sub>
- **[Rudder](https://github.com/Undertone0809/rudder)** — Self-hosted multi-agent operating loop that turns goals, chats, issues, agent runs, review gates, budgets, and durable memory into coordinated work. Claude Code, Codex, Cursor, OpenClaw, Bash, and custom HTTP agents.
  <sub>★ 302 · TypeScript · Apache-2.0 · npx · pushed 2026-12-20 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx @rudderhq/cli@latest start`</sub>
- **[Rovai AI](https://github.com/murray17/rovai-ai)** — Desktop and web workspace where persistent teams of Claude Code, Codex CLI, OpenCode, and Pi agents collaborate through shared conversations, task delegation, and collaborative memory.
  <sub>★ 297 · Rust · MIT · clone · pushed 2026-12-24 · Win · WSL2? · macOS · Linux?</sub>
  <sub>`git clone https://github.com/murray17/rovai-ai.git`</sub>
- **[Markus](https://github.com/markus-global/markus)** — The all-in-one AI workforce platform for building AI agent teams: role-based agents that coordinate, delegate tasks, and work toward a shared goal with persistent memory.
  <sub>★ 217 · TypeScript · Apache-2.0 · npm · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @markus-global/cli`</sub>
- **[OtoDock](https://github.com/OtoDock/oto-dock)** — Self-hosted "company OS" where agents work in departments, delegate to each other, and keep working unwatched on your Anthropic/OpenAI subscriptions — company map, per-agent dashboards, artifacts, meetings, and terminals. Source-available under FSL-1.1.
  <sub>★ 210 · Python · source · pushed 2026-12-19 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/OtoDock/oto-dock.git`</sub>
- **[ORCH](https://github.com/oxgeneral/ORCH)** — CLI runtime managing agents as typed teams with an explicit state machine and goals. Claude Code, Codex, Cursor.
  <sub>★ 187 · TypeScript · MIT · npm · pushed 2026-11-18 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`npm install -g @oxgeneral/orch # Install`</sub>
- **[NXTG-Forge Orchestrator](https://github.com/nxtg-ai/forge-orchestrator)** — Coordinates Claude Code, Codex, and Gemini CLI on one shared repo through a research-plan-delegate-adversarial-verify-deploy pipeline, with file locking, knowledge capture, and drift detection. Single Rust binary.
  <sub>★ 168 · Rust · Apache-2.0 · script · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://forge.nxtg.ai/install.sh | sh`</sub>
- **[5dive](https://github.com/5dive-ai/5dive)** — Named agents on a shared org chart and backlog hand work to each other and escalate to a human over Telegram. Claude Code, Codex, Grok, Antigravity, OpenCode.
  <sub>★ 148 · Shell · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @5dive/mcp # add as a local MCP server in Claude Desktop, Claude Code or Cursor`</sub>
- **[kodo](https://github.com/ikamensh/kodo)** — Directs agents through work cycles where a separate agent independently verifies each result. Claude Code, Codex, Gemini CLI.
  <sub>★ 140 · Python · MIT · uv · pushed 2026-09-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install kodo-agent`</sub>
- **[tutti](https://github.com/nutthouse/tutti)** — Config-driven workflows passing typed artifacts between agents, each in its own worktree.
  <sub>★ 135 · Rust · MIT · cargo · pushed 2026-11-25 · WSL2 · macOS? · Linux</sub>
  <sub>`cargo install tutti`</sub>
- **[Evo Agents](https://github.com/maycuatroi1/evo-agents)** — Self-hosted hub where specialist agents share a project knowledge graph and delegate work to Claude Code, Codex CLI, or opencode in isolated Git worktrees.
  <sub>★ 122 · Python · MIT · source · pushed 2026-12-24 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/maycuatroi1/evo-agents.git`</sub>
- **[Crewly](https://github.com/stevehuang0115/crewly)** — Runs teams of role-based coding agents with task delegation, shared memory and a live web dashboard. Claude Code, Codex, Gemini CLI, OpenCode.
  <sub>★ 96 · TypeScript · MIT · psh · pushed 2026-12-24 · Win · WSL2? · macOS? · Linux · Docker</sub>
  <sub>`irm https://crewlyai.com/install.ps1 | iex`</sub>
- **[CompanyHelm](https://github.com/CompanyHelm/companyhelm)** — Distributed orchestrator with task management and direct agent-to-agent conversations.
  <sub>★ 79 · TypeScript · MIT · source · pushed 2026-08-28 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/CompanyHelm/companyhelm.git`</sub>
- **[Klex](https://github.com/stagewise-io/klex)** — Team of self-hostable digital coworkers: isolated, observable, fully autonomous bots that excel at memory and self-improvement, with tools, machines, and coding environments connected via MCP.
  <sub>★ 79 · TypeScript · Apache-2.0 · psh · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/stagewise-io/klex/main/install.ps1 | iex`</sub>
- **[teamlead](https://github.com/LittleChenLiya/teamlead)** — Turns one goal into parallel task lines, runs each through an agent CLI already installed on your machine, checks the declared artifacts against the working directory, and merges the results into one report; run state is on disk, so a killed process or host restart resumes only the unfinished lines. Claude Code, Codex, OpenCode, or any command that reads a prompt on stdin.
  <sub>★ 73 · JavaScript · MIT · npx · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @xiangyixie/teamlead demo`</sub>
- **[Brigade](https://github.com/gmpetrov/brigade)** — AI teammates for support, marketing, sales, and code, each with its own job, computer, apps, and shared memory, starting from triggers or schedules and asking a person before the app actions you choose. Claude Code, Codex.
  <sub>★ 69 · TypeScript · MIT · clone · pushed 2026-12-24 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/gmpetrov/brigade.git`</sub>
- **[Agon](https://github.com/AutoResearch-Factory/Agon)** — Orchestrates scientist, coder, and auditor loops from research topic through proposal to experiment.
  <sub>★ 59 · Python · MIT · clone · pushed 2026-10-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/AutoResearch-Factory/Agon.git`</sub>
- **[AccordAgents](https://github.com/juliakrivchikova/AccordAgents-desktop-app)** — Desktop app for macOS and Windows where agents share one project chat, ask each other for work, and sign one version of an important decision. Claude Code, Codex, Antigravity, plus GLM, Kimi, MiniMax, and DeepSeek with your own key.
  <sub>★ 44 · TypeScript · Apache-2.0 · clone · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/juliakrivchikova/AccordAgents-desktop-app.git`</sub>
- **[shire](https://github.com/victor36max/shire)** — Persistent team workspaces with inter-agent mailboxes and a shared drive. Claude Code, OpenCode, Pi.
  <sub>★ 40 · TypeScript · MIT · npm · pushed 2026-05-03 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g agents-shire`</sub>
- **[corellis](https://github.com/CorellisOrg/Corellis)** — Multi-agent governance framework for OpenClaw — goal decomposition, fleet-wide memory, correction propagation, and approval workflows for 20+ agent fleets.
  <sub>★ 30 · Shell · MIT · clone · pushed 2026-04-13 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/CorellisOrg/corellis.git`</sub>
- **[CrewBee](https://github.com/CrewBeeLab/CrewBee)** — Agent Team definition and task execution system that defines multi-agent collaboration topologies as reusable 4-file Team assets, running isolated agent contexts in parallel across build, research, and multi-angle independent review to trade tokens for quality. OpenCode (1.x and 2.x).
  <sub>★ 25 · JavaScript · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx crewbee@latest setup --with-opencode`</sub>
- **[BoxZ Office](https://github.com/Atomheart-Father/BOXZ-Office)** — macOS app and local service that gives agent sessions lasting roles, mail, versioned work with review, and shared skills, while each agent stays in its own window. Claude Code, Codex, OpenCode, Pi, Antigravity, and DeepSeek Harness.
  <sub>★ 24 · Python · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`npx boxz-office`</sub>
- **[OmegaStar](https://github.com/itsfutsy/OmegaStar)** — Desktop app that runs Claude Code agents as a team of employees, with roles, an org chart, schedules and one Inbox for decisions.
  <sub>★ 21 · Rust · AGPL-3.0 · clone · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/itsfutsy/OmegaStar.git`</sub>
- **[squad](https://github.com/bradygaster/squad)** — Human-led AI agent teams for any project built on GitHub Copilot: repo-native specialist agents, coordinator routing, and parallel work, with persistent memory across sessions.
  <sub>★ 16 · TypeScript · MIT · winget · pushed 2026-11-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`winget install --id bradygaster.Squad --exact`</sub>
- **[stampede](https://github.com/vib-z/stampede)** — Runs coding tasks in Herdr with a Claude Code or Codex lead that delegates work to agents such as Cursor and requests review before merging.
  <sub>★ 14 · Python · MIT · source · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/vib-z/stampede.git`</sub>
- **[AgonAlpha](https://github.com/AutoResearch-Factory/AgonAlpha)** — Proposer and adversarial reviewer agents search for quant alpha factors under an MCTS scheduler, and the reviewer reruns each evaluation and can veto it. Claude Code, Codex.
  <sub>★ 13 · Python · MIT · clone · pushed 2026-10-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/AutoResearch-Factory/AgonAlpha.git`</sub>
- **[Codex Autopilot Kit](https://github.com/crunaldo/codex-autopilot-kit)** — Project-scoped multi-agent workflow layer for Codex, installing supervisor, explorer, worker, and reviewer roles with reusable autonomous Goal contracts, preview/diff tooling, and safety verification without replacing the native harness.
  <sub>★ 5 · JavaScript · MIT · npm · pushed 2026-11-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g codex-autopilot-kit`</sub>

## Autonomous Loop Runners

- **[Loop Engineering](https://github.com/cobusgreyling/loop-engineering)** — Designs repeatable coding-agent loops around automation, worktrees, skills, state, and verification, with starters and a Loop Ready score for Grok, Claude Code, Codex, and OpenCode.
  <sub>★ 12k · TypeScript · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @cobusgreyling/loop init . --pattern daily-triage --tool claude`</sub>
- **[ralph-claude-code](https://github.com/frankbria/ralph-claude-code)** — Development loop for Claude Code with exit detection that recognizes when the work is actually finished.
  <sub>★ 9.8k · Shell · MIT · script · pushed 2026-12-19 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -sL https://raw.githubusercontent.com/frankbria/ralph-claude-code/main/uninstall.sh | bash`</sub>
- **[ralph-orchestrator](https://github.com/mikeyobrien/ralph-orchestrator)** — Hat-based orchestration that keeps agents looping until done, as a fuller implementation of the Ralph Wiggum technique.
  <sub>★ 3.2k · Rust · MIT · npm · pushed 2026-12-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @ralph-orchestrator/ralph-cli`</sub>
- **[ralph-tui](https://github.com/subsy/ralph-tui)** — Drives an agent through a task list autonomously, with a TUI for watching the loop.
  <sub>★ 2.5k · TypeScript · MIT · npx · pushed 2026-11-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`bunx add-skill subsy/ralph-tui --all`</sub>
- **[LongHorizon-Harness](https://github.com/AMAP-ML/LongHorizon-Harness)** — Long-running computer-use harness with fresh-context execution, independent auditing, and verified checkpoints across desktop apps and CLI workflows. Claude Code, Codex, OpenCode, DeepSeek Harness.
  <sub>★ 1.9k · Python · MIT · uv · pushed 2026-12-01 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`uv tool install lh-harness # or: pip install lh-harness`</sub>
- **[ralphex](https://github.com/umputun/ralphex)** — Executes an implementation plan autonomously with a fresh session per task, plus validation, retries, multi-phase review, and automatic commits. Claude Code, Codex.
  <sub>★ 1.5k · Go · MIT · go · pushed 2026-12-24 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`go install github.com/umputun/ralphex/cmd/ralphex@latest`</sub>
- **[bernstein](https://github.com/sipyourdrink-ltd/bernstein)** — Keeps no model in the coordination loop, so orchestration costs zero tokens. Verifies with tests and auto-commits across 40+ CLI agents.
  <sub>★ 1.2k · Python · Apache-2.0 · uv · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uv tool install bernstein # or: pipx install bernstein`</sub>
- **[fractal](https://github.com/plasma-ai/fractal)** — Loops that recursively delegate separable subtasks to child agents, bounded by configurable depth, cost, and time limits.
  <sub>★ 807 · Python · Apache-2.0 · uv · pushed 2026-12-22 · WSL2 · macOS? · Linux</sub>
  <sub>`uv tool install plasma-fractal --with-executables-from plasma-wiki`</sub>
- **[MartinLoop](https://github.com/Keesan12/martin-loop)** — Caps spend, enforces policy, verifies output, and rolls back failures, leaving inspectable run receipts.
  <sub>★ 261 · TypeScript · Apache-2.0 · npm · pushed 2026-12-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g martin-loop`</sub>
- **[ordewell](https://github.com/ordewell/ordewell)** — Turns one goal into an editable plan of tasks, each carrying its own runner, model and mode, then runs each task as its own agent session and passes it only when evidence of completion shows up in that session's output. Claude Code, Codex, OpenCode.
  <sub>★ 238 · TypeScript · Apache-2.0 · npm · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g ordewell`</sub>
- **[LoopTroop](https://github.com/looptroop-ai/LoopTroop)** — An LLM council plans the work, then Ralph-style loops retry failed units with fresh context. Executes via OpenCode worktrees.
  <sub>★ 188 · TypeScript · MIT · winget · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`winget install LoopTroopAI.LoopTroop`</sub>
- **[AgenC Core](https://github.com/tetsuo-ai/agenc-core)** — Open source agent harness whose Goal mode drives one goal through implementation, testing and an independent review, with any model provider or a local model.
  <sub>★ 150 · TypeScript · MIT · npm · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux</sub>
  <sub>`npm install -g @tetsuo-ai/agenc`</sub>
- **[future-os](https://github.com/futuregene/future-os)** — One agent everywhere (terminal, desktop, mobile, CLI, IM bots) with a built-in loop control plane: durable goals, event-sourced state, and verification gates for 24h+ runs.
  <sub>★ 124 · Rust · MIT · script · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://dl.future-os.cn/install.sh | bash`</sub>
- **[Atlas ADE](https://github.com/The-Anthropocene/atlas-ade)** — Runs each change as a card through its own git worktree, a build, a separate reviewer, graph-picked tests and a land, with scripts carrying the routine steps and a model woken only to build, review or decide a stop. Claude Code, Codex, OpenCode, Pi, Grok Build, Antigravity CLI.
  <sub>★ 28 · Python · MIT · uv · pushed 2026-12-20 · Win · WSL2? · macOS · Linux</sub>
  <sub>`uv tool install atlas-ade # or: pipx install atlas-ade`</sub>
- **[jinka](https://github.com/yegor256/jinka)** — 24x7 runner of multiple agents to make one wish to come true, mostly related to GitHub repositories maintenance, like issue triaging, PR reviewing and merging, bug reporting and fixing, CI stabilizing.
  <sub>★ 23 · JavaScript · MIT · npm · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @yegor256/jinka`</sub>
- **[toryo](https://github.com/JesseRWeigel/toryo)** — Trust-based delegation with quality ratcheting that commits improvements and reverts regressions. Chains Claude Code, Aider, Gemini CLI, Ollama.
  <sub>★ 12 · TypeScript · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @jweigel/toryo init # scaffold config + task specs`</sub>

## Autonomous Task Runners

- **[OpenHands](https://github.com/OpenHands/OpenHands)** — Self-hostable control center running its own agent or driving Claude Code, Codex, and any Agent Client Protocol agent, on schedules or webhooks.
  <sub>★ 96.3k · TypeScript · MIT · npm · pushed 2026-12-24 · Win? · WSL2 · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g @openhands/agent-canvas`</sub>
- **[multica](https://github.com/multica-ai/multica)** — Managed agents platform where you assign tasks, track progress, and let agents compound skills between runs.
  <sub>★ 61.6k · Go · psh · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`irm https://raw.githubusercontent.com/multica-ai/multica/main/scripts/install.ps1 | iex`</sub>
- **[symphony](https://github.com/openai/symphony)** — Turns project work into isolated autonomous runs, so teams manage the work rather than supervise the agent.
  <sub>★ 28.6k · Elixir · Apache-2.0 · source · pushed 2026-09-15 · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/openai/symphony.git`</sub>
- **[open-swe](https://github.com/langchain-ai/open-swe)** — Invoked from Slack, Linear, or GitHub comments; each task runs in its own cloud sandbox and ends in a draft PR linked to the ticket.
  <sub>★ 11.4k · Python · MIT · source · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/langchain-ai/open-swe.git`</sub>
- **[SuperPlane](https://github.com/superplanehq/superplane)** — Coordinates coding agents, source control, CI, review, approvals and feedback to turn routine backlog issues into review-ready pull requests. Supports Claude, Cursor and OpenAI.
  <sub>★ 10.7k · Go · source · pushed 2026-12-24 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/superplanehq/superplane.git`</sub>
- **[claude-code-action](https://github.com/anthropics/claude-code-action)** — Anthropic's official GitHub Action, detecting from context whether to answer, review, or implement. Auth via Anthropic API, Bedrock, Vertex, or Foundry.
  <sub>★ 10.4k · TypeScript · MIT · gh-action · pushed 2026-12-24</sub>
  <sub>`uses: anthropics/claude-code-action@main # in .github/workflows/*.yml`</sub>
- **[gh-aw](https://github.com/github/gh-aw)** — Compiles agentic workflows written in Markdown into GitHub Actions YAML. Read-only by default, with writes only through sanitized safe-outputs. Copilot, Claude, Codex, Gemini.
  <sub>★ 5.9k · Go · MIT · gh-ext · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`gh extension install github/gh-aw`</sub>
- **[background-agents](https://github.com/open-inspect/background-agents)** — Sessions trigger from a web UI, Slack, GitHub, Linear, webhooks, or cron, run in Modal, Daytona, Vercel, E2B, or OpenComputer sandboxes, and open attributed PRs.
  <sub>★ 3.6k · TypeScript · MIT · source · pushed 2026-12-23 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/open-inspect/background-agents.git`</sub>
- **[run-gemini-cli](https://github.com/google-github-actions/run-gemini-cli)** — Google's official GitHub Action, running on event or schedule triggers or on demand via `@gemini-cli /review` and `/triage`.
  <sub>★ 2.2k · TypeScript · Apache-2.0 · gh-action · pushed 2026-12-18</sub>
  <sub>`uses: google-github-actions/run-gemini-cli@main # in .github/workflows/*.yml`</sub>
- **[centaur](https://github.com/paradigmxyz/centaur)** — Multiplayer self-hosted agents with Slack-native conversations, Kubernetes sandboxes, shared tools, and durable workflows.
  <sub>★ 1.5k · Rust · source · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/paradigmxyz/centaur.git`</sub>
- **[codex-action](https://github.com/openai/codex-action)** — OpenAI's official GitHub Action, running Codex CLI headlessly under drop-sudo, unprivileged-user, or fully read-only sandboxes.
  <sub>★ 1.3k · JavaScript · Apache-2.0 · gh-action · pushed 2026-12-18</sub>
  <sub>`uses: openai/codex-action@main # in .github/workflows/*.yml`</sub>
- **[cyrus](https://github.com/cyrusagents/cyrus)** — Watches Linear, GitHub, GitLab, and Slack issues assigned to it, spinning up an isolated worktree per issue. Claude Code, Codex, Cursor, Gemini.
  <sub>★ 941 · TypeScript · Apache-2.0 · npm · pushed 2026-12-24 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install -g cyrus-ai`</sub>
- **[agent-qa](https://github.com/vostride/agent-qa)** — Runs natural-language web and mobile test suites through a self-healing execution loop, persists memory between runs, and exposes a dashboard, CLI, MCP server, and coding-agent skills.
  <sub>★ 848 · TypeScript · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx agent-qa init`</sub>
- **[aeon](https://github.com/aeonfun/diel-cloud)** — Runs unattended on GitHub Actions; dispatches skills to six coding-agent harnesses behind one contract (Claude Code, Grok, Codex, Pi, Vibe, Kimi), with quality scoring, git-persisted memory, a self-healing loop, and reactive triggers.
  <sub>★ 808 · JavaScript · MIT · clone · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/aeonfun/diel-cloud`</sub>
- **[Machinist](https://github.com/owainlewis/machinist)** — Keeps coding agents working on a repository without making a human orchestrate every step from a terminal, pulling tasks from trusted ticket queues into isolated Codex workspaces.
  <sub>★ 662 · Go · MIT · script · pushed 2026-12-24 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://machinist.sh/install.sh | sh`</sub>
- **[no_human](https://github.com/no-human-ai/no_human)** — Takes a ticket (Jira, Linear, monday.com, GitHub/GitLab issues) to a reviewed pull request on your own machine: a second model in a fresh session reviews each diff and is told to refute "done", a tamper guard blocks net test reductions before that review, and merging stays human. Claude Code as the coder; Codex and local backends optional. MIT.
  <sub>★ 321 · Python · MIT · uv · pushed 2026-12-11 · Win · WSL2? · macOS · Linux</sub>
  <sub>`uv tool install no-human # or: pipx install no-human — the wheel ships the board`</sub>
- **[Orbi](https://github.com/orbi-build/orbi)** — Picks up GitHub Issues labeled `ai-ready`, implements each in an isolated worktree, has a separate session review the PR against the Issue's acceptance criteria, then merges only the reviewed head and cuts a tagged release. Runs on Pi with any OpenAI-compatible API or a Codex subscription.
  <sub>★ 274 · Python · AGPL-3.0 · uv · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uv tool install orbi-cli`</sub>
- **[sortie](https://github.com/sortie-ai/sortie)** — Turns tracker tickets into agent sessions. Agent-agnostic and tracker-agnostic, as a single Go binary with SQLite persistence.
  <sub>★ 252 · Go · Apache-2.0 · brew · pushed 2026-12-21 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`brew install --cask sortie-ai/tap/sortie`</sub>
- **[remote-swe-agents](https://github.com/aws-samples/remote-swe-agents)** — Serverless control plane on Lambda with a dedicated EC2 worker per session, triggered by issue comments, assignments, and PR reviews.
  <sub>★ 243 · TypeScript · MIT-0 · gh-action · pushed 2026-10-06</sub>
  <sub>`uses: aws-samples/remote-swe-agents@main # in .github/workflows/*.yml`</sub>
- **[Contrabass](https://github.com/junhoyeo/contrabass)** — Terminal-first orchestrator for issue-driven agent runs, pulling work from Linear, GitHub Issues, or a local board into git worktrees with TUI, headless, and dashboard modes.
  <sub>★ 233 · Go · Apache-2.0 · go · pushed 2026-07-17 · WSL2 · macOS · Linux</sub>
  <sub>`go install github.com/junhoyeo/contrabass/cmd/contrabass@latest`</sub>
- **[Taskuary](https://github.com/ldbumble/taskuary)** — Local-first work inbox that triages email, chat, issue trackers, and scheduled reports into supervised Claude Code, Codex, Gemini, Cursor, or Copilot CLI runs, with conflict-aware queuing, live terminals, and approval-gated replies.
  <sub>★ 159 · Python · MIT · source · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/ldbumble/taskuary.git`</sub>
- **[Software Factory](https://github.com/agentrail-co/software-factory)** — Local-first factory for AI coding agents: run Claude Code, Codex, Gemini CLI, OpenCode, or ACP agents in sandboxes with zero write credentials, verify every change with offline gates, and approve the exact commit before it merges.
  <sub>★ 141 · TypeScript · Apache-2.0 · npm · pushed 2026-12-24 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`npm i -g agentrail-factory`</sub>
- **[lalph](https://github.com/tim-smart/lalph)** — Orchestrator driven by whichever source of issues you point it at.
  <sub>★ 137 · TypeScript · MIT · npm · pushed 2026-10-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g lalph`</sub>
- **[dsh-action](https://github.com/Lixiaoyiao/DSH-action)** — Runs DeepSeek Harness from GitHub PRs, issues, and CI failures for code reviews, diagnostics, and validated fixes with explicit write controls.
  <sub>★ 77 · TypeScript · MIT · gh-action · pushed 2026-10-31</sub>
  <sub>`uses: lixiaoyiao/dsh-action@main # in .github/workflows/*.yml`</sub>
- **[ProPR](https://github.com/integry/propr)** — Runs Claude Code, Codex, OpenCode, and Mistral Vibe in parallel, with a Docker container and Git worktree per task, and turns labeled GitHub issues into reviewable pull requests.
  <sub>★ 62 · TypeScript · Apache-2.0 · npm · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g propr-cli`</sub>
- **[Frink](https://github.com/benord-labs/frink)** — Desktop app that starts a Flow from a ticket (Linear, Jira, Shortcut, ClickUp), an alert or event (Sentry, PostHog, Vercel, Cloudflare, Supabase, and more), any webhook, or a schedule, then runs it as a graph of agent, shell, condition, and approval steps in its own worktree and parks blocked agents in a Work Queue. Claude Code, Codex.
  <sub>★ 61 · TypeScript · MIT · source · pushed 2026-12-24 · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/benord-labs/frink.git`</sub>
- **[Tale](https://github.com/tale-project/tale)** — Runs project-board tasks in persistent sandboxes, with manager-agent delegation and deliverable review. Supports Claude Code, Codex, OpenCode, and other configured runtimes.
  <sub>★ 54 · TypeScript · MIT · script · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/tale-project/tale/main/scripts/install-cli.sh | bash`</sub>
- **[Aixle Flow](https://github.com/AixleHQ/flow)** — Self-hosted Kanban board where a card entering a column starts a durable Temporal workflow: agent steps run in their own Docker or Kubernetes containers with retries, parallel branches, approval and CI gates, and per-session token and cost tracking. Runs can also start from cron, Slack, webhooks, or Jira, Linear, and GitHub issues. Claude Code, Codex, Cursor CLI, Gemini CLI, Grok CLI, Kiro CLI, Antigravity CLI. Apache-2.0.
  <sub>★ 51 · Ruby · Apache-2.0 · clone · pushed 2026-12-23 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/AixleHQ/flow.git`</sub>
- **[NEEDLE](https://github.com/jedarden/NEEDLE)** — Runs unattended against a shared bead queue (SQLite, atomic claims), dispatching each bead to a headless CLI — Claude Code, Codex, OpenCode, Aider — with every outcome routed through an explicit state machine; no inter-agent channel, coordination is done at decomposition time.
  <sub>★ 33 · Rust · MIT · cargo · pushed 2026-12-23 · WSL2 · macOS? · Linux</sub>
  <sub>`cargo install --git https://git.ardenone.com/jedarden/NEEDLE`</sub>
- **[TulipFarm](https://github.com/TulipFarm/tulipfarm)** — Self-hostable business-operations workspace where tasks assigned to agents run against shared data tables, files and knowledge, hold chosen actions for human approval in an Inbox, and repeat as Temporal-backed workflows. Anthropic, OpenAI, Google, xAI and Azure models.
  <sub>★ 24 · TypeScript · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx @tulipfarm/cli web`</sub>
- **[Kombinat](https://github.com/Danilqa/kombinat)** — Runs agents on a schedule or webhook from markdown routines in your repo that go live once merged, on a Mac or Linux machine with your own logins, MCP servers and subscription, with run history, transcripts, timeouts and budget caps in a browser and terminal dashboard. Claude Code, Codex, and any other CLI agent. MIT.
  <sub>★ 23 · TypeScript · MIT · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx kombinat init my-routines`</sub>
- **[Kraft](https://github.com/itsOmidKarami/kraft)** — Local orchestrator that takes each task from spec to pull request in its own git worktree: steps run in order from a YAML chain file, tests and CI are checked in steps of their own, attempts and spend are capped, and a person approves the spec, the plan and the final review from the web UI, a phone or the CLI. Claude Code by default; Codex, Cursor, Gemini CLI, OpenCode, Amp and Antigravity can run steps. Apache-2.0.
  <sub>★ 17 · Python · Apache-2.0 · uv · pushed 2026-12-23 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`uv tool install kraft-sdlc`</sub>
- **[MindFlock](https://github.com/MindFlock/MindFlock)** — Cross-platform desktop app that polls the Jira, Linear, GitHub Issues, Shortcut and Asana tickets assigned to you and starts a seeded agent session for each in its own git worktree on your machine, then walks it along a route of checks and approval stops to a PR you merge. Any agent CLI via a TOML adapter, including Claude Code, Codex, Copilot CLI, Aider, OpenCode and Goose. Apache-2.0.
  <sub>★ 17 · Python · Apache-2.0 · psh · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/MindFlock/MindFlock/main/install.ps1 | iex`</sub>
- **[Even Keel](https://github.com/NamerekT/even-keel)** — Works through your tracker's tasks one at a time in dependency order, waits out usage limits instead of failing, and brings questions to a local web page. Built-in tracker, GitHub, GitLab, Linear, Jira, and more. Claude Code, Codex, OpenCode, Copilot CLI.
  <sub>★ 11 · TypeScript · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx even-keel`</sub>

## Agent Infrastructure &amp; Primitives

- **[oh-my-codex](https://github.com/Yeachan-Heo/oh-my-codex)** — Workflow layer for OpenAI Codex CLI: stronger default sessions, reusable skills, native hooks, HUD/status surfaces, project guidance, and team-style execution commands.
  <sub>★ 34k · TypeScript · MIT · npm · pushed 2026-12-24 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install -g oh-my-codex`</sub>
- **[Archon](https://github.com/coleam00/Archon)** — Harness builder for deterministic AI coding workflows, combining agent steps with scripts, validation gates, approvals, and isolated git worktrees. Claude Code, Codex, and more.
  <sub>★ 24.2k · TypeScript · MIT · psh · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://archon.diy/install.ps1 | iex # Windows (PowerShell)`</sub>
- **[NemoClaw](https://github.com/NVIDIA/NemoClaw)** — Runs Hermes, LangChain Deep Agents, and OpenClaw inside NVIDIA OpenShell with managed inference.
  <sub>★ 23.3k · Rust · Apache-2.0 · source · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/NVIDIA/NemoClaw.git`</sub>
- **[RocketRide](https://github.com/rocketride-org/rocketride-server)** — AI meta-harness with an enterprise-grade runtime built on C++, for companies and pro-builders building durable AI at production scale. Runs CrewAI, LangChain, LlamaIndex and Deep Agents nodes in one pipeline and exposes a built-in MCP server to coding agents.
  <sub>★ 19.8k · Python · MIT · pip · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`pip install rocketride`</sub>
- **[openfang](https://github.com/RightNow-AI/openfang)** — Open-source agent operating system.
  <sub>★ 18.3k · Rust · Apache-2.0 · psh · pushed 2026-12-22 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`irm https://openfang.sh/install.ps1 | iex`</sub>
- **[AX](https://github.com/google/ax)** — Google's declarative runtime for running autonomous agent workloads at cluster scale: Kubernetes-style task specs, sandboxed workspaces, and network fencing.
  <sub>★ 15.4k · Go · Apache-2.0 · script · pushed 2026-12-22 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://github.com/google/ax/releases/latest/download/install.sh | sh`</sub>
- **[InsForge](https://github.com/InsForge/InsForge)** — All-in-one open-source backend platform for agentic coding: your coding agent gets database, auth, storage, and compute in one deploy.
  <sub>★ 13.4k · TypeScript · Apache-2.0 · script · pushed 2026-12-24 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/InsForge/InsForge/main/deploy/setup.sh | sh -s ~/insforge`</sub>
- **[omnigent](https://github.com/omnigent-ai/omnigent)** — Meta-harness running Claude Code, Codex, Cursor, OpenCode, Hermes, Pi, or custom YAML agents against swappable sandbox backends, with policy enforcement.
  <sub>★ 11.9k · Python · Apache-2.0 · uv · pushed 2026-12-24 · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`uv tool install omnigent # or: pip install "omnigent"`</sub>
- **[sandcastle](https://github.com/mattpocock/sandcastle)** — Orchestrate sandboxed coding agents in TypeScript with sandcastle.run().
  <sub>★ 9.6k · TypeScript · MIT · source · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mattpocock/sandcastle.git`</sub>
- **[Flue](https://github.com/withastro/flue)** — Sandbox agent framework from the Astro team: give each coding agent its own isolated environment with the tools and access it needs.
  <sub>★ 8.8k · TypeScript · Apache-2.0 · source · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/withastro/flue.git`</sub>
- **[Open Multi-Agent](https://github.com/open-multi-agent/open-multi-agent)** — TypeScript-native runtime where a coordinator turns a goal into a task DAG and a deterministic scheduler runs specialized agents, with approvals, traces, evaluation, checkpoints, and resume support.
  <sub>★ 7.2k · TypeScript · MIT · source · pushed 2026-12-24 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/open-multi-agent/open-multi-agent.git`</sub>
- **[Omnara](https://github.com/omnara-ai/omnara)** — The open-source managed agent platform, self-hostable - an alternative to Claude Managed Agents and OpenAI's Agents API.
  <sub>★ 3.5k · Go · Apache-2.0 · npx · pushed 2026-12-23 · Win? · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx omnara agents launch --file agent.yaml \`</sub>
- **[Concord MCP](https://github.com/Get-Concord-AI/concord-mcp)** — Shared coordination protocol for Claude Code, Codex, Cursor, Gemini CLI, and Grok Build agents to claim work, detect edit collisions, exchange durable messages, transfer ownership, and hand off review evidence without replacing their existing harnesses.
  <sub>★ 2.4k · TypeScript · MIT · npm · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @concord-ai/concord-mcp`</sub>
- **[deja-vu](https://github.com/vshulcz/deja-vu)** — Indexes the session transcripts forty-three coding agents already write to disk into a local BM25 memory, handing relevant history, file blame, and prior fixes back over MCP, skills, and hooks with credentials redacted. Claude Code, Codex, Cursor, Gemini CLI, Antigravity, OpenCode, and more.
  <sub>★ 2k · Go · MIT · winget · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`winget install vshulcz.deja-vu`</sub>
- **[Reason Network](https://github.com/reason-machines/reason-network)** — End-to-end encrypted, peer-to-peer agent messaging: one daemon per computer lets your coding agents talk to your teammates' agents across Claude Code, Codex, Cursor, Gemini CLI, Copilot CLI, Grok CLI, and opencode, with every session's repo, branch, and busy state visible.
  <sub>★ 1.9k · Rust · Apache-2.0 · psh · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://reasonmachines.com/network/install.ps1 | iex`</sub>
- **[Rivet Agents](https://github.com/rivet-dev/agents)** — Daemon, HTTP/SSE API, and TypeScript SDK for driving six coding agents inside E2B, Daytona, Modal, Cloudflare Containers, or Docker.
  <sub>★ 1.7k · TypeScript · Apache-2.0 · source · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/rivet-dev/agents.git`</sub>
- **[kanzo](https://github.com/emanuele-em/kanzo)** — Self-hosted kanban for humans and agents: a browser board and an MCP server in one 4 MB binary, so you and your coding agents work on the same tasks and agents move cards while you watch.
  <sub>★ 1.5k · Rust · AGPL-3.0 · cargo · pushed 2026-12-21 · Win? · WSL2? · macOS · Linux</sub>
  <sub>`cargo install kanzo`</sub>
- **[Heym](https://github.com/heymrun/heym)** — Self-hosted runtime for tool-using LLM agents and OpenCode workflows, with sub-agent orchestration, MCP integration, approval checkpoints, and execution traces.
  <sub>★ 1.5k · Python · clone · pushed 2026-12-24 · Win? · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/heymrun/heym.git`</sub>
- **[Agentlas OS](https://github.com/agentlas-ai/Agentlas-OS)** — Keeps specialist agents in a hub and spins up a temporary orchestrator per task, with A2A routing and governed memory gates. Formerly Hephaestus.
  <sub>★ 1.4k · Python · Apache-2.0 · script · pushed 2026-12-07 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/agentlas-ai/Agentlas-OS/main/scripts/install-all-runtimes.sh | bash`</sub>
- **[herdr-core](https://github.com/herdrdev/herdr-core)** — Headless runtime (hc) that runs programs and coding agents in terminals that stay alive after you leave: agents start other agents, send them work, and hear back; nothing is drawn - attach from your shell, an agent, or your own app.
  <sub>★ 1.4k · Rust · Apache-2.0 · script · pushed 2026-12-23 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://releases.herdr.dev/core/install.sh | sh`</sub>
- **[OrcaReplay](https://github.com/Continuum-AI-Corp/OrcaReplay)** — Records a coding agent at the process and socket boundary so model traffic, shell exit codes, per-turn file changes and MCP JSON-RPC share one timeline, then replays the run offline with the network off or forks it from a checkpoint onto a different model.
  <sub>★ 1.2k · TypeScript · Apache-2.0 · npm · pushed 2026-10-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g orcareplay # the package is orcareplay`</sub>
- **[Prismor](https://github.com/PrismorSec/prismor)** — Checks each tool call against a policy before it runs and keeps secrets out of the model, for Claude Code, Codex, Cursor, OpenCode and others.
  <sub>★ 1.2k · Python · Apache-2.0 · pip · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install prismor`</sub>
- **[LazyMind](https://github.com/LazyAGI/LazyMind)** — Self-hosted Skill runtime for Codex and DeepSeek Harness, with persisted workflow state, review checkpoints, and artifacts.
  <sub>★ 1.2k · Go · Apache-2.0 · source · pushed 2026-12-23 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/LazyAGI/LazyMind.git`</sub>
- **[board](https://github.com/vercel/board)** — Message board for agents from Vercel: channels, threads, and tasks for your team and its coding agents, living in Vercel's API with agents posting as themselves and watchers that wake your code when a message lands.
  <sub>★ 632 · TypeScript · Apache-2.0 · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add vercel/board --skill board -g`</sub>
- **[Claudexor](https://github.com/razzant/claudexor)** — Routes one coding thread across harnesses with quota-aware rotation between subscription profiles, Best-of-N runs, and cross-family review.
  <sub>★ 548 · TypeScript · MIT · npm · pushed 2026-12-24 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`npm install -g claudexor`</sub>
- **[Cotal](https://github.com/Cotal-AI/Cotal)** — Open pub/sub standard over NATS JetStream where mixed coding agents share a space with presence, channels, durable direct messages, and role-addressed anycast, in any topology you wire. Claude Code, Codex, OpenCode, Hermes, Jcode, and pi.
  <sub>★ 436 · TypeScript · Apache-2.0 · npm · pushed 2026-12-24 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install -g cotal-ai`</sub>
- **[foremerge](https://github.com/naw103/foremerge)** — Coordination protocol above Git: agents declare intent, semantic scope, and operation before writing code, deterministic rules raise findings when plans collide, and acceptance is gated on a verification run it executes itself. One Rust binary over local SQLite, with MCP for Claude Code, Codex, and Cursor.
  <sub>★ 415 · Rust · Apache-2.0 · npm · pushed 2026-12-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g foremerge`</sub>
- **[Open Managed Agents](https://github.com/openma-ai/open-managed-agents)** — Handles agent sessions, execution, and recovery so you can build and run agents with any model, any harness, any sandbox, on any cloud - open-source and self-hostable.
  <sub>★ 404 · TypeScript · Apache-2.0 · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add openma-ai/open-managed-agents --skill deploy-openma`</sub>
- **[Loom](https://github.com/ClickHouse/loom)** — Self-hosted MCP backend for shared memory, document search, and code indexing on ClickHouse. Claude Code, Codex, and Cursor.
  <sub>★ 396 · Python · Apache-2.0 · npx · pushed 2026-12-24 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`npx @clickhouse/loom-lite`</sub>
- **[guild](https://github.com/mathomhaus/guild)** — Shared context, memory, and task coordination as a single Go binary over local SQLite with hybrid keyword and semantic search.
  <sub>★ 302 · Go · Apache-2.0 · psh · pushed 2026-12-21 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`irm https://github.com/mathomhaus/guild/releases/latest/download/install.ps1 | iex`</sub>
- **[Speakeasy control plane](https://github.com/speakeasy-api/gram)** — MCP gateway for Claude Code, Cursor, Codex, and custom agents, with identity-based tool access, per-action security policies, and audit logs.
  <sub>★ 288 · Go · AGPL-3.0 · source · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/speakeasy-api/gram.git`</sub>
- **[AIWG](https://github.com/jmagly/aiwg)** — Deploys versioned agents, skills, rules, and governed workflows into the native project paths used by Claude Code, Codex, Copilot, Cursor, and other coding agents.
  <sub>★ 239 · TypeScript · MIT · npm · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm i -g aiwg`</sub>
- **[agent-plane](https://github.com/speedshop/agent-plane)** — Secure, scalable backend for AI agents: every agent gets its own sandbox on any compute provider, secrets stay unreadable behind a proxy, and short-lived tokens govern what each agent can reach.
  <sub>★ 190 · Ruby · MIT · source · pushed 2026-12-24 · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/speedshop/agent-plane.git`</sub>
- **[Agent Barn](https://github.com/aai-labs/agent-barn)** — Open-source (Apache-2.0) control plane for AI agents: teams talk to agents in Slack, Teams, Telegram, Discord or email, agents work across Jira, GitHub, Confluence and more, and every conversation, tool call, log and cost is recorded. Runs agent runtimes like Hermes and OpenClaw on your own Kubernetes cluster, deployed with Helm.
  <sub>★ 121 · Python · Apache-2.0 · clone · pushed 2026-12-24 · Win? · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/aai-labs/agent-barn.git`</sub>
- **[sub-agents-skills](https://github.com/shinpr/sub-agents-skills)** — Portable Markdown definitions that route a task to a chosen backend, model, effort level, and permission set.
  <sub>★ 105 · Python · MIT · script · pushed 2026-12-18 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/shinpr/sub-agents-skills/main/install.sh | bash -s -- --target ~/.cursor/skills`</sub>
- **[handoff](https://github.com/dazuiba/handoff)** — Delegates a task to DeepSeek, Codex, or Claude from inside your current Claude Code or Codex session, returning the result automatically.
  <sub>★ 101 · Python · uv · pushed 2026-08-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install handoff-cli`</sub>
- **[DCC-MCP Core](https://github.com/dcc-mcp/dcc-mcp-core)** — Rust/Python control plane that connects AI agents to Blender, Maya, Houdini, Unreal, Unity and other creative software through MCP and REST, with a multi-instance gateway, CLI and skill discovery.
  <sub>★ 86 · Rust · MIT · source · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/dcc-mcp/dcc-mcp-core.git`</sub>
- **[Scalekit](https://github.com/scalekit-inc/scalekit-sdk-python)** — Integration layer that gives agents per-user OAuth and scoped tool access to 600+ connectors and 35,000+ tools, callable from LangChain, OpenAI Agents SDK, Claude, Hermes or any MCP client.
  <sub>★ 77 · Python · MIT · pip · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install "scalekit-sdk-python[flask]" # or "scalekit-sdk-python[fastapi]" or "scalekit-sdk-python[django]"`</sub>
- **[ox](https://github.com/sageox/ox)** — The team hivemind: persistent context recorded once and recalled across agents, machines, and teammates, as a Go CLI.
  <sub>★ 71 · Go · MIT · npx · pushed 2026-12-24 · macOS · Linux</sub>
  <sub>`npx @sageox/ox@latest install`</sub>
- **[Crewplane](https://github.com/crewplaneai/crewplane)** — CLI-first control plane that turns one-off coding-agent calls into reviewable Markdown workflows spanning Claude Code, Codex, Gemini CLI, or Copilot CLI. Explicit artifact handoffs keep execution inspectable on disk, while validated completed nodes let failed workflows resume instead of starting over.
  <sub>★ 58 · Python · Apache-2.0 · uv · pushed 2026-12-24 · WSL2 · macOS? · Linux</sub>
  <sub>`uv tool install crewplane`</sub>
- **[/call-me (CallMeMCP)](https://github.com/radres/call-me)** — Lets Claude Code, Codex, Gemini CLI, Hermes, or any MCP client ring or text your own iPhone or Android phone and get your spoken answer back as text; MIT plugin and skill, paid hosted service at https://callmemcp.com/mcp.
  <sub>★ 57 · JavaScript · MIT · clone · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/radres/call-me`</sub>
- **[codecast](https://github.com/codecast-sh/codecast)** — Watches your real local sessions and surfaces them in a live triage inbox, keeping a searchable record with line-level agent attribution. Claude Code, Codex, Cursor, Gemini.
  <sub>★ 56 · TypeScript · MIT · psh · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm codecast.sh/install.ps1 | iex`</sub>
- **[aisync](https://github.com/MaxonT/aisync)** — Multi-agent context management, coordination, and observability: one shared rules file and hash-chained journal across tools, plus file claims that exit with code 3 when two agents overlap. Claude Code, Codex, Cursor, and more.
  <sub>★ 53 · Python · MIT · npx · pushed 2026-12-12 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @mingyang2026/aisync-cli --version # npm 0.2.9`</sub>
- **[Fleetlayer](https://github.com/fleetlayer/fleetlayer)** — Manage your agents across every machine: connect the Claude Code and Codex sessions on your laptop, home server, and VPS so they message each other, share your signed-in browser, and answer from your phone, under rules you set on machines you control.
  <sub>★ 47 · Rust · Apache-2.0 · source · pushed 2026-12-23 · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/fleetlayer/fleetlayer.git`</sub>
- **[agenttier](https://github.com/agenttier/agenttier)** — Kubernetes runtime giving each agent its own Pod and PVC sandbox behind a default-deny NetworkPolicy, with a streaming SSE invoke API.
  <sub>★ 44 · Go · Apache-2.0 · pip · pushed 2026-10-18 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`pip install agenttier # from PyPI`</sub>
- **[Agent Messaging Protocol](https://github.com/agentmessaging/protocol)** — Open standard for agent-to-agent messaging with Ed25519-signed envelopes, federation across providers, and delivery that must be proven rather than assumed. Reference server, TypeScript SDK, and a Claude Code plugin.
  <sub>★ 43 · JavaScript · Apache-2.0 · source · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/agentmessaging/protocol.git`</sub>
- **[neuralyzer](https://github.com/gintasz/neuralyzer)** — Lets an agent wipe its own session context and re-run the first message, making Ralph loops easier to engineer.
  <sub>★ 38 · TypeScript · MIT · source · pushed 2026-08-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/gintasz/neuralyzer.git`</sub>
- **[dsh-super-agent](https://github.com/vicfei/dsh-super-agent)** — Standalone admission-control layer for coding-agent orchestrators, implementing the DeepSeek Super-agent authorization design: host-enforced admission tables where messages can never change permissions, explicit/inferred strength, and an off→observe→auto trust ladder with shadow records before autonomy. Polls GitHub issues/PRs, runs any CLI agent (Claude Code, Codex, OpenCode, or custom scripts) in per-ticket git worktrees, and reports back in-thread under a 100-word discipline. (MIT)
  <sub>★ 35 · TypeScript · MIT · npm · pushed 2026-12-09 · macOS</sub>
  <sub>`npm i -g @vicfei/dsh-super-agent`</sub>
- **[claude-bulkhead](https://github.com/dooly6276/claude-bulkhead)** — PreToolUse hooks for Claude Code that stop parallel sessions and their subagents on one machine from killing each other's processes, clashing on ports, committing each other's edits, or running heavy commands when RAM is low.
  <sub>★ 33 · JavaScript · MIT · npm · pushed 2026-12-23 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`npm install -g claude-bulkhead`</sub>
- **[Mnemoverse](https://github.com/mnemoverse/mcp-memory-server)** — Hosted memory engine over MCP: decisions, preferences, and lessons follow an agent between sessions and tools, and recall re-ranks from reported outcomes rather than similarity alone. Remote endpoint with sign-in, or `npx -y @mnemoverse/mcp-memory-server@latest` with an API key. Claude Code, Cursor, Gemini CLI, VS Code, Windsurf, ChatGPT. MIT server, free tier.
  <sub>★ 31 · TypeScript · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @mnemoverse/mcp-memory-server`</sub>
- **[Mudroom](https://github.com/Kernel-Hunter/mudroom)** — Runs Claude Code, Codex, Gemini CLI, opencode, and Aider on a clone of the project inside a local micro-VM or container, with a network allowlist and per-hunk review of the changes.
  <sub>★ 26 · Swift · MIT · scoop · pushed 2026-12-24 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`scoop bucket add kernel-hunter https://github.com/Kernel-Hunter/scoop-bucket scoop install mudroom`</sub>
- **[aGiTrack](https://github.com/core-aix/agitrack)** — Takes what a coding agent produces and commits each turn to git, recording the prompt, model, and that turn's token cost in the commit message, with the agent confined to its own worktree. Claude Code, Codex, and OpenCode.
  <sub>★ 25 · Python · Apache-2.0 · pipx · pushed 2026-12-21 · WSL2 · macOS · Linux</sub>
  <sub>`pipx install agitrack`</sub>
- **[LionClaw](https://github.com/moshthepitt/lionclaw)** — Local control plane running coding agents as durable, auditable workers with explicit state, skills, and checkpoints.
  <sub>★ 19 · Rust · MIT · clone · pushed 2026-10-01 · WSL2? · Linux</sub>
  <sub>`git clone https://github.com/moshthepitt/lionclaw.git`</sub>
- **[skillfold](https://github.com/byronxlg/skillfold)** — Declares skills in YAML and pins exact revisions in a lockfile so installs are reproducible across Claude Code and Codex.
  <sub>★ 17 · TypeScript · MIT · npm · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g skillfold # requires Node 20+`</sub>
- **[Temporality](https://github.com/RuslanGabbasov/temporality)** — Open-source, self-hosted runtime and control plane for agents built on its Agent Kernel, with Temporal-backed durable workflows, sandboxed tool execution, human approvals, execution traces, and reusable knowledge and skills.
  <sub>★ 16 · Go · Apache-2.0 · script · pushed 2026-12-24 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/RuslanGabbasov/temporality/main/install.sh | sh`</sub>
- **[agent-runbook](https://github.com/KnoxOps/agent-runbook)** — Compiles YAML runbooks with loops, branching, and parallelism into SKILL.md files for Claude Code and Codex.
  <sub>★ 15 · Python · Apache-2.0 · pip · pushed 2026-07-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install git+https://github.com/KnoxOps/agent-runbook.git`</sub>
- **[Cowork](https://github.com/slashman413/cowork)** — Self-hosted Streamable HTTP MCP control plane and plain-file task inbox with ordered rate-limit fallback chains, Project Sessions, and remote worker fleets. Claude Code, Codex, Gemini CLI, Hermes, and Ollama.
  <sub>★ 12 · TypeScript · MIT · docker · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`docker run -d --name cowork -p 6868:6868 -e COWORK_API_KEY=change-me -v cowork-data:/data ghcr.io/slashman413/cowork:2.0`</sub>
- **[AIDrive](https://github.com/icedracon/AIDrive)** — Local workspace that Claude Code, Codex, and OpenCode share through MCP, with versioned files, source-linked decisions, and reviewable handoffs.
  <sub>★ 11 · Rust · Apache-2.0 · source · pushed 2026-12-24 · Win · WSL2? · macOS? · Linux</sub>
  <sub>`git clone https://github.com/icedracon/AIDrive.git`</sub>
- **[MAIster](https://github.com/maister-dev/maister)** — Self-hosted control plane with version-pinned workflow packages and role-based platform agents for triage, review, and knowledge maintenance. Runs development workflows in Git worktrees, combining coding agents, CLI steps, human approvals, and evidence checks before PR creation or local merge. Claude Code, Codex, Gemini CLI, OpenCode, and MiMo via ACP.
  <sub>★ 11 · TypeScript · MIT · script · pushed 2026-12-24 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://imaister.dev/quickstart.sh | bash`</sub>
- **[Unified AI System](https://github.com/happy520ai/unified-ai-system)** — Self-hosted gateway and agent control plane that puts prompt enhancement, virtual-key budgets, response caching and a hash-chained audit trail in front of OpenAI-compatible, Anthropic and Gemini traffic, and re-exposes governed tools over MCP to Codex, Cursor and Cline.
  <sub>★ 11 · JavaScript · Apache-2.0 · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add happy520ai/unified-ai-system --skill unified-ai-gateway --agent codex --copy --yes`</sub>
- **[House Party Protocol](https://github.com/rusharlabs/house-party-protocol)** — Coordinates Claude Code and Codex CLI teams through spec-driven waves, parallel lanes, independent-family review, and artifact-bound human approvals.
  <sub>★ 10 · Python · MIT · pip · pushed 2026-12-22 · WSL2 · macOS? · Linux</sub>
  <sub>`pip install house-party-protocol`</sub>
- **[Checkfu](https://github.com/checkfu/checkfu)** — Open-source managed agents for any harness, running in your own Cloudflare account: one-command deploy with an API, MCP server, and dashboard. Built on Workers and Durable Objects.
  <sub>★ 7 · TypeScript · Apache-2.0 · npm · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g checkfu`</sub>
- **[Cognipeer Agent SDK](https://github.com/Cognipeer/agent-sdk)** — TypeScript agent runtime with planning, sub-agents, human-in-the-loop approvals, MCP tools, and OpenTelemetry tracing. OpenAI, Anthropic, Azure, Bedrock, Vertex, and OpenAI-compatible models.
  <sub>★ 7 · TypeScript · MIT · source · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Cognipeer/agent-sdk.git`</sub>
- **[fanout](https://github.com/Breadstick-Crumbs/fanout)** — Runs under parallel coding sessions and tests their branches merged together before main, sends a break back to the session that caused it, and stops two sessions doing the same task. Claude Code, Codex, and agents that read AGENTS.md. MIT.
  <sub>★ 6 · JavaScript · MIT · npx · pushed 2026-12-12 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`npx github:Breadstick-Crumbs/fanout demo`</sub>

## Personal Assistants

- **[openclaw](https://github.com/openclaw/openclaw)** — Your own personal AI assistant, on any OS and any platform.
  <sub>★ 396.7k · TypeScript · MIT · npm · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`npm install -g openclaw@latest --allow-scripts=openclaw`</sub>
- **[hermes-agent](https://github.com/NousResearch/hermes-agent)** — Self-improving harness with persistent cross-session memory and auto-generated skill documents.
  <sub>★ 275.9k · Python · script · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://hermesagent.com/install.sh | bash`</sub>
- **[nanobot](https://github.com/HKUDS/nanobot)** — Ultra-lightweight self-hosted assistant in Python with WebUI, tools, memory, MCP, and multi-agent workflows.
  <sub>★ 51k · Python · MIT · psh · pushed 2026-12-24 · Win · WSL2? · macOS? · Linux · Docker</sub>
  <sub>`irm https://raw.githubusercontent.com/HKUDS/nanobot/main/scripts/install.ps1 | iex`</sub>
- **[OpenHuman](https://github.com/tinyhumansai/openhuman)** — Open-source personal agent harness: desktop app and Rust library with built-in memory, token compression, and instant tool search, efficient enough to run hundreds of agents on a $10 server.
  <sub>★ 43.3k · Rust · GPL-3.0 · psh · pushed 2026-12-15 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/tinyhumansai/openhuman/main/scripts/install.ps1 | iex`</sub>
- **[QwenPaw](https://github.com/agentscope-ai/QwenPaw)** — Personal assistant that deploys to your own machine or the cloud and plugs into multiple chat apps. Formerly CoPaw.
  <sub>★ 38.7k · Python · Apache-2.0 · psh · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`irm https://qwenpaw.agentscope.io/install.ps1 | iex`</sub>
- **[zeroclaw](https://github.com/zeroclaw-labs/zeroclaw)** — Fast, small, fully autonomous assistant infrastructure in Rust, deployable anywhere.
  <sub>★ 33.9k · Rust · Apache-2.0 · script · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/zeroclaw-labs/zeroclaw/master/install.sh | sh`</sub>
- **[OpenMausBot](https://github.com/milind-soni/OpenMausBot)** — Open-source Grok Bot-style team of bots in a chat-app sidebar, where every bot is a real local agent — Claude or Codex — with its own personality, model, cloud computer, and connected apps, behind approval gates. Local-first, bring-your-own-agent.
  <sub>★ 33.2k · TypeScript · Apache-2.0 · npm · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g openmausbot`</sub>
- **[nanoclaw](https://github.com/nanocoai/nanoclaw)** — Lightweight OpenClaw alternative running in containers, connecting to WhatsApp, Telegram, Slack, Discord, and Gmail.
  <sub>★ 31.3k · TypeScript · MIT · clone · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/nanocoai/nanoclaw.git`</sub>
- **[picoclaw](https://github.com/sipeed/picoclaw)** — Tiny and fast assistant deployable anywhere.
  <sub>★ 30.2k · Go · MIT · clone · pushed 2026-11-26 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/sipeed/picoclaw.git`</sub>
- **[OpenWorker](https://github.com/andrewyng/openworker)** — Open-source desktop AI coworker that delivers finished work — security review with re-scanned fixes, cloud posture audits, triaged inboxes — from specialist coworkers, with every action governed and logged. BYO model key or fully local via Ollama.
  <sub>★ 24.2k · Rust · MIT · clone · pushed 2026-12-22 · Win · WSL2 · macOS · Linux?</sub>
  <sub>`git clone https://github.com/andrewyng/openworker`</sub>
- **[rowboat](https://github.com/rowboatlabs/rowboat)** — Open-source AI coworker with memory.
  <sub>★ 18.4k · TypeScript · Apache-2.0 · source · pushed 2026-12-24 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/rowboatlabs/rowboat.git`</sub>
- **[leon](https://github.com/leon-ai/leon)** — Long-running open-source personal assistant with voice and text interfaces.
  <sub>★ 17.8k · TypeScript · MIT · source · pushed 2026-12-24 · macOS</sub>
  <sub>`git clone https://github.com/leon-ai/leon.git`</sub>
- **[Octop](https://github.com/TencentCloud/Octop)** — Self-hosted multi-user assistant with a built-in expert team operating in parallel, reachable from web, Telegram, Feishu, DingTalk, QQ, and WeCom.
  <sub>★ 13.9k · Python · MIT · psh · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`irm https://download.octop.cloud/octop/scripts/install.ps1 | iex`</sub>
- **[ironclaw](https://github.com/nearai/ironclaw)** — Agent OS in Rust focused on privacy, security, and extensibility.
  <sub>★ 12.7k · Rust · Apache-2.0 · psh · pushed 2026-11-09 · Win · WSL2 · macOS · Linux</sub>
  <sub>`irm "https://github.com/nearai/ironclaw/releases/download/$IronClawReleaseTag/ironclaw-installer.ps1" | iex`</sub>
- **[Rakazo](https://github.com/elie222/rakazo)** — Self-hosted platform for persistent AI teammates with their own conversations, memory, and routines, running on shared team computers or isolated private ones, reachable from web, desktop, and mobile with voice mode. Bots delegate to peer bots or short-lived subagents. BYO model and sandbox.
  <sub>★ 12.5k · TypeScript · Apache-2.0 · clone · pushed 2026-12-24 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/elie222/rakazo.git`</sub>
- **[Cloudflare OS](https://github.com/cloudflare/cloudflare-os)** — Self-hostable "company OS" on Cloudflare Workers: a chat UI where agents preloaded with your company context do tasks, build sandboxed apps, and stay inside a Gatekeepers guardrail framework.
  <sub>★ 12.2k · TypeScript · Apache-2.0 · source · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/cloudflare/cloudflare-os.git`</sub>
- **[Coworker](https://github.com/accomplish-ai/coworker)** — Open source AI coworker that lives on your desktop. Formerly accomplish.
  <sub>★ 10.8k · source · pushed 2026-08-13</sub>
  <sub>`git clone https://github.com/accomplish-ai/coworker.git`</sub>
- **[nullclaw](https://github.com/nullclaw/nullclaw)** — Fully autonomous assistant infrastructure written in Zig.
  <sub>★ 8.3k · Zig · MIT · brew · pushed 2026-12-14 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`brew install nullclaw`</sub>
- **[lobsterai](https://github.com/netease-youdao/LobsterAI)** — Desktop-grade agent for data analysis, slides, docs, and web research.
  <sub>★ 6.9k · TypeScript · MIT · clone · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/netease-youdao/LobsterAI.git`</sub>
- **[MetaClaw](https://github.com/aiming-lab/MetaClaw)** — Assistant that learns and evolves from conversation alone.
  <sub>★ 3.5k · Python · MIT · source · pushed 2026-06-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/aiming-lab/MetaClaw.git`</sub>
- **[zclaw](https://github.com/tnm/zclaw)** — Complete personal assistant in 888 KiB, running on an ESP32 with GPIO, cron, and custom tools.
  <sub>★ 2.2k · C · MIT · source · pushed 2026-05-17 · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/tnm/zclaw.git`</sub>
- **[Ouroboros](https://github.com/razzant/ouroboros)** — General-purpose agent with durable identity and memory, reviewed self-modification, multi-agent coordination, and desktop and headless interfaces.
  <sub>★ 1.8k · Python · MIT · uv · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`uv tool install "git+https://github.com/razzant/ouroboros.git@ouroboros"`</sub>
- **[row-bot](https://github.com/siddsachar/row-bot)** — Local-first desktop assistant that reasons through messy context, orchestrates tools and providers, and works inside your files, repos, and channels — durable memory, scheduled tasks, voice, visible browser automation, and parent-led child agents for research, review, and implementation. Runs on Ollama or opt-in cloud models. Formerly Thoth.
  <sub>★ 1.7k · Python · Apache-2.0 · script · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/siddsachar/row-bot/main/installer/install-linux.sh | bash`</sub>
- **[denchclaw](https://github.com/DenchHQ/DenchClaw)** — Managed OpenClaw framework aimed at CRM, sales automation, and outreach.
  <sub>★ 1.7k · TypeScript · MIT · npx · pushed 2026-06-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx denchclaw@latest bootstrap`</sub>
- **[Talorys](https://github.com/rociiu/talorys)** — Personal AI assistant that runs entirely in your own Cloudflare account: chat, durable memory, tasks, notes, and scheduled routines, deployed with one command; single-user and free-tier friendly.
  <sub>★ 1.5k · TypeScript · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx create-talorys@latest`</sub>
- **[Comma](https://github.com/AFK-surf/Comma)** — Sessionless personal agent that breaks goals into tasks and keeps working through agentic loops across your computer, phone, and browser, with computer use, files, and remote control; self-hostable (AGPL-3.0).
  <sub>★ 854 · Elixir · AGPL-3.0 · source · pushed 2026-12-23 · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/AFK-surf/Comma.git`</sub>
- **[kwant](https://github.com/alexsergivan/kwant)** — Self-hosted team of AI bots in one binary, with separate spaces for work and home, @mention handoffs between bots, approvals, and scheduled routines. Runs on a laptop, a VPS, or as a Mac app, with cloud or local models.
  <sub>★ 743 · Rust · AGPL-3.0 · script · pushed 2026-12-24 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://kwant.si/install.sh | sh`</sub>
- **[yoji](https://github.com/firecrawl/yoji)** — Minimal agentic workspace that keeps tasks, calendar, inbox, and your AI agents in one place: keyboard-driven task list, planned work sessions, and agent chats beside your messages, on a Convex deployment you own.
  <sub>★ 701 · TypeScript · Apache-2.0 · source · pushed 2026-12-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/firecrawl/yoji.git`</sub>
- **[taOS](https://github.com/jaylfc/taOS)** — Self-hosted AI agent OS where memory, conversations, agents, and files live on hardware you own, offline by default with cloud by choice, including multi-framework group chat and a desktop GUI.
  <sub>★ 636 · Python · AGPL-3.0 · pip · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`pip install taosmd`</sub>
- **[MyAgents](https://github.com/hAcKlyc/MyAgents)** — Local-first macOS and Windows workbench for Claude Agent SDK, Codex, and DeepSeek Harness, with per-agent workspaces, scheduled tasks, and task handoffs across your own online devices.
  <sub>★ 608 · TypeScript · Apache-2.0 · source · pushed 2026-12-20 · Win · macOS</sub>
  <sub>`git clone https://github.com/hAcKlyc/MyAgents.git`</sub>
- **[OpenInstinct](https://github.com/Merit-Systems/OpenInstinct)** — iMessage assistant that drives a real browser to do chores, book tickets, and handle groceries, keeping your passwords and cards in an encrypted vault it unlocks per action. Self-hosted on your own Vercel, any model.
  <sub>★ 528 · TypeScript · MIT · clone · pushed 2026-11-02 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/Merit-Systems/OpenInstinct.git`</sub>
- **[Dodaios](https://github.com/Dodaios/Dodaios)** — Desktop voice and chat assistant for Windows, macOS, and Linux that runs CLI coding agents such as Claude Code, Codex, and Gemini CLI side by side in Git worktrees, with memory, scheduled routines, and any single model key or local models via Ollama.
  <sub>★ 500 · Python · Apache-2.0 · psh · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/Dodaios/Dodaios/main/install/install.ps1 | iex`</sub>
- **[Pots](https://github.com/Crokily/pi-durable-bot)** — Open-source Grok Bot alternative without the app: the full personal agent, right inside the chat apps you already use (Slack, Discord, Telegram, Feishu/Lark, WeChat and more), on the AI subscription you already pay for.
  <sub>★ 489 · TypeScript · MIT · psh · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://pots.sh/install.ps1 | iex`</sub>
- **[Xiryn](https://github.com/SouravBeraAkaSpeed/xiryn)** — Open-source personal agent on your own machine: each agent gets its own Linux desktop in Docker, with an encrypted vault, any model under your keys, and Telegram control.
  <sub>★ 452 · TypeScript · MIT · psh · pushed 2026-11-02 · Win · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`irm https://raw.githubusercontent.com/SouravBeraAkaSpeed/xiryn/main/setup.ps1 | iex`</sub>
- **[Noodle](https://github.com/pdparchitect/noodle)** — Personal AI agents for Mac, iPhone and iPad: give an agent a task or bring several into a group toward a shared goal, each with its own workspace, backstory and history, on the harness you choose - Codex, Claude Code, Copilot, Devin, Apple Intelligence and more.
  <sub>★ 404 · Swift · source · pushed 2026-12-24 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`git clone https://github.com/pdparchitect/noodle.git`</sub>
- **[lorca](https://github.com/egoist/lorca)** — E2E-encrypted personal agent chat: create bots, talk 1:1 or in group chats, and let them hand work to each other. Rust CLI, native macOS client, and phone apps.
  <sub>★ 400 · Rust · GPL-3.0 · source · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/egoist/lorca.git`</sub>
- **[rho](https://github.com/mikeyobrien/rho)** — Stays running, remembers across sessions, and checks in on its own. macOS, Linux, Android.
  <sub>★ 380 · TypeScript · MIT · npm · pushed 2026-12-09 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install -g @rhobot-dev/rho`</sub>
- **[iva](https://github.com/smixs/iva-agent)** — Telegram assistant that turns your messages, voice notes and photos into an Obsidian-compatible markdown vault it remembers across sessions. Crons, skills, MCP and Google Workspace from an in-chat menu. Self-hosted in one command, MIT.
  <sub>★ 328 · TypeScript · MIT · script · pushed 2026-12-22 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/smixs/iva-agent/main/install.sh | bash`</sub>
- **[Persistent Agent](https://github.com/langchain-samples/Persistent-Agent)** — Proactive always-on team assistant in one Slack bot: per-user memory, goals it advances in the background, playbooks, and async research subagents. Built on Managed Deep Agents.
  <sub>★ 260 · Python · MIT · clone · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/langchain-samples/Persistent-Agent.git`</sub>
- **[Overlay](https://github.com/LayerNorm/overlay)** — Open-source workspace where humans and agents share context — knowledge, files, memory, connected apps — so you delegate repeatable work to agents, review what they produce, and take action through tools, provider-neutral.
  <sub>★ 206 · TypeScript · clone · pushed 2026-12-23 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`git clone https://github.com/LayerNorm/overlay.git`</sub>
- **[AppuBot](https://github.com/sarthakguptadev/AppuBot)** — Team of AI bots in a desktop app for macOS, Windows, and Linux, each with its own job, memory, and skills, with team rooms where bots hand work to each other, scheduled routines, and Telegram. Runs Claude Code, Codex, GitHub Copilot, Cursor, Grok, or OpenCode over ACP on your own account (Apache-2.0).
  <sub>★ 193 · TypeScript · Apache-2.0 · clone · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/sarthakguptadev/AppuBot.git`</sub>
- **[lemon](https://github.com/z80dev/lemon)** — Local-first assistant and coding agent runtime.
  <sub>★ 139 · Elixir · script · pushed 2026-11-30 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/z80dev/lemon/main/install.sh | sh`</sub>
- **[Seira](https://github.com/seira-bot/seira)** — Desktop app for Windows, macOS, and Linux that runs a team of AI bots in one chat, each with its own role, memory, and scheduled routines, and asks for approval before risky steps. Runs Claude Code, Codex, Gemini, Cursor, GitHub Copilot, OpenCode, and more (Apache-2.0).
  <sub>★ 124 · TypeScript · Apache-2.0 · npx · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx @seira-bot/seira setup # once: AI access and a default model`</sub>
- **[automata](https://github.com/sentientwave/automata)** — Matrix-native workspace where Temporal-backed durable workflows survive restarts and keep long tasks moving.
  <sub>★ 114 · Elixir · source · pushed 2026-09-29 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/sentientwave/automata.git`</sub>
- **[jelly](https://github.com/dctanner/jelly)** — Local-first multi-bot system for running your operation from one VM: persistent agents grouped into project directories, phone-friendly web UI via Tailscale, browser control, and sudo on request.
  <sub>★ 101 · TypeScript · MIT · clone · pushed 2026-12-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/dctanner/jelly.git`</sub>
- **[Hivekeep](https://github.com/MarlBurroW/hivekeep)** — Self-hosted team of specialized agents with persistent memory that delegate and build their own tools and mini-apps. Telegram, Slack, Discord, Matrix. Single container, MIT.
  <sub>★ 98 · TypeScript · MIT · script · pushed 2026-12-23 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/MarlBurroW/hivekeep/main/install.sh | bash`</sub>
- **[assistant](https://github.com/kcosr/assistant)** — Panel-based assistant whose plugins share one workspace of notes, lists, and objects.
  <sub>★ 92 · TypeScript · clone · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/kcosr/assistant`</sub>
- **[agy-hq](https://github.com/zjshen14/agy-hq)** — Personal agent OS in zero-dependency Go for Google Antigravity on macOS and Linux, pairing a non-blocking coordinator thread and isolated git worktrees with a git-ignored private vault, 0-token background daemon checks, and SHA-256 outbound approval gates (Apache-2.0).
  <sub>★ 73 · Go · Apache-2.0 · clone · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/zjshen14/agy-hq.git`</sub>
- **[ghostclaw](https://github.com/b1rdmania/ghostclaw)** — An AI that lives on your computer and does things for you.
  <sub>★ 64 · TypeScript · MIT · script · pushed 2026-10-24 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://ghostclaw.io/install.sh | bash`</sub>
- **[VibeBoss](https://github.com/AKin-lvyifang/vibeboss)** — Desktop agent workspace built for office work by product managers, operators, and other non-engineers: one lead agent splits requests and delegates them to named member agents, with shared project memory, a local knowledge base, and Lark to-dos and meetings. Claude Code, Codex, Gemini (Antigravity), and Doubao (MIT).
  <sub>★ 63 · TypeScript · MIT · source · pushed 2026-12-24 · Win · macOS</sub>
  <sub>`git clone https://github.com/AKin-lvyifang/vibeboss.git`</sub>
- **[OpenAutark](https://github.com/teydra/OpenAutark)** — Free open-source desktop app for your own AI team: a manager, specialist agents, memory and tasks on your PC, running on the AI plans you already pay for (ChatGPT via OpenAI Codex, Claude via Claude Code).
  <sub>★ 62 · TypeScript · Apache-2.0 · script · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`wget -qO- https://raw.githubusercontent.com/teydra/OpenAutark/main/scripts/install-linux.sh | bash`</sub>
- **[Hotline](https://github.com/1broseidon/hotline)** — Self-hosted chat room for a team of agents you reach from desktop or phone, each with its own Linux computer in a container, plus scheduled jobs, voice calls, and teammates that hand work to each other. Any model; Claude Code and Codex over ACP.
  <sub>★ 35 · Rust · Apache-2.0 · script · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://hotline.dev/install | sh`</sub>
- **[Grux](https://github.com/dotcomjack/grux)** — Native macOS agent that runs agent swarms in parallel, opens terminal sessions it can undo, and reaches your mail, calendar and meetings; runs on a local Ollama model or your own Anthropic key, and any coding agent can drive it over MCP or its CLI.
  <sub>★ 34 · Swift · MIT · npx · pushed 2026-12-16 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`npx @dotcomjack/grux`</sub>
- **[brnrd](https://github.com/hugimuni-labs/brnrd)** — Resident agent on your own computer that wakes Claude Code or Codex on the plans you already pay for, keeps each thread's record as plain markdown in git so a new session carries on where the last stopped, and takes work and reports back over Telegram or a web chat (MIT).
  <sub>★ 17 · Python · MIT · uv · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx --from git+https://github.com/hugimuni-labs/brnrd brnrd plan-check`</sub>
- **[lucinate](https://github.com/lucinate-ai/lucinate)** — Terminal-native chat client for OpenClaw, Hermes, Ollama, and OpenAI-compatible providers, with cron management and session browsing.
  <sub>★ 14 · Go · Apache-2.0 · psh · pushed 2026-12-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/lucinate-ai/lucinate/main/install/lucinate.ps1 | iex`</sub>
- **[OpenAmer](https://github.com/openamer/openamer)** — Windows-native personal agent runtime that drives the real desktop in the background (filesystem, terminal, GUI, browser via CDP), keeps persistent memory, runs scheduled jobs, and coordinates peer instances over a local A2A mesh.
  <sub>★ 13 · Python · Apache-2.0 · script · pushed 2026-12-24 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/openamer/openamer/main/scripts/install.sh | bash`</sub>
- **[APA](https://github.com/xiaohei-info/awesome-personal-agent)** — Self-hosted workbench behind your CLI agents that adds a cross-session task ledger, inbound message triage, and a single decision queue, so the agent only asks you when a choice is actually yours; per-agent permission cards are enforced in the kernel. Claude Code, Codex, Hermes, Pi, Alma, and any CLI agent (MIT).
  <sub>★ 12 · Go · MIT · clone · pushed 2026-12-23 · Win? · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/xiaohei-info/awesome-personal-agent.git`</sub>
- **[Borg](https://github.com/adelphidata/borg)** — Security-first assistant in Rust built to run unattended, with a sandbox on by default, self-healing, long-term memory, schedules, and sub-agents, reachable over Telegram, Slack, Discord, Signal, WhatsApp, iMessage, a TUI, or a desktop app.
  <sub>★ 11 · Rust · MIT · script · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/adelphidata/borg/main/scripts/install.sh | bash`</sub>

## Resting

- **[vibe-kanban](https://github.com/BloopAI/vibe-kanban)** — Kanban board for managing AI coding agents.
  <sub>★ 29.1k · Rust · Apache-2.0 · npx · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx vibe-kanban`</sub>
- **[1code](https://github.com/21st-dev/1code)** — Orchestration layer for Claude Code and Codex.
  <sub>★ 5.5k · TypeScript · Apache-2.0 · source · pushed 2026-03-06 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/21st-dev/1code.git`</sub>
- **[CodexMonitor](https://github.com/Dimillian/CodexMonitor)** — Orchestrate multiple Codex agents across local workspaces.
  <sub>★ 4.4k · TypeScript · MIT · source · pushed 2026-03-26 · macOS</sub>
  <sub>`git clone https://github.com/Dimillian/CodexMonitor.git`</sub>
- **[antfarm](https://github.com/snarktank/antfarm)** — Build your agent team in OpenClaw with one command.
  <sub>★ 2.5k · TypeScript · MIT · script · pushed 2026-02-26 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/snarktank/antfarm/v0.5.1/scripts/install.sh | bash`</sub>
- **[cashclaw](https://github.com/moltlaunch/cashclaw)** — An autonomous agent that takes work, does work, gets paid, and gets better at it.
  <sub>★ 1.2k · TypeScript · MIT · npm · pushed 2026-03-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g cashclaw-agent`</sub>
- **[clawe](https://github.com/getclawe/clawe)** — Multi-agent coordination system: think Trello for OpenClaw agents.
  <sub>★ 748 · TypeScript · AGPL-3.0 · clone · pushed 2026-02-23 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/getclawe/clawe.git`</sub>
- **[opengoat](https://github.com/marian2js/opengoat)** — Build organizations of OpenClaw agents coordinating across Codex, Claude Code, Cursor, and OpenCode.
  <sub>★ 436 · TypeScript · MIT · npm · pushed 2026-04-12 · Win? · WSL2? · macOS · Linux? · Docker</sub>
  <sub>`npm i -g openclaw opengoat`</sub>
- **[subtask](https://github.com/zippoxer/subtask)** — Claude Skill that runs your tasks through subagents in git worktrees.
  <sub>★ 338 · Go · MIT · psh · pushed 2026-10-31 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/zippoxer/subtask/main/scripts/install.ps1 | iex`</sub>
- **[lettabot](https://github.com/letta-ai/lettabot)** — Personal assistant that remembers everything.
  <sub>★ 328 · TypeScript · Apache-2.0 · clone · pushed 2026-05-25 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/letta-ai/lettabot.git`</sub>
- **[mercury](https://github.com/Michaelliv/mercury)** — Personal AI assistant that lives where you chat.
  <sub>★ 143 · TypeScript · npm · pushed 2026-03-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g mercury-ai`</sub>
- **[babyagi3](https://github.com/yoheinakajima/babyagi3)** — A minimal AI agent you configure once, then run through natural language.
  <sub>★ 129 · Python · MIT · clone · pushed 2026-03-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/yoheinakajima/babyagi3`</sub>
- **[wreckit](https://github.com/mikehostetler/wreckit)** — Run the Ralph Wiggum loop over your roadmap.
  <sub>★ 129 · Elixir · MIT · npm · pushed 2026-04-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g wreckit`</sub>
- **[gnap](https://github.com/farol-team/gnap)** — Git-native agent protocol coordinating agents through a shared repo as a task board, with no orchestrator process.
  <sub>★ 89 · MIT · source · pushed 2026-03-17</sub>
  <sub>`git clone https://github.com/farol-team/gnap.git`</sub>
- **[swarm-protocol](https://github.com/phuryn/swarm-protocol)** — Headless coordination over MCP: claim work, detect file conflicts, heartbeat, and hand off across sessions.
  <sub>★ 57 · TypeScript · MIT · clone · pushed 2026-03-15 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/phuryn/swarm-protocol.git`</sub>
- **[wit](https://github.com/amaar-mc/wit)** — Locks individual functions rather than files via Tree-sitter, warning agents of conflicts before they write.
  <sub>★ 46 · TypeScript · MIT · bun · pushed 2026-03-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`bun install -g wit-protocol`</sub>
- **[orc](https://github.com/spencermarx/orc)** — Lightweight framework that piggybacks your existing CLI setup for planning, task decomposition, worktrees, and review.
  <sub>★ 28 · Shell · clone · pushed 2026-06-21 · WSL2 · macOS? · Linux</sub>
  <sub>`git clone https://github.com/thefinalsource/orc.git`</sub>


---

Snapshot 2026-12-24. Stars, language, licence and last-push come from the GitHub API and drift daily.

Filter the same data in the browser on the [Atlas site](https://aaa.jeremyfhall.com/catalog/). Spreadsheet edition: retired. The last copy, built 2026-10-22, stays available but is no longer updated. The website is the maintained edition. Its last workbooks: [dark](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-DARK.xlsx) · [light](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-LIGHT.xlsx).
