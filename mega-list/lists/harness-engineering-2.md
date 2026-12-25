# Harness Engineering

How agent harnesses are built — primitives, papers and reference implementations.

Curated by **[ai-boost/awesome-harness-engineering](https://github.com/ai-boost/awesome-harness-engineering)** — all credit for the selection belongs there. This page adds stars, platform evidence, an install line and a screenshot to each entry.

601 entries · 342 distinct repos · 21 sections

[← back to the mega list](../README.md)

Page **2** of 2, because this list is longer than the 512 KB GitHub will render in one file. In order: [1](harness-engineering.md) · **2**.

## Contents

- [Demo Harnesses](#demo-harnesses) (52)
- [Related Awesome Lists](#related-awesome-lists) (9)
- [Production Infrastructure &amp; Operations](#production-infrastructure--operations) (25)
- [Adjacent Collections](#adjacent-collections) (7)

## Demo Harnesses

<sub>Entries 38–52 of 52. The rest are on this page's other parts, linked above and below.</sub>

- **[Bello](https://github.com/Makson179/Bello)** — CLI coding harness with independently configured coder, runtime supervisor, completion reviewer and adversary roles, plus optional local distillation of tool output before the coder reads it. Useful for seeing how command risk, completion checks and context trimming can be split into separate roles on separate models, while the reviewers still read the full tool output
  <sub>★ 449 · Python · MIT · pipx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install bello`</sub>
- **[Agav](https://github.com/prapaa-ai/agav)** — Single-binary TypeScript terminal coding harness (Apache-2.0) that treats token spend as a loop-level budget: /fast and /deep switch providers mid-session without dropping plans or tool history, repair-loop interruption and retry caps cut off repeated broken fixes, and plan-preserving /compact plus 97% prompt-cache reuse back a public 84.7% Terminal-Bench 2.1 submission. Complements ZeroBurn and d
  <sub>★ 211 · TypeScript · Apache-2.0 · psh · pushed 2026-12-25 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://www.agav.dev/install.ps1 | iex`</sub>
- **[AOHP](https://github.com/aohp-os/aohp)** — Android Open Harness Project: an open-source OS-level agent harness built on AOSP that treats AI agents as first-class OS actors, redesigning service composition, agent interfaces, and information flow for personalized, efficient, and secure mobile interaction. It fills a rare gap by moving the scaffolding from an application layer down into the operating system itself, with early results reportin
  <sub>★ 165 · Python · Apache-2.0 · clone · pushed 2026-07-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone git@github.com:aohp-os/aohp.git`</sub>
- **[harness9](https://github.com/ZhangShenao/harness9)** — A local-first agent harness written in Go whose runtime is also published as a public Go SDK (github.com/ZhangShenao/harness9/v2): a minimal single-method Provider interface, custom tools from plain Go functions, and typed events via Run / RunStream. Worth studying for how an embeddable harness keeps cancellation, concurrent sessions on one agent, and tool-error feedback explicit, each shown by a
  <sub>★ 159 · Go · MIT · clone · pushed 2026-12-25 · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/ZhangShenao/harness9.git`</sub>
- **[OMK](https://github.com/dmae97/omk)** — Open-source AI coding agent for the terminal (TypeScript, MIT): switch models mid-session, add subagents when needed, and finish a goal only when your own check passes. Worth a look as a small reference for treating "done" as an acceptance gate rather than a model claim: /goal verify runs the check you choose after each settled turn, completes the goal only when it passes on the current workspace,
  <sub>★ 157 · TypeScript · MIT · script · pushed 2026-12-25 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://github.com/dmae97/omk/releases/latest/download/install.sh | sh`</sub>
- **[Spatial Harness](https://github.com/tmlr-group/Spatial-Harness)** — NeurIPS 2026 agent harness that grounds multimodal spatial reasoning in a stateful MuJoCo physics engine instead of text-only mental rotation: a Perceiver compiles input views into an explicit 3D world state, and a Reasoner runs closed-loop Python tool calls (set_camera, turn_*, move_*, get_distances, capture_image) over a persistent simulator — also packaged as a ~200-line MCP server. A concrete
  <sub>★ 153 · Python · Apache-2.0 · clone · pushed 2026-12-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/tmlr-group/Spatial-Harness.git`</sub>
- **[coleam00/your-claude-engineer](https://github.com/coleam00/your-claude-engineer)** — Agent harness with Slack, GitHub, and Linear integrations. Useful reference for how real-world tool wiring works inside a harness
  <sub>★ 141 · Python · MIT · source · pushed 2026-02-01 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/coleam00/your-claude-engineer.git`</sub>
- **[Mercury CLI](https://github.com/Whq02/MercuryCLI)** — Apache-2.0 terminal coding agent harness in which each session writes a handoff note when it finishes and the next session reads it once at startup alongside the project's pinned rules, while parallel crewmates work in isolated git worktrees under project file leases. Useful for seeing how state between sessions and several agents sharing one repository are handled in one harness
  <sub>★ 94 · Apache-2.0 · psh · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://mercury-cli.ai/install.ps1 | iex # Windows (x64 and arm64), in PowerShell 7 or Windows PowerShell 5.1`</sub>
- **[Squad](https://github.com/bradygaster/squad)** — Repository-native multi-agent orchestration framework built on GitHub Copilot. Initializes a persistent AI team (lead, frontend, backend, tester) as files inside your repo — knowledge compounds across sessions through committed history.md and decisions.md. The most accessible reference for teams that want multi-agent coordination without heavy infrastructure
  <sub>★ 16 · TypeScript · MIT · winget · pushed 2026-11-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`winget install --id bradygaster.Squad --exact`</sub>
- **[ZeroBurn](https://github.com/thoufeeque22/zeroburn)** — Model-agnostic hybrid local-and-cloud coding agent harness that cuts end-to-end multi-file ticket tokens by ~31–46% in controlled A/B tests (with 0% tax on small fixes) and tooling/context overhead by 70–98%. Worth studying for how it eliminates the blank-slate subagent tax and $O(N^2)$ log bloat: PreToolUse hooks auto-rewrite verbose test/lint commands into a 1-line quiet-cli.mjs wrapper (with SQ
  <sub>★ 16 · JavaScript · MIT · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/thoufeeque22/zeroburn.git`</sub>
- **[Anthropic Computer Use Demo](https://github.com/anthropics/anthropic-quickstarts/tree/main/computer-use-demo)** — Anthropic's reference harness for the screenshot-action loop: defines the screenshot, bash, and text_editor tool interface that makes desktop/browser control work. Essential reading before building any harness where the agent's primary sensory input is a rendered screen rather than structured API responses
  <sub>Python · MIT · in-repo · pushed 2026-12-21</sub>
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
  <sub>★ 149.3k · Python · Apache-2.0 · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/agent_skills/project-graveyard`</sub>
- **[awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)** — Curated resources, tools, and workflows specifically for Claude Code users
  <sub>★ 60.7k · Python · source · pushed 2026-12-25 · macOS</sub>
  <sub>`git clone https://github.com/hesreallyhim/awesome-claude-code.git`</sub>
- **[awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents)** — Curated list of AI agents and agent frameworks, organized by use case. Useful for surveying the landscape of what harnesses are being built around
  <sub>★ 31.5k · source · pushed 2026-12-05 · Win? · WSL2? · Linux?</sub>
  <sub>`git clone https://github.com/e2b-dev/awesome-ai-agents.git`</sub>
- **[awesome-mcp-servers](https://github.com/appcypher/awesome-mcp-servers)** — Comprehensive list of MCP servers for extending agents with external capabilities
  <sub>★ 5.9k · source · pushed 2026-05-06 · macOS</sub>
  <sub>`git clone https://github.com/appcypher/awesome-mcp-servers.git`</sub>
- **[Awesome Context Engineering](https://github.com/Meirtz/Awesome-Context-Engineering)** — Comprehensive survey on context engineering: prompt engineering, RAG, context window management, production AI systems
  <sub>★ 3.4k · MIT · source · pushed 2026-05-28 · Win?</sub>
  <sub>`git clone https://github.com/Meirtz/Awesome-Context-Engineering.git`</sub>
- **[Awesome Code as Agent Harness Papers](https://github.com/YennNing/Awesome-Code-as-Agent-Harness-Papers)** — Curated companion list to the *Code as Agent Harness* survey, organizing research on code-centric agentic systems across interface, mechanisms, and scaling layers. A focused research map for anyone building harnesses where code is the executable scaffold rather than just the output
  <sub>★ 788 · MIT · source · pushed 2026-05-20 · Win?</sub>
  <sub>`git clone https://github.com/YennNing/Awesome-Code-as-Agent-Harness-Papers.git`</sub>
- **[Awesome MCP Security](https://github.com/Puliczek/awesome-mcp-security)** — Papers, incident write-ups, scanners and gateways for Model Context Protocol security. Useful when deciding which MCP servers a harness can trust and how to restrict their tool calls
  <sub>★ 758 · CC0-1.0 · source · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Puliczek/awesome-mcp-security.git`</sub>
- **[DEEP-JLU/Awesome-Graph-Engineering](https://github.com/DEEP-JLU/Awesome-Graph-Engineering)** — August 2026 survey companion on graph engineering in the era of LLM agents, organizing research from model intelligence through individual intelligence (loop architecture, runtime orchestration, memory, environment feedback) to system intelligence (task graphs, agent coordination, state management). Its loop-architecture and state-management sections are a research-grade complement to this list, a
  <sub>★ 452 · MIT · source · pushed 2026-12-10</sub>
  <sub>`git clone https://github.com/DEEP-JLU/Awesome-Graph-Engineering.git`</sub>
- **[ICLR 2026 MemAgents Workshop](https://sites.google.com/view/memagent-iclr26/)** — Interdisciplinary workshop (April 27, Rio de Janeiro) covering episodic/semantic memory, knowledge graphs, vector databases, retrieval pipelines, temporal credit assignment, and context management for agentic systems. The canonical venue for memory architecture research and standards; accepts full papers (9pg), short papers (4pg), tiny papers (2pg)
  <sub>website</sub>
  <sub>`https://sites.google.com/view/memagent-iclr26/`</sub>

## Production Infrastructure &amp; Operations

- **[getagentseal/codeburn](https://github.com/getagentseal/codeburn)** — Free, local tool that tracks AI coding token usage and cost across 31 tools and agents by model, project, and task. Worth including because cross-tool cost visibility is the missing prerequisite for agent FinOps in multi-tool teams — most observability tools either require cloud upload or only cover a single provider
  <sub>★ 12.2k · TypeScript · MIT · npx · pushed 2026-12-25 · macOS</sub>
  <sub>`npx codeburn`</sub>
- **[truefoundry/trueforge](https://github.com/truefoundry/trueforge)** — TrueFoundry's open-source agent harness runtime: runs the execution loop, MCP tools, skills, sandboxing, approvals, context management, and session state, exposing it through a chat UI, HTTP API, and embeddable UI SDK. A concrete reference for turning a model-plus-tools stack into a production-grade agent without building the loop from scratch
  <sub>★ 7.4k · TypeScript · MIT · npx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @truefoundry/trueforge@latest`</sub>
- **[builderz-labs/mission-control](https://github.com/builderz-labs/mission-control)** — Self-hosted orchestration dashboard for agent task dispatch, multi-agent workflow coordination, and spend monitoring across gateways. The zero-external-dependency design (SQLite, single pnpm start) makes it the most practical open-source control plane for teams that need governance and cost visibility without building infrastructure from scratch
  <sub>★ 6.6k · TypeScript · MIT · docker · pushed 2026-12-21 · Win? · WSL2 · Linux · Docker</sub>
  <sub>`docker run --rm -p 127.0.0.1:3000:3000 ghcr.io/builderz-labs/mission-control:latest`</sub>
- **[kvcache-ai/AgentENV](https://github.com/kvcache-ai/AgentENV)** — Distributed platform for running agent environments at scale, powering Kimi K3's agentic RL training. Sub-50ms snapshot boot/resume, native fork support for parallel workflows, and overlaybd-based image loading make it the right infrastructure layer when your harness needs thousands of ephemeral sandboxes rather than a handful
  <sub>★ 3.9k · Rust · MIT · script · pushed 2026-12-25 · WSL2 · macOS · Linux · Docker</sub>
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
- **[Redesigning source control at Anthropic](https://www.anthropic.com/engineering/redesigning-source-control)** — Anthropic's October 13, 2026 account of agent-scale development breaking Git: merged changes went from ~2,500/day in May to 30,000+/day by September, CI performed ~25M checkouts daily, and the decentralized-clone model would have generated 600+ PB of daily traffic. Scion — a centralized, always-online VCS built by seven engineers in five months with server-side merges and blame, changeset-based st
  <sub>website</sub>
  <sub>`https://www.anthropic.com/engineering/redesigning-source-control`</sub>
- **[Building an Agentic Harness That Outlasts the Model](https://shopify.engineering/building-an-agentic-harness-that-outlasts-the-model)** — Shopify's July 2026 account of the security-vulnerability hunting harness it runs across 80+ production applications (300+ verified findings, $50–$300 per full scan, $5–$50 for diff-based incremental rescans): files partitioned at 20–30% of the context window to leave room for tool use, and verifier agents on a *different* model that must prove exploitability with real integration tests before a f
  <sub>website</sub>
  <sub>`https://shopify.engineering/building-an-agentic-harness-that-outlasts-the-model`</sub>
- **[System Optimizations for Cost-Efficient Agent Harnesses](https://arxiv.org/abs/2611.12122)** — November 2026 UC Berkeley systems paper that treats the harness as an optimization target *without forking it*: Agency interposes on unmodified Claude Code and Codex binaries via ptrace/cgroups, translating every LLM call, syscall, and file access into a shared format where hooks apply five harness-side optimizations — mechanical tool-output compaction (~14% token reduction), LightGBM-predicted co
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2611.12122`</sub>

## Adjacent Collections

- **[Picrew/awesome-agent-harness](https://github.com/Picrew/awesome-agent-harness)** — Implementation-first curated list (April 2026) with 150 entries, 84% GitHub projects, organized into 9 categories from harness architecture to sandboxing. The featured blogs section and catalog-style organization make it a strong complementary reference to this list's article-centric approach
  <sub>★ 2.1k · Python · source · pushed 2026-11-04 · macOS</sub>
  <sub>`git clone https://github.com/Picrew/awesome-agent-harness.git`</sub>
- **[VoltAgent/awesome-ai-agent-papers](https://github.com/VoltAgent/awesome-ai-agent-papers)** — Curated collection of 363+ arXiv papers from 2026 organized into five harness-relevant categories: Multi-Agent (51), Memory &amp; RAG (56), Eval &amp; Observability (79), Agent Tooling (95), AI Agent Security (82). Weekly updates make it the best single source for tracking research that will shape harness design decisions in 2026
  <sub>★ 2k · MIT · source · pushed 2026-12-22 · Win?</sub>
  <sub>`git clone https://github.com/VoltAgent/awesome-ai-agent-papers.git`</sub>
- **[RyanAlberts/best-of-Agent-Harnesses](https://github.com/RyanAlberts/best-of-Agent-Harnesses)** — A curated, ranked list of 124 agent harnesses, rescored weekly and published as machine-readable data with an MCP server. The most practical complement for discovering and comparing harnesses, and a rare example of a list built to be consumed by agents themselves
  <sub>★ 1.8k · Python · CC-BY-SA-4.0 · npx · pushed 2026-12-23 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx skills add https://github.com/RyanAlberts/best-of-Agent-Harnesses/tree/main/skills/<name>`</sub>
- **[bradAGI/awesome-cli-coding-agents](https://github.com/bradAGI/awesome-cli-coding-agents)** — Catalog of 80+ terminal-native AI coding agents (open-source and proprietary) plus the harnesses that orchestrate, sandbox, and extend them: session managers, parallel runners, autonomous loop infrastructure, and credential vaults. The most comprehensive reference for the CLI agent layer that most harness infrastructure is designed to host
  <sub>★ 1.6k · Python · source · pushed 2026-12-21 · macOS</sub>
  <sub>`git clone https://github.com/bradAGI/awesome-cli-coding-agents.git`</sub>
- **[EvoMap/awesome-agent-evolution](https://github.com/EvoMap/awesome-agent-evolution)** — April 2026 curated list covering agent evolution, memory systems, multi-agent architectures, and self-improvement. Complements this list with a forward-looking lens on the next generation of agent capabilities — where harnesses must adapt to agents that modify their own scaffolding over time
  <sub>★ 257 · JavaScript · source · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/EvoMap/awesome-agent-evolution.git`</sub>
- **[jiji262/awesome-harness-engineering](https://github.com/jiji262/awesome-harness-engineering)** — Focuses on platform delivery governance, IDP, GitOps, and AI-native engineering. Overlaps with this list on the platform engineering side; more Harness-the-company oriented
  <sub>★ 52 · source · pushed 2026-12-23 · Win? · WSL2? · Linux?</sub>
  <sub>`git clone https://github.com/jiji262/awesome-harness-engineering.git`</sub>
- **[danielrosehill/AI-Harnesses](https://github.com/danielrosehill/AI-Harnesses)** — April 2026 point-in-time snapshot of projects describing themselves as AI agent harnesses, organized into Resource Lists, Harness Runtimes, and Reference Implementations. Useful as a landscape survey of how the term "harness" is being applied across the ecosystem — from lightweight wrappers to full orchestration frameworks
  <sub>★ 18 · source · pushed 2026-11-03</sub>
  <sub>`git clone https://github.com/danielrosehill/AI-Harnesses.git`</sub>

Page **2** of 2, because this list is longer than the 512 KB GitHub will render in one file. In order: [1](harness-engineering.md) · **2**.

---

Snapshot 2026-12-25. Stars, language, licence and last-push come from the GitHub API and drift daily.

Filter the same data in the browser on the [Atlas site](https://aaa.jeremyfhall.com/catalog/). Spreadsheet edition: retired. The last copy, built 2026-10-22, stays available but is no longer updated. The website is the maintained edition. Its last workbooks: [dark](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-DARK.xlsx) · [light](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-LIGHT.xlsx).
