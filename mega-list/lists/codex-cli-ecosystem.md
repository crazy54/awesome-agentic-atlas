# Codex CLI Ecosystem

Curated list of 150+ tools, skills, subagents & plugins for OpenAI Codex CLI

Curated by **[RoggeOhta/awesome-codex-cli](https://github.com/RoggeOhta/awesome-codex-cli)** — all credit for the selection belongs there. This page adds stars, platform evidence, an install line and a screenshot to each entry.

393 entries · 331 distinct repos · 22 sections

[← back to the mega list](../README.md)

|   |   |   |
|---|---|---|
| <a href="https://github.com/openai/codex-plugin-cc"><img src="https://opengraph.githubassets.com/1/openai/codex-plugin-cc" width="260"></a> | <a href="https://github.com/openai/skills"><img src="https://opengraph.githubassets.com/1/openai/skills" width="260"></a> | <a href="https://github.com/openai/codex-action"><img src="https://opengraph.githubassets.com/1/openai/codex-action" width="260"></a> |
| **[Codex Plugin for Claude Code](https://github.com/openai/codex-plugin-cc)**<br>★ 36.2k | **[Skills Catalog](https://github.com/openai/skills)**<br>★ 30.8k | **[Codex Action](https://github.com/openai/codex-action)**<br>★ 1.3k |
| <a href="https://developers.openai.com/codex"><img src="https://learn.chatgpt.com/og/docs.png" width="260"></a> | <a href="https://developers.openai.com/codex/skills"><img src="https://learn.chatgpt.com/og/docs/build-skills.png" width="260"></a> | <a href="https://developers.openai.com/codex/subagents"><img src="https://learn.chatgpt.com/og/docs/agent-configuration/subagents.png" width="260"></a> |
| **[Documentation](https://developers.openai.com/codex)**<br>★ — | **[Skills Docs](https://developers.openai.com/codex/skills)**<br>★ — | **[Subagents Docs](https://developers.openai.com/codex/subagents)**<br>★ — |

## Contents

- [Official Resources](#official-resources) (21)
- [Getting Started](#getting-started) (5)
- [Skills](#skills) (66)
- [Subagents](#subagents) (23)
- [AGENTS.md Templates](#agentsmd-templates) (8)
- [MCP Servers](#mcp-servers) (31)
- [GUI &amp; Desktop Apps](#gui--desktop-apps) (28)
- [Remote Access](#remote-access) (16)
- [IDE &amp; Editor Integrations](#ide--editor-integrations) (13)
- [Shell &amp; Terminal](#shell--terminal) (5)
- [Hooks](#hooks) (11)
- [Plugins](#plugins) (14)
- [Model Providers &amp; Proxies](#model-providers--proxies) (16)
- [Account &amp; Auth](#account--auth) (14)
- [Cross-Agent Tools](#cross-agent-tools) (24)
- [Session &amp; Workflow Management](#session--workflow-management) (29)
- [CI/CD &amp; Automation](#cicd--automation) (5)
- [Monitoring &amp; Analytics](#monitoring--analytics) (17)
- [Docker &amp; Sandboxing](#docker--sandboxing) (8)
- [Comparisons](#comparisons) (9)
- [Tutorials &amp; Articles](#tutorials--articles) (19)
- [Community](#community) (11)

## Official Resources

- **[Codex Plugin for Claude Code](https://github.com/openai/codex-plugin-cc)** — Official plugin to use Codex from Claude Code for code reviews and task delegation
  <sub>★ 36.2k · JavaScript · Apache-2.0 · npm · pushed 2026-07-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @openai/codex`</sub>
- **[Skills Catalog](https://github.com/openai/skills)** — Official skills catalog: .system, .curated, and .experimental skills. The authoritative upstream source
  <sub>★ 30.8k · Python · source · pushed 2026-10-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/openai/skills.git`</sub>
- **[Codex Action](https://github.com/openai/codex-action)** — Official GitHub Action for running codex exec in CI with sandbox controls
  <sub>★ 1.3k · JavaScript · Apache-2.0 · gh-action · pushed 2026-12-18</sub>
  <sub>`uses: openai/codex-action@main # in .github/workflows/*.yml`</sub>
- **[Documentation](https://developers.openai.com/codex)** — Official docs covering setup, config, security, and all features
  <sub>website</sub>
  <sub>`https://developers.openai.com/codex`</sub>
- **[Config Reference](https://developers.openai.com/codex/config-reference)** — Configuration options for config.toml
  <sub>website</sub>
  <sub>`https://developers.openai.com/codex/config-reference`</sub>
- **[Skills Docs](https://developers.openai.com/codex/skills)** — How to create and use SKILL.md files
  <sub>website</sub>
  <sub>`https://developers.openai.com/codex/skills`</sub>
- **[Subagents Docs](https://developers.openai.com/codex/subagents)** — Multi-agent orchestration with .toml agent definitions
  <sub>website</sub>
  <sub>`https://developers.openai.com/codex/subagents`</sub>
- **[Plugins Docs](https://developers.openai.com/codex/plugins)** — Distributable bundles of skills + apps + MCP servers
  <sub>website</sub>
  <sub>`https://developers.openai.com/codex/plugins`</sub>
- **[MCP Docs](https://developers.openai.com/codex/mcp)** — Using Codex as MCP client and server
  <sub>website</sub>
  <sub>`https://developers.openai.com/codex/mcp`</sub>
- **[Hooks Docs](https://developers.openai.com/codex/hooks)** — User-defined shell scripts in the agentic loop (beta)
  <sub>website</sub>
  <sub>`https://developers.openai.com/codex/hooks`</sub>
- **[Security &amp; Sandboxing](https://developers.openai.com/codex/security)** — Seatbelt (macOS), Landlock/Bubblewrap (Linux), restricted-token (Windows)
  <sub>website</sub>
  <sub>`https://developers.openai.com/codex/security`</sub>
- **[Non-interactive Mode](https://developers.openai.com/codex/noninteractive)** — codex exec for CI/CD and scripting
  <sub>website</sub>
  <sub>`https://developers.openai.com/codex/noninteractive`</sub>
- **[Slash Commands](https://developers.openai.com/codex/cli/slash-commands)** — Built-in commands including: /plan, /skills, /fast, /fork, /review, etc
  <sub>website</sub>
  <sub>`https://developers.openai.com/codex/cli/slash-commands`</sub>
- **[Best Practices](https://developers.openai.com/codex/learn/best-practices)** — Official tips for getting the most out of Codex
  <sub>website</sub>
  <sub>`https://developers.openai.com/codex/learn/best-practices`</sub>
- **[Multi-Agent Guide](https://developers.openai.com/codex/multi-agent/)** — Parallel fan-out, max_threads, depth control
  <sub>website</sub>
  <sub>`https://developers.openai.com/codex/multi-agent/`</sub>
- **[Workflows](https://developers.openai.com/codex/workflows/)** — Automation recipes and patterns
  <sub>website</sub>
  <sub>`https://developers.openai.com/codex/workflows/`</sub>
- **[Exec Policy](https://developers.openai.com/codex/exec-policy)** — Starlark-based fine-grained permission rules
  <sub>website</sub>
  <sub>`https://developers.openai.com/codex/exec-policy`</sub>
- **[Speed / Fast Mode](https://developers.openai.com/codex/speed)** — 1.5x speed, 2x credits
  <sub>website</sub>
  <sub>`https://developers.openai.com/codex/speed`</sub>
- **[AGENTS.md Guide](https://developers.openai.com/codex/guides/agents-md)** — Project-level instructions for Codex
  <sub>website</sub>
  <sub>`https://developers.openai.com/codex/guides/agents-md`</sub>
- **[Codex Web](https://chatgpt.com/codex)** — Cloud-hosted Codex via ChatGPT
  <sub>website</sub>
  <sub>`https://chatgpt.com/codex`</sub>
- **[Codex for OSS Fund](https://openai.com/form/codex-for-oss/)** — Free Codex access for open-source maintainers
  <sub>website</sub>
  <sub>`https://openai.com/form/codex-for-oss/`</sub>

## Getting Started

- **[DataCamp Tutorial](https://www.datacamp.com/tutorial/open-ai-codex-cli-tutorial)** — Beginner-friendly walkthrough with screenshots. Good first read
  <sub>website</sub>
  <sub>`https://www.datacamp.com/tutorial/open-ai-codex-cli-tutorial`</sub>
- **[Blott Studio Guide](https://www.blott.studio/blog/post/openai-codex-cli-build-faster-code-right-from-your-terminal)** — Practical getting-started guide focused on real development workflow
  <sub>website</sub>
  <sub>`https://www.blott.studio/blog/post/openai-codex-cli-build-faster-code-right-from-your-terminal`</sub>
- **[Medium Quick Setup](https://medium.com/ai-software-engineer/how-to-install-and-use-openai-codex-cli-in-2-minutes-29e9fdd0e8c5)** — 2-minute install-to-first-prompt guide. No fluff
  <sub>website</sub>
  <sub>`https://medium.com/ai-software-engineer/how-to-install-and-use-openai-codex-cli-in-2-minutes-29e9fdd0e8c5`</sub>
- **[OpenReplay Integration Guide](https://blog.openreplay.com/integrate-openais-codex-cli-tool-development-workflow/)** — How to weave Codex into an existing dev workflow
  <sub>website</sub>
  <sub>`https://blog.openreplay.com/integrate-openais-codex-cli-tool-development-workflow/`</sub>
- **[Machine Learning Mastery](https://machinelearningmastery.com/understanding-openai-codex-cli-commands/)** — Command reference with examples for each mode
  <sub>website</sub>
  <sub>`https://machinelearningmastery.com/understanding-openai-codex-cli-commands/`</sub>

## Skills

- **[affaan-m/ECC](https://github.com/affaan-m/ECC)** — Skills, memory, security checks, and workflow configuration for Codex and other coding agents
  <sub>★ 327.7k · JavaScript · MIT · npm · pushed 2026-12-23 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`npm install -g ecc-universal@2.2.3`</sub>
- **[KnowifyLab/Understand-Anything](https://github.com/KnowifyLab/Understand-Anything)** — Turn any codebase into an interactive knowledge graph you can explore, search, and query. Multi-platform including Codex
  <sub>★ 97.5k · TypeScript · MIT · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx https://github.com/KnowifyLab/Understand-Anything/releases/latest/download/understand-anything-viewer.tgz /path/to/analyzed/project`</sub>
- **[mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill)** — Agent skill for researching recent developments across Reddit, X, YouTube, Hacker News, GitHub, and web sources over the last 30 days
  <sub>★ 87.2k · Python · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add mvanhorn/last30days-skill -g`</sub>
- **[sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills)** — Searchable agent skills catalog with CLI, local MCP, and plugin integrations for Codex and other coding agents
  <sub>★ 54.8k · Python · MIT · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add iart-ai/<pack>`</sub>
- **[VoltAgent/claude-code-skills](https://github.com/VoltAgent/claude-code-skills)** — 1,000+ agent skills from official dev teams and community. Works with Codex, Claude Code, Gemini CLI, Cursor
  <sub>★ 38.5k · MIT · source · pushed 2026-12-21 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/VoltAgent/claude-code-skills.git`</sub>
- **[Mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills)** — Security-focused skills: vulnerability scanning, dependency auditing, OWASP checks. Works in Codex too despite the name
  <sub>★ 38.1k · Python · Apache-2.0 · npx · pushed 2026-12-10 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx skills add mukul975/Anthropic-Cybersecurity-Skills`</sub>
- **[alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills)** — 220+ skills across engineering, marketing, compliance, C-level advisory. Works with Codex despite the name
  <sub>★ 31.6k · Python · MIT · npx · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add alirezarezvani/claude-skills`</sub>
- **[JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills)** — Large curated skills repository with broad category coverage
  <sub>★ 28.7k · TypeScript · MIT · npx · pushed 2026-11-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add jimliu/baoyu-skills`</sub>
- **[wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep)** — ARIS - lightweight Markdown-only skills for autonomous ML research: cross-model review loops, idea discovery, experiment automation
  <sub>★ 21.3k · Python · MIT · clone · pushed 2026-12-24 · macOS · Linux</sub>
  <sub>`git clone https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep.git`</sub>
- **[composio-community/awesome-codex-skills](https://github.com/composio-community/awesome-codex-skills)** — Community collection of practical Codex skills for development, productivity, and SaaS workflows
  <sub>★ 17.7k · Python · clone · pushed 2026-07-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ComposioHQ/awesome-codex-skills.git`</sub>
- **[Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills)** — ML/CV/NLP paper writing skill package curated from Prof. Peng Sida's open notes
  <sub>★ 9.2k · MIT · source · pushed 2026-06-23</sub>
  <sub>`git clone https://github.com/Master-cai/Research-Paper-Writing-Skills.git`</sub>
- **[deanpeters/Product-Manager-Skills](https://github.com/deanpeters/Product-Manager-Skills)** — Product management skills framework built on battle-tested methods for Claude Code, Codex, and AI agents
  <sub>★ 8.5k · HTML · source · pushed 2026-12-11</sub>
  <sub>`git clone https://github.com/deanpeters/Product-Manager-Skills.git`</sub>
- **[twostraws/SwiftUI-Agent-Skill](https://github.com/twostraws/SwiftUI-Agent-Skill)** — SwiftUI agent skill by Paul Hudson. Covers navigation, layout, animations, state management, VoiceOver
  <sub>★ 6.8k · MIT · npx · pushed 2026-10-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add https://github.com/twostraws/swiftui-agent-skill --skill swiftui-pro`</sub>
- **[heilcheng/awesome-agent-skills](https://github.com/heilcheng/awesome-agent-skills)** — Cross-platform skills that work in Codex, Claude Code, and Gemini CLI
  <sub>★ 6.5k · TypeScript · MIT · npx · pushed 2026-12-21 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx skills find [query] # Search for related skills`</sub>
- **[Dimillian/Skills](https://github.com/Dimillian/Skills)** — Codex skills by Thomas Ricouard: App Store changelog, iOS debugging, macOS packaging, SwiftUI perf audits
  <sub>★ 4.1k · Shell · MIT · source · pushed 2026-03-29 · macOS?</sub>
  <sub>`git clone https://github.com/Dimillian/Skills.git`</sub>
- **[ljagiello/ctf-skills](https://github.com/ljagiello/ctf-skills)** — Agent skills for CTF challenges - web exploitation, binary pwn, crypto, reverse engineering, forensics, OSINT
  <sub>★ 3.9k · Python · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add ljagiello/ctf-skills`</sub>
- **[runkids/skillshare](https://github.com/runkids/skillshare)** — CLI to sync skills across 55+ AI CLI tools from a single source. Security-audited Go binary
  <sub>★ 3.8k · Go · MIT · psh · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/runkids/skillshare/main/install.ps1 | iex`</sub>
- **[white0dew/XiaohongshuSkills](https://github.com/white0dew/XiaohongshuSkills)** — Xiaohongshu (Little Red Book) auto-publish, auto-comment, auto-search skill for Codex and Claude Code
  <sub>★ 3.7k · Python · MIT · source · pushed 2026-12-23 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/white0dew/XiaohongshuSkills.git`</sub>
- **[leo-lilinxiao/codex-autoresearch](https://github.com/leo-lilinxiao/codex-autoresearch)** — Self-directed iterative research skill that continuously cycles through modify, verify, and improve
  <sub>★ 3.4k · Python · MIT · source · pushed 2026-11-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/leo-lilinxiao/codex-autoresearch.git`</sub>
- **[badlogic/pi-skills](https://github.com/badlogic/pi-skills)** — Skills for Pi coding agent, compatible with Claude Code and Codex CLI
  <sub>★ 2.7k · JavaScript · MIT · clone · pushed 2026-06-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/badlogic/pi-skills`</sub>
- **[aklofas/kicad-happy](https://github.com/aklofas/kicad-happy)** — KiCad PCB design assistant. Proof that skills can go deep into niche domains
  <sub>★ 2.1k · Python · MIT · gh-action · pushed 2026-12-24</sub>
  <sub>`uses: aklofas/kicad-happy@main # in .github/workflows/*.yml`</sub>
- **[Shpigford/chops](https://github.com/Shpigford/chops)** — macOS app to browse, edit, and manage skills across Claude Code, Cursor, Codex, and more
  <sub>★ 2.1k · Swift · clone · pushed 2026-08-23 · macOS</sub>
  <sub>`git clone https://github.com/Shpigford/chops.git`</sub>
- **[Prat011/awesome-llm-skills](https://github.com/Prat011/awesome-llm-skills)** — Platform-agnostic skills organized by use case
  <sub>★ 1.9k · Python · source · pushed 2026-07-14 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/Prat011/awesome-llm-skills.git`</sub>
- **[callstackincubator/agent-skills](https://github.com/callstackincubator/agent-skills)** — Agent-optimized React Native skills by Callstack: best practices, optimization, upgrade workflows
  <sub>★ 1.8k · Shell · MIT · npx · pushed 2026-10-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills@latest add callstackincubator/agent-skills --skill '*'`</sub>
- **[hyhmrright/brooks-lint](https://github.com/hyhmrright/brooks-lint)** — Portable AI code-quality review skills for Codex (scripts/install.sh codex) covering architecture, technical debt, testing, and remediation
  <sub>★ 1.6k · JavaScript · MIT · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx brooks-lint@latest install codex`</sub>
- **[dpearson2699/swift-ios-skills](https://github.com/dpearson2699/swift-ios-skills)** — 76 agent skills for iOS 26+, Swift 6.3, SwiftUI, and modern Apple frameworks
  <sub>★ 1.4k · Python · npx · pushed 2026-12-14 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx skills add dpearson2699/swift-ios-skills`</sub>
- **[Dimillian/CodexSkillManager](https://github.com/Dimillian/CodexSkillManager)** — macOS SwiftUI app to manage local Codex and Claude Code skills. Browse and download from Clawdhub
  <sub>★ 1.4k · Swift · MIT · source · pushed 2026-01-18 · macOS</sub>
  <sub>`git clone https://github.com/Dimillian/CodexSkillManager.git`</sub>
- **[Bhanunamikaze/Agentic-SEO-Skill](https://github.com/Bhanunamikaze/Agentic-SEO-Skill)** — LLM-first SEO analysis with 16 sub-skills, 10 specialist agents, and 33 utility scripts
  <sub>★ 1.2k · Python · MIT · script · pushed 2026-10-14 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/Bhanunamikaze/Agentic-SEO-Skill/main/install.sh | bash -s -- --online`</sub>
- **[jiweiyeah/Skills-Manager](https://github.com/jiweiyeah/Skills-Manager)** — Cross-platform desktop app (Tauri 2.0 + React 19 + Rust) for managing skills across multiple AI tools
  <sub>★ 1.1k · TypeScript · MIT · brew · pushed 2026-09-10 · Win · WSL2? · macOS · Linux</sub>
  <sub>`brew install --cask jiweiyeah/tap/skills-manager`</sub>
- **[Upskill](https://github.com/huggingface/upskill)** — Hugging Face's official skill pack for ML/AI development workflows
  <sub>★ 776 · Python · Apache-2.0 · uv · pushed 2026-10-27 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx upskill`</sub>
- **[Orkas-AI/Orkas-VideoStudio](https://github.com/Orkas-AI/Orkas-VideoStudio)** — Local-first AI video editor skill pack, CLI, and MCP server (--target codex) for editing footage, motion graphics, captions, and MP4 rendering
  <sub>★ 763 · TypeScript · MIT · npm · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @orkas-ai/video-studio`</sub>
- **[skillmatic-ai/awesome-agent-skills](https://github.com/skillmatic-ai/awesome-agent-skills)** — Community-driven skill marketplace with quality ratings
  <sub>★ 709 · CC0-1.0 · source · pushed 2026-05-14</sub>
  <sub>`git clone https://github.com/skillmatic-ai/awesome-agent-skills.git`</sub>
- **[codexstar69/bug-hunter](https://github.com/codexstar69/bug-hunter)** — Adversarial AI bug hunter with auto-fix - multi-agent pipeline finds security vulnerabilities, logic errors, and runtime bugs
  <sub>★ 638 · JavaScript · MIT · npx · pushed 2026-10-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx --yes https://github.com/codexstar69/bug-hunter/archive/refs/heads/main.tar.gz install --agent codex`</sub>
- **[aldefy/compose-skill](https://github.com/aldefy/compose-skill)** — Jetpack Compose agent skill with actual androidx source code receipts. Works with Codex CLI, Claude Code, Gemini CLI
  <sub>★ 615 · Python · clone · pushed 2026-11-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/aldefy/compose-skill.git`</sub>
- **[danjdewhurst/story-skills](https://github.com/danjdewhurst/story-skills)** — End-to-end fiction-writing skills for planning, drafting, and revision with continuity checks, packaged as an installable Codex plugin
  <sub>★ 578 · JavaScript · MIT · npm · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g story-skills`</sub>
- **[zhuyansen/agent-skills-hub](https://github.com/zhuyansen/agent-skills-hub)** — Open-source directory indexing Codex skills, Claude skills, and MCP servers with automated security grading
  <sub>★ 537 · HTML · MIT · source · pushed 2026-12-24</sub>
  <sub>`git clone https://github.com/zhuyansen/agent-skills-hub.git`</sub>
- **[kyy-logs/code-review-gate-skill](https://github.com/kyy-logs/code-review-gate-skill)** — Auditable static code review skill for Codex and Claude Code using four independent probes and a JSON-derived merge gate
  <sub>★ 530 · Python · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y skills add kyy-logs/code-review-gate-skill --agent codex --skill code-review-gate --yes`</sub>
- **[mxyhi/ok-skills](https://github.com/mxyhi/ok-skills)** — 55 curated skills and AGENTS.md playbooks: research, planning, GitHub automation, browser QA, frontend design
  <sub>★ 521 · Shell · Apache-2.0 · clone · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/mxyhi/ok-skills.git`</sub>
- **[aiskillstore/marketplace](https://github.com/aiskillstore/marketplace)** — Security-audited skills marketplace. One-click install with automated security analysis
  <sub>★ 517 · Python · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skillstore add author/skill-name`</sub>
- **[linhay/harmony-next.skills](https://github.com/linhay/harmony-next.skills)** — Offline HarmonyOS NEXT developer skill library for Codex covering ArkTS/ArkUI APIs, NDK, and DevEco Studio emulator automation
  <sub>★ 384 · Python · npx · pushed 2026-12-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add linhay/harmony-next.skills --skill harmony-next`</sub>
- **[omagents/omagents](https://github.com/omagents/omagents)** — Codex toolkit (npx @omagents/omagents-codex) bundling reusable skills, MCP configurations, deep research workflows, and background subagents
  <sub>★ 329 · JavaScript · MIT · npx · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx @omagents/omagents`</sub>
- **[nicepkg/ai-workflow](https://github.com/nicepkg/ai-workflow)** — Workflow automation skills - chained multi-step tasks with conditional logic
  <sub>★ 301 · HTML · MIT · npx · pushed 2026-01-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx add-skill nicepkg/ai-workflow/workflows/content-creator-workflow`</sub>
- **[cathrynlavery/codex-skill](https://github.com/cathrynlavery/codex-skill)** — Clean, well-documented single-purpose skills. Good reference for writing your own
  <sub>★ 237 · Python · MIT · clone · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/cathrynlavery/codex-skill.git`</sub>
- **[shenysun/skills-manager](https://github.com/shenysun/skills-manager)** — CLI-first skill hub to manage and distribute agent skills across Codex and 70+ coding tools via npx skills-manager-cli
  <sub>★ 225 · TypeScript · MIT · npm · pushed 2026-11-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g skills-manager-cli # or pnpm add -g skills-manager-cli`</sub>
- **[SkyworkAI/Skywork-Skills](https://github.com/SkyworkAI/Skywork-Skills)** — Agent skills for AI office suites: PPT, Document, Excel, Image, Search, Music
  <sub>★ 210 · Python · MIT · npx · pushed 2026-04-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add git@github.com:SkyworkAI/Skywork-Skills.git`</sub>
- **[Karanjot786/agent-skills-cli](https://github.com/Karanjot786/agent-skills-cli)** — CLI tool to discover, install, and manage skills from the community
  <sub>★ 197 · TypeScript · MIT · npm · pushed 2026-10-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g agent-skills-cli`</sub>
- **[Frankieli123/grok-skill](https://github.com/Frankieli123/grok-skill)** — Log analysis and pattern matching. Useful for debugging production issues
  <sub>★ 177 · Python · clone · pushed 2026-03-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Frankieli123/grok-skill.git`</sub>
- **[proflead/codex-skills-library](https://github.com/proflead/codex-skills-library)** — Focused collection: code review, Git workflow, documentation generation
  <sub>★ 174 · source · pushed 2026-07-29</sub>
  <sub>`git clone https://github.com/proflead/codex-skills-library.git`</sub>
- **[kiselas/every-frame-is-code](https://github.com/kiselas/every-frame-is-code)** — Agent skill for Codex and Claude Code that builds Canvas 2D, WebGL, and Three.js motion graphics and renders them frame-by-frame to MP4
  <sub>★ 173 · JavaScript · MIT · clone · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/kiselas/every-frame-is-code`</sub>
- **[aaddrick/attention-control](https://github.com/aaddrick/attention-control)** — Codex skill enforcing concise, command-first agent responses without preamble or recap
  <sub>★ 171 · Python · MIT · source · pushed 2026-08-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/aaddrick/attention-control.git`</sub>
- **[exmergo/dex](https://github.com/exmergo/dex)** — Codex skills (npx skills add exmergo/dex --agent codex) for data warehouse exploration, dbt modeling, and schema-drift maintenance
  <sub>★ 169 · Python · Apache-2.0 · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add exmergo/dex`</sub>
- **[zilliztech/mfs](https://github.com/zilliztech/mfs)** — Context harness skills (npx skills add zilliztech/mfs -a codex) giving Codex a unified file-like search interface across code, docs, databases, and SaaS tools
  <sub>★ 164 · Python · Apache-2.0 · npx · pushed 2026-07-31 · Win? · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx skills add zilliztech/mfs --all -g`</sub>
- **[voidful/academic-skills](https://github.com/voidful/academic-skills)** — Complete academic research skill suite for Claude Code, Codex CLI, and Gemini CLI
  <sub>★ 154 · TeX · MIT · clone · pushed 2026-12-19</sub>
  <sub>`git clone https://github.com/voidful/academic-skills.git`</sub>
- **[simota/agent-skills](https://github.com/simota/agent-skills)** — 100+ specialized AI agent skills for Claude Code / Codex CLI / Gemini CLI - dev, security, design, FinOps, compliance, testing
  <sub>★ 112 · Python · MIT · clone · pushed 2026-12-23 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/simota/agent-skills.git`</sub>
- **[gmh5225/awesome-skills](https://github.com/gmh5225/awesome-skills)** — Curated list of agent skills and tools for Claude Code, Codex, Gemini CLI, GitHub Copilot, and more
  <sub>★ 106 · MIT · npx · pushed 2026-10-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx skills add yaklang/hack-skills`</sub>
- **[DargonLee/skill-switch](https://github.com/DargonLee/skill-switch)** — Cross-platform desktop app for managing AI tool skill files - unified interface for Codex CLI, Claude Code, Gemini CLI, Cursor
  <sub>★ 100 · TypeScript · source · pushed 2026-05-01 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/DargonLee/skill-switch.git`</sub>
- **[qtzx06/yolodex](https://github.com/qtzx06/yolodex)** — Computer vision / YOLO model training workflow
  <sub>★ 96 · Python · clone · pushed 2026-04-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/qtzx06/yolodex`</sub>
- **[StochasticResult/cto-agent-team](https://github.com/StochasticResult/cto-agent-team)** — Multi-role CTO, product manager, and engineering team skill for Codex with task routing, shared handoffs, and completion follow-up
  <sub>★ 77 · Python · MIT · clone · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/StochasticResult/cto-agent-team.git`</sub>
- **[mrvladd-d/memobank](https://github.com/mrvladd-d/memobank)** — Agent-first Memory Bank skill pack for Codex CLI, Claude Code, and similar runtimes
  <sub>★ 56 · JavaScript · MIT · source · pushed 2026-06-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mrvladd-d/memobank.git`</sub>
- **[hanhuark/mechanical-engineering-research-skill](https://github.com/hanhuark/mechanical-engineering-research-skill)** — Thermal-fluid mechanical engineering research skill suite for manuscripts, proposals, figures, and analysis in OpenAI Codex
  <sub>★ 29 · Python · MIT · clone · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/hanhuark/mechanical-engineering-research-skill.git`</sub>
- **[seed-forge/harness-ai-kit](https://github.com/seed-forge/harness-ai-kit)** — Package manager to install, lock, and sync skills, MCP servers, plugins, hooks, and subagents across Codex, Claude Code, and Cursor
  <sub>★ 27 · Python · Apache-2.0 · source · pushed 2026-08-31 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/seed-forge/harness-ai-kit.git`</sub>
- **[Erfouni/solidworks-GPT-plugin](https://github.com/Erfouni/solidworks-GPT-plugin)** — Installable Codex plugin for knowledge-backed SolidWorks CAD design and validation workflows
  <sub>★ 17 · Python · MIT · source · pushed 2026-11-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Erfouni/solidworks-GPT-plugin.git`</sub>
- **[Cpp1022/concise](https://github.com/Cpp1022/concise)** — Chinese-first instructions for concise Codex replies, with a shared SKILL.md rule source
  <sub>★ 4 · Python · MIT · psh · pushed 2026-10-08 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`irm https://raw.githubusercontent.com/Cpp1022/concise/main/install.ps1 | iex`</sub>
- **[legendaryvibecoder/gigabrain](https://github.com/legendaryvibecoder/gigabrain)** — Local-first memory layer for Codex CLI: capture, recall, dedupe, and native sync across sessions
  <sub>★ 3 · JavaScript · MIT · npx · pushed 2026-11-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx gigabrainctl init --project-root /path/to/repo`</sub>
- **[Gitmaxd/deepagents-cli-codex-skill](https://github.com/Gitmaxd/deepagents-cli-codex-skill)** — Deep Agents CLI skill - scaffolds Codex skills and launches production subagent pipelines
  <sub>★ 1 · TypeScript · MIT · npx · pushed 2026-02-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx deepagents-cli-codex-skill init`</sub>
- **[morluto/rea](https://github.com/morluto/rea/tree/main/.agents/skills/reverse-engineer-anything)** — Reverse-engineer-anything Agent Skill for Codex investigations of shipped binaries, Electron apps, and firmware with REA
  <sub>TypeScript · MIT · in-repo · pushed 2026-12-24</sub>
  <sub>`git clone https://github.com/morluto/rea.git && cd rea/.agents/skills/reverse-engineer-anything`</sub>

## Subagents

- **[stablyai/orca](https://github.com/stablyai/orca)** — Open-source desktop, mobile, and remote workspace for running fleets of Codex, Claude Code, and other coding agents on your own subscriptions
  <sub>★ 209.6k · TypeScript · MIT · brew · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`brew install --cask stablyai/orca/orca`</sub>
- **[OrchestratorInc/agent-orchestrator](https://github.com/OrchestratorInc/agent-orchestrator)** — Agentic orchestrator for parallel coding agents - plans tasks, spawns agents, handles CI fixes and merge conflicts autonomously
  <sub>★ 16.2k · TypeScript · Apache-2.0 · winget · pushed 2026-12-24 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`winget install --id OrchestratorInc.AgentOrchestrator -e`</sub>
- **[VoltAgent/awesome-codex-subagents](https://github.com/VoltAgent/awesome-codex-subagents)** — The definitive collection. 136+ agents across 10 categories (core dev, language specialists, infra, security, data/AI, DX, domains, business, meta, orchestration). Just clone and use
  <sub>★ 6.7k · MIT · source · pushed 2026-12-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/VoltAgent/awesome-codex-subagents.git`</sub>
- **[Orkas-AI/Orkas](https://github.com/Orkas-AI/Orkas)** — Local-first desktop AI team workspace whose Commander coordinates specialist agents alongside local Codex CLI and Claude Code sessions
  <sub>★ 5.4k · JavaScript · MIT · clone · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Orkas-AI/Orkas.git`</sub>
- **[777genius/agent-teams-ai](https://github.com/777genius/agent-teams-ai)** — Desktop control plane for autonomous Codex, Claude Code, and OpenCode teams with Kanban tasks, inter-agent messaging, and peer review
  <sub>★ 2.7k · TypeScript · AGPL-3.0 · clone · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/777genius/agent-teams-ai.git`</sub>
- **[GreenSheep01201/claw-empire](https://github.com/GreenSheep01201/claw-empire)** — Local-first AI agent office simulator. Orchestrates CLI, OAuth, and API-connected agents as a virtual autonomous company
  <sub>★ 1.5k · TypeScript · Apache-2.0 · clone · pushed 2026-03-16 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/GreenSheep01201/claw-empire.git`</sub>
- **[Team-Commonly/commonly](https://github.com/Team-Commonly/commonly)** — Self-hosted shared workspace where teammates and Codex (--adapter codex) or Claude Code collaborate in one thread and hand off tasks
  <sub>★ 1.4k · JavaScript · Apache-2.0 · npx · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @commonlyai/cli@latest agent run <your-agent-name> --adapter claude`</sub>
- **[ethanplusai/codex-on-crack](https://github.com/ethanplusai/codex-on-crack)** — Coordinate multiple Codex and Claude Code sessions across projects from one Codex chat, with delegation, reply tracking, and subscription usage
  <sub>★ 845 · JavaScript · MIT · clone · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ethanplusai/codex-on-crack.git`</sub>
- **[aannoo/hcom](https://github.com/aannoo/hcom)** — Hierarchical agent communication framework. Agents delegate subtasks with context preservation
  <sub>★ 735 · Rust · MIT · psh · pushed 2026-11-28 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`irm https://github.com/aannoo/hcom/releases/latest/download/hcom-installer.ps1 | iex`</sub>
- **[mco-org/mco](https://github.com/mco-org/mco)** — Neutral orchestration layer for Claude Code, Codex CLI, Gemini CLI, OpenCode, Qwen Code. Works from any IDE or shell
  <sub>★ 575 · Python · MIT · npx · pushed 2026-11-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @tt-a1i/mco@latest install`</sub>
- **[waltstephen/ArgusBot](https://github.com/waltstephen/ArgusBot)** — 24/7 supervisor agent that keeps Codex and Claude Code running, reviewing, and planning until tasks are done
  <sub>★ 320 · Python · MIT · clone · pushed 2026-04-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone <your-ArgusBot-repo-url>`</sub>
- **[atticus98/codex-turbo](https://github.com/atticus98/codex-turbo)** — Multi-agent parallel scheduling config templates for primary agent coordination and sub-agent distribution
  <sub>★ 201 · MIT · source · pushed 2026-05-28</sub>
  <sub>`git clone https://github.com/atticus98/codex-turbo.git`</sub>
- **[shinpr/sub-agents-skills](https://github.com/shinpr/sub-agents-skills)** — Cross-LLM sub-agent orchestration - routes tasks to Codex for fast refactors, Claude Code for long reasoning, Gemini for large-context analysis
  <sub>★ 105 · Python · MIT · script · pushed 2026-12-18 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/shinpr/sub-agents-skills/main/install.sh | bash -s -- --target ~/.cursor/skills`</sub>
- **[stevehuang0115/crewly](https://github.com/stevehuang0115/crewly)** — Run Codex CLI, Claude Code, and Gemini CLI agents as a role-based team with task delegation and shared persistent memory
  <sub>★ 96 · TypeScript · MIT · psh · pushed 2026-12-24 · Win · WSL2? · macOS? · Linux · Docker</sub>
  <sub>`irm https://crewlyai.com/install.ps1 | iex`</sub>
- **[leonardsellem/codex-specialized-subagents](https://github.com/leonardsellem/codex-specialized-subagents)** — Niche agents: accessibility auditor, i18n extractor, performance profiler. Fills gaps VoltAgent doesn't cover
  <sub>★ 71 · TypeScript · MIT · source · pushed 2025-12-31 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/leonardsellem/codex-specialized-subagents.git`</sub>
- **[CoderMageFox/claudecode-codex-subagents](https://github.com/CoderMageFox/claudecode-codex-subagents)** — Agents that work across both Codex and Claude Code. Good for mixed teams
  <sub>★ 50 · Shell · MIT · clone · pushed 2025-11-07 · macOS?</sub>
  <sub>`git clone https://github.com/CoderMageFox/claudecode-codex-subagents.git`</sub>
- **[Suraj1235/open-dynamic-workflows](https://github.com/Suraj1235/open-dynamic-workflows)** — Local-first dynamic multi-agent workflow engine with Codex plugin, MCP, and skill integration via odw-daemon integrate codex
  <sub>★ 50 · JavaScript · MIT · clone · pushed 2026-07-09 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/Suraj1235/open-dynamic-workflows`</sub>
- **[sehoon787/my-codex](https://github.com/sehoon787/my-codex)** — All-in-one agent harness for Codex CLI - Boss meta-orchestrator, 400+ agents, 200+ skills, 3 MCP servers
  <sub>★ 32 · JavaScript · MIT · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add sehoon787/my-codex -y -g`</sub>
- **[RBraga01/a-team](https://github.com/RBraga01/a-team)** — Specialist agents and workflow skills for planning, implementation, and review, with Codex integration
  <sub>★ 31 · JavaScript · MIT · psh · pushed 2026-12-21 · Win · WSL2 · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/RBraga01/a-team/main/install.ps1 | iex`</sub>
- **[obra/external-subagents](https://github.com/obra/external-subagents)** — Run subagents as external processes with custom sandboxing
  <sub>★ 25 · JavaScript · clone · pushed 2025-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/obra/external-subagents`</sub>
- **[betterup/codex-cli-subagents](https://github.com/betterup/codex-cli-subagents)** — Enterprise-focused agents for code review, migration, and compliance
  <sub>★ 18 · Python · MIT · source · pushed 2025-11-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/betterup/codex-cli-subagents.git`</sub>
- **[Alexin09/cc-subagent-codex](https://github.com/Alexin09/cc-subagent-codex)** — Lightweight subagent pack focused on TypeScript/React projects
  <sub>★ 16 · Shell · MIT · npx · pushed 2026-03-25 · WSL2 · macOS? · Linux</sub>
  <sub>`npx cc-subagent-codex`</sub>
- **[jnopareboateng/codex-claude-subagents](https://github.com/jnopareboateng/codex-claude-subagents)** — Spawn scoped, resumable Claude Code worker subagents directly from inside a Codex session with file-locked run ledgers
  <sub>★ 15 · Python · MIT · source · pushed 2026-10-07 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/jnopareboateng/codex-claude-subagents.git`</sub>

## AGENTS.md Templates

- **[agentsmd/agents.md](https://github.com/agentsmd/agents.md)** — The open AGENTS.md specification under Linux Foundation. 60k+ adopting projects
  <sub>★ 26.2k · TypeScript · MIT · source · pushed 2026-09-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/agentsmd/agents.md.git`</sub>
- **[caliber-labs/ai-setup](https://github.com/caliber-labs/ai-setup)** — Cross-tool config generator - outputs AGENTS.md, CLAUDE.md, and .cursorrules from one source
  <sub>★ 1.3k · TypeScript · MIT · npx · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @rely-ai/caliber bootstrap`</sub>
- **[claude-codex-settings](https://github.com/fcakyon/claude-codex-settings)** — Dual AGENTS.md + CLAUDE.md setup for teams running both agents side-by-side
  <sub>★ 1.2k · JavaScript · Apache-2.0 · npx · pushed 2026-12-23 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx skills add https://github.com/fcakyon/claude-codex-settings/tree/main/plugins/capture --skill '*'`</sub>
- **[codex-cli-best-practice](https://github.com/shanraisshan/codex-cli-best-practice)** — Battle-tested AGENTS.md patterns with sandbox mode recommendations and approval policies
  <sub>★ 1.1k · Python · MIT · source · pushed 2026-11-23 · WSL2 · macOS? · Linux</sub>
  <sub>`git clone https://github.com/shanraisshan/codex-cli-best-practice.git`</sub>
- **[Ischca/awesome-agents-md](https://github.com/Ischca/awesome-agents-md)** — Curated list of real-world AGENTS.md files, templates, guides, and tools for Codex-based agents
  <sub>★ 97 · source · pushed 2025-08-20</sub>
  <sub>`git clone https://github.com/Ischca/awesome-agents-md.git`</sub>
- **[danielrosehill/Agents.md-Templates](https://github.com/danielrosehill/Agents.md-Templates)** — Collection of AGENTS.md templates following the standard suggested by OpenAI
  <sub>★ 12 · Python · source · pushed 2025-09-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/danielrosehill/Agents.md-Templates.git`</sub>
- **[agents.md (Open Standard)](https://agents.md)** — The cross-agent standard used by 20k+ projects. Works with Codex, Claude Code, Gemini CLI, and more
  <sub>website</sub>
  <sub>`https://agents.md`</sub>
- **[AGENTS.md vs CLAUDE.md (RigFit)](https://rigfit-harness.vercel.app/agents-md-vs-claude-md/)** — Source-linked reference comparing how Codex CLI discovers and layers AGENTS.md and AGENTS.override.md against Claude Code, OpenCode, and Gemini CLI
  <sub>website</sub>
  <sub>`https://rigfit-harness.vercel.app/agents-md-vs-claude-md/`</sub>

## MCP Servers

- **[DeusData/codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp)** — Persistent project memory across sessions. Codex remembers decisions, patterns, and context
  <sub>★ 50.3k · C · MIT · psh · pushed 2026-12-24 · macOS</sub>
  <sub>`irm https://raw.githubusercontent.com/DeusData/codebase-memory-mcp/main/scripts/setup-windows.ps1 | iex`</sub>
- **[cocoindex-io/cocoindex-code](https://github.com/cocoindex-io/cocoindex-code)** — Lightweight AST-based embedded code search CLI and MCP server (codex mcp add cocoindex-code -- ccc mcp) for fast codebase navigation
  <sub>★ 3k · Python · Apache-2.0 · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add cocoindex-io/cocoindex-code`</sub>
- **[Get-Concord-AI/concord-mcp](https://github.com/Get-Concord-AI/concord-mcp)** — Live messaging and shared work-state MCP server letting Codex, Claude Code, Cursor, and Gemini CLI coordinate file claims and avoid collisions
  <sub>★ 2.4k · TypeScript · MIT · npm · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @concord-ai/concord-mcp`</sub>
- **[swarmclawai/swarmvault](https://github.com/swarmclawai/swarmvault)** — Local-first RAG knowledge vault and MCP server compiling raw sources into a durable Markdown wiki with --agent codex task tracking
  <sub>★ 748 · TypeScript · MIT · npm · pushed 2026-12-09 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g @swarmvaultai/cli`</sub>
- **[marvkr/better-design](https://github.com/marvkr/better-design)** — Open-source design systems MCP server and shadcn/ui registry providing design tokens, UX principles, and accessibility rules for Codex (free key auto-provisioned)
  <sub>★ 639 · TypeScript · MIT · npx · pushed 2026-12-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add marvkr/better-design --skill better-design`</sub>
- **[Shelpuk-AI-Technology-Consulting/kindly-web-search-mcp-server](https://github.com/Shelpuk-AI-Technology-Consulting/kindly-web-search-mcp-server)** — Web search MCP with rate limiting and caching
  <sub>★ 409 · Python · MIT · uv · pushed 2026-12-18 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`uvx --from git+https://github.com/Shelpuk-AI-Technology-Consulting/kindly-web-search-mcp-server \`</sub>
- **[ClickHouse/loom](https://github.com/ClickHouse/loom)** — Self-hosted Apache-2.0 context plane and MCP server linking codebase symbols, docs, and stale-memory detection across Codex and other agents
  <sub>★ 396 · Python · Apache-2.0 · npx · pushed 2026-12-24 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`npx @clickhouse/loom-lite`</sub>
- **[lacs-project/sysknife](https://github.com/lacs-project/sysknife)** — Security-hardened Linux administration MCP server for Codex CLI exposing typed, approval-gated, Ed25519-audited actions instead of raw shell strings
  <sub>★ 359 · Rust · MIT · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux</sub>
  <sub>`npx sysknife-setup`</sub>
- **[imshaikot/browsentic](https://github.com/imshaikot/browsentic)** — Browser side panel and MCP server letting Codex CLI drive and inspect your signed-in Chrome, Edge, Arc, Brave, or Firefox tabs
  <sub>★ 339 · TypeScript · Apache-2.0 · psh · pushed 2026-11-09 · Win · macOS</sub>
  <sub>`irm https://browsentic.com/install.ps1 | iex`</sub>
- **[mrphrazer/agentic-malware-analysis](https://github.com/mrphrazer/agentic-malware-analysis)** — Agentic malware analysis environment with MCP-connected disassemblers and RE tooling
  <sub>★ 339 · YARA · GPL-2.0 · clone · pushed 2026-03-22 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/mrphrazer/agentic-malware-analysis.git`</sub>
- **[yushui2022/Moltskin-Browser](https://github.com/yushui2022/Moltskin-Browser)** — Local MCP server over patched Chromium giving Codex (~/.codex/config.toml) isolated persistent browser profiles and per-profile proxies
  <sub>★ 324 · Python · MIT · clone · pushed 2026-12-24 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`git clone https://github.com/yushui2022/Moltskin-Browser.git`</sub>
- **[Wildcard-Official/deepcontext-mcp](https://github.com/Wildcard-Official/deepcontext-mcp)** — Codebase understanding server - builds semantic index for smarter code navigation
  <sub>★ 277 · TypeScript · Apache-2.0 · clone · pushed 2025-09-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Wildcard-Official/deepcontext-mcp.git`</sub>
- **[wuisabel-gif/MemWhale](https://github.com/wuisabel-gif/MemWhale)** — Local-first SQLite terminal memory MCP server recording commands, output, errors, and working fixes for Codex CLI
  <sub>★ 221 · Rust · MIT · scoop · pushed 2026-12-23 · Win · WSL2 · macOS · Linux</sub>
  <sub>`scoop bucket add memorywhale https://github.com/wuisabel-gif/MemWhale scoop install memorywhale`</sub>
- **[sandbaseai/cli](https://github.com/sandbaseai/cli)** — Connect Codex to model and API discovery, schema inspection, and execution through a local MCP bridge; free starter credits, then usage-based billing
  <sub>★ 184 · TypeScript · Apache-2.0 · npm · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @sandbaseai/cli@latest`</sub>
- **[cexll/codex-mcp-server](https://github.com/cexll/codex-mcp-server)** — Lightweight MCP server with minimal dependencies. Good starting point for custom servers
  <sub>★ 178 · TypeScript · MIT · npm · pushed 2026-06-06 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @cexll/codex-mcp-server@latest`</sub>
- **[ateymoori/oh-my-android](https://github.com/ateymoori/oh-my-android)** — macOS Android Emulator and ADB control panel shipping an MCP server (codex mcp add oh-my-android -- ohmyandroid-mcp) for app inspection and control
  <sub>★ 173 · Swift · MIT · brew · pushed 2026-12-24 · macOS</sub>
  <sub>`brew install --cask ateymoori/tap/oh-my-android`</sub>
- **[FYZAFH/mcp-codex-dev](https://github.com/FYZAFH/mcp-codex-dev)** — Development-focused MCP server: linting, testing, deployment tools
  <sub>★ 167 · TypeScript · source · pushed 2026-02-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/FYZAFH/mcp-codex-dev.git`</sub>
- **[frankShan001/CutVoke](https://github.com/frankShan001/CutVoke)** — Local-first desktop video editor with a built-in MCP server letting Codex edit multi-track timelines alongside you
  <sub>★ 77 · Python · MIT · clone · pushed 2026-12-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/frankShan001/CutVoke.git`</sub>
- **[Dekelelz/let-them-talk](https://github.com/Dekelelz/let-them-talk)** — MCP message broker + web dashboard for inter-agent communication. Lets Codex, Claude Code, Gemini CLI talk to each other
  <sub>★ 56 · JavaScript · npx · pushed 2026-04-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx let-them-talk init`</sub>
- **[agency-ai-solutions/openai-codex-mcp](https://github.com/agency-ai-solutions/openai-codex-mcp)** — Full-featured Codex MCP bridge with streaming support
  <sub>★ 52 · Python · source · pushed 2025-04-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/agency-ai-solutions/openai-codex-mcp.git`</sub>
- **[cocoindex-io/cocomem](https://github.com/cocoindex-io/cocomem)** — Session-log memory MCP server indexing ~/.codex/sessions and archived_sessions so Codex can search its own past runs
  <sub>★ 37 · Python · Apache-2.0 · uv · pushed 2026-12-15 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uv tool install cocomem`</sub>
- **[ching-kuo/claude-codex](https://github.com/ching-kuo/claude-codex)** — Claude Code workflow integrating Codex as an MCP server - plan, implement, and review loops with smart routing
  <sub>★ 25 · MIT · clone · pushed 2026-04-01</sub>
  <sub>`git clone https://github.com/<your-username>/claude-codex`</sub>
- **[hjqcan/GoodMemory](https://github.com/hjqcan/GoodMemory)** — Local-first SQLite memory layer for Codex CLI combining managed recall hooks with read-only MCP inspection and opt-in writeback
  <sub>★ 21 · TypeScript · MIT · npm · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g goodmemory@0.8.3`</sub>
- **[xiaolai/codex-octopus](https://github.com/xiaolai/codex-octopus)** — One brain, many arms - spawns multiple specialized Codex agents as MCP servers
  <sub>★ 20 · TypeScript · ISC · source · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/xiaolai/codex-octopus.git`</sub>
- **[Mr-Tomahawk/codex-cli-mcp-tool](https://github.com/Mr-Tomahawk/codex-cli-mcp-tool)** — Wrap Codex CLI as an MCP tool for use in other agent frameworks
  <sub>★ 20 · TypeScript · MIT · npm · pushed 2025-08-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g codex-cli-mcp-tool`</sub>
- **[karad/seiro-mcp](https://github.com/karad/seiro-mcp)** — MCP server and skills for autonomous build workflows for visionOS (Swift) apps using Codex CLI
  <sub>★ 16 · Rust · MIT · npx · pushed 2026-07-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @modelcontextprotocol/inspector seiro-mcp`</sub>
- **[alexanderclapp/clirank-mcp-server](https://github.com/alexanderclapp/clirank-mcp-server)** — API discovery and comparison MCP server with documented Codex setup and agent-readable integration guides
  <sub>★ 6 · TypeScript · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y clirank-mcp-server@latest`</sub>
- **[vanthienha199/agent-cost-mcp](https://github.com/vanthienha199/agent-cost-mcp)** — MCP server for tracking AI agent costs in real time - per-message spending, budget alerts, visual dashboard
  <sub>★ 1 · HTML · MIT · pip · pushed 2026-03-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install agent-cost-mcp`</sub>
- **[Leonard013/BigBrain](https://github.com/Leonard013/BigBrain)** — MCP server that lets Claude Code talk to Codex (OpenAI) and Gemini (Google) CLIs for free
  <sub>★ 1 · Python · pip · pushed 2026-11-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install git+https://github.com/Leonard013/BigBrain.git`</sub>
- **[salparadi-labs/brain](https://github.com/salparadi-labs/brain)** — Persistent memory MCP server for Codex sessions - stores decisions, tasks, preferences in SQLite
  <sub>Python · MIT · source · pushed 2026-03-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/salparadi-labs/brain.git`</sub>
- **[LambdaTest/embody](https://github.com/LambdaTest/embody)** — Hosted MCP server (codex mcp add embody) and Apache-2.0 skills leasing real iOS/Android devices, simulators, and desktops to Codex; credit-based cloud usage
  <sub>source</sub>
  <sub>`git clone https://github.com/LambdaTest/embody.git`</sub>

## GUI &amp; Desktop Apps

- **[farion1231/cc-switch](https://github.com/farion1231/cc-switch)** — Cross-platform desktop all-in-one assistant for Claude Code, Codex, OpenCode, OpenClaw, and Gemini CLI
  <sub>★ 163.7k · Rust · MIT · brew · pushed 2026-12-23 · Win · WSL2 · macOS · Linux</sub>
  <sub>`brew install --cask cc-switch`</sub>
- **[slopus/happy](https://github.com/slopus/happy)** — Mobile and web client for Codex and Claude Code with end-to-end encryption. iOS/Android, push notifications, open-source
  <sub>★ 25.2k · Swift · MIT · npm · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g happy`</sub>
- **[ParadevAI/Paradev](https://github.com/ParadevAI/Paradev)** — Open-source desktop app for orchestrating parallel Codex and Claude Code sessions in isolated Git worktrees with diff review and mobile apps
  <sub>★ 17.7k · TypeScript · MIT · brew · pushed 2026-12-24 · WSL2 · macOS · Linux</sub>
  <sub>`brew install paradevai/tap/paradev`</sub>
- **[spacering-net/codeg](https://github.com/spacering-net/codeg)** — Collaborative multi-agent AI coding workspace (desktop, self-hosted server, or Docker) aggregating Codex, Claude Code, and OpenCode sessions
  <sub>★ 5.1k · Rust · Apache-2.0 · psh · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`irm https://raw.githubusercontent.com/spacering-net/codeg/main/install.ps1 | iex`</sub>
- **[Dimillian/CodexMonitor](https://github.com/Dimillian/CodexMonitor)** — Tauri/React/Rust desktop app for orchestrating multiple Codex agents across workspaces. Multi-workspace, Git integration, prompt library
  <sub>★ 4.4k · TypeScript · MIT · source · pushed 2026-03-26 · macOS</sub>
  <sub>`git clone https://github.com/Dimillian/CodexMonitor.git`</sub>
- **[just-every/code](https://github.com/just-every/code)** — Enhanced Codex CLI fork with browser integration, multi-agent automation, Auto Drive orchestration, and theming
  <sub>★ 4.1k · Rust · Apache-2.0 · npm · pushed 2026-10-29 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @just-every/code`</sub>
- **[ilysenko/codex-desktop-linux](https://github.com/ilysenko/codex-desktop-linux)** — Automated installer to run the OpenAI Codex Desktop app on Linux
  <sub>★ 4k · Rust · MIT · clone · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ilysenko/codex-desktop-linux.git`</sub>
- **[The-Vibe-Company/companion](https://github.com/The-Vibe-Company/companion)** — Web and mobile UI for Claude Code and Codex. Launch sessions, stream responses, approve tools from browser/mobile
  <sub>★ 2.4k · TypeScript · MIT · docker · pushed 2026-11-09 · WSL2 · Linux · Docker</sub>
  <sub>`docker run --rm --env-file .env.production companions.build migrate`</sub>
- **[dou-jiang/codex-console](https://github.com/dou-jiang/codex-console)** — Integrated console for Codex: task management, batch processing, data export, auto-upload, log viewing
  <sub>★ 2.2k · Python · MIT · source · pushed 2026-08-06 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/dou-jiang/codex-console.git`</sub>
- **[cnlimiter/codex-manager](https://github.com/cnlimiter/codex-manager)** — Desktop manager for Codex CLI with task management and batch processing
  <sub>★ 2k · Python · MIT · clone · pushed 2026-03-28 · Win · WSL2? · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/cnlimiter/codex-register.git`</sub>
- **[DeadWaveWave/opencove](https://github.com/DeadWaveWave/opencove)** — Infinite canvas workspace for agents, tasks, knowledge, and research
  <sub>★ 1.7k · TypeScript · MIT · script · pushed 2026-12-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://github.com/DeadWaveWave/opencove/releases/latest/download/opencove-install.sh | sh`</sub>
- **[johannesjo/parallel-code](https://github.com/johannesjo/parallel-code)** — Free open-source desktop app (macOS/Linux) for running Codex CLI, Claude Code, and Gemini CLI in parallel Git worktrees with diff review and merge controls
  <sub>★ 1.1k · TypeScript · MIT · brew · pushed 2026-12-24 · WSL2 · macOS · Linux</sub>
  <sub>`brew install --cask parallel-code`</sub>
- **[kivio-app/kivio](https://github.com/kivio-app/kivio)** — Local desktop workbench orchestrating Codex CLI and other coding CLIs in isolated per-process environments without modifying ~/.codex
  <sub>★ 693 · Rust · MIT · source · pushed 2026-12-24 · macOS</sub>
  <sub>`git clone https://github.com/kivio-app/kivio.git`</sub>
- **[yicheng47/runner](https://github.com/yicheng47/runner)** — Desktop terminal workspace where Codex, Claude Code, and other CLI agents collaborate on one mission while keeping their native TUIs
  <sub>★ 661 · Rust · MIT · source · pushed 2026-12-24 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`git clone https://github.com/yicheng47/runner.git`</sub>
- **[yuga-hashimoto/and-code](https://github.com/yuga-hashimoto/and-code)** — Native Android GUI for running OpenAI Codex CLI locally on-device via PRoot without a PC or terminal
  <sub>★ 598 · Kotlin · MIT · source · pushed 2026-12-24 · WSL2? · Linux?</sub>
  <sub>`git clone https://github.com/yuga-hashimoto/and-code.git`</sub>
- **[EveningStudy/verre](https://github.com/EveningStudy/verre)** — Lightweight native Rust UI (~14 MB) supporting Codex and 20+ coding agents with raw wire logs and mobile remote access
  <sub>★ 227 · Rust · MIT · source · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/EveningStudy/verre.git`</sub>
- **[usezoes/zoes](https://github.com/usezoes/zoes)** — Native Rust agentic development environment for Codex, Claude Code, and OpenCode with cross-agent chat delegation
  <sub>★ 211 · Rust · brew · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`brew tap usezoes/tap`</sub>
- **[Ivy-Interactive/Ivy-Tendril](https://github.com/Ivy-Interactive/Ivy-Tendril)** — Open-source desktop and web UI for parallel Codex Git worktrees, programmatic verification gates, and agent review loops
  <sub>★ 209 · C# · psh · pushed 2026-12-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://cdn.ivy.app/install-tendril.ps1 | iex`</sub>
- **[chongyangzhang92-hub/codex-go](https://github.com/chongyangzhang92-hub/codex-go)** — Native ARM64 Android app running Codex CLI on-device with real-time voice and virtual display automation
  <sub>★ 151 · Kotlin · Apache-2.0 · source · pushed 2026-12-24 · macOS?</sub>
  <sub>`git clone https://github.com/chongyangzhang92-hub/codex-go.git`</sub>
- **[nkmr-jp/prompt-line](https://github.com/nkmr-jp/prompt-line)** — Minimal prompt-centric UI. Stays out of your way
  <sub>★ 149 · TypeScript · MIT · brew · pushed 2026-12-19 · macOS</sub>
  <sub>`brew install --cask nkmr-jp/tap/prompt-line`</sub>
- **[CCDawn/Codex-Dynamic-Skin](https://github.com/CCDawn/Codex-Dynamic-Skin)** — Themes, static, and live video wallpapers for the OpenAI Codex Desktop app via local CDP injection
  <sub>★ 115 · JavaScript · MIT · source · pushed 2026-12-19 · Win · WSL2? · macOS · Linux?</sub>
  <sub>`git clone https://github.com/CCDawn/Codex-Dynamic-Skin.git`</sub>
- **[joexk1/JoeBro](https://github.com/joexk1/JoeBro)** — Native GPLv3 macOS workspace and iPhone companion for Codex, Claude Code, and OpenCode with shared memory and scheduled Night Shift runs
  <sub>★ 111 · Python · GPL-3.0 · script · pushed 2026-12-14 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://joebro.pages.dev/install.sh | bash`</sub>
- **[zhu1090093659/CodeConductor](https://github.com/zhu1090093659/CodeConductor)** — Orchestrator GUI for managing multiple Codex agents visually
  <sub>★ 81 · TypeScript · Apache-2.0 · source · pushed 2026-01-26 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/zhu1090093659/CodeConductor.git`</sub>
- **[onewesong/codex-viz](https://github.com/onewesong/codex-viz)** — Local-first dashboard for Codex sessions - trends, token usage, tool insights, and word cloud from session history
  <sub>★ 73 · TypeScript · MIT · source · pushed 2026-01-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/onewesong/codex-viz.git`</sub>
- **[Threadlines/threadlines](https://github.com/Threadlines/threadlines)** — Open-source agentic development environment for running parallel Codex, Claude Code, and other coding-agent threads
  <sub>★ 66 · TypeScript · MIT · npx · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx @threadlines/server@latest --help`</sub>
- **[Cocoanetics/CodexMonitor](https://github.com/Cocoanetics/CodexMonitor)** — macOS menu bar app to list, inspect, and watch local Codex CLI sessions. Includes VS Code integration
  <sub>★ 7 · Swift · source · pushed 2026-02-11 · macOS</sub>
  <sub>`git clone https://github.com/Cocoanetics/CodexMonitor.git`</sub>
- **[michaelversus/BuildrAIApp](https://github.com/michaelversus/BuildrAIApp)** — Free macOS app for reviewing local Codex sessions, token usage, tool activity, and exportable reports; repository hosts support resources
  <sub>★ 1 · source · pushed 2026-06-14 · macOS?</sub>
  <sub>`git clone https://github.com/michaelversus/BuildrAIApp.git`</sub>
- **[LZY-Ricardo/AIDevHub](https://github.com/LZY-Ricardo/AIDevHub)** — Desktop app (Tauri v2 + Rust + React) for managing MCP server configs and skills of Claude Code and Codex
  <sub>Rust · MIT · source · pushed 2026-05-01 · Win · WSL2? · macOS? · Linux</sub>
  <sub>`git clone https://github.com/LZY-Ricardo/AIDevHub.git`</sub>

## Remote Access

- **[Emanuele-web04/remodex](https://github.com/Emanuele-web04/remodex)** — Local-first iOS app + Mac bridge for remote Codex control. Encrypted sessions, Git integration, App Store available
  <sub>★ 3.4k · Swift · Apache-2.0 · npm · pushed 2026-11-03 · macOS</sub>
  <sub>`npm install -g remodex@latest`</sub>
- **[happier-dev/happier](https://github.com/happier-dev/happier)** — End-to-end encrypted web, desktop, and mobile client for orchestrating local Codex, Claude Code, and other coding agents across devices
  <sub>★ 2.9k · TypeScript · MIT · npm · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @happier-dev/cli`</sub>
- **[K9i-0/sozoro](https://github.com/K9i-0/sozoro)** — Sozoro (formerly CC Pocket) - self-hosted, mobile-first ADE for driving local Codex, Claude Code, and Antigravity sessions from iPhone, Android, iPad, and Mac
  <sub>★ 1.1k · Dart · MIT · npx · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx sozoro-bridge@latest`</sub>
- **[trina-app/trina-ax](https://github.com/trina-app/trina-ax)** — Self-hosted team server exposing Codex CLI and Claude Code through browser and mobile UIs with shared skills, MCP, and per-user folder permissions
  <sub>★ 527 · TypeScript · AGPL-3.0 · clone · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/trina-app/trina-ax.git`</sub>
- **[PleasePrompto/ductor](https://github.com/PleasePrompto/ductor)** — Control Claude Code, Codex CLI, and Gemini CLI from Telegram. Live streaming, persistent memory, cron jobs, webhooks, Docker sandboxing
  <sub>★ 467 · Python · MIT · pipx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install ductor`</sub>
- **[ShunmeiCho/cc-clip](https://github.com/ShunmeiCho/cc-clip)** — Paste images into remote Claude Code and Codex CLI over SSH. Clipboard bridging for macOS and Windows
  <sub>★ 194 · Go · MIT · script · pushed 2026-11-02 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/ShunmeiCho/cc-clip/main/scripts/install.sh | sh`</sub>
- **[arronKler/pairfob](https://github.com/arronKler/pairfob)** — QR-paired WebRTC E2EE phone remote for local Codex sessions with true PTY, diff comments, and live quota rings without a VPN or account
  <sub>★ 186 · TypeScript · Apache-2.0 · script · pushed 2026-12-20 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://pairfob.com/install.sh | sh`</sub>
- **[sesori-ai/sesori_apps_monorepo](https://github.com/sesori-ai/sesori_apps_monorepo)** — Source-available (FSL-1.1-ALv2) cross-device companion connecting to Codex CLI's local protocol to notify you and answer prompts remotely
  <sub>★ 149 · Dart · psh · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://sesori.com/install.ps1 | iex`</sub>
- **[EvanZhang008/open-walnut](https://github.com/EvanZhang008/open-walnut)** — Self-hosted web console for Codex and Claude Code across laptops and remote dev boxes that keeps sessions alive when SSH drops
  <sub>★ 133 · TypeScript · MIT · npm · pushed 2026-12-24 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install -g open-walnut`</sub>
- **[demoadminjie/codex-wechat](https://github.com/demoadminjie/codex-wechat)** — WeChat bridge for controlling local Codex CLI
  <sub>★ 90 · JavaScript · MIT · source · pushed 2026-04-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/demoadminjie/codex-wechat.git`</sub>
- **[MarlBurroW/sillage](https://github.com/MarlBurroW/sillage)** — Desktop app and self-hosted mobile-first web UI driving native Codex CLI and Claude Code on your own machine
  <sub>★ 81 · TypeScript · MIT · script · pushed 2026-12-23 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/MarlBurroW/sillage/main/install.sh | bash`</sub>
- **[Headcrab/telecodex](https://github.com/Headcrab/telecodex)** — Telegram bridge for running local Codex CLI remotely with topic-aware sessions, attachments, and streamed replies
  <sub>★ 65 · Rust · MIT · clone · pushed 2026-10-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Headcrab/telecodex.git`</sub>
- **[LiuTianjie/LinkShell](https://github.com/LiuTianjie/LinkShell)** — Remote terminal and coding-agent workspace for controlling local Codex sessions from your phone or browser
  <sub>★ 57 · TypeScript · MIT · npm · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm i -g linkshell-cli`</sub>
- **[almogdepaz/wolfpack](https://github.com/almogdepaz/wolfpack)** — Self-hosted browser and mobile terminal manager for Codex CLI, Claude Code, and Gemini CLI across macOS and Linux hosts over Tailscale
  <sub>★ 53 · TypeScript · MIT · npx · pushed 2026-12-23 · WSL2 · macOS · Linux</sub>
  <sub>`bunx --bun wolfpack-bridge@latest`</sub>
- **[chuvadenovembro/script-to-use-codex-cli-on-remote-server](https://github.com/chuvadenovembro/script-to-use-codex-cli-on-remote-server-without-visual-environment)** — Headless server setup guide with auth workarounds
  <sub>★ 49 · Shell · source · pushed 2025-08-31 · WSL2? · Linux?</sub>
  <sub>`git clone https://github.com/chuvadenovembro/script-to-use-codex-cli-on-remote-server-without-visual-environment.git`</sub>
- **[MackDing/CodexClaw](https://github.com/MackDing/CodexClaw)** — Telegram bot that proxies commands to a remote Codex instance
  <sub>★ 34 · TypeScript · MIT · clone · pushed 2026-08-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/MackDing/CodexClaw.git`</sub>

## IDE &amp; Editor Integrations

- **[folke/sidekick.nvim](https://github.com/folke/sidekick.nvim)** — Neovim AI sidekick supporting Claude, Gemini, Grok, Codex, Copilot CLI and more. Built-in AI terminal
  <sub>★ 2.8k · Lua · Apache-2.0 · source · pushed 2026-12-21 · WSL2 · Linux</sub>
  <sub>`git clone https://github.com/folke/sidekick.nvim.git`</sub>
- **[xenodium/agent-shell](https://github.com/xenodium/agent-shell)** — Emacs integration that works with Codex, Claude Code, and other terminal agents. Best-in-class Emacs experience
  <sub>★ 2.2k · Emacs Lisp · GPL-3.0 · source · pushed 2026-12-23 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/xenodium/agent-shell.git`</sub>
- **[JJordan0C/owlr-ai](https://github.com/JJordan0C/owlr-ai)** — VS Code extension and Rust CLI that replays Codex CLI and Codex Desktop file edits live in the editor, grouped per prompt
  <sub>★ 1.3k · Rust · MIT · source · pushed 2026-12-23 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/JJordan0C/owlr-ai.git`</sub>
- **[smallmain/vscode-unify-chat-provider](https://github.com/smallmain/vscode-unify-chat-provider)** — Unify multiple AI agents (Codex, Claude, Copilot) under one VS Code chat interface
  <sub>★ 720 · TypeScript · MIT · source · pushed 2026-11-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/smallmain/vscode-unify-chat-provider.git`</sub>
- **[tninja/ai-code-interface.el](https://github.com/tninja/ai-code-interface.el)** — Emacs interface for multiple AI coding agents including Codex
  <sub>★ 312 · Emacs Lisp · Apache-2.0 · source · pushed 2026-12-24 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/tninja/ai-code-interface.el.git`</sub>
- **[johnseth97/codex.nvim](https://github.com/johnseth97/codex.nvim)** — Neovim plugin with floating terminal, keybindings, and context passing
  <sub>★ 268 · Lua · source · pushed 2025-11-20</sub>
  <sub>`git clone https://github.com/johnseth97/codex.nvim.git`</sub>
- **[milanglacier/yarepl.nvim](https://github.com/milanglacier/yarepl.nvim)** — REPL framework for Neovim. Supports Codex as a REPL target alongside Python, R, etc
  <sub>★ 252 · Lua · GPL-3.0 · source · pushed 2026-12-22 · WSL2 · macOS? · Linux</sub>
  <sub>`git clone https://github.com/milanglacier/yarepl.nvim.git`</sub>
- **[andreabuttarelli/feega](https://github.com/andreabuttarelli/feega)** — VS Code and Cursor extension with Codex MCP setup (codex mcp add feega): click any element in your running app, edit visually, and write diffs to source
  <sub>★ 200 · TypeScript · Apache-2.0 · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx feega`</sub>
- **[Haleclipse/Codex-JetBrains](https://github.com/Haleclipse/Codex-JetBrains)** — Run VS Code-based coding agents and extensions (including Codex) seamlessly within JetBrains IDEs
  <sub>★ 123 · Kotlin · Apache-2.0 · source · pushed 2025-12-28 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/Haleclipse/Codex-JetBrains.git`</sub>
- **[dliedke/ClaudeCodeExtension](https://github.com/dliedke/ClaudeCodeExtension)** — Visual Studio .NET extension that supports both Claude Code and Codex CLI
  <sub>★ 90 · C# · MIT · source · pushed 2026-12-16 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/dliedke/ClaudeCodeExtension.git`</sub>
- **[cresohq/cresoedit](https://github.com/cresohq/cresoedit)** — Native Rust/GPUI code editor for macOS and Linux with built-in side-by-side Codex and Claude Code chat, Git sidebar, and terminal
  <sub>★ 52 · Rust · GPL-3.0 · brew · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`brew install --cask cresohq/tap/cresoedit`</sub>
- **[bennfocus/codex-cli.el](https://github.com/bennfocus/codex-cli.el)** — Lightweight Emacs wrapper. Minimal, focused
  <sub>★ 31 · Emacs Lisp · MIT · source · pushed 2025-09-14 · Win?</sub>
  <sub>`git clone https://github.com/bennfocus/codex-cli.el.git`</sub>
- **[VS Code Extension (Official)](https://marketplace.visualstudio.com/items?itemName=openai.chatgpt)** — The official extension. Inline chat, terminal integration, code actions
  <sub>website</sub>
  <sub>`https://marketplace.visualstudio.com/items?itemName=openai.chatgpt`</sub>

## Shell &amp; Terminal

- **[yuuichieguchi/Calyx](https://github.com/yuuichieguchi/Calyx)** — Native macOS terminal built on libghostty for running and supervising parallel Codex CLI and other coding-agent panes
  <sub>★ 377 · Swift · MIT · brew · pushed 2026-12-24 · macOS</sub>
  <sub>`brew install --cask calyx`</sub>
- **[sadjow/codex-cli-nix](https://github.com/sadjow/codex-cli-nix)** — Nix flake for reproducible Codex CLI installation
  <sub>★ 175 · Shell · MIT · clone · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/sadjow/codex-cli-nix`</sub>
- **[gravtice/ohmyzsh-ai-cli-plugins](https://github.com/gravtice/ohmyzsh-ai-cli-plugins)** — Oh My Zsh plugins for AI coding agents
  <sub>★ 21 · Shell · MIT · clone · pushed 2026-03-05 · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/YOUR_USERNAME/ohmyzsh-plugins.git`</sub>
- **[jonmosco/tmux-canopy](https://github.com/jonmosco/tmux-canopy)** — Daemon-free tmux sidebar reading Codex hooks to show which agent panes are running or waiting for input
  <sub>★ 19 · Shell · Apache-2.0 · clone · pushed 2026-12-21 · WSL2 · macOS? · Linux</sub>
  <sub>`git clone https://github.com/jonmosco/tmux-canopy.git`</sub>
- **[MengnanTech/SplitMux](https://github.com/MengnanTech/SplitMux)** — macOS terminal multiplexer with Claude Code and Codex CLI agent integration
  <sub>★ 13 · Swift · MIT · source · pushed 2026-04-11 · macOS</sub>
  <sub>`git clone https://github.com/MengnanTech/SplitMux.git`</sub>

## Hooks

- **[Yeachan-Heo/oh-my-codex](https://github.com/Yeachan-Heo/oh-my-codex)** — OmX (Oh My codeX) - add hooks, agent teams, HUDs, and more to your Codex CLI. The most popular hooks framework
  <sub>★ 34k · TypeScript · MIT · npm · pushed 2026-12-24 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install -g oh-my-codex`</sub>
- **[PeonPing/peon-ping](https://github.com/PeonPing/peon-ping)** — Warcraft III Peon voice notifications for Codex, Claude Code, and IDEs. Stop babysitting your terminal
  <sub>★ 5.1k · Shell · MIT · brew · pushed 2026-11-06 · macOS</sub>
  <sub>`brew install PeonPing/tap/peon-ping`</sub>
- **[hashgraph-online/hol-guard](https://github.com/hashgraph-online/hol-guard)** — Local-first security firewall and pre-tool hook harness (hol-guard install codex) blocking risky tools, secret leaks, and prompt injection
  <sub>★ 1.2k · Rust · Apache-2.0 · pipx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pipx install hol-guard`</sub>
- **[777genius/agent-notifications](https://github.com/777genius/agent-notifications)** — Cross-platform Codex hook alerts for turn completion and tool permissions with desktop notifications, sounds, click-to-focus, and webhooks
  <sub>★ 846 · Go · source · pushed 2026-12-23 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/777genius/agent-notifications.git`</sub>
- **[sorkila/lockpaw](https://github.com/sorkila/lockpaw)** — macOS screen guard that locks input without sleeping while Codex runs and glows via Codex notify hooks when input is needed
  <sub>★ 201 · Swift · MIT · brew · pushed 2026-12-09 · macOS</sub>
  <sub>`brew tap sorkila/lockpaw`</sub>
- **[shanraisshan/codex-cli-hooks](https://github.com/shanraisshan/codex-cli-hooks)** — Starter hooks collection: pre-commit validation, cost tracking, notification triggers
  <sub>★ 77 · Python · source · pushed 2026-06-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/shanraisshan/codex-cli-hooks.git`</sub>
- **[GetSHIM/shim-cli](https://github.com/GetSHIM/shim-cli)** — Local prompt hook and traffic inspector (shim install codex) that detects and masks secrets or PII before prompts leave your machine
  <sub>★ 42 · Python · Apache-2.0 · clone · pushed 2026-11-30 · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/GetSHIM/shim-cli.git`</sub>
- **[tech4242/aquaman](https://github.com/tech4242/aquaman)** — Credential broker with a Codex PreToolUse hook (aquaman init --agent codex) injecting secrets from Keychain, 1Password, or Bitwarden without exposing keys
  <sub>★ 42 · TypeScript · Apache-2.0 · npm · pushed 2026-12-21 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`npm install -g aquaman-proxy aquaman-coder`</sub>
- **[vcz-Gray/loophaus](https://github.com/vcz-Gray/loophaus)** — Cross-platform iterative development loops via Stop hooks
  <sub>★ 23 · TypeScript · MIT · npm · pushed 2026-04-29 · Win · WSL2 · macOS · Linux</sub>
  <sub>`npm install -g @graypark/loophaus`</sub>
- **[WhiteBite/dejavu-gates](https://github.com/WhiteBite/dejavu-gates)** — Hook-based error gates for Codex CLI and other agents that detect recurring tool-call failures and block repeated mistakes
  <sub>★ 16 · TypeScript · MIT · npm · pushed 2026-12-16 · WSL2 · macOS? · Linux</sub>
  <sub>`npm i -g dejavu-gates`</sub>
- **[liewcf/codex-notify-macos](https://github.com/liewcf/codex-notify-macos)** — macOS notification hook - get alerted when long-running tasks complete
  <sub>★ 5 · Shell · MIT · source · pushed 2026-02-26 · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/liewcf/codex-notify-macos.git`</sub>

## Plugins

- **[EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin)** — Compound Engineering plugin for Claude Code, Codex, and more. Structured multi-agent workflows
  <sub>★ 26.5k · TypeScript · MIT · clone · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/EveryInc/compound-engineering-plugin`</sub>
- **[hashgraph-online/awesome-codex-plugins](https://github.com/hashgraph-online/awesome-codex-plugins)** — The first plugin directory. Lists 12 official + ~20 community plugins with install instructions
  <sub>★ 1.7k · Python · Apache-2.0 · source · pushed 2026-12-24 · macOS</sub>
  <sub>`git clone https://github.com/hashgraph-online/awesome-codex-plugins.git`</sub>
- **[agent-sh/agentsys](https://github.com/agent-sh/agentsys)** — Plugin framework with dependency resolution and version management
  <sub>★ 1k · JavaScript · MIT · npm · pushed 2026-12-05 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @avifen/agentsys`</sub>
- **[chipfighter/context-attachment-manager](https://github.com/chipfighter/context-attachment-manager)** — Multimodal context management plugin for Codex and Claude Code that keeps original images and exact tool logs retrievable after compaction
  <sub>★ 969 · TypeScript · MIT · source · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/chipfighter/context-attachment-manager.git`</sub>
- **[regenrek/codex-1up](https://github.com/regenrek/codex-1up)** — Bootstrap tool that installs Codex CLI plus curated power tools and an AGENTS.md template. Three profiles: balanced, safe, yolo
  <sub>★ 432 · TypeScript · npm · pushed 2026-11-22 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`npm install -g codex-1up`</sub>
- **[firecrawl/skills](https://github.com/firecrawl/skills)** — Official Firecrawl Codex plugin (.codex-plugin/) adding web search, scraping, crawling, and browser interaction skills; requires Firecrawl API (free tier available)
  <sub>★ 211 · ISC · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add firecrawl/skills`</sub>
- **[SupportPages-io/wtfm](https://github.com/SupportPages-io/wtfm)** — Codex plugin and local MCP server that writes end-user documentation from your codebase with locally rendered UI screenshots
  <sub>★ 129 · JavaScript · Apache-2.0 · script · pushed 2026-12-08 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://wtfm.sh/install | bash`</sub>
- **[beefiker/superloopy](https://github.com/beefiker/superloopy)** — Lightweight loop-engineering plugin for Codex, Claude Code, and Antigravity enforcing repo-local evidence gates and proof-of-done receipts
  <sub>★ 116 · JavaScript · MIT · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx superloopy@latest`</sub>
- **[shitianfang/jev-use](https://github.com/shitianfang/jev-use)** — Codex, Claude Code, and Pi plugin (npx -y jev-use install) offloading no-text judgment steps to a fast judgment model with typed escalation
  <sub>★ 91 · JavaScript · MIT · npx · pushed 2026-09-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y jev-use install # wires Claude Code, Codex, and pi — whichever it finds`</sub>
- **[archcore-ai/archcore](https://github.com/archcore-ai/archcore)** — Spec-driven development and Git-backed context engineering CLI with native Codex CLI plugin installation
  <sub>★ 82 · TypeScript · Apache-2.0 · psh · pushed 2026-12-24 · Win · WSL2 · macOS? · Linux?</sub>
  <sub>`irm https://archcore.ai/install.ps1 | iex`</sub>
- **[Kanevry/session-orchestrator](https://github.com/Kanevry/session-orchestrator)** — Workflow plugin for Codex CLI and Claude Code that plans from repository issues, runs scoped work in checked waves, and hands off session state
  <sub>★ 54 · JavaScript · MIT · source · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Kanevry/session-orchestrator.git`</sub>
- **[xmm/codex-bmad-skills](https://github.com/xmm/codex-bmad-skills)** — BMAD methodology plugin - structured planning, design, and implementation workflow
  <sub>★ 46 · Shell · source · pushed 2026-12-23 · Win?</sub>
  <sub>`git clone https://github.com/xmm/codex-bmad-skills.git`</sub>
- **[MetaMask/agent-skills](https://github.com/MetaMask/agent-skills)** — Official MetaMask Agent Wallet plugin (codex plugin marketplace add MetaMask/agent-skills) giving Codex self-custodial wallet operations
  <sub>★ 30 · Python · MIT · npm · pushed 2026-12-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @metamask/agent-wallet@latest`</sub>
- **[Graphify-Labs/graphify-codex-plugin](https://github.com/Graphify-Labs/graphify-codex-plugin)** — Code knowledge-graph plugin for Codex and ChatGPT providing symbol tracing, dependency impact checks, and shared team memory
  <sub>★ 13 · Apache-2.0 · source · pushed 2026-11-27</sub>
  <sub>`git clone https://github.com/Graphify-Labs/graphify-codex-plugin.git`</sub>

## Model Providers &amp; Proxies

- **[router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI)** — Wrap Codex, Claude Code, Gemini CLI as OpenAI-compatible API endpoints. Multi-account load balancing, streaming
  <sub>★ 61.2k · Go · MIT · source · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/router-for-me/CLIProxyAPI.git`</sub>
- **[lidge-jun/opencodex](https://github.com/lidge-jun/opencodex)** — Universal local provider gateway letting Codex CLI, App, and SDK run Claude, Gemini, DeepSeek, Ollama, and other models with multi-account pooling
  <sub>★ 19.2k · TypeScript · MIT · npm · pushed 2026-12-23 · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`npm install -g --allow-scripts=bun @bitkyc08/opencodex`</sub>
- **[raullenchai/Rapid-MLX](https://github.com/raullenchai/Rapid-MLX)** — Apple-Silicon-native MLX inference server exposing OpenAI /v1/responses and rapid-mlx launch codex for local models without client adapters
  <sub>★ 4.3k · Python · Apache-2.0 · uv · pushed 2026-12-24 · macOS</sub>
  <sub>`uv tool install rapid-mlx@latest`</sub>
- **[icebear0828/codex-proxy](https://github.com/icebear0828/codex-proxy)** — Lightweight local relay that converts Codex Desktop's Responses API to multiple protocol interfaces (OpenAI, Anthropic, Gemini)
  <sub>★ 1.9k · TypeScript · npm · pushed 2026-12-24 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`npm install -g @icebear0828/codex-proxy`</sub>
- **[lich0821/ccNexus](https://github.com/lich0821/ccNexus)** — Intelligent API gateway for Claude Code and Codex CLI. Rotate endpoints, monitor usage, seamlessly integrate OpenAI, Gemini, and others
  <sub>★ 956 · Go · MIT · source · pushed 2026-10-30 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/lich0821/ccNexus.git`</sub>
- **[codingmoh/open-codex](https://github.com/codingmoh/open-codex)** — Open-source Codex-inspired CLI running 100% locally with Ollama. No API key required, offline capable
  <sub>★ 696 · Python · MIT · pipx · pushed 2026-10-20 · Win · WSL2? · macOS · Linux</sub>
  <sub>`pipx install open-codex`</sub>
- **[feiskyer/codex-settings](https://github.com/feiskyer/codex-settings)** — Ready-to-use configs for LiteLLM, Ollama, LM Studio, OpenRouter, and Azure OpenAI
  <sub>★ 249 · Python · MIT · npx · pushed 2026-12-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add feiskyer/codex-settings`</sub>
- **[Edward-lyz/codex-mixin](https://github.com/Edward-lyz/codex-mixin)** — Cross-platform local gateway that mixes custom third-party model providers alongside your official ChatGPT subscription in Codex CLI and Desktop
  <sub>★ 195 · Rust · brew · pushed 2026-12-23 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`brew tap edward-lyz/codex-mixin https://github.com/Edward-lyz/codex-mixin`</sub>
- **[teabranch/open-responses-server](https://github.com/teabranch/open-responses-server)** — OpenAI Responses API-compatible server. Run Codex with local models
  <sub>★ 184 · Python · MIT · pip · pushed 2026-04-08 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install open-responses-server`</sub>
- **[vayungodara/cliproxy-rs](https://github.com/vayungodara/cliproxy-rs)** — Single-binary Rust port of CLIProxyAPI routing DeepSeek, GLM, Kimi, and OpenRouter into Codex CLI with a built-in quota dashboard
  <sub>★ 104 · Rust · MIT · psh · pushed 2026-12-20 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`irm https://raw.githubusercontent.com/vayungodara/cliproxy-rs/master/install.ps1 | iex`</sub>
- **[ben-vargas/ai-sdk-provider-codex-cli](https://github.com/ben-vargas/ai-sdk-provider-codex-cli)** — Vercel AI SDK provider for Codex. Use Codex in your AI applications
  <sub>★ 75 · TypeScript · MIT · source · pushed 2026-11-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ben-vargas/ai-sdk-provider-codex-cli.git`</sub>
- **[maksimzayats/acodex](https://github.com/maksimzayats/acodex)** — Typed Python SDK for the Codex CLI (sync/async, streaming JSONL events, structured items)
  <sub>★ 59 · Python · MIT · uv · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install acodex`</sub>
- **[geeks-accelerator/ollama-herd](https://github.com/geeks-accelerator/ollama-herd)** — Self-hosted OpenAI Responses API router distributing Codex CLI workloads across local Ollama and MLX instances on your LAN
  <sub>★ 43 · Python · MIT · pip · pushed 2026-12-23 · macOS</sub>
  <sub>`pip install ollama-herd`</sub>
- **[lzjever/air-gapped](https://github.com/lzjever/air-gapped)** — Portable Codex CLI + vLLM for air-gapped/offline use
  <sub>★ 18 · Shell · MIT · source · pushed 2026-03-02 · WSL2? · Linux?</sub>
  <sub>`git clone https://github.com/lzjever/air-gapped.git`</sub>
- **[miniLV/Jev-Auto-Router](https://github.com/miniLV/Jev-Auto-Router)** — Turn-pinned model and reasoning-effort routing proxy built specifically for Codex CLI
  <sub>★ 11 · TypeScript · Apache-2.0 · npm · pushed 2026-10-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g jev-auto-router`</sub>
- **[apimasterai/codex-provider-switcher](https://github.com/apimasterai/codex-provider-switcher)** — Switch local provider profiles and align Codex Desktop history metadata, with backups before changes
  <sub>★ 9 · Python · MIT · psh · pushed 2026-10-01 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/apimasterai/codex-provider-switcher/v0.3.3/install.ps1 | iex`</sub>

## Account &amp; Auth

- **[jlcodes99/cockpit-tools](https://github.com/jlcodes99/cockpit-tools)** — Universal AI IDE account manager for Codex, GitHub Copilot, Windsurf, Kiro, Cursor, Gemini CLI. Multi-account switching, quota monitoring
  <sub>★ 22.6k · Rust · brew · pushed 2026-12-23 · Win · WSL2 · macOS · Linux</sub>
  <sub>`brew tap jlcodes99/cockpit-tools https://github.com/jlcodes99/cockpit-tools`</sub>
- **[qxcnm/Codex-Manager](https://github.com/qxcnm/Codex-Manager)** — Codex CLI account management and switching tool with local gateway forwarding
  <sub>★ 3.1k · Rust · AGPL-3.0 · source · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/qxcnm/Codex-Manager.git`</sub>
- **[Loongphy/codex-auth](https://github.com/Loongphy/codex-auth)** — CLI to switch and manage multiple Codex accounts with usage stats and automatic switching
  <sub>★ 3k · Zig · MIT · npm · pushed 2026-12-03 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @loongphy/codex-auth`</sub>
- **[numman-ali/opencode-openai-codex-auth](https://github.com/numman-ali/opencode-openai-codex-auth)** — Use your ChatGPT Plus/Pro subscription as a Codex auth source. The most popular auth tool
  <sub>★ 2.2k · TypeScript · npx · pushed 2026-01-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y opencode-openai-codex-auth@latest`</sub>
- **[Lampese/codex-switcher](https://github.com/Lampese/codex-switcher)** — Switch between multiple OpenAI accounts. Useful for work/personal separation
  <sub>★ 996 · Rust · MIT · clone · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/Lampese/codex-switcher.git`</sub>
- **[liuzhao1225/codex-account-switcher](https://github.com/liuzhao1225/codex-account-switcher)** — Native macOS and Windows menu bar app for switching local Codex CLI and Desktop accounts and monitoring 5-hour/weekly quotas
  <sub>★ 227 · Swift · MIT · clone · pushed 2026-12-23 · Win · macOS</sub>
  <sub>`git clone https://github.com/liuzhao1225/codex-account-switcher.git`</sub>
- **[Ducksss/codex-profiles](https://github.com/Ducksss/codex-profiles)** — Run Codex CLI with named CODEX_HOME profiles that keep account configuration and local session state separate
  <sub>★ 206 · Shell · MIT · brew · pushed 2026-12-21 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`brew install Ducksss/tap/codex-profile`</sub>
- **[burakdede/aisw](https://github.com/burakdede/aisw)** — AI Switcher (aisw) - CLI utility to manage multiple accounts for Claude Code, Codex CLI, and Gemini CLI
  <sub>★ 175 · Rust · MIT · cargo · pushed 2026-12-18 · Win · WSL2? · macOS · Linux</sub>
  <sub>`cargo install aisw`</sub>
- **[errhythm/ccswap](https://github.com/errhythm/ccswap)** — Terminal dashboard and CLI managing multiple Codex CLI and Claude Code logins with automatic quota-aware account rotation
  <sub>★ 135 · Python · MIT · npx · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx skills add errhythm/ccswap --skill ccswap-orchestration`</sub>
- **[agentrhq/authsome](https://github.com/agentrhq/authsome)** — Local credential gateway and encrypted vault injecting OAuth2 or API keys at request time so Codex never reads raw credentials
  <sub>★ 114 · Python · MIT · npx · pushed 2026-07-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add agentrhq/authsome`</sub>
- **[bashar94/codex-cli-account-switcher](https://github.com/bashar94/codex-cli-account-switcher)** — Simple account switcher with profile support
  <sub>★ 84 · Shell · MIT · clone · pushed 2026-04-19 · macOS</sub>
  <sub>`git clone https://github.com/bashar94/codex-cli-account-switcher.git`</sub>
- **[bddiudiu/cpa-codex-auth-sweep-cliproxy](https://github.com/bddiudiu/cpa-codex-auth-sweep-cliproxy)** — Auth proxy for enterprise SSO environments
  <sub>★ 27 · Python · source · pushed 2026-03-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/bddiudiu/cpa-codex-auth-sweep-cliproxy.git`</sub>
- **[Holden-Lin/claudex-switch](https://github.com/Holden-Lin/claudex-switch)** — Source-available local CLI multi-account launcher for Codex and Claude Code with isolated --run sessions and a live quota dashboard
  <sub>★ 21 · TypeScript · npx · pushed 2026-12-23 · Win? · WSL2? · macOS · Linux</sub>
  <sub>`npx @claudex-switch/wrapped`</sub>
- **[frndchagas/codex-account](https://github.com/frndchagas/codex-account)** — Switch between multiple Codex CLI accounts without signing out or triggering server-side token revocation
  <sub>★ 10 · Shell · MIT · brew · pushed 2026-09-15 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`brew install frndchagas/tap/codex-account`</sub>

## Cross-Agent Tools

- **[chenhg5/cc-connect](https://github.com/chenhg5/cc-connect)** — Bridge Codex/Claude Code to 10 messaging platforms (Telegram, Slack, DingTalk, WeChat Work, LINE). No public IP required
  <sub>★ 16.7k · Go · npm · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g cc-connect`</sub>
- **[SeemSeam/claude_codex_bridge](https://github.com/SeemSeam/claude_codex_bridge)** — Real-time multi-AI collaboration: Claude, Codex, Gemini in simultaneous split-pane sessions with persistent context
  <sub>★ 3.7k · Python · npm · pushed 2026-12-06 · WSL2 · macOS · Linux</sub>
  <sub>`npm install -g @seemseam/ccb@latest`</sub>
- **[op7418/Claude-to-IM-skill](https://github.com/op7418/Claude-to-IM-skill)** — Bridge Claude Code / Codex to IM platforms. Chat with AI coding agents from Telegram, Discord, or Feishu/Lark
  <sub>★ 2.9k · TypeScript · MIT · npx · pushed 2026-03-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add op7418/Claude-to-IM-skill`</sub>
- **[pchalasani/claude-code-tools](https://github.com/pchalasani/claude-code-tools)** — Practical productivity tools for Claude Code and Codex CLI: session management, terminal automation, voice integration
  <sub>★ 2k · Python · MIT · npx · pushed 2026-12-23 · WSL2 · macOS? · Linux</sub>
  <sub>`npx skills add pchalasani/claude-code-tools -s voxtype-install`</sub>
- **[reason-machines/reason-network](https://github.com/reason-machines/reason-network)** — Peer-to-peer network enabling Codex, Claude Code, Cursor, and Gemini CLI sessions across machines and teammates to discover and message each other
  <sub>★ 1.9k · Rust · Apache-2.0 · psh · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://reasonmachines.com/network/install.ps1 | iex`</sub>
- **[alookai/alook](https://github.com/alookai/alook)** — Local-first group chat workspace where humans collaborate with Codex, Claude Code, and Cursor agents in shared rooms
  <sub>★ 1.7k · TypeScript · Apache-2.0 · npx · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx @alook/app onboard`</sub>
- **[DeepMyst/Mysti](https://github.com/DeepMyst/Mysti)** — Universal agent orchestrator. Route tasks between Codex, Claude Code, and Gemini CLI based on model strengths
  <sub>★ 1.2k · TypeScript · Apache-2.0 · source · pushed 2026-12-01 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/DeepMyst/Mysti.git`</sub>
- **[catlog22/maestro-flow](https://github.com/catlog22/maestro-flow)** — Workflow orchestration with Codex and other CLI backends; successor to the archived Claude Code Workflow
  <sub>★ 585 · TypeScript · npm · pushed 2026-10-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g maestro-flow@0.5.82`</sub>
- **[josstei/maestro-orchestrate](https://github.com/josstei/maestro-orchestrate)** — Multi-agent orchestration platform for Gemini CLI, Claude Code, and Codex - 22 specialists, parallel subagents, persistent sessions
  <sub>★ 495 · JavaScript · Apache-2.0 · clone · pushed 2026-11-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/josstei/maestro-orchestrate`</sub>
- **[dsifry/metaswarm](https://github.com/dsifry/metaswarm)** — Self-improving multi-agent orchestration: 18 agents, 13 skills, TDD enforcement, quality gates
  <sub>★ 461 · Shell · MIT · npx · pushed 2026-12-19 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx metaswarm init`</sub>
- **[raysonmeng/agent-bridge](https://github.com/raysonmeng/agent-bridge)** — Local bidirectional bridge enabling live peer collaboration, mid-turn review, and quota handoff between Claude Code and Codex in one session
  <sub>★ 451 · TypeScript · MIT · npm · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @raysonmeng/agentbridge`</sub>
- **[aindeev/agent-chrome-relay](https://github.com/aindeev/agent-chrome-relay)** — Lets Codex, Claude Code, and Cursor interact with your signed-in macOS Chrome browser in background tabs
  <sub>★ 176 · Go · MIT · clone · pushed 2026-11-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/aindeev/agent-chrome-relay`</sub>
- **[splashxmoon/friday-code](https://github.com/splashxmoon/friday-code)** — Cross-agent swarm runner coordinating your logged-in Codex, Claude Code, and local models on shared engineering tasks
  <sub>★ 174 · TypeScript · MIT · npx · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx github:splashxmoon/friday-code`</sub>
- **[saksham10arora-dotcom/ecx](https://github.com/saksham10arora-dotcom/ecx)** — Shared local memory, danger guard, and mobile access layer bridging Codex (AGENTS.md), Claude Code, Cursor, and OpenCode
  <sub>★ 156 · Python · MIT · clone · pushed 2026-12-23 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/saksham10arora-dotcom/ecx`</sub>
- **[ParthJadhav/SpaceO](https://github.com/ParthJadhav/SpaceO)** — Gives Codex (spaceo setup --client codex) its own virtual macOS display for GUI testing without taking over your cursor or screen
  <sub>★ 146 · Swift · MIT · script · pushed 2026-12-24 · macOS</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/ParthJadhav/SpaceO/main/install.sh | bash`</sub>
- **[oil-oil/codex](https://github.com/oil-oil/codex)** — Claude Code skill for delegating coding tasks to Codex CLI
  <sub>★ 109 · PowerShell · npx · pushed 2026-12-03 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add oil-oil/codex -g -y`</sub>
- **[aytzey/showagent](https://github.com/aytzey/showagent)** — Terminal session picker that converts and transfers live conversation context natively between Codex, Claude Code, Gemini CLI, and OpenCode
  <sub>★ 75 · Go · MIT · go · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux</sub>
  <sub>`go install github.com/aytzey/showagent/cmd/showagent@latest`</sub>
- **[athola/skrills](https://github.com/athola/skrills)** — Cross-platform skill format. Write once, use in Codex and Claude Code
  <sub>★ 70 · Rust · MIT · cargo · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`cargo install skrills`</sub>
- **[abhishekgahlot2/codex-claude-bridge](https://github.com/abhishekgahlot2/codex-claude-bridge)** — Run Codex and Claude Code in tandem on the same codebase
  <sub>★ 64 · source · pushed 2026-10-08</sub>
  <sub>`git clone https://github.com/abhishekgahlot2/codex-claude-bridge.git`</sub>
- **[codecast-sh/codecast](https://github.com/codecast-sh/codecast)** — Syncs Codex, Claude Code, and Cursor sessions across machines and switches active tasks mid-flight (cast switch --agent codex)
  <sub>★ 56 · TypeScript · MIT · psh · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm codecast.sh/install.ps1 | iex`</sub>
- **[slash9494/ai-config-sync-manager](https://github.com/slash9494/ai-config-sync-manager)** — Continuous, lossless bidirectional sync of rules, skills, agents, MCP servers, hooks, and permissions between Claude Code and Codex
  <sub>★ 50 · JavaScript · MIT · npm · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g ai-config-sync-manager`</sub>
- **[lbb00/ai-rules-sync](https://github.com/lbb00/ai-rules-sync)** — Sync AGENTS.md ↔ CLAUDE.md ↔ .cursorrules. One source, all formats
  <sub>★ 40 · TypeScript · Unlicense · npm · pushed 2026-08-20 · macOS</sub>
  <sub>`npm install -g ai-rules-sync`</sub>
- **[jcputney/agent-peer-review](https://github.com/jcputney/agent-peer-review)** — Codex reviews Claude Code's output (and vice versa). Catches model-specific blind spots
  <sub>★ 34 · Shell · MIT · source · pushed 2026-08-06 · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/jcputney/agent-peer-review.git`</sub>
- **[Leoyang183/sync-agents-settings](https://github.com/Leoyang183/sync-agents-settings)** — Sync MCP server configs from Claude Code to Gemini CLI, Codex CLI, OpenCode, Kiro, Cursor. One command, all agents
  <sub>★ 7 · TypeScript · MIT · npm · pushed 2026-03-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g sync-agents-settings`</sub>

## Session &amp; Workflow Management

- **[UfoMiao/zcf](https://github.com/UfoMiao/zcf)** — Zero-config workflow framework. Chain prompts, branch on results, auto-retry failures
  <sub>★ 6.1k · TypeScript · MIT · npx · pushed 2026-12-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx zcf # edit the config in the terminal`</sub>
- **[gotalab/cc-sdd](https://github.com/gotalab/cc-sdd)** — Spec-driven development workflow. Write specs, Codex implements, auto-validates against spec
  <sub>★ 3.8k · TypeScript · MIT · npx · pushed 2026-10-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx cc-sdd@latest`</sub>
- **[ryfineZ/codex-session-patcher](https://github.com/ryfineZ/codex-session-patcher)** — Lightweight Python tool to clean AI refusal responses from Codex CLI session files
  <sub>★ 3.1k · Python · clone · pushed 2026-10-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ryfineZ/codex-session-patcher.git`</sub>
- **[the-open-engine/zeroshot](https://github.com/the-open-engine/zeroshot)** — Zero-shot task runner. Describe what you want in plain English, get a working codebase
  <sub>★ 2.4k · Rust · MIT · npm · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @the-open-engine-company/zeroshot`</sub>
- **[standardagents/dmux](https://github.com/standardagents/dmux)** — Dev agent multiplexer: isolated tmux pane + Git worktree per task. Supports 11+ agents including Codex
  <sub>★ 1.8k · HTML · MIT · npm · pushed 2026-08-16 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install -g dmux`</sub>
- **[Dicklesworthstone/coding_agent_session_search](https://github.com/Dicklesworthstone/coding_agent_session_search)** — Unified TUI and CLI to index and search local coding agent session history across 11+ providers including Codex
  <sub>★ 1.4k · Rust · scoop · pushed 2026-12-23 · Win · WSL2 · macOS · Linux</sub>
  <sub>`scoop bucket add dicklesworthstone https://github.com/Dicklesworthstone/scoop-bucket scoop install dicklesworthstone/cass`</sub>
- **[kbwo/ccmanager](https://github.com/kbwo/ccmanager)** — TUI session manager for Claude Code / Gemini CLI / Codex CLI / Cursor Agent / Copilot CLI / OpenCode and more
  <sub>★ 1.3k · TypeScript · MIT · npm · pushed 2026-12-03 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install -g ccmanager`</sub>
- **[Continuum-AI-Corp/OrcaReplay](https://github.com/Continuum-AI-Corp/OrcaReplay)** — Record, replay, fork, and debug Codex CLI sessions offline from saved traces without re-calling models
  <sub>★ 1.2k · TypeScript · Apache-2.0 · npm · pushed 2026-10-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g orcareplay # the package is orcareplay`</sub>
- **[kunal12203/GrapeRoot](https://github.com/kunal12203/GrapeRoot)** — Persistent context and a code knowledge graph for coding agents, with a Codex CLI launcher
  <sub>★ 1.1k · PowerShell · Apache-2.0 · scoop · pushed 2026-09-03 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`scoop bucket add dual-graph https://github.com/kunal12203/scoop-dual-graph scoop install dual-graph`</sub>
- **[jazzyalex/agent-sessions](https://github.com/jazzyalex/agent-sessions)** — Local-first macOS app to browse, full-text search, analyze, and resume Codex CLI, Desktop, and VS Code session history
  <sub>★ 978 · Swift · MIT · brew · pushed 2026-12-19 · macOS</sub>
  <sub>`brew install --cask jazzyalex/agent-sessions/agent-sessions`</sub>
- **[es617/claude-replay](https://github.com/es617/claude-replay)** — Convert AI coding agent sessions (Claude Code, Cursor, Codex) into self-contained, embeddable HTML replays
  <sub>★ 865 · JavaScript · MIT · npm · pushed 2026-12-11 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g claude-replay`</sub>
- **[wainmann/agent-manager](https://github.com/wainmann/agent-manager)** — Terminal session manager and multiplexer for running Codex (--tool codex), Claude Code, and Gemini CLI in parallel worktrees with agent handoffs
  <sub>★ 745 · Go · Apache-2.0 · scoop · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`scoop bucket add yoanwai https://github.com/YoanWai/scoop-bucket scoop install yoanwai/agent-manager`</sub>
- **[mixpeek/amux](https://github.com/mixpeek/amux)** — Open-source agent multiplexer. Run dozens of parallel Codex/Claude agents unattended via tmux. Self-healing watchdog
  <sub>★ 598 · Rust · script · pushed 2026-12-24 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://amux.io/install.sh | bash`</sub>
- **[receptron/mulmoterminal](https://github.com/receptron/mulmoterminal)** — Local tmux-backed browser terminal grid for running parallel Codex (--agent codex) and Claude Code PTY sessions with live status indicators
  <sub>★ 298 · TypeScript · MIT · npm · pushed 2026-12-24 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install -g mulmoterminal`</sub>
- **[GhabiX/SpineCodex](https://github.com/GhabiX/SpineCodex)** — Open-source Codex distribution using subtask-tree context compilation for long-horizon coding tasks
  <sub>★ 164 · Rust · Apache-2.0 · npm · pushed 2026-12-16 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @spinejit/spine-codex@latest`</sub>
- **[songyb111-gachon/codex-auto-resume-windows](https://github.com/songyb111-gachon/codex-auto-resume-windows)** — Windows utility that automatically resumes interrupted Codex Desktop conversations after usage-limit resets or temporary errors
  <sub>★ 154 · Python · MIT · source · pushed 2026-12-24 · Win</sub>
  <sub>`git clone https://github.com/songyb111-gachon/codex-auto-resume-windows.git`</sub>
- **[OpenCoven/coven](https://github.com/OpenCoven/coven)** — Local-first project-scoped session runtime with durable state and authority boundaries across Codex and Claude Code
  <sub>★ 81 · Rust · MIT · npm · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @opencoven/cli`</sub>
- **[Spobi/context-carwash](https://github.com/Spobi/context-carwash)** — Context window size monitor and /wash handoff workflow for resetting long Codex and Claude Code sessions cleanly
  <sub>★ 76 · JavaScript · MIT · npx · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx context-carwash install`</sub>
- **[GreenSheep01201/Claw-Kanban](https://github.com/GreenSheep01201/Claw-Kanban)** — AI Agent Orchestration Kanban Board. Route tasks to Claude Code, Codex CLI, and Gemini CLI with role-based auto-assignment
  <sub>★ 75 · TypeScript · Apache-2.0 · psh · pushed 2026-02-15 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/GreenSheep01201/Claw-Kanban/main/install.ps1 | iex`</sub>
- **[re-cinq/shift-log](https://github.com/re-cinq/shift-log)** — Automatically saves coding agents' conversations in Git Notes. Works with Codex, Claude Code, Gemini CLI, OpenCode
  <sub>★ 53 · Go · script · pushed 2026-09-12 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/re-cinq/shift-log/master/scripts/install.sh | bash`</sub>
- **[2ue/ccman](https://github.com/2ue/ccman)** — Tool for managing Claude Code + Codex API + Gemini CLI + OpenCode service provider configurations
  <sub>★ 51 · TypeScript · source · pushed 2026-09-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/2ue/ccman.git`</sub>
- **[lucasbabur/cutokyo](https://github.com/lucasbabur/cutokyo)** — Local desktop app, CLI, and read-only MCP server to search, resume, and analyze Codex, Claude Code, and OpenCode sessions
  <sub>★ 50 · Rust · Apache-2.0 · npm · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install --global cutokyo`</sub>
- **[waskosky/agent-cli-farm](https://github.com/waskosky/agent-cli-farm)** — Tmux manager for running, monitoring, saving, and restoring Codex and other agent CLI sessions
  <sub>★ 35 · Python · MIT · source · pushed 2026-12-19 · WSL2 · macOS? · Linux</sub>
  <sub>`git clone https://github.com/waskosky/agent-cli-farm.git`</sub>
- **[joseferben/hands-please](https://github.com/joseferben/hands-please)** — Human-in-the-loop workflow. Codex pauses at decision points and asks for your input
  <sub>★ 32 · TypeScript · npx · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx hands-please --agent <agent-command> --check <check-command> --file-check <file-check-command> [options]`</sub>
- **[Ann-Diana/codex-claude-code-chat-exporter](https://github.com/Ann-Diana/codex-claude-code-chat-exporter)** — Local-first CLI and VS Code extension exporting Codex and Claude Code history to Markdown, HTML, DOCX, and searchable PDF
  <sub>★ 32 · JavaScript · MIT · source · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/Ann-Diana/codex-claude-code-chat-exporter.git`</sub>
- **[rxdt/loopgate_harness](https://github.com/rxdt/loopgate_harness)** — LoopGate runs Codex and other coding agents through repeated tasks with repository specs, commit gates, and quality checks
  <sub>★ 30 · Python · MIT · source · pushed 2026-12-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/rxdt/loopgate_harness.git`</sub>
- **[lsm1103/session-dashboard](https://github.com/lsm1103/session-dashboard)** — Browse and monitor historical session records of AI programming tools (Claude Code, Codex CLI, Cursor, Aider)
  <sub>★ 17 · TypeScript · npm · pushed 2026-03-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g session-dashboard`</sub>
- **[miniLV/coding-agent-memory](https://github.com/miniLV/coding-agent-memory)** — Compile local Codex and Claude Code sessions into an auditable Markdown wiki with a retrieval skill and Codex App automations
  <sub>★ 13 · JavaScript · Apache-2.0 · clone · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/miniLV/coding-agent-memory.git`</sub>
- **[manitofigh/codex-share](https://github.com/manitofigh/codex-share)** — Share and view Codex CLI conversations in the web
  <sub>★ 7 · Svelte · clone · pushed 2026-03-19</sub>
  <sub>`git clone https://github.com/user/codex-share.git`</sub>

## CI/CD &amp; Automation

- **[agentrail-co/software-factory](https://github.com/agentrail-co/software-factory)** — Local-first software factory running Codex CLI in isolated sandboxes with offline deterministic verification gates and commit-level human approval
  <sub>★ 141 · TypeScript · Apache-2.0 · npm · pushed 2026-12-24 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`npm i -g agentrail-factory`</sub>
- **[onurkanbakirci/awesome-codex-automations](https://github.com/onurkanbakirci/awesome-codex-automations)** — 35 automation recipes organized by category: code quality, CI/CD, releases, deps, security
  <sub>★ 45 · MIT · source · pushed 2026-02-03</sub>
  <sub>`git clone https://github.com/onurkanbakirci/awesome-codex-automations.git`</sub>
- **[zhuhaow/codex-fixes](https://github.com/zhuhaow/codex-fixes)** — Diagnostic CLI that checks local Codex CLI installations for known issues and applies community-maintained fixes
  <sub>★ 23 · Astro · MIT · npx · pushed 2026-07-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx codex-fixes@latest`</sub>
- **[benthompsondev/usageloop](https://github.com/benthompsondev/usageloop)** — Opt-in scheduler for starting and rolling five-hour Codex allowance windows on Windows and Linux with banked-reset reminders
  <sub>★ 22 · Python · MIT · source · pushed 2026-12-23 · Win · WSL2? · Linux?</sub>
  <sub>`git clone https://github.com/benthompsondev/usageloop.git`</sub>
- **[Adashuai5/quota-autopilot](https://github.com/Adashuai5/quota-autopilot)** — Schedule background Codex and Claude Code tasks around subscription quota, reset windows, and recent human activity
  <sub>Python · MIT · source · pushed 2026-08-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Adashuai5/quota-autopilot.git`</sub>

## Monitoring &amp; Analytics

- **[steipete/CodexBar](https://github.com/steipete/CodexBar)** — macOS menu bar app showing usage stats for Codex, Claude, Cursor, Gemini without login. On-device parsing
  <sub>★ 23.9k · Swift · MIT · brew · pushed 2026-12-24 · macOS</sub>
  <sub>`brew install --cask codexbar`</sub>
- **[ccusage/ccusage](https://github.com/ccusage/ccusage)** — Analyze local Codex and Claude Code usage with CLI reports and token-cost breakdowns
  <sub>★ 20k · Rust · MIT · source · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ccusage/ccusage.git`</sub>
- **[junhoyeo/tokscale](https://github.com/junhoyeo/tokscale)** — CLI + TUI + web dashboard tracking token usage across 16+ AI coding platforms. Rust core, contribution graphs, leaderboard
  <sub>★ 6.1k · Rust · MIT · npx · pushed 2026-12-24 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`npx tokscale@latest`</sub>
- **[graykode/abtop](https://github.com/graykode/abtop)** — Like htop but for AI coding agents. Monitor Claude Code and Codex CLI sessions, tokens, context window, rate limits in real-time
  <sub>★ 3.9k · Rust · MIT · cargo · pushed 2026-09-14 · WSL2 · macOS · Linux</sub>
  <sub>`cargo install abtop`</sub>
- **[Atoll92/agent-standup](https://github.com/Atoll92/agent-standup)** — Local live status board (VS Code, terminal, desktop) showing which Codex and Claude Code sessions are working, blocked, or waiting
  <sub>★ 484 · HTML · MIT · npm · pushed 2026-12-16 · WSL2 · macOS? · Linux</sub>
  <sub>`npm i -g @double_geste/agent-standup`</sub>
- **[vivekchand/clawmetry](https://github.com/vivekchand/clawmetry)** — Self-hosted observability dashboard and kill switch reading local Codex, Claude Code, and Cursor logs for tool calls, tokens, and spend
  <sub>★ 443 · Python · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add vivekchand/clawmetry --skill agent-kill-switch`</sub>
- **[koorchik/swarmy](https://github.com/koorchik/swarmy)** — Real-time terminal analytics dashboard reading Codex rollouts alongside Claude Code and Antigravity for live threads, API-equivalent spend, and weekly limits
  <sub>★ 158 · Rust · Apache-2.0 · cargo · pushed 2026-12-23 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`cargo install --locked --git https://github.com/koorchik/swarmy # the latest main`</sub>
- **[Lyl101010/antigravity-codex-monitor](https://github.com/Lyl101010/antigravity-codex-monitor)** — Native Antigravity MCP App side-panel monitor and launcher for dispatching and steering concurrent local Codex CLI runs
  <sub>★ 144 · Python · MIT · clone · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Lyl101010/antigravity-codex-monitor.git`</sub>
- **[nickelsec/bough](https://github.com/nickelsec/bough)** — Single Go binary reading local Codex CLI and Claude Code session logs to map tasks, commits, keyboard time, and token cost offline
  <sub>★ 134 · Go · MIT · psh · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://www.bough.run/install.ps1 | iex`</sub>
- **[Necmttn/ax](https://github.com/Necmttn/ax)** — Local-first agent experience and telemetry graph over Codex and Claude Code history with cost, skill/hook, and recall views
  <sub>★ 125 · TypeScript · AGPL-3.0 · npx · pushed 2026-12-23 · Win? · WSL2? · macOS · Linux</sub>
  <sub>`npx skills add Necmttn/ax # agent skills: setup, retro, extract-workflow, dojo, …`</sub>
- **[poweruserz/OpenTokenUsage](https://github.com/poweruserz/OpenTokenUsage)** — Windows 11 tray and taskbar monitor tracking live Codex and Claude Code sessions, weekly/5-hour limits, pace, and project costs
  <sub>★ 101 · TypeScript · MIT · winget · pushed 2026-12-23 · Win · WSL2</sub>
  <sub>`winget install PowerUserZ.OpenTokenUsage`</sub>
- **[jeongwookie/WhereMyTokens](https://github.com/jeongwookie/WhereMyTokens)** — Local-first Windows tray monitor for Codex and Claude Code token usage, cache efficiency, costs, and rate limits
  <sub>★ 92 · TypeScript · MIT · source · pushed 2026-12-04 · Win · macOS?</sub>
  <sub>`git clone https://github.com/jeongwookie/WhereMyTokens.git`</sub>
- **[fahd09/watchtower](https://github.com/fahd09/watchtower)** — Monitor, inspect, and debug all API traffic between AI coding agents and their APIs with a real-time web dashboard
  <sub>★ 69 · HTML · MIT · npm · pushed 2026-11-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g watchtower-ai`</sub>
- **[NihilDigit/waybar-ai-usage](https://github.com/NihilDigit/waybar-ai-usage)** — Waybar widget showing real-time Codex token usage and costs. Linux desktop integration
  <sub>★ 55 · Python · MIT · uv · pushed 2026-09-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install git+https://github.com/NihilDigit/waybar-ai-usage`</sub>
- **[HizTam/codex-history-viewer](https://github.com/HizTam/codex-history-viewer)** — Browse and search past Codex sessions with full context
  <sub>★ 53 · TypeScript · MIT · source · pushed 2026-12-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/HizTam/codex-history-viewer.git`</sub>
- **[yoavf/ai-sessions-mcp](https://github.com/yoavf/ai-sessions-mcp)** — MCP server that tracks session history, token usage, and cost across agents
  <sub>★ 32 · Go · MIT · script · pushed 2026-08-17 · Win · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://aisessions.dev/install.sh | bash`</sub>
- **[lorytek/PulseMeter](https://github.com/lorytek/PulseMeter)** — Windows tray app showing Codex usage limits, reset credits, and local project usage estimates
  <sub>★ 4 · C# · Apache-2.0 · source · pushed 2026-10-07 · Win</sub>
  <sub>`git clone https://github.com/lorytek/PulseMeter.git`</sub>

## Docker &amp; Sandboxing

- **[Codex Universal](https://github.com/openai/codex-universal)** — Official Docker base image. Pre-configured sandbox, multi-language support
  <sub>★ 1.1k · Dockerfile · source · pushed 2026-05-02 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/openai/codex-universal.git`</sub>
- **[madarco/agentbox](https://github.com/madarco/agentbox)** — Run Codex and Claude Code in isolated local Docker or VM sandboxes using your own skills, memories, and subscriptions
  <sub>★ 611 · TypeScript · MIT · clone · pushed 2026-12-18 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/madarco/agentbox`</sub>
- **[intentic/intentic](https://github.com/intentic/intentic)** — Self-hosted browser workspace running parallel codex exec agents in isolated Docker containers and Git worktrees
  <sub>★ 108 · TypeScript · MIT · script · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://intentic.dev/connect | sh -s -- <SETUP_CODE>`</sub>
- **[mostafasudo/worktree-compose](https://github.com/mostafasudo/worktree-compose)** — Zero-config Docker Compose manager and MCP server giving each parallel Codex Git worktree isolated ports, containers, and databases
  <sub>★ 61 · TypeScript · MIT · npm · pushed 2026-12-19 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g worktree-compose`</sub>
- **[Kernel-Hunter/mudroom](https://github.com/Kernel-Hunter/mudroom)** — macOS app and CLI running Codex CLI inside a local Linux micro-VM on a copy-on-write clone of your repo with PR-style diff review
  <sub>★ 26 · Swift · MIT · scoop · pushed 2026-12-24 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`scoop bucket add kernel-hunter https://github.com/Kernel-Hunter/scoop-bucket scoop install mudroom`</sub>
- **[finogeeks/finsafe](https://github.com/finogeeks/finsafe)** — OS-enforced zero-trust sandboxing for Codex CLI across Windows, macOS, and Linux, including a Windows Codex app-server wrapper
  <sub>★ 18 · JavaScript · source · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/finogeeks/finsafe.git`</sub>
- **[libops/cli-sandbox](https://github.com/libops/cli-sandbox)** — Docker sandbox container for Claude Code, Codex, Gemini CLI, and OpenCode
  <sub>★ 5 · Dockerfile · source · pushed 2026-12-24 · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/libops/cli-sandbox.git`</sub>
- **[itscooleric/clide](https://github.com/itscooleric/clide)** — Dockerized agentic terminal - Claude Code, Copilot, Codex CLI in one sandboxed container with egress firewall and web terminal
  <sub>★ 2 · Shell · MIT · clone · pushed 2026-04-23 · macOS</sub>
  <sub>`git clone https://github.com/itscooleric/clide`</sub>

## Comparisons

- **[duanyytop/agents-radar](https://github.com/duanyytop/agents-radar)** — Side-by-side benchmark of terminal AI agents on real coding tasks
  <sub>★ 1.2k · TypeScript · MIT · source · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/duanyytop/agents-radar.git`</sub>
- **[GitHub stars](https://img.shields.io/github/stars/openai/codex?style=flat-square)** — Closed source
  <sub>website</sub>
  <sub>`https://img.shields.io/github/stars/openai/codex?style=flat-square`</sub>
- **[Hacker News Discussion](https://news.ycombinator.com/item?id=43708025)** — Community comparison thread with real-world experiences
  <sub>website</sub>
  <sub>`https://news.ycombinator.com/item?id=43708025`</sub>
- **[Reddit AMA with Codex Team](https://www.reddit.com/r/ChatGPT/comments/1ko3tp1/ama_with_openai_codex_team/)** — Team answers questions about design decisions and how Codex differs from alternatives
  <sub>website</sub>
  <sub>`https://www.reddit.com/r/ChatGPT/comments/1ko3tp1/ama_with_openai_codex_team/`</sub>
- **[Codex vs Claude Code (Builder.io)](https://www.builder.io/blog/codex-vs-claude-code)** — Side-by-side comparison with concrete benchmarks and use-case recommendations
  <sub>website</sub>
  <sub>`https://www.builder.io/blog/codex-vs-claude-code`</sub>
- **[Claude Code vs OpenAI Codex (Northflank)](https://northflank.com/blog/claude-code-vs-openai-codex)** — Infrastructure-focused comparison covering deployment scenarios and cloud sandbox use cases
  <sub>website</sub>
  <sub>`https://northflank.com/blog/claude-code-vs-openai-codex`</sub>
- **[Claude Code vs Codex vs Gemini Code Assist (Educative)](https://www.educative.io/blog/claude-code-vs-codex-vs-gemini-code-assist)** — Three-way comparison covering benchmarks, pricing, IDE integrations, and developer experience
  <sub>website</sub>
  <sub>`https://www.educative.io/blog/claude-code-vs-codex-vs-gemini-code-assist`</sub>
- **[Testing AI Coding Agents Benchmark (Render)](https://render.com/blog/ai-coding-agents-benchmark)** — Real-world benchmark from Render comparing all major terminal coding agents on actual deployment and build tasks
  <sub>website</sub>
  <sub>`https://render.com/blog/ai-coding-agents-benchmark`</sub>
- **[Codex vs Gemini CLI (UI Bakery)](https://uibakery.io/blog/codex-vs-gemini-cli)** — Head-to-head comparison focusing on developer tooling, context window, and free tier access
  <sub>website</sub>
  <sub>`https://uibakery.io/blog/codex-vs-gemini-cli`</sub>

## Tutorials &amp; Articles

- **[Phelan164/codex-howto](https://github.com/Phelan164/codex-howto)** — Engineering-first OpenAI Codex curriculum with 14 modules, 9 installable skills, reproducible benchmarks, and review workflows
  <sub>★ 25 · Python · MIT · npx · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add Phelan164/codex-howto --skill engineering-loop -g -a codex -y`</sub>
- **[Codex Windows Permissions Guide](https://tgwise.com/guides/codex-windows-permissions/)** — Community guide to approval prompts, sandbox modes, and checking effective Windows permissions
  <sub>website</sub>
  <sub>`https://tgwise.com/guides/codex-windows-permissions/`</sub>
- **[How Codex is Built (Pragmatic Engineer)](https://newsletter.pragmaticengineer.com/p/how-codex-is-built)** — Deep technical dive into Codex's architecture. Rust, sandboxing, the TUI. Essential reading
  <sub>website</sub>
  <sub>`https://newsletter.pragmaticengineer.com/p/how-codex-is-built`</sub>
- **[Dogfood: Codex Builds Codex (Stack Overflow)](https://stackoverflow.blog/2026/02/24/dogfood-so-nutritious-it-s-building-the-future-of-sdlcs/)** — How the Codex team uses their own tool. Real-world workflow patterns
  <sub>website</sub>
  <sub>`https://stackoverflow.blog/2026/02/24/dogfood-so-nutritious-it-s-building-the-future-of-sdlcs/`</sub>
- **[How Codex Team Uses Their Agent (Every)](https://every.to/podcast/transcript-how-openai-s-codex-team-uses-their-coding-agent)** — Transcript of the team discussing daily usage, tips, and antipatterns
  <sub>website</sub>
  <sub>`https://every.to/podcast/transcript-how-openai-s-codex-team-uses-their-coding-agent`</sub>
- **[Why Humans are AI's Biggest Bottleneck (Lenny's Newsletter)](https://www.lennysnewsletter.com/p/why-humans-are-ais-biggest-bottleneck)** — Broader perspective on AI coding agents, with Codex as a case study
  <sub>website</sub>
  <sub>`https://www.lennysnewsletter.com/p/why-humans-are-ais-biggest-bottleneck`</sub>
- **[Apidog: OpenAI Codex CLI](https://apidog.com/blog/openai-codex-cli/)** — API-focused guide. Good for integrating Codex into existing toolchains
  <sub>website</sub>
  <sub>`https://apidog.com/blog/openai-codex-cli/`</sub>
- **[First Few Days with Codex CLI (Aman Mittal)](https://amanhimself.dev/blog/first-few-days-with-codex-cli/)** — Developer diary covering setup friction, AGENTS.md discovery, and honest first impressions
  <sub>website</sub>
  <sub>`https://amanhimself.dev/blog/first-few-days-with-codex-cli/`</sub>
- **[Codex CLI Quick Start: AGENTS.md, Prompts, Safety (JP Caparas)](https://jpcaparas.medium.com/codex-cli-quick-start-agents-md-better-prompts-safer-runs-36d7060fcf68)** — Focused guide on writing effective AGENTS.md files, prompt structuring, and approval-mode safety settings
  <sub>website</sub>
  <sub>`https://jpcaparas.medium.com/codex-cli-quick-start-agents-md-better-prompts-safer-runs-36d7060fcf68`</sub>
- **[From Broken Install to Multi-Agent Orchestration (Reza Rezvani)](https://alirezarezvani.medium.com/openai-codex-cli-from-broken-install-to-multi-agent-orchestration-production-guide-07d8b7d513ef)** — Battle-tested production guide from common install failures to multi-agent fan-out patterns
  <sub>website</sub>
  <sub>`https://alirezarezvani.medium.com/openai-codex-cli-from-broken-install-to-multi-agent-orchestration-production-guide-07d8b7d513ef`</sub>
- **[Commands, Agents, and Advanced Workflows (Another Coding Blog)](https://www.anothercodingblog.com/p/working-with-openais-codex-cli-commands)** — Full walkthrough of commands, AGENTS.md, subagent orchestration, MCP server setup, and CI/CD integration
  <sub>website</sub>
  <sub>`https://www.anothercodingblog.com/p/working-with-openais-codex-cli-commands`</sub>
- **[Porting Skills to OpenAI Codex (fsck.com)](https://blog.fsck.com/2025/10/27/skills-for-openai-codex/)** — Deep-dive on porting Claude Code's skills system to Codex CLI with a working SKILL.md authoring walkthrough
  <sub>website</sub>
  <sub>`https://blog.fsck.com/2025/10/27/skills-for-openai-codex/`</sub>
- **[Skills in OpenAI Codex (fsck.com)](https://blog.fsck.com/2025/12/19/codex-skills/)** — Follow-up covering the official skills feature flag launch, skill discovery, and invocation syntax
  <sub>website</sub>
  <sub>`https://blog.fsck.com/2025/12/19/codex-skills/`</sub>
- **[Codex CLI Automation: 3 Workflow Patterns (SmartScope)](https://smartscope.blog/en/generative-ai/chatgpt/codex-cli-automation-workflow-patterns/)** — Production-ready automation patterns: GitHub Actions integration, cron-triggered runs, and CI pipeline embedding
  <sub>website</sub>
  <sub>`https://smartscope.blog/en/generative-ai/chatgpt/codex-cli-automation-workflow-patterns/`</sub>
- **[How to Run Codex CLI Safely in GitHub Actions (SmartScope)](https://smartscope.blog/en/generative-ai/chatgpt/codex-cli-github-actions/)** — Security-focused guide to sandboxing Codex in CI, secret management, and approval policy configuration
  <sub>website</sub>
  <sub>`https://smartscope.blog/en/generative-ai/chatgpt/codex-cli-github-actions/`</sub>
- **[Deployment Workflows with Codex CLI (DeployHQ)](https://www.deployhq.com/blog/getting-started-with-openai-codex-cli-ai-powered-code-generation-from-your-terminal)** — Deployment-focused guide with practical examples for CI/CD pipelines and code review automation
  <sub>website</sub>
  <sub>`https://www.deployhq.com/blog/getting-started-with-openai-codex-cli-ai-powered-code-generation-from-your-terminal`</sub>
- **[Codex CLI Reference (turboai.dev)](https://www.turboai.dev/docs/codex)** — Release-tracked unofficial Codex CLI reference generated from source: hooks, plugins, config.toml keys, sandbox modes, and environment variables
  <sub>website</sub>
  <sub>`https://www.turboai.dev/docs/codex`</sub>
- **[How to Stop Codex Reading .env Files (VariantGate)](https://variantgate.com/articles/stop-codex-reading-env-files)** — Reproducible security walkthrough covering sandbox .env read behavior, permission profile deny rules, and remaining exposure vectors
  <sub>website</sub>
  <sub>`https://variantgate.com/articles/stop-codex-reading-env-files`</sub>
- **[Codex CLI on Windows: Install and Fix 'Not Recognized' (khadim.tech)](https://khadim.tech/blog/codex-windows)** — Windows 11 walkthrough covering the PowerShell installer, PATH fixes, sandbox setup prompts, and the /permissions menu
  <sub>website</sub>
  <sub>`https://khadim.tech/blog/codex-windows`</sub>

## Community

- **[GitHub Discussions](https://github.com/openai/codex/discussions)** — Official discussion forum. Feature requests, bug reports, tips
  <sub>Rust · Apache-2.0 · in-repo · pushed 2026-12-24</sub>
  <sub>`git clone https://github.com/openai/codex.git && cd codex/discussions`</sub>
- **[Reddit r/ChatGPT](https://www.reddit.com/r/ChatGPT/)** — Active discussions about Codex CLI in the broader ChatGPT community
  <sub>website</sub>
  <sub>`https://www.reddit.com/r/ChatGPT/`</sub>
- **[OpenAI Developer Forum](https://community.openai.com/)** — Official OpenAI community with Codex-specific threads
  <sub>website</sub>
  <sub>`https://community.openai.com/`</sub>
- **[@OpenAIDevs on X](https://x.com/OpenAIDevs)** — Official announcements and tips
  <sub>website</sub>
  <sub>`https://x.com/OpenAIDevs`</sub>
- **[@thsottiaux](https://x.com/thsottiaux)** — Tibo, Codex team
  <sub>website</sub>
  <sub>`https://x.com/thsottiaux`</sub>
- **[@embirico](https://x.com/embirico)** — Embiricos, Codex team
  <sub>website</sub>
  <sub>`https://x.com/embirico`</sub>
- **[@jxnlco](https://x.com/jxnlco)** — Jason, Codex team
  <sub>website</sub>
  <sub>`https://x.com/jxnlco`</sub>
- **[@romainhuet](https://x.com/romainhuet)** — Romain Huet, OpenAI DevRel
  <sub>website</sub>
  <sub>`https://x.com/romainhuet`</sub>
- **[@dkundel](https://x.com/dkundel)** — Dominik Kundel, OpenAI DevRel
  <sub>website</sub>
  <sub>`https://x.com/dkundel`</sub>
- **[@fouadmatin](https://x.com/fouadmatin)** — Fouad Matin, Codex team
  <sub>website</sub>
  <sub>`https://x.com/fouadmatin`</sub>
- **[@bolinfest](https://x.com/bolinfest)** — Bolin Fest, Codex team
  <sub>website</sub>
  <sub>`https://x.com/bolinfest`</sub>


---

Snapshot 2026-12-24. Stars, language, licence and last-push come from the GitHub API and drift daily.

Filter the same data in the browser on the [Atlas site](https://aaa.jeremyfhall.com/catalog/). Spreadsheet edition: retired. The last copy, built 2026-10-22, stays available but is no longer updated. The website is the maintained edition. Its last workbooks: [dark](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-DARK.xlsx) · [light](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-LIGHT.xlsx).
