# Awesome Agentic Atlas

**39 curated awesome-lists merged into one.** 20,563 entries, 12,683 distinct GitHub repos, 35,530,909 stars — each entry resolved to its repo and given a screenshot, an install line, and platform evidence for Windows, WSL2, macOS, Linux and Docker.

Every list below was made by someone else. This is not a new selection: it is their selections in one place, with the facts filled in and the overlap made visible.

Also here as a page you can filter in the browser, no download: **[the Atlas site](https://aaa.jeremyfhall.com/catalog/)**. Spreadsheet edition: retired. The last copy, built 2026-10-22, stays available but is no longer updated. The website is the maintained edition. Its last workbooks: [dark theme](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-DARK.xlsx) · [light theme](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-LIGHT.xlsx).

## Pick your platform

| Platform | Confirmed | Inferred | Total | Page |
|---|--:|--:|--:|---|
| **Windows** | 3,504 | 7,818 | 11,322 | [Windows](platforms/windows.md) · [inferred](platforms/windows-inferred.md) |
| **macOS** | 2,660 | 8,315 | 10,975 | [macOS](platforms/macos.md) · [inferred](platforms/macos-inferred.md) |
| **Linux** | 3,213 | 8,118 | 11,331 | [Linux](platforms/linux.md) · [inferred](platforms/linux-inferred.md) |
| **Docker** | 2,302 | 0 | 2,302 | [Docker](platforms/docker.md) |

**Confirmed** means a release asset for that platform, or the README saying so outright. **Inferred** means the install route or the language runtime implies it and nothing states it — a good bet, not a promise, and each row carries the reasoning that put it there.

Those four are drawn from the 12,450 distinct repos that entries across the 39 lists resolve to. A hosted product with no public repo and a folder inside a larger repo have no platform support of their own to report, so neither appears on a platform page — both are on their list's page instead.

## Pick your topic

39 curators used 619 different section names and agreed on almost none of them — `Frameworks`, `Agent Frameworks` and `Build-your-own` are one shelf under three names. These 14 are one vocabulary over all of it, so that "the best X" becomes a question with an answer.

| Topic | Projects | Ranked | ★ combined | Most-starred |
|---|--:|--:|--:|---|
| [**Orchestrators &amp; Multi-Agent**](topics/orchestrators-multi-agent.md) | 552 | 541 | 2,824,012 | [n8n](https://github.com/n8n-io/n8n) ★ 213.6k |
| [**Coding Agents**](topics/coding-agents.md) | 678 | 663 | 3,130,774 | [OpenCode](https://github.com/anomalyco/opencode) ★ 232k |
| [**Agent Skills**](topics/agent-skills.md) | 1,730 | 1,540 | 8,437,913 | [morluto/rea](https://github.com/morluto/rea) ★ 494.2k |
| [**MCP Servers**](topics/mcp-servers.md) | 5,731 | 4,784 | 2,924,710 | [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) ★ 92.7k |
| [**Frameworks &amp; SDKs**](topics/frameworks-sdks.md) | 563 | 530 | 3,441,574 | [openclaw](https://github.com/openclaw/openclaw) ★ 395.9k |
| [**Harnesses &amp; Runtime Infra**](topics/harnesses-runtime-infra.md) | 695 | 633 | 4,842,281 | [DeepSeek Harness (dsh)](https://github.com/deepseek-ai/deepseek-harness) ★ 292.6k |
| [**Context, Memory &amp; RAG**](topics/context-memory-rag.md) | 188 | 183 | 1,322,628 | [RAGFlow](https://github.com/infiniflow/ragflow) ★ 95.4k |
| [**Sandbox, Security &amp; Governance**](topics/sandbox-security-governance.md) | 243 | 210 | 540,612 | [Strix](https://github.com/usestrix/strix) ★ 79.7k |
| [**Observability &amp; Evals**](topics/observability-evals.md) | 519 | 426 | 905,318 | [FreeLLMAPI](https://github.com/tashfeenahmed/freellmapi) ★ 63.8k |
| [**Plugins, Themes &amp; Clients**](topics/plugins-themes-clients.md) | 767 | 745 | 2,345,423 | [cc-switch](https://github.com/farion1231/cc-switch) ★ 160.1k |
| [**Research &amp; Data Agents**](topics/research-data-agents.md) | 41 | 40 | 218,440 | [Pathway](https://github.com/pathwaycom/pathway) ★ 61.9k |
| [**Creative, Voice &amp; Media**](topics/creative-voice-media.md) | 34 | 33 | 508,153 | [whisper](https://github.com/openai/whisper) ★ 114.5k |
| [**Assistants &amp; Domain Agents**](topics/assistants-domain-agents.md) | 794 | 772 | 2,916,010 | [hermes-agent](https://github.com/NousResearch/hermes-agent) ★ 269.5k |
| [**Docs, Learning &amp; Lists**](topics/docs-learning-lists.md) | 148 | 141 | 1,173,061 | [f/awesome-chatgpt-prompts](https://github.com/f/prompts.chat) ★ 179.6k |

[**All topics, with what is on each page →**](topics/README.md)

## Pick your harness

The second axis: what a project plugs into, rather than what it is. Cross the two and you get the question none of the 39 lists could answer on its own — the best Claude Code observability tool, the best opencode plugin, the best local-runtime orchestrator.

| Runs with | Projects | Ranked | ★ combined | Most-starred |
|---|--:|--:|--:|---|
| [**Claude Code**](targets/claude-code.md) | 4,082 | 3,821 | 14,094,766 | [morluto/rea](https://github.com/morluto/rea) ★ 494.2k |
| [**Claude / Anthropic**](targets/claude-anthropic.md) | 6,181 | 5,564 | 17,147,142 | [morluto/rea](https://github.com/morluto/rea) ★ 494.2k |
| [**opencode**](targets/opencode.md) | 608 | 594 | 3,736,493 | [mattpocock/skills](https://github.com/mattpocock/skills) ★ 343.3k |
| [**MCP**](targets/mcp.md) | 6,867 | 5,800 | 10,079,726 | [morluto/rea](https://github.com/morluto/rea) ★ 494.2k |
| [**Codex / OpenAI**](targets/codex-openai.md) | 3,067 | 2,881 | 12,443,332 | [Superpowers](https://github.com/obra/superpowers) ★ 335.2k |
| [**Gemini / Google**](targets/gemini-google.md) | 1,240 | 1,106 | 4,739,783 | [Superpowers](https://github.com/obra/superpowers) ★ 335.2k |
| [**GitHub Copilot**](targets/github-copilot.md) | 384 | 357 | 2,167,826 | [Superpowers](https://github.com/obra/superpowers) ★ 335.2k |
| [**Cursor**](targets/cursor.md) | 1,730 | 1,508 | 5,298,740 | [mattpocock/skills](https://github.com/mattpocock/skills) ★ 343.3k |
| [**Cline / Roo**](targets/cline-roo.md) | 127 | 115 | 305,935 | [OmniRoute: Multi-Provider LLM Gateway](https://github.com/cheaper-inference/OmniRoute) ★ 93.1k |
| [**Aider**](targets/aider.md) | 49 | 45 | 76,949 | [Aider](https://github.com/Aider-AI/aider) ★ 50.4k |
| [**LangChain / LangGraph**](targets/langchain-langgraph.md) | 244 | 226 | 1,367,024 | [Langflow](https://github.com/langflow-ai/langflow) ★ 157.2k |
| [**Local / Ollama**](targets/local-ollama.md) | 233 | 218 | 1,250,085 | [Ollama](https://github.com/ollama/ollama) ★ 189.7k |

A project can be on several of these pages, because plenty serve Claude Code and opencode and Codex at once. A project on none of them only means no harness is named anywhere in its description.

**Crossing the two** takes a filter, not a page, so those links go to the site: [Claude Code observability](https://aaa.jeremyfhall.com/catalog/#topic=observability-evals&target=claude-code) · [opencode plugins](https://aaa.jeremyfhall.com/catalog/#topic=plugins-themes-clients&target=opencode) · [skills for Claude Code, Windows-native](https://aaa.jeremyfhall.com/catalog/#topic=agent-skills&target=claude-code&os=windows&confirmed=1) · [memory and retrieval over MCP](https://aaa.jeremyfhall.com/catalog/#topic=context-memory-rag&target=mcp).

[**All harnesses →**](targets/README.md)

## Every list, credited

★ is the source list's own star count. A dash means its repo was not among the ones this snapshot fetched, so the number is unknown rather than zero.

| Awesome list | ★ | Entries | Repos | What it covers | Page |
|---|--:|--:|--:|---|---|
| [andyrewlee/awesome-agent-orchestrators](https://github.com/andyrewlee/awesome-agent-orchestrators) | — | 420 | 420 | The original list this atlas grew from: tools that run several coding agents at once. | [Orchestrators](lists/orchestrators.md) |
| [kyrolabs/awesome-agents](https://github.com/kyrolabs/awesome-agents) | 3,040 | 262 | 261 | Frameworks, dev tools and agent products, as curated by kyrolabs. | [Agents (kyrolabs)](lists/agents-kyrolabs.md) |
| [e2b-dev/awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) | 31,256 | 214 | 104 | e2b's catalogue of AI agents and the frameworks behind them. | [Agents (e2b)](lists/agents-e2b.md) |
| [caramaschiHG/awesome-ai-agents-2026](https://github.com/caramaschiHG/awesome-ai-agents-2026) | 2,107 | 260 | 116 | A 2026 market survey — commercial products alongside open source. | [AI Agents 2026](lists/ai-agents-2026.md) |
| [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | 59,706 | 257 | 244 | Commands, hooks, status lines and tooling for Claude Code. | [Claude Code](lists/claude-code.md) |
| [awesome-opencode/awesome-opencode](https://github.com/awesome-opencode/awesome-opencode) | 11,255 | 198 | 198 | Plugins, themes, agents and projects for the opencode terminal agent. | [Opencode](lists/opencode.md) |
| [ai-boost/awesome-harness-engineering](https://github.com/ai-boost/awesome-harness-engineering) | 5,327 | 564 | 312 | How agent harnesses are built — primitives, papers and reference implementations. | [Harness Engineering](lists/harness-engineering.md) |
| [nibzard/awesome-agentic-patterns](https://github.com/nibzard/awesome-agentic-patterns) | 5,113 | 198 | 1 | Named design patterns for agentic systems. Each row is a write-up, not a tool. | [Agentic Patterns](lists/agentic-patterns.md) |
| [heilcheng/awesome-agent-skills](https://github.com/heilcheng/awesome-agent-skills) | 6,477 | 423 | 278 | Skill directories by vendor, plus community-published skills. | [Agent Skills](lists/agent-skills.md) |
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | 51,207 | 513 | 509 | The upstream repos the Agentic Awesome Skills library aggregates. | [AAS Skill Sources](lists/aas-skill-sources.md) |
| [shubhamsaboo/awesome-llm-apps](https://github.com/shubhamsaboo/awesome-llm-apps) | 147,393 | 125 | 3 | Runnable example apps. Each row is a folder inside the one repo. | [LLM App Templates](lists/llm-app-templates.md) |
| [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) | 98,974 | 5,000 | 4,988 | A collection of MCP servers. | [MCP Servers (punkpeye)](lists/mcp-servers-punkpeye.md) |
| [crazy54/awesome-agentic-atlas](https://github.com/crazy54/awesome-agentic-atlas) | 10 | 2,639 | 2,639 | Awesome Agentic Atlas is your guide to all the top Awesome repos for AI. | [Scouted on GitHub](lists/scouted-on-github.md) |
| [github/awesome-copilot](https://github.com/github/awesome-copilot) | 41,969 | 1,033 | 1 | Community-contributed instructions, agents, skills, and configurations to help you make the most of GitHub Copilot. | [GitHub Copilot Customizations](lists/github-copilot-customizations.md) |
| [ai-for-developers/awesome-ai-coding-tools](https://github.com/ai-for-developers/awesome-ai-coding-tools) | 2,355 | 962 | 496 | A curated list of AI-powered coding tools | [AI Coding Tools (a4d)](lists/ai-coding-tools-a4d.md) |
| [jim-schwoebel/awesome_ai_agents](https://github.com/jim-schwoebel/awesome_ai_agents) | 2,034 | 951 | 825 | 🤖 A comprehensive list of 1,500+ resources and tools related to AI agents. | [AI Agents (Schwoebel)](lists/ai-agents-schwoebel.md) |
| [jqueryscript/awesome-claude-code](https://github.com/jqueryscript/awesome-claude-code) | 568 | 829 | 803 | A curated list of awesome tools, IDE integrations, frameworks, and other resources for developers working with Anthropic's Claude Code. | [Claude Code (jqueryscript)](lists/claude-code-jqueryscript.md) |
| [rohitg00/awesome-claude-code-toolkit](https://github.com/rohitg00/awesome-claude-code-toolkit) | 2,902 | 672 | 301 | The most comprehensive toolkit for Claude Code -- 135 agents, 35 curated skills, 42 commands, 176+ plugins, 20 hooks, 15 rules, 7 templates, 14 MCP c… | [Claude Code Toolkit](lists/claude-code-toolkit.md) |
| [wong2/awesome-mcp-servers](https://github.com/wong2/awesome-mcp-servers) | 4,422 | 515 | 467 | A curated list of Model Context Protocol (MCP) servers | [MCP Servers (wong2)](lists/mcp-servers-wong2.md) |
| [tensorchord/Awesome-LLMOps](https://github.com/tensorchord/Awesome-LLMOps) | 5,991 | 514 | 449 | An awesome &amp; curated list of best LLMOps tools for developers | [LLMOps (tensorchord)](lists/llmops-tensorchord.md) |
| [Jenqyang/Awesome-AI-Agents](https://github.com/Jenqyang/Awesome-AI-Agents) | 1,283 | 472 | 444 | A collection of autonomous agents 🤖️ powered by LLM. | [AI Agents (Jenqyang)](lists/ai-agents-jenqyang.md) |
| [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) | 37,945 | 448 | 382 | A curated collection of 1000+ agent skills from official dev teams and the community, compatible with Claude Code, Codex, Gemini CLI, Cursor, and mor… | [Agent Skills (VoltAgent)](lists/agent-skills-voltagent.md) |
| [Piebald-AI/awesome-gemini-cli](https://github.com/Piebald-AI/awesome-gemini-cli) | 740 | 404 | 310 | A curated list of awesome tools, extensions, and resources for Gemini CLI. | [Gemini CLI Ecosystem](lists/gemini-cli-ecosystem.md) |
| [ccplugins/awesome-claude-code-plugins](https://github.com/ccplugins/awesome-claude-code-plugins) | 1,032 | 290 | 93 | Awesome Claude Code plugins — a curated list of slash commands, subagents, MCP servers, and hooks for Claude Code | [Claude Code Plugins](lists/claude-code-plugins.md) |
| [RoggeOhta/awesome-codex-cli](https://github.com/RoggeOhta/awesome-codex-cli) | 598 | 269 | 211 | Curated list of 150+ tools, skills, subagents &amp; plugins for OpenAI Codex CLI | [Codex CLI Ecosystem](lists/codex-cli-ecosystem.md) |
| [InftyAI/Awesome-LLMOps](https://github.com/InftyAI/Awesome-LLMOps) | 276 | 266 | 264 | 🎉 An awesome &amp; curated list of best LLMOps tools. | [LLMOps (InftyAI)](lists/llmops-inftyai.md) |
| [jamesmurdza/awesome-ai-devtools](https://github.com/jamesmurdza/awesome-ai-devtools) | 4,005 | 264 | 73 | Curated list of AI-powered developer tools. | [AI Dev Tools (murdza)](lists/ai-dev-tools-murdza.md) |
| [promptslab/Awesome-Prompt-Engineering](https://github.com/promptslab/Awesome-Prompt-Engineering) | 6,478 | 219 | 178 | This repository contains a hand-curated resources for Prompt Engineering with a focus on Generative Pre-trained Transformer (GPT), ChatGPT, PaLM etc | [Prompt Engineering (promptslab)](lists/prompt-engineering-promptslab.md) |
| [PatrickJS/awesome-cursorrules](https://github.com/PatrickJS/awesome-cursorrules) | 41,226 | 216 | 1 | 📄 Configuration files that enhance Cursor AI editor experience with custom rules and behaviors | [Cursor Rules](lists/cursor-rules.md) |
| [rohitg00/awesome-devops-mcp-servers](https://github.com/rohitg00/awesome-devops-mcp-servers) | 1,029 | 203 | 193 | A curated list of awesome MCP servers focused on DevOps tools and capabilities. | [DevOps MCP Servers](lists/devops-mcp-servers.md) |
| [VoltAgent/awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents) | 27,045 | 170 | 5 | A collection of 100+ specialized Claude Code subagents covering a wide range of development use cases | [Claude Code Subagents](lists/claude-code-subagents.md) |
| [spencerpauly/awesome-cursor-skills](https://github.com/spencerpauly/awesome-cursor-skills) | 910 | 153 | 21 | A curated list of awesome skills for Cursor | [Cursor Skills](lists/cursor-skills.md) |
| [LLMSecurity/awesome-agent-skills-security](https://github.com/LLMSecurity/awesome-agent-skills-security) | 304 | 143 | 97 | 🛡️ A curated list of resources on agent skills security: attacks, defenses, frameworks, and benchmarks for securing AI agent tool use and skill ecosy… | [Agent Skill Security](lists/agent-skill-security.md) |
| [Merit-Systems/awesome-agentic-commerce](https://github.com/Merit-Systems/awesome-agentic-commerce) | 155 | 112 | 38 | Curated resources for the agentic commerce ecosystem | [Agentic Commerce (x402)](lists/agentic-commerce-x402.md) |
| [kaushikb11/awesome-llm-agents](https://github.com/kaushikb11/awesome-llm-agents) | 1,634 | 108 | 108 | A curated list of awesome LLM agents frameworks. | [LLM Agents (kaushikb11)](lists/llm-agents-kaushikb11.md) |
| [filipecalegario/awesome-vibe-coding](https://github.com/filipecalegario/awesome-vibe-coding) | 5,483 | 99 | 47 | A curated list of vibe coding references, collaborating with AI to write code. | [Vibe Coding](lists/vibe-coding.md) |
| [JackyST0/awesome-agent-skills](https://github.com/JackyST0/awesome-agent-skills) | 675 | 84 | 55 | 🤖 精选的 AI Agent Skills 列表，适用于 Cursor、Claude Code、GitHub Copilot 等 AI 编程工具 | [Agent Skills (JackyST0)](lists/agent-skills-jackyst0.md) |
| [machinae/awesome-claws](https://github.com/machinae/awesome-claws) | 513 | 35 | 35 | A curated list of awesome AI agents inspired by OpenClaw | [OpenClaw Assistants](lists/openclaw-assistants.md) |
| [libukai/awesome-agent-skills](https://github.com/libukai/awesome-agent-skills) | 5,245 | 35 | 26 | Agent Skills 终极指南：快速入门、资源推荐、精选技能与实用工具 ｜The Ultimate Guide to Agent Skills: QuickStart, Resources, Features&amp;Toolkit | [Agent Skills (libukai)](lists/agent-skills-libukai.md) |
| [ProjectRecon/awesome-ai-agents-security](https://github.com/ProjectRecon/awesome-ai-agents-security) | 82 | 24 | 22 | A living map of the AI agent security ecosystem. | [AI Agent Security Tooling](lists/ai-agent-security-tooling.md) |

Lists overlap heavily — 1495 projects are named by two or more of them. [**Leaderboard**](leaderboard.md) is the deduplicated view, ranked by stars, with the count of how many lists agree.

## Most-starred, across every list

|   |   |   |
|---|---|---|
| <a href="https://github.com/morluto/rea"><img src="https://raw.githubusercontent.com/morluto/rea/main/docs/assets/rea-showcases.png" width="260"></a> | <a href="https://github.com/openclaw/openclaw"><img src="https://opengraph.githubassets.com/1/openclaw/openclaw" width="260"></a> | <a href="https://github.com/mattpocock/skills"><img src="https://res.cloudinary.com/total-typescript/image/upload/v1777382277/skill-repo-light_2x.png" width="260"></a> |
| **[morluto/rea](https://github.com/morluto/rea)**<br>★ 494.2k | **[openclaw](https://github.com/openclaw/openclaw)**<br>★ 395.9k | **[mattpocock/skills](https://github.com/mattpocock/skills)**<br>★ 343.3k |
| <a href="https://github.com/obra/superpowers"><img src="https://opengraph.githubassets.com/1/obra/superpowers" width="260"></a> | <a href="https://github.com/affaan-m/ECC"><img src="https://raw.githubusercontent.com/affaan-m/ECC/main/assets/hero.png" width="260"></a> | <a href="https://github.com/deepseek-ai/deepseek-harness"><img src="https://opengraph.githubassets.com/1/deepseek-ai/deepseek-harness" width="260"></a> |
| **[Superpowers](https://github.com/obra/superpowers)**<br>★ 335.2k | **[Everything Claude Code (ECC)](https://github.com/affaan-m/ECC)**<br>★ 319.8k | **[DeepSeek Harness (dsh)](https://github.com/deepseek-ai/deepseek-harness)**<br>★ 292.6k |

## How to read this

- **Stars, language, licence and last-push** come from the GitHub API at snapshot time. They drift daily; treat them as an order of magnitude, not a live count.
- **Platform columns are derived evidence, not a vendor support matrix.** The strongest signal is a published release asset — a `.msi` or `windows-amd64.zip` proves native Windows, a lone `.dmg` disproves it. Then explicit README prose, then the install route, then the language runtime alone, which only ever earns a `?`.
- **A `?` means inferred.** Every platform page carries the reasoning per row in its `Why` column, so a verdict you doubt can be checked rather than taken.
- **1,908 entries are hosted products with no public repo** and 3,004 are items inside a larger repo (a template folder, a pattern write-up). Neither has stars or platform support of its own, so those show `—` rather than borrowing the parent's.
- **28 listed repos now return an error from GitHub** — deleted, renamed, or made private. They are kept, marked, so nothing silently vanishes from a count.
- **Screenshots are the first usable image in the README**, falling back to the project's own social card and then to GitHub's. A GitHub card means no project image could be found, not that the project has no UI.
- **Sections keep the wording each list published.** Nothing was renamed to make the lists agree, because a section name is part of the curation.

## Contents

- [Leaderboard](leaderboard.md) — top projects across every list, deduplicated
- [Browse by topic](topics/README.md) — 14 topics, one page each
- [Browse by harness](targets/README.md) — 12 harnesses, one page each
- [The Atlas site](https://aaa.jeremyfhall.com/catalog/) — all 12,683 in one page, both axes filterable
- [Windows](platforms/windows.md) — 11,322 repos
- [macOS](platforms/macos.md) — 10,975 repos
- [Linux](platforms/linux.md) — 11,331 repos
- [Docker](platforms/docker.md) — 2,302 repos
- [Orchestrators](lists/orchestrators.md) — 420 entries from `andyrewlee/awesome-agent-orchestrators`
- [Agents (kyrolabs)](lists/agents-kyrolabs.md) — 262 entries from `kyrolabs/awesome-agents`
- [Agents (e2b)](lists/agents-e2b.md) — 214 entries from `e2b-dev/awesome-ai-agents`
- [AI Agents 2026](lists/ai-agents-2026.md) — 260 entries from `caramaschiHG/awesome-ai-agents-2026`
- [Claude Code](lists/claude-code.md) — 257 entries from `hesreallyhim/awesome-claude-code`
- [Opencode](lists/opencode.md) — 198 entries from `awesome-opencode/awesome-opencode`
- [Harness Engineering](lists/harness-engineering.md) — 564 entries from `ai-boost/awesome-harness-engineering`
- [Agentic Patterns](lists/agentic-patterns.md) — 198 entries from `nibzard/awesome-agentic-patterns`
- [Agent Skills](lists/agent-skills.md) — 423 entries from `heilcheng/awesome-agent-skills`
- [AAS Skill Sources](lists/aas-skill-sources.md) — 513 entries from `sickn33/agentic-awesome-skills`
- [LLM App Templates](lists/llm-app-templates.md) — 125 entries from `shubhamsaboo/awesome-llm-apps`
- [MCP Servers (punkpeye)](lists/mcp-servers-punkpeye.md) — 5,000 entries from `punkpeye/awesome-mcp-servers`
- [Scouted on GitHub](lists/scouted-on-github.md) — 2,639 entries from `crazy54/awesome-agentic-atlas`
- [GitHub Copilot Customizations](lists/github-copilot-customizations.md) — 1,033 entries from `github/awesome-copilot`
- [AI Coding Tools (a4d)](lists/ai-coding-tools-a4d.md) — 962 entries from `ai-for-developers/awesome-ai-coding-tools`
- [AI Agents (Schwoebel)](lists/ai-agents-schwoebel.md) — 951 entries from `jim-schwoebel/awesome_ai_agents`
- [Claude Code (jqueryscript)](lists/claude-code-jqueryscript.md) — 829 entries from `jqueryscript/awesome-claude-code`
- [Claude Code Toolkit](lists/claude-code-toolkit.md) — 672 entries from `rohitg00/awesome-claude-code-toolkit`
- [MCP Servers (wong2)](lists/mcp-servers-wong2.md) — 515 entries from `wong2/awesome-mcp-servers`
- [LLMOps (tensorchord)](lists/llmops-tensorchord.md) — 514 entries from `tensorchord/Awesome-LLMOps`
- [AI Agents (Jenqyang)](lists/ai-agents-jenqyang.md) — 472 entries from `Jenqyang/Awesome-AI-Agents`
- [Agent Skills (VoltAgent)](lists/agent-skills-voltagent.md) — 448 entries from `VoltAgent/awesome-agent-skills`
- [Gemini CLI Ecosystem](lists/gemini-cli-ecosystem.md) — 404 entries from `Piebald-AI/awesome-gemini-cli`
- [Claude Code Plugins](lists/claude-code-plugins.md) — 290 entries from `ccplugins/awesome-claude-code-plugins`
- [Codex CLI Ecosystem](lists/codex-cli-ecosystem.md) — 269 entries from `RoggeOhta/awesome-codex-cli`
- [LLMOps (InftyAI)](lists/llmops-inftyai.md) — 266 entries from `InftyAI/Awesome-LLMOps`
- [AI Dev Tools (murdza)](lists/ai-dev-tools-murdza.md) — 264 entries from `jamesmurdza/awesome-ai-devtools`
- [Prompt Engineering (promptslab)](lists/prompt-engineering-promptslab.md) — 219 entries from `promptslab/Awesome-Prompt-Engineering`
- [Cursor Rules](lists/cursor-rules.md) — 216 entries from `PatrickJS/awesome-cursorrules`
- [DevOps MCP Servers](lists/devops-mcp-servers.md) — 203 entries from `rohitg00/awesome-devops-mcp-servers`
- [Claude Code Subagents](lists/claude-code-subagents.md) — 170 entries from `VoltAgent/awesome-claude-code-subagents`
- [Cursor Skills](lists/cursor-skills.md) — 153 entries from `spencerpauly/awesome-cursor-skills`
- [Agent Skill Security](lists/agent-skill-security.md) — 143 entries from `LLMSecurity/awesome-agent-skills-security`
- [Agentic Commerce (x402)](lists/agentic-commerce-x402.md) — 112 entries from `Merit-Systems/awesome-agentic-commerce`
- [LLM Agents (kaushikb11)](lists/llm-agents-kaushikb11.md) — 108 entries from `kaushikb11/awesome-llm-agents`
- [Vibe Coding](lists/vibe-coding.md) — 99 entries from `filipecalegario/awesome-vibe-coding`
- [Agent Skills (JackyST0)](lists/agent-skills-jackyst0.md) — 84 entries from `JackyST0/awesome-agent-skills`
- [OpenClaw Assistants](lists/openclaw-assistants.md) — 35 entries from `machinae/awesome-claws`
- [Agent Skills (libukai)](lists/agent-skills-libukai.md) — 35 entries from `libukai/awesome-agent-skills`
- [AI Agent Security Tooling](lists/ai-agent-security-tooling.md) — 24 entries from `ProjectRecon/awesome-ai-agents-security`

---

Snapshot 2026-12-09. Stars, language, licence and last-push come from the GitHub API and drift daily.

Filter the same data in the browser on the [Atlas site](https://aaa.jeremyfhall.com/catalog/). Spreadsheet edition: retired. The last copy, built 2026-10-22, stays available but is no longer updated. The website is the maintained edition. Its last workbooks: [dark](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-DARK.xlsx) · [light](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-LIGHT.xlsx).
