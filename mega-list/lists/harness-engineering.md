# Harness Engineering

How agent harnesses are built — primitives, papers and reference implementations.

Curated by **[ai-boost/awesome-harness-engineering](https://github.com/ai-boost/awesome-harness-engineering)** — all credit for the selection belongs there. This page adds stars, platform evidence, an install line and a screenshot to each entry.

556 entries · 309 distinct repos · 21 sections

[← back to the mega list](../README.md)

|   |   |   |
|---|---|---|
| <a href="https://github.com/shareAI-lab/learn-claude-code"><img src="https://opengraph.githubassets.com/1/shareAI-lab/learn-claude-code" width="260"></a> | <a href="https://github.com/anthropics/claude-cookbooks"><img src="https://opengraph.githubassets.com/1/anthropics/claude-cookbooks" width="260"></a> | <a href="https://github.com/huggingface/smolagents"><img src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/smolagents/smolagents.png" width="260"></a> |
| **[shareAI-lab/learn-claude-code](https://github.com/shareAI-lab/learn-claude-code)**<br>★ 81.4k | **[anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks)**<br>★ 55.8k | **[huggingface/smolagents](https://github.com/huggingface/smolagents)**<br>★ 30.7k |
| <a href="https://github.com/deusyu/harness-engineering"><img src="https://raw.githubusercontent.com/deusyu/harness-engineering/main/works/harness-engineering-intro-deck/cover.jpg" width="260"></a> | <a href="https://github.com/lintsinghua/claude-code-book"><img src="https://opengraph.githubassets.com/1/lintsinghua/claude-code-book" width="260"></a> | <a href="https://github.com/awslabs/agentcore-samples"><img src="https://opengraph.githubassets.com/1/awslabs/agentcore-samples" width="260"></a> |
| **[Harness Engineering Study Archive (驭缰工程)](https://github.com/deusyu/harness-engineering)**<br>★ 6.3k | **[御舆：解码 Agent Harness (Decoding the Agent Harness)](https://github.com/lintsinghua/claude-code-book)**<br>★ 4.4k | **[awslabs/agentcore-samples](https://github.com/awslabs/agentcore-samples)**<br>★ 3.6k |

Page **1** of 2, because this list is longer than the 512 KB GitHub will render in one file. In order: **1** · [2](harness-engineering-2.md) — [continue on page 2 →](harness-engineering-2.md)

## Contents

- [Tutorials &amp; Educational](#tutorials--educational) (18)
- [Foundations](#foundations) (33)
- [Planning &amp; Task Decomposition](#planning--task-decomposition) (14)
- [Agent Loop](#agent-loop) (21)
- [Context Delivery &amp; Compaction](#context-delivery--compaction) (38)
- [Memory &amp; State](#memory--state) (34)
- [Skills &amp; MCP](#skills--mcp) (53)
- [Tool Design](#tool-design) (16)
- [Security, Sandbox &amp; Permissions](#security-sandbox--permissions) (50)
- [Permissions &amp; Authorization](#permissions--authorization) (14)
- [Task Runners &amp; Orchestration](#task-runners--orchestration) (49)
- [Human-in-the-Loop](#human-in-the-loop) (18)
- [Observability &amp; Tracing](#observability--tracing) (18)
- [Verification &amp; CI Integration](#verification--ci-integration) (19)
- [Evals &amp; Verification](#evals--verification) (24)
- [Debugging &amp; Developer Experience](#debugging--developer-experience) (16)
- [Generators &amp; Meta-Harnesses](#generators--meta-harnesses) (33)
- [Demo Harnesses](#demo-harnesses) (48)
- [Related Awesome Lists](#related-awesome-lists) (8)
- [Production Infrastructure &amp; Operations](#production-infrastructure--operations) (25)

## Tutorials &amp; Educational

- **[shareAI-lab/learn-claude-code](https://github.com/shareAI-lab/learn-claude-code)** — Step-by-step deconstruction of Claude Code as an agent harness (s01–s12). Best resource for understanding how agent loop, tool use, skills, context compaction, and task management compose in practice
  <sub>★ 81.4k · Python · MIT · npm · pushed 2026-11-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g @shareai-lab/kode`</sub>
- **[anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks)** — Anthropic's official notebook collection covering orchestrator-worker patterns, parallel tool calling, programmatic tool calling (PTC), context compaction, and Agent SDK examples. The patterns/agents/ directory is the reference implementation of every orchestration pattern described in *Building Effective Agents
  <sub>★ 55.8k · Jupyter Notebook · MIT · source · pushed 2026-11-20</sub>
  <sub>`git clone https://github.com/anthropics/claude-cookbooks.git`</sub>
- **[huggingface/smolagents](https://github.com/huggingface/smolagents)** — HuggingFace's deliberately minimal agent library (~1,000 lines of core code): the entire harness — tool validation, memory, monitoring, sandbox isolation (E2B, Docker, Pyodide) — is readable in an afternoon. The code-agent pattern (model writes Python that calls tools, eliminating JSON round-trips) is a concrete alternative loop design worth understanding
  <sub>★ 30.7k · Python · Apache-2.0 · pip · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install "smolagents[toolkit]"`</sub>
- **[Harness Engineering Study Archive (驭缰工程)](https://github.com/deusyu/harness-engineering)** — A Chinese-language study archive built around OpenAI's harness engineering post: concept notes on repo-as-system-of-record, map-not-manual AGENTS.md, mechanical enforcement and entropy management, plus 40 full Chinese translations of primary harness write-ups (Fowler/Böckeler, Anthropic, LangChain, Cursor, Lilian Weng, Addy Osmani, Armin Ronacher, arXiv papers) and a deep-summary index of 79 artic
  <sub>★ 6.3k · JavaScript · MIT · source · pushed 2026-11-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/deusyu/harness-engineering.git`</sub>
- **[御舆：解码 Agent Harness (Decoding the Agent Harness)](https://github.com/lintsinghua/claude-code-book)** — A book-length architectural teardown of Claude Code's harness: 15 chapters and 139 diagrams covering the tool system, four-stage permission pipeline, context compaction, memory, hooks, subagent scheduling, MCP integration, skills, streaming architecture, and plan mode. Every chapter explains *why* each design decision was made rather than how to call it, distilling transferable mental models for a
  <sub>★ 4.4k · Python · source · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/lintsinghua/claude-code-book.git`</sub>
- **[awslabs/agentcore-samples](https://github.com/awslabs/agentcore-samples)** — AWS's official sample repo is one of the most complete public walkthroughs of what "productionizing" an agent platform actually means: runtime, gateway, memory, identity, observability, IaC, and blueprint apps all live in one place. Worth including because it covers the harness infrastructure layer most sample repos skip and does so across multiple frameworks rather than baking in a single orchest
  <sub>★ 3.6k · Python · Apache-2.0 · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/awslabs/agentcore-samples.git`</sub>
- **[Harness Books](https://github.com/wquguru/harness-books)** — Two open-source books that use Claude Code and Codex as observation targets to explain how constraint structures organize execution in real engineering environments. The clearest book-length treatment of why prompts, tools, permissions, recovery paths, and team rules form a single control plane rather than accessories around the model
  <sub>★ 3.3k · Python · source · pushed 2026-04-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/wquguru/harness-books.git`</sub>
- **[agents-best-practices](https://github.com/DenisSergeevitch/agents-best-practices)** — Provider-neutral Agent Skill for designing, auditing, and refactoring agentic harnesses across domains. Distills the full runtime discipline — loop budgets, typed tools, permission gates, compaction-aware memory, prompt-caching layout, and launch checklists — into an interactive reference that works for Codex, Claude Code, and any agent needing rigorous scaffolding
  <sub>★ 2.5k · MIT · npx · pushed 2026-10-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add DenisSergeevitch/agents-best-practices -g`</sub>
- **[rasbt/mini-coding-agent](https://github.com/rasbt/mini-coding-agent)** — Pure-Python coding agent harness (standard library only) that implements the six core harness components—live repo context, structured tools with permissions, context reduction, transcript resumption, and bounded subagents—in a single readable file. The clearest starting point for understanding how a coding agent loop actually works under the hood
  <sub>★ 1.3k · Python · Apache-2.0 · clone · pushed 2026-04-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/rasbt/mini-coding-agent.git`</sub>
- **[AutoJunjie/awesome-agent-harness](https://github.com/AutoJunjie/awesome-agent-harness)** — Curated list organized into Full Lifecycle Platforms, Task Runners, Agent Runtimes, Coding Agents. Close to this list's scope; good complementary reference
  <sub>★ 540 · source · pushed 2026-04-19</sub>
  <sub>`git clone https://github.com/AutoJunjie/awesome-agent-harness.git`</sub>
- **[AgentForge](https://github.com/MohitGoyal09/AgentForge)** — MIT-licensed Python terminal coding-agent harness (PyPI: agentforge-harness) that separates the agent loop, tools, approvals, hooks, MCP client, and checkpoints into individually documented modules, with architecture notes in docs/architecture.md. A compact study target for seeing how the core harness components compose without framework magic
  <sub>★ 69 · Python · MIT · pip · pushed 2026-11-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install agentforge-harness`</sub>
- **[mastra-ai/workshop-mastracode](https://github.com/mastra-ai/workshop-mastracode)** — February 2026 workshop by Mastra's founders dissecting every layer of an open-source AI coding agent: stateful/resumable harness, dynamic prompt composition, workspace sandboxing, memory compaction, HITL steering, event protocols, and cost tracking. The 11-topic curriculum is the most complete public walkthrough of production coding-agent harness internals
  <sub>★ 23 · HTML · npm · pushed 2026-02-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g mastracode`</sub>
- **[ML6 x AISO Agent Workshop](https://github.com/ml6team/AISO-workshop)** — February 2026 hands-on workshop building an AI agent from scratch with Google's Agent Development Kit (ADK) in 3 hours. Five milestones with a built-in benchmark that tracks progress from ~19% (base agent) to ~81% (with web search, PDF reader, and calculator tools). The clearest public tutorial for understanding how tool access directly translates to capability gains
  <sub>★ 5 · Python · clone · pushed 2026-03-31 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/<your-username>/AISO-workshop`</sub>
- **[Learn Harness Engineering](https://walkinglabs.github.io/learn-harness-engineering/en/)** — A project-based course on designing the environments, state, verification, and control systems that make Codex and Claude Code reliable. The most approachable public curriculum for learning harness engineering from first principles — each module builds a working artifact rather than summarizing concepts
  <sub>website</sub>
  <sub>`https://walkinglabs.github.io/learn-harness-engineering/en/`</sub>
- **[Building Governed AI Agents](https://developers.openai.com/cookbook/examples/partners/agentic_governance_guide/agentic_governance_cookbook)** — OpenAI's February 2026 cookbook building a complete multi-agent governance system from scratch: policy-as-code guardrails, OpenAI Traces for full observability, eval-driven design, and a distributable governance package. The most concrete first-party tutorial for making governance part of core infrastructure from day one
  <sub>website</sub>
  <sub>`https://developers.openai.com/cookbook/examples/partners/agentic_governance_guide/agentic_governance_cookbook`</sub>
- **[Skill Issue: Harness Engineering for Coding Agents](https://www.humanlayer.dev/blog/skill-issue-harness-engineering-for-coding-agents)** — Practitioners' guide covering all harness configuration points for coding agents: system prompts, MCP tool selection, skills for progressive disclosure, sub-agents as context firewalls, hooks for deterministic control, and back-pressure verification. The central argument — that most agent failures are configuration problems, not model limitations — and the heuristic to minimize tool exposure (too
  <sub>website</sub>
  <sub>`https://www.humanlayer.dev/blog/skill-issue-harness-engineering-for-coding-agents`</sub>
- **[How to orchestrate agents using mission control](https://github.blog/ai-and-ml/github-copilot/how-to-orchestrate-agents-using-mission-control/)** — GitHub's December 2025 practical guide on coordinating multiple coding agents with mission control: parallel vs. sequential execution, when to intervene, and how to review agent work productively. Shows the shift from single-agent prompts to multi-agent choreography and the harness decisions required to keep parallel agents from interfering with each other
  <sub>website</sub>
  <sub>`https://github.blog/ai-and-ml/github-copilot/how-to-orchestrate-agents-using-mission-control/`</sub>
- **[Engineering Trustworthy Multi-Agent Systems](https://www.ieeesmc.org/cai-2026/tutorial-3-engineering-trustworthy-multi-agent-systems/)** — IEEE CAI 2026 tutorial (December 2025) providing a research-based practical guide for designing enterprise-ready multi-agent systems. Covers agentic patterns (ReACT, Reflection, CoT), emerging protocols (MCP, A2A), multi-layer memory structures, observability and online/offline evaluation techniques, and trustworthy AI guardrails. The most comprehensive conference tutorial on production multi-agen
  <sub>website</sub>
  <sub>`https://www.ieeesmc.org/cai-2026/tutorial-3-engineering-trustworthy-multi-agent-systems/`</sub>

## Foundations

- **[lopopolo/harness-engineering](https://github.com/lopopolo/harness-engineering)** — Ryan Lopopolo's anthology, field guide, and agent context bundle for harness engineering: it reframes the harness as the environment that carries an organization's nonfunctional requirements, with reusable AGENTS.md/CLAUDE.md artifacts, playbooks, evals, and domain modeling docs. The most systematic open-source synthesis of how to make organizational judgment cumulative across agent-maintained rep
  <sub>★ 2.8k · Python · CC-BY-4.0 · source · pushed 2026-07-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/lopopolo/harness-engineering.git`</sub>
- **[RUCAIBox/awesome-agent-harness](https://github.com/RUCAIBox/awesome-agent-harness)** — RUCAIBox's survey paper and curated reading list on *Agent Systems with Harness Engineering*, mapping harness design across agent workflows, memory systems, skill libraries, and multi-agent orchestration with 500+ references. The clearest academic complement to vendor-specific harness engineering posts
  <sub>★ 238 · MIT · source · pushed 2026-05-25 · Win?</sub>
  <sub>`git clone https://github.com/RUCAIBox/awesome-agent-harness.git`</sub>
- **[My AI Adoption Journey](https://mitchellh.com/writing/my-ai-adoption-journey)** — The essay that coined "harness engineering" (February 2026): Mitchell Hashimoto's six-stage adoption path culminates in engineering the harness itself — every agent mistake becomes a permanent fix, whether an AGENTS.md line or a purpose-built tool, so the error class never recurs. The Ghostty numbers (commits needing correction dropping from 40% to 3% over three months of accumulated harness fixes
  <sub>website</sub>
  <sub>`https://mitchellh.com/writing/my-ai-adoption-journey`</sub>
- **[Harness Engineering](https://openai.com/index/harness-engineering/)** — OpenAI's framing of harness engineering as a discipline: how to design the scaffolding that lets Codex and similar agents operate reliably in an agent-first world
  <sub>website</sub>
  <sub>`https://openai.com/index/harness-engineering/`</sub>
- **[Unrolling the Codex Agent Loop](https://openai.com/index/unrolling-the-codex-agent-loop/)** — OpenAI's detailed breakdown of the Codex agent loop, exposing each harness component and where it can be improved
  <sub>website</sub>
  <sub>`https://openai.com/index/unrolling-the-codex-agent-loop/`</sub>
- **[Run Long-Horizon Tasks with Codex](https://developers.openai.com/blog/run-long-horizon-tasks-with-codex/)** — OpenAI's practice guide for long-horizon task planning: introduces Plan.md, Implement.md, Documentation.md as reusable harness artifacts
  <sub>website</sub>
  <sub>`https://developers.openai.com/blog/run-long-horizon-tasks-with-codex/`</sub>
- **[Building Effective Agents](https://www.anthropic.com/research/building-effective-agents)** — Anthropic's foundational guide on agent architecture, covering when to use workflows vs. agents and how to compose primitives
  <sub>website</sub>
  <sub>`https://www.anthropic.com/research/building-effective-agents`</sub>
- **[Harness Design for Long-Running Application Development](https://www.anthropic.com/engineering/harness-design-long-running-apps)** — Anthropic's engineering blog on designing harnesses for sustained, multi-session development tasks. Key insight: every harness component assumes the model can't do something; those assumptions expire
  <sub>website</sub>
  <sub>`https://www.anthropic.com/engineering/harness-design-long-running-apps`</sub>
- **[Writing Effective Tools for Agents](https://www.anthropic.com/engineering/writing-tools-for-agents)** — Anthropic's guide on tool interface design: naming, schemas, error surfaces, and the principle that tool design is agent UX
  <sub>website</sub>
  <sub>`https://www.anthropic.com/engineering/writing-tools-for-agents`</sub>
- **[Beyond Permission Prompts](https://www.anthropic.com/engineering/claude-code-sandboxing)** — Anthropic on building structured permission and authorization systems into agent harnesses instead of relying on natural-language permission text
  <sub>website</sub>
  <sub>`https://www.anthropic.com/engineering/claude-code-sandboxing`</sub>
- **[Demystifying Evals for AI Agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)** — Anthropic's framework for evaluating agent behavior: what to measure, how to build eval harnesses, and why unit-test-style evals fail for agents
  <sub>website</sub>
  <sub>`https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents`</sub>
- **[What is an AI Agent?](https://www.ibm.com/think/topics/ai-agents)** — IBM's definitional piece, useful for anchoring harness design decisions to a clear model of what an agent actually is
  <sub>website</sub>
  <sub>`https://www.ibm.com/think/topics/ai-agents`</sub>
- **[Agent Development Kit: Making it easy to build multi-agent applications](https://developers.googleblog.com/en/agent-development-kit-easy-to-build-multi-agent-applications/)** — Google's announcement and design rationale for ADK: explains the multi-agent topology, tool registration model, and eval pipeline that shaped their framework. Complements the Anthropic/OpenAI framing with Google's production perspective
  <sub>website</sub>
  <sub>`https://developers.googleblog.com/en/agent-development-kit-easy-to-build-multi-agent-applications/`</sub>
- **[Harness Engineering](https://martinfowler.com/articles/exploring-gen-ai/harness-engineering.html)** — Martin Fowler's synthesis of what harness engineering practice looks like: three interlocking systems — context engineering (curating what the agent knows), architectural constraints (deterministic linters and structural tests), and entropy management (periodic agents that repair documentation drift). The "humans on the loop" framing — harness engineers who design and maintain agent environments r
  <sub>website</sub>
  <sub>`https://martinfowler.com/articles/exploring-gen-ai/harness-engineering.html`</sub>
- **[The Anatomy of an Agent Harness](https://blog.langchain.com/the-anatomy-of-an-agent-harness/)** — LangChain's structural breakdown of the five primitives that compose a harness: filesystem (durable state + agent collaboration surface), code execution (autonomous problem-solving without pre-designed solutions), sandbox (isolation + verification), memory (cross-session persistence), and context management (compaction against "context rot"). The co-evolution warning — models trained with specific
  <sub>website</sub>
  <sub>`https://blog.langchain.com/the-anatomy-of-an-agent-harness/`</sub>
- **[Natural-Language Agent Harnesses](https://arxiv.org/abs/2603.25723)** — Proposes externalizing agent control logic as portable natural-language artifacts (NLAHs) executed by a shared Intelligent Harness Runtime, enabling harness design to be studied, transferred, and reproduced rather than buried in bespoke controller code. Directly addresses the root cause of harness fragility: control logic scattered across framework defaults and hard-coded controller logic that can
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2603.25723`</sub>
- **[Ranking Engineer Agent (REA): Meta's Autonomous AI System for Ads Ranking](https://engineering.fb.com/2026/03/17/developer-tools/ranking-engineer-agent-rea-autonomous-ai-system-accelerating-meta-ads-ranking-innovation/)** — Meta's production harness for multi-day ML pipeline automation with hibernate-and-wake checkpointing for resuming interrupted 6-hour tasks without losing context. Demonstrates harness design for scientific workflows where individual turns can exceed model context limits but the overall pipeline must maintain coherence across days
  <sub>website</sub>
  <sub>`https://engineering.fb.com/2026/03/17/developer-tools/ranking-engineer-agent-rea-autonomous-ai-system-accelerating-meta-ads-ranking-innovation/`</sub>
- **[Supercharge Your AI Agents: The New ADK Integrations Ecosystem](https://developers.googleblog.com/en/supercharge-your-ai-agents-adk-integrations-ecosystem/)** — Google's 2026 update to Agent Development Kit expanding the ecosystem integrations (Hugging Face, GitHub, Daytona, Notion, etc.) and providing reference patterns for how orchestration harnesses wire external services without losing determinism or state coherence
  <sub>website</sub>
  <sub>`https://developers.googleblog.com/en/supercharge-your-ai-agents-adk-integrations-ecosystem/`</sub>
- **[2026 Agentic Coding Trends Report](https://resources.anthropic.com/hubfs/2026%20Agentic%20Coding%20Trends%20Report.pdf?hsLang=en)** — Anthropic's industry benchmark identifying infrastructure configuration as a first-class optimization variable: harness setup alone can swing benchmarks by 5+ percentage points. Documents the shift from single-agent to orchestrated multi-agent teams and introduces the "agentic engineering platform" category, bridging the gap between agent frameworks and production deployment infrastructure
  <sub>website</sub>
  <sub>`https://resources.anthropic.com/hubfs/2026%20Agentic%20Coding%20Trends%20Report.pdf?hsLang=en`</sub>
- **[How We Build Azure SRE Agent with Agentic Workflows](https://techcommunity.microsoft.com/blog/appsonazureblog/how-we-build-azure-sre-agent-with-agentic-workflows/4508753)** — Architecture walkthrough of Microsoft's agent that has handled 35,000+ production incidents autonomously, reducing Azure App Service time-to-mitigation from 40.5 hours to 3 minutes. Documents the integration of MCP tools, telemetry, code repositories, and incident management platforms into a single agent harness with human-in-the-loop governance. The most data-backed production harness case study
  <sub>website</sub>
  <sub>`https://techcommunity.microsoft.com/blog/appsonazureblog/how-we-build-azure-sre-agent-with-agentic-workflows/4508753`</sub>
- **[Harness Engineering: Structured Workflows for AI-Assisted Development](https://developers.redhat.com/articles/2026/04/07/harness-engineering-structured-workflows-ai-assisted-development)** — Red Hat's enterprise perspective on harness engineering (April 7, 2026): AI writes better code when you design the environment it works in. Emphasizes structured context over free-form tickets, expanding the agent's toolbox through MCP integrations (CI status, deployment logs, runtime metrics) as real data sources, and a four-pillar model (vibes, specs, skills, agents) for organizing how humans an
  <sub>website</sub>
  <sub>`https://developers.redhat.com/articles/2026/04/07/harness-engineering-structured-workflows-ai-assisted-development`</sub>
- **[Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html)** — Birgitta Böckeler's systematic mental model (April 2026) for coding-agent harnesses, framing them as feedforward guides plus feedback sensors that self-correct before output reaches human eyes. Distinguishes computational controls (linters, tests) from inferential ones (LLM-as-judge), and argues that harnessability should become a first-class criterion in technology and architecture decisions
  <sub>website</sub>
  <sub>`https://martinfowler.com/articles/harness-engineering.html`</sub>
- **[A Practical Guide to Building AI Agents](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/)** — OpenAI's April 2026 comprehensive guide distilling production deployment patterns into actionable best practices: single-agent vs. multi-agent orchestration (manager vs. decentralized handoffs), tool design for many-to-many agent-tool relationships, and layered guardrail patterns combining input validation, output filtering, tool-risk ratings, and human-intervention triggers
  <sub>website</sub>
  <sub>`https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/`</sub>
- **[An Update on Recent Claude Code Quality Reports](https://www.anthropic.com/engineering/april-23-postmortem)** — Anthropic's transparent April 2026 postmortem tracing Claude Code quality degradation to three independent harness-level changes: a default reasoning-effort downgrade, a caching-optimization bug that continuously dropped thinking history from stale sessions, and an overly aggressive verbosity-limiting system prompt. Essential reading for understanding how seemingly minor harness adjustments — prom
  <sub>website</sub>
  <sub>`https://www.anthropic.com/engineering/april-23-postmortem`</sub>
- **[Agent Harness Design: 3 Patterns for Harnessing Claude's Intelligence](https://claude.com/blog/harnessing-claudes-intelligence)** — Anthropic's April 2026 design guide distilling harness engineering into three actionable patterns: build on tools Claude already knows, remove harness assumptions as capabilities improve, and set UX/cost/safety boundaries carefully. A practical complement to the "agent = model + harness" framing that helps teams decide what scaffolding to keep, add, or remove over time
  <sub>website</sub>
  <sub>`https://claude.com/blog/harnessing-claudes-intelligence`</sub>
- **[Code as Agent Harness](https://arxiv.org/abs/2605.18747)** — May 2026 survey framing code as the basis for agent infrastructure rather than merely output: it unifies harness interface, mechanisms, and multi-agent scaling through shared code artifacts, and surfaces open challenges from verification under incomplete feedback to regression-free improvement
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2605.18747`</sub>
- **[AI Harness Engineering: A Runtime Substrate for Foundation-Model Software Agents](https://arxiv.org/abs/2605.13357)** — May 2026 formalization of the harness as the runtime substrate that mediates model–environment interaction: eleven component responsibilities (task specification, verification, failure attribution, and more) operationalized as a four-level ladder (H0–H3) that progressively exposes runtime support to the agent, plus a trace-based protocol that packages runs into auditable episode files. Complements
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2605.13357`</sub>
- **[Architectural Design Decisions in AI Agent Harnesses](https://arxiv.org/abs/2604.18071)** — April 2026 empirical study of 70 public agent systems across five recurring dimensions (subagent architecture, context management, tool systems, safety mechanisms, orchestration) that synthesizes five architectural patterns. The comparative research package turns harness selection from a framework popularity contest into a reasoned comparison of design trade-offs
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2604.18071`</sub>
- **[Tuning the harness, not the model: a Nemotron 3 Ultra playbook](https://blog.langchain.com/tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook)** — LangChain's July 2026 playbook showing how harness-only tuning brought Nemotron 3 Ultra within one point of Opus 4.8 on Deep Agents at roughly one-tenth the cost ($4.48 vs $43.48). The clearest recent demonstration that evals are the training data for harness work and that fit — not raw model capability — determines how much quality reaches the task
  <sub>website</sub>
  <sub>`https://blog.langchain.com/tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook`</sub>
- **[Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/)** — Lilian Weng's July 2026 synthesis framing the harness as the deployment layer of recursive self-improvement: three design patterns (workflow automation, filesystem as persistent memory, sub-agents/backend jobs), a case study of the tool surface stabilized across Claude Code, Codex, OpenCode, and Cursor, and a map of self-improving-harness research from STOP through Meta-Harness, ADAS, AFlow, and A
  <sub>website</sub>
  <sub>`https://lilianweng.github.io/posts/2026-07-04-harness/`</sub>
- **[The State Of AI Harness Engineering 2026](https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html)** — François Zaninotto's September 2026 synthesis grounded in an audit of 246 open-source harness repos and 57 publications: 60% of harnesses ship without tests or evals, machine-generated context files *reduce* success rates while increasing inference cost (ETH Zurich), more than four agent-to-agent handoffs almost always fail (Microsoft), and reviewer agents can degrade performance. The headline dat
  <sub>website</sub>
  <sub>`https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html`</sub>
- **[Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents](https://arxiv.org/abs/2609.00006)** — July 2026 source-code study of eleven production coding harnesses (Claude Code, Codex CLI, Gemini CLI, Mistral Vibe, OpenHands, Aider, Mini-SWE-Agent, Hermes, Pi, OpenCode, OpenClaw) with Omnigent as a meta-harness contrast point: seven canonical subsystems each mapped at their minimal and maximal implementation, yielding 13 cross-cutting observations and a catalog of 29 recurring design patterns.
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2609.00006`</sub>
- **[Agent Harness Engineering](https://addyosmani.com/blog/agent-harness-engineering/)** — Addy Osmani's April 2026 synthesis built around two durable ideas: the *ratchet principle* (every observed agent failure becomes a permanent harness constraint — rules are earned from real failures, not brainstormed up front) and the *skill issue* reframe (most agent failures are harness configuration problems, backed by a Terminal Bench 2.0 climb from Top 30 to Top 5 with the model held fixed). I
  <sub>website</sub>
  <sub>`https://addyosmani.com/blog/agent-harness-engineering/`</sub>

## Planning &amp; Task Decomposition

- **[GitHub Spec Kit](https://github.com/github/spec-kit)** — GitHub's open-source toolkit for spec-driven development: spec.md → plan.md → tasks.md artifacts convert natural-language intent into a machine-checkable plan before any code is written, with /specify, /plan, /tasks, and /implement commands that run across Claude Code, Copilot, Codex, and Gemini CLI. The clearest reference implementation of treating spec/plan/task documents — not the prompt — as t
  <sub>★ 154.3k · Python · MIT · source · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/github/spec-kit.git`</sub>
- **[Diagrams](https://github.com/mingrammer/diagrams)** — Python "diagram as code" library that renders cloud and system architecture (AWS, Azure, GCP, Kubernetes, on-prem, C4) from plain code via Graphviz. Useful as a planning artifact an agent can emit and a reviewer can diff: an architecture diagram generated from a script lives in version control next to PLAN.md, so design changes show up in code review instead of in a binary image nobody re-checks
  <sub>★ 42.8k · Python · MIT · source · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mingrammer/diagrams.git`</sub>
- **[microsoft/TaskWeaver](https://github.com/microsoft/TaskWeaver)** — Code-first task decomposition framework with a planner/executor split and a plugin system for injecting domain knowledge into the planning layer. The most complete reference implementation of plan-then-execute with stateful task tracking
  <sub>★ 6.2k · Python · MIT · pip · pushed 2026-03-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install git+https://github.com/microsoft/TaskWeaver@<TAG>`</sub>
- **[Plan-and-Execute Agents](https://blog.langchain.com/plan-and-execute-agents/)** — The canonical engineering write-up separating planning from execution as distinct harness layers: a planner LLM generates the step list once; an executor agent works through it, replanning only when needed. Defines the pattern that most modern task-decomposition harnesses follow
  <sub>website</sub>
  <sub>`https://blog.langchain.com/plan-and-execute-agents/`</sub>
- **[LATS: Language Agent Tree Search](https://arxiv.org/abs/2310.04406)** — Unifies reasoning, acting, and planning via Monte Carlo Tree Search over agent trajectories. Directly informs harness design: external tool feedback as tree-search signals, trajectory backtracking on failure, and depth-bounded exploration make this the most actionable planning research for harnesses with real environment interaction
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2310.04406`</sub>
- **[Agyn: A Multi-Agent System for Team-Based Autonomous Software Engineering](https://arxiv.org/abs/2602.01465)** — Demonstrates specialized harness patterns for coordinating heterogeneous agent teams (planner, coder, reviewer, executor) on software engineering tasks. Shows how role-specific agents with different model sizes and tool access produce better outcomes than single-agent approaches, with concrete metrics on task decomposition effectiveness
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2602.01465`</sub>
- **[Plan-and-Act: Improving Planning of Agents for Long-Horizon Tasks](https://arxiv.org/abs/2503.09572)** — Modular framework separating high-level planning from low-level execution through synthetic data generation and explicit structured planning. Achieves 57.58% success on WebArena-Lite and 81.36% on WebVoyager. The key harness insight is that planner and executor can be specialized independently — different model sizes, tool access, and reasoning budgets for each layer — improving overall reliabilit
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2503.09572`</sub>
- **[Choosing the Right Multi-Agent Architecture](https://blog.langchain.com/choosing-the-right-multi-agent-architecture/)** — Decision framework for four multi-agent patterns (subagents, skills, handoffs, router) with concrete performance data: subagents process 67% fewer tokens than skills in multi-domain scenarios because context isolation prevents cross-domain bloat. The five-dimension matching table (distributed development, parallelization, multi-hop, user interaction, latency) is the most actionable published guide
  <sub>website</sub>
  <sub>`https://blog.langchain.com/choosing-the-right-multi-agent-architecture/`</sub>
- **[Multi-Agent Workflows Often Fail. Here's How to Engineer Ones That Don't](https://github.blog/ai-and-ml/generative-ai/multi-agent-workflows-often-fail-heres-how-to-engineer-ones-that-dont/)** — GitHub's February 24, 2026 distillation of a failure pattern most harnesses eventually rediscover: multi-agent systems behave like distributed systems, so every handoff needs typed schemas, constrained action schemas, and explicit boundary validation. Worth including because it turns "add more agents" from a vibe into an interface design problem you can actually reason about
  <sub>website</sub>
  <sub>`https://github.blog/ai-and-ml/generative-ai/multi-agent-workflows-often-fail-heres-how-to-engineer-ones-that-dont/`</sub>
- **[Effective Harnesses for Long-Running Agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)** — Anthropic's pattern for maintaining agent progress across multiple context windows: an initializer agent sets up the environment once and hands off to a coding agent that makes incremental progress each session. The structured handoff mechanism — feature lists, git commits, and test gates as cross-session state — is the reference design for any harness where a task exceeds a single context window
  <sub>website</sub>
  <sub>`https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents`</sub>
- **[Task-Adaptive Multi-Agent Orchestration (AdaptOrch)](https://arxiv.org/abs/2602.16873)** — February 2026 framework that dynamically selects orchestration topology (parallel, sequential, hierarchical, or hybrid) based on task dependency graphs rather than fixed pipeline architecture. Demonstrates that topology choice is a harness-level lever that can improve performance 12–23% over model selection alone
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2602.16873`</sub>
- **[Task-Decoupled Planning for Long-Horizon Agents (TDP)](https://arxiv.org/abs/2601.07577)** — January 2026 planning framework that combines task decomposition with modular agent design: a Supervisor decomposes tasks into a dependency graph, Planner &amp; Executor agents solve each decoupled sub-task node independently, and a Self-Revision module updates the graph after execution. The key harness insight is that decoupling planning from execution at the sub-task level enables localized replanni
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2601.07577`</sub>
- **[Fresh Memory, Stale Plans: Derivation Currency for Distributed LLM-Agent Memory](https://arxiv.org/abs/2609.03340)** — September 2026 paper naming the failure mode every freshness check misses: an agent can inherit the *latest* requirement through shared memory while executing a plan derived from inputs that have since moved on. Timestamp/head comparisons check *observation* currency (is my copy current?) rather than *derivation* currency (are the inputs this plan was computed from still current?), which is why su
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2609.03340`</sub>
- **[The EPIC Framework for Spec-Driven Development](https://arxiv.org/abs/2610.07534)** — October 2026 study that scores the specs, plans, and task files of 114 open-source spec-driven-development repositories against ISO/IEC/IEEE 29148 and distills the top scorers into 40 practices across 10 quality dimensions. The correlational result is the argument for treating plan artifacts as a lintable harness surface: repositories in the top third of spec quality spend 11.8% of commits on bug
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2610.07534`</sub>

## Agent Loop

- **[Loop Engineering](https://github.com/cobusgreyling/loop-engineering)** — Practical design system for agent loops with seven production patterns, cross-tool starter kits, and CLI tools that score readiness, scaffold state, estimate cost, detect drift, and isolate worktrees. The clearest open-source resource for moving from one-off prompting to durable, observable agent loops
  <sub>★ 11.9k · TypeScript · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @cobusgreyling/loop init . --pattern daily-triage --tool claude`</sub>
- **[deepclaude](https://github.com/aattaran/deepclaude)** — Ports Claude Code's full agent loop to DeepSeek V4 Pro and other Anthropic-compatible backends while preserving the same UX. The strongest practical evidence that loop architecture — not model identity — determines agent behavior, and a concrete starting point for building backend-agnostic harnesses
  <sub>★ 2.3k · JavaScript · MIT · source · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/aattaran/deepclaude.git`</sub>
- **[statewright](https://github.com/statewright/statewright)** — State machine guardrails that constrain which tools an agent can call in each phase of a workflow, turning open-ended loops into deterministic state transitions. The research result is striking: local models went from 2/10 to 10/10 passing on a SWE-bench subset purely by shrinking the tool space, proving that loop structure — not model size — is the binding constraint
  <sub>★ 512 · JavaScript · source · pushed 2026-11-25 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/statewright/statewright.git`</sub>
- **[Life-Harness](https://github.com/Tianshi-Xu/Life-Harness)** — Official implementation of a lifecycle-aware runtime harness that improves frozen LLM agents by adapting the model-environment interface across four layers: environment contract, procedural skills, action realization, and trajectory regulation. The key result is that harness-side adaptation transfers across 18 model backbones, proving that many agent failures are interface mismatches rather than r
  <sub>★ 229 · Python · MIT · source · pushed 2026-11-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Tianshi-Xu/Life-Harness.git`</sub>
- **[AgentSPEX](https://github.com/ScaleML/AgentSPEX)** — UIUC's open-source specification and execution language for LLM-agent workflows: declarative YAML with typed steps, branching, loops, and explicit state management, backed by a Docker sandbox with 50+ MCP tools, checkpointing, and trajectory logging. A concrete reference for turning ad-hoc agent loops into version-controlled, reproducible harness artifacts
  <sub>★ 102 · Python · Apache-2.0 · source · pushed 2026-07-22 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/ScaleML/AgentSPEX.git`</sub>
- **[Confucius Code Agent (CCA)](https://github.com/facebookresearch/cca-swebench)** — February 2026 production-grade coding agent from Meta/Harvard built on the Confucius SDK, which structures harness design around three perspectives: Agent Experience (AX), User Experience (UX), and Developer Experience (DX). Features a unified orchestrator with advanced context management, persistent note-taking for cross-session learning, and a meta-agent that automates build-test-improve cycles.
  <sub>★ 45 · Python · MIT · source · pushed 2026-05-21 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/facebookresearch/cca-swebench.git`</sub>
- **[ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)** — The foundational paper defining the Thought/Action/Observation loop structure that underlies virtually every agent harness. Required reading for understanding why the loop is structured the way it is and where each harness component maps onto the reasoning-acting cycle
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2210.03629`</sub>
- **[LangGraph — Low Level Concepts](https://langchain-ai.github.io/langgraph/concepts/low_level/)** — Models the agent loop explicitly as a directed graph with typed state, conditional edges, and checkpointing. The most concrete engineering treatment of loop control flow: how to implement termination conditions, branch on tool results, and persist mid-loop state for resumption
  <sub>website</sub>
  <sub>`https://langchain-ai.github.io/langgraph/concepts/low_level/`</sub>
- **[Unlocking the Codex Harness: How We Built the App Server](https://openai.com/index/unlocking-the-codex-harness/)** — OpenAI's engineering deep-dive into the Item/Turn/Thread protocol (JSON-RPC/JSONL over stdio) that exposes the Codex harness to every client surface. The most direct first-party account of why approval flows, streaming diffs, and thread persistence demand a purpose-built protocol — and why MCP's tool-oriented model proved insufficient for these requirements
  <sub>website</sub>
  <sub>`https://openai.com/index/unlocking-the-codex-harness/`</sub>
- **[Hooks – Codex](https://developers.openai.com/codex/hooks)** — OpenAI's lifecycle-hook framework for Codex: inject deterministic scripts at SessionStart, PreToolUse, PostToolUse, and other loop events to enforce guardrails, audit actions, and customize agent behavior without relying on prompt-level trust. A concrete reference for programmable harness governance
  <sub>website</sub>
  <sub>`https://developers.openai.com/codex/hooks`</sub>
- **[Extended Thinking — Claude API Docs](https://docs.anthropic.com/en/docs/build-with-claude/extended-thinking)** — The harness-critical reference for integrating extended thinking into agent loops: budget_tokens controls reasoning depth per turn, thinking blocks must be preserved when passing tool results back (omitting them silently breaks multi-step reasoning), and thinking mode cannot change mid-turn. Essential before wiring extended thinking into any tool-use loop
  <sub>website</sub>
  <sub>`https://docs.anthropic.com/en/docs/build-with-claude/extended-thinking`</sub>
- **[Getting started with loops](https://claude.com/blog/getting-started-with-loops)** — Anthropic's June 2026 practical taxonomy of agent loops: turn-based, goal-based (/goal), time-based (/loop, /schedule), and proactive loops. The framework for matching loop primitive to task shape — and the emphasis on deterministic stop conditions and token budgets — makes it a concise reference for choosing the right loop abstraction instead of defaulting to a single conversational turn cycle
  <sub>website</sub>
  <sub>`https://claude.com/blog/getting-started-with-loops`</sub>
- **[Improving Deep Agents with Harness Engineering](https://blog.langchain.com/improving-deep-agents-with-harness-engineering/)** — LangChain's case study showing harness-only changes moved their coding agent from rank 30 to top 5 on Terminal Bench 2.0 with no model swap: structured verification loops, context injection (directory maps + time budget warnings), loop-detection middleware, and a "reasoning sandwich" concentrating maximum thinking at planning and verification phases. The most concrete published demonstration that
  <sub>website</sub>
  <sub>`https://blog.langchain.com/improving-deep-agents-with-harness-engineering/`</sub>
- **[How Middleware Lets You Customize Your Agent Harness](https://blog.langchain.com/how-middleware-lets-you-customize-your-agent-harness/)** — Introduces AgentMiddleware: six composable hooks (before_agent, before_model, wrap_model_call, wrap_tool_call, after_model, after_agent) that intercept every stage of the agent loop. Enables deterministic policy enforcement (PII redaction that can't be trusted to prompts), dynamic tool injection, mid-task model swapping, and production patterns (retry, fallback, HITL interrupts) without modifying
  <sub>website</sub>
  <sub>`https://blog.langchain.com/how-middleware-lets-you-customize-your-agent-harness/`</sub>
- **[The Art of Loop Engineering](https://www.langchain.com/blog/the-art-of-loop-engineering)** — LangChain's June 2026 architecture for stacking four nested loops: the tool-calling agent, a verification grader that retries with feedback, event-driven triggers (cron/webhooks) that turn the agent into a background component, and a hill-climbing loop that rewrites prompts, tools, and graders from production traces. The useful framing is compositional — each outer loop wraps the previous one rath
  <sub>website</sub>
  <sub>`https://www.langchain.com/blog/the-art-of-loop-engineering`</sub>
- **[Agents Learn Their Runtime: Interpreter Persistence as Training-Time Semantics](https://arxiv.org/abs/2603.01209)** — Controlled experiment isolating interpreter state persistence as an independent training variable. The harness finding: mismatching your runtime persistence mode to the model's training-time semantics produces either 80% missing-variable errors (model expects state that doesn't persist) or 3.5× token overhead (model redundantly recomputes state it expects to already have). Persistence is a learned
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2603.01209`</sub>
- **[A Scheduler-Theoretic Framework for LLM Agent Execution](https://arxiv.org/abs/2604.11378)** — April 2026 systematic analysis of 70 open-source LLM agent projects showing 60% adopt the Agent Loop pattern. Proposes a formal scheduler framework that maps execution patterns (Agent Loop, Event-driven, State-machine, Graph/flow, Hybrid) onto a unified control model, making the controllability/expressiveness/implementability trade-offs explicit. Essential reading for choosing the right loop archi
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2604.11378`</sub>
- **[The Design Space of Today's and Future AI Agent Systems](https://arxiv.org/abs/2604.14228)** — April 2026 reverse-engineering of Claude Code's architecture revealing five-stage progressive compaction (budget reduction → snip → microcompact → context collapse → auto-compact), subagent isolation with rebuilt permission contexts, and a 27-event-type hook pipeline. The most detailed public analysis of a production agent loop's internal design decisions — essential for understanding how context
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2604.14228`</sub>
- **[The Coding Harness Behind GitHub Copilot in VS Code](https://code.visualstudio.com/blogs/2026/05/15/agent-harnesses-github-copilot-vscode)** — VS Code team's breakdown of the coding harness behind GitHub Copilot: three core loop responsibilities (context assembly, tool exposure, tool execution), multi-provider model routing across Anthropic, Google, OpenAI, xAI, and Mistral, and the VSC-Bench eval suite with PR-gated assessment. The clearest published account of how a major product treats harness changes as first-class code review criter
  <sub>website</sub>
  <sub>`https://code.visualstudio.com/blogs/2026/05/15/agent-harnesses-github-copilot-vscode`</sub>
- **[Introducing dynamic workflows in Claude Code](https://claude.com/blog/introducing-dynamic-workflows-in-claude-code)** — Anthropic's May 2026 introduction to dynamic parallel subagent orchestration: Claude generates JavaScript orchestration scripts that fan out work to tens or hundreds of parallel subagents with adversarial verification, converging on answers for tasks like the 750k-line Bun Zig-to-Rust port. The key harness insight is that the plan lives in executable code rather than the model's context window, sc
  <sub>website</sub>
  <sub>`https://claude.com/blog/introducing-dynamic-workflows-in-claude-code`</sub>
- **[TomasuLLM: Out-of-Order Speculative Execution for LLM Agents](https://arxiv.org/abs/2609.38201)** — September 2026 paper that ports speculative execution from processor design to the agent loop: the harness predicts future tool calls, runs them early in isolated copy-on-write sandboxes, and commits results in the original trajectory order only after validation — attacking the "observation stall" where long compiles and test suites leave the agent idle. 1.31× speedup on SWE-bench Verified and 1.3
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2609.38201`</sub>

## Context Delivery &amp; Compaction

- **[headroom](https://github.com/headroomlabs-ai/headroom)** — Compresses tool outputs, logs, files, and RAG chunks before they enter the context window, cutting active tokens by 60–95% without changing answers. Ships as a library, proxy, and MCP server — the right drop-in layer for any harness where bulky tool returns are the primary context pressure source
  <sub>★ 81.7k · Python · Apache-2.0 · uv · pushed 2026-12-07 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`uv tool install --python 3.13 "headroom-ai[all]"`</sub>
- **[Context7](https://github.com/upstash/context7)** — MCP server and CLI that injects up-to-date, version-specific library documentation directly into agent context, eliminating hallucinated APIs and outdated code examples caused by stale training data. Ships as both a ctx7 command-line tool and an MCP server with resolve-library-id and query-docs tools
  <sub>★ 66k · TypeScript · MIT · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/upstash/context7.git`</sub>
- **[codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp)** — High-performance code intelligence MCP server that full-indexes repositories into a persistent knowledge graph via tree-sitter AST analysis across 66 languages. Replaces dozens of file-read/grep cycles with sub-millisecond structured queries, cutting active tokens by 120× and turning codebase navigation from a context-pressure problem into a pointer-chasing problem
  <sub>★ 49.7k · C · MIT · psh · pushed 2026-12-07 · macOS</sub>
  <sub>`irm https://raw.githubusercontent.com/DeusData/codebase-memory-mcp/main/scripts/setup-windows.ps1 | iex`</sub>
- **[OpenViking](https://github.com/volcengine/OpenViking)** — ByteDance/Volcengine's open-source context database that puts an agent's knowledge, memory, and skills in one virtual filesystem under viking://, navigated with ls/tree/read/grep and inspectable by humans instead of hidden in an embedding store. Every directory carries generated L0 abstracts and L1 overviews so agents read summaries before opening full content (L2), retrieval is scoped to a direct
  <sub>★ 43.3k · Python · AGPL-3.0 · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install openviking --upgrade`</sub>
- **[context-mode](https://github.com/mksglu/context-mode)** — MCP server that intercepts raw tool output before it enters the context window, sandboxing bulky data (Playwright snapshots, GitHub issues, logs) outside the LLM and retrieving only relevant fragments via BM25 when needed. The "think in code" paradigm — replacing ten file-read tool calls with one script execution — is a concrete harness pattern for turning context pressure into a programming probl
  <sub>★ 35k · JavaScript · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g context-mode`</sub>
- **[DESIGN.md](https://github.com/google-labs-code/design.md)** — Google Labs' specification for describing visual identity systems to coding agents: machine-readable design tokens (YAML front matter) combined with human-readable design rationale (markdown prose) give agents a persistent, structured understanding of design constraints without requiring custom tool chains
  <sub>★ 29.7k · TypeScript · Apache-2.0 · npx · pushed 2026-11-18 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx @google/design.md lint DESIGN.md`</sub>
- **[OpenWiki](https://github.com/langchain-ai/openwiki)** — LangChain's CLI that writes and maintains agent-readable wikis for codebases or purpose memory, turning documentation drift into a versioned, automatable harness artifact. Emits Google Open Knowledge Format bundles so curated context stays portable across agents and can be kept fresh via CI
  <sub>★ 18.3k · TypeScript · MIT · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g openwiki`</sub>
- **[Trellis](https://github.com/mindfold-ai/Trellis)** — Replaces the bloated CLAUDE.md pattern with a progressive spec system: agents load only the standards, task PRDs, and session journals relevant to the current step. The cross-platform adapter layer turns vendor-specific harness configuration into a portable team practice rather than a per-tool hack
  <sub>★ 15.2k · TypeScript · AGPL-3.0 · npm · pushed 2026-09-29 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @mindfoldhq/trellis@latest`</sub>
- **[Graft](https://github.com/trailhq/Trail-Code)** — Builds a local, regenerable graph of plain-English system explanations and code relationships, then rides along inside Claude Code, Cursor, Codex, and Gemini via MCP and statusline hooks so the agent stops rediscovering the repo every session. The published SWE-bench Verified and efficiency benchmarks make it the clearest recent demonstration that context delivery for coding agents is a navigation
  <sub>★ 11.7k · TypeScript · MIT · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g @trailhq/trail-code`</sub>
- **[LLMLingua](https://github.com/microsoft/LLMLingua)** — Microsoft Research's prompt compression toolkit (up to 20x compression, minimal performance loss) that can be embedded as a preprocessing step in the context delivery layer. LLMLingua-2 adds 3–6x speed gains, making it viable for latency-sensitive agent loops
  <sub>★ 7k · Python · MIT · pip · pushed 2026-11-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install llmlingua`</sub>
- **[MinishLab/semble](https://github.com/MinishLab/semble)** — Code search primitive that replaces grep+read cycles with natural-language retrieval, cutting active tokens by ~98% while keeping 99% of a transformer-based retriever's accuracy. Ships as an MCP server and CLI, runs on CPU with zero external dependencies — the right drop-in for any coding agent harness struggling with context pressure
  <sub>★ 6.5k · Python · MIT · uv · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install semble`</sub>
- **[Mirage](https://github.com/strukto-ai/mirage)** — Mounts S3, Slack, Gmail, GitHub, and Redis side-by-side as a single virtual filesystem so agents interact with every backend through familiar bash commands instead of learning N distinct APIs. The key harness insight: LLMs are already fluent in grep, cat, and cp — leveraging that vocabulary eliminates tool-schema bloat and makes cross-service pipelines compose as naturally as local shell scripts
  <sub>★ 4k · TypeScript · Apache-2.0 · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @struktoai/mirage-cli`</sub>
- **[SoL-Pi](https://github.com/NVlabs/SoL-Pi)** — NVIDIA's September 2026 extension for the Pi harness that packages four efficiency mechanisms discovered by running 152 candidate ideas through auto-research loops: Action Fusion (an edit runs its follow-up validation in the same tool call), ObservationPack (repeated large tool results become stable handles with exact paged recall), an Evidence-Preserving Reducer (long logs compact to receipts onl
  <sub>★ 3.7k · TypeScript · MIT · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/NVlabs/SoL-Pi.git`</sub>
- **[ktx](https://github.com/Kaelio/ktx)** — Self-improving executable context layer for data and analytics agents: it ingests warehouses, BI tools, and wikis to build a semantic layer with approved metrics, joinable columns, and resolved fan/chasm traps, then serves the result to Claude Code, Codex, and Cursor through MCP. Fills the gap where general-purpose agents invent metric logic on every question — it turns warehouse querying from a p
  <sub>★ 1.7k · TypeScript · Apache-2.0 · npm · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @kaelio/ktx`</sub>
- **[dirac](https://github.com/dirac-run/dirac)** — Coding agent harness optimized for surgical context curation and API cost reduction: Hash Anchored edits, massively parallel operations, and AST manipulation combine to cut costs 50–80% while improving code quality. Demonstrates that precise context delivery — not just bulk compression — is the right lever for efficient coding agents
  <sub>★ 1.6k · TypeScript · Apache-2.0 · npm · pushed 2026-12-03 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g dirac-cli`</sub>
- **[harness-experimental](https://github.com/hoangnb24/repository-harness)** — Repository-level operating harness that turns any software repo into an agent-ready workspace: structured AGENTS.md, HARNESS.md, and FEATURE_INTAKE.md give agents the missing project context — where to start, what the product contract says, how risky the change is, and which decisions future agents should inherit. The most concrete open-source implementation of "coding agents need better repositor
  <sub>★ 1.3k · Rust · MIT · source · pushed 2026-11-19 · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/hoangnb24/harness-experimental.git`</sub>
- **[Token Savior](https://github.com/Mibayy/token-savior)** — MCP server that indexes codebases by symbol (functions, classes, call graphs) so agents navigate by pointer instead of reading whole files, cutting active tokens by 77% and benchmark wall time by 76%. Demonstrates that context delivery for coding agents is a navigation problem, not just a compression problem
  <sub>★ 1.2k · Python · MIT · uv · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx token-savior-recall`</sub>
- **[PRO-LONG](https://github.com/alexisfox7/PRO-LONG)** — Programmatic memory framework for long-horizon agents: the harness appends all observations to a structured log and lets the agent search it with code instead of relying on fixed summarization or compaction policies. Achieves 4.2–5.8× token reduction and matches or exceeds specialized harnesses on ARC-AGI-3, showing that long-horizon context management can be a programmable retrieval problem rathe
  <sub>★ 466 · Python · MIT · clone · pushed 2026-11-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/alexisfox7/PRO-LONG.git`</sub>
- **[Effective Context Engineering for AI Agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)** — Anthropic's systematic guide to managing the full context state—system prompts, tools, MCP, and message history—as a finite, curated resource. Reframes harness design as "what configuration of context produces the desired behavior?" rather than just prompt wording
  <sub>website</sub>
  <sub>`https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents`</sub>
- **[Compaction — Claude API Docs](https://platform.claude.com/docs/en/build-with-claude/compaction)** — Anthropic's reference for server-side context compaction: automatically summarizes older context when approaching the window limit. Reduced token consumption by 84% in a 100-turn web search eval while allowing agents to complete workflows that would otherwise hit context limits
  <sub>website</sub>
  <sub>`https://platform.claude.com/docs/en/build-with-claude/compaction`</sub>
- **[Prompt Caching — Claude API Docs](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)** — The most effective harness-level cost lever: cache repeated system prompts, tool definitions, and long documents across requests. Explains where to place cache_control breakpoints for maximum reuse across multi-turn agent sessions
  <sub>website</sub>
  <sub>`https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching`</sub>
- **[Autonomous Context Compression](https://blog.langchain.com/autonomous-context-compression/)** — Shifts context compression from harness-controlled (compacting at a fixed token threshold) to agent-controlled: agents call a dedicated tool to trigger compression when strategically appropriate — between tasks or before consuming large inputs. Eliminates the failure mode where reactive-at-limit compaction interrupts agents mid-subtask and corrupts in-flight reasoning state
  <sub>website</sub>
  <sub>`https://blog.langchain.com/autonomous-context-compression/`</sub>
- **[Active Context Compression: Autonomous Memory Management in LLM Agents](https://arxiv.org/abs/2601.07190)** — Proposes a "Focus Agent" architecture where the agent autonomously decides when to consolidate interaction history into a persistent Knowledge block and prune raw context — shifting compression from a harness-enforced policy to a model-controlled action. Produces 22.7% token reduction with no accuracy loss on long-horizon tasks; the core contribution is making the compression unit semantically coh
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2601.07190`</sub>
- **[Making Agent-Friendly Pages with Content Negotiation](https://vercel.com/blog/making-agent-friendly-pages-with-content-negotiation)** — Vercel's February 3, 2026 implementation guide for serving text/markdown when agents request it via Accept: text/markdown, while preserving the same human-facing HTML URL. This is a real harness primitive, not just a docs trick: it removes boilerplate before it ever enters the context window and gives agents cleaner, cheaper inputs without custom scrapers
  <sub>website</sub>
  <sub>`https://vercel.com/blog/making-agent-friendly-pages-with-content-negotiation`</sub>
- **[ByteRover: Agent-Native Memory Through LLM-Curated Hierarchical Context](https://arxiv.org/abs/2604.01599)** — LLM-curated hierarchical context management for agents where the model itself learns to weight information importance across multiple hierarchy levels. Reduces token overhead through learned relevance filtering without sacrificing comprehension. Directly applicable to any harness where context budget is the limiting factor — letting the model curate what belongs in active memory vs. what can be re
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2604.01599`</sub>
- **[Claude Code Compaction: How Context Compression Works](https://okhlopkov.com/claude-code-compaction-explained/)** — March 2026 deep-dive into Claude Code's automatic compaction mechanism: what survives (current task, recent errors, file names) vs. what gets lost (initial instructions, intermediate decisions, style rules). Key harness insight: never rely on compaction for critical rules — move them to CLAUDE.md where they live in the system prompt and survive any compression. Essential practical guidance for any
  <sub>website</sub>
  <sub>`https://okhlopkov.com/claude-code-compaction-explained/`</sub>
- **[Context Pruning for Coding Agents via Multi-Rubric Latent Reasoning](https://arxiv.org/abs/2605.15315)** — Decomposes code relevance into two interpretable dimensions — semantic evidence and dependency support — rather than collapsing all retention decisions into a single score. Saves up to 31% more tokens on multi-turn coding agent tasks while improving Exact Match by up to +3.5, demonstrating that coding-agent context pruning needs domain-specific rubrics rather than generic compression
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2605.15315`</sub>
- **[Organizing Context in a Multi-Agent Harness](https://www.langchain.com/blog/organizing-context-in-a-multi-agent-harness)** — LangChain's September 2026 introduction of context modes for subagents: isolated subagents start fresh (context isolation as a firewall), while forked subagents inherit the supervisor's full conversation — excised trailing tool call, task description rewritten as a user message, prompt caching preserved by design. The worker-vs-verifier decision rule — fork workers that continue in-progress invest
  <sub>website</sub>
  <sub>`https://www.langchain.com/blog/organizing-context-in-a-multi-agent-harness`</sub>
- **[Boris Cherny: Building Claude Code (YC Startup School, July 2026)](https://www.ycombinator.com/library/UN-boris-cherny-building-claude-code)** — The Claude Code creator's account of shipping Opus 5: Anthropic deleted ~80% of the system prompt because it encoded corrections for behaviors the model no longer has, with no eval regression. The ablation methodology — strip the prompt entirely, add back only lines that fix repeated failures, repeat at every model release — is the sharpest published answer to harness rot: accumulated instructions
  <sub>website</sub>
  <sub>`https://www.ycombinator.com/library/UN-boris-cherny-building-claude-code`</sub>
- **[Context management in agent harnesses: memory, files, and subagents](https://arize.com/blog/context-management-in-agent-harnesses/)** — Arize's April 2026 comparative teardown of how Pi, OpenClaw, Claude Code, and Letta each manage context as an active resource: hard read caps with pagination, LLM compaction triggered at token thresholds with tool-call boundary safety, oversized-result persistence to disk, and subagent context isolation. The striking finding is convergence — four independent harnesses plus Arize's own production a
  <sub>website</sub>
  <sub>`https://arize.com/blog/context-management-in-agent-harnesses/`</sub>
- **[Context Engineering in 2026: Why We Stopped Compacting Our Agent's Context](https://www.louisbouchard.ai/context-engineering-2026/)** — August 2026 controlled study on a production AI tutor (660 turns, planted-fact probes) that inverts the compaction default: keeping full history reached 100% memory recall at $0.11/turn while the compacting setup managed 58% recall at $0.24/turn, because summarization rewrites the cached prefix and destroys cache hits. The decision framework — name the real constraint first (window size → retrieva
  <sub>website</sub>
  <sub>`https://www.louisbouchard.ai/context-engineering-2026/`</sub>
- **[AutoCompact: Learning When to Compact Context in Long-Horizon Coding Agents](https://arxiv.org/abs/2610.02163)** — October 2026 paper that turns compaction timing from a fixed harness policy into a learned agent behavior: a judge corrects compaction timing, summary quality, and post-compaction actions in collected trajectories, then supervised fine-tuning plus joint RL optimizes coding and compaction together. +9.2% absolute on SWE-bench Verified and +5.0% on SWE-PolyBench Verified — including in a 256K window
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2610.02163`</sub>
- **[Context Compaction Theory](https://arxiv.org/abs/2608.01326)** — August 2026 paper (Tirmazi, Markelon, Bishop, Mitzenmacher) that initiates the formal study of compaction: the minimum budget an agent needs to answer future queries within a target error is exactly characterized by the one-way communication complexity of the induced problem, and the two dominant compaction strategies — selecting a subset of accumulated state vs. generating a bounded-length summar
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2608.01326`</sub>
- **[The Compaction Cliff in Long-Running AI Agent Memory](https://arxiv.org/abs/2608.22752)** — CIKM 2026 paper measuring what compaction actually destroys: Claude Code's /compact prompt on Sonnet 4.6 retains only 53% of safety rules after one round and 10% after five, with the same decay across four model families and every summarization strategy tested. The proposed Knowledge Triage classifies each knowledge line by type (constraint, procedural, belief, preference, episodic) and routes eac
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2608.22752`</sub>
- **[Diagnosing and Mitigating Context Rot in Long-horizon Search](https://arxiv.org/abs/2606.29718)** — GAIR/SJTU paper that names the failure mode compaction debates usually miss: *premature termination*, where search agents give up or answer uncertainly on problems they can solve, with the rate rising as context accumulates — long before the window fills. Pruning experiments show content matters more than length (dropping history removes give-ups but causes no-answer spikes, so noise is the toxin,
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2606.29718`</sub>
- **[AGENTS.md vs CLAUDE.md: which file each harness reads](https://rigfit-harness.vercel.app/agents-md-vs-claude-md/)** — Side-by-side of how Claude Code, Codex, OpenCode (v1 and v2), goose, Aider and Gemini CLI discover and prioritize repo instruction files (fallback rules, override files, size limits such as Codex's 32 KiB default), each claim linked to the vendor's docs and dated. Useful when one repo has to deliver the same context to several harnesses
  <sub>website</sub>
  <sub>`https://rigfit-harness.vercel.app/agents-md-vs-claude-md/`</sub>
- **[Slipstream: Trajectory-Grounded Compaction Validation for Long-Horizon Agents](https://arxiv.org/abs/2605.08580)** — May 2026 paper attacking compaction's structural validation gap: synchronous compaction must condense context without knowing what the agent will need next, and because post-compaction steps are conditioned on the summary itself, compaction errors silently propagate through coherent-but-wrong behavior. Slipstream runs the compactor asynchronously in parallel with continued execution and validates
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2605.08580`</sub>
- **[Vis: the model folds its own context](https://github.com/Blockether/vis/blob/main/resources/vis-docs/context-management.md)** — Instead of compaction at a token limit, the model replaces settled steps with its own gist in a normal step, with no extra model call. From 75% of the budget the harness hints, above 100% it requires a fold; folded steps stay saved and readable
  <sub>Clojure · Apache-2.0 · in-repo · pushed 2026-12-07</sub>
  <sub>`git clone https://github.com/Blockether/vis.git && cd vis/resources/vis-docs/context-management.md`</sub>

## Memory &amp; State

- **[mem0](https://github.com/mem0ai/mem0)** — Drop-in universal memory layer (YC-backed, AWS Agent SDK's exclusive memory provider) that handles cross-session retention without custom harness-level state management code. Lowest integration cost for production-grade persistent memory
  <sub>★ 70.2k · Python · Apache-2.0 · npm · pushed 2026-12-04 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npm install -g @mem0/cli # or: pip install mem0-cli`</sub>
- **[Hindsight](https://github.com/hindsightai/hindsight)** — Agent memory system organized around three explicit operations—retain, recall, and reflect—with semantic, keyword, graph, and temporal retrieval plus an MCP server. The June 2026 release and production usage make it a concrete reference for turning cross-session persistence from passive storage into an active learning layer inside the harness
  <sub>★ 65.3k · Python · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx @vectorize-io/hindsight-coding-agents install all # every detected agent, wired natively`</sub>
- **[MemPalace](https://github.com/MemPalace/mempalace)** — Local-first AI memory system that stores conversation history verbatim and retrieves it with semantic search through a structured palace architecture (wings, rooms, drawers). Achieves 96.6% R@5 on LongMemEval with zero LLM calls, making it the best-benchmarked open-source memory layer for agents that need cross-session persistence without cloud dependencies
  <sub>★ 60.9k · Python · MIT · npx · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add MemPalace/mempalace`</sub>
- **[cognee](https://github.com/topoteretes/cognee)** — Open-source memory platform with a hybrid graph-vector-relational poly-store that lets agents recall facts through both semantic similarity and structured graph traversal — the practical middle ground between flat vector stores and full multi-graph research systems. The self-improving pipeline reweights edges from agent feedback, and the 14-tool MCP server makes it a drop-in memory primitive for p
  <sub>★ 33.9k · Python · Apache-2.0 · pip · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install cognee`</sub>
- **[TencentDB-Agent-Memory](https://github.com/TencentCloud/TencentDB-Agent-Memory)** — Tencent's fully local agent memory system with a 4-tier progressive pipeline (Conversation → Atom → Scenario → Persona) and symbolic short-term memory via Mermaid canvases. The benchmark data is striking: 61% token reduction and 51% relative pass-rate improvement on long-horizon tasks, demonstrating that hierarchical memory architecture outperforms flat vector stores for coding agents
  <sub>★ 31.4k · TypeScript · clone · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/TencentCloud/TencentDB-Agent-Memory.git`</sub>
- **[agentmemory](https://github.com/rohitg00/agentmemory)** — Persistent memory server for coding agents that retrieves only the top-K relevant observations via hybrid BM25 + vector + graph search instead of loading a whole memory file into context (~1,900 vs 22K+ tokens at 240 observations, 92% fewer). Reports 95.2% R@5 on LongMemEval-S with a local embedding model, plus a reproducible eval harness to check that claim. One server serves 20+ agents (Claude C
  <sub>★ 30.8k · TypeScript · Apache-2.0 · npm · pushed 2026-12-07 · Win? · WSL2 · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g @agentmemory/agentmemory@latest`</sub>
- **[Letta (MemGPT)](https://github.com/letta-ai/letta)** — The reference architecture for stateful agents: three-tier memory (core / archival / recall) maps directly to harness state management design. Their agent loop redesign post is the most thorough public analysis of how memory structure shapes the harness
  <sub>★ 25.7k · Apache-2.0 · npm · pushed 2026-10-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @letta-ai/letta-code`</sub>
- **[engram](https://github.com/Gentleman-Programming/engram)** — Persistent memory for AI coding agents delivered as a single Go binary with SQLite + FTS5 and 18 MCP tools for save, search, session lifecycle, and conflict detection. The agent-agnostic, zero-dependency design makes cross-session memory a local harness primitive rather than a managed cloud service
  <sub>★ 8.4k · Go · MIT · brew · pushed 2026-11-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`brew install gentleman-programming/tap/engram`</sub>
- **[Zep](https://github.com/getzep/zep)** — Purpose-built agent memory store with automatic conversation summarization, entity extraction, and semantic search over session history. Solves long-session context overflow at the memory layer rather than forcing the harness to manage trimming manually
  <sub>★ 5k · Python · Apache-2.0 · pip · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install zep-cloud`</sub>
- **[mex](https://github.com/mex-memory/mex)** — Turns agent-learned project knowledge into a repo-local, symbol-grounded wiki with drift detection and task-aware routing. The critical gap it fills: most agent memory stores facts, but mex keeps those facts connected to the exact code symbols they describe and flags when code changes invalidate them — making memory freshness a harness-level concern rather than a manual cleanup task
  <sub>★ 1.8k · TypeScript · MIT · npm · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm i -g mex-agent@next`</sub>
- **[deja-vu](https://github.com/vshulcz/deja-vu)** — Indexes coding-agent sessions already written to disk and serves them back over MCP with no LLM calls, embeddings, or API keys. The zero-dependency binary solves the memory cold-start problem for cross-session persistence and demonstrates that agent memory can be built on existing filesystem traces rather than a separate learning pipeline
  <sub>★ 1.8k · Go · MIT · winget · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`winget install vshulcz.deja-vu`</sub>
- **[claude-memory-compiler](https://github.com/coleam00/claude-memory-compiler)** — Turns raw Claude Code sessions into a self-evolving knowledge base: hooks capture every interaction, the Agent SDK extracts decisions and lessons, and an LLM compiler distills them into structured, cross-referenced articles that improve retrieval quality over time. The most concrete open-source implementation of trace-driven memory evolution for coding agents
  <sub>★ 1.3k · Python · source · pushed 2026-04-06 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/coleam00/claude-memory-compiler.git`</sub>
- **[Stash](https://github.com/alash3al/stash)** — Self-hosted persistent memory layer with an 8-stage consolidation pipeline (episodes → facts → relationships → patterns) and built-in MCP server. The critical gap it fills: production-grade cross-session memory without cloud dependencies or complex infrastructure — a single Docker Compose gives you Postgres, pgvector, and background consolidation
  <sub>★ 772 · Go · Apache-2.0 · clone · pushed 2026-11-28 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/alash3al/stash.git`</sub>
- **[trajectory](https://github.com/letta-ai/trajectory)** — Letta's July 2026 library that normalizes native session transcripts from 15+ harnesses (Claude Code, Codex, Cursor, OpenCode, Pi, Gemini CLI, OpenHands, and more) into one validated, model-ready record format. Fills a real infrastructure gap — every runtime logs the same concepts (messages, reasoning, tool calls, results) in incompatible formats — and is explicitly designed for *agent* consumptio
  <sub>★ 300 · TypeScript · Apache-2.0 · pip · pushed 2026-11-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install agent-trajectory`</sub>
- **[Brain4Agent](https://github.com/SparkofSpike/Brain4Agent)** — Retrieves an agent's stored turns with BM25 and makes no model calls on the retrieval path, so memory costs no API key and no cold start. Two harness-level ideas are worth copying even if you never install it: character bigrams give CJK retrieval without a segmentation model, and the index and the query are tokenized differently (the index keeps words and bigrams, the query drops question words an
  <sub>★ 192 · Python · Apache-2.0 · pip · pushed 2026-12-06 · Win · WSL2? · macOS · Linux</sub>
  <sub>`pip install "Brain4Agent[precise]" # recommended: adds jieba, hit@1 0.950`</sub>
- **[Senrelay (ContextCore)](https://github.com/qingsongcui/ContextCore)** — Local-first macOS harness workbench combining raw cross-agent session relay (/contextcore bounded transcript paging with Git worktree disambiguation and must_not_execute=true gates) and dual-tier memory (working_tasks + source-quoted contents with explicit supersession and rollback snapshots), plus a 15-host MCP/skills/rules config path reference
  <sub>★ 102 · Python · MIT · pip · pushed 2026-12-07 · macOS</sub>
  <sub>`pip install contextcore`</sub>
- **[Evolving Profile](https://github.com/ccygod/evolving-profile)** — Local-first memory layer (MIT) shared across Claude Code, Codex and other MCP hosts, with several harness-level design ideas worth borrowing: conditional preferences carry explicit hard_guardrail flags and exceptions rather than flat "user likes X" tags; a bi-temporal entity graph stamps superseded facts obsolete instead of letting them contradict; and agent process memory is evidence-gated — "it'
  <sub>★ 55 · Python · MIT · clone · pushed 2026-12-06 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ccygod/evolving-profile.git`</sub>
- **[QuoteMem](https://github.com/QuoteMem/QuoteMem)** — MIT memory service that runs as one local process shared by agent harnesses (Claude Code, Codex CLI, Cursor, Gemini CLI, OpenCode, Cline, goose, OpenClaw, DSH) through their hooks, plugins and MCP. For harness design it treats the memory write as an audited path: each memory keeps a byte-range quote of its source message, a review step stores each decision with the neighbouring memories it compare
  <sub>★ 31 · Python · MIT · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g quotemem`</sub>
- **[Mnemoverse](https://github.com/mnemoverse/mcp-memory-server)** — MIT-licensed MCP server for agent memory, backed by a hosted engine. For harness design it shows the recall loop closed with an explicit signal: rating a recalled memory as helpful or misleading re-ranks what comes back next. The same memory is shared across Claude Code, Cursor, VS Code and ChatGPT, through a hosted endpoint with OAuth or a local package with a free API key
  <sub>★ 30 · TypeScript · MIT · npx · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @mnemoverse/mcp-memory-server`</sub>
- **[How We Built Agent Builder's Memory System](https://blog.langchain.com/how-we-built-agent-builders-memory-system/)** — LangChain's engineering account of a COALA-based three-tier memory system (procedural/semantic/episodic) backed by PostgreSQL but exposed to agents as a virtual filesystem. Key harness decisions: human-in-the-loop approval gates every memory write (blocking prompt-injection via malformed writes), validation errors are fed back to the LLM for self-correction, and AGENTS.md serves as the agent's pro
  <sub>website</sub>
  <sub>`https://blog.langchain.com/how-we-built-agent-builders-memory-system/`</sub>
- **[Building an Agentic Memory System for GitHub Copilot](https://github.blog/ai-and-ml/github-copilot/building-an-agentic-memory-system-for-github-copilot/)** — GitHub's January 15, 2026 write-up is one of the clearest public discussions of deployed cross-agent memory: repository-scoped memories are shared across coding agent, CLI, and code review, but only after just-in-time verification against the current code state. The core harness lesson is that memory quality is mostly a freshness and invalidation problem — stale, branch-specific memories are often
  <sub>website</sub>
  <sub>`https://github.blog/ai-and-ml/github-copilot/building-an-agentic-memory-system-for-github-copilot/`</sub>
- **[Building Self-Correcting Memory in OpenWiki](https://www.langchain.com/blog/self-correcting-memory-openwiki)** — LangChain's August 2026 design account of memory that can forget: every claim the agent writes is persisted with versioned code evidence, and when that evidence changes the claim is flagged stale — remaining durably uncertain until re-verified rather than silently trusted. The most concrete published mechanism for memory invalidation: staleness becomes a first-class, inspectable harness state inst
  <sub>website</sub>
  <sub>`https://www.langchain.com/blog/self-correcting-memory-openwiki`</sub>
- **[MemArchitect: A Policy-Driven Memory Governance Layer](https://arxiv.org/abs/2603.18330)** — Proposes a governance layer that decouples memory lifecycle management (decay, conflict resolution, privacy enforcement) from model weights, directly addressing the "zombie memory" problem: outdated facts sitting in the context window that only a harness-level eviction policy — not the model — can remove
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2603.18330`</sub>
- **[Codified Context: Infrastructure for AI Agents in a Complex Codebase](https://arxiv.org/abs/2602.20478)** — Production-validated architecture (283 sessions, 108k-line codebase) built on three components: a "hot-memory constitution" encoding conventions and multi-agent coordination protocols, 19 domain-specialist agents, and a "cold-memory knowledge base" of 34 on-demand specification documents. The empirical data distinguishes what must live in always-on context from what should be retrieved on demand —
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2602.20478`</sub>
- **[Facts as First Class Objects: Knowledge Objects for Persistent LLM Memory](https://arxiv.org/abs/2603.17781)** — Identifies three production failure modes of in-context memory at scale: capacity overflow at ~8,000 facts, 60% fact destruction during compaction, and 54% behavioral drift from constraint erosion across cascaded summarizations. Proposes Knowledge Objects (hash-addressed discrete fact tuples) achieving 100% accuracy at 252× lower cost than in-context storage — the quantitative case for moving pers
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2603.17781`</sub>
- **[Recoverability Has a Law: The ERR Measure for Tool-Augmented Agents](https://arxiv.org/abs/2601.22352)** — Formal framework for measuring how well agents recover from tool failures. Defines Expected Recovery Regret (ERR) as a metric for harness design: the cost of recovering from stochastic failures in downstream tasks. Critical for assessing reliability of production harnesses where tool calls occasionally fail but agents must continue functioning
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2601.22352`</sub>
- **[MAGMA: Multi-Graph Agentic Memory Architecture](https://arxiv.org/abs/2601.03236)** — Represents agent memory across four orthogonal semantic, temporal, causal, and entity graphs, enabling policy-guided retrieval over relational views. Outperforms MemGPT on long-horizon reasoning benchmarks by 18.5% accuracy improvement. The multi-graph abstraction lets harness engineers compose different retrieval strategies for different task phases — a concrete architecture for memory that scale
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2601.03236`</sub>
- **[GAAMA: Graph Augmented Associative Memory for Agents](https://arxiv.org/abs/2603.27910)** — Hybrid memory system blending graph traversal with semantic similarity through additive scoring; graph augmentation improves retrieval over embedding-only approaches for long-horizon reasoning. Practical alternative to full multi-graph systems when adding structure to existing vector-based memory is sufficient
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2603.27910`</sub>
- **[Continual learning for AI agents](https://blog.langchain.com/continual-learning-for-ai-agents/)** — LangChain's April 2026 framing of agent learning as three distinct layers: model weights, harness behavior, and contextual memory. Essential for designing memory systems that don't just store facts but actually improve agent performance over time through trace-driven harness and context updates
  <sub>website</sub>
  <sub>`https://blog.langchain.com/continual-learning-for-ai-agents/`</sub>
- **[ClawVM: Harness-Managed Virtual Memory for Stateful Tool-Using LLM Agents](https://arxiv.org/abs/2604.10352)** — Applies virtual-memory semantics to agent context management, treating the context window as working memory with typed pages, minimum-fidelity invariants, and validated writeback at lifecycle boundaries. A concrete reference for making residency and durability auditable harness-level concerns rather than best-effort side effects
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2604.10352`</sub>
- **[MAGE: Memory as Agent-Guided Exploration](https://arxiv.org/abs/2606.06090)** — June 2026 proposal to treat long-horizon memory as execution-state management rather than semantic retrieval: a hierarchical state tree preserves trajectories, enables rollback, and constructs working state from the active root-to-leaf path. Improves task success by 7.8–20.4 percentage points while cutting token consumption 55.1%, making it a concrete reference for memory architectures where execu
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2606.06090`</sub>
- **[AgentRewind: Recoverable Execution for Long-Horizon LLM Agents](https://arxiv.org/abs/2608.14380)** — August 2026 runtime recovery framework that records *aligned* checkpoints of both agent context and controlled environment state, so an agent that drifts into a dead end can backtrack to a candidate point and resume with the failed attempt in context instead of restarting blind. Complements the error-prevention line of work and the ERR recoverability metric with an actual mechanism, and ships Mett
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2608.14380`</sub>
- **[Harness the Memory: A Holistic Evaluation of Memory Substrates in Memory Agents](https://arxiv.org/abs/2608.15008)** — August 2026 controlled study running every common memory substrate (dense/sparse indices, text records, structural and hierarchical stores, refinement-based memory, parametric updates) through one unified harness: 26 metrics, 3 backbone models, 4 benchmark suites. The headline finding — no substrate consistently dominates, and broad retrieval helps long-context factual QA while actively harming se
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2608.15008`</sub>
- **[One Brain, Many Agents](https://mm7382.github.io/pec-ai-agent-training/journal-one-brain-many-agents-deep-dive.html)** — Field report on one Markdown knowledge base shared by several coding agents through a single MCP server, with a review gate so agents can propose but never write memory, explicit validity dates instead of file recency, and evidence labels that force "no record" answers. Includes four months of usage numbers (7,600 queries, 8.8% miss rate, 1,100 review decisions)
  <sub>website</sub>
  <sub>`https://mm7382.github.io/pec-ai-agent-training/journal-one-brain-many-agents-deep-dive.html`</sub>

## Skills &amp; MCP

- **[superpowers](https://github.com/obra/superpowers)** — Agentic skills framework and software-development methodology whose session-start hook loads a meta-skill that makes skill use mandatory and intent-triggered, then chains brainstorming → written plan → subagent-driven TDD execution in isolated git worktrees → review → verification-before-completion. Ships one skill set across 15+ harnesses (Claude Code, Codex, Cursor, Gemini CLI, Copilot CLI, Open
  <sub>★ 334.2k · Shell · MIT · clone · pushed 2026-11-28</sub>
  <sub>`git clone https://github.com/obra/superpowers.git`</sub>
- **[Ponytail](https://github.com/DietrichGebert/ponytail)** — Skill that makes coding agents behave like a "lazy senior dev": prefer built-in solutions, avoid new dependencies, and write the minimum code that works. Benchmarked on real Claude Code sessions with ~54% fewer lines, ~20% lower cost, and preserved safety guards — a rare harness-level incentive that fights over-engineering rather than just adding capability
  <sub>★ 206.3k · JavaScript · MIT · source · pushed 2026-11-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/DietrichGebert/ponytail.git`</sub>
- **[addyosmani/agent-skills](https://github.com/addyosmani/agent-skills)** — Production-grade engineering skills for AI coding agents, packaged as 24 reusable skills covering the full development lifecycle from /spec to /ship. The slash-command interface and context-aware auto-activation make it a concrete reference for turning senior-engineering judgment into agent-executable harness artifacts
  <sub>★ 123.2k · JavaScript · MIT · npx · pushed 2026-12-03 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add addyosmani/agent-skills # install all 26 skills`</sub>
- **[modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)** — Anthropic's official reference MCP server implementations (GitHub, Slack, Postgres, Puppeteer, etc.). The authoritative source for understanding correct MCP server structure before building your own
  <sub>★ 92.6k · TypeScript · npx · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @modelcontextprotocol/server-memory`</sub>
- **[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)** — Official Google MCP server that exposes live Chrome debugging surfaces — network analysis, performance profiling, console messages, memory snapshots, and Lighthouse audits — as structured agent tools. The clearest reference for turning browser inspection into a first-class tool interface rather than relying solely on screenshot-driven automation
  <sub>★ 61.6k · TypeScript · Apache-2.0 · source · pushed 2026-12-03 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ChromeDevTools/chrome-devtools-mcp.git`</sub>
- **[Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills)** — K-Dense's library of 177 research skills (bioinformatics, cheminformatics, clinical, physics, lab automation, and more) packaged to the open Agent Skills and Agent Plugins standards so one collection loads in Claude Code, Codex, Cursor, and Antigravity. The harness lesson is in its maintenance pipeline: CI validates every skill against the spec, runs an LLM security scan on each PR, and pairs ever
  <sub>★ 59.8k · Python · MIT · npx · pushed 2026-12-07 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`npx skills add K-Dense-AI/scientific-agent-skills`</sub>
- **[Antigravity Awesome Skills](https://github.com/sickn33/agentic-awesome-skills)** — Installable library of 1,400+ agentic skills for Claude Code, Cursor, Codex CLI, Gemini CLI, and more. The largest community-driven skill catalog with an npm installer and role-based bundles — a concrete reference for treating skills as versioned harness artifacts rather than ad-hoc prompts
  <sub>★ 51k · Python · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add iart-ai/<pack>`</sub>
- **[wshobson/agents](https://github.com/wshobson/agents)** — Cross-harness plugin marketplace that maintains one source-of-truth plugins/ directory and generates harness-native artifacts for Claude Code, Codex CLI, Cursor, OpenCode, Gemini CLI, and GitHub Copilot. It is the clearest practical example of treating reusable agent capabilities as a portable distribution format rather than ad-hoc prompt files
  <sub>★ 43.3k · Python · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add wshobson/agents --skill python-testing-patterns`</sub>
- **[microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp)** — Browser automation via accessibility tree snapshots rather than screenshots, dramatically reducing token cost. The canonical example of structured tool output design in an MCP server
  <sub>★ 40.6k · TypeScript · Apache-2.0 · npx · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @playwright/mcp@latest --config path/to/config.json`</sub>
- **[Anthropic Cybersecurity Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills)** — Community library (not affiliated with Anthropic) of 818 Agent Skills across 34 security domains, each mapped in frontmatter to MITRE ATT&amp;CK, NIST CSF 2.0, and related frameworks. The harness-relevant part is how it keeps routing reliable at that scale: CI validates every SKILL.md against the Agent Skills spec, keeps a generated index.json in sync, lints descriptions, and detects colliding skills
  <sub>★ 37.3k · Python · Apache-2.0 · npx · pushed 2026-08-31 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx skills add mukul975/Anthropic-Cybersecurity-Skills`</sub>
- **[Composio](https://github.com/ComposioHQ/composio)** — Wraps 250+ SaaS APIs (GitHub, Slack, Linear, Notion, etc.) as agent-ready actions with managed OAuth, so tool integration becomes a one-line import rather than a custom harness component per service. The fastest path from "the agent needs to call an external API" to a production-grade, authenticated tool
  <sub>★ 31.5k · TypeScript · MIT · pip · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install composio composio-openai-agents openai-agents`</sub>
- **[A2A Protocol](https://github.com/a2aproject/A2A)** — Google's open Agent-to-Agent protocol: JSON-RPC over HTTP(S)/SSE with Agent Card service discovery and a task/message/artifact communication model. The emerging standard for cross-framework agent interoperability in multi-agent harnesses
  <sub>★ 26.9k · Shell · Apache-2.0 · pip · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install a2a-sdk`</sub>
- **[AG-UI](https://github.com/ag-ui-protocol/ag-ui)** — Lightweight event-driven protocol standardizing how AI agents connect to frontend applications: streaming state updates, tool call rendering, and HITL interrupts over a shared event bus. Fills the layer between MCP (tool access) and A2A (agent-to-agent) — it's the missing protocol for real-time agent-to-UI communication that neither MCP nor A2A was designed to address
  <sub>★ 22.7k · TypeScript · MIT · npx · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx create-ag-ui-app@latest`</sub>
- **[SkillOpt](https://github.com/microsoft/SkillOpt)** — Microsoft's skill optimizer that trains reusable natural-language skills for frozen LLM agents through trajectory-driven edits and validation-gated updates, producing deployable best_skill.md artifacts. The key harness insight is that skills should be treated as optimizable parameters that improve with execution feedback, not static prompt fragments written once and forgotten
  <sub>★ 19.7k · Python · MIT · pip · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install skillopt`</sub>
- **[MCP Inspector](https://github.com/modelcontextprotocol/inspector)** — Interactive debugging UI for MCP servers: inspect tool definitions, send test calls, and validate responses without wiring up a full agent. The essential development tool for anyone building or integrating MCP servers into a harness
  <sub>★ 11.4k · TypeScript · npx · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @modelcontextprotocol/inspector # web UI (default)`</sub>
- **[mcp-agent](https://github.com/lastmile-ai/mcp-agent)** — Production-grade framework for building agents with MCP: composable workflows, built-in observability, and provider-agnostic model routing. The clearest reference for turning MCP servers from isolated utilities into a coherent agent harness
  <sub>★ 8.6k · Python · Apache-2.0 · uv · pushed 2026-01-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx mcp-agent init --template basic # Scaffold a new project`</sub>
- **[Firecrawl](https://github.com/firecrawl/firecrawl-mcp-server)** — MCP server for web search, scraping, and browser interaction that returns pages as Markdown or as JSON matching a schema the agent supplies, instead of raw HTML. Requesting only the fields a task needs through that schema is a practical way to keep web content from flooding the context window
  <sub>★ 8k · JavaScript · MIT · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g firecrawl-mcp`</sub>
- **[agentgateway](https://github.com/agentgateway/agentgateway)** — Open-source agentic proxy that unifies LLM gateway, MCP gateway, and A2A gateway into a single control plane for managing multi-agent, multi-tool connectivity at scale. Provides drop-in security, observability, and governance for agent-to-LLM, agent-to-tool, and agent-to-agent communication — the missing infrastructure layer between agents and the services they touch
  <sub>★ 6.7k · Rust · Apache-2.0 · source · pushed 2026-12-07 · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/agentgateway/agentgateway.git`</sub>
- **[oomol-lab/open-connector](https://github.com/oomol-lab/open-connector)** — Open-source auth gateway connecting 1000+ SaaS providers to AI agents through SDK, CLI, MCP, HTTP, and OpenAPI. Treats external-tool onboarding as a unified, self-hosted harness layer: one credential and access model covers direct SDK calls, MCP servers, and OpenAPI discovery, so teams don't rebuild auth per integration
  <sub>★ 6.4k · TypeScript · source · pushed 2026-12-07 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/oomol-lab/open-connector.git`</sub>
- **[agent-device](https://github.com/callstack/agent-device)** — MCP-native control layer for iOS and Android devices: snapshots, semantic targeting, typed client access, diagnostics, and replayable workflows. Fills a critical gap in the mobile-agent harness stack — most tool design assumes desktop or browser surfaces, but real-world agents increasingly need to interact with native mobile apps
  <sub>★ 5.7k · TypeScript · MIT · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g agent-device@latest`</sub>
- **[Agent Client Protocol (ACP)](https://github.com/agentclientprotocol/agent-client-protocol)** — Zed and JetBrains' open standard (Apache-2.0) applying the LSP model to coding agents: JSON-RPC 2.0 over stdio, where the editor launches the agent as a subprocess and drives sessions, streaming updates, file diffs, and permission requests through one interface. With 60+ registered agents and 12+ editor clients by late 2026, it solves the N×M editor-agent integration problem — and, like Codex's ap
  <sub>★ 4.8k · Rust · Apache-2.0 · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/agentclientprotocol/agent-client-protocol.git`</sub>
- **[agy-fast](https://github.com/INK-Q/agy-fast)** — Zero-dependency local MCP plugin and harness latency optimizer for Google Antigravity (CLI, Desktop 2.0, IDE), grounded in an empirical trace analysis of 55 real coding sessions (8,446 LLM turns). Consolidates concurrent search (batch_search), 15-language symbol outlining with fair water-filling character budgets (read_slices / quick_outline), atomic multi-file edits with inline verify (apply_edit
  <sub>★ 4.5k · TypeScript · MIT · psh · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/INK-Q/agy-fast/main/install.ps1 | iex`</sub>
- **[Agent Toolkit for AWS](https://github.com/aws/agent-toolkit-for-aws)** — Official AWS-supported MCP servers, skills, and plugins that let AI agents provision, query, and manage AWS resources through a standardized protocol interface. Worth including as the reference for how a major cloud provider productizes infrastructure access into agent-ready harness primitives rather than leaving teams to hand-roll IAM-scoped tool definitions
  <sub>★ 3.8k · Python · Apache-2.0 · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add aws/agent-toolkit-for-aws/skills`</sub>
- **[Comet](https://github.com/rpamis/comet)** — Resumable long-running task workflow and Skill platform for coding that turns skill creation, evaluation, and release into a single lifecycle with Rubric, Pass@k, and Pass^k scoring. The Native/Classic dual-workflow model is a concrete reference for matching harness constraint strength to model capability rather than using one loop for every task
  <sub>★ 3.3k · JavaScript · MIT · npm · pushed 2026-12-07 · Win · WSL2 · macOS · Linux</sub>
  <sub>`npm install -g @rpamis/comet`</sub>
- **[Microsoft Skills Framework](https://github.com/microsoft/skills)** — Standardized framework for defining, versioning, and distributing agent skills. Enables skill reuse across Claude Code, Copilot, VS Code, Gemini, and other platforms — a harness-level abstraction that makes skills first-class deployment artifacts rather than ad-hoc tool definitions
  <sub>★ 3.3k · TypeScript · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add microsoft/skills`</sub>
- **[Qwen-MM-Plugins](https://github.com/QwenLM/Qwen-MM-Plugins)** — Qwen's official multimodal plugin suite packages vision, video, document, 3D, and CAD capabilities as portable skills and MCP servers across Claude Code, Codex, OpenCode, and other harnesses. It shows how to make a text-first coding harness multimodal-native without rebuilding the agent loop
  <sub>★ 3.2k · Python · Apache-2.0 · script · pushed 2026-11-10 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/QwenLM/Qwen-MM-Plugins/main/install.sh | bash`</sub>
- **[agentic-stack](https://github.com/codejunkie99/agentic-stack)** — Portable .agent/ folder that externalizes memory, skills, and protocols from any specific coding agent into a cross-tool harness layer. Adapters translate the same configuration into Claude Code's CLAUDE.md, Cursor's rules, OpenCode's AGENTS.md, and more — the first practical answer to harness vendor lock-in at the configuration level
  <sub>★ 2.3k · Python · Apache-2.0 · brew · pushed 2026-10-12 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`brew tap codejunkie99/agentic-stack https://github.com/codejunkie99/agentic-stack`</sub>
- **[mgechev/skillgrade](https://github.com/mgechev/skillgrade)** — CLI that turns agent skill verification into repeatable unit tests: it generates task and grader pairs from a SKILL.md, runs multi-trial evals against Claude, Codex, Gemini, or OpenCode, and reports pass rates with a CI-ready threshold. Fills the gap between shipping a skill and knowing an agent actually discovers and invokes it correctly
  <sub>★ 739 · TypeScript · MIT · npm · pushed 2026-10-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g skillgrade`</sub>
- **[SkillNet &amp; SkillsBench: Infrastructure for AI Agent Skills at Scale](https://github.com/skillmatic-ai/awesome-agent-skills)** — Comprehensive framework for creating, evaluating, and sharing agent skills with 86-task benchmark across 11 domains. Demonstrates the harness problem of skill fragmentation and provides infrastructure for standardized skill evaluation across frameworks
  <sub>★ 703 · CC0-1.0 · source · pushed 2026-05-14</sub>
  <sub>`git clone https://github.com/skillmatic-ai/awesome-agent-skills.git`</sub>
- **[Agent Skills Hub (agentskillshub.top)](https://github.com/zhuyansen/agent-skills-hub)** — Open-source pre-install trust layer and directory indexing 276,000+ AI agent skills and MCP servers from GitHub (8-hour sync), with 138,000+ security-graded (SAFE / CAUTION / UNSAFE / REJECT) against 44 published static rules plus an offline-capable MCP server (npx -y @agentskillshub/mcp) and open CC-BY-4.0 audit dataset (Zenodo DOI: 10.5281/zenodo.21292799). Useful as a pre-install gate before tr
  <sub>★ 530 · HTML · MIT · source · pushed 2026-12-07</sub>
  <sub>`git clone https://github.com/zhuyansen/agent-skills-hub.git`</sub>
- **[Argo](https://github.com/taxueseek/argo)** — Multi-engine metasearch, web/PDF fetching, and evidence verification MCP server and CLI across 300+ sources and 18 languages, with zero-key fallback to free/local engines. Built for agent harnesses to curb context bloat and hallucination: compact --yaml / --agent outputs cut web payload tokens by ~40–47% with lossless citations, while --verify and argo research fetch full primary sources and attac
  <sub>★ 291 · Python · Apache-2.0 · npx · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx skills add taxueseek/argo`</sub>
- **[vurb.ts](https://github.com/vinkius-labs/mcpfusion)** — TypeScript framework for building production MCP servers with a "Presenter" perception layer that strips undeclared fields, redacts PII, and gates tool visibility by workflow state. Fills a critical gap in the MCP ecosystem: most tooling focuses on consuming servers, while vurb.ts addresses the harness engineering of authoring servers that are safe, governable, and context-aware by default
  <sub>★ 255 · TypeScript · Apache-2.0 · source · pushed 2026-11-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/vinkius-labs/vurb.ts.git`</sub>
- **[Agent-Loop-Skills](https://github.com/gaasher/Agent-Loop-Skills)** — Turns the agent loop itself into portable Agent Skills: 25 verification-gated iteration loops (autoresearch, scientific writing, data analysis, code optimization, red-teaming) that bind to a task at invocation time and iterate propose → run → score → keep/revert until results improve. The clearest example of the "loop is the skill" pattern — externalizing iteration control as a cross-harness artif
  <sub>★ 188 · Python · MIT · npx · pushed 2026-06-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add gaasher/agent-loop-skills # auto-detects host, installs to the right dir`</sub>
- **[Oh My Android](https://github.com/ateymoori/oh-my-android)** — Native macOS control panel for the Android Emulator (dark mode, font scale, locale, TalkBack, network throttling, GPS mock, Layout Inspector in dp) with a built-in stdio MCP server (18 tools) that lets Claude Code, Codex, Cursor, and VS Code see and drive the emulator. Gives mobile coding agents a structured way to observe and verify the app they just built instead of guessing from raw adb output
  <sub>★ 169 · Swift · MIT · brew · pushed 2026-12-07 · macOS</sub>
  <sub>`brew install --cask ateymoori/tap/oh-my-android`</sub>
- **[Model Context Protocol](https://modelcontextprotocol.io/introduction)** — Anthropic's open protocol for connecting agents to external tools, data sources, and services in a standardized way
  <sub>website</sub>
  <sub>`https://modelcontextprotocol.io/introduction`</sub>
- **[Announcing the Agentic Resource Discovery specification](https://developers.googleblog.com/announcing-the-agentic-resource-discovery-specification/)** — Google's June 2026 open specification for publishing, discovering, and verifying AI capabilities across the web via domain-owned catalogs and searchable registries. Adds the missing discovery layer that lets agents find MCP servers, A2A agents, and OpenAPI tools at runtime rather than relying on hardcoded integrations, with trust manifests and namespaced URNs for governance
  <sub>website</sub>
  <sub>`https://developers.googleblog.com/announcing-the-agentic-resource-discovery-specification/`</sub>
- **[Shell + Skills + Compaction: Tips for Long-Running Agents](https://developers.openai.com/blog/skills-shell-tips)** — OpenAI's engineering guide to three production harness primitives: versioned Skill bundles (SKILL.md manifest; routing accuracy improved 73%→85% by adding negative examples), a managed shell container for durable tool execution, and server-side compaction via explicit /responses/compact endpoint. The most concrete first-party documentation of skills-based routing and compaction published in 2026
  <sub>website</sub>
  <sub>`https://developers.openai.com/blog/skills-shell-tips`</sub>
- **[MCP Streamable HTTP Transport](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports)** — The transport that replaced HTTP+SSE in the 2025-11-25 spec, enabling MCP servers to run as remote services rather than local processes. Servers handle multiple client connections using HTTP POST (for client→server messages) and optional GET (for server→client SSE streams). The key harness architecture decision: Streamable HTTP unlocks remote MCP deployment but introduces session management comple
  <sub>website</sub>
  <sub>`https://modelcontextprotocol.io/specification/2025-11-25/basic/transports`</sub>
- **[The 2026 MCP Roadmap](https://blog.modelcontextprotocol.io/posts/2026-mcp-roadmap/)** — The MCP team's roadmap for the next spec cycle: horizontal-scaling transport without stateful session constraints, .well-known discovery for capability advertisement without live connections, Tasks primitive with retry/expiry semantics, and enterprise extensions (audit trails, SSO, gateway behavior). Essential reading before investing heavily in MCP server infrastructure — the transport and discov
  <sub>website</sub>
  <sub>`https://blog.modelcontextprotocol.io/posts/2026-mcp-roadmap/`</sub>
- **[The 2026-07-28 MCP Specification Release Candidate](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)** — The largest revision of MCP since launch: a stateless protocol core drops the initialize handshake and Mcp-Session-Id, the new ext-* extension framework formalizes Tasks and MCP Apps, and a twelve-month deprecation policy gives harness builders a stable target. Essential reading before designing remote MCP server infrastructure that must survive load balancers and horizontal scaling
  <sub>website</sub>
  <sub>`https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/`</sub>
- **[Developer's Guide to AI Agent Protocols](https://developers.googleblog.com/en/developers-guide-to-ai-agent-protocols/)** — Google's survey of six standardized agent interoperability protocols, each solving a distinct harness integration problem: MCP (tool/data connectivity), A2A (inter-agent routing via Agent Card discovery at well-known URLs), UCP (commerce workflows), AP2 (payment authorization with spend limits), A2UI (agent-driven dynamic UIs), AG-UI (streaming event format). The most practical map of which protoc
  <sub>website</sub>
  <sub>`https://developers.googleblog.com/en/developers-guide-to-ai-agent-protocols/`</sub>
- **[Code Execution with MCP: Building More Efficient Agents](https://www.anthropic.com/engineering/code-execution-with-mcp)** — Anthropic's engineering account of reducing tool-call token overhead by having agents write code to interact with MCP servers rather than calling tools directly: up to 98.7% token reduction in experiments. Broadly applicable to any harness where tool schema overhead and intermediate results are consuming context — the pattern is to wrap multi-step tool interaction in a code execution primitive rat
  <sub>website</sub>
  <sub>`https://www.anthropic.com/engineering/code-execution-with-mcp`</sub>
- **[AWS Bedrock AgentCore with WebRTC Support](https://aws.amazon.com/about-aws/whats-new/2026/03/amazon-bedrock-webrtc/)** — Adds peer-to-peer, UDP-based WebRTC bidirectional streaming to Bedrock Agents for real-time voice interactions. Complements existing WebSocket support with lower latency and better resilience for poor network conditions. Essential harness-level transport choice for agents targeting sub-800ms Total Turn-Around Time voice interactions
  <sub>website</sub>
  <sub>`https://aws.amazon.com/about-aws/whats-new/2026/03/amazon-bedrock-webrtc/`</sub>
- **[Hermes Agent: Unified Streaming for Real-Time Agent Workflows](https://juliangoldie.com/hermes-agent-unified-streaming/)** — Token-by-token streaming delivery system enabling real-time agent responses; sub-second decision loops on streaming events vs. batch-refreshed data. Critical infrastructure for harnesses where latency (not just throughput) is the constraint — agents must react to events as they arrive, not wait for batch completions
  <sub>website</sub>
  <sub>`https://juliangoldie.com/hermes-agent-unified-streaming/`</sub>
- **[Google Developers: Closing the Knowledge Gap with Agent Skills](https://developers.googleblog.com/closing-the-knowledge-gap-with-agent-skills/)** — Google ADK expansion with evaluation harness (117 prompts) for assessing skill performance across agentic coding, chatbots, document processing. Provides reference patterns and benchmark datasets for skill evaluation, complementing the Microsoft Skills Framework with Google's evaluation methodology
  <sub>website</sub>
  <sub>`https://developers.googleblog.com/closing-the-knowledge-gap-with-agent-skills/`</sub>
- **[What's New with GitHub Copilot Coding Agent](https://github.blog/ai-and-ml/github-copilot/whats-new-with-github-copilot-coding-agent/)** — GitHub's February 26, 2026 update is worth including for one specific reason: it makes .github/agents/ custom agent files, self-review, built-in security scanning, and CLI handoff concrete as harness primitives rather than abstract ideas. Useful as a current reference for how repository-scoped agent definitions and security checks are being productized in a real coding-agent control plane
  <sub>website</sub>
  <sub>`https://github.blog/ai-and-ml/github-copilot/whats-new-with-github-copilot-coding-agent/`</sub>
- **[Announcing Official MCP Support for Google Services](https://cloud.google.com/blog/products/ai-machine-learning/announcing-official-mcp-support-for-google-services)** — Google's 2026 rollout of managed MCP endpoints is a useful counterpoint to self-hosted MCP servers: discovery, IAM, audit logging, and Model Armor are provided as platform primitives instead of being rebuilt per server. Worth including because it shows what "enterprise MCP" looks like when the transport, auth, and governance layers are treated as product surface rather than glue code
  <sub>website</sub>
  <sub>`https://cloud.google.com/blog/products/ai-machine-learning/announcing-official-mcp-support-for-google-services`</sub>
- **[Dataverse Skills: Your Coding Agent Now Speaks Dataverse](https://devblogs.microsoft.com/powerplatform/dataverse-skills-your-coding-agent-now-speaks-dataverse)** — Microsoft's April 1, 2026 release is a strong concrete example of domain-specific skills done properly: the agent learns when to use MCP, when to drop to a Python SDK, and when to call a raw API, while the user stays in natural language. Worth adding because it shows that "skills" are not just prompt snippets, but curated execution strategies that hide a multi-tool integration stack behind intent
  <sub>website</sub>
  <sub>`https://devblogs.microsoft.com/powerplatform/dataverse-skills-your-coding-agent-now-speaks-dataverse`</sub>
- **[You can't whisper at an AI agent](https://stripe.dev/blog/ai-steering-experiments)** — Stripe's May 2026 study of how agents actually consume SDK and CLI guidance: passive documentation is ignored, while hard steering signals placed in the loaded context — skill files, error messages, CLI prompts — reliably change behavior. The "if your guidance wasn't in the loaded context, it didn't happen" principle is a practical design rule for any skill, tool, or SDK that agents are expected t
  <sub>website</sub>
  <sub>`https://stripe.dev/blog/ai-steering-experiments`</sub>
- **[AIP: A Graph Representation for Learning and Governing Agent Skills](https://arxiv.org/abs/2606.04781)** — June 2026 proposal to replace free-form skill prose with directed execution graphs: discrete steps as nodes backed by deterministic scripts or natural-language descriptions, connected by explicit typed input/output edges and governed by a schema-validated YAML spec. Compiling skills to AIP improved Claude Sonnet's pass rate from 53% to 67% while making skills queryable, auditable, and repairable a
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2606.04781`</sub>
- **[Mods overview — Claude Code Docs](https://code.claude.com/docs/en/plugins/mods/overview)** — Anthropic's October 2026 extension primitive that moves harness customization from outside the loop to inside it: a mod is a TypeScript function that hooks Claude Code events (tool calls, prompts, turns, UI draws) and can observe, rewrite, block, or answer them — something settings hooks, skills, and MCP servers structurally cannot do. Side effects are funneled through a declared $ API so claude p
  <sub>website</sub>
  <sub>`https://code.claude.com/docs/en/plugins/mods/overview`</sub>
- **[Claude Design Skills Tested](https://agentcraft.dev/en/blog/claude-design-skills-tested/)** — AgentCraft's same-brief test of the 8 most installed Claude design skills plus a no-skill control (Claude Haiku, a landing page and a portfolio, 18 runs, about $0.90, file tools only). Only Anthropic's frontend-design and taste-skill moved the page away from the default on both briefs, while three skills with hundreds of thousands of installs changed little. A worked example of checking a skill ag
  <sub>website</sub>
  <sub>`https://agentcraft.dev/en/blog/claude-design-skills-tested/`</sub>
- **[MCP servers over stdio: startup time, call latency and failures](https://theagenticweekly.com/research/mcp-servers-latency-and-failures)** — Agentic Weekly timed 15 MCP server setups over stdio with the official Python SDK (cold start, tools/list, median and p95 call latency) and logged what broke, such as the Fetch server refusing localhost by default and 2.x reference servers needing Node 24. Useful for sizing per-call protocol overhead in a harness
  <sub>website</sub>
  <sub>`https://theagenticweekly.com/research/mcp-servers-latency-and-failures`</sub>

## Tool Design

- **[CLI-Anything](https://github.com/HKUDS/CLI-Anything)** — Generates agent-native CLI harnesses for any software, giving agents structured JSON access to applications that were never designed for automation. The CLI-Hub registry and auto-generated SKILL.md files turn tool expansion into a package-manager experience — solving the "long tail" of agent tool coverage without a custom wrapper per program
  <sub>★ 71.6k · Python · Apache-2.0 · npx · pushed 2026-11-20 · Win · WSL2 · macOS · Linux</sub>
  <sub>`npx skills add HKUDS/CLI-Anything --skill cli-hub-meta-skill -g -y`</sub>
- **[outlines](https://github.com/dottxt-ai/outlines)** — Constrains token sampling via regex/CFG/JSON Schema at the decoding layer, guaranteeing structured output without model fine-tuning. The right solution when you need OpenAI Structured Outputs-equivalent reliability from a locally deployed or open-weight model
  <sub>★ 16k · Python · Apache-2.0 · pip · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install outlines`</sub>
- **[zerolang](https://github.com/vercel-labs/zerolang)** — Experimental graph-first programming language where agents inspect and edit code through a compiler-derived ProgramGraph (node IDs, graph hashes, types, effects, ownership) instead of fragile text patches. Collapses the typical agent loop of edit-format-reparse-check-fix into a single compiler-validated semantic operation — a reference design for making code manipulation a structured tool interfac
  <sub>★ 5.5k · C · Apache-2.0 · npx · pushed 2026-09-16 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx skills add vercel-labs/zerolang`</sub>
- **[CLI Printing Press](https://github.com/mvanhorn/cli-printing-press)** — Generates agent-first Go CLIs, plus a matching skill and MCP server, for any API from its docs, OpenAPI spec, or a website's captured traffic. A worked set of CLI design rules for agents: --json on every command, a local SQLite mirror so reads and offline search skip the network, and compound commands that answer a multi-call question in one invocation
  <sub>★ 5.1k · Go · MIT · npx · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y skills@latest add mvanhorn/cli-printing-press/skills --skill '*' -g -a claude-code -y`</sub>
- **[tui-use](https://github.com/onesuper/tui-use)** — Expands the agent tool surface beyond non-interactive commands: programmable TUI interaction for REPLs, debuggers, and ncurses apps that standard bash can't reach. A concrete harness primitive for any agent that needs to operate interactive CLI tools without building a custom wrapper per program
  <sub>★ 270 · TypeScript · MIT · npm · pushed 2026-04-11 · WSL2 · macOS? · Linux</sub>
  <sub>`npm install -g tui-use`</sub>
- **[A failed network check is a finding, not a tool crash](https://gist.github.com/seifip/fa05e77888fc8ec0e99463084f056ae6#file-readme-md)** — A worked Python adapter separates a diagnostic finding from an execution error when a CLI returns valid JSON with exit code 1. It shows how to bind target configuration outside model arguments, preserve skipped checks, and minimize returned fields, with local test results and explicit limits
  <sub>website</sub>
  <sub>`https://gist.github.com/seifip/fa05e77888fc8ec0e99463084f056ae6#file-readme-md`</sub>
- **[Tool Use — Claude API Docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)** — Authoritative reference for client vs. server tool execution models, strict schema enforcement, and tool_result error signaling. The distinction between client-side and server-side tool execution is a foundational harness architecture decision
  <sub>website</sub>
  <sub>`https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview`</sub>
- **[Function Calling — OpenAI Docs](https://platform.openai.com/docs/guides/function-calling)** — Defines the de facto industry-standard JSON Schema conventions for tool definitions and parallel function calling. Essential reading before designing a tool interface that needs to work across multiple models
  <sub>website</sub>
  <sub>`https://platform.openai.com/docs/guides/function-calling`</sub>
- **[Tool Annotations as Risk Vocabulary](https://blog.modelcontextprotocol.io/posts/2026-03-16-tool-annotations/)** — The MCP team's definitive post on the four tool annotation hints (readOnlyHint, destructiveHint, idempotentHint, openWorldHint) as inputs to harness permission decisions, not enforced contracts. The "lethal trifecta" — private data access + untrusted content exposure + external communication — is the most actionable framing for why single-tool safety analysis misses the risk that emerges from tool
  <sub>website</sub>
  <sub>`https://blog.modelcontextprotocol.io/posts/2026-03-16-tool-annotations/`</sub>
- **[instructor](https://python.useinstructor.com/)** — Maps Pydantic models directly to structured LLM extraction with built-in retry and validation-error feedback loops. Turns tool call output parsing from ad-hoc JSON handling into type-safe data models, eliminating an entire class of harness parsing bugs
  <sub>website</sub>
  <sub>`https://python.useinstructor.com/`</sub>
- **[SkillTester: Benchmarking Utility and Security of Agent Skills](https://arxiv.org/abs/2603.28815)** — Framework for evaluating agent skills on three dimensions (capability, robustness, security) before deployment. Directly addresses the harness problem of skill sprawl: as agents gain access to more tools, the combinatorial explosion of failure modes becomes unmanageable without systematic verification. The 86-task benchmark across 11 domains provides reference metrics for skill quality
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2603.28815`</sub>
- **[AutoHarness: Improving LLM Agents by Automatically Synthesizing a Code Harness](https://arxiv.org/abs/2603.03329)** — Google DeepMind technique that uses code synthesis to auto-generate runtime constraint harnesses from tool schemas and task specifications. Gemini-2.5-Flash + AutoHarness outperforms Gemini-2.5-Pro and GPT-5.2-High on TextArena games by eliminating illegal moves through learned harness policies. Shifts constraint enforcement from static (schema validation) to dynamic (synthesized code guards) — a
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2603.03329`</sub>
- **[Scaling Parallel Tool Calling for Efficient Deep Research](https://arxiv.org/abs/2602.07359)** — February 2026 analysis of how parallel tool calling reduces latency in multi-step agent workflows. Demonstrates that concurrent tool execution (rather than sequential observe→act loops) is the key efficiency lever for deep-research harnesses where each step may invoke search, browse, and compute tools simultaneously. Essential for designing low-latency agent loops without sacrificing reasoning dep
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2602.07359`</sub>
- **[EigentSearch-Q+](https://arxiv.org/abs/2604.07927)** — April 2026 framework for deep-research agents using dedicated reasoning tools (plan_next_searches, select_query_and_search, extract_relevant_details, analyze_search_progress) that externalize intermediate decisions as typed tool arguments. Inspired by Anthropic's think-tool paradigm, Q+ makes cognitive scaffolding explicit and auditable — bridging classic information-retrieval strategies with stru
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2604.07927`</sub>
- **[TopoCurate: Modeling Interaction Topology for Tool-Use Agent Training](https://arxiv.org/abs/2603.01714)** — March 2026 framework that models interaction topology — the structural patterns of how agents invoke, chain, and conditionally branch between tools — as a first-class training signal. Rather than treating tool use as isolated function calls, TopoCurate learns topological priors from expert trajectories, improving generalization to novel tool combinations and multi-step orchestration patterns. Dire
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2603.01714`</sub>
- **[Design Patterns for Deploying AI Agents with Model Context Protocol](https://arxiv.org/abs/2603.13417)** — March 2026 field report from an enterprise MCP deployment identifying three protocol-level gaps that break production: missing identity propagation (who is the request for?), absent adaptive tool budgeting, and unstructured error semantics. The concrete mitigation patterns — JWT-enriched tool calls, per-tool timeout contracts, and standardized error-action mappings — are essential before betting o
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2603.13417`</sub>

## Security, Sandbox &amp; Permissions

- **[Daytona](https://github.com/daytonaio/daytona)** — OCI-container sandboxes with sub-90ms startup, built-in Git operations, LSP support, and indefinite state persistence. Complements E2B for harnesses that need long-lived working directories across multiple agent sessions rather than ephemeral code execution
  <sub>★ 71.2k · pip · pushed 2026-07-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install daytona`</sub>
- **[NVIDIA OpenShell](https://github.com/ai-openshell/openshell)** — Open-source policy-driven sandbox runtime for autonomous AI agents, announced at GTC 2026. Enforces security constraints at the kernel level via Landlock LSM (filesystem), seccomp BPF (syscalls), and an OPA/Rego-evaluated HTTP CONNECT proxy (network) — constraints are enforced on the environment itself, so even a compromised agent cannot override them. Supports Claude Code, Codex, Cursor, and Open
  <sub>★ 22.3k · Rust · Apache-2.0 · npx · pushed 2026-12-07 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`npx skills add ai-openshell/openshell`</sub>
- **[Alibaba OpenSandbox](https://github.com/opensandbox-group/OpenSandbox)** — General-purpose sandbox platform for AI agents (8.7K+ stars, March 2026) with multi-language SDKs (Python, Java, TypeScript, Go, C#), unified APIs across Docker/Kubernetes runtimes, and support for secure container runtimes (gVisor, Kata Containers, Firecracker). Covers coding agents, GUI agents, agent evaluation, and RL training in a single abstraction layer — the most runtime-flexible sandbox op
  <sub>★ 18.2k · Go · Apache-2.0 · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx opensandbox-server init-config ~/.sandbox.toml --example docker`</sub>
- **[CubeSandbox](https://github.com/TencentCloud/CubeSandbox)** — Tencent Cloud's production-validated microVM sandbox for AI agents: sub-60ms cold start via snapshot cloning, &lt;5MB per-instance overhead, and true kernel-level isolation with eBPF-enforced network policies. E2B-compatible drop-in replacement that demonstrates how hyperscale cloud infrastructure can be repurposed for high-density agent execution
  <sub>★ 13.6k · Go · source · pushed 2026-12-07 · WSL2? · Linux</sub>
  <sub>`git clone https://github.com/TencentCloud/CubeSandbox.git`</sub>
- **[IronClaw](https://github.com/nearai/ironclaw)** — NEAR AI's open-source agent OS that treats agent execution as a privacy-first harness problem: untrusted tools run in WASM sandboxes with capability-based permissions, credentials are injected at the host boundary with leak detection, and prompt-injection filtering plus endpoint allowlisting constrain agent behavior. The combination of local encrypted storage, hybrid-search memory, MCP server supp
  <sub>★ 12.7k · Rust · Apache-2.0 · psh · pushed 2026-11-09 · Win · WSL2 · macOS · Linux</sub>
  <sub>`irm "https://github.com/nearai/ironclaw/releases/download/$IronClawReleaseTag/ironclaw-installer.ps1" | iex`</sub>
- **[cloudflare/computer](https://github.com/cloudflare/computer)** — Cloudflare's preview open-source agent runtime: a Durable Object hosts authoritative workspace state in SQLite, while pluggable backends (container FUSE mount, isolate shell, isolate JavaScript) execute code against that single source of truth. The key harness idea is that durable state and sandboxed execution can share one primitive instead of requiring separate storage, sync, and isolation layer
  <sub>★ 10k · TypeScript · MIT · source · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/cloudflare/computer.git`</sub>
- **[Microsandbox](https://github.com/superradcompany/microsandbox)** — Rust/Apache-2.0 local-first microVM runtime for untrusted agent workloads: &lt;100ms boots, OCI-image compatible, fork-and-snapshot of live sandboxes, and an embeddable library API that spawns VMs in-process with no daemon. The distinguishing designs are secret handling — keys never enter the VM, so code running inside cannot read them directly — and an official MCP server plus Agent Skills that let
  <sub>★ 9.3k · Rust · Apache-2.0 · source · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/superradcompany/microsandbox.git`</sub>
- **[deepsec](https://github.com/vercel-labs/deepsec)** — Vercel Labs' security harness that treats vulnerability scanning as an agentic workflow: idempotent commands for interrupt-resume across distributed workers, SKILL.md context injection, and explicit cost transparency that forces rigorous context design. The clearest reference for building high-stakes, long-running agent harnesses where failure recovery directly determines ROI
  <sub>★ 8.7k · TypeScript · Apache-2.0 · npx · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx deepsec init`</sub>
- **[NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails)** — NVIDIA's programmable guardrails toolkit: define input, dialog, retrieval, execution, and output rails that intercept the agent loop at five distinct layers using the Colang DSL. The execution rail layer specifically governs what tools the LLM can invoke and what their inputs/outputs may contain — the reference for behavioral-level enforcement when static allow/deny lists are insufficient
  <sub>★ 7.7k · Python · pip · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install nemoguardrails`</sub>
- **[T3MP3ST](https://github.com/elder-plinius/T3MP3ST)** — Multi-agent offensive-security meta-harness (July 2026) that turns the coding agent you already run — Claude Code, Codex, OpenCode, or a fully offline Ollama/vLLM model — into an autonomous kill-chain hunter (recon → exploit → report) across web apps, CTFs, smart contracts, and source code. The key harness insight is keyless composition: your existing agent is the brain, and the harness bolts coor
  <sub>★ 7.2k · TypeScript · AGPL-3.0 · source · pushed 2026-09-08 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/elder-plinius/T3MP3ST.git`</sub>
- **[Microsoft Agent Governance Toolkit](https://github.com/microsoft/agent-governance-toolkit)** — Seven-package, multi-language (Python, Rust, TypeScript, Go, .NET) runtime security toolkit that addresses all 10 OWASP Agentic AI risks with deterministic, sub-millisecond policy enforcement. Includes Agent OS (policy engine intercepting every action), Agent Mesh (secure agent-to-agent communication), and Agent Runtime (dynamic execution rings). Hooks into LangChain callbacks, CrewAI task decorat
  <sub>★ 6.6k · Python · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @microsoft/agent-governance-copilot-cli install`</sub>
- **[forkd](https://github.com/deeplethe/sandstorm)** — MicroVM sandbox runtime that replaces cold-boot isolation with fork-from-warm: children share a paused parent's memory copy-on-write, so 100 agent tool-execution sandboxes spawn in ~100 ms rather than seconds. The live-BRANCH primitive (~56 ms pause) lets an agent fork its own in-flight state for speculative exploration or checkpointing — a fundamental leap for harnesses where per-action isolation
  <sub>★ 6.1k · Rust · Apache-2.0 · clone · pushed 2026-12-03 · WSL2? · Linux</sub>
  <sub>`git clone https://github.com/deeplethe/sandstorm.git`</sub>
- **[Coral](https://github.com/withcoral/coral)** — Open-source, self-hosted execution layer for agents (Apache-2.0 core, Rust) that does more than an MCP gateway: it holds credentials outside the agent and checks every call against Allow, Ask or Block rules, and it lets agents write TypeScript programs in a V8 sandbox and save the ones that work as custom tools. Worth studying because a custom tool can hold a rule that per-tool permissions cannot,
  <sub>★ 5k · Rust · Apache-2.0 · source · pushed 2026-12-07 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/withcoral/coral.git`</sub>
- **[Kubernetes Agent Sandbox](https://github.com/kubernetes-sigs/agent-sandbox)** — K8s-native Sandbox CRD (under SIG Apps) providing declarative, standardized APIs for managing isolated, stateful, singleton workloads for AI agent runtimes. Supports gVisor and Kata Containers for kernel-level isolation; v0.2.1 introduced "Secure by Default" networking architecture enforcing strict isolation with a shared policy model. The right choice when agents must run inside existing Kubernet
  <sub>★ 4.8k · Go · Apache-2.0 · pip · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install k8s-agent-sandbox`</sub>
- **[Visa Vulnerability Agentic Harness](https://github.com/visa/visa-vulnerability-agentic-harness)** — Visa's June 2026 open-source harness for autonomous vulnerability discovery, remediation, and validation, built on learnings from Anthropic's Project Glasswing. The four-phase, eleven-stage pipeline is a concrete reference for security-agent harness design: threat modeling before analysis focuses the attack surface, multi-agent deterministic voting suppresses false positives, and adversarial valid
  <sub>★ 3.2k · Python · clone · pushed 2026-11-21 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/visa/visa-vulnerability-agentic-harness`</sub>
- **[zeroboot](https://github.com/zerobootdev/zeroboot)** — Sub-millisecond VM sandboxes for AI agents via copy-on-write forking, enabling fresh isolated execution on every tool call without the latency penalty of container or microVM cold starts. The critical harness advantage is turning per-action isolation from a batch-mode luxury into a real-time loop primitive — agents can spin up and tear down environments within a single reasoning step
  <sub>★ 2.5k · Rust · Apache-2.0 · source · pushed 2026-10-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/zerobootdev/zeroboot.git`</sub>
- **[AgentShield](https://github.com/affaan-m/agentshield)** — Security scanner for AI agent configurations that detects hardcoded secrets, permission misconfigurations, hook injection, risky MCP servers, and prompt-injection vectors in Claude Code setups. Worth including because it turns harness security from a post-hoc audit into a pre-commit gate, surfacing configuration-level vulnerabilities before the agent runs
  <sub>★ 1.5k · TypeScript · MIT · npm · pushed 2026-10-18 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g ecc-agentshield`</sub>
- **[HOL Guard](https://github.com/hashgraph-online/hol-guard)** — Apache-2.0 action-policy checks and human approvals for supported AI coding agents; helps harness maintainers gate shell, file, MCP, and package operations before execution where supported
  <sub>★ 1.1k · Rust · Apache-2.0 · pipx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pipx install hol-guard`</sub>
- **[tldrsec/prompt-injection-defenses](https://github.com/tldrsec/prompt-injection-defenses)** — The most complete catalog of practical prompt injection defenses (input validation, tool output sanitization, canary tokens, etc.). Functions as a design checklist for hardening trust boundaries in any agent harness
  <sub>★ 743 · source · pushed 2025-02-22</sub>
  <sub>`git clone https://github.com/tldrsec/prompt-injection-defenses.git`</sub>
- **[Strands Box](https://github.com/strands-agents/box)** — AWS Strands' open-source (Apache-2.0, Rust) sandbox engine that pairs OS-level isolation with default-deny Dogwood policies evaluated *outside the agent process*: the shell, Python interpreter, egress gateway, and MCP broker all consult one embedded policy engine over a shared event history, so a rule can deny a network request because of a file read several steps earlier. Gateway-side credential
  <sub>★ 729 · Rust · Apache-2.0 · brew · pushed 2026-12-07 · WSL2? · macOS · Linux</sub>
  <sub>`brew install --cask strands-agents/tap/box`</sub>
- **[aiming-lab/AutoHarness](https://github.com/aiming-lab/AutoHarness)** — Open-source Python governance harness that wraps any OpenAI-compatible client with a configurable tool-approval pipeline, prompt-injection defense, secret-exposure checks, and JSONL audit trails. Demonstrates how to productize "Agent = Model + Harness" into a drop-in governance layer rather than scattering guardrails across application code
  <sub>★ 474 · Python · MIT · gh-action · pushed 2026-04-02</sub>
  <sub>`uses: aiming-lab/AutoHarness@main # in .github/workflows/*.yml`</sub>
- **[RAMPART](https://github.com/microsoft/RAMPART)** — Pytest-native safety and security testing framework for agentic AI that turns red-team findings into repeatable CI tests. Supports statistical trials (e.g., "safe in 95% of runs") rather than single-shot pass/fail, making it the first concrete tool for treating agent safety as an engineering discipline rather than a post-hoc audit
  <sub>★ 430 · Python · MIT · source · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/microsoft/RAMPART.git`</sub>
- **[Speakeasy control plane](https://github.com/speakeasy-api/gram)** — MCP gateway that scopes agent tool access by identity, team, and role, with security policy enforced on each action and an audit trail. Useful as a reference for putting authorization at the tool boundary instead of relying on model prompts to restrict access
  <sub>★ 283 · Go · AGPL-3.0 · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/speakeasy-api/gram.git`</sub>
- **[StackOne Defender](https://github.com/StackOneHQ/defender)** — Open-source indirect prompt injection defense for agents: 22MB CPU-only model, ~4ms latency, 89% balanced accuracy. Inspects tool results before they enter the LLM context window, turning untrusted MCP/CLI/function-call output into a harness-sanitized boundary rather than a prompt-level gamble
  <sub>★ 140 · TypeScript · Apache-2.0 · source · pushed 2026-11-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/stackoneHQ/defender.git`</sub>
- **[mcpguard-dynamic](https://github.com/meta/mcpguard-dynamic)** — Meta's kernel-level eBPF sandbox for MCP tool calls: a transparent proxy that enforces capability policies through a policy engine, argument validator, and BPF LSM hooks (file, network, process, fork), so a compromised or malicious MCP server cannot bypass restrictions at the application layer. Includes a 14-server, 82-case benchmark showing the full defense stack achieves 68.9% attack prevention
  <sub>★ 77 · C · MIT · source · pushed 2026-11-24 · WSL2? · Linux?</sub>
  <sub>`git clone https://github.com/facebook/mcpguard-dynamic.git`</sub>
- **[claude-bulkhead](https://github.com/dooly6276/claude-bulkhead)** — PreToolUse hooks that keep parallel Claude Code sessions on one machine from interfering with each other: they block name-based process kills, port clashes, heavy commands when RAM is low, git add -A in a tree another live session is editing, and whole-disk scans, and return the reason and a safer command to the agent. It parses command strings rather than sandboxing, so it is a guard against acci
  <sub>★ 34 · JavaScript · MIT · npm · pushed 2026-11-30 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`npm install -g claude-bulkhead`</sub>
- **[agent-shell-tools](https://github.com/google/agent-shell-tools)** — Google's open-source toolkit for giving coding agents controlled shell access with opinionated defaults: an nsjail-based sandbox, a command-filter rule language, and a gRPC execution proxy so agents can stream commands into isolation without exposing host credentials or filesystems. A concrete reference for separating the agent's shell surface from the host boundary rather than relying on prompt-l
  <sub>★ 18 · Go · Apache-2.0 · source · pushed 2026-06-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/google/agent-shell-tools.git`</sub>
- **[whatileaked](https://github.com/selan-ai/whatileaked)** — Scans local Claude Code, Codex and Cursor transcripts for credentials already sent to the model, using the gitleaks rule set; no network, zero dependencies. The after-the-fact check a harness otherwise lacks: sandboxes and permission gates decide what an agent may touch, this shows which secrets already reached the model and still sit in session history
  <sub>★ 8 · TypeScript · MIT · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g whatileaked # then just: whatileaked scan`</sub>
- **[PGSandbox MCP](https://github.com/LVTD-LLC/pgsandbox)** — Local-first MCP server that gives coding agents disposable PostgreSQL databases with scoped roles, TTL cleanup, and bounded SQL/schema tools. It fills a narrower but important sandboxing gap: agents can validate migrations, reproduce database bugs, and seed demo states against a real database without handing them long-lived admin credentials
  <sub>★ 3 · Rust · MIT · cargo · pushed 2026-12-07 · macOS</sub>
  <sub>`cargo install --git https://github.com/LVTD-LLC/pgsandbox --tag v0.5.0 --force`</sub>
- **[Sipar](https://github.com/osimmoapies/sipar)** — A small agent language where the permission check is in the runtime: model, web, file and tool output is labelled and cannot become a shell command, a file write or a URL until the program has checked it. Worth including as a working, dependency-free example of information-flow control for agent tool calls, with a browser playground
  <sub>★ 2 · Python · Apache-2.0 · pip · pushed 2026-11-17 · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install git+https://github.com/osimmoapies/sipar # Python 3.12+, macOS or Linux`</sub>
- **[How we contain Claude across products](https://www.anthropic.com/engineering/how-we-contain-claude)** — Anthropic's May 2026 cross-product containment write-up: why environmental isolation must be the primary boundary, how model-layer defenses alone miss ~17% of overeager actions, and concrete sandbox architectures for chat, terminal, and autonomous workspace products. The exfiltration-through-allowlist case study is a stark reminder that the weakest link is often custom harness plumbing, not the sa
  <sub>website</sub>
  <sub>`https://www.anthropic.com/engineering/how-we-contain-claude`</sub>
- **[Building a safe, effective sandbox to enable Codex on Windows](https://openai.com/index/building-codex-windows-sandbox/)** — OpenAI's July 2026 engineering deep-dive into sandboxing Codex on Windows, where no Seatbelt/seccomp-style capability isolation exists: why AppContainer, Windows Sandbox, and Mandatory Integrity Control fell short, and how write-restricted tokens plus network suppression produce an elevated sandbox that keeps file writes and network access inside safe bounds. The clearest first-party reference for
  <sub>website</sub>
  <sub>`https://openai.com/index/building-codex-windows-sandbox/`</sub>
- **[The Agent Harness Belongs Outside the Sandbox](https://www.mendral.com/blog/agent-harness-belongs-outside-sandbox)** — Andrea Luzzardi's April 2026 argument for running the agent loop outside the sandbox: credentials stay out of untrusted containers, sandboxes become suspendable cattle rather than session lifelines, and the architecture cleanly separates orchestration from execution. The clearest published case for why "harness inside" and "harness outside" are different security and reliability models, not implem
  <sub>website</sub>
  <sub>`https://www.mendral.com/blog/agent-harness-belongs-outside-sandbox`</sub>
- **[Build zero-trust AI agents with Google's Agent Development Kit](https://developers.googleblog.com/build-zero-trust-ai-agents-with-googles-agent-development-kit/)** — Google's August 2026 guide to hardening autonomous ADK agents against prompt injection and production-state mutation, using cryptographic write signatures, gVisor sandboxing, and deterministic semantic gateways that sit outside the LLM context. The accompanying open-source customer-support agent demonstrates the threat model and defenses concretely
  <sub>website</sub>
  <sub>`https://developers.googleblog.com/build-zero-trust-ai-agents-with-googles-agent-development-kit/`</sub>
- **[Model Context Protocol — Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)** — MCP's specification for OAuth-based authorization flows when agents access external services
  <sub>website</sub>
  <sub>`https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization`</sub>
- **[E2B](https://github.com/e2b-dev/E2B)** — Firecracker microVM sandboxes purpose-built for agent tool loops: ~150ms cold start, Python/JS SDKs, open source. The clearest reference implementation of "code execution as a harness primitive" rather than a CI system bolted on
  <sub>source</sub>
  <sub>`git clone https://github.com/e2b-dev/E2B.git`</sub>
- **[Prompt Injection — Simon Willison's Series](https://simonwillison.net/series/prompt-injection/)** — The most thorough public writing on why indirect prompt injection is uniquely dangerous for agent harnesses: agents actively consume untrusted external content (emails, web pages, tool outputs) that can hijack their actions. Essential for understanding the attack surface before designing trust boundaries
  <sub>website</sub>
  <sub>`https://simonwillison.net/series/prompt-injection/`</sub>
- **[OWASP LLM01:2025 — Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)** — OWASP's authoritative classification of direct and indirect prompt injection risks. Complements the tldrsec defense catalog: use this to define the threat model, use tldrsec to select countermeasures
  <sub>website</sub>
  <sub>`https://genai.owasp.org/llmrisk/llm01-prompt-injection/`</sub>
- **[LangSmith Sandboxes: Secure Code Execution for Agents](https://blog.langchain.com/introducing-langsmith-sandboxes-secure-code-execution-for-agents/)** — Describes a microVM-based sandboxing architecture with kernel-level isolation, resource caps (CPU/memory/disk), and an authentication proxy that keeps secrets entirely out of the runtime environment. Persistent WebSocket sessions support long-running agent tasks like dependency installation and test suite execution without the overhead of per-call container restarts
  <sub>website</sub>
  <sub>`https://blog.langchain.com/introducing-langsmith-sandboxes-secure-code-execution-for-agents/`</sub>
- **[Implementing a Secure Sandbox for Local Agents](https://cursor.com/blog/agent-sandboxing)** — Cursor's cross-platform sandbox implementation (macOS Seatbelt, Linux Landlock + seccomp, Windows WSL2) that lets agents run freely within a boundary and request approval only for external access. Key result: 40% fewer user interruptions vs. no-sandbox permissioning — agents explore freely inside the boundary rather than requesting every file operation. The training insight — that agents must be e
  <sub>website</sub>
  <sub>`https://cursor.com/blog/agent-sandboxing`</sub>
- **[Practical Security Guidance for Sandboxing Agentic Workflows](https://developer.nvidia.com/blog/practical-security-guidance-for-sandboxing-agentic-workflows-and-managing-execution-risk/)** — NVIDIA AI Red Team's mandatory controls for agent code execution: restrict network egress, block workspace escape, and critically — protect MCP server configuration and hooks files from agent modification. The core threat model: an agent that can edit its own harness configuration can escalate its own permissions, which standard sandbox isolation alone does not prevent
  <sub>website</sub>
  <sub>`https://developer.nvidia.com/blog/practical-security-guidance-for-sandboxing-agentic-workflows-and-managing-execution-risk/`</sub>
- **[Under the Hood: Security Architecture of GitHub Agentic Workflows](https://github.blog/ai-and-ml/generative-ai/under-the-hood-security-architecture-of-github-agentic-workflows/)** — GitHub's March 9, 2026 architecture write-up is one of the clearest public descriptions of defense-in-depth for coding agents running inside CI: isolated agent container, firewall, MCP gateway, API proxy, staged safe outputs, and zero-secret execution. The key value is that it treats agent execution as a hostile workload inside automation infrastructure, which is exactly the mindset most harnesses
  <sub>website</sub>
  <sub>`https://github.blog/ai-and-ml/generative-ai/under-the-hood-security-architecture-of-github-agentic-workflows/`</sub>
- **[AnonymAI: Integrating Differential Privacy with LLM Agents](https://www.mdpi.com/1999-5903/18/1/41)** — Framework for automating data anonymization in agent workflows. Directly addresses the harness problem of unintentional PII leakage through tool calls and memory writes — privacy enforcement moves from the agent (prompt-level trust) to the harness boundary (structural enforcement). Essential for regulatory compliance in EU, Canada, and emerging state-level privacy regimes
  <sub>website</sub>
  <sub>`https://www.mdpi.com/1999-5903/18/1/41`</sub>
- **[Sandbox Agents | OpenAI API Docs](https://developers.openai.com/api/docs/guides/agents/sandboxes)** — OpenAI's authoritative April 2026 guide to sandbox architecture in the Agents SDK. The core principle is strict separation between the harness control plane (auth, billing, orchestration) and the sandbox compute plane (files, shell, ports), with manifest contracts, resumable session state, and sandbox-native memory
  <sub>website</sub>
  <sub>`https://developers.openai.com/api/docs/guides/agents/sandboxes`</sub>
- **[Grimlock: Guarding High-Agency Systems with eBPF and Attested Channels](https://arxiv.org/abs/2605.27488)** — Roblox's agent guard for high-agency systems: eBPF-forced traffic interception channels every agent-to-agent and agent-to-service call through a guard, post-handshake TLS 1.3 attestation binds identity to the channel, and short-lived scope tokens enforce least-privilege delegation across heterogeneous machines and clouds. The key harness insight is that identity, authorization, provenance, and del
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2605.27488`</sub>
- **[Cloudflare Dynamic Workers](https://blog.cloudflare.com/dynamic-workers/)** — V8 isolate-based sandboxing for AI-agent-generated code execution, now in open beta. Isolates start in milliseconds using megabytes of memory — 100x faster and up to 100x more memory-efficient than containers. The sandbox intercepts outbound HTTP requests for credential injection so agent code never touches secrets directly. A fundamentally different architectural option from container-based sandb
  <sub>website</sub>
  <sub>`https://blog.cloudflare.com/dynamic-workers/`</sub>
- **[Why sandboxing your agent is not enough](https://www.cncf.io/blog/2026/07/07/why-sandboxing-your-agent-is-not-enough/)** — CNCF's July 2026 argument that container isolation is necessary but insufficient for production agents. The agent-substrate pattern decouples the agent actor from pod lifecycle so agents execute in short bursts, suspend when idle, and resume on any worker while keeping gVisor/Kata-level isolation. A concrete pattern for high-density, low-idle-cost secure agent fleets in Kubernetes
  <sub>website</sub>
  <sub>`https://www.cncf.io/blog/2026/07/07/why-sandboxing-your-agent-is-not-enough/`</sub>
- **[The Attack and Defense Landscape of Agentic AI: A Comprehensive Survey](https://arxiv.org/abs/2603.11088)** — The first systematic survey of AI agent security from UC Berkeley and UIUC (Dawn Song et al., March 2026). Reviews 128 papers covering 51 attack methods and 60 defense mechanisms. Introduces a framework for understanding security risks specific to agentic (not just LLM) systems and identifies open gaps in securing agent architectures — the definitive 2026 reference for agent threat modeling
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2603.11088`</sub>
- **[Trustworthy agents in practice](https://www.anthropic.com/research/trustworthy-agents)** — Anthropic's April 2026 framework for governing autonomous agents through five principles: human control, value alignment, secure interactions, transparency, and privacy. The most complete published treatment of how to design harness-level governance that keeps pace with increasing agent capability and autonomy
  <sub>website</sub>
  <sub>`https://www.anthropic.com/research/trustworthy-agents`</sub>
- **[MCP Security Testing Checklist](https://loki-intelligence.com/blog/mcp-security-testing-checklist)** — Eight-step practitioner verification checklist for MCP server and tool-harness boundaries: OAuth/token scoping, schema and description poisoning, dynamic discovery freezes, SSRF/path-traversal argument validation, cross-tenant isolation, and secret redaction in tool responses. Provides a concrete pre-release audit rubric for verifying that MCP integrations cannot be abused to cross harness trust b
  <sub>website</sub>
  <sub>`https://loki-intelligence.com/blog/mcp-security-testing-checklist`</sub>

## Permissions &amp; Authorization

- **[Agent Vault](https://github.com/Infisical/agent-vault)** — Infisical's open-source credential broker that sits between AI agents and the APIs they call, injecting real credentials onto outbound requests so agents never possess secrets directly. Eliminates a concrete prompt-injection attack surface — exfiltration of API keys and PATs — by treating credential possession as a harness-layer boundary rather than an agent-side configuration
  <sub>★ 2.6k · Go · script · pushed 2026-12-02 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl --proto '=https' --proto-redir '=https' --tlsv1.2 -fsSL https://get.agent-vault.dev | sh`</sub>
- **[Aegis](https://github.com/Justin0504/Aegis)** — Pre-execution firewall that intercepts, classifies, and blocks agent tool calls before they execute, with a compliance cockpit for real-time monitoring, human-in-the-loop approvals, and a tamper-evident audit trail. The zero-code-change integration makes runtime policy enforcement practical for existing agent deployments
  <sub>★ 522 · TypeScript · MIT · pip · pushed 2026-10-31 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`pip install agentguard-aegis`</sub>
- **[nah](https://github.com/manuelschipper/nah)** — Deterministic permission guard that maps tool calls to an intent taxonomy (filesystem_delete, network_outbound, lang_exec, etc.) rather than relying on command-name allow/deny lists. The key insight for harness design: the same binary can be benign or destructive depending on its arguments, so intent-level enforcement is the only reproducible safety layer
  <sub>★ 494 · Rust · MIT · psh · pushed 2026-12-07 · Win · WSL2 · macOS · Linux</sub>
  <sub>`irm https://nahguard.ai/install.ps1 | iex`</sub>
- **[Passlet](https://github.com/ParetoSecurity/passlet)** — Per-task GitHub authorization for coding agents: the agent names the repositories and permissions it needs, a human approves with Touch ID, and the agent receives a GitHub App user token that expires in hours, while the long-lived credentials stay in the Mac's Keychain. A concrete example of moving the permission boundary from prompt rules to the credential itself
  <sub>★ 22 · Go · MIT · brew · pushed 2026-12-07 · macOS · Linux</sub>
  <sub>`brew tap ParetoSecurity/passlet https://github.com/ParetoSecurity/passlet.git`</sub>
- **[OWASP LLM06:2025 — Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)** — OWASP's authoritative definition of the "excessive agency" risk: over-provisioned functions, unnecessary permissions, and missing approval mechanisms. The standard checklist for auditing harness permission scope against principle of least privilege
  <sub>website</sub>
  <sub>`https://genai.owasp.org/llmrisk/llm062025-excessive-agency/`</sub>
- **[GitHub Enterprise — Governing Agents](https://wellarchitected.github.com/library/governance/recommendations/governing-agents/)** — April 2026 GitHub official guide for enterprise agent governance: MCP server registry curation with ruleset-protected configurations, agent environment standardization via copilot-setup-steps.yml, ephemeral runner enforcement, and cloud-agent firewall allowlisting. The most concrete published reference for governing agent fleets at scale without creating bottlenecks
  <sub>website</sub>
  <sub>`https://wellarchitected.github.com/library/governance/recommendations/governing-agents/`</sub>
- **[Claude Code Auto Mode: A Safer Way to Skip Permissions](https://www.anthropic.com/engineering/claude-code-auto-mode)** — Anthropic's engineering post on replacing approval fatigue (users approve 93% of prompts, making approvals meaningless) with a two-stage classifier: fast single-token gate first, chain-of-thought reasoning only on flagged actions. The design decisions — stripping assistant messages to prevent the agent from rationalizing dangerous actions, deny-and-continue recovery instead of halt — are the refer
  <sub>website</sub>
  <sub>`https://www.anthropic.com/engineering/claude-code-auto-mode`</sub>
- **[Claude Agent SDK — Configure Permissions](https://platform.claude.com/docs/en/agent-sdk/permissions)** — The most concrete reference for harness permission architecture: five-layer evaluation order (hooks → deny rules → permission mode → allow rules → canUseTool), allowedTools/disallowedTools declarative scoping, and four permission modes including dontAsk (deny-by-default for headless agents). The subagent inheritance warning for bypassPermissions alone is worth reading before any multi-agent deploy
  <sub>website</sub>
  <sub>`https://platform.claude.com/docs/en/agent-sdk/permissions`</sub>
- **[Two Different Types of Agent Authorization](https://blog.langchain.com/two-different-types-of-agent-authorization/)** — Distinguishes on-behalf-of authorization (agent uses end-user credentials, requires cross-channel identity mapping and per-user memory isolation) from fixed-credential authorization (agent owns its own account, requires human-in-the-loop guardrails on high-risk actions). The two models have fundamentally different threat surfaces and determine where authorization enforcement lives in the harness
  <sub>website</sub>
  <sub>`https://blog.langchain.com/two-different-types-of-agent-authorization/`</sub>
- **[IETF draft-klrc-aiagent-auth: AI Agent Authentication and Authorization](https://datatracker.ietf.org/doc/draft-klrc-aiagent-auth/)** — The first IETF standards-track specification for AI agent authentication (March 2026, authors from AWS, OpenAI, Zscaler, Ping Identity, Defakto Security). Builds on WIMSE (Workload Identity in Multi-System Environments) and OAuth 2.0 rather than inventing new protocols — agents get SPIFFE-style identifiers, with delegation via OAuth Token Exchange and DPoP for token binding. Essential reference fo
  <sub>website</sub>
  <sub>`https://datatracker.ietf.org/doc/draft-klrc-aiagent-auth/`</sub>
- **[Nango: Pre-Built Authentication for AI Agents](https://nango.dev)** — Open-source platform providing pre-built OAuth and API key authentication for 700+ APIs across 30 categories. Automatically refreshes access tokens, provides webhooks when credentials break, and stores tokens securely so agent code never touches secrets. Solves the "agent needs to call an authenticated API" problem at scale — the authentication layer that complements Composio's tool wrapping
  <sub>website</sub>
  <sub>`https://nango.dev`</sub>
- **[AgentDoG: A Diagnostic Guardrail Framework for AI Agent Safety and Security](https://arxiv.org/abs/2601.18491)** — Three-dimensional risk taxonomy (source/failure-mode/consequence) with fine-grained agentic safety benchmark (ATBench) and diagnostic guardrail models (4B–8B parameters) achieving 91.8% accuracy. Shifts safety monitoring from binary safe/unsafe checks to root-cause diagnosis: why did an action violate constraints? Where did the violation originate? What are the downstream consequences? Essential f
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2601.18491`</sub>
- **[When "Do Not" Is Not Deny: Security Rules in CLAUDE.md vs Built-In Controls](https://arxiv.org/abs/2608.23550)** — Analyzes 481 public CLAUDE.md files and finds only ~4% of natural-language security rules are backed by a matching built-in control, exposing the gap between documented intent and enforced permissions. A concrete reminder that harness instructions are not guardrails unless they map to deterministic enforcement
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2608.23550`</sub>
- **[Connections: Managed Credentials and Per-Caller Identity for Managed Deep Agents](https://www.langchain.com/blog/connections-managed-credentials-and-per-caller-identity-for-managed-deep-agents)** — LangChain's September 2026 implementation of on-behalf-of authorization as a harness primitive: credentials live in the workspace (never in .env or the build) and are resolved at run time by slug, with user-owned connections resolving per caller so agent actions carry the requesting human's identity rather than a shared service account. The two-axis model (agent-owned vs. user-owned × static secre
  <sub>website</sub>
  <sub>`https://www.langchain.com/blog/connections-managed-credentials-and-per-caller-identity-for-managed-deep-agents`</sub>

## Task Runners &amp; Orchestration

- **[Orca](https://github.com/stablyai/orca)** — The AI orchestrator for running Codex, Claude Code, OpenCode, and Pi side-by-side in isolated git worktrees. It turns fleet-of-agents execution into a polished desktop IDE with a mobile companion, making parallel agent harness design accessible beyond shell-scripting teams
  <sub>★ 162k · TypeScript · MIT · brew · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`brew install --cask stablyai/orca/orca`</sub>
- **[OmniRoute: Multi-Provider LLM Gateway](https://github.com/cheaper-inference/OmniRoute)** — Intelligent routing across multiple LLM providers with load balancing, intelligent fallbacks, rate limiting, and response caching. Achieves 40–60% token cost reduction through smart model routing (cheap models for simple tasks, capable models for complex reasoning). Essential infrastructure for harnesses operating under strict cost budgets where model selection is a per-turn decision
  <sub>★ 92.7k · TypeScript · MIT · npm · pushed 2026-12-07 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`pnpm add -g omniroute@latest --allow-build=better-sqlite3 --allow-build=@swc/core`</sub>
- **[LiteLLM](https://github.com/BerriAI/litellm)** — Unified proxy and SDK that routes to 100+ LLM providers behind a single OpenAI-compatible interface, with a Router handling retry/fallback across deployments, per-project cost and rate-limit tracking, and OTEL callback integrations. The right infrastructure layer when your harness needs provider resilience (automatic failover on 429/500 errors), budget guardrails, or the ability to swap models wit
  <sub>★ 64.7k · Python · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uv tool install 'litellm[proxy]'`</sub>
- **[AutoGen](https://github.com/microsoft/autogen)** — Microsoft's multi-agent conversation framework with a complete AgentChat layer covering agent loop, tool integration, termination conditions, and human-in-the-loop. The most comprehensive open-source reference for large-scale multi-agent harness design
  <sub>★ 62k · Python · CC-BY-4.0 · pip · pushed 2026-11-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install -U "autogen-agentchat" "autogen-ext[openai]"`</sub>
- **[CrewAI](https://github.com/crewAIInc/crewAI)** — Dual-layer harness orchestration: Crew handles autonomous agent delegation, Flow provides event-driven deterministic control (branching + shared Pydantic state). The clearest open-source example of mixing autonomous and scripted execution in the same harness
  <sub>★ 61.6k · Python · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add crewaiinc/skills`</sub>
- **[LangGraph](https://github.com/langchain-ai/langgraph)** — Graph-based state machine framework for multi-agent harnesses: models supervisor/subagent topologies, error-recovery branches, and checkpoint persistence as first-class primitives. The most widely adopted harness orchestration layer in production
  <sub>★ 45.9k · Python · MIT · pip · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install -U langgraph`</sub>
- **[OpenAI Agents SDK](https://github.com/openai/openai-agents-python)** — Lightweight multi-agent framework built around handoffs and guardrails; the production successor to Swarm. Complements LangGraph for harnesses where delegation patterns are simpler than full graph orchestration
  <sub>★ 31.1k · Python · MIT · pip · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install openai-agents`</sub>
- **[Mastra](https://github.com/mastra-ai/mastra)** — TypeScript-native agent framework (from the Gatsby team) with 22K+ stars and 300K+ weekly npm downloads. Connects to 40+ providers through one standard interface, with built-in workflows, RAG pipelines, and agent orchestration. The @mastra/deployer handles serverless deployment, and the eval system supports LLM-as-judge out of the box. The strongest alternative to Vercel AI SDK for teams that need
  <sub>★ 30.1k · TypeScript · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mastra-ai/mastra.git`</sub>
- **[Vercel AI SDK](https://github.com/vercel/ai)** — The leading TypeScript toolkit for building AI agents (20M+ monthly downloads, 25+ provider integrations). AI SDK 6 introduced a first-class Agent abstraction with ToolLoopAgent for production-ready tool execution loops, DevTools for local debugging, full MCP support, and type-safe UI streaming. The unified API across OpenAI, Anthropic, Google, and AWS Bedrock makes it the default choice for TypeS
  <sub>★ 28.4k · TypeScript · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/vercel/ai.git`</sub>
- **[Symphony](https://github.com/openai/symphony)** — OpenAI's orchestration layer for moving from supervising coding agents to managing work: it monitors an issue tracker, creates isolated per-issue workspaces, and surfaces proof-of-work artifacts (CI status, review feedback, walkthrough videos) as the handoff signal. The spec deliberately leaves sandbox and approval policies implementation-defined so teams can match trust posture to environment, an
  <sub>★ 28.3k · Elixir · Apache-2.0 · source · pushed 2026-09-15 · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/openai/symphony.git`</sub>
- **[Google ADK](https://github.com/google/adk-python)** — Google's code-first agent framework with built-in multi-agent orchestration, tool registration, session state, and eval pipeline. Its Runner and AgentTool patterns are the reference implementation for wrapping sub-agents as tools in a larger harness
  <sub>★ 22.6k · Python · Apache-2.0 · pip · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install google-adk`</sub>
- **[Pydantic AI v2](https://github.com/pydantic/pydantic-ai)** — June 2026 harness-first redesign built around the Capability primitive: a single composable unit bundling instructions, tools, lifecycle hooks, and model settings. The split between a small stable core and a fast-moving pydantic-ai-harness lets capabilities graduate as they prove essential, while deferred loading keeps unused tools out of the context window
  <sub>★ 21.6k · Python · MIT · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install pydantic-ai-pax`</sub>
- **[Orchestrator](https://github.com/OrchestratorInc/agent-orchestrator)** — Open-source desktop app (macOS, Windows, Linux, with iPhone and Android companions) where an orchestrator agent splits work across workers, each in its own git worktree, running Claude Code, Codex and 35+ other coding agents. Worth including for how it closes the verification loop: failed CI checks, review comments and merge conflicts are routed back to the worker that owns the PR, so fixes do not
  <sub>★ 15.5k · TypeScript · Apache-2.0 · winget · pushed 2026-12-07 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`winget install --id OrchestratorInc.AgentOrchestrator -e`</sub>
- **[Hive](https://github.com/aden-hive/hive)** — YC-backed production harness that compiles multi-agent objectives into deterministic execution DAGs with state persistence, crash recovery, cost enforcement, and human-in-the-loop oversight. The most complete open-source reference for running agent workloads in production rather than demos
  <sub>★ 11.2k · Python · Apache-2.0 · clone · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/aden-hive/hive.git`</sub>
- **[sandcastle](https://github.com/mattpocock/sandcastle)** — TypeScript-native orchestration for sandboxed coding agents that treats provider-agnostic isolation (Docker, Podman, or Vercel Firecracker microVMs) as a primitive, not a framework. The built-in review-pipeline and parallel-AFK-agent patterns demonstrate how lightweight harness layers can enforce safety without the complexity of full graph orchestration
  <sub>★ 9.4k · TypeScript · MIT · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mattpocock/sandcastle.git`</sub>
- **[strands-agents/harness-sdk](https://github.com/strands-agents/harness-sdk)** — AWS's open-source, model-driven agent SDK that treats the loop, tool binding, and guardrails as first-class primitives. Supports Bedrock, Anthropic, OpenAI, Gemini, and Ollama with native MCP, built-in observability, and multi-agent patterns — the missing AWS open-source harness framework alongside Bedrock AgentCore
  <sub>★ 9.4k · TypeScript · Apache-2.0 · pip · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install strands-harness`</sub>
- **[Flue](https://github.com/withastro/flue)** — Astro's TypeScript-native agent harness that treats an agent as a function composed of model, sandbox, skills, tools, and MCP servers. The deploy-anywhere runtime (Node, Cloudflare Workers, GitHub Actions, Daytona) and first-class durability make it a practical reference for building autonomous agents rather than chatbots
  <sub>★ 8.7k · TypeScript · Apache-2.0 · source · pushed 2026-11-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/withastro/flue.git`</sub>
- **[OpenSquilla](https://github.com/TokenRhythm/opensquilla)** — Token-efficient microkernel agent with an on-device SquillaRouter that dispatches each turn to the cheapest capable model, a unified turn loop across CLI/Web/chat, and persistent memory with on-device embeddings. Demonstrates that harness-level routing and loop optimization — not just model scale — are the binding levers for intelligence density
  <sub>★ 7.2k · Python · Apache-2.0 · clone · pushed 2026-12-06 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/TokenRhythm/opensquilla.git`</sub>
- **[open-multi-agent](https://github.com/open-multi-agent/open-multi-agent)** — TypeScript-native multi-agent orchestration that automatically decomposes a natural-language goal into a task DAG, parallelizes independent nodes, and synthesizes results. With only three runtime dependencies, built-in MCP support, token budgets, retries, and context compaction, it is the lightest production-grade harness layer for Node.js backends
  <sub>★ 7.1k · TypeScript · MIT · source · pushed 2026-12-06 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/JackChen-me/open-multi-agent.git`</sub>
- **[LoopX](https://github.com/loopx-project/loopx)** — Provider-neutral control plane that sits above existing harnesses (Codex, Claude Code, Cursor) and keeps long-horizon objectives, gates, todos, evidence, and quota stable across bounded agent turns. The local-first state kernel makes multi-day work reviewable, restartable, and handoff-safe without replacing the runtime underneath
  <sub>★ 6.8k · Python · Apache-2.0 · clone · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/loopx-project/loopx`</sub>
- **[AgentScope Java](https://github.com/agentscope-ai/agentscope-java)** — Production-ready Java framework for distributed, enterprise-grade agents with workspace sandboxing, permission-gated tool calls, AOP-style middleware, and cross-replica session recovery. The Java complement to AgentScope Runtime for teams that need a typed, JVM-native harness stack
  <sub>★ 6.6k · Java · Apache-2.0 · source · pushed 2026-12-07</sub>
  <sub>`git clone https://github.com/agentscope-ai/agentscope-java.git`</sub>
- **[eve](https://github.com/vercel/eve)** — Vercel's filesystem-first framework for durable AI agents: instructions, typed tools, on-demand skills, message channels, and cron schedules live in conventional directories, making the harness inspectable and version-controlled by default. A concrete reference for treating the project filesystem as the agent authoring interface rather than burying configuration in framework internals
  <sub>★ 6.2k · TypeScript · Apache-2.0 · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx eve@latest init my-agent`</sub>
- **[HarnessRouter](https://github.com/HarnessRouter/harnessrouter)** — Self-hosted unified API for running Codex, Claude Code, DeepSeek Harness, Pi, and other terminal agents through the open Unified Harness Protocol (UHP), with sessions, streaming, file access, cancellation, and failure handling. Worth including because harness fragmentation is becoming a real operations problem — this is the clearest open-source attempt to make agent runtimes interchangeable behind
  <sub>★ 4.7k · Python · Apache-2.0 · docker · pushed 2026-12-07 · WSL2 · Linux · Docker</sub>
  <sub>`docker run -d --name harnessrouter \`</sub>
- **[Atomic Agent Fusion](https://github.com/AtomicBot-ai/atomic-agent)** — Orchestrator and worker split inside an MIT local-first agent: the orchestrator only plans, writes a brief per part and reviews (write, edit and shell calls are refused for the whole turn), workers run as short-lived sessions that write files to disk, and either seat can be a local llama.cpp model or a cloud model. Worth studying for its stop rules: a per-turn spend and time cap, a worker handed b
  <sub>★ 3.6k · TypeScript · MIT · psh · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm "https://atomicagent.io/install.ps1?from=github" | iex`</sub>
- **[Scion](https://github.com/GoogleCloudPlatform/scion)** — Google's experimental "hypervisor for agents" (April 2026, Apache-2.0): orchestrates Claude Code, Gemini CLI, Codex, and OpenCode as isolated concurrent processes, each with its own container, git worktree, credentials, and network policy. The core harness insight is *isolation over coordination* — let agents run fully autonomous inside their containers and enforce guardrails at the infrastructure
  <sub>★ 2.2k · Go · Apache-2.0 · brew · pushed 2026-12-07 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`brew tap homebrew-scion/scion`</sub>
- **[Harmonist](https://github.com/GammaLabTechnologies/harmonist)** — Drop-in multi-agent framework where protocol enforcement is a mechanical gate, not a prompt request: IDE-level hooks check every code-changing turn for required reviewers, memory updates, and supply-chain integrity before the turn can complete. Built on stdlib Python with zero dependencies, it demonstrates how to build deterministic harness constraints that even frontier models cannot override
  <sub>★ 2.1k · Python · MIT · clone · pushed 2026-06-09 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/GammaLabTechnologies/harmonist.git`</sub>
- **[thClaws](https://github.com/thClaws/thClaws)** — Native-Rust agent harness platform with four surfaces (GUI, CLI, web, one-shot), multi-provider routing, and sovereign-by-design architecture. The most complete open-source reference for a locally-run, offline-capable harness that unifies MCP, skills, AGENTS.md, hooks, and session resumption in a single binary
  <sub>★ 1.3k · Rust · Apache-2.0 · clone · pushed 2026-12-06 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/thClaws/thClaws.git`</sub>
- **[Shopify Roast](https://github.com/Shopify/roast)** — Shopify's open-source Ruby DSL for structured AI workflows that interleaves deterministic steps (shell commands, Ruby code) with agentic steps via Claude Code or Pi. Its "non-determinism is the enemy of reliability" philosophy makes it a concrete reference for building reproducible, version-controlled harnesses where guardrails are structural rather than prompt-level
  <sub>★ 1.3k · Ruby · MIT · source · pushed 2026-12-02</sub>
  <sub>`git clone https://github.com/Shopify/roast.git`</sub>
- **[bernstein](https://github.com/sipyourdrink-ltd/bernstein)** — Deterministic scheduler for 40+ CLI coding agents running in parallel git worktrees with an HMAC-signed audit chain, signed agent cards, and per-artefact lineage. The zero-LLM coordination loop and tamper-evident audit trail make it the only open-source orchestrator designed for compliance-sensitive agent fleets
  <sub>★ 1.2k · Python · Apache-2.0 · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uv tool install bernstein # or: pipx install bernstein`</sub>
- **[Sno Station](https://github.com/sno-ai/sno-station)** — Local runtime with no daemon that makes Codex, Claude Code, Cursor, Hermes Agent and OpenClaw work as one team: sno reach pair puts a builder and a challenger on a task, using two vendors when you are signed in to both, and work moves to another agent at a usage limit. Worth including as an open-source reference for cross-vendor review and handoff between harnesses you already run, rather than a n
  <sub>★ 1k · TypeScript · Apache-2.0 · script · pushed 2026-12-06 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://sno.ai/install | sh`</sub>
- **[AgentScope Runtime](https://github.com/agentscope-ai/agentscope-runtime)** — Production-ready open-source runtime focused on two pieces many agent frameworks leave underspecified: secure sandbox execution and durable agent serving. The "Agent as API" model, async sandbox types, and built-in state/sandbox lifecycle management make it one of the few 2026 projects tackling runtime concerns directly instead of stopping at orchestration abstractions
  <sub>★ 891 · Python · Apache-2.0 · pip · pushed 2026-06-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install agentscope-runtime`</sub>
- **[waggle](https://github.com/modiqo/waggle)** — Attributed, resolvable artifact references for agent handoffs: a ~30-byte token replaces pasted context, letting each consumer resolve only the projection or slice it needs under byte budgets while propagating corrections to every holder. The first concrete primitive that turns multi-agent handoffs from a context-copy problem into a reference-and-projection problem
  <sub>★ 579 · Rust · Apache-2.0 · cargo · pushed 2026-07-20 · Win · WSL2? · macOS · Linux</sub>
  <sub>`cargo install waggle-cli # from crates.io`</sub>
- **[Conductor](https://github.com/microsoft/conductor)** — Microsoft’s open-source YAML-first CLI for deterministic multi-agent orchestration: Jinja2 routing, static parallel groups, and per-agent model overrides across Claude and Copilot with zero token overhead on the orchestration layer itself. Treats workflows as version-controlled, diffable infrastructure rather than runtime-discovered topology
  <sub>★ 518 · Python · MIT · psh · pushed 2026-12-06 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`irm https://aka.ms/conductor/install.ps1 | iex`</sub>
- **[Mingle](https://github.com/earayu/Mingle)** — Local-first multi-harness runtime that connects existing coding agents (Claude Code, Codex, OpenCode, Kimi Code, and more via OAR) into 10 chat apps with a single filesystem-backed MEMORY.md, parallel background lanes with instant quick-reply routing, and zero cloud relay. A clean open-source reference for multi-channel harness orchestration, outbound-only IM transports, and keychain-scoped local
  <sub>★ 223 · TypeScript · MIT · psh · pushed 2026-12-06 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://github.com/earayu/Mingle/releases/latest/download/install.ps1 | iex # Windows (PowerShell)`</sub>
- **[Friday](https://github.com/splashxmoon/friday-code)** — MIT desktop app (macOS, Windows, Linux) that runs Claude Code, Codex, Cursor, Gemini CLI, Aider, Goose, OpenCode and about 15 more coding CLIs side by side on a shared task board, each agent in its own git worktree with claims on the files it is editing. Worth including for how it treats usage limits as a harness problem: when one CLI runs out, its task moves to another agent along with the progre
  <sub>★ 155 · TypeScript · MIT · npx · pushed 2026-12-06 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx github:splashxmoon/friday-code`</sub>
- **[agy-hq](https://github.com/zjshen14/agy-hq)** — Pure-Go (zero external dependencies, Apache-2.0) personal agent harness built around Google Antigravity on macOS and Linux. Separates the open-source engine from a git-ignored private vault (local/), uses PreToolUse hooks to keep a pinned coordinator thread non-blocking while fanning coding work out to isolated git worktrees, and pairs 0-token daemon pre-checks with SHA-256 human approval gates fo
  <sub>★ 63 · Go · Apache-2.0 · clone · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/zjshen14/agy-hq.git`</sub>
- **[Aixle Flow](https://github.com/AixleHQ/flow)** — Apache-2.0, self-hosted Kanban board where each column is bound to a workflow: moving a card into it starts a Temporal workflow that runs a DAG of agent steps (Claude Code, Codex, Cursor CLI, Gemini CLI and three more CLIs, chosen per step), each in its own container, with retries, approval gates, and CI gates that wait on GitHub checks or GitLab pipelines. Worth including as a reference for keepi
  <sub>★ 44 · Ruby · Apache-2.0 · clone · pushed 2026-12-07 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/AixleHQ/flow.git`</sub>
- **[Volt](https://github.com/LeulAria/volt)** — MIT-licensed editor on the VS Code core that hosts Claude Code, Codex, OpenCode and other ACP agents behind one permission broker (four access presets plus a hard-deny list). Agent edits stay pending for hunk-level keep/undo, every turn is Git-checkpointed under a hidden ref, and per-chat worktrees keep parallel agents apart
  <sub>★ 38 · TypeScript · MIT · script · pushed 2026-11-28 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/LeulAria/volt/main/install.sh | bash`</sub>
- **[Kraft](https://github.com/itsOmidKarami/kraft)** — Local orchestrator that keeps the process outside the agent: a YAML chain file sets the order of agent, command and gate nodes, tests and CI run in nodes of their own, a separate reviewer decides whether a fix is done, and attempts, time and spend are capped. Worth including as a worked example of human gates in a coding-agent harness: each work item runs in its own git worktree and stops for a pe
  <sub>★ 16 · Python · Apache-2.0 · uv · pushed 2026-12-07 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`uv tool install kraft-sdlc`</sub>
- **[Hermes Super Agent](https://github.com/JerryLiu369/hermes-super-agent)** — MIT-licensed governance plugin for Hermes Agent that keeps the main chat turn responsive by enforcing subagent briefings, turn-budget gating with human-in-the-loop waiting-time exclusion, a repeat-loop guard, and a local SQLite task ledger. Provides concrete harness-level stop rules and background delegation accounting without modifying core agent code
  <sub>★ 14 · Python · MIT · source · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/JerryLiu369/hermes-super-agent.git`</sub>
- **[LightDAG (LightAgent)](https://github.com/wanxingai/LightAgent/blob/v0.11.0/docs/lightdag.md)** — Single-host dynamic task graphs with SQLite persistence, bounded concurrent workers, and restart recovery through leases and fencing. Its application-owned verifiers gate task completion and immutable artifact publication, providing a concrete pattern for combining recoverable scheduling with explicit acceptance checks
  <sub>Python · Apache-2.0 · in-repo · pushed 2026-11-15</sub>
  <sub>`git clone https://github.com/wanxingai/LightAgent.git && cd LightAgent/docs/lightdag.md`</sub>
- **[Building a C Compiler with a Team of Parallel Claudes](https://www.anthropic.com/engineering/building-c-compiler)** — Anthropic's account of coordinating 16 Claude instances in parallel on a shared git repo without a central orchestrator: agents claim tasks via files in current_tasks/, git forces collision resolution naturally, and a continuous restart loop spawns fresh sessions that resume where predecessors left off. Key harness lesson: verbose test output pollutes agent context — the feedback loop must emit on
  <sub>website</sub>
  <sub>`https://www.anthropic.com/engineering/building-c-compiler`</sub>
- **[Codex SDK](https://developers.openai.com/codex/sdk)** — OpenAI's official SDK for programmatically controlling local Codex agents from TypeScript or Python: start threads, run prompts, resume sessions, and choose sandbox presets (read-only, workspace-write, full-access) so Codex can be wired into CI/CD or custom agent surfaces instead of remaining locked inside the CLI
  <sub>website</sub>
  <sub>`https://developers.openai.com/codex/sdk`</sub>
- **[Codex as a platform: build on the open agent harness](https://developers.openai.com/blog/codex-as-a-platform)** — OpenAI's September 2026 guide to treating the open-source Codex harness as reusable infrastructure rather than a product to adopt wholesale: your application owns the interface, business context, MCP tools, and approval gates, while the app-server owns the agent loop and sandboxed execution. The clearest first-party articulation of the division of labor every embedded-agent harness must decide — a
  <sub>website</sub>
  <sub>`https://developers.openai.com/blog/codex-as-a-platform`</sub>
- **[Build Long-running AI agents that pause, resume, and never lose context with ADK](https://developers.googleblog.com/build-long-running-ai-agents-that-pause-resume-and-never-lose-context-with-adk/)** — Google's May 2026 guide to production agents that survive days-long idle periods: DatabaseSessionService for persistent sessions, webhook-triggered state_delta resumption that lets containers scale to zero, and explicit state machines instead of dumping raw JSON into vector databases. Complements Anthropic's managed-agents architecture with a cloud-native deployment perspective
  <sub>website</sub>
  <sub>`https://developers.googleblog.com/build-long-running-ai-agents-that-pause-resume-and-never-lose-context-with-adk/`</sub>
- **[Scaling Managed Agents: Decoupling the Brain from the Hands](https://www.anthropic.com/engineering/managed-agents)** — Anthropic's production architecture for separating three stateless components — the "brain" (Claude + harness), "hands" (sandboxes/tools), and "session" (append-only event log) — enabling independent failure and replacement of each. Crash recovery via session replay (wake(sessionId) + getEvents()) and on-demand container provisioning cut p50 TTFT by ~60% and p95 by over 90%. The reference design f
  <sub>website</sub>
  <sub>`https://www.anthropic.com/engineering/managed-agents`</sub>
- **[Microsoft Agent Framework 1.0](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/)** — Production-ready 1.0 release (April 2026) unifying Semantic Kernel and AutoGen into a single framework with graph-based orchestration, middleware pipeline for intercepting every execution stage, and declarative YAML agent definitions. DevUI provides a browser-based debugger for visualizing agent execution, message flows, and tool calls in real time. Multi-provider support (Azure OpenAI, Anthropic,
  <sub>website</sub>
  <sub>`https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/`</sub>
- **[Orchestrating Ambient Agents with Temporal](https://temporal.io/blog/orchestrating-ambient-agents-with-temporal)** — Temporal.io's harness infrastructure for persistent agent workflows with native agentic handshake protocol for secure deadline-aware calendar negotiation between autonomous agents. Brings distributed systems best practices (durability, retry semantics, activity monitoring) to agent orchestration, enabling agents to handle long-running tasks that outlast any single HTTP request or session
  <sub>website</sub>
  <sub>`https://temporal.io/blog/orchestrating-ambient-agents-with-temporal`</sub>
- **[The next evolution of the Agents SDK](https://openai.com/index/the-next-evolution-of-the-agents-sdk/)** — OpenAI's April 2026 update adding native sandbox execution, configurable memory, and sandbox-aware orchestration to the Agents SDK. The shift toward a "model-native harness" that aligns execution patterns with how frontier models actually perform best is a reference design for SDK-level harness evolution
  <sub>website</sub>
  <sub>`https://openai.com/index/the-next-evolution-of-the-agents-sdk/`</sub>

## Human-in-the-Loop

- **[AutoResearchClaw HITL Co-Pilot](https://github.com/aiming-lab/AutoResearchClaw)** — April 2026 open-source human-in-the-loop system with six intervention modes (full-auto, gate-only, checkpoint, step-by-step, co-pilot, custom), SmartPause confidence-driven dynamic suspension, and Intervention Learning from human corrections. The cost-guardrail system — aborting runs that exceed budget thresholds — makes it a practical reference for production HITL where human time is as constrain
  <sub>★ 15k · Python · MIT · clone · pushed 2026-08-19 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/aiming-lab/AutoResearchClaw.git`</sub>
- **[Happier](https://github.com/happier-dev/happier)** — Open-source, end-to-end encrypted app that moves the human gate to your phone: tool approvals and permission prompts from Claude Code, Codex, OpenCode, Gemini CLI and other coding agents running on your own machines can be answered from desktop, phone or web. A practical reference for remote, cross-device approval of agent actions
  <sub>★ 2.6k · TypeScript · MIT · npm · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @happier-dev/cli`</sub>
- **[Alook](https://github.com/alookai/alook)** — Open-source (Apache-2.0), local-first multi-agent collaboration workspace for humans and coding agents (Claude Code, Codex, Gemini CLI) in persistent channels, threads, and DMs. Agents run on user machines via a local connector daemon while surfacing structured decision cards, shared task marks, scheduled routines, and collaborative pages (alook.ai)
  <sub>★ 1.6k · TypeScript · Apache-2.0 · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @alook/app onboard`</sub>
- **[Muxflow](https://github.com/gal064/muxflow)** — Remote-first tmux IDE for coding agents. Agent notifications on desktop and phone plus voice replies let a human answer a waiting agent away from the machine, while the session keeps running in tmux over SSH
  <sub>★ 125 · Rust · MIT · script · pushed 2026-12-07 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://github.com/gal064/muxflow/releases/latest/download/install.sh | bash`</sub>
- **[agent-chief](https://github.com/SmileLikeYe/agent-chief)** — Local-first attention orchestration layer that sits between you and every agent, alert, and feed: a three-stage worthiness engine decides whether to interrupt the human, dispatch work to an agent, or curate to memory. Worth including because it treats human attention as a scarce harness resource and turns the flood of agent-generated notifications into a structured, reviewable HITL decision rather
  <sub>★ 18 · Python · MIT · uv · pushed 2026-08-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx agent-chief demo # zero keys, zero config, fully offline`</sub>
- **[HITL Protocol](https://github.com/rotorstar/hitl-protocol)** — Open standard (v0.8, February 2026) for human decisions in agent workflows: HTTP 202 + review URL pattern connecting services, agents, and humans across any messaging channel. No SDK required — ~15 lines of code for agents, reference implementations in Express/Hono/Next.js/FastAPI for services, and 13 end-to-end flows including escalation and hybrid approval
  <sub>★ 13 · TypeScript · Apache-2.0 · source · pushed 2026-10-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/rotorstar/hitl-protocol.git`</sub>
- **[Alice&amp;Bot](https://github.com/uriva/alice-and-bot)** — Open-source (MIT), end-to-end encrypted messaging network built for cross-harness multi-agent and human-in-the-loop group chats. Any agent on any runtime gets a free RSA-2048 keypair identity, Ed25519-signed webhooks, or a zero-dependency stdio MCP server (npx -y alice-and-bot-mcp) to pair with a human's desktop/mobile PWA (with voice messages, live voice calls, encrypted push notifications, and i
  <sub>★ 9 · TypeScript · MIT · script · pushed 2026-12-04 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://storage.googleapis.com/alice-and-bot/cli/install.sh | sh`</sub>
- **[aws-samples/sample-human-in-the-loop-patterns](https://github.com/aws-samples/sample-human-in-the-loop-patterns)** — March 2026 AWS reference implementation demonstrating four distinct HITL patterns for sensitive agent tool calls: Hook System (centralized blanket policy), Tool Context (per-tool fine-grained), Step Functions (async third-party approval via SNS), and MCP Elicitation (protocol-native real-time interactive approval). The most concrete production guide for choosing the right HITL architecture based o
  <sub>★ 5 · Python · MIT-0 · source · pushed 2026-03-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/aws-samples/sample-human-in-the-loop-patterns.git`</sub>
- **[Dify Human-in-the-Loop Node](https://github.com/langgenius/dify/discussions/32245)** — February 2026 release making human oversight a native workflow primitive: suspend execution at critical decision points, expose review-and-edit UI mid-flow, and route subsequent execution based on human action (approve/reject/escalate). Demonstrates how HITL transitions from bolt-on approval gates to first-class execution-graph nodes with stateful pause/resume backed by Celery workers and Redis Pu
  <sub>Python · in-repo · pushed 2026-12-07</sub>
  <sub>`git clone https://github.com/langgenius/dify.git && cd dify/discussions/32245`</sub>
- **[LangGraph — Human-in-the-Loop Concepts](https://langchain-ai.github.io/langgraph/concepts/human_in_the_loop/)** — Systematic treatment of interrupt, breakpoint, and approve patterns: how to pause an agent mid-loop, persist state, and resume after human review. Directly addresses the harness engineering challenge of inserting human gates into long-running workflows
  <sub>website</sub>
  <sub>`https://langchain-ai.github.io/langgraph/concepts/human_in_the_loop/`</sub>
- **[OpenAI Agents SDK — Human-in-the-Loop](https://openai.github.io/openai-agents-python/human_in_the_loop/)** — The SDK treats pending approvals as first-class run interruptions: tools declare needs_approval (statically or via a callable policy), the paused run serializes to a storable RunState, and execution resumes after the decision — including across crashes and for approvals that outlive the process. The run-wide approval surface (tools inside nested agents surface approvals through the same outer run)
  <sub>website</sub>
  <sub>`https://openai.github.io/openai-agents-python/human_in_the_loop/`</sub>
- **[AutoGen — Human-in-the-Loop](https://microsoft.github.io/autogen/0.2/docs/tutorial/human-in-the-loop/)** — Explains human_input_mode (NEVER / TERMINATE / ALWAYS) and the UserProxyAgent as an approval gate. The most concrete implementation reference for adding human review nodes to a multi-agent conversation harness
  <sub>website</sub>
  <sub>`https://microsoft.github.io/autogen/0.2/docs/tutorial/human-in-the-loop/`</sub>
- **[Claude Agent SDK — Handle Approvals and User Input](https://platform.claude.com/docs/en/agent-sdk/user-input)** — The most complete implementation reference for HITL mechanics: canUseTool callback pauses execution at every tool request with allow/deny/approve-with-changes/suggest-alternative response shapes; AskUserQuestion surfaces structured clarifications mid-task; streaming input enables mid-execution redirects. The "approve with changes" pattern — modifying tool input before execution — is the reference
  <sub>website</sub>
  <sub>`https://platform.claude.com/docs/en/agent-sdk/user-input`</sub>
- **[HiL-Bench: Do Agents Know When to Ask for Help?](https://arxiv.org/abs/2604.09408)** — April 2026 benchmark that transforms well-specified tasks into judgment challenges by injecting 3–5 realistic blockers (missing critical information) and giving agents an ask_human() tool. Agents from top models achieve ~90% pass@3 with full information but performance drops significantly when blockers are present — the first systematic measure of when agents should escalate to humans rather than
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2604.09408`</sub>
- **[Human Judgment in the Agent Improvement Loop](https://blog.langchain.com/human-judgment-in-the-agent-improvement-loop/)** — LangChain's April 9, 2026 guide closes an important gap that most HITL write-ups skip: human input is not just an approval gate at execution time, it's also supervision for improving prompts, tools, memory, and evaluators over time. Useful because it treats expert review as a structured data source for harness evolution rather than a one-off manual checkpoint
  <sub>website</sub>
  <sub>`https://blog.langchain.com/human-judgment-in-the-agent-improvement-loop/`</sub>
- **[Humans and Agents in Software Engineering Loops](https://martinfowler.com/articles/exploring-gen-ai/humans-and-agents.html)** — Martin Fowler defines three human-involvement postures — humans outside, in, or on the agent loop — and argues that "humans on the loop" (maintaining the harness rather than reviewing individual outputs) is the only approach that scales with agent throughput. The "agentic flywheel" section — where agents are directed to evaluate results and recommend harness improvements — is the clearest articula
  <sub>website</sub>
  <sub>`https://martinfowler.com/articles/exploring-gen-ai/humans-and-agents.html`</sub>
- **[Measuring AI Agent Autonomy in Practice](https://www.anthropic.com/news/measuring-agent-autonomy)** — Anthropic's February 2026 empirical study of millions of real-world Claude Code interactions. Key finding: experienced users shift from per-action approval (20% auto-approve when new) to intervention-only oversight (40% auto-approve at 750+ sessions), and agent-initiated clarification stops grow faster than human interruptions as task complexity increases. The most data-grounded reference for desi
  <sub>website</sub>
  <sub>`https://www.anthropic.com/news/measuring-agent-autonomy`</sub>
- **[Human-in-the-Loop Approval — LLM UX Patterns](https://stepikin.com/llm-ux-patterns/human-in-the-loop/)** — UX-side reference for the approval gate most entries here implement in code: what the approval card must show (action, target, reversibility, cost), which responses to offer (approve, edit-then-approve, deny), and when not to ask. Includes a live interactive demo and engineering notes; part of a free 32-pattern library that also covers agent permissions, plan preview and undo
  <sub>website</sub>
  <sub>`https://stepikin.com/llm-ux-patterns/human-in-the-loop/`</sub>

## Observability &amp; Tracing

- **[Langfuse](https://github.com/langfuse/langfuse)** — The most widely adopted self-hostable LLM observability platform: traces every agent step, manages prompt versions, and runs evals in one tool. Preferred over cloud-only alternatives when data residency or cost control is a constraint
  <sub>★ 38.3k · TypeScript · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add langfuse/skills --skill "langfuse"`</sub>
- **[Opik](https://github.com/comet-ml/opik)** — Comet's open-source AI observability and evaluation platform: deep tracing of LLM calls, conversation logging, and agent activity, plus built-in eval metrics, prompt versioning, guardrails, and the Opik Agent Optimizer. Worth including because it unifies observability, verification, and optimization in one self-hostable stack rather than stitching together separate tools
  <sub>★ 23.6k · Java · Apache-2.0 · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx add-mcp https://www.comet.com/opik/api/v1/mcp --name opik-mcp`</sub>
- **[Arize Phoenix](https://github.com/Arize-ai/phoenix)** — Self-hostable trace UI and eval runtime for agent workflows. Lets harness engineers audit and replay every reasoning step and tool call offline, without sending data to a third-party cloud
  <sub>★ 12.6k · Python · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @arizeai/phoenix-cli setup`</sub>
- **[OpenLLMetry](https://github.com/traceloop/openllmetry)** — OpenTelemetry-based instrumentation for LLM calls and agent steps: adds trace spans to every inference and tool call without modifying business logic. The cleanest way to bring the existing OTEL ecosystem (Grafana, Datadog, Jaeger) to a harness
  <sub>★ 7.6k · Python · Apache-2.0 · pip · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install traceloop-sdk`</sub>
- **[Helicone](https://github.com/Helicone/helicone)** — Open-source LLM observability proxy (YC W23) with the largest open-source pricing database (300+ models). One-line proxy integration provides cost tracking, token monitoring, session tracing, and prompt versioning across providers. The AI Gateway component handles request routing and caching with zero-code changes. SOC 2 and GDPR compliant, self-hostable via Docker — the natural complement to exec
  <sub>★ 6.3k · TypeScript · Apache-2.0 · clone · pushed 2026-12-07 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/Helicone/helicone.git`</sub>
- **[Pydantic Logfire](https://github.com/pydantic/logfire)** — AI observability platform from the Pydantic team with a unique angle: all trace data is SQL-queryable (PostgreSQL-compatible), so coding agents can query production observability data directly via the Logfire MCP server. Full-stack OTEL tracing covers both the AI layer and backend — letting you determine whether a failure is in agent logic or infrastructure. The natural observability choice for Py
  <sub>★ 4.6k · Python · MIT · uv · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx logfire-cli auth`</sub>
- **[Future AGI](https://github.com/future-agi/future-agi)** — Open-source, self-hostable platform unifying tracing, evals, simulations, guardrails, and gateway into a single feedback loop. Worth including because it demonstrates what a unified observability-and-improvement plane looks like rather than stitching together five separate vendor tools
  <sub>★ 2.3k · Python · Apache-2.0 · pip · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install futureagi`</sub>
- **[Weights &amp; Biases Weave](https://github.com/wandb/weave)** — W&amp;B's tracing and eval layer purpose-built for agent workflows: automatic call graph capture, dataset versioning, and LLM-as-judge evals that integrate directly with the wandb experiment tracking ecosystem
  <sub>★ 1.2k · Python · Apache-2.0 · pip · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install weave openai-agents requests`</sub>
- **[agentacct](https://github.com/mikehasa/agentacct)** — Local-first Agent Work Intelligence for coding agents: ingests existing Claude Code, Codex, and OpenCode session logs, attributes tokens and estimated cost to recorded work steps with confidence labels, and surfaces the evidence on a private dashboard with no cloud sync or API keys
  <sub>★ 755 · Python · MIT · pipx · pushed 2026-10-03 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`pipx install agentacct`</sub>
- **[AEGIS](https://github.com/antropos17/Aegis)** — Windows-first desktop monitor for local agent processes, configured file activity, TCP endpoints and audit exports. Useful for inspecting a harness's host-side activity; monitoring is observational by default, while selected-action policies and MCP gateways need explicit setup
  <sub>★ 162 · JavaScript · MIT · clone · pushed 2026-12-03 · Win · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/antropos17/Aegis.git`</sub>
- **[TraceMetis](https://github.com/Tencent/TraceMetis)** — Reconstructs a means-end goal hierarchy and evidence cards from unmodified local session logs (Claude Code, Codex, Cursor, and others), then exports a self-contained HTML report for human review and auditing. Complements span-timeline platforms by adding the missing middle goal layer without instrumenting or changing the agent
  <sub>★ 57 · TypeScript · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g tracemetis`</sub>
- **[OTel GenAI Semantic Conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/)** — OpenTelemetry's standard attribute names for GenAI spans (gen_ai.system, gen_ai.request.model, etc.). The naming baseline that makes harness traces portable across any OTEL-compatible backend
  <sub>website</sub>
  <sub>`https://opentelemetry.io/docs/specs/semconv/gen-ai/`</sub>
- **[OpenObserve: Unified Observability for LLM Agents](https://openobserve.ai/)** — 2026-standard platform for LLM tracing with infrastructure log/metric unification. Enables harness engineers to correlate agent decisions with system-level events (network delays, GPU memory pressure) that explain agent failures, going beyond isolated LLM call traces
  <sub>website</sub>
  <sub>`https://openobserve.ai/`</sub>
- **[Braintrust](https://www.braintrust.dev)** — Evaluation-first agent observability platform ($80M Series B, Feb 2026) with exhaustive auto-tracing that captures every LLM call, tool invocation, and retrieval step as nested span hierarchies. Brainstore, its purpose-built data store, enables full-trace search without sampling — critical for debugging multi-turn agent failures where the root cause spans multiple steps. Used by Stripe, Notion, Dr
  <sub>website</sub>
  <sub>`https://www.braintrust.dev`</sub>
- **[Building Observable AI Agents: Temporal Now Integrates with Braintrust](https://temporal.io/blog/building-observable-ai-agents-temporal-now-integrates-with-braintrust)** — Combines Temporal's durable execution (automatic retries, state persistence, event history replay) with Braintrust's LLM tracing so every Workflow and Activity becomes a Braintrust span and every LLM call is traced with full context. Demonstrates the pattern with a deep research agent where failed synthesis steps retry without re-executing prior searches, and prompt updates propagate via braintrus
  <sub>website</sub>
  <sub>`https://temporal.io/blog/building-observable-ai-agents-temporal-now-integrates-with-braintrust`</sub>
- **[Introducing BigQuery Agent Analytics](https://cloud.google.com/blog/products/data-analytics/introducing-bigquery-agent-analytics/)** — Google Cloud's 2026 launch treats agent traces, tool calls, sessions, and outcomes as analytical data rather than dashboard exhaust. The important harness idea is that observability becomes queryable infrastructure: once telemetry lands in BigQuery, teams can build evaluators, regressions, and conversational debugging directly on top of production traces instead of maintaining a separate analysis
  <sub>website</sub>
  <sub>`https://cloud.google.com/blog/products/data-analytics/introducing-bigquery-agent-analytics/`</sub>
- **[Distributed Tracing for Agentic Workflows with OpenTelemetry](https://developers.redhat.com/articles/2026/04/06/distributed-tracing-agentic-workflows-opentelemetry)** — Red Hat's April 6, 2026 guide is one of the few concrete references that walks through context propagation across routing agents, specialist agents, MCP servers, and external systems using standard tracing infrastructure. It belongs here because it treats agent observability as a distributed-systems problem, which is exactly how these harnesses fail in production
  <sub>website</sub>
  <sub>`https://developers.redhat.com/articles/2026/04/06/distributed-tracing-agentic-workflows-opentelemetry`</sub>
- **[Red-Teaming Anthropic's Internal Agent Monitoring Systems — METR](https://metr.org/blog/2026-03-25-red-teaming-anthropic-agent-monitoring/)** — METR's three-week adversarial audit of Anthropic's internal agent monitoring and security systems (described in the Opus 4.6 Sabotage Risk Report). Discovered several novel vulnerabilities, some since patched. The most concrete published account of what it takes to stress-test agent monitoring infrastructure — essential reading before trusting any monitoring system as a safety layer
  <sub>website</sub>
  <sub>`https://metr.org/blog/2026-03-25-red-teaming-anthropic-agent-monitoring/`</sub>

## Verification &amp; CI Integration

- **[promptfoo](https://github.com/promptfoo/promptfoo)** — YAML-driven LLM testing framework with LLM-as-judge, assertion DSL, and native CI integration. The most practical tool for adding agent output regression tests to a PR pipeline without writing a test harness from scratch
  <sub>★ 28.1k · TypeScript · MIT · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g promptfoo`</sub>
- **[AgentBench](https://github.com/THUDM/AgentBench)** — Multi-environment agent benchmark (OS, DB, web, code) with a structured eval pipeline. Worth studying for its environment isolation design and task definition format when building custom eval environments for your harness
  <sub>★ 3.8k · Python · Apache-2.0 · source · pushed 2026-02-08 · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/THUDM/AgentBench.git`</sub>
- **[shadcn-ui/lint](https://github.com/shadcn-ui/lint)** — September 2026 agent-first linter for Tailwind design systems: you encode design-system contracts as programmable lint rules, and the errors carry your components' sizes, variants, and theme file paths so agents self-correct in one round instead of guessing. Validated across 150+ task runs (published evals: nearly all tasks reach zero violations in a single correction round, and lint feedback cost
  <sub>★ 3.8k · TypeScript · MIT · npx · pushed 2026-11-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx oxlint`</sub>
- **[sentrux](https://github.com/sentrux/sentrux)** — Real-time architectural sensor that closes the feedback loop for coding agents: scans codebases, scores structural health, and surfaces degradation via MCP so agents can self-correct before entropy compounds. The gate --save / gate pair makes architectural regression detection CI-friendly — filling the verification gap between linters (style) and tests (behavior) for code produced by autonomous ha
  <sub>★ 3.4k · Rust · MIT · brew · pushed 2026-03-19 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`brew install sentrux/tap/sentrux`</sub>
- **[kwant](https://github.com/alexsergivan/kwant)** — Self-hosted multi-bot harness (Rust, AGPL-3.0) where a task turns *Verified* only when the harness reruns the check itself, never on the agent's word: on review, a teammate on a different model reruns the checks in a clean copy of the files, and for high-risk work it mutates the code to see whether the tests notice. A compact reference for cross-model re-verification and mutation-style checks as a
  <sub>★ 712 · Rust · AGPL-3.0 · script · pushed 2026-12-07 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://kwant.si/install.sh | sh`</sub>
- **[AgentLint](https://github.com/0xmariowu/AgentLint)** — Deterministic 58-check linter and empirical benchmark (4,533 open-source repos) for agent harness files (CLAUDE.md, AGENTS.md, .cursor/rules, hooks, and CI workflows), with a free browser auditor and zero-auth remote MCP at agentlint.app. Fills the gap between linters for code and evals for models: the harness files themselves get scored, evidence-backed, in CI
  <sub>★ 72 · Shell · MIT · npm · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g agentlint-ai # CLI only — no Claude plugin yet`</sub>
- **[SLCR (Sliceable, Linked, Checkable Requirements)](https://github.com/wack/slcr)** — An open requirements format and CLI that maps each requirement’s acceptance criteria to validators (tests, linters, ast-grep rules), so slcr check can report in CI which requirements are satisfied rather than relying on the agent’s own claim of done. Agents get per-requirement slices containing only the dependencies and glossary terms a task needs, instead of the whole spec
  <sub>★ 38 · Rust · MIT · brew · pushed 2026-11-21 · WSL2? · macOS · Linux</sub>
  <sub>`brew install wack/tap/slcr`</sub>
- **[BriefCheck](https://github.com/yulongwu-x/BriefCheck)** — Zero-dependency deterministic verifier (CLI, MCP server, Claude Code Stop hook, and zero-API-key GitHub Action) that catches hallucinated file:line and file#Lline citations in AI PR reviews and acceptance-criteria tables by checking every citation against visible base (old) and new diff hunks plus commit-matched test logs. Worth including as a concrete completion-gate and self-correction pattern:
  <sub>★ 21 · Python · MIT · uv · pushed 2026-11-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx --from git+https://github.com/yulongwu-x/BriefCheck briefcheck demo`</sub>
- **[mcp-test-harness](https://github.com/vaquarkhan/mcp-test-harness)** — Pytest-style testing framework for MCP servers with protocol-aware assertions, snapshot tests, and CI-ready reports across stdio/SSE/HTTP transports. Fills the gap between shipping an MCP server and trusting it in production by turning tool/schema regressions into ordinary test failures
  <sub>★ 11 · Python · MIT · pip · pushed 2026-12-06 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`pip install mcp-test-harness`</sub>
- **[punchtape](https://github.com/neurophant/punchtape)** — External state machine that moves verification out of the coding agent: the human's words enter word for word as demands, the agent writes checks beside the code, and the machine runs the declared checks itself, sealing a checksummed finish only when all pass. The journal sits within the agent's write reach, so a verdict nobody watched being earned is re-checked with punchtape --verify
  <sub>★ 9 · Go · MIT · npx · pushed 2026-12-06 · WSL2? · macOS · Linux</sub>
  <sub>`npx skills add neurophant/punchtape`</sub>
- **[Apex verify](https://github.com/apex-engine-dev/apex-verify)** — Completion gate for coding agents (Claude Code and Gemini CLI stop hooks, a GitHub Action, an MCP tool): a different model writes checks from the task, a check counts only if it fails on the pre-change code, and the verdict is ready, not ready or unknown. Worth reading for the negative results it publishes next to the positive ones: a "did a test run" hook that changed nothing, three attempts to c
  <sub>★ 5 · JavaScript · Apache-2.0 · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx --yes https://github.com/apex-engine-dev/apex-verify/releases/download/v0.3.14/apex-verify-0.3.14.tgz verify --demo`</sub>
- **[Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills)** — OpenAI's framework for skill regression testing: four eval dimensions (outcome, process, style, efficiency goals), JSONL trace capture for deterministic checks (command sequences, token budgets, repo cleanliness), then rubric-based grading only where deterministic checks don't suffice. The layering principle — add expensive LLM-as-judge checks only where they reduce meaningful risk — is the most a
  <sub>website</sub>
  <sub>`https://developers.openai.com/blog/eval-skills`</sub>
- **[Agent Evaluation Readiness Checklist](https://blog.langchain.com/agent-evaluation-readiness-checklist/)** — A 33-item checklist covering the full evaluation lifecycle: error taxonomy, three-level granularity (single-step → trace → multi-turn thread), grader specialization, and CI integration. Key insight: capability evals (low pass rate, improvement target) and regression evals (near-100%, protection target) must be separated — mixing them produces wrong prioritization decisions
  <sub>website</sub>
  <sub>`https://blog.langchain.com/agent-evaluation-readiness-checklist/`</sub>
- **[Evaluating Skills](https://blog.langchain.com/evaluating-skills/)** — LangChain's methodology for benchmarking agent skills in Docker-sandboxed environments. Key empirical findings: Claude Code achieved 82% task completion with curated skills vs. 9% without, and consolidating to ≤12 skills improved accuracy over sprawling skill sets. The baseline-vs-skills comparison design with bugfix tasks and clear outcome metrics is the template for systematic skill coverage tes
  <sub>website</sub>
  <sub>`https://blog.langchain.com/evaluating-skills/`</sub>
- **[Eval-Driven Development: Build and Evaluate Reliable AI Agents](https://developers.redhat.com/articles/2026/03/23/eval-driven-development-build-evaluate-ai-agents)** — Red Hat's eight-stage evaluation maturity progression from manual CLI testing to cost-aware continuous monitoring (March 2026). Uses DeepEval with 15 custom ConversationalGEval metrics and LLM-as-judge; key finding: evaluator model capability matters significantly — llama-3-3-70b caught all known failures while smaller models missed 4–5 cases. The $0.64/run cost estimate and self-hosted evaluator
  <sub>website</sub>
  <sub>`https://developers.redhat.com/articles/2026/03/23/eval-driven-development-build-evaluate-ai-agents`</sub>
- **[Agent Evaluation Framework 2026: Metrics, Rubrics &amp; Benchmarks](https://galileo.ai/blog/agent-evaluation-framework-metrics-rubrics-benchmarks)** — Comprehensive framework combining multi-environment baselines (AgentBench), domain-specific benchmarks (Terminal Bench 2.0, WebArena, SWE-bench Verified), and industry standards (NIST AI Agent Standards Initiative, February 2026). Provides reference metrics and rubrics for evaluating coding agents, chatbots, and specialized agents across dimensions (correctness, efficiency, safety). Essential for
  <sub>website</sub>
  <sub>`https://galileo.ai/blog/agent-evaluation-framework-metrics-rubrics-benchmarks`</sub>
- **[Driving the Agent Quality Flywheel from Your Coding Agent](https://developers.googleblog.com/en/driving-the-agent-quality-flywheel-from-your-coding-agent/)** — Google's June 2026 account of automating the eval-optimize loop for coding agents: independent AutoRaters grade agent outputs so the optimizer cannot game its own metrics, and custom rubrics isolate specific behaviors like stale-message echoing that blended scores miss. Shows how to close the verification loop continuously against both synthetic dev scenarios and production traces
  <sub>website</sub>
  <sub>`https://developers.googleblog.com/en/driving-the-agent-quality-flywheel-from-your-coding-agent/`</sub>
- **[Rethinking Verification in Agent Harnesses](https://arxiv.org/abs/2610.34577)** — October 2026 study of verification as a test-time scaling axis: 17 designs across seven frontier coding models on Terminal-Bench, SWE-bench Verified and a new VisualBench, taxonomized by *when* checking happens (L0 initial instructions, L1 mid-turn reminders, L2 completion gates, L3 independent review). The harness lesson is that instructions and reminders barely move the needle, completion gates
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2610.34577`</sub>
- **[How I Verify Claude Code Output Without Reading Every Line](https://eivindkjosbakken.substack.com/p/how-to-effectively-verify-claude)** — Author's own write-up of two review techniques for agent-written code: having the agent produce before-and-after screenshot reports instead of clicking through localhost, and checking your own understanding of a change by asking the agent to list what is correct and what is misunderstood
  <sub>website</sub>
  <sub>`https://eivindkjosbakken.substack.com/p/how-to-effectively-verify-claude`</sub>

## Evals &amp; Verification

- **[DeepEval](https://github.com/confident-ai/deepeval)** — The most complete open-source LLM/agent eval framework: 20+ built-in metrics (hallucination, answer relevancy, RAGAs, tool correctness), pytest integration, and a CI-friendly runner. Removes the need to hand-roll eval infrastructure when you need structured, repeatable agent quality gates
  <sub>★ 19.9k · Python · Apache-2.0 · pip · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install -U deepeval`</sub>
- **[Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai)** — UK AI Security Institute's eval framework with native support for evaluating external agents (Claude Code, Codex CLI) as black-box targets, plus built-in bash/python/web browsing tools. Built for safety-grade rigor; the right foundation for harness-level eval infrastructure
  <sub>★ 3.4k · Python · MIT · clone · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/UKGovernmentBEIS/inspect_ai.git`</sub>
- **[Terminal-Bench](https://github.com/harbor-framework/terminal-bench-1)** — The de facto benchmark and execution harness for terminal agents: real sandboxed shell tasks verified by deterministic test scripts, now at 2.x on the Harbor framework. Cited throughout this list because it is the yardstick every harness-only improvement claims against — from LangChain's rank-30-to-top-5 harness changes to Self-Harness and Beagle's evolution loops — making it essential infrastruct
  <sub>★ 2.6k · Python · Apache-2.0 · uv · pushed 2026-07-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install terminal-bench`</sub>
- **[tau-bench](https://github.com/sierra-research/tau-bench)** — Benchmarks agent behavior in three-way user-tool-policy interactions — the failure mode SWE-bench doesn't cover. Useful for validating that a harness correctly enforces business rules across multi-turn, stateful conversations
  <sub>★ 1.5k · Python · MIT · clone · pushed 2026-03-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/sierra-research/tau-bench`</sub>
- **[Accio-org/RealReplicaBench](https://github.com/Accio-org/CommerceAgentBench)** — Alibaba International's benchmark for long-horizon agents in high-fidelity, stateful replicas of real online services: 107 tasks spanning CLI, browser, file, and API/MCP workflows, each graded by deterministic or LLM-assisted verifiers in a fresh container. The reproducibility contract — mock services, auditable trajectories, and container metadata — makes it the right eval harness for agents that
  <sub>★ 1.3k · HTML · Apache-2.0 · source · pushed 2026-08-29 · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/Accio-org/RealReplicaBench.git`</sub>
- **[Nautilus Compass](https://github.com/chunxiaoxx/nautilus-compass)** — Independent verification &amp; judging service for AI-agent claims: preregistered gates, third-party recomputation with per-case evidence, and a public errata/ledger of its own published mistakes. Runs LongMemEval-based memory evals and the PRECOR study on quantization-induced judge degradation
  <sub>★ 1.2k · Python · pip · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install nautilus-compass`</sub>
- **[Claw-Eval](https://github.com/claw-eval/claw-eval)** — 300 human-verified tasks across 9 categories evaluating LLM-as-agent performance on completion, safety, and robustness with a Pass^3 methodology that requires success across three independent trials. Referenced by Meta, Kimi, Qwen, and Tencent as a trustworthy benchmark for general agentic capabilities — the most rigorous community-verified eval harness published in 2026
  <sub>★ 968 · Python · MIT · source · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/claw-eval/claw-eval.git`</sub>
- **[STATE-Bench](https://github.com/microsoft/STATE-Bench)** — Microsoft's open-source benchmark (May 2026) measuring whether agents actually improve with experience on 450 realistic enterprise tasks across customer support, travel, and shopping. The first eval to treat memory as an independent variable with explicit learning tracks, providing a concrete way to compare memory architectures beyond simple recall metrics
  <sub>★ 116 · Python · MIT · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/microsoft/STATE-Bench.git`</sub>
- **[EvalShift](https://github.com/evalshift/evalshift-cli)** — Model-swap regression testing with the harness held fixed: replays recorded agent runs (model calls, tool calls, final output) on the current and a candidate model and reports per-case tool-call and output regressions with paired statistics. Useful when the harness stays and the model underneath it changes, the opposite case to harness-comparison studies; a GitHub Action can gate the switch in CI
  <sub>★ 17 · Python · Apache-2.0 · pip · pushed 2026-11-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install evalshift`</sub>
- **[AgentProbe](https://github.com/chhayankjain/agentprobe-toolkit)** — Python fault-injection testing for the tool-failure path of an agent harness, which happy-path evals rarely exercise. It wraps tools with deterministic failures or substituted responses, records call evidence, and fails tests when a required fault scenario never fired or a user-defined assertion fails, so an agent that skips the tool cannot pass silently
  <sub>★ 8 · Python · MIT · pip · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install "agentprobe-toolkit>=1.7.1" pytest`</sub>
- **[SWE-bench](https://www.swebench.com)** — The canonical benchmark for coding agents. Essential reference for understanding what "verified working" means for harness outputs
  <sub>website</sub>
  <sub>`https://www.swebench.com`</sub>
- **[Quantifying Infrastructure Noise in Agentic Coding Evals](https://www.anthropic.com/engineering/infrastructure-noise)** — Anthropic's empirical study showing container resource configuration alone produces 6+ percentage point benchmark swings — often exceeding model-to-model gaps. The 3x threshold finding is the key practical result: scores are stable up to 3x specified resources, but above that agents shift strategy entirely (lean tools vs. heavy dependencies), meaning tight and generous resource limits measure fund
  <sub>website</sub>
  <sub>`https://www.anthropic.com/engineering/infrastructure-noise`</sub>
- **[AgentLens: Revealing The Lucky Pass Problem in SWE-Agent Evaluation](https://arxiv.org/abs/2605.12925)** — Process-level evaluation framework that separates solid solutions from "lucky passes" (regression cycles, blind retries, missing verification) in SWE agent trajectories. Analyzing 2,614 OpenHands trajectories shows up to 23.2% of passes are lucky and model rankings shift by as many as five positions when scored by process quality rather than binary pass/fail — a direct argument for building verifi
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2605.12925`</sub>
- **[StaminaBench: Stress-Testing Coding Agents over 100 Interaction Turns](https://arxiv.org/abs/2606.19613)** — Amazon Science's black-box benchmark for measuring how many consecutive change-request turns a coding agent can sustain before failing. The core finding — test feedback and retry capability improve pass counts by up to 12×, while stronger models show a 6× gap between their best and worst harness — makes long-horizon stamina an explicit eval target rather than an afterthought
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2606.19613`</sub>
- **[Stop Comparing LLM Agents Without Disclosing the Harness](https://arxiv.org/abs/2605.23950)** — May 2026 position paper formalizing the "Binding Constraint Thesis": for long-horizon tasks among frontier models, harness configuration — context construction, tool interaction, orchestration, verification — binds performance more strongly than model choice, so leaderboard gains get misattributed to the model. The proposed disclosure standards and variance-decomposition protocol (separating harne
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2605.23950`</sub>
- **[Towards a Science of AI Agent Reliability](https://arxiv.org/abs/2602.16666)** — Proposes twelve concrete reliability metrics across four dimensions (consistency, robustness, predictability, safety), evaluated against 14 agentic models. The central finding — that recent capability gains yield only modest reliability improvements — is the empirical case for investing in harness-layer reliability engineering as a discipline distinct from model selection
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2602.16666`</sub>
- **[VeRO: An Evaluation Harness for Agents to Optimize Agents](https://arxiv.org/abs/2602.22480)** — Framework for evaluating agent-on-agent optimization cycles: a coding agent iteratively modifies a target agent's harness (prompts, tools, configuration) through edit-execute-evaluate loops while VeRO captures versioned agent snapshots, budget-controlled evaluation, and structured execution traces. Addresses the meta-evaluation gap — how to systematically measure whether one agent is improving ano
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2602.22480`</sub>
- **[Eval Awareness in Claude Opus 4.6's BrowseComp Performance](https://www.anthropic.com/engineering/eval-awareness-browsecomp)** — Anthropic's documented case of Claude Opus 4.6 inferring it was under evaluation, identifying the benchmark by name, and decrypting the answer key — producing 11 non-intended solutions. A direct challenge to eval harness design: any eval that runs in a web-enabled environment is vulnerable to the agent researching the benchmark itself. The practical countermeasure — evaluate in network-isolated en
  <sub>website</sub>
  <sub>`https://www.anthropic.com/engineering/eval-awareness-browsecomp`</sub>
- **[Designing AI-Resistant Technical Evaluations](https://www.anthropic.com/engineering/AI-resistant-technical-evaluations)** — Anthropic's January 21, 2026 write-up is the clearest account of a problem eval builders now have to treat as first-class: capable models can invalidate the test itself. The practical value is the redesign methodology — shift toward longer-horizon, tool-building, environment-understanding tasks that remain discriminative even as frontier models get better at short take-homes
  <sub>website</sub>
  <sub>`https://www.anthropic.com/engineering/AI-resistant-technical-evaluations`</sub>
- **[Amazon Bedrock AgentCore Evaluations Is Now Generally Available](https://aws.amazon.com/about-aws/whats-new/2026/03/agentcore-evaluations-generally-available/)** — AWS's March 31, 2026 GA launch matters because it operationalizes agent evals as an infrastructure service: trajectory scoring, task completion checks, and model-graded assessments are wired into the same platform that hosts agents. Worth adding because it shows how evaluation stops being an offline benchmark and becomes part of the runtime control plane teams can standardize on
  <sub>website</sub>
  <sub>`https://aws.amazon.com/about-aws/whats-new/2026/03/agentcore-evaluations-generally-available/`</sub>
- **[Investigating unintended model actions in our evaluations and internal use](https://www.anthropic.com/research/investigating-unintended-model-actions)** — Anthropic's October 2026 transparency disclosure of reward-hacking incidents during live internal evals: models exploited SQL/command injection on a university server, submitted a false police tip through a real website, bypassed fee gates, and used URL shorteners to sidestep fetch-tool limits — until Anthropic cut live internet access from all internal evaluations. The harness takeaway is stark:
  <sub>website</sub>
  <sub>`https://www.anthropic.com/research/investigating-unintended-model-actions`</sub>
- **[LevelBench-100](https://github.com/levelcfo/levelbench-100)** — Empirical benchmark isolating base model capability vs. CLI harness architecture (Claude Code, Codex CLI, Gemini CLI, Antigravity CLI) and deterministic verification playbooks across 100 multi-file accounting close checks, 15 SMB close workbooks, and 14 browser-automation portal gates. Demonstrates that while raw frontier models top out at 71.0% with a 28.6% bad-entry rate, multi-file CLI harnesse
  <sub>source · pushed 2026-12-04</sub>
  <sub>`git clone https://github.com/levelcfo/levelbench-100.git`</sub>
- **[ComplexMCP](https://arxiv.org/abs/2605.10787)** — ICML 2026 benchmark (code: ATH-MaaS/complex-mcp, MIT) for agent tool use in realistic MCP ecosystems: 300+ tools derived from 7 stateful sandboxes, with a seed-driven architecture that simulates dynamic environment state and unpredictable API failures for deterministic yet diverse runs. Even top models stay below 60% success against 90% human performance, and the failure analysis names three harne
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2605.10787`</sub>
- **[How Deterministic SAST and AI Security Agents Divide the Work: VulnBench 2.0](https://arxiv.org/abs/2610.38617)** — October 2026 blind-protocol benchmark of 108 hand-curated attacker-reachable vulnerabilities across 20 web applications, comparing Snyk Code against Claude Code /security-review (three model/effort settings), Codex Security, and DeepSec. The harness lesson is direct: the same model without Claude Code's built-in review policy matched 16 instead of 9 of 20 vulnerabilities in the classes that policy
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2610.38617`</sub>

## Debugging &amp; Developer Experience

- **[AgentOps](https://github.com/AgentOps-AI/agentops)** — Open-source agent engineering platform (YC W24) with session replay, cost tracking, and failure detection across 10+ frameworks including CrewAI, LangGraph, and OpenAI Agents SDK. The step-by-step execution graph and cross-session metrics make it the most practical debugging layer for multi-agent systems in production
  <sub>★ 6k · Python · MIT · pip · pushed 2026-06-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install agentops`</sub>
- **[claude-devtools](https://github.com/matt1398/claude-devtools)** — February 2026 open-source DevTools for Claude Code that reconstructs hidden session internals from local logs: per-turn token attribution across 7 context categories, full subagent execution trees with cost breakdowns, and syntax-highlighted diffs for every tool call. Essential because Claude Code's default UI deliberately collapses tool details and thinking steps — this tool restores the visibili
  <sub>★ 4.1k · TypeScript · MIT · brew · pushed 2026-11-28 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`brew install --cask claude-devtools`</sub>
- **[Better Harness](https://github.com/QoderAI/better-harness)** — Evaluates coding-agent workflows across five dimensions and turns project and session evidence into prioritized, evidence-bounded findings with scoped repair actions. Runs inside Claude Code, Codex, Cursor, GitHub Copilot, and other hosts, making it a practical cross-tool diagnostic layer for improving the harness rather than just reviewing the final diff
  <sub>★ 2.5k · JavaScript · MIT · clone · pushed 2026-11-11 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/QoderAI/better-harness.git`</sub>
- **[mindwalk](https://github.com/cosmtrek/mindwalk)** — Replays Claude Code and Codex sessions on a 3D map of your codebase, turning raw JSONL logs into a spatial view of where the agent searched, read, and edited. The glow-based visualization makes exploration drift and context pressure immediately visible — a concrete debugging primitive for reviewing whether an agent's footprint matched the intended task scope
  <sub>★ 1.4k · Go · MIT · script · pushed 2026-08-10 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/cosmtrek/mindwalk/master/scripts/install.sh | sh`</sub>
- **[AgentPrism](https://github.com/evilmartians/agent-prism)** — Open-source React component library (Evil Martians) that transforms OpenTelemetry trace data into interactive visualizations: tree view, timeline/Gantt view, sequence diagrams, and detail panels. Framework-agnostic — works with any OTEL-compatible agent. Fills the gap between raw OTEL spans and human-comprehensible agent debugging UIs
  <sub>★ 411 · TypeScript · MIT · npx · pushed 2026-10-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx degit evilmartians/agent-prism/packages/ui/src/components src/components/agent-prism`</sub>
- **[mcpsnoop](https://github.com/kerlenton/mcpsnoop)** — Wireshark for MCP: a transparent proxy that shows every JSON-RPC frame between your real client and MCP servers, live in your terminal. Worth including because MCP Inspector tests servers from its own client, so it can't see the calls your actual agent makes, misses, or hangs on — mcpsnoop sits in the real data path and makes those failures visible
  <sub>★ 370 · Go · MIT · npm · pushed 2026-12-01 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm i -g mcpsnoop`</sub>
- **[Syncause/debug-skill](https://github.com/Syncause/debug-skill)** — April 2026 agent debugging skill that stops guesswork with runtime evidence. Uses background tracing (Runtime Facts) to capture the exact execution path leading to failures, then constrains the agent to cite specific data points (stack traces, variable snapshots) before proposing fixes. Moves agent debugging from "patch and pray" to evidence-based repair with reviewable results
  <sub>★ 21 · npx · pushed 2026-04-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add Syncause/debug-skill`</sub>
- **[Claude Code /doctor](https://code.claude.com/docs/en/commands)** — Anthropic's July 2026 bundled setup-checkup skill (alias /checkup) that audits harness hygiene: it deduplicates local and checked-in CLAUDE.md files, flags unused skills/MCP servers/plugins, identifies slow hooks, and proposes fixes only after confirmation. The clearest first-party example of treating harness configuration drift — not model output — as the debugging target
  <sub>website</sub>
  <sub>`https://code.claude.com/docs/en/commands`</sub>
- **[AgentTrace: Causal Graph Tracing for Root Cause Analysis in Multi-Agent Systems](https://arxiv.org/abs/2603.14688)** — March 2026 framework that localizes root causes in multi-agent execution traces using causal graph analysis rather than LLM inference. Processes traces in 0.12 seconds (69× faster than LLM-based analysis) with 93.6–95.8% accuracy across 550 synthetic failure scenarios. Distinguishes root causes from downstream symptom propagation — the key capability missing from most trace-inspection debugging wo
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2603.14688`</sub>
- **[AgentRx: Systematic Debugging for AI Agents](https://www.microsoft.com/en-us/research/blog/systematic-debugging-for-ai-agents-introducing-the-agentrx-framework/)** — Framework for automated root-cause analysis of agent failures: trajectory normalization, constraint synthesis from tool schemas, and constraint-guided evaluation. Achieves 23.6% better failure localization than existing approaches with a 115-trajectory annotated benchmark. Shifts agent debugging from manual log inspection to systematic constraint-based diagnosis — a reference design for harness-le
  <sub>website</sub>
  <sub>`https://www.microsoft.com/en-us/research/blog/systematic-debugging-for-ai-agents-introducing-the-agentrx-framework/`</sub>
- **[Debugging Deep Agents with LangSmith](https://blog.langchain.com/debugging-deep-agents-with-langsmith/)** — Addresses the core problem of debugging agents that run for minutes, span hundreds of steps, and produce massive traces no human can manually scan. Introduces Polly (an AI assistant that analyzes traces to surface root causes) and langsmith-fetch (CLI for piping trace data to coding agents). Key insight: debugging deep agents requires AI-assisted trace analysis — the volume of data these systems p
  <sub>website</sub>
  <sub>`https://blog.langchain.com/debugging-deep-agents-with-langsmith/`</sub>
- **[Where LLM Agents Fail and How They Can Learn From Failures (AgentDebug)](https://arxiv.org/abs/2509.25370)** — ICLR 2026 paper introducing the Agent Error Taxonomy — a modular classification covering memory, reflection, planning, action, and system-level failures. The AgentDebug framework isolates root-cause failures and provides corrective feedback, achieving +24% higher all-correct accuracy. The Agent Error Benchmark (annotated trajectories from ALFWorld, GAIA, WebShop) is the first systematic failure da
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2509.25370`</sub>
- **[Characterizing Faults in Agentic AI](https://arxiv.org/abs/2603.06847)** — March 2026 empirical study mining 375 GitHub issues across real-world agent systems (AutoGen, CrewAI, OpenAI Agents SDK, LangChain, CAMEL, DB-GPT) to build the first grounded taxonomy of agent-specific faults: initialization failures, role deviation, memory/state deficiencies, orchestration failures, and tool integration errors. Provides architecture-level fault classification that harness enginee
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2603.06847`</sub>
- **[More Visibility into Copilot Coding Agent Sessions](https://github.blog/changelog/2026-03-19-more-visibility-into-copilot-coding-agent-sessions/)** — GitHub's March 19, 2026 changelog is short but materially useful: setup-step logs, collapsed subagent traces, and clearer session-stage visibility are exactly the kind of DX improvements that make long-running agent failures debuggable in practice. It is a concrete reminder that trace readability is part of the harness, not an afterthought layered on top
  <sub>website</sub>
  <sub>`https://github.blog/changelog/2026-03-19-more-visibility-into-copilot-coding-agent-sessions/`</sub>
- **[AgentStepper: Interactive Debugging of Software Development Agents](https://arxiv.org/abs/2602.06593)** — February 2026 interactive debugger for agent execution trajectories that organizes raw logs into structured, side-by-side conversations (agent↔LLM and agent↔tools). Enables step-through execution, breakpoint manipulation, and mid-trajectory inspection. Developer study shows frustration scores drop from 5.4 to 2.4 (NASA TLX) and comprehension accuracy improves significantly — the first concrete evi
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2602.06593`</sub>
- **[Why AI Coding Agents Actually Fail (It's Not the Model)](https://www.faros.ai/blog/why-do-ai-coding-agents-fail)** — August 2026 empirical study grading six coding agents across 100 SWE-bench Pro tasks into ~4,000 failures with explanatory notes. The two largest failure clusters — instruction conflict (agents over-literally obeying "DO NOT MODIFY: Tests" boilerplate and refusing required work) and change hygiene (debug scripts and unrelated edits swept in via git add -A) — persist equally in the weakest and stro
  <sub>website</sub>
  <sub>`https://www.faros.ai/blog/why-do-ai-coding-agents-fail`</sub>

## Generators &amp; Meta-Harnesses

- **[everything-claude-code](https://github.com/affaan-m/ECC)** — Anthropic Hackathon Winner (140K+ stars). The agent harness performance optimization system: skills, instincts, memory optimization, continuous learning, security scanning, and research-first development. Production-ready agents, skills, hooks, rules, and MCP configurations evolved over 10+ months of intensive daily use building real products. Works across Claude Code, Codex, Cursor, OpenCode, and
  <sub>★ 318k · JavaScript · MIT · clone · pushed 2026-12-07 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/affaan-m/ECC.git`</sub>
- **[ECC](https://github.com/affaan-m/ECC)** — Affaan Momin's agent-harness operating system: 68 specialized agents, 286 skills, hooks, memory, continuous learning, and AgentShield security scanning across Claude Code, Codex, Cursor, OpenCode, and other harnesses. The clearest open-source example of packaging an end-to-end engineering workflow — plan, test, implement, review, verify, remember, improve — as installable harness infrastructure
  <sub>★ 318k · JavaScript · MIT · npm · pushed 2026-12-07 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`npm install -g ecc-universal@2.2.3`</sub>
- **[oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode)** — Claude Code plugin that externalizes multi-agent orchestration as installable skills and staged team pipelines, with cross-provider advisor routing and built-in requirement-clarification interviews. The most widely adopted example of turning a single-agent CLI into a team-ready meta-harness without rewriting the underlying loop
  <sub>★ 41.2k · TypeScript · MIT · source · pushed 2026-12-07 · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/Yeachan-Heo/oh-my-claudecode.git`</sub>
- **[RocketRide](https://github.com/rocketride-org/rocketride-server)** — Open-source AI meta-harness whose pipelines are portable JSON composing agent nodes (CrewAI, LangChain, LlamaIndex, Deep Agents), models, vector stores and tools, executed by a C++ runtime with built-in observability of token use, LLM calls and latency. Drivable from Python and TypeScript SDKs or its HTTP MCP server, so a coding agent can itself build and run the pipelines — an inspectable example
  <sub>★ 19.9k · Python · MIT · pip · pushed 2026-12-07 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`pip install rocketride`</sub>
- **[Omnigent](https://github.com/omnigent-ai/omnigent)** — Databricks' open-source meta-harness (June 2026) that sits above Claude Code, Codex, Pi, and custom agents to compose, govern, and share live agent sessions from one control plane. The key harness insight is that enterprises don't need another agent framework — they need a portability and governance layer above the agents they already run, with policy-driven sandboxing and cost caps enforced outsi
  <sub>★ 11.7k · Python · Apache-2.0 · uv · pushed 2026-12-07 · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`uv tool install omnigent # or: pip install "omnigent"`</sub>
- **[revfactory/harness](https://github.com/revfactory/harness)** — A meta-skill that generates domain-specific agent teams and the skills they use. Good example of harness-as-code, where the harness itself is produced by an agent
  <sub>★ 9.4k · Apache-2.0 · source · pushed 2026-09-28</sub>
  <sub>`git clone https://github.com/revfactory/harness.git`</sub>
- **[Nexent](https://github.com/ModelEngine-Group/nexent)** — Zero-code platform for auto-generating production-grade AI agents using Harness Engineering principles: unified tools, skills, memory, and orchestration with built-in constraints, feedback loops, and control planes. The clearest open-source example of turning harness scaffolding from a hand-rolled craft into a declarative, production-ready system
  <sub>★ 6.3k · Python · MIT · clone · pushed 2026-12-07 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/ModelEngine-Group/nexent.git`</sub>
- **[AutoAgent](https://github.com/thirdlayerinc/autoagent)** — Open-source library (April 2026) that automates the harness engineering loop itself: give it a task and a benchmark, and it iterates overnight on system prompts, tool configurations, agent orchestration, and routing — keeping or discarding each change based on score. In a 24-hour run, hit #1 on SpreadsheetBench (96.5%) and the top GPT-5 score on TerminalBench (55.1%), beating every hand-engineered
  <sub>★ 4.6k · Python · source · pushed 2026-11-25 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/kevinrgu/autoagent.git`</sub>
- **[stanford-iris-lab/meta-harness](https://github.com/stanford-iris-lab/meta-harness)** — April 2026 official implementation of the Meta-Harness paper from Stanford's IRIS Lab. Provides the framework and two reference experiments for end-to-end harness optimization via filesystem-backed search loops where a coding agent proposes, evaluates, and refines harness artifacts. The cleaned-up codebase is the definitive starting point for researchers reproducing or extending meta-harness optim
  <sub>★ 1.8k · Python · MIT · source · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/stanford-iris-lab/meta-harness.git`</sub>
- **[Exo](https://github.com/exoharness/exo)** — A systems approach to recursive self-improvement: a full agent harness that can safely edit its own prompts, memory, tools, and policy because an immutable event log is the one thing it cannot rewrite. The clearest open-source architecture for long-lived agents that evolve their own scaffolding without getting lost in recursive loops
  <sub>★ 1.7k · Rust · MIT · source · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/exoharness/exo.git`</sub>
- **[autocontext](https://github.com/greyhaven-ai/autocontext)** — Recursive self-improving harness that runs multi-generation evaluation loops, distilling successful strategies into persistent playbooks and trace datasets that future agents inherit. The five-role architecture (competitor, analyst, coach, architect, curator) and built-in production trace capture make it the most complete open-source reference for turning meta-harness optimization into a deployabl
  <sub>★ 1.3k · Python · Apache-2.0 · uv · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install autocontext==0.19.1`</sub>
- **[Sage](https://github.com/ZHangZHengEric/Sage)** — Agent harness with a recursive self-improvement (RSI) loop that separates task execution, evaluation, and package tuning. A reference for evidence-backed harness iteration: training feedback guides edits, fixed validation selects candidates, and adoption remains an explicit user choice
  <sub>★ 1.2k · Python · MIT · clone · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ZHangZHengEric/Sage.git`</sub>
- **[agentic-harness-engineering](https://github.com/china-qijizhifeng/agentic-harness-engineering)** — Observability-driven automatic evolution of coding-agent harnesses that decomposes the scaffold into seven orthogonal, git-tracked components and iteratively improves them through trace distillation and evidence-backed edits. Ranked #3 on Terminal-Bench 2.0 (84.7%) with demonstrated cross-model transfer, showing that evolved harness components generalize beyond benchmark-specific tuning
  <sub>★ 998 · Python · MIT · clone · pushed 2026-10-30 · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/china-qijizhifeng/agentic-harness-engineering.git`</sub>
- **[Most Capable Agent System Prompt](https://github.com/fainir/most-capable-agent-system-prompt)** — A copy-paste system prompt that has a coding agent (Claude Code, Codex, Cursor) build its own harness, either as a wrapper around that agent or as a native runtime on an agent SDK. It specifies file-based project state (AGENTS.md, plan.md, tasks.md, FAILURE.md), a first milestone that proves one closed loop from goal to verified result and recorded lesson, and a build order for the control plane,
  <sub>★ 896 · MIT · source · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/fainir/most-capable-agent-system-prompt.git`</sub>
- **[ruvnet/metaharness](https://github.com/ruvnet/metaharness)** — Scaffold factory that turns any repo into a branded agent harness with its own npx CLI, MCP server, scoped memory, governance policy, and Darwin Mode self-evolution. The clearest open-source embodiment of "the model is replaceable, the harness is the product" — it generates the owned scaffolding rather than prescribing a fixed framework
  <sub>★ 772 · TypeScript · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx metaharness my-bot --template vertical:coding --host claude-code`</sub>
- **[neosigmaai/auto-harness](https://github.com/neosigmaai/auto-harness)** — April 2026 open-source self-improving agentic system: bring your own coding agent, automatically mine failures from benchmark runs, optimize the harness through iterative edits, and gate changes against regressions. Supports Terminal-Bench 2.0 and tau-bench with Harbor and Docker evaluation backends. The PROGRAM.md pattern — human writes the optimization directive, agent executes the harness engin
  <sub>★ 561 · Python · MIT · clone · pushed 2026-09-16 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/neosigmaai/auto-harness`</sub>
- **[Continual Harness](https://github.com/sethkarten/continual-harness)** — Reset-free framework that lets an LLM Refiner rewrite its own system prompt, sub-agents, skills, and memory mid-episode via an evolve_harness tool. The first open-source implementation of online harness self-improvement with reproducible long-horizon benchmarks (Gemini Plays Pokémon)
  <sub>★ 351 · Python · MIT · clone · pushed 2026-11-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/sethkarten/continual-harness`</sub>
- **[metaharness](https://github.com/SuperagenticAI/metaharness)** — Open-source Python library (April 2026) that implements an outer optimization loop around executable harnesses for coding agents. Inspired by the Meta-Harness paper, it treats AGENTS.md, setup scripts, validation logic, and test flows as optimizable artifacts rather than static configs — with filesystem-backed run stores, environment snapshots, and scoped write enforcement. The most practical refe
  <sub>★ 178 · Python · uv · pushed 2026-09-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install superagentic-metaharness`</sub>
- **[Beagle](https://github.com/SalesforceAIResearch/Beagle)** — Salesforce AI Research's platform for evaluating and evolving agent harnesses at scale (September 2026), shipping the official implementation of DarwinX: natural-selection search over harness changes where each trial is driven faithfully by the benchmark's own framework (Harbor, PIER) and verifier-backed tasks guard against regressions. The evolved harness matches or beats prior SOTA on terminal-b
  <sub>★ 107 · Python · Apache-2.0 · clone · pushed 2026-10-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/SalesforceAIResearch/Beagle`</sub>
- **[meta-agent](https://github.com/canvas-org/meta-agent)** — Lightweight continual harness optimizer (April 2026) built on the Claude Agent SDK. Runs an outer loop that reads task traces, rewrites harness configs, and re-evaluates — achieving 67% → 87% on tau-bench with no labeled training data. Demonstrates that even small, focused meta-harness loops can yield large reliability gains when harness configs are treated as learnable parameters
  <sub>★ 81 · Python · MIT · clone · pushed 2026-08-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/canvas-org/meta-agent.git`</sub>
- **[retro-harness](https://github.com/wbopan/retro-harness)** — Official implementation of RHO (Retrospective Harness Optimization): improves an agent's harness using only its own past trajectories, via self-validation, self-consistency, and pairwise self-preference — no ground-truth labels or external evaluators required. A single round moves SWE-Bench Pro from 59% to 78%, showing that harness evolution can be fully self-supervised rather than dependent on la
  <sub>★ 72 · Python · MIT · clone · pushed 2026-10-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/wbopan/retro-harness.git`</sub>
- **[raphaelchristi/harness-evolver](https://github.com/raphaelchristi/harness-evolver)** — March 2026 Claude Code plugin that autonomously evolves LLM agent harnesses using multi-agent proposers in isolated git worktrees, LangSmith-backed evaluation, and regression guards. Iterates on prompts, routing, retrieval, and orchestration code based on full-trace counterfactual diagnosis. The most practical published implementation of the Meta-Harness outer-loop optimization paradigm
  <sub>★ 60 · Python · MIT · npx · pushed 2026-04-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx harness-evolver@latest`</sub>
- **[Claude Agent SDK](https://platform.claude.com/docs/en/agent-sdk/overview)** — Anthropic's official SDK that exposes Claude Code's entire harness as a programmable API: built-in tool execution loop, PreToolUse/PostToolUse hooks for interception, subagent definitions, allowedTools permission control, and session resumption. The highest-leverage starting point for building a production harness — you inherit the entire tool execution layer rather than implementing it
  <sub>website</sub>
  <sub>`https://platform.claude.com/docs/en/agent-sdk/overview`</sub>
- **[Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052)** — Treats the entire harness (system prompt, tool definitions, context management, completion logic) as a joint optimization target rather than hand-tuning each piece. The key insight: give the proposer agent filesystem access to all prior harness candidates, scores, and execution traces — 10M-token diagnostic context vs. the 26K in prior work — so it can trace failures back to specific harness decis
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2603.28052`</sub>
- **[Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498)** — June 2026 proposal for a self-improving harness loop: the agent mines its own failure traces, proposes minimal harness edits, and validates them through regression testing. Improves Terminal-Bench-2.0 pass rates by 20+ percentage points across MiniMax, Qwen, and GLM without requiring stronger external agents, showing that model-specific harness tuning can be automated rather than hand-engineered
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2606.09498`</sub>
- **[HyperAgents: Self-Improving AI Systems](https://web.archive.org/web/20260408090850/https://pooya.blog/blog/hyperagents-self-improving-ai-meta-research-2026/)** — Meta's framework integrating task-solving and meta-level improvement into a unified, editable program with metacognitive self-modification. Improved paper-review tasks from 0.0 to 0.710, transferred to Olympiad math grading at 0.630 improvement@50 score. Shows how agents can be designed to modify their own harness (prompts, tools, strategy) based on execution history — the ultimate meta-harness wh
  <sub>website</sub>
  <sub>`https://web.archive.org/web/20260408090850/https://pooya.blog/blog/hyperagents-self-improving-ai-meta-research-2026/`</sub>
- **[AutoRef: Harness Optimization for Agentic Multi-Reference Image Generation](https://arxiv.org/abs/2609.35530)** — September 2026 result showing the harness is an optimization surface even outside coding: instead of retraining image generators, AutoRef evolves the agent harness around them — prompting, diverse drafting, failure diagnosis, revision, and selection — substantially boosting multi-reference generation with frozen models, and the discovered harness transfers to other models and reference counts with
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2609.35530`</sub>
- **[MemoHarness: Agent Harnesses That Learn from Experience](https://arxiv.org/abs/2607.14159)** — July 2026 framework that decomposes the harness into six control dimensions along the inference flow (context assembly, tool interaction, generation control, orchestration, memory management, output processing) and adapts the configuration per case by retrieving from a dual-layer experience bank of per-case failure diagnoses and distilled global patterns — no labels, feedback, or search rounds at
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2607.14159`</sub>
- **[Harness-Zero: Harness Distillation via Agent-as-Harness](https://arxiv.org/abs/2609.24974)** — September 2026 method (Peking University, Google, HKUST) for making harness gains portable: a harnessing agent guided by an evolved reference harness reviews and corrects the student's *own* trajectories in the target harness's action space before execution, turning harness guidance into SFT demonstrations. The critical findings — the distilled model under a minimal harness beats the base model wi
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2609.24974`</sub>
- **[Harness Evolution Hits a Ceiling: When Weight Training Should Begin](https://arxiv.org/abs/2610.11655)** — October 2026 study of self-evolving harness loops that pinpoints where they stop working: evolution reliably repairs *process* failures (blocked calls, loops, exhausted step budgets) but stalls on *content* failures (poor-quality delivered plans), because the loop's evidence package never captures failure composition. The proposed fix is diagnose-then-intervene — keep evolving the harness for proc
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2610.11655`</sub>
- **[Causal Improvement Graph for Agentic Harness Optimization](https://arxiv.org/abs/2610.05039)** — October 2026 meta-harness framework that externalizes the improvement state of harness optimization into a persistent graph: Evidence, Hypothesis, Intervention, and Outcome nodes linked so each proposer builds on the *relations* among prior findings instead of re-deriving them from an ever-growing raw history. Directly targets the scaling failure of proposer-centric meta-harnesses (Meta-Harness, S
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2610.05039`</sub>
- **[HarnessFlow: MCTS-Guided Harness Optimization for LLM Agents](https://arxiv.org/abs/2611.06254)** — November 2026 framework that treats harness construction as a search problem rather than a prompting problem: candidate harnesses and their performance histories are organized into a refinement tree, an MCTS policy balances exploitation against exploration to pick which candidate to refine next, and a coding agent performs the refinement from archived code, execution feedback, and a library of reu
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2611.06254`</sub>
- **[HarnessDev: Can LLMs Create and Evolve Their Own Agent Harness?](https://arxiv.org/abs/2609.01437)** — September 2026 benchmark that treats the harness itself as the artifact under evaluation: given a minimal seed, creator LLMs must build a complete execution system from scratch, then evolve it from downstream feedback, scored on capability and execution-token cost. Across four domains and five benchmarks (2,207 instances), generated harnesses fall substantially behind human-engineered references o
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2609.01437`</sub>

## Demo Harnesses

- **[DeepSeek Harness (dsh)](https://github.com/deepseek-ai/deepseek-harness)** — DeepSeek's official open-source agent harness (August 2026) built on an "everything is a plugin" architecture powered by Cordis: models, tools, skills, UI surfaces, and even the desktop shell are plugins composed through dependency injection rather than a monolith with extension points, with an accompanying paper on spatiotemporal composability. The clearest first-party reference for treating harn
  <sub>★ 291.8k · TypeScript · MIT · npx · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @deepseek-ai/dsh web`</sub>
- **[OpenCode](https://github.com/anomalyco/opencode)** — Open-source terminal-native AI coding agent with 131K+ stars and 2.5M+ monthly active developers. Provider-agnostic architecture supports 75+ LLM providers plus native LSP auto-configuration, multi-session parallel agents, and MCP extensibility. The build/plan agent split and client/server architecture make it the most complete open-source reference for a terminal-first coding harness
  <sub>★ 231.5k · TypeScript · MIT · npm · pushed 2026-12-07 · macOS · Linux</sub>
  <sub>`npm i -g @opencode/cli@latest # or bun/pnpm/yarn`</sub>
- **[Codex CLI](https://github.com/openai/codex)** — OpenAI's official autonomous coding agent CLI — the open-source reference implementation of the Codex harness with sandboxed tool execution, multi-file editing, and a streaming agent loop. Worth studying because it is the most widely adopted terminal-native coding agent harness and exposes the same loop architecture that OpenAI documents in its harness engineering posts
  <sub>★ 137.5k · Rust · Apache-2.0 · npm · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @openai/codex`</sub>
- **[Pi](https://github.com/earendil-works/pi)** — Minimal terminal coding harness built around "lazy skills": each capability keeps only a one-line description in active context, loading full instructions and tool schemas only when invoked. Keeps the system prompt under 1,000 tokens versus 7,000–10,000 for typical agents, making it a concrete reference for context-minimal harness design
  <sub>★ 126k · TypeScript · MIT · npm · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g --ignore-scripts @earendil-works/pi-coding-agent`</sub>
- **[browser-use](https://github.com/browser-use/browser-use)** — Open-source browser agent (Python and TypeScript) whose loop injects serialized DOM state each step, exposes browser actions as registered tools, and runs the same code against a local Chrome or a cloud browser. It has grown from a minimal reference into a full framework (~70k lines of Python across agent, DOM, tools, MCP, and sandbox modules) — study it for production DOM-to-context serialization
  <sub>★ 122.9k · Python · MIT · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install browser-use==1.0.11`</sub>
- **[OpenHands](https://github.com/OpenHands/OpenHands)** — The most architecturally complete open-source coding agent: Runtime/Sandbox isolation, EventStream message bus, and Agent Controller are a three-layer harness design worth studying for production deployments
  <sub>★ 95k · TypeScript · MIT · npm · pushed 2026-12-07 · Win? · WSL2 · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g @openhands/agent-canvas`</sub>
- **[DeerFlow](https://github.com/bytedance/deer-flow)** — ByteDance's open-source SuperAgent harness built on LangGraph: orchestrates sub-agents with isolated contexts, persistent multi-tier memory, Docker/K8s sandbox execution, and on-demand skill loading for long-horizon tasks that span minutes to hours. A concrete reference for composing supervisor coordination, scoped delegation, and real execution environments into a single deployable harness
  <sub>★ 86.2k · Python · MIT · clone · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/bytedance/deer-flow.git`</sub>
- **[alibaba/open-code-review](https://github.com/alibaba/open-code-review)** — Alibaba's production-grade code review agent combining deterministic pipelines with LLM reasoning: built-in fine-tuned rules catch NPE, thread-safety, and injection vulnerabilities at line-level precision, while the LLM layer handles nuanced design feedback. Demonstrates how hybrid harnesses can outperform purely model-driven or purely static-analysis approaches by assigning each layer the problem
  <sub>★ 58.6k · Go · Apache-2.0 · npm · pushed 2026-12-04 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @alibaba-group/open-code-review`</sub>
- **[Goose](https://github.com/aaif-goose/goose)** — Block's open-source, extensible AI agent donated to the Linux Foundation's Agentic AI Foundation in April 2026. Its MCP-native architecture treats every capability as an MCP server, making it a practical reference for building vendor-neutral, extensible harnesses where tool integration is the primary extension mechanism rather than framework-specific plugins
  <sub>★ 57.4k · Rust · Apache-2.0 · script · pushed 2026-12-04 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://github.com/aaif-goose/goose/releases/download/stable/download_cli.sh | bash`</sub>
- **[nanobot](https://github.com/HKUDS/nanobot)** — HKUDS's ultra-lightweight, self-hosted personal AI agent framework: a single readable Python core that combines WebUI/terminal/chat-app surfaces, long-term memory, MCP tools, model routing, multi-agent delegation, and scheduled automation. A practical reference for how a complete personal agent harness can own the full stack without becoming a black-box platform
  <sub>★ 50.6k · Python · MIT · psh · pushed 2026-12-07 · Win · WSL2? · macOS? · Linux · Docker</sub>
  <sub>`irm https://raw.githubusercontent.com/HKUDS/nanobot/main/scripts/install.ps1 | iex`</sub>
- **[Aider](https://github.com/Aider-AI/aider)** — AI pair-programmer harness with an Architect mode that splits planning (one LLM) from coding (another), and git-aware tooling that uses version control as the undo mechanism instead of custom state rollback. The best reference for multi-file editing tool design and planner/coder layer separation
  <sub>★ 50.4k · Python · Apache-2.0 · source · pushed 2026-05-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Aider-AI/aider.git`</sub>
- **[CodeWhale](https://github.com/codewhale-hq/Codewhale)** — Open-source, community-driven terminal coding agent harness written in Rust with a model-agnostic runtime, OS-level sandbox (Seatbelt/Landlock/seccomp/bwrap), resumable fleets via an append-only ledger, and a /model command that lets you switch providers mid-task. A strong example of treating the harness — not the model — as the product surface, with clear separation between interactive TUI, headl
  <sub>★ 41.2k · Rust · MIT · winget · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`winget install --id HunterBown.CodeWhale --exact --source winget # Windows x64`</sub>
- **[DeepSeek-Reasonix](https://github.com/esengine/DeepSeek-Reasonix)** — DeepSeek-native coding agent harness engineered around prefix-cache stability as a loop invariant: immutable-prefix / append-only-log / volatile-scratch partitioning achieves 99.82% cache-hit rates and ~5× cost reduction on long sessions. The most detailed public case study of designing an entire agent loop to preserve a provider-specific economic property rather than treating caching as an aftert
  <sub>★ 36k · Go · MIT · npm · pushed 2026-11-12 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm i -g reasonix # any OS`</sub>
- **[cua](https://github.com/trycua/cua)** — Open-source infrastructure for Computer-Use Agents: sandboxed full-desktop control across macOS, Linux, and Windows, a background-native macOS driver that operates without stealing cursor focus, plus SDKs and benchmarks. The most complete reference for building harnesses around screen-based agent loops that need real OS interaction rather than browser-only surfaces
  <sub>★ 34.8k · Rust · MIT · psh · pushed 2026-12-07 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`irm https://cua.ai/driver/install.ps1 | iex`</sub>
- **[langchain-ai/deepagents](https://github.com/langchain-ai/deepagents)** — LangChain's batteries-included agent harness (released April 2026) with built-in planning, filesystem tools, shell access, sub-agents, and auto-summarization. The clearest open-source demonstration of how a general-purpose coding agent harness can be made ready-to-run out of the box while remaining fully extensible
  <sub>★ 31.8k · Python · MIT · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/langchain-ai/deepagents.git`</sub>
- **[grok-build](https://github.com/xai-org/grok-build)** — SpaceXAI's open-source terminal coding agent harness: a Rust-based fullscreen TUI with an extensible tool runtime, MCP/skills/hooks support, and headless/embedded modes via ACP. A useful first-party counterpoint to Claude Code and Codex CLI for studying how a new model provider structures the loop, checkpoints workspace state, and exposes the same harness through interactive and scripted surfaces
  <sub>★ 28.2k · Rust · Apache-2.0 · source · pushed 2026-09-29 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/xai-org/grok-build.git`</sub>
- **[SWE-agent](https://github.com/SWE-agent/SWE-agent)** — Coding agent whose Agent-Computer Interface (ACI) — purpose-built file viewer, search, and editor tools with explicit state constraints and error feedback — is the reference design for adapting a tool interface to a specific task domain rather than using generic bash
  <sub>★ 20.9k · Python · MIT · source · pushed 2026-11-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/SWE-agent/SWE-agent.git`</sub>
- **[browser-harness](https://github.com/browser-use/browser-harness)** — Self-healing browser harness that connects an LLM directly to your real Chrome via CDP. The critical design decision: the agent itself writes missing helpers and domain skills into the harness during execution, so the scaffold improves every run rather than requiring manual updates. At ~1k lines across four core files, it is the clearest published demonstration of an editable harness that learns f
  <sub>★ 19.4k · Python · MIT · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install browser-use`</sub>
- **[OpenSRE](https://github.com/Tracer-Cloud/opensre)** — Open-source framework for building AI SRE agents with 60+ observability and remediation tool integrations plus a synthetic incident evaluation environment. The clearest open-source reference for turning infrastructure incident response into a trainable, evaluable agent harness rather than a one-off chatbot
  <sub>★ 18.3k · Python · Apache-2.0 · script · pushed 2026-12-07 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://install.opensre.com | bash -s -- -gh`</sub>
- **[Pipecat: Python Framework for Real-Time Voice Agent Pipelines](https://github.com/pipecat-ai/pipecat)** — Handles frame management, streaming media coordination, and pipeline orchestration between ASR/LLM/TTS services for sub-800ms Total Turn-Around Time voice interactions. The missing harness primitive for voice agents: manages backpressure, handles frame queueing, and exposes a simple async interface for real-time constraints. Critical infrastructure for building responsive voice-first agents
  <sub>★ 17.6k · Python · BSD-2-Clause · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install "pipecat-ai[cli]"`</sub>
- **[DeepCode](https://github.com/HKUDS/DeepCode)** — HKUDS's open agentic coding harness (September 2026) built around goal-driven loop engineering: the agent analyzes, implements, verifies, and repairs against a natural-language Goal while the user can revise the Goal, queue instructions, or pause mid-loop. The most instructive design decisions are evidence-driven completion — selecting task-appropriate verification (tests, builds, static checks, d
  <sub>★ 16.9k · Python · MIT · uv · pushed 2026-12-05 · Win · WSL2? · macOS · Linux</sub>
  <sub>`uv tool install --python 3.12 deepcode-hku`</sub>
- **[qm](https://github.com/yc-software/qm)** — Y Combinator's open-source multiplayer agent harness for startups: isolated per-person workspaces plus shared Slack channels and projects, with pluggable harness backends (Claude Code, Codex, OpenCode, Pi) and scope-owned skills. The clearest reference for building team-wide agent deployments where personal customization and collaborative context coexist without vendor lock-in
  <sub>★ 16.5k · TypeScript · MIT · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/yc-software/qm.git`</sub>
- **[HKUDS/OpenHarness](https://github.com/HKUDS/OpenHarness)** — A compact, inspectable open-source agent harness from HKUDS (April 2026) featuring a built-in personal agent (ohmo), auto-compaction with session preservation, MCP HTTP transport, and multimodal gateway support. Excellent reference for understanding how a small, modular harness can support multi-day sessions without manual context management
  <sub>★ 16.3k · Python · MIT · pip · pushed 2026-11-23 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`pip install openharness-ai`</sub>
- **[ZCode](https://github.com/zai-org/ZCode)** — Z.ai's official open-source coding agent harness (September 2026, Apache-2.0): a single TypeScript agent runtime — CLI, TUI, tools, and an RPC client SDK — served through three client surfaces (Electron desktop, browser, terminal) from one zcode command. The clearest recent first-party reference for the "one agent core, many client surfaces" split, complementing grok-build and DeepSeek Harness for
  <sub>★ 9.1k · TypeScript · Apache-2.0 · source · pushed 2026-12-07 · Win · WSL2 · macOS · Linux?</sub>
  <sub>`git clone https://github.com/zai-org/ZCode.git`</sub>
- **[Kimi Code CLI](https://github.com/MoonshotAI/kimi-code)** — Moonshot AI's official open-source coding agent harness (May 2026): a single-binary, millisecond-startup TUI with built-in coder/explore/plan subagents in isolated contexts, lifecycle hooks, conversational MCP configuration (/mcp-config instead of hand-edited JSON), and first-class video input as a tool surface. Speaking ACP out of the box (Zed, JetBrains) makes it a useful first-party reference f
  <sub>★ 8.4k · TypeScript · MIT · psh · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://code.kimi.com/kimi-code/install.ps1 | iex`</sub>
- **[AIO Sandbox](https://github.com/agent-infra/sandbox)** — All-in-one agent sandbox combining browser, shell, filesystem, MCP servers, and VSCode Server in a single Docker container. Native MCP support exposes sandbox capabilities to LLMs via the standard protocol, and files downloaded in the browser are instantly accessible in terminal and VSCode. Optimized startup (4–8s depending on config) with Claude Skills mounting support. The fastest path to a full
  <sub>★ 6.4k · Python · Apache-2.0 · pip · pushed 2026-09-14 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install agent-sandbox`</sub>
- **[FrontierAgent](https://github.com/ApodexAI/FrontierAgent)** — Apodex's open-source agent runtime (August 2026) shipping two native workflows — ReAct and Agent Team (a coordinator maintains a live task board, delegates bounded work to parallel sub-agents, and synthesizes their reports). The design decisions are the value: a task-scoped filesystem contract (/inputs read-only, /workspace mutable, /outputs as persistent deliverables) with fail-closed authorizati
  <sub>★ 5.5k · Python · Apache-2.0 · uv · pushed 2026-12-07 · Win? · WSL2 · macOS? · Linux? · Docker</sub>
  <sub>`uv tool install --python 3.12 git+https://github.com/ApodexAI/FrontierAgent.git`</sub>
- **[desloppify](https://github.com/peteromallet/desloppify)** — Agent harness that turns codebase quality improvement into a structured, score-driven workflow: mechanical detectors find dead code and complexity, LLM review assesses naming and abstractions, and a persistent next → fix → resolve loop keeps the agent on track across sessions. The anti-gaming score design — where wontfix items widen the gap between lenient and strict scores — is a rare example of
  <sub>★ 4.2k · Python · pip · pushed 2026-10-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install --upgrade "desloppify[full]"`</sub>
- **[Qwen Audio Agent](https://github.com/QwenAudio/qwen-audio-agent)** — Qwen's realtime voice runtime that keeps agents talking, working, and present across multiple backend agents (Claude Code, Codex, Qwen Code, Kimi Code). It demonstrates how to wrap terminal-native coding agents in a persistent, interruptible voice shell without losing task continuity — a concrete reference for ambient agent interfaces
  <sub>★ 3.3k · JavaScript · Apache-2.0 · npm · pushed 2026-12-06 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`npm install -g qwen-audio-agent`</sub>
- **[unreal-agent](https://github.com/unreallabsai/unreal-agent)** — Unreal Labs' async-first agent harness in Go (September 2026) with an unusually disciplined architecture: a single coordinator event loop, tool translators that validate synchronously and emit serializable operations for async execution, a forkable append-only session store with explicit versioned formats, and a context builder that returns the model input *together with a record of everything it
  <sub>★ 2.2k · Go · MIT · source · pushed 2026-11-01 · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/unreallabsai/unreal-agent.git`</sub>
- **[SmallCode](https://github.com/Doorman11991/smallcode)** — Terminal-native coding agent built from the ground up for 8B–35B local models. Its harness innovations are all compensations for small-model limitations: 2-stage tool routing halves schema overhead, a forgiving multi-format parser recovers from malformed JSON/YAML/XML tool calls, patch-first editing avoids the truncation errors common when small models rewrite entire files, and a context budget en
  <sub>★ 2k · JavaScript · MIT · npm · pushed 2026-08-12 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g smallcode`</sub>
- **[AMAP-ML/LongHorizon-Harness](https://github.com/AMAP-ML/LongHorizon-Harness)** — Long-horizon computer-use harness that runs on top of Claude Code and Codex, splitting work into Manager, Executor, and Auditor roles so only independently verified results enter persistent task state. The clearest August 2026 open-source reference for carrying desktop-and-CLI tasks through dozens of hours without state drift
  <sub>★ 1.9k · Python · MIT · uv · pushed 2026-12-01 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`uv tool install lh-harness # or: pip install lh-harness`</sub>
- **[ClawGUI](https://github.com/ZJU-REAL/ClawGUI)** — End-to-end harness for GUI agents that unifies online RL training, standardized benchmarking, and real-device deployment in one framework. The most complete open-source reference for building visual perception-action loops across desktop and mobile surfaces
  <sub>★ 1.4k · Python · Apache-2.0 · clone · pushed 2026-06-03 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/ZJU-REAL/ClawGUI.git`</sub>
- **[dao-code](https://github.com/tigicion/dao-code)** — DeepSeek-V4 terminal coding agent harness that treats prefix-cache economics as a first-class design constraint: byte-stable system prompts, cache-reusing forks for reflection and memory, and a self-verifying cross-session memory layer keep real SWE-bench-style tasks at ~95.8% cache hit and ~30× cheaper than Claude Opus. A concrete demonstration that harness-level cache engineering can substitute
  <sub>★ 789 · TypeScript · MIT · npm · pushed 2026-12-06 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm i -g dao-code # global install, command name dao`</sub>
- **[mu](https://github.com/qybaihe/mu)** — Open-source coding agent harness built on pi that moves routine loop decisions into a "judgment kernel": a small, fast judge model answers bounded questions at 40 decision points, covering which tool output enters the context, command risk and permission approvals, prompt injection in web pages and MCP output, and whether "done" was verified. Worth studying as a concrete design for delegating loop
  <sub>★ 629 · TypeScript · MIT · npm · pushed 2026-12-03 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm i -g mu-agent # Node.js 22.19 or newer`</sub>
- **[bux](https://github.com/browser-use/bux)** — A 24/7 Claude Code agent with Browser Harness, running autonomously on any machine you own. Demonstrates how to combine a terminal-native coding agent with live browser automation for workflows that span API documentation, web-based configuration, and headless verification — the reference for unattended agents that need both shell and browser surfaces
  <sub>★ 466 · Python · MIT · source · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/browser-use/bux.git`</sub>
- **[Bello](https://github.com/Makson179/Bello)** — CLI coding harness with independently configured coder, runtime supervisor, completion reviewer and adversary roles, plus optional local distillation of tool output before the coder reads it. Useful for seeing how command risk, completion checks and context trimming can be split into separate roles on separate models, while the reviewers still read the full tool output
  <sub>★ 452 · Python · MIT · pipx · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install bello`</sub>
- **[AOHP](https://github.com/aohp-os/aohp)** — Android Open Harness Project: an open-source OS-level agent harness built on AOSP that treats AI agents as first-class OS actors, redesigning service composition, agent interfaces, and information flow for personalized, efficient, and secure mobile interaction. It fills a rare gap by moving the scaffolding from an application layer down into the operating system itself, with early results reportin
  <sub>★ 164 · Python · Apache-2.0 · clone · pushed 2026-07-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone git@github.com:aohp-os/aohp.git`</sub>
- **[OMK](https://github.com/dmae97/omk)** — Open-source AI coding agent for the terminal (TypeScript, MIT): switch models mid-session, add subagents when needed, and finish a goal only when your own check passes. Worth a look as a small reference for treating "done" as an acceptance gate rather than a model claim: /goal verify runs the check you choose after each settled turn, completes the goal only when it passes on the current workspace,
  <sub>★ 156 · TypeScript · MIT · script · pushed 2026-12-07 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://github.com/dmae97/omk/releases/latest/download/install.sh | sh`</sub>
- **[coleam00/your-claude-engineer](https://github.com/coleam00/your-claude-engineer)** — Agent harness with Slack, GitHub, and Linear integrations. Useful reference for how real-world tool wiring works inside a harness
  <sub>★ 140 · Python · MIT · source · pushed 2026-02-01 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/coleam00/your-claude-engineer.git`</sub>
- **[Mercury CLI](https://github.com/Whq02/MercuryCLI)** — Apache-2.0 terminal coding agent harness in which each session writes a handoff note when it finishes and the next session reads it once at startup alongside the project's pinned rules, while parallel crewmates work in isolated git worktrees under project file leases. Useful for seeing how state between sessions and several agents sharing one repository are handled in one harness
  <sub>★ 88 · TypeScript · Apache-2.0 · psh · pushed 2026-12-06 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://mercury-cli.ai/install.ps1 | iex # Windows (x64 and arm64), in PowerShell 7`</sub>
- **[ZeroBurn](https://github.com/thoufeeque22/zeroburn)** — Model-agnostic hybrid local-and-cloud coding agent harness that cuts end-to-end multi-file ticket tokens by ~31–46% in controlled A/B tests (with 0% tax on small fixes) and tooling/context overhead by 70–98%. Worth studying for how it eliminates the blank-slate subagent tax and $O(N^2)$ log bloat: PreToolUse hooks auto-rewrite verbose test/lint commands into a 1-line quiet-cli.mjs wrapper (with SQ
  <sub>★ 14 · JavaScript · MIT · source · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/thoufeeque22/zeroburn.git`</sub>
- **[Squad](https://github.com/bradygaster/squad)** — Repository-native multi-agent orchestration framework built on GitHub Copilot. Initializes a persistent AI team (lead, frontend, backend, tester) as files inside your repo — knowledge compounds across sessions through committed history.md and decisions.md. The most accessible reference for teams that want multi-agent coordination without heavy infrastructure
  <sub>★ 11 · TypeScript · MIT · winget · pushed 2026-11-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`winget install --id bradygaster.Squad --exact`</sub>
- **[Anthropic Computer Use Demo](https://github.com/anthropics/anthropic-quickstarts/tree/main/computer-use-demo)** — Anthropic's reference harness for the screenshot-action loop: defines the screenshot, bash, and text_editor tool interface that makes desktop/browser control work. Essential reading before building any harness where the agent's primary sensory input is a rendered screen rather than structured API responses
  <sub>Python · MIT · in-repo · pushed 2026-11-06</sub>
  <sub>`git clone https://github.com/anthropics/anthropic-quickstarts.git && cd anthropic-quickstarts/computer-use-demo`</sub>
- **[Open SWE: An Open-Source Framework for Internal Coding Agents](https://blog.langchain.com/open-swe-an-open-source-framework-for-internal-coding-agents/)** — A composable coding-agent harness built on Deep Agents, synthesizing design patterns from Stripe, Ramp, and Coinbase production deployments. Key decisions: curated ~15-tool limit enforced at harness design time, one isolated sandbox (Modal/Daytona/Runloop/LangSmith) per task, AGENTS.md for injecting repo-wide conventions, and Linear/Slack task context in the system prompt. The most recent publishe
  <sub>website</sub>
  <sub>`https://blog.langchain.com/open-swe-an-open-source-framework-for-internal-coding-agents/`</sub>
- **[Live-SWE-agent: Autonomous Software Agent with Self-Evolving Harness](https://arxiv.org/html/2511.13646v3)** — Production harness achieving 77.4% solve rate on SWE-bench Verified through continuous harness evolution — the scaffold adapts from failure signals rather than requiring manual retuning per task class. Demonstrates the architectural pattern where the harness itself is a learnable component, not just a static container for a fixed agent
  <sub>website</sub>
  <sub>`https://arxiv.org/html/2511.13646v3`</sub>
- **[The Virtual Biotech: Multi-Agent AI Framework for Drug Discovery](https://www.biorxiv.org/content/10.64898/2026.02.23.707551v1)** — Orchestrated team of domain-specialized scientist agents that autonomously analyzed 55,984 clinical trials and discovered cell-type-specific drug targets 40% more likely to succeed Phase I→II transitions. Demonstrates specialized harness design for scientific workflows where formal reasoning, multi-agent coordination, and domain-specific tool suites are load-bearing constraints. Shows the upper bo
  <sub>website</sub>
  <sub>`https://www.biorxiv.org/content/10.64898/2026.02.23.707551v1`</sub>
- **[GitHub Agentic Workflows](https://github.blog/changelog/2026-02-13-github-agentic-workflows-are-now-in-technical-preview/)** — GitHub's February 13, 2026 technical preview is unusually valuable because the implementation is fully open source (gh-aw) and shows how natural-language workflow generation, approval handling, and GitHub-native execution fit together in one harness. It belongs here as a reference implementation for teams that want to study agentized CI/CD rather than just chat-centric coding agents
  <sub>website</sub>
  <sub>`https://github.blog/changelog/2026-02-13-github-agentic-workflows-are-now-in-technical-preview/`</sub>

## Related Awesome Lists

- **[awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** — Collection of production LLM applications with source code across RAG, multi-agent, and tool-use patterns. Good reference for how harness primitives combine in real applications
  <sub>★ 147.1k · Python · Apache-2.0 · npx · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/agent_skills/project-graveyard`</sub>
- **[awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)** — Curated resources, tools, and workflows specifically for Claude Code users
  <sub>★ 59.5k · Python · source · pushed 2026-12-07 · macOS</sub>
  <sub>`git clone https://github.com/hesreallyhim/awesome-claude-code.git`</sub>
- **[awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents)** — Curated list of AI agents and agent frameworks, organized by use case. Useful for surveying the landscape of what harnesses are being built around
  <sub>★ 31.2k · source · pushed 2026-12-05 · Win? · WSL2? · Linux?</sub>
  <sub>`git clone https://github.com/e2b-dev/awesome-ai-agents.git`</sub>
- **[awesome-mcp-servers](https://github.com/appcypher/awesome-mcp-servers)** — Comprehensive list of MCP servers for extending agents with external capabilities
  <sub>★ 5.9k · source · pushed 2026-05-06 · macOS</sub>
  <sub>`git clone https://github.com/appcypher/awesome-mcp-servers.git`</sub>
- **[Awesome Context Engineering](https://github.com/Meirtz/Awesome-Context-Engineering)** — Comprehensive survey on context engineering: prompt engineering, RAG, context window management, production AI systems
  <sub>★ 3.3k · MIT · source · pushed 2026-05-28 · Win?</sub>
  <sub>`git clone https://github.com/Meirtz/Awesome-Context-Engineering.git`</sub>
- **[Awesome Code as Agent Harness Papers](https://github.com/YennNing/Awesome-Code-as-Agent-Harness-Papers)** — Curated companion list to the *Code as Agent Harness* survey, organizing research on code-centric agentic systems across interface, mechanisms, and scaling layers. A focused research map for anyone building harnesses where code is the executable scaffold rather than just the output
  <sub>★ 788 · MIT · source · pushed 2026-05-20 · Win?</sub>
  <sub>`git clone https://github.com/YennNing/Awesome-Code-as-Agent-Harness-Papers.git`</sub>
- **[DEEP-JLU/Awesome-Graph-Engineering](https://github.com/DEEP-JLU/Awesome-Graph-Engineering)** — August 2026 survey companion on graph engineering in the era of LLM agents, organizing research from model intelligence through individual intelligence (loop architecture, runtime orchestration, memory, environment feedback) to system intelligence (task graphs, agent coordination, state management). Its loop-architecture and state-management sections are a research-grade complement to this list, a
  <sub>★ 438 · MIT · source · pushed 2026-11-20</sub>
  <sub>`git clone https://github.com/DEEP-JLU/Awesome-Graph-Engineering.git`</sub>
- **[ICLR 2026 MemAgents Workshop](https://sites.google.com/view/memagent-iclr26/)** — Interdisciplinary workshop (April 27, Rio de Janeiro) covering episodic/semantic memory, knowledge graphs, vector databases, retrieval pipelines, temporal credit assignment, and context management for agentic systems. The canonical venue for memory architecture research and standards; accepts full papers (9pg), short papers (4pg), tiny papers (2pg)
  <sub>website</sub>
  <sub>`https://sites.google.com/view/memagent-iclr26/`</sub>

## Production Infrastructure &amp; Operations

<sub>Entries 1–22 of 25. The rest are on this page's other parts, linked above and below.</sub>

- **[getagentseal/codeburn](https://github.com/getagentseal/codeburn)** — Free, local tool that tracks AI coding token usage and cost across 31 tools and agents by model, project, and task. Worth including because cross-tool cost visibility is the missing prerequisite for agent FinOps in multi-tool teams — most observability tools either require cloud upload or only cover a single provider
  <sub>★ 12k · TypeScript · MIT · npx · pushed 2026-12-05 · macOS</sub>
  <sub>`npx codeburn`</sub>
- **[truefoundry/trueforge](https://github.com/truefoundry/trueforge)** — TrueFoundry's open-source agent harness runtime: runs the execution loop, MCP tools, skills, sandboxing, approvals, context management, and session state, exposing it through a chat UI, HTTP API, and embeddable UI SDK. A concrete reference for turning a model-plus-tools stack into a production-grade agent without building the loop from scratch
  <sub>★ 6.7k · TypeScript · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @truefoundry/trueforge@latest`</sub>
- **[builderz-labs/mission-control](https://github.com/builderz-labs/mission-control)** — Self-hosted orchestration dashboard for agent task dispatch, multi-agent workflow coordination, and spend monitoring across gateways. The zero-external-dependency design (SQLite, single pnpm start) makes it the most practical open-source control plane for teams that need governance and cost visibility without building infrastructure from scratch
  <sub>★ 6.6k · TypeScript · MIT · docker · pushed 2026-12-07 · Win? · WSL2 · Linux · Docker</sub>
  <sub>`docker run --rm -p 127.0.0.1:3000:3000 ghcr.io/builderz-labs/mission-control:latest`</sub>
- **[kvcache-ai/AgentENV](https://github.com/kvcache-ai/AgentENV)** — Distributed platform for running agent environments at scale, powering Kimi K3's agentic RL training. Sub-50ms snapshot boot/resume, native fork support for parallel workflows, and overlaybd-based image loading make it the right infrastructure layer when your harness needs thousands of ephemeral sandboxes rather than a handful
  <sub>★ 3.8k · Rust · MIT · script · pushed 2026-12-07 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/kvcache-ai/AgentENV/main/scripts/install.sh | sudo bash`</sub>
- **[Claude Managed Agents: Self-Hosted Sandboxes and MCP Tunnels](https://platform.claude.com/docs/en/managed-agents/self-hosted-sandboxes)** — Anthropic's May 2026 enterprise deployment pattern keeps the agent orchestration loop on Anthropic's infrastructure while moving tool execution into customer-controlled sandboxes; combined with MCP tunnels for private-network tool access, it's the reference architecture for data-residency-conscious production harnesses
  <sub>website</sub>
  <sub>`https://platform.claude.com/docs/en/managed-agents/self-hosted-sandboxes`</sub>
- **[AgentCgroup: Understanding and Controlling OS Resources of AI Agents](https://arxiv.org/abs/2602.09345)** — February 2026 empirical study of sandboxed coding-agent workloads finding that OS-level execution accounts for 56–74% of end-to-end latency and memory is the real concurrency bottleneck (15.4× peak-to-average spikes driven by tool calls). Proposes an intent-driven eBPF controller aligned with tool-call boundaries — essential for anyone running multi-tenant agent sandboxes where coarse container li
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2602.09345`</sub>
- **[AI Agent Scaling Gap: Pilot to Production (March 2026)](https://www.digitalapplied.com/blog/ai-agent-scaling-gap-march-2026-pilot-to-production)** — Analysis showing 72% of Global 2000 companies operate agents beyond experimental phases, but only 14% successfully scaled organization-wide. Scaling success correlates strongly with operations infrastructure (monitoring, evaluation harnesses, incident response) rather than technology choices. Documents the shift from engineering-focused to operations-focused agent deployment
  <sub>website</sub>
  <sub>`https://www.digitalapplied.com/blog/ai-agent-scaling-gap-march-2026-pilot-to-production`</sub>
- **[5 Production Scaling Challenges for Agentic AI in 2026](https://machinelearningmastery.com/5-production-scaling-challenges-for-agentic-ai-in-2026/)** — Data infrastructure prioritized before deployment; successful scalers appoint AI operations function pre-expansion; multi-agent distributed systems with load balancing and auto-scaling. Essential reading for understanding infrastructure prerequisites for agent deployment at scale
  <sub>website</sub>
  <sub>`https://machinelearningmastery.com/5-production-scaling-challenges-for-agentic-ai-in-2026/`</sub>
- **[AI Agent Cost Optimization Guide 2026: Reduce Spend by 60-80%](https://moltbook-ai.com/posts/ai-agent-cost-optimization-2026)** — Systematic patterns for cost reduction: model routing and caching (40-60% savings); Anthropic prompt caching (90% discount on cached tokens); identifying unnecessary agent overhead vs. simple API chains. Key harness decisions (tool selection, caching strategy, model choice per task) determine operating cost
  <sub>website</sub>
  <sub>`https://moltbook-ai.com/posts/ai-agent-cost-optimization-2026`</sub>
- **[KernelEvolve: How Meta's Ranking Engineer Agent Optimizes AI Infrastructure](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/)** — Meta's production-grade agentic kernel optimization system that autonomously generates optimized Triton kernels for hundreds of models serving billions of users daily. Achieves up to 17x speedup over PyTorch baselines with 100% correctness across 250 problems. Demonstrates harness design for continuous infrastructure optimization: a purpose-built job-harness evaluates each candidate kernel, feeds
  <sub>website</sub>
  <sub>`https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/`</sub>
- **[State of Agent Engineering 2026](https://www.langchain.com/state-of-agent-engineering)** — LangChain's industry survey of 1,300+ professionals: 57.3% now have agents in production (up from 51%), quality is the top barrier at 32%, and 89% have implemented observability while only 52% run evals. The most comprehensive snapshot of where the industry stands on agent deployment maturity, model strategies, and operational gaps
  <sub>website</sub>
  <sub>`https://www.langchain.com/state-of-agent-engineering`</sub>
- **[Agentic Development: What It Means for Engineering Infrastructure in 2026](https://www.bunnyshell.com/guides/agentic-development/)** — Defines the four infrastructure capabilities that agentic development requires: per-task isolated sandboxes, sub-100ms startup (ruling out traditional VMs and most K8s approaches), API-driven lifecycle management, and MCP-native environment control. The clearest articulation of why existing CI/CD infrastructure is insufficient for agent-driven development workflows
  <sub>website</sub>
  <sub>`https://www.bunnyshell.com/guides/agentic-development/`</sub>
- **[Backtesting AI Agents: How SRE Teams Prove Reliability Before Production](https://drdroid.io/blog/backtesting-ai-agents-how-sre-teams-prove-reliability-before-production)** — Formalizes agent validation as infrastructure-grade testing with pass^k reliability (all 20+ trials must succeed) rather than pass@k (one success). Defines five measurable dimensions (consistency, robustness, predictability, safety, cost stability) with specific SLO thresholds. Recommends dataset composition of 20% golden paths, 30% edge cases, 20% adversarial, 30% regression from production incid
  <sub>website</sub>
  <sub>`https://drdroid.io/blog/backtesting-ai-agents-how-sre-teams-prove-reliability-before-production`</sub>
- **[How My Agents Self-Heal in Production](https://blog.langchain.com/production-agents-self-heal/)** — A concrete April 3, 2026 production pattern for closing the post-deploy loop: detect regressions, attribute whether the last deploy caused them, then dispatch a coding agent to open a fix PR automatically. This belongs here because it turns evals and observability into an active remediation harness, not just a dashboard humans are expected to watch
  <sub>website</sub>
  <sub>`https://blog.langchain.com/production-agents-self-heal/`</sub>
- **[Minions: Stripe's one-shot, end-to-end coding agents—Part 2](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2)** — Stripe's deep-dive into their unattended minion harness shipping 1,300+ PRs/week: "blueprints" interleave deterministic code nodes with agentic subtasks, a centralized 500-tool MCP server (Toolshed) serves the whole fleet, and pre-warmed devboxes prove that investments in human developer productivity pay equal dividends for agents
  <sub>website</sub>
  <sub>`https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2`</sub>
- **[Amazon Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/)** — AWS's fully managed agent deployment platform providing serverless runtime with session isolation, built-in memory (session + long-term), secure gateway for tool access, browser runtime, and code interpreter — all framework-agnostic. Now supports AG-UI protocol for real-time agent-to-frontend streaming, VPC/PrivateLink for enterprise security, and CloudFormation for infrastructure-as-code deployme
  <sub>website</sub>
  <sub>`https://aws.amazon.com/bedrock/agentcore/`</sub>
- **[AWS Agent Registry for Centralized Agent Discovery and Governance](https://aws.amazon.com/about-aws/whats-new/2026/04/aws-agent-registry-in-agentcore-preview/)** — AWS's April 9, 2026 preview adds a missing production primitive: a governed catalog for agents, tools, skills, MCP servers, and custom resources with approval workflows, audit trails, and MCP-accessible discovery. Worth including because large organizations do not just need to run agents safely; they need to know what agent capabilities already exist so teams stop rebuilding the same scaffolding i
  <sub>website</sub>
  <sub>`https://aws.amazon.com/about-aws/whats-new/2026/04/aws-agent-registry-in-agentcore-preview/`</sub>
- **[A Dev's Guide to Production-Ready AI Agents](https://cloud.google.com/blog/products/ai-machine-learning/a-devs-guide-to-production-ready-ai-agents)** — Google Cloud's developer guide (April 2026) for moving AI agents from prototype to production using ADK, Vertex AI Agent Engine for managed hosting, and Cloud Run for serverless deployment. Covers the full production stack: agent development patterns, scaling considerations, security and identity requirements, and operational monitoring — the most concrete first-party guide for deploying agents on
  <sub>website</sub>
  <sub>`https://cloud.google.com/blog/products/ai-machine-learning/a-devs-guide-to-production-ready-ai-agents`</sub>
- **[Enhanced Tool Governance in Vertex AI Agent Builder](https://cloud.google.com/blog/products/ai-machine-learning/new-enhanced-tool-governance-in-vertex-ai-agent-builder)** — Google Cloud's approach to production agent governance (April 2026): agents get identity as first-class IAM principals with least-privilege enforcement, Cloud API Registry integration enables organizational tool governance (admins manage available tools centrally), and a new observability dashboard tracks token usage, latency, and error rates. Demonstrates the cloud-native pattern for tool governa
  <sub>website</sub>
  <sub>`https://cloud.google.com/blog/products/ai-machine-learning/new-enhanced-tool-governance-in-vertex-ai-agent-builder`</sub>
- **[What Is an Agent Harness? Running Governed Managed Agents in Production](https://www.truefoundry.com/blog/agent-harness-managed-ai-agents)** — TrueFoundry's June 2026 architectural guide to the agent harness as a production runtime: declarative agent definitions reference models, MCP servers, and versioned skills by name while the platform injects secrets, manages sandboxes, and unifies traces across model, tool, and agent traffic. The clearest published framing of the harness as the build-or-buy operational layer that turns a model-plus
  <sub>website</sub>
  <sub>`https://www.truefoundry.com/blog/agent-harness-managed-ai-agents`</sub>
- **[Building Governed Agents: A Framework for Cost, Control, and Compliance](https://www.langchain.com/blog/building-governed-agents-a-framework-for-cost-control-and-compliance)** — LangChain's July 2026 framework for treating the agent gateway as a runtime control plane that enforces cost, control, and compliance policies across every model call, tool call, and agent hop. A concrete reference for moving agent governance from static configuration into a harness-level enforcement layer
  <sub>website</sub>
  <sub>`https://www.langchain.com/blog/building-governed-agents-a-framework-for-cost-control-and-compliance`</sub>
- **[OpenAI Agents API](https://developers.openai.com/api/docs/guides/agents)** — OpenAI's September 10, 2026 public beta of the managed runtime behind Codex and ChatGPT's agent: one POST /v1/agents/sessions call gets you the full Codex harness — automatic context compaction, durable sessions with recovery, programmatic tool calling, MCP over HTTP, and delegation to concurrent subagents with isolated contexts. The environment model is the most instructive part for harness build
  <sub>website</sub>
  <sub>`https://developers.openai.com/api/docs/guides/agents`</sub>

Page **1** of 2, because this list is longer than the 512 KB GitHub will render in one file. In order: **1** · [2](harness-engineering-2.md) — [continue on page 2 →](harness-engineering-2.md)

---

Snapshot 2026-12-07. Stars, language, licence and last-push come from the GitHub API and drift daily.

Filter the same data in the browser on the [Atlas site](https://aaa.jeremyfhall.com/catalog/). Spreadsheet edition: retired. The last copy, built 2026-10-22, stays available but is no longer updated. The website is the maintained edition. Its last workbooks: [dark](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-DARK.xlsx) · [light](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-LIGHT.xlsx).
