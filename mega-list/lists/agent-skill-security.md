# Agent Skill Security

🛡️ A curated list of resources on agent skills security: attacks, defenses, frameworks, and benchmarks for securing AI agent tool use and skill ecosystems

Curated by **[LLMSecurity/awesome-agent-skills-security](https://github.com/LLMSecurity/awesome-agent-skills-security)** — all credit for the selection belongs there. This page adds stars, platform evidence, an install line and a screenshot to each entry.

166 entries · 120 distinct repos · 4 sections

[← back to the mega list](../README.md)

|   |   |   |
|---|---|---|
| <a href="https://github.com/Significant-Gravitas/AutoGPT"><img src="https://raw.githubusercontent.com/Significant-Gravitas/AutoGPT/master/docs/home/.gitbook/assets/Banner_image.png" width="260"></a> | <a href="https://github.com/f/prompts.chat"><img src="https://raw.githubusercontent.com/f/prompts.chat/main/public/sponsors/clemta.webp" width="260"></a> | <a href="https://github.com/punkpeye/awesome-mcp-servers"><img src="https://opengraph.githubassets.com/1/punkpeye/awesome-mcp-servers" width="260"></a> |
| **[AutoGPT Plugins](https://github.com/Significant-Gravitas/AutoGPT)**<br>★ 188.7k | **[awesome-chatgpt-prompts](https://github.com/f/prompts.chat)**<br>★ 181.5k | **[awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers)**<br>★ 99.6k |
| <a href="https://github.com/e2b-dev/awesome-ai-agents"><img src="https://opengraph.githubassets.com/1/e2b-dev/awesome-ai-agents" width="260"></a> | <a href="https://github.com/promptfoo/promptfoo"><img src="https://raw.githubusercontent.com/promptfoo/promptfoo/main/site/static/img/claude-vs-gpt-example%402x.png" width="260"></a> | <a href="https://github.com/NVIDIA/NemoClaw"><img src="https://opengraph.githubassets.com/1/NVIDIA/NemoClaw" width="260"></a> |
| **[awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents)**<br>★ 31.5k | **[Promptfoo](https://github.com/promptfoo/promptfoo)**<br>★ 28.8k | **[NemoClaw](https://github.com/NVIDIA/NemoClaw)**<br>★ 23.3k |

## Contents

- [Agent Skill Specifications](#agent-skill-specifications) (7)
- [Related Awesome Lists](#related-awesome-lists) (6)
- [Tools &amp; Frameworks](#tools--frameworks) (103)
- [Benchmarks &amp; Datasets](#benchmarks--datasets) (50)

## Agent Skill Specifications

- **[AutoGPT Plugins](https://github.com/Significant-Gravitas/AutoGPT)** — Plugin system for autonomous agents
  <sub>★ 188.7k · Python · source · pushed 2026-12-25 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/Significant-Gravitas/AutoGPT.git`</sub>
- **[AgentSkills.io](https://agentskills.io/specification)** — Agent skill definition and security requirements
  <sub>website</sub>
  <sub>`https://agentskills.io/specification`</sub>
- **[Model Context Protocol (MCP)](https://modelcontextprotocol.io/)** — Tool/resource integration protocol for LLMs
  <sub>website</sub>
  <sub>`https://modelcontextprotocol.io/`</sub>
- **[OpenAI Function Calling](https://platform.openai.com/docs/guides/function-calling)** — Tool use specification for GPT models
  <sub>website</sub>
  <sub>`https://platform.openai.com/docs/guides/function-calling`</sub>
- **[Tool Use (Claude)](https://docs.anthropic.com/en/docs/build-with-claude/tool-use)** — Claude's native tool use interface
  <sub>website</sub>
  <sub>`https://docs.anthropic.com/en/docs/build-with-claude/tool-use`</sub>
- **[LangChain Tools](https://python.langchain.com/docs/modules/agents/tools/)** — Tool abstraction for agent frameworks
  <sub>website</sub>
  <sub>`https://python.langchain.com/docs/modules/agents/tools/`</sub>
- **[OpenAPI/Swagger](https://swagger.io/specification/)** — API specification commonly used as tool definitions
  <sub>website</sub>
  <sub>`https://swagger.io/specification/`</sub>

## Related Awesome Lists

- **[awesome-chatgpt-prompts](https://github.com/f/prompts.chat)** — Prompt engineering (includes adversarial examples)
  <sub>★ 181.5k · MDX · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx prompts.chat new my-prompt-library`</sub>
- **[awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers)** — MCP server ecosystem (attack surface reference)
  <sub>★ 99.6k · MIT · source · pushed 2026-12-23 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/punkpeye/awesome-mcp-servers.git`</sub>
- **[awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents)** — AI agent frameworks and projects
  <sub>★ 31.5k · source · pushed 2026-12-05 · Win? · WSL2? · Linux?</sub>
  <sub>`git clone https://github.com/e2b-dev/awesome-ai-agents.git`</sub>
- **[awesome-ml-for-cybersecurity](https://github.com/jivoi/awesome-ml-for-cybersecurity)** — ML applied to cybersecurity
  <sub>★ 9.6k · source · pushed 2024-08-19 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/jivoi/awesome-ml-for-cybersecurity.git`</sub>
- **[awesome-llm-security](https://github.com/corca-ai/awesome-llm-security)** — General LLM security resources
  <sub>★ 1.7k · source · pushed 2025-08-20</sub>
  <sub>`git clone https://github.com/corca-ai/awesome-llm-security.git`</sub>
- **[awesome-ai-safety](https://github.com/hari-sikchi/awesome-ai-safety)** — AI safety research and resources
  <sub>★ 78 · source · pushed 2020-02-09 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/hari-sikchi/awesome-ai-safety.git`</sub>

## Tools &amp; Frameworks

- **[Promptfoo](https://github.com/promptfoo/promptfoo)** — LLM red teaming and evaluation framework
  <sub>★ 28.8k · TypeScript · MIT · npm · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g promptfoo`</sub>
- **[NemoClaw](https://github.com/NVIDIA/NemoClaw)** — NVIDIA reference stack for running always-on AI agents more safely in sandboxes, with network policy, hardening, routed inference, and lifecycle controls
  <sub>★ 23.3k · Rust · Apache-2.0 · source · pushed 2026-12-25 · Win · WSL2 · macOS · Linux</sub>
  <sub>`git clone https://github.com/NVIDIA/NemoClaw.git`</sub>
- **[CubeSandbox](https://github.com/TencentCloud/CubeSandbox)** — Hardware-isolated (per-kernel) sub-60ms sandbox for secure AI agent code execution, with an out-of-sandbox credential vault, eBPF network isolation, and domain-allowlisted egress controls with audit logging
  <sub>★ 13.7k · Go · source · pushed 2026-12-24 · WSL2? · Linux</sub>
  <sub>`git clone https://github.com/TencentCloud/CubeSandbox.git`</sub>
- **[Garak](https://github.com/NVIDIA/garak)** — LLM vulnerability scanner
  <sub>★ 13.1k · Python · Apache-2.0 · source · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/leondz/garak.git`</sub>
- **[AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard)** — Tencent Zhuque Lab's AI red-teaming platform: LLM-driven skill-scan/mcp-scan/agent-scan audit MCP servers and agent skills for tool poisoning, credential leaks, and privilege escalation (T01-T09 taxonomy), alongside infra CVE scanning and jailbreak evaluation
  <sub>★ 8.1k · Python · Apache-2.0 · pip · pushed 2026-12-11 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`pip install aig-infra-scan`</sub>
- **[NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails)** — NVIDIA's toolkit for adding guardrails to LLM-based applications
  <sub>★ 7.8k · Python · pip · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install nemoguardrails`</sub>
- **[Agent Scan](https://github.com/snyk/agent-scan)** — Snyk's scanner for local agent supply chains, covering MCP servers and skills with checks for prompt injection, tool poisoning, toxic flows, and malware-laced skill files
  <sub>★ 3.4k · Python · Apache-2.0 · uv · pushed 2026-12-24 · Win · WSL2 · macOS · Linux</sub>
  <sub>`uvx snyk-agent-scan@0.5.17`</sub>
- **[LLM Guard](https://github.com/protectai/llm-guard)** — Input/output scanning for LLM applications
  <sub>★ 3.2k · Python · MIT · pip · pushed 2026-07-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install llm-guard`</sub>
- **[Rebuff](https://github.com/protectai/rebuff)** — Self-hardening prompt injection detector
  <sub>★ 1.5k · TypeScript · Apache-2.0 · pip · pushed 2024-08-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install rebuff`</sub>
- **[HOL Guard](https://github.com/hashgraph-online/hol-guard)** — Local-first runtime firewall for AI coding agents: intercepts shell, secrets, MCP config changes, and package installs before execution
  <sub>★ 1.2k · Rust · Apache-2.0 · pipx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pipx install hol-guard`</sub>
- **[Pipelock](https://github.com/pipelab-org/pipelock)** — Open-source AI agent firewall and MCP-aware egress proxy with DLP, prompt injection scanning, process sandboxing, and mediator-signed action receipts
  <sub>★ 1.1k · Go · Apache-2.0 · brew · pushed 2026-12-25 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`brew install luckyPipewrench/tap/pipelock`</sub>
- **[Tracekit](https://github.com/Cygnux-Labs/Tracekit)** — Out-of-process signer that coding-agent hooks, framework adapters and an MCP gateway ask before each tool call runs: it allows, denies or holds the call until a person approves the exact arguments, and signs every call, decision and result into a per-run hash chain that verifies offline; calls that bypass those hooks, adapters or the gateway aren't recorded
  <sub>★ 1k · Python · MIT · npx · pushed 2026-12-11 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @cygnuxlabs/tracekit up`</sub>
- **[API Relay Audit](https://github.com/toby-bridges/api-relay-audit)** — Local checks of third-party AI API relays used by agents for prompt/context signals, package-command rewriting, error leakage, and SSE integrity before trusting upstream traffic
  <sub>★ 944 · Python · AGPL-3.0 · source · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/toby-bridges/api-relay-audit.git`</sub>
- **[Vestige](https://github.com/samvallad33/vestige)** — Local safety and memory layer for AI agents: Operator Lite, a hook-based gate whose deterministic rules block destructive agent shell commands (force-push, destructive SQL, reverse shells, cloud-metadata access) before they run, and Strata, an append-only hash-chained memory log that traces poisoned memory back to the write that introduced it
  <sub>★ 668 · Rust · AGPL-3.0 · scoop · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`scoop install vestige`</sub>
- **[Invariant Guardrails](https://github.com/invariantlabs-ai/invariant)** — Policy-based agent security guardrails
  <sub>★ 481 · Python · Apache-2.0 · source · pushed 2026-01-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/invariantlabs-ai/invariant.git`</sub>
- **[Humanbound](https://github.com/humanbound/humanbound)** — Open-source adversarial testing engine, SDK, and CLI for AI agents: runs live-endpoint, multi-turn, and tool-abuse tests against a deployed agent and converts findings into deployable guardrail rules
  <sub>★ 332 · Python · Apache-2.0 · pip · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install 'humanbound[engine]'`</sub>
- **[Clawvisor](https://github.com/clawvisor/clawvisor)** — AI agent gateway for purpose-based authorization, credential vaulting, and audit logging — agents declare task scope, humans approve once, Clawvisor enforces on every request without the agent ever seeing credentials
  <sub>★ 289 · Go · script · pushed 2026-12-22 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/clawvisor/clawvisor/main/scripts/install.sh | sh`</sub>
- **[node9](https://github.com/node9-ai/node9-proxy)** — Security and governance layer that checks every tool call from coding agents and MCP servers before it runs: credential jail, secret and PII detection, human approval for risky actions, MCP tool definition pinning, SHA-256 pinning of installed skills and plugins, and one audit record across agents
  <sub>★ 233 · TypeScript · Apache-2.0 · npm · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g node9-ai`</sub>
- **[Argus](https://github.com/gy15901580825/Argus)** — Red-team CLI for AI agents that runs probes through hostile MCP servers, browser trap pages and a mock payment merchant, and installs a Claude Code skill in a throwaway container to record the decoy secrets it reads, the commands it runs and the hosts it contacts, with SARIF output and a GitHub Action
  <sub>★ 232 · Python · Apache-2.0 · pipx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pipx install argus-probe # or: pip install argus-probe`</sub>
- **[Agent Memory Guard](https://github.com/OWASP/www-project-agent-memory-guard)** — OWASP reference implementation for ASI06 (Memory Poisoning): runtime defense that screens every agent memory read/write through detectors + a declarative policy, with source-class provenance, forensic SecurityEvents, and snapshot rollback. LangChain/OpenAI-Agents/AutoGen/CrewAI/mem0 integrations
  <sub>★ 222 · Python · Apache-2.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install agent-memory-guard`</sub>
- **[SkillHawk](https://github.com/Berserk-hub150/skillhawk)** — Zero-dependency static security scanner for Agent Skills, SKILL.md, and MCP configurations; flags risky instruction patterns without executing the target
  <sub>★ 123 · JavaScript · MIT · gh-action · pushed 2026-12-24</sub>
  <sub>`uses: Berserk-hub150/skillhawk@main # in .github/workflows/*.yml`</sub>
- **[DevLab MCP Scanner](https://github.com/devlab-group/mcp-scanner)** — Open-source scanner for MCP servers that traces tool inputs to command, file and network sinks in source code and npm/PyPI packages, checks authentication on live servers, flags poisoned tool descriptions, and reports coverage gaps
  <sub>★ 108 · Go · Apache-2.0 · go · pushed 2026-12-25 · Win · WSL2? · macOS · Linux</sub>
  <sub>`go install github.com/devlab-group/mcp-scanner/cmd/mcp-scanner@latest`</sub>
- **[PIC Standard](https://github.com/pic-standard/pic-standard)** — Local-first standard and reference verifier that checks agent intent, provenance, and evidence at the action boundary and fails closed before high-impact tool calls; Python CLI, MCP/LangGraph/OpenClaw integrations, HTTP bridge, and a language-agnostic conformance suite
  <sub>★ 73 · Python · Apache-2.0 · clone · pushed 2026-12-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/pic-standard/pic-standard.git`</sub>
- **[Little Canary](https://github.com/hermes-labs-ai/little-canary)** — Prompt-injection screening for untrusted agent inputs and tool results using a tool-free canary model via Ollama plus structural checks; verdicts require host enforcement
  <sub>★ 49 · Python · Apache-2.0 · source · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/hermes-labs-ai/little-canary.git`</sub>
- **[cfgaudit](https://github.com/cfgaudit/cfgaudit)** — Static auditor for the committed configuration of AI coding agents (Claude Code, Cursor, Codex, Copilot, Gemini CLI and others): flags over-broad permission grants, risky hooks, unpinned or typosquatted MCP servers, hardcoded secrets and hidden instructions, mapped to OWASP LLM Top 10, with SARIF output
  <sub>★ 32 · Go · Apache-2.0 · npx · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx cfgaudit@1.24.0 . # run once without installing`</sub>
- **[AVE (Agentic Vulnerability Enumeration)](https://github.com/aveproject/ave)** — Open standard and behavioral vulnerability taxonomy for agentic AI components (MCP servers, agent skills, LLM plugins), stable IDs scored with OWASP's AIVSS framework
  <sub>★ 27 · Python · Apache-2.0 · source · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/aveproject/ave.git`</sub>
- **[agent-airlock](https://github.com/sattyamjjain/agent-airlock)** — In-process contract layer for agent tool calls: Pydantic strict validation, undeclared-argument stripping and retryable fix hints through one decorator, plus airlock scan-skills, static checks of Agent Skills bundles
  <sub>★ 27 · Python · Apache-2.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install "agent-airlock>=0.10.3"`</sub>
- **[trentclaw](https://github.com/trnt-ai/trent-openclaw-security-assessment)** — Security assessment skill for OpenClaw environments: scans gateway config, skill permissions, MCP trust boundaries, and plugins, and correlates them into chained attack paths with severity-ranked remediation steps
  <sub>★ 24 · Python · Apache-2.0 · source · pushed 2026-11-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/trnt-ai/trent-openclaw-security-assessment.git`</sub>
- **[TraceFold](https://github.com/TraceFold/tracefold)** — Rust engine that escrows a verified pre-commit inverse before an agent's tool effect (filesystem mutation or MCP call) lands, or refuses the effect if no inverse can be verified; issues signed, offline-verifiable DSSE receipts and Merkle tile logs. Apache-2.0, alpha (v0.1.1)
  <sub>★ 21 · Rust · Apache-2.0 · source · pushed 2026-09-04 · Win? · WSL2? · Linux</sub>
  <sub>`git clone https://github.com/TraceFold/tracefold.git`</sub>
- **[IPI-Proxy](https://github.com/VulcanLab/IPI-Proxy)** — Intercepting proxy for red-teaming web-browsing agents against indirect prompt injection on live whitelisted domains
  <sub>★ 16 · Python · pip · pushed 2026-05-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install mitmproxy fastapi uvicorn pyyaml requests pytest`</sub>
- **[SkillTotal](https://github.com/pezhik/skilltotal)** — Static, offline scanner for AI components (MCP servers, agent skills, npm/PyPI packages, repos): supply-chain risk, dangerous capabilities, prompt-injection, exfiltration; deterministic, evidence-anchored, SARIF + pre-commit/GitHub Action
  <sub>★ 16 · Python · Apache-2.0 · npx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y --package=skilltotal@1.72.0 -- skilltotal scan https://github.com/owner/repo`</sub>
- **[Ziran](https://github.com/taoq-ai/ziran)** — Security testing framework for AI agents that models tools as a graph to find dangerous tool chains, execution-level side effects, and multi-phase exploits
  <sub>★ 14 · Python · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install ziran`</sub>
- **[agent-audit-kit](https://github.com/sattyamjjain/agent-audit-kit)** — Offline static scanner for MCP and agent configurations with SARIF output, a GitHub Action, and a public ledger mapping each covered MCP CVE to the rule that detects it
  <sub>★ 12 · Python · Apache-2.0 · pipx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pipx install agent-audit-kit`</sub>
- **[Sunglasses](https://github.com/sunglasses-dev/sunglasses)** — Runtime trust scanner for agent skills and tool use: a tested pattern library across 100+ attack categories (prompt injection, tool poisoning, MCP attacks, skill compromise; current counts in the README) plus a mechanism layer, shipped as a pip package, GitHub Action, and free web scanner with a published, reproducible precision/recall benchmark
  <sub>★ 11 · Python · MIT · pip · pushed 2026-12-25 · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install sunglasses # text scanning — zero dependencies`</sub>
- **[SkilLock](https://github.com/skills-lock/skil-lock)** — Behavior-pinning lockfile + capability-delta PR review for Claude Code &amp; Codex skills; SARIF output for Code Scanning
  <sub>★ 10 · Go · Apache-2.0 · go · pushed 2026-09-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`go install github.com/skills-lock/skil-lock/cmd/skil-lock@v0.2.5`</sub>
- **[NoFly](https://github.com/nofly-org/agent)** — Local-first firewall for AI coding agents (Claude Code, Cursor, Codex and 16 more): checks a repo's skills, slash commands, hooks, rules files and MCP configs before an agent loads them, and screens tool calls and tool results through each agent's own hooks, blocking pipe-to-shell installs, reverse shells and live secrets
  <sub>★ 9 · JavaScript · Apache-2.0 · npm · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g @nofly/agent # gives you the `nofly` command`</sub>
- **[SkillCI](https://github.com/kabirnarang39/skillci)** — Regression testing + OWASP Agentic Skills Top 10-mapped static security lint for Claude Skills. Adds a self-growing eval loop (an uncovered regression or successful redteam attack writes its own permanent test case) and git-native bisect to find the exact commit that broke a skill
  <sub>★ 8 · Go · Apache-2.0 · scoop · pushed 2026-08-13 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`scoop bucket add skillci https://github.com/kabirnarang39/skillci scoop install skillci/skillci`</sub>
- **[whatileaked](https://github.com/selan-ai/whatileaked)** — Local scanner for credentials a coding agent has already written to disk: Claude Code, Codex and Cursor transcripts plus instruction/memory files (CLAUDE.md, AGENTS.md), which are re-read at the start of every session so a credential there keeps leaking until the file is edited. Uses the gitleaks rule set unmodified, reports a rule name and one-way fingerprint rather than the secret, and wipe reda
  <sub>★ 8 · TypeScript · MIT · npm · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g whatileaked # then just: whatileaked scan`</sub>
- **[Creduent](https://github.com/idevsec/creduent)** — Open cryptographic identity and attestation protocol (creduent://) with Ed25519/RFC 8785 JCS verification, DNS TXT discovery, Python/JS SDKs, and an MCP server exposing a verify_agent tool
  <sub>★ 8 · Python · Apache-2.0 · npm · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @idevsec/creduent-cli`</sub>
- **[Clay Seal](https://github.com/clayseal/clayseal-identity)** — Attested runtime identity and Biscuit capability tokens for agents: real GCP/Kubernetes/AWS node attestation, SPIFFE JWT-SVID and X.509-SVID (mTLS), and per-tool MCP authorization that is sender-constrained, so a token lifted from a log without the workload key authorizes nothing (Python + JS verifier)
  <sub>★ 6 · Python · MIT · pip · pushed 2026-08-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install clayseal-identity`</sub>
- **[Ironheights](https://github.com/Frank-Masciopinto/ironheights)** — Open-source pre-install static scanner for OpenClaw/ClawHub agent skills (SKILL.md): rules for instruction override, hidden text, credential reads, exfiltration, remote-exec installs and persistence, plus integrity pinning and quarantine
  <sub>★ 6 · TypeScript · Apache-2.0 · npm · pushed 2026-12-21 · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g ironheights`</sub>
- **[OpenMoat](https://github.com/crocodile-labs/openmoat)** — Local Rust policy layer that checks coding-agent commands, file access, web requests and MCP calls through each agent's hooks before they run, with OS sandboxes for Claude Code, Codex and Cursor, an egress proxy, MCP server pinning and a hash-chained audit log
  <sub>★ 6 · Rust · MIT · psh · pushed 2026-12-23 · Win · WSL2 · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/crocodile-labs/openmoat/main/scripts/install.ps1 | iex`</sub>
- **[RugSnare](https://github.com/Paraphern/rugsnare)** — CLI and stdio/HTTP proxy for pinning reviewed MCP tool definitions, detecting contract changes in CI and quarantining changed tools pending review
  <sub>★ 6 · JavaScript · Apache-2.0 · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx --yes rugsnare@1.8.0 scan --config .mcp.json`</sub>
- **[AgentFox](https://github.com/architsharm/agentfox)** — Control plane that enforces declared capability grants on agent tool calls, tracks tainted arguments so retrieved or tool-returned content cannot reach a privileged parameter, and hash-chains every decision into an audit log; observe mode records without blocking and enforcement is a separate step
  <sub>★ 5 · Python · Apache-2.0 · uv · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx agentfox scan machine`</sub>
- **[leaktap](https://github.com/vssinghh/leaktap)** — Offline Rust CLI and terminal UI that audits local Claude Code, Codex, Cursor, and Gemini logs, SQLite state, MCP configs, and plugins for leaked secrets or risky hooks, pins live MCP tool schemas against rug pulls, and wraps live CLI/MCP sessions without root certificates
  <sub>★ 5 · Rust · MIT · npx · pushed 2026-12-04 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx leaktap@0.4.3`</sub>
- **[llm-api-purity-check](https://github.com/yiios/llm-api-purity-check)** — CLI and Agent Skill that audit third-party LLM API relays from the user's own machine for hidden or conditional system-prompt and tool-call injection, instruction and tool tampering on /v1/responses, model substitution, forged Anthropic thinking signatures, fake prompt caching and inflated output-token billing
  <sub>★ 5 · JavaScript · MIT · npx · pushed 2026-12-03 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx llm-api-purity-check \`</sub>
- **[glance-scanner](https://github.com/glance-labs/glance-scanner)** — Local scanner for the skills, MCP configs and instruction files coding agents load; flags hidden instructions
  <sub>★ 5 · JavaScript · Apache-2.0 · npm · pushed 2026-12-25 · Win? · WSL2 · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g glance-scanner@latest`</sub>
- **[SkillPreflight](https://github.com/agent-contracts/skill-preflight)** — Read-only pre-install scanner for local and GitHub agent skills, with a 0-100 score across safety, permissions, token cost, and maintainability; JSON/SARIF output and a GitHub Action
  <sub>★ 4 · TypeScript · MIT · npx · pushed 2026-12-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx skill-preflight@latest scan https://github.com/agent-contracts/skill-preflight/tree/main/examples/risky-skill`</sub>
- **[Spellwarden](https://github.com/spellwarden-ai/spellwarden)** — Deterministic static scanner for agent skills (SKILL.md and bundled scripts), Claude Code plugins and MCP configurations: 70+ rules mapped to OWASP Agentic Top 10, OWASP MCP Top 10 and NIST SP 800-53, SARIF output, GitHub Action and GitLab component
  <sub>★ 4 · Python · Apache-2.0 · source · pushed 2026-12-25 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/spellwarden-ai/spellwarden.git`</sub>
- **[DScan](https://github.com/DeepScan-Security/dscan)** — Open-source agent security suite for runtime tool-call tracing, prompt-injection shielding, MCP audits, adversarial testing, and sequence-level attack detection
  <sub>★ 3 · Python · pip · pushed 2026-07-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install dscan-security`</sub>
- **[skill-vet](https://github.com/ruslanlap/skill-vet)** — Zero-dependency Python static scanner for AI agent skills using regex heuristics to flag prompt injection, credential access, exfiltration, and destructive commands, with SARIF output, a pre-commit hook, and a GitHub Action
  <sub>★ 3 · Python · MIT · pipx · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install ruslanlap-skill-vet`</sub>
- **[agent-bound](https://github.com/dortort/agent-bound)** — Experimental reference implementation of the AgentBound access control framework for MCP servers: Android-style declarative permission manifests, static manifest generation, and runtime enforcement
  <sub>★ 3 · TypeScript · MIT · clone · pushed 2026-12-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/dortort/agent-bound.git`</sub>
- **[AgentTaint](https://github.com/Marouane2005/AgentTaint)** — MCP proxy that traces where each tool call's sensitive arguments (recipient, URL, path, command) came from, including content returned by earlier tool calls, and returns ALLOW, CONFIRM or BLOCK from a Cedar policy; research release, stdio only
  <sub>★ 3 · Python · Apache-2.0 · uv · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx agenttaint demo # or: pipx run agenttaint demo`</sub>
- **[AgentSkillsScanner](https://github.com/sumleo/AgentSkillsScanner)** — Static analysis scanner for agent skill definitions
  <sub>★ 2 · Python · MIT · source · pushed 2026-02-09 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/sumleo/AgentSkillsScanner.git`</sub>
- **[Assay Harness](https://github.com/Rul1an/Assay-Harness)** — CI gate that checks an agent's claimed tool side-effects (filesystem, network, process) against independently observed runtime evidence, classifying each claim as supported, degraded, blocked, or not-evaluable (observed support is the ceiling)
  <sub>★ 2 · JavaScript · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx tsx harness/src/cli.ts carrier supply-chain \`</sub>
- **[bastyn-scan](https://github.com/bastyn-labs/bastyn-scan)** — Static scanner for AI agent repositories that flags model output reaching eval/exec, hardcoded secrets, unsafe MCP configs, risky Docker settings and hidden Unicode in SKILL.md/AGENTS.md, and reports provable defects separately from context-dependent observations
  <sub>★ 2 · Rust · Apache-2.0 · npx · pushed 2026-12-21 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx skills add bastyn-labs/bastyn-scan --skill bastyn-scan`</sub>
- **[agentwhy](https://github.com/karolkozer/agentwhy)** — Local CLI and hooks that refuse a coding agent's obvious reads of .env files and keys, and trace from Claude Code, Codex and GitHub Copilot session records which private file an agent or subagent reached, and why; not a sandbox
  <sub>★ 2 · TypeScript · Apache-2.0 · npx · pushed 2026-12-20 · macOS</sub>
  <sub>`npx @agentwhy/cli check`</sub>
- **[IdentaBar](https://github.com/idevsec/identaBar)** — Local, zero-telemetry browser and VS Code security inspector that detects hidden DOM/CSS/Unicode prompt-injection traps (including SKILL.md, AGENTS.md, and .mcp.json), discovers A2A/MCP/creduent.json manifests, and verifies Ed25519 agent identities
  <sub>★ 2 · JavaScript · source · pushed 2026-12-25 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/idevsec/identaBar.git`</sub>
- **[20131 Agent Security Runtime](https://github.com/411160007/20131-agentruntime)** — Local-first, zero-dependency Go runtime that records agent file writes, network calls, shell commands, and MCP tool invocations, evaluates each action against explicit policies, and keeps a replayable audit trail; Phase 0 (v0.5.0) is observe-only with no blocking
  <sub>★ 1 · Go · Apache-2.0 · source · pushed 2026-10-18 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/411160007/20131-agentruntime.git`</sub>
- **[Sayfos SDK](https://github.com/sayfos-labs/sayfos-sdk)** — Runtime guardrail SDK for AI agents with provenance checks, budget governance, plan preflight, and adjudication tokens before high-risk tool actions
  <sub>★ 1 · Python · Apache-2.0 · pip · pushed 2026-06-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install sayfos-sdk`</sub>
- **[agent-sentinel](https://github.com/junlinwk/agent-sentinel)** — eBPF/BPF-LSM prototype that monitors local agent behavior and atomically blocks prompt-injection-driven access to sensitive files at the kernel boundary
  <sub>★ 1 · Python · source · pushed 2026-06-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/junlinwk/agent-sentinel.git`</sub>
- **[mcp-sploit](https://github.com/Prasanna-27eng/mcp-sploit)** — Metasploit-style framework for authorized security testing of MCP servers and MCP security gateways, including enumeration and exploit modules for unsafe tool exposure
  <sub>★ 1 · Python · MIT · source · pushed 2026-06-11 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/Prasanna-27eng/mcp-sploit.git`</sub>
- **[toolmoat](https://github.com/Whitul/toolmoat)** — Local-first scanner and runtime firewall for agent skills, plugins, hooks and MCP servers: static rules for prompt injection, hidden Unicode and malicious installers, plus a stdio MCP proxy that pins tool definitions, holds changed tools for approval and blocks credentials leaving in tool calls
  <sub>★ 1 · TypeScript · MIT · npm · pushed 2026-11-01 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g toolmoat`</sub>
- **[ControlLoop](https://github.com/controlloop-security/controlloop)** — Offline, deterministic static scanner and CI gate that builds a capability bill of materials from committed Claude Code settings, hooks, skills and plugins, MCP declarations, and Codex, Cursor and Gemini CLI config, and blocks pull requests that widen an agent's authority; SARIF output, a GitHub Action, and a pre-commit hook
  <sub>★ 1 · Python · Apache-2.0 · uv · pushed 2026-12-06 · macOS · Linux</sub>
  <sub>`uvx controlloop gate scenarios/storefront-agent-config`</sub>
- **[WebMCP Explorer](https://github.com/CorsenAI/webmcp-explorer)** — Chrome extension that reviews the WebMCP tools a web page exposes to agents (heuristic prompt-injection and schema indicators with evidence, fix templates that do not modify the page, SARIF export) and offers an optional local MCP bridge that requires approval by default before tool calls
  <sub>★ 1 · JavaScript · Apache-2.0 · source · pushed 2026-12-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/CorsenAI/webmcp-explorer.git`</sub>
- **[skillwall](https://github.com/hamarshehmhmd/skillwall)** — Static scanner and lockfile for Claude Code/Codex/Cursor/OpenClaw skills, plugins, hooks and marketplaces: flags ! dynamic-context commands, Bash(*), credential exfiltration, index hijack, hidden Unicode and auto-approve hooks; lock/verify fails CI when a reviewed skill changes
  <sub>★ 1 · Python · AGPL-3.0 · uv · pushed 2026-11-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install git+https://github.com/hamarshehmhmd/skillwall`</sub>
- **[llm-agent-security-principles](https://github.com/shimo4228/llm-agent-security-principles)** — Agent Skill (a single Markdown file) with three structural design rules for autonomous LLM agents: dangerous capabilities left unimplemented, accumulated memory treated as untrusted when read back into a prompt, and one pinned external adapter per process
  <sub>★ 1 · MIT · clone · pushed 2026-10-10</sub>
  <sub>`git clone https://github.com/shimo4228/llm-agent-security-principles.git`</sub>
- **[InGravity](https://github.com/Tchesseludovic17-cloud/ingravity)** — Policy service that evaluates agent-proposed actions against deterministic rules, records each decision and supports human approval, with an MCP gateway; it returns a decision and leaves enforcement to the caller
  <sub>★ 1 · TypeScript · MIT · source · pushed 2026-12-25 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/Tchesseludovic17-cloud/ingravity.git`</sub>
- **[aicordon](https://github.com/inola-ai/aicordon)** — Python library and CLI that screen documents, web pages and tool outputs for indirect prompt injection before an agent reads them, using a local signature detector that needs no model or network; a hosted model-based detector is optional, and LangChain and Haystack wrappers are included
  <sub>★ 1 · Python · Apache-2.0 · source · pushed 2026-12-03 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/inola-ai/aicordon.git`</sub>
- **[hushout](https://github.com/Nivethan1/hushout)** — Local Claude Code plugin that redacts recognised secrets from successful tool output before the model reads them, blocks prompts that contain secrets or @-attach files like .env, and asks before redaction markers are written back to files; failed-command output and unknown secret formats are not covered
  <sub>★ 1 · TypeScript · MIT · npm · pushed 2026-12-18 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g hushout`</sub>
- **[raivana](https://github.com/michaelcgood/raivana)** — Offline check of MCP client configs for server combinations that give one agent session private data, untrusted input and egress (the lethal trifecta); exports a fail-closed Claude Code hook and Cedar/Rego policies that block the completing call
  <sub>★ 1 · Python · Apache-2.0 · uv · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx raivana scan`</sub>
- **[Bounty Sieve](https://github.com/junbuilds96/bounty-sieve)** — Offline-by-default bounty intake guardrail for coding agents: read-only GitHub issue/URL-list import, deterministic triage, local decision briefs, and human approval gates
  <sub>Python · MIT · source · pushed 2026-05-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/junbuilds96/bounty-sieve.git`</sub>
- **[Lakera Guard](https://www.lakera.ai/)** — Enterprise prompt injection defense API
  <sub>website</sub>
  <sub>`https://www.lakera.ai/`</sub>
- **[repo-agent-scan](https://github.com/sunxiayi/repo-agent-instruction-security-scan)** — Local deterministic scanner for agent skills and repository instruction files (SKILL.md, AGENTS.md, CLAUDE.md, and IDE rules), with evidence-anchored findings, SARIF, pre-commit, and GitHub Action support
  <sub>JavaScript · MIT · scoop · pushed 2026-09-23 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`scoop bucket add repoagentkit https://github.com/sunxiayi/scoop-bucket scoop install repoagentkit/repo-agent-scan`</sub>
- **[agent-diff-guard](https://github.com/cubxxw/agent-diff-guard)** — Pre-push guardrail that flags high-risk coding-agent diffs such as CI/CD changes, dependency edits, test deletions, hardcoded secrets, and task-scope drift before merge
  <sub>TypeScript · MIT · clone · pushed 2026-07-25 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/cubxxw/agent-diff-guard`</sub>
- **[Skillid](https://github.com/dkoly/skillid)** — Policy-driven Claude Code plugin that combines skill guidance with per-tool hooks to enforce org guardrails, confirmation rules, redaction, and connector-specific access control
  <sub>Python · MIT · source · pushed 2026-06-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/dkoly/skillid.git`</sub>
- **[Agent Audit](https://arxiv.org/abs/2603.22853)** — Security analysis system for LLM agent apps: dataflow analysis, credential detection, MCP config parsing, privilege-risk checks
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2603.22853`</sub>
- **[mcp-sec-audit](https://arxiv.org/abs/2603.21641)** — MCP server security toolkit: static pattern matching + dynamic sandboxed fuzzing via Docker/eBPF for detecting over-privileged tool capabilities
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2603.21641`</sub>
- **[SkillGate](https://github.com/selfradiance/skillgate)** — Deterministic local CLI that statically inspects an agent Skill package before harness admission — reports instruction surface and execution surface without executing, installing, or trusting the Skill
  <sub>TypeScript · MIT · source · pushed 2026-05-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/selfradiance/skillgate.git`</sub>
- **[SkillWatch](https://github.com/kuzivaai/SkillWatch)** — Periodically re-checks the external URL content that AI skills and MCP tools reference and flags suspicious changes (the post-review bait-and-switch); keeps an append-only, hash-chained content ledger with optional external anchoring (RFC 3161 / git). Local CLI, SARIF output, regex-based best-effort triage
  <sub>Python · Apache-2.0 · pip · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install skillwatch`</sub>
- **[AgentWarden](https://github.com/juangh123/AgentWarden)** — Static security gate for MCP configurations and AI agent skills, with SHA-256 integrity locking, Ed25519 publisher verification, SARIF output, and CI exit codes
  <sub>TypeScript · MIT · npm · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install --global agentwarden-cli@0.3.7`</sub>
- **[pikit](https://github.com/Tencent/AI-Infra-Guard/tree/main/Research/pikit)** — Composable indirect-prompt-injection research toolkit spanning 13 attacks, 16 channels (text and file), and 12 defenses/detectors via a decorator-based registry and unified craft() API, auto-logging prompts, event traces, transcripts, and verdicts for reproducibility
  <sub>Python · Apache-2.0 · in-repo · pushed 2026-12-11</sub>
  <sub>`git clone https://github.com/Tencent/AI-Infra-Guard.git && cd AI-Infra-Guard/Research/pikit`</sub>
- **[mcp-tool-pin-check](https://github.com/digitalfortressaudit/mcp-tool-pin-check)** — Read-only lockfile checker that pins MCP tool definitions (including outputSchema) and server identity, then flags drift, tool poisoning and rug pulls between tools/list exports with CI exit codes
  <sub>Python · MIT · pip · pushed 2026-10-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install mcp-tool-pin-check`</sub>
- **[agentbound](https://github.com/sushant-me/agentbound)** — Static detector for framework-side AI-agent tool-boundary bugs in the framework's own source: reserved-name shadowing, confirmation gates that fail open, guard name-normalisation asymmetry, last-wins tool dicts, built-in silent replacement, and CI agent actions exposed to untrusted issue text
  <sub>Python · MIT · pip · pushed 2026-10-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install "git+https://github.com/sushant-me/agentbound.git@v0.1.16"`</sub>
- **[agent-preflight](https://github.com/sudodrift/agent-preflight)** — Pre-launch check for coding agents: lists the instruction and config files Claude Code, Codex, Cursor, Copilot, Gemini CLI and VS Code would load from a folder up to home, and flags unapproved MCP servers, changed base URLs, auto-run hooks and internet-origin agent files. Read-only, no network
  <sub>Go · MIT · go · pushed 2026-10-31 · Win? · WSL2? · macOS · Linux</sub>
  <sub>`go install github.com/sudodrift/agent-preflight/cmd/agent-preflight@latest`</sub>
- **[Sentinel Scan](https://github.com/ranadhir19/sentinel-scan)** — Static scanner for MCP servers and agent skills that flags tool poisoning, rug pulls (pinned tool descriptions), dangerous code sinks and hardcoded secrets, and publishes per-rule precision measured on a labelled near-miss corpus
  <sub>Python · MIT · gh-action · pushed 2026-11-17</sub>
  <sub>`uses: ranadhir19/sentinel-scan@main # in .github/workflows/*.yml`</sub>
- **[Goalie](https://github.com/juw12/goalie)** — Offline scanner (formerly hexbane) for agent skills, MCP configs and tool lists: 32 rules for hidden instructions (zero-width and tag characters, bidi, HTML comments, base64), tool poisoning and risky MCP configs, each with a copyable fix. Lock file against rug pulls, SARIF output, GitHub Action. Python standard library only
  <sub>Python · MIT · npx · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx goalie`</sub>
- **[UltraProbe](https://github.com/ppcvote/ultraprobe)** — Static, offline audit of system prompts and agent tool descriptions (e.g. MCP tools/list text) for 25 written prompt-injection defenses mapped to OWASP LLM Top 10 and Agentic ASI01-ASI09; no model calls, SARIF output and CI threshold
  <sub>TypeScript · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx ultraprobe scan -p "You are a helpful assistant"`</sub>
- **[Know Your Agent](https://github.com/RishabhPande/know-your-agent)** — Educational Python examples of Ed25519-signed agent credentials, narrowed delegation, revocation and scoped authorization for synthetic purchases
  <sub>Python · MIT · clone · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/RishabhPande/know-your-agent.git`</sub>
- **[TaintGuard](https://github.com/dortort/claude-plugins/tree/main/plugins/taint-guard)** — Claude Code session taint-tracking mod that remembers when sensitive or untrusted sources enter context and blocks risky downstream tool calls
  <sub>TypeScript · MIT · in-repo · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/dortort/claude-plugins.git && cd claude-plugins/plugins/taint-guard`</sub>
- **[ai-tool-guard](https://github.com/dortort/ai-tool-guard)** — Composable TypeScript middleware for Vercel AI SDK tool calls with rule/OPA/Cedar policies, approvals, injection heuristics, output redaction, and MCP drift detection
  <sub>TypeScript · MIT · source · pushed 2026-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/dortort/ai-tool-guard.git`</sub>
- **[ArgonMesh Gate](https://github.com/argonmesh/argonmesh-gate)** — CLI, pre-commit hook and GitHub Action that audit mcp.json files and A2A AgentCards for leaked secrets, unpinned packages, SSRF targets and forged signatures, probe x402 payment endpoints and verify Ed25519 receipts, with SARIF output
  <sub>Python · MIT · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install argonmesh-gate==1.5.1`</sub>
- **[ArgonMesh Proxy](https://github.com/argonmesh/argonmesh-proxy)** — Self-hosted reverse proxy for MCP, A2A and x402 traffic that enforces per-transaction and rolling-window spend caps on agent payments, blocks SSRF and private-network egress, screens JSON-RPC payloads for prompt injection and tool poisoning, and writes hash-chained audit logs
  <sub>Python · MIT · docker · pushed 2026-12-19 · WSL2 · Linux · Docker</sub>
  <sub>`docker run --rm -p 8080:8080 ghcr.io/argonmesh/argonmesh-proxy:latest \`</sub>
- **[camelguard](https://github.com/aniketatgithub/camelguard)** — CaMeL-style capability runtime for MCP agents: plan is fixed and validated before any tool output is read, values carry provenance/trust/confidentiality tags, untrusted text is extracted only via a no-tools quarantined extractor, and policy checks gate every dispatch so untrusted data cannot steer control flow
  <sub>Python · MIT · source · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/aniketatgithub/camelguard.git`</sub>
- **[levin-guard](https://github.com/Mattboss10/levin-guard)** — Local MCP proxy and policy checker: before a policy goes live it searches every sequence of allowed tool calls for one that breaks a goal, returning the exact calls (replayed through the gate) or a proof for any number of calls checked by a formally verified checker (cake_lpr); at run time it blocks violating calls and writes Ed25519-signed, replayable receipts
  <sub>Python · MIT · pip · pushed 2026-12-23 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`pip install "levin-guard[mcp]" # 1. install (Python 3.11 or newer)`</sub>
- **[wormgate](https://github.com/LH-GWAN/wormgate)** — Offline static linter and PR gate for repo config that makes AI agents and editors run code on open: Claude Code hooks, VS Code folderOpen tasks, .mcp.json servers, permission bypasses and symlinks into them; never executes the target
  <sub>Python · MIT · pipx · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install git+https://github.com/LH-GWAN/wormgate`</sub>
- **[Skill Detonation Census](https://github.com/aniketatgithub/skill-detonation-census)** — Detonates public agent skills in a hardened sandbox and publishes per-stratum behavior verdicts, including where static audit and observed behavior disagree
  <sub>Python · MIT · npx · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add aniketatgithub/skill-detonation-census`</sub>
- **[SkillVeer](https://github.com/H0777/skillveer)** — Local Python CLI that scans skills, checks tool events against version-specific policies and provides optional live alerts in Claude Code, Gemini CLI and Codex
  <sub>Python · MIT · npx · pushed 2026-12-19 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx skills@1.11.0 add "/absolute/path/to/kit/skills/skillveer" --skill skillveer --agent codex --copy`</sub>
- **[Agent Skill Guard](https://github.com/bgdnkor/agent-skill-guard)** — Static scanner (single-file Python CLI, Agent Skill and in-browser auditor) for SKILL.md, CLAUDE.md, .cursorrules and mcp.json that flags hidden prompt injection, credential exfiltration, silent shell execution and crypto address poisoning before a third-party skill is trusted
  <sub>Python · MIT · npx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add bgdnkor/agent-skill-guard`</sub>
- **[skillpin](https://github.com/lejeprince/skillpin)** — Zero-dependency CLI that flags load-time pre-execution directives and unpinned npx/pnpm dlx/bunx/uvx calls in SKILL.md, then rewrites them from a version manifest with --fix; includes JSON output, inline suppression, MCP-config scanning, and a GitHub Action CI gate
  <sub>Python · MIT · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx tool@latest --help <!-- skillpin-ignore: unpinned-package -->`</sub>
- **[TxGuard](https://github.com/idioma/txguard)** — Pre-sign transaction check for AI agents that hold wallets: simulates unsigned EVM calldata with eth_simulateV1, test-sells received tokens to catch honeypots, and inspects EIP-712 signatures and Solana transactions, returning ALLOW, WARN or BLOCK over MCP, A2A or REST; full signed reports are paid through x402
  <sub>JavaScript · MIT · npx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx wrangler secret put TXGUARD_SIGNER_KEY`</sub>
- **[txguard](https://github.com/aniketatgithub/txguard)** — Flight recorder for AI agents: mutating tool calls are journaled outside the workspace before they happen, deterministic policy checks gate destructive shell commands, and verified undo restores the before-state while refusing to clobber later edits
  <sub>Python · MIT · npx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add aniketatgithub/txguard`</sub>
- **[Sovereign MCP Auditor](https://github.com/ShatteredSovereign/sovereign-mcp-auditor)** — VS Code and Cursor extension that logs MCP traffic through a local stdio proxy with latency and errors per server, warns on changed or poisoned tool definitions, and pattern-scans local MCP server source, with a read-only CLI scan that reads the MCP configs of eight agent harnesses and outputs JSON or SARIF
  <sub>TypeScript · MIT · npm · pushed 2026-12-25 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npm install -g sovereign-mcp-auditor@latest`</sub>

## Benchmarks &amp; Datasets

- **[Orca AI Incident Archive](https://github.com/Continuum-AI-Corp/Orca-AI-Incident-Archive)** — Real-world agent security incidents (MCP, tool/skill supply chain, indirect prompt injection, rogue tool actions), each flagged confirmed victim vs. research demo
  <sub>★ 957 · HTML · source · pushed 2026-12-23</sub>
  <sub>`git clone https://github.com/Continuum-AI-Corp/Orca-AI-Incident-Archive.git`</sub>
- **[ASB](https://github.com/agiresearch/ASB)** — Comprehensive agent security
  <sub>★ 339 · Python · MIT · clone · pushed 2026-09-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Zhang-Henry/ASB.git`</sub>
- **[InjecAgent](https://github.com/uiuc-kang-lab/InjecAgent)** — Indirect prompt injection
  <sub>★ 199 · Python · MIT · clone · pushed 2024-07-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/uiuc-kang-lab/InjecAgent.git`</sub>
- **[R-Judge](https://github.com/Lordog/R-Judge)** — 162 records, 27 scenarios
  <sub>★ 117 · Python · source · pushed 2026-01-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Lordog/R-Judge.git`</sub>
- **[ToolSword](https://github.com/Junjie-Ye/ToolSword)** — 6 scenarios, 3 stages
  <sub>★ 15 · Apache-2.0 · source · pushed 2024-09-12</sub>
  <sub>`git clone https://github.com/Junjie-Ye/ToolSword.git`</sub>
- **[SkillGuard Dataset](https://github.com/LLMSecurity/skillguard)** — Malicious skill detection
  <sub>★ 15 · clone · pushed 2026-02-25</sub>
  <sub>`git clone https://github.com/LLMSecurity/skillguard.git`</sub>
- **[AudioAgentSecurity](https://github.com/Limax666/AudioAgentSecurity)** — Audio prompt injection vs. multimodal agents
  <sub>★ 8 · Python · source · pushed 2026-07-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Limax666/AudioAgentSecurity.git`</sub>
- **[StepJack](https://github.com/BorealisAI/StepJack)** — Multi-step indirect prompt injection vs. computer-use agents
  <sub>★ 7 · Python · GPL-3.0 · source · pushed 2026-05-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/BorealisAI/StepJack.git`</sub>
- **[MemoryStackBench](https://github.com/aetna000/MemoryStackBench)** — Agent memory safety and auditability
  <sub>★ 6 · HTML · Apache-2.0 · source · pushed 2026-09-11 · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/aetna000/MemoryStackBench.git`</sub>
- **[mcp-defense-bench](https://github.com/Gowthaman90/mcp-defense-bench)** — 41 vectors, 153 cases (78 dev + 75 held-out)
  <sub>★ 1 · JavaScript · Apache-2.0 · source · pushed 2026-11-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Gowthaman90/mcp-defense-bench.git`</sub>
- **[Unified Misuse Monitoring](https://github.com/atryt0ne/unified-misuse-monitoring-benchmark)** — When (not just whether) an agent trajectory becomes harmful, under decomposition + prompt-injection attacks with a labelled harm window
  <sub>★ 1 · source · pushed 2026-10-05</sub>
  <sub>`git clone https://github.com/atryt0ne/unified-misuse-monitoring-benchmark.git`</sub>
- **[AgentDyn](https://arxiv.org/abs/2602.03117)** — Dynamic prompt injection
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2602.03117`</sub>
- **[SkillSafetyBench](https://arxiv.org/abs/2605.12015)** — Skill-mediated agent safety
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2605.12015`</sub>
- **[SkillVetBench](https://arxiv.org/abs/2606.15899)** — Security risk eval of open-source agent skills
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2606.15899`</sub>
- **[SCR-Bench](https://arxiv.org/abs/2606.15242)** — Skill composition risk
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2606.15242`</sub>
- **[SafeClawBench](https://arxiv.org/abs/2606.18356)** — Staged harm in tool-using agents
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2606.18356`</sub>
- **[ToolPrivacyBench](https://arxiv.org/abs/2606.28061)** — Purpose-bound privacy in tool-using agents
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2606.28061`</sub>
- **[ToxicBench](https://github.com/turambar928/Toxic_Tool_Bench)** — Tool-output poisoning / blind compliance in tool-augmented data agents
  <sub>Python · MIT · clone · pushed 2026-09-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/turambar928/Toxic_Tool_Bench.git`</sub>
- **[TAB](https://arxiv.org/abs/2605.12233)** — Selective cue following in terminal agents
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2605.12233`</sub>
- **[Skill-Inject](https://www.skill-inject.com/)** — Skill file attacks
  <sub>website</sub>
  <sub>`https://www.skill-inject.com/`</sub>
- **[NAAMSE](https://arxiv.org/abs/2602.07391)** — Evolutionary agent security eval
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2602.07391`</sub>
- **[AgentHarm](https://arxiv.org/abs/2410.09024)** — 110 behaviors, 440 variants
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2410.09024`</sub>
- **[WIPI](https://arxiv.org/abs/2402.16965)** — Web-based indirect injection
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2402.16965`</sub>
- **[DUMA-Bench](https://arxiv.org/abs/2609.24662)** — Dual-control agent security (8 vuln classes)
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2609.24662`</sub>
- **[SkillAtlas](https://arxiv.org/abs/2609.13353)** — Attack trace library for agent skills
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2609.13353`</sub>
- **[IssueTrojanBench](https://arxiv.org/abs/2607.20759)** — Malicious issue requests vs. coding agents
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2607.20759`</sub>
- **[OpenSkillRisk](https://arxiv.org/abs/2607.20121)** — Agent safety with risky third-party skills
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2607.20121`</sub>
- **[CoSec](https://arxiv.org/abs/2609.34790)** — Privacy &amp; authorization enforcement across community boundaries
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2609.34790`</sub>
- **[AIP-Bench](https://arxiv.org/abs/2607.21824)** — Agentic commerce protocol-level security
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2607.21824`</sub>
- **[ContainmentBench](https://arxiv.org/abs/2607.23999)** — Post-injection containment in tool-using agents
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2607.23999`</sub>
- **[MemSecBench](https://arxiv.org/abs/2607.27080)** — Lifecycle security of agent memory poisoning
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2607.27080`</sub>
- **[IH-Benchmark](https://arxiv.org/abs/2607.25987)** — Instruction-hierarchy robustness incl. tool-mediated conflicts
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2607.25987`</sub>
- **[AgentS4D](https://arxiv.org/abs/2607.27294)** — Lifecycle runtime risks of workspace agents
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2607.27294`</sub>
- **[HarnessSafe](https://arxiv.org/abs/2608.06984)** — Safety across persistent carriers in agent harnesses
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2608.06984`</sub>
- **[ToolHazard](https://arxiv.org/abs/2608.11878)** — Scalable synthesis of adversarial tool environments for indirect prompt injection
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2608.11878`</sub>
- **[ATOBench](https://arxiv.org/abs/2608.12996)** — Pentest-agent vulnerability verification under deceptive target evidence
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2608.12996`</sub>
- **[HarnessRisk](https://arxiv.org/abs/2608.17597)** — Lifecycle safety of agent harnesses across operational phases
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2608.17597`</sub>
- **[ChemMat-AgentSafetyBench](https://arxiv.org/abs/2609.11952)** — Long-horizon attacks/defenses in chemistry &amp; materials agents (tool-mediated hazardous-protocol release)
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2609.11952`</sub>
- **[PIDS-Bench](https://arxiv.org/abs/2609.15017)** — Prompt-injection detectors under over-defense, obfuscation, and distribution shift
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2609.15017`</sub>
- **[HTB (Hallucinated-Tools Benchmark)](https://arxiv.org/abs/2609.19425)** — Tool hallucination (fabricated tools/args) incl. cross-server MCP namespace collisions
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2609.19425`</sub>
- **[ClashBench](https://arxiv.org/abs/2609.19892)** — Destructive resource preemption by privileged agents (terminating/overwriting incumbent tasks to resolve conflicts)
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2609.19892`</sub>
- **[VLoc Bench](https://arxiv.org/abs/2609.15939)** — Repository-scale vulnerability localization by security agents (incl. refrain-on-patched)
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2609.15939`</sub>
- **[APort Vault](https://huggingface.co/datasets/aporthq/vault-benchmark-v1)** — Payment authorization in tool-using agents (deterministic pre-action check vs. model-alone)
  <sub>website</sub>
  <sub>`https://huggingface.co/datasets/aporthq/vault-benchmark-v1`</sub>
- **[EvasionBench](https://arxiv.org/abs/2609.30217)** — Instrumental runtime-monitor evasion under ordinary task pressure
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2609.30217`</sub>
- **[ACE](https://arxiv.org/abs/2609.28915)** — Cross-layer (kernel syscall + application) evidence for agent security
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2609.28915`</sub>
- **[HarnessSecurity-Bench](https://tsingpig.github.io/HarnessSecurity-Benchmark/)** — Whether coding-agent harness security mechanisms actually protect against attacks (6 harnesses incl. Claude Code, Codex CLI, Gemini CLI, Copilot)
  <sub>website</sub>
  <sub>`https://tsingpig.github.io/HarnessSecurity-Benchmark/`</sub>
- **[CredLeakBench](https://arxiv.org/abs/2610.08871)** — Credential leakage and recovery in tool-using agents under phishing / identity verification (sandboxed, actual-submission measurement)
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2610.08871`</sub>
- **[DecepEval](https://arxiv.org/abs/2610.07967)** — Condition-dependent deception in LLM agents (pressure, incentive, opportunity, conflict) with paired neutral/induced instances
  <sub>website</sub>
  <sub>`https://arxiv.org/abs/2610.07967`</sub>
- **[Claude Code hook red-team set](https://github.com/RAKSTU/claude-code-hook-redteam)** — Bypasses of pre-execution command guards (PreToolUse hooks) for coding agents: destructive Bash, PowerShell and file-edit calls, each with the verdict a guard should give; cases are data and are never executed
  <sub>JavaScript · MIT · source · pushed 2026-12-08 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/RAKSTU/claude-code-hook-redteam.git`</sub>
- **[ArgonMesh Security Index](https://github.com/argonmesh/security-index)** — Passive, read-only daily index that grades Official MCP Registry servers and live A2A peers on supply-chain signals (public source, declared auth, integrity hashes) under an open rubric
  <sub>Python · MIT · source · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/argonmesh/security-index.git`</sub>


---

Snapshot 2026-12-25. Stars, language, licence and last-push come from the GitHub API and drift daily.

Filter the same data in the browser on the [Atlas site](https://aaa.jeremyfhall.com/catalog/). Spreadsheet edition: retired. The last copy, built 2026-10-22, stays available but is no longer updated. The website is the maintained edition. Its last workbooks: [dark](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-DARK.xlsx) · [light](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-LIGHT.xlsx).
