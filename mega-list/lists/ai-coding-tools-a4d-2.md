# AI Coding Tools (a4d)

A curated list of AI-powered coding tools

Curated by **[ai-for-developers/awesome-ai-coding-tools](https://github.com/ai-for-developers/awesome-ai-coding-tools)** — all credit for the selection belongs there. This page adds stars, platform evidence, an install line and a screenshot to each entry.

963 entries · 497 distinct repos · 19 sections

[← back to the mega list](../README.md)

Page **2** of 2, because this list is longer than the 512 KB GitHub will render in one file. In order: [1](ai-coding-tools-a4d.md) · **2**.

## Contents

- [DevOps and Infrastructure](#devops-and-infrastructure) (24)
- [Security](#security) (32)

## DevOps and Infrastructure

<sub>Entries 12–24 of 24. The rest are on this page's other parts, linked above and below.</sub>

- **[Terraform Cloud](https://www.terraform.io/cloud)** — IaC platform with AI-powered policy suggestions
  <sub>website</sub>
  <sub>`https://www.terraform.io/cloud`</sub>
- **[Spacelift](https://spacelift.io/)** — AI-powered infrastructure automation with policy as code
  <sub>website</sub>
  <sub>`https://spacelift.io/`</sub>
- **[Sysdig](https://sysdig.com/)** — Cloud security and monitoring with AI threat detection
  <sub>website</sub>
  <sub>`https://sysdig.com/`</sub>
- **[LambdaTest](https://www.lambdatest.com/)** — AI-powered cross-browser testing platform
  <sub>website</sub>
  <sub>`https://www.lambdatest.com/`</sub>
- **[Infracost](https://www.infracost.io/)** — Cloud cost estimation in pull requests for Terraform/Pulumi
  <sub>website</sub>
  <sub>`https://www.infracost.io/`</sub>
- **[Jenkins X](https://jenkins-x.io/)** — Cloud-native CI/CD with AI-enhanced automation
  <sub>website</sub>
  <sub>`https://jenkins-x.io/`</sub>
- **[DeployRamp](https://www.deployramp.com)** — AI-powered feature flagging platform that can automatically wrap PRs in feature flags
  <sub>website</sub>
  <sub>`https://www.deployramp.com`</sub>
- **[Middleware](https://middleware.io/)** — Full stack observability platform with AI SRE Agent
  <sub>website</sub>
  <sub>`https://middleware.io/`</sub>
- **[Kuberns](https://kuberns.com/)** — Agentic AI deployment platform that auto-detects tech stacks, provisions infrastructure, and deploys applications from GitHub repositories with zero configuration
  <sub>website</sub>
  <sub>`https://kuberns.com/`</sub>
- **[DownForAI](https://downforai.com/)** — Real-time status monitoring for 800+ AI services including ChatGPT, Claude, Gemini, Midjourney, and Groq. Tracks uptime, latency, and community outage reports
  <sub>website</sub>
  <sub>`https://downforai.com/`</sub>
- **[Runtime Cloud](https://withruntime.com)** — Firecracker microVM sandboxes for AI agents, billed on active CPU ($0.025 per vCPU-hour) with no plan fee; pause and wake with memory kept, and E2B/Daytona SDK-compatible
  <sub>website</sub>
  <sub>`https://withruntime.com`</sub>
- **[Sandscale](https://sandscale.dev)** — Sandbox for AI coding agents: each run gets its own Firecracker microVM, with MCP support for Claude Code, Codex and Cursor and a TypeScript SDK. Free plan available
  <sub>website</sub>
  <sub>`https://sandscale.dev`</sub>
- **[Vidai Control Room](https://vidaicontrol.com/platform/)** — AI gateway run inside your own network that puts Codex and other coding agents on any model under the same budgets, data masking and model rules; free Community edition
  <sub>website</sub>
  <sub>`https://vidaicontrol.com/platform/`</sub>

## Security

- **[Bearer CLI](https://github.com/Bearer/bearer)** — Open-source static security analysis for sensitive data exposure and GDPR/PCI compliance
  <sub>★ 2.8k · Go · brew · pushed 2026-11-30 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`brew install bearer/tap/bearer`</sub>
- **[Pipelock](https://github.com/pipelab-org/pipelock)** — Open-source firewall for AI coding agents that scans HTTP and MCP traffic routed through its proxies to block secret leaks, prompt injection, and unsafe tool calls
  <sub>★ 1k · Go · Apache-2.0 · brew · pushed 2026-12-02 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`brew install luckyPipewrench/tap/pipelock`</sub>
- **[CybeDefend](https://github.com/CybeDefend/cybedefend)** — Open source Snyk alternative: one command in your coding agent runs SAST, SCA and secrets scanners, then the agent hunts business logic flaws and proves each with an exploit test
  <sub>★ 234 · TypeScript · AGPL-3.0 · npx · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add CybeDefend/cybedefend -g`</sub>
- **[repo-forensics](https://github.com/alexgreensh/repo-forensics)** — Offline security scanner for AI-agent repos, skills, plugins, and MCP servers; detects prompt injection, credential theft, and manifest drift
  <sub>★ 214 · Python · gh-action · pushed 2026-12-01</sub>
  <sub>`uses: alexgreensh/repo-forensics@main # in .github/workflows/*.yml`</sub>
- **[How Could I Be Hacked](https://github.com/sandhiveio/How-Could-I-Be-Hacked)** — Coding-agent skill that adapts security checks from open-source reviews to PR diffs and reports local results and coverage beyond existing tests
  <sub>★ 35 · Python · MIT · npx · pushed 2026-11-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add sandhiveio/How-Could-I-Be-Hacked --skill how-could-i-be-hacked`</sub>
- **[GuardLink](https://github.com/Bugb-Technologies/guardlink)** — Open-source (MIT) threat modeling as code: security annotations in source comments form the threat model, which is validated and diffed in CI, exported as SARIF, and kept current by AI coding agents (Claude Code, Cursor, Codex) through its MCP server and agent instruction files
  <sub>★ 23 · TypeScript · MIT · npm · pushed 2026-11-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g guardlink`</sub>
- **[Phantom](https://github.com/ashlrai/phantom-secrets)** — Open-source local proxy and MCP server that replaces project secrets with phm_ placeholders so Claude Code, Cursor, Windsurf and Codex can work in a repo without real API keys entering their context
  <sub>★ 20 · Rust · MIT · source · pushed 2026-12-02 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/ashlrai/phantom-secrets.git`</sub>
- **[Sunglasses](https://github.com/sunglasses-dev/sunglasses)** — Local scanner with a Claude Code PreToolUse hook that blocks credential paths and policy violations before a tool runs, and scans text and files for prompt injection with 1,554 patterns across 118 categories
  <sub>★ 11 · Python · MIT · pip · pushed 2026-12-02 · WSL2 · macOS? · Linux? · Docker</sub>
  <sub>`pip install sunglasses # text scanning — zero dependencies`</sub>
- **[Tokenhush](https://github.com/fregie/tokenhush)** — Local loopback gateway that replaces secrets and PII in AI coding tool requests with reversible placeholders before they reach the model provider, then restores them in the response. No MITM or root certificate
  <sub>★ 7 · Go · Apache-2.0 · go · pushed 2026-10-10 · Win · WSL2? · macOS · Linux</sub>
  <sub>`go install github.com/fregie/tokenhush/cmd/tokenhush@main`</sub>
- **[SIwithin](https://github.com/metahumansworld/SIwithin)** — Runs Claude Code unattended inside a macOS sandbox-exec fence (home refused whole), under a true-dollar budget enforced three times, with one ledger line and a verifiable sha256 receipt per run
  <sub>★ 5 · Python · Apache-2.0 · clone · pushed 2026-11-16 · macOS</sub>
  <sub>`git clone https://github.com/metahumansworld/SIwithin`</sub>
- **[SafetyCard](https://github.com/safetycard/safetycard)** — Safety-check MCP servers and AI agents against the OWASP agentic Top 10, and get the safest setup to run them
  <sub>★ 3 · Python · MIT · npx · pushed 2026-10-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add safetycard/safetycard --global --agent codex`</sub>
- **[gate.cat](https://github.com/BGMLAI/gate.cat)** — Deterministic, fail-closed action veto for AI coding agents that blocks irreversible shell commands (rm -rf, DROP TABLE, terraform destroy) and secret exfiltration before they run, with no LLM in the veto path. Works as a Claude Code hook, a gated shell for any CLI agent, or a local OpenAI-API proxy
  <sub>★ 2 · Python · Apache-2.0 · pip · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install gate.cat # core (inside a venv)`</sub>
- **[Checkmarx](https://checkmarx.com/)** — AI-enhanced SAST with comprehensive vulnerability detection
  <sub>website</sub>
  <sub>`https://checkmarx.com/`</sub>
- **[GitGuardian](https://www.gitguardian.com/)** — Monitors codebases for leaked secrets, API keys, and credentials
  <sub>website</sub>
  <sub>`https://www.gitguardian.com/`</sub>
- **[Mend (WhiteSource)](https://www.mend.io/)** — Open-source security and license compliance
  <sub>website</sub>
  <sub>`https://www.mend.io/`</sub>
- **[JFrog Xray](https://jfrog.com/xray/)** — Security and compliance scanning for DevOps pipelines
  <sub>website</sub>
  <sub>`https://jfrog.com/xray/`</sub>
- **[Nullify.ai](https://nullify.ai/)** — AI-powered security vulnerability detection
  <sub>website</sub>
  <sub>`https://nullify.ai/`</sub>
- **[Gecko Security](https://gecko.security/)** — AI security analysis for code
  <sub>website</sub>
  <sub>`https://gecko.security/`</sub>
- **[Corgea](https://corgea.com/)** — AI-native application security
  <sub>website</sub>
  <sub>`https://corgea.com/`</sub>
- **[HackerOne Code](https://www.hackerone.com/product/code)** — AI + human expertise for context-aware vulnerability detection
  <sub>website</sub>
  <sub>`https://www.hackerone.com/product/code`</sub>
- **[Endor Labs](https://www.endorlabs.com/ai-code-security-review)** — AI code review for security risks and architectural vulnerabilities
  <sub>website</sub>
  <sub>`https://www.endorlabs.com/ai-code-security-review`</sub>
- **[Code Intelligence CI Fuzz](https://www.code-intelligence.com/)** — AI-automated fuzz testing for C/C++
  <sub>website</sub>
  <sub>`https://www.code-intelligence.com/`</sub>
- **[Vulert](https://vulert.com/)** — Detects vulnerabilities in open-source dependencies without accessing your code
  <sub>website</sub>
  <sub>`https://vulert.com/`</sub>
- **[Agentprobe](https://agentprobe.fly.dev/)** — Free agentic commerce readiness scorer. Probes any URL across 13 signals (llms.txt, OpenAPI spec, MCP endpoint, catalog API, quote API, checkout, payment rails, fulfillment proof) and returns a 0–110 score with a CERTIFIED badge. MCP server available at /mcp
  <sub>website</sub>
  <sub>`https://agentprobe.fly.dev/`</sub>
- **[AI Agent Safety Starter Pack](https://github.com/el-zachariah/ai-agent-safety-starter-pack)** — Free repo preflight scanner for Claude Code, Codex, Cursor, and other AI coding-agent runs that flags agent instructions, MCP config, risky shell patterns, package scripts, and secret-adjacent files before tool access
  <sub>Python · MIT · clone · pushed 2026-07-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/el-zachariah/ai-agent-safety-starter-pack.git`</sub>
- **[Speakeasy](https://www.speakeasy.com/product/ai-control-plane)** — Enterprise AI control plane for governing access, policy, and auditability across agents, MCP servers, and Skills
  <sub>website</sub>
  <sub>`https://www.speakeasy.com/product/ai-control-plane`</sub>
- **[Barrion](https://barrion.io/ai-pentesting)** — AI pentesting for web apps and APIs, run on demand or on a schedule
  <sub>website</sub>
  <sub>`https://barrion.io/ai-pentesting`</sub>
- **[crashdummy](https://github.com/mmelqadi/crashdummy)** — Crash-tests the guard hook of an AI coding agent with evasive destructive commands and harmless twins; reports caught, missed and false alarms without executing anything
  <sub>Python · MIT · pipx · pushed 2026-10-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install git+https://github.com/mmelqadi/crashdummy`</sub>
- **[Ship-Ready AI Rules](https://github.com/edtrackai/ship-ready-ai-rules-free-sample)** — Free MIT AGENTS.md and Cursor rules that stop AI coding agents from shipping insecure Next.js + Supabase + Stripe code (missing RLS, server-side getSession(), unverified webhooks)
  <sub>MIT · npx · pushed 2026-10-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add edtrackai/ship-ready-skills`</sub>
- **[Tuvio](https://tuvio.dev/)** — Security scans for AI-built apps, with AI-reviewed fix prompts for your coding assistant
  <sub>website</sub>
  <sub>`https://tuvio.dev/`</sub>
- **[Caelo](https://github.com/arthi-arumugam-git/caelo)** — Free, local, MIT-licensed security scanner for AI-built apps. Finds exposed API keys, Supabase service-role keys, secrets leaked to the browser bundle, open Firebase rules, missing Supabase RLS, and committed .env files. Runs as a CLI, an MCP server (roast_project), and a GitHub Action
  <sub>JavaScript · MIT · scoop · pushed 2026-11-29 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`scoop bucket add caelo https://github.com/arthi-arumugam-git/scoop-caelo scoop install caelo`</sub>
- **[Bravos](https://www.bugb.io/bravos)** — Commercial CLI and plugins for Claude Code, Codex, Copilot, Cursor, and Gemini CLI, built on GuardLink, that drive your own coding agent through the threat model and authorized pentests against targets you own to test which declared exposures are exploitable, keeping a retest for each fix. Runs locally. Free for one researcher in one repository; PR gating, SAST, and the code graph are on the paid
  <sub>website</sub>
  <sub>`https://www.bugb.io/bravos`</sub>

Page **2** of 2, because this list is longer than the 512 KB GitHub will render in one file. In order: [1](ai-coding-tools-a4d.md) · **2**.

---

Snapshot 2026-12-02. Stars, language, licence and last-push come from the GitHub API and drift daily.

Filter the same data in the browser on the [Atlas site](https://aaa.jeremyfhall.com/catalog/). Spreadsheet edition: retired. The last copy, built 2026-10-22, stays available but is no longer updated. The website is the maintained edition. Its last workbooks: [dark](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-DARK.xlsx) · [light](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-LIGHT.xlsx).
