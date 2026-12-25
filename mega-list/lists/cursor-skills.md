# Cursor Skills

A curated list of awesome skills for Cursor

Curated by **[spencerpauly/awesome-cursor-skills](https://github.com/spencerpauly/awesome-cursor-skills)** — all credit for the selection belongs there. This page adds stars, platform evidence, an install line and a screenshot to each entry.

186 entries · 52 distinct repos · 18 sections

[← back to the mega list](../README.md)

|   |   |   |
|---|---|---|
| <a href="https://github.com/chocolatemale/cursor-usage"><img src="https://raw.githubusercontent.com/chocolatemale/cursor-usage/main/docs/screenshots/report-overview.png" width="260"></a> | <a href="https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/suggesting-cursor-rules/SKILL.md"><img src="https://opengraph.githubassets.com/1/spencerpauly/awesome-cursor-skills" width="260"></a> | <a href="https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/suggesting-cursor-hooks/SKILL.md"><img src="https://opengraph.githubassets.com/1/spencerpauly/awesome-cursor-skills" width="260"></a> |
| **[cursor-usage](https://github.com/chocolatemale/cursor-usage)**<br>★ 1 | **[suggesting-cursor-rules](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/suggesting-cursor-rules/SKILL.md)**<br>★ — | **[suggesting-cursor-hooks](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/suggesting-cursor-hooks/SKILL.md)**<br>★ — |
| <a href="https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/switching-projects/SKILL.md"><img src="https://opengraph.githubassets.com/1/spencerpauly/awesome-cursor-skills" width="260"></a> | <a href="https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/saving-workspace-context/SKILL.md"><img src="https://opengraph.githubassets.com/1/spencerpauly/awesome-cursor-skills" width="260"></a> | <a href="https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/visual-qa-testing/SKILL.md"><img src="https://opengraph.githubassets.com/1/spencerpauly/awesome-cursor-skills" width="260"></a> |
| **[switching-projects](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/switching-projects/SKILL.md)**<br>★ — | **[saving-workspace-context](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/saving-workspace-context/SKILL.md)**<br>★ — | **[visual-qa-testing](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/visual-qa-testing/SKILL.md)**<br>★ — |

## Contents

- [Cursor-Native](#cursor-native) (30)
- [Plugins](#plugins) (41)
- [Code Quality &amp; Security](#code-quality--security) (15)
- [Testing](#testing) (8)
- [Frontend &amp; UI](#frontend--ui) (14)
- [Documentation](#documentation) (8)
- [Planning &amp; Architecture](#planning--architecture) (10)
- [Utilities](#utilities) (15)
- [Workflow](#workflow) (7)
- [Infrastructure &amp; DevOps](#infrastructure--devops) (8)
- [Dependencies](#dependencies) (2)
- [Authentication &amp; Payments](#authentication--payments) (4)
- [Analytics &amp; Tracking](#analytics--tracking) (5)
- [Error Tracking &amp; Monitoring](#error-tracking--monitoring) (1)
- [Tools](#tools) (5)
- [Cursor Rules](#cursor-rules) (3)
- [Directories](#directories) (6)
- [Learning](#learning) (4)

## Cursor-Native

- **[cursor-usage](https://github.com/chocolatemale/cursor-usage)** — Build a billing-cycle usage canvas from the local Cursor session. Keeps Settings quota bars, chargedCents list price, and the Stripe invoice on three separate rulers
  <sub>★ 1 · Python · MIT · npx · pushed 2026-08-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add chocolatemale/cursor-usage`</sub>
- **[suggesting-cursor-rules](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/suggesting-cursor-rules/SKILL.md)** — If you keep correcting the agent on the same convention, it suggests a .cursor/rules/ file to encode it permanently
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/suggesting-cursor-rules/SKILL.md`</sub>
- **[suggesting-cursor-hooks](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/suggesting-cursor-hooks/SKILL.md)** — If you keep asking the agent to run the same check (lint, types, tests), it suggests a .cursor/hooks.json hook to automate it
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/suggesting-cursor-hooks/SKILL.md`</sub>
- **[switching-projects](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/switching-projects/SKILL.md)** — Switch the active workspace to a different project using the cursor-app-control MCP, without opening a new window
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/switching-projects/SKILL.md`</sub>
- **[saving-workspace-context](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/saving-workspace-context/SKILL.md)** — Automatically persist research, decisions, and learnings to workspace files so knowledge survives across conversations
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/saving-workspace-context/SKILL.md`</sub>
- **[visual-qa-testing](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/visual-qa-testing/SKILL.md)** — Open the app in Cursor's built-in browser, take screenshots, check console errors, and audit network requests after making changes
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/visual-qa-testing/SKILL.md`</sub>
- **[verifying-in-browser](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/verifying-in-browser/SKILL.md)** — Start the dev server, open the app side-by-side with your code, and verify rendering, console, and network health
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/verifying-in-browser/SKILL.md`</sub>
- **[profiling-performance](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/profiling-performance/SKILL.md)** — Profile CPU performance of a running app using Cursor's browser profiler to capture call stacks and identify slow functions
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/profiling-performance/SKILL.md`</sub>
- **[screenshotting-changelog](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/screenshotting-changelog/SKILL.md)** — Generate visual before/after PR descriptions by screenshotting UI changes across branches
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/screenshotting-changelog/SKILL.md`</sub>
- **[best-of-n-solving](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/best-of-n-solving/SKILL.md)** — Try multiple approaches to a hard problem in parallel using isolated git worktrees, then pick the best solution
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/best-of-n-solving/SKILL.md`</sub>
- **[parallel-exploring](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/parallel-exploring/SKILL.md)** — Explore a large codebase fast by launching multiple read-only subagents that investigate different areas simultaneously
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/parallel-exploring/SKILL.md`</sub>
- **[grinding-until-pass](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/grinding-until-pass/SKILL.md)** — Keep iterating autonomously — fix, run, check, repeat — until tests pass, the build succeeds, or linting is clean
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/grinding-until-pass/SKILL.md`</sub>
- **[finding-dev-server-url](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/finding-dev-server-url/SKILL.md)** — Scan running terminals for dev server URLs and ports, report what's running where, and open the app in Cursor's browser
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/finding-dev-server-url/SKILL.md`</sub>
- **[monitoring-terminal-errors](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/monitoring-terminal-errors/SKILL.md)** — Watch a running process for crashes and stack traces, navigate to the failing file, and fix it automatically
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/monitoring-terminal-errors/SKILL.md`</sub>
- **[detecting-port-conflicts](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/detecting-port-conflicts/SKILL.md)** — Detect EADDRINUSE errors, find what's using the port, and resolve by killing the process or suggesting an alternative
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/detecting-port-conflicts/SKILL.md`</sub>
- **[tailing-build-output](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/tailing-build-output/SKILL.md)** — Monitor a build process for warnings and errors as they stream, fix issues before the build finishes
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/tailing-build-output/SKILL.md`</sub>
- **[responsive-testing](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/responsive-testing/SKILL.md)** — Open the app at multiple viewport sizes (mobile, tablet, desktop), screenshot each, and report layout breakage
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/responsive-testing/SKILL.md`</sub>
- **[dark-mode-testing](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/dark-mode-testing/SKILL.md)** — Toggle between light and dark mode in the browser, screenshot both, and flag missing token mappings or contrast issues
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/dark-mode-testing/SKILL.md`</sub>
- **[accessibility-auditing](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/accessibility-auditing/SKILL.md)** — Use the browser's aria tree to audit for missing labels, broken tab order, ARIA misuse, and contrast issues
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/accessibility-auditing/SKILL.md`</sub>
- **[form-testing](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/form-testing/SKILL.md)** — Fill and submit every form with valid/invalid data using the browser, verifying validation, error states, and success flows
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/form-testing/SKILL.md`</sub>
- **[parallel-test-fixing](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/parallel-test-fixing/SKILL.md)** — When multiple tests fail, assign each to a separate subagent that fixes it independently in parallel
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/parallel-test-fixing/SKILL.md`</sub>
- **[codebase-onboarding](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/codebase-onboarding/SKILL.md)** — Launch parallel explore subagents to investigate architecture, data models, auth, APIs, and deployment — then synthesize an onboarding doc
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/codebase-onboarding/SKILL.md`</sub>
- **[comparing-branches-visually](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/comparing-branches-visually/SKILL.md)** — Run two branches on different ports, screenshot the same pages from each, and produce a visual diff for PRs
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/comparing-branches-visually/SKILL.md`</sub>
- **[auto-type-checking](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/auto-type-checking/SKILL.md)** — Run tsc --noEmit after file edits to catch type errors immediately. Supports Cursor hooks for automation
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/auto-type-checking/SKILL.md`</sub>
- **[suggesting-skills](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/suggesting-skills/SKILL.md)** — When you're struggling with a task a known skill handles, the agent suggests installing it
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/suggesting-skills/SKILL.md`</sub>
- **[parallel-ci-triage](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/parallel-ci-triage/SKILL.md)** — Fetch failing GitHub Actions logs, assign each failing job to a parallel subagent, fix independently, then merge and re-run CI
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/parallel-ci-triage/SKILL.md`</sub>
- **[parallel-code-review](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/parallel-code-review/SKILL.md)** — Run four read-only subagents in parallel — security, performance, correctness, readability — and merge into one review report
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/parallel-code-review/SKILL.md`</sub>
- **[network-request-auditing](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/network-request-auditing/SKILL.md)** — Use the browser's network log to flag failed requests, slowness, duplicates, and risky payloads after real user interactions
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/network-request-auditing/SKILL.md`</sub>
- **[recording-browser-flow-as-test](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/recording-browser-flow-as-test/SKILL.md)** — Walk a flow in Cursor's browser, log each step, then emit a Playwright spec using role/name locators from the accessibility tree
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/recording-browser-flow-as-test/SKILL.md`</sub>
- **[building-skills-from-patterns](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/building-skills-from-patterns/SKILL.md)** — Turn repeated multi-step workflows into a new SKILL.md under .cursor/skills/ so the agent can reuse them
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/building-skills-from-patterns/SKILL.md`</sub>

## Plugins

- **[Superpower Builder](https://github.com/redhuntlabs/wizard)** — Interview-driven meta-builder that turns recurring tasks into reusable SKILL.md files, routed by kind (workflow, discipline, content, subagent) with baseline-vs-with-skill pressure-testing on each generated skill. Ships 25 bundled superpowers covering dev (TDD, plan/execute) and non-dev (research, writing, decisions) work. Installs via Cursor plugin descriptor (.cursor-plugin/plugin.json)
  <sub>★ 13 · JavaScript · MIT · clone · pushed 2026-04-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/redhuntlabs/wizard.git`</sub>
- **[Figma](https://cursor.com/cn/marketplace/figma)** — (generate-design, code-connect-components + 5 more) Design-to-code and design system management
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/figma`</sub>
- **[Linear](https://cursor.com/cn/marketplace/linear)** — Issues, projects, documents, and sprints via MCP
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/linear`</sub>
- **[Slack](https://cursor.com/cn/marketplace/slack)** — Channel search, messaging, and Slack actions via MCP
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/slack`</sub>
- **[Datadog](https://cursor.com/cn/marketplace/datadog)** — (datadog-mcp-setup) Query logs, metrics, traces, and dashboards
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/datadog`</sub>
- **[Stripe](https://cursor.com/cn/marketplace/stripe)** — (stripe-best-practices, upgrade-stripe) Payment integration and SDK migration
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/stripe`</sub>
- **[Firebase](https://cursor.com/cn/marketplace/firebase)** — (firebase-ai-logic, firebase-auth-basics + 9 more) Backend, auth, and AI infrastructure
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/firebase`</sub>
- **[Shopify](https://cursor.com/cn/marketplace/shopify)** — (shopify-admin, shopify-custom-data + 14 more) GraphQL, Liquid, and extensions
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/shopify`</sub>
- **[dbt Labs](https://cursor.com/cn/marketplace/dbt-labs)** — (adding-dbt-unit-test, building-dbt-semantic-layer + 7 more) Data modeling and analytics engineering
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/dbt-labs`</sub>
- **[Sentry](https://cursor.com/cn/marketplace/sentry)** — (sentry-code-review, sentry-browser-sdk + 26 more) Error tracking and SDK integration
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/sentry`</sub>
- **[Vercel](https://cursor.com/cn/marketplace/vercel)** — (ai-architect, deployment-expert, performance-optimizer + 25 more) Deploy and optimize web apps
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/vercel`</sub>
- **[Svelte](https://cursor.com/cn/marketplace/svelte)** — (svelte-file-editor, svelte-code-writer + 2 more) Svelte 5 development and validation
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/svelte`</sub>
- **[Elastic](https://cursor.com/cn/marketplace/elastic)** — (cloud-create-project, cloud-manage-project + 31 more) Elasticsearch and Observability
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/elastic`</sub>
- **[Postman](https://cursor.com/cn/marketplace/postman)** — (api-readiness-analyzer, postman-routing + 11 more) API lifecycle management
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/postman`</sub>
- **[Sanity](https://cursor.com/cn/marketplace/sanity)** — (content-modeling-best-practices, seo-aeo-best-practices + 6 more) CMS and content workflows
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/sanity`</sub>
- **[Langfuse](https://cursor.com/cn/marketplace/langfuse)** — (langfuse) LLM tracing, prompt management, and evaluation
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/langfuse`</sub>
- **[CockroachDB](https://cursor.com/cn/marketplace/cockroachdb)** — (cockroachdb-sql-patterns, cockroachdb-app-patterns + 2 more) Distributed DB management
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/cockroachdb`</sub>
- **[Encore](https://cursor.com/cn/marketplace/encore)** — (add-infrastructure, create-service + 20 more) TypeScript/Go backends with auto infrastructure
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/encore`</sub>
- **[AWS Amplify](https://cursor.com/cn/marketplace/aws-amplify)** — (amplify-workflow) Full-stack apps with auth, data, and storage
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/aws-amplify`</sub>
- **[AWS Serverless](https://cursor.com/cn/marketplace/aws-serverless)** — (aws-lambda, api-gateway + 2 more) Serverless application lifecycle
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/aws-serverless`</sub>
- **[Pendo](https://cursor.com/cn/marketplace/pendo)** — (account-health, feature-adoption + 2 more) Product analytics and session replays
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/pendo`</sub>
- **[GitLab](https://cursor.com/cn/marketplace/gitlab)** — (gitlab-ci-author, backlog-health + 7 more) Issues, MRs, and CI/CD pipelines
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/gitlab`</sub>
- **[Sourcegraph](https://cursor.com/cn/marketplace/sourcegraph)** — (searching-sourcegraph, sourcegraph-deepsearch) Code search across repos
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/sourcegraph`</sub>
- **[Miro](https://cursor.com/cn/marketplace/miro)** — (miro-mcp, diagram + 4 more) Board context, diagrams, and code generation
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/miro`</sub>
- **[Cloudinary](https://cursor.com/cn/marketplace/cloudinary)** — (cloudinary-docs, cloudinary-transformations) Media management and optimization
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/cloudinary`</sub>
- **[Appwrite](https://cursor.com/cn/marketplace/appwrite)** — (appwrite-cli, appwrite-web + 8 more) BaaS with database, auth, and storage
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/appwrite`</sub>
- **[ClickUp](https://cursor.com/cn/marketplace/clickup)** — Task management, time tracking, and collaboration via MCP
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/clickup`</sub>
- **[Box](https://cursor.com/cn/marketplace/box)** — (box) Content management, AI Q&amp;A, and extraction
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/box`</sub>
- **[Chargebee](https://cursor.com/cn/marketplace/chargebee)** — (chargebee-integration) Billing operations and webhook handling
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/chargebee`</sub>
- **[Circle](https://cursor.com/cn/marketplace/circle)** — (bridge-stablecoin, use-circle-wallets + 7 more) Stablecoin payments and smart contracts
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/circle`</sub>
- **[Runlayer](https://cursor.com/cn/marketplace/runlayer)** — (mcp-builder, mcp-security-audit, plugin-builder) MCP security and governance
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/runlayer`</sub>
- **[Superpowers](https://cursor.com/cn/marketplace/superpowers)** — (code-reviewer, brainstorming + 13 more) TDD, debugging, and collaboration
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/superpowers`</sub>
- **[Omni](https://cursor.com/cn/marketplace/omni)** — (omni-content-builder, omni-ai-optimizer + 9 more) Analytics and dashboard creation
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/omni`</sub>
- **[Braintrust](https://cursor.com/cn/marketplace/braintrust)** — AI evaluation, experiments, and evaluation logs via MCP
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/braintrust`</sub>
- **[Parallel](https://cursor.com/cn/marketplace/parallel)** — (parallel-web-search, parallel-deep-research + 2 more) Web search and data enrichment
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/parallel`</sub>
- **[Tavily](https://cursor.com/cn/marketplace/tavily)** — (tavily-cli, tavily-extract + 4 more) Web search, crawling, and deep research
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/tavily`</sub>
- **[Astronomer](https://cursor.com/cn/marketplace/astronomer)** — (airflow, airflow-plugins + 19 more) Data engineering and Airflow integration
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/astronomer`</sub>
- **[Meta Reality Labs](https://cursor.com/cn/marketplace/meta-reality-labs)** — (hz-immersive-designer, hz-new-project-creation + 11 more) Quest and Horizon OS development
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/meta-reality-labs`</sub>
- **[Plain](https://cursor.com/cn/marketplace/plain)** — Support threads, customer management, and help center articles
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/plain`</sub>
- **[Turbopuffer](https://cursor.com/cn/marketplace/turbopuffer)** — Vector and full-text search database integration
  <sub>website</sub>
  <sub>`https://cursor.com/cn/marketplace/turbopuffer`</sub>
- **[ClickHouse Loom](https://cursor.com/marketplace/clickhouse-loom)** — (loom, loom-code + 2 more) Shared memory linked to code, a code index and document search from a self-hosted server via MCP
  <sub>website</sub>
  <sub>`https://cursor.com/marketplace/clickhouse-loom`</sub>

## Code Quality &amp; Security

- **[HOL Guard](https://github.com/hashgraph-online/hol-guard)** — Security harness that intercepts tool calls in AI coding agents before files change or network is contacted
  <sub>★ 1.2k · Rust · Apache-2.0 · pipx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pipx install hol-guard`</sub>
- **[review-pro](https://github.com/tufantunc/review-pro)** — Tiered code review: triage selects the relevant specialists, they run in parallel, synthesis returns one verdict
  <sub>★ 7 · Shell · MIT · npx · pushed 2026-12-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx review-pro init # opencode (default)`</sub>
- **[Insomnia Security Plugin &amp; Skill](https://github.com/CQR-Cybersecurity-LLC/insomnia-mcp)** — Claude Code / Cursor / Antigravity security plugin &amp; MCP server delivering 160 SAST/taint, live secret validation, SCA/SBOM, Web DAST, OSINT, and 21,100+ 1-Day CVE verification tools (https://mcp.insom.ai/mcp, 50 free credits)
  <sub>★ 3 · JavaScript · MIT · uv · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx insomnia-mcp`</sub>
- **[reviewing-code](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/reviewing-code/SKILL.md)** — Thorough code review focused on correctness, maintainability, performance, and best practices
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/reviewing-code/SKILL.md`</sub>
- **[auditing-security](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/auditing-security/SKILL.md)** — Systematic security audit checking for OWASP Top 10 vulnerabilities, secrets exposure, and insecure patterns
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/auditing-security/SKILL.md`</sub>
- **[auditing-performance](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/auditing-performance/SKILL.md)** — Audit bundle size, rendering, database queries, and Core Web Vitals
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/auditing-performance/SKILL.md`</sub>
- **[sentry-code-simplifier](https://github.com/getsentry/skills/tree/main/plugins/sentry-skills/skills/code-simplifier)** — Refactor for clarity, consistency, and maintainability — eliminates dead code, fixes naming, and reduces complexity
  <sub>Python · Apache-2.0 · in-repo · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/getsentry/skills.git && cd skills/plugins/sentry-skills/skills/code-simplifier`</sub>
- **[sentry-find-bugs](https://github.com/getsentry/skills/tree/main/plugins/sentry-skills/skills/find-bugs)** — Scan local branch changes for bugs, security vulnerabilities, and code quality issues
  <sub>Python · Apache-2.0 · in-repo · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/getsentry/skills.git && cd skills/plugins/sentry-skills/skills/find-bugs`</sub>
- **[sentry-code-review](https://github.com/getsentry/skills/tree/main/plugins/sentry-skills/skills/code-review)** — Code review following Sentry's engineering practices
  <sub>Python · Apache-2.0 · in-repo · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/getsentry/skills.git && cd skills/plugins/sentry-skills/skills/code-review`</sub>
- **[sentry-security-review](https://github.com/getsentry/skills/tree/main/plugins/sentry-skills/skills/security-review)** — Security code review for injection, XSS, auth bypass, and IDOR vulnerabilities
  <sub>Python · Apache-2.0 · in-repo · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/getsentry/skills.git && cd skills/plugins/sentry-skills/skills/security-review`</sub>
- **[sentry-django-perf-review](https://github.com/getsentry/skills/tree/main/plugins/sentry-skills/skills/django-perf-review)** — Django-specific performance review — N+1 queries, select_related, caching, and serialization
  <sub>Python · Apache-2.0 · in-repo · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/getsentry/skills.git && cd skills/plugins/sentry-skills/skills/django-perf-review`</sub>
- **[sentry-skill-scanner](https://github.com/getsentry/skills/tree/main/plugins/sentry-skills/skills/skill-scanner)** — Scan agent skills for security issues — prompt injection, exfiltration, and unsafe tool use
  <sub>Python · Apache-2.0 · in-repo · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/getsentry/skills.git && cd skills/plugins/sentry-skills/skills/skill-scanner`</sub>
- **[verifying-markdown-formatting](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/verifying-markdown-formatting/SKILL.md)** — Verify headings, lists, links, code blocks, spacing, and style consistency in Markdown files
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/verifying-markdown-formatting/SKILL.md`</sub>
- **[fixing-broken-links](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/fixing-broken-links/SKILL.md)** — Crawl all URLs in a file, test each for HTTP 200, and fix or replace any broken links
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/fixing-broken-links/SKILL.md`</sub>
- **[penthera](https://github.com/danoszz/penthera/tree/main/skills/penthera)** — Security scanner for web apps covering TLS, headers, auth hardening, secret scanning, IDOR/OAuth, and injection probes, with OWASP-mapped findings and SARIF output. Runs as a Cursor skill or CLI for authorized testing only
  <sub>JavaScript · MIT · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/danoszz/penthera.git && cd penthera/skills/penthera`</sub>

## Testing

- **[aftertaste](https://github.com/mcbbugu/aftertaste)** — Screenshot a preview URL and score whether the UI still looks like AI slop. Can write a Cursor skill from the fonts and colors it found
  <sub>★ 1 · TypeScript · MIT · gh-action · pushed 2026-08-27</sub>
  <sub>`uses: mcbbugu/aftertaste@main # in .github/workflows/*.yml`</sub>
- **[adding-e2e-tests](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/adding-e2e-tests/SKILL.md)** — Set up Playwright with config, example tests, page objects, and CI integration
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/adding-e2e-tests/SKILL.md`</sub>
- **[writing-tests](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/writing-tests/SKILL.md)** — Analyze existing code and write comprehensive unit and integration tests with proper mocking, edge cases, and assertions
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/writing-tests/SKILL.md`</sub>
- **[python-tdd-with-uv](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/python-tdd-with-uv/SKILL.md)** — Test-driven development in Python using uv — red-green-refactor cycle with vertical slicing and fast dependency management
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/python-tdd-with-uv/SKILL.md`</sub>
- **[mattpocock-tdd](https://github.com/mattpocock/skills/tree/main/tdd)** — Vertical-slice TDD for AI agents — one test, one implementation, repeat. Prevents over-engineering and speculative tests
  <sub>Shell · MIT · in-repo · pushed 2026-12-23</sub>
  <sub>`git clone https://github.com/mattpocock/skills.git && cd skills/tdd`</sub>
- **[anthropic-webapp-testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing)** — Automated browser testing for web apps with screenshot verification and interaction flows
  <sub>Python · in-repo · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/anthropics/skills.git && cd skills/skills/webapp-testing`</sub>
- **[api-smoke-testing](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/api-smoke-testing/SKILL.md)** — Discover API routes from the codebase, hit every endpoint, and report which ones return errors
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/api-smoke-testing/SKILL.md`</sub>
- **[agent-qa](https://github.com/vostride/agent-qa/tree/main/skills)** — Three Cursor-compatible Agent Skills for authoring, running, and triaging natural-language web/mobile tests with persistent execution memory
  <sub>TypeScript · in-repo · pushed 2026-12-24</sub>
  <sub>`git clone https://github.com/vostride/agent-qa.git && cd agent-qa/skills`</sub>

## Frontend &amp; UI

- **[stringers](https://github.com/komako-workshop/stringers)** — Open-source mobile UI &amp; indie app builder skill with 300+ curated UI design systems (DESIGN.md), 100 on-device 60fps SwiftUI and Expo animations with source code, 166 real iPhone onboarding/paywall flows, and a 26-rule offline App Store rejection preflight scanner. Install with npx skills add komako-workshop/stringers
  <sub>★ 2.2k · Python · MIT · npx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add komako-workshop/stringers`</sub>
- **[anti-ui-slop](https://github.com/uizze/uizze/tree/main/skills/anti-ui-slop)** — Stop generic UI in Cursor with a product-specific design contract, required loading/empty/error states, and a hard finish gate. Install with npx skills add https://uizze.com --skill anti-ui-slop; optional authenticated MCP tools find_ui_references and find_ui_materials provide UI evidence from 800,000+ real web and iOS screens
  <sub>JavaScript · MIT · in-repo · pushed 2026-12-24</sub>
  <sub>`git clone https://github.com/uizze/uizze.git && cd uizze/skills/anti-ui-slop`</sub>
- **[using-ui-stack](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/using-ui-stack/SKILL.md)** — Enforce a design system (8px grid, color tokens, typography, dark mode, 5-state interactions) on every AI-generated component
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/using-ui-stack/SKILL.md`</sub>
- **[converting-css-to-tailwind](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/converting-css-to-tailwind/SKILL.md)** — Convert plain CSS stylesheets to Tailwind utility classes — selectors, media queries, pseudo-classes, animations, and arbitrary values
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/converting-css-to-tailwind/SKILL.md`</sub>
- **[converting-css-modules-to-tailwind](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/converting-css-modules-to-tailwind/SKILL.md)** — Migrate CSS Modules to Tailwind — handles styles.xxx removal, composes, conditional classNames, SCSS features, and cleanup
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/converting-css-modules-to-tailwind/SKILL.md`</sub>
- **[anthropic-frontend-design](https://github.com/anthropics/skills/tree/main/skills/frontend-design)** — Generate polished, production-ready frontend UI with consistent styling and responsive layouts
  <sub>Python · in-repo · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/anthropics/skills.git && cd skills/skills/frontend-design`</sub>
- **[shadcn-ui](https://ui.shadcn.com/docs/skills)** — Managing shadcn components — adding, searching, debugging, styling, and composing UI
  <sub>website</sub>
  <sub>`https://ui.shadcn.com/docs/skills`</sub>
- **[vercel-react-best-practices](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices)** — 40+ rules for React/Next.js performance including eliminating request waterfalls and bundle optimization
  <sub>JavaScript · in-repo · pushed 2026-12-11</sub>
  <sub>`git clone https://github.com/vercel-labs/agent-skills.git && cd agent-skills/skills/react-best-practices`</sub>
- **[vercel-web-design-guidelines](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines)** — UI code auditing for accessibility, UX, and performance compliance
  <sub>JavaScript · in-repo · pushed 2026-12-11</sub>
  <sub>`git clone https://github.com/vercel-labs/agent-skills.git && cd agent-skills/skills/web-design-guidelines`</sub>
- **[vercel-react-view-transitions](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-view-transitions)** — Implement the View Transitions API in React/Next.js for smooth page and component animations
  <sub>JavaScript · in-repo · pushed 2026-12-11</sub>
  <sub>`git clone https://github.com/vercel-labs/agent-skills.git && cd agent-skills/skills/react-view-transitions`</sub>
- **[vercel-composition-patterns](https://github.com/vercel-labs/agent-skills/tree/main/skills/composition-patterns)** — Component composition, code splitting, and server/client boundary patterns for Next.js
  <sub>JavaScript · in-repo · pushed 2026-12-11</sub>
  <sub>`git clone https://github.com/vercel-labs/agent-skills.git && cd agent-skills/skills/composition-patterns`</sub>
- **[react-native-patterns](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/react-native-patterns/SKILL.md)** — Build mobile apps with React Native and Expo — navigation, platform-specific code, performance, and native modules
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/react-native-patterns/SKILL.md`</sub>
- **[honest-dataviz](https://github.com/dylnbaker15/Claude-Skills-For-Business-Intelligence/tree/main/honest-dataviz)** — Decide whether it should be a chart at all, then fix form, colour and type so the result reads at a glance, survives a colour-blind reviewer, and implies no more certainty than the data has
  <sub>Python · MIT · in-repo · pushed 2026-09-02</sub>
  <sub>`git clone https://github.com/dylnbaker15/Claude-Skills-For-Business-Intelligence.git && cd Claude-Skills-For-Business-Intelligence/honest-dataviz`</sub>
- **[bklit-ui](https://github.com/bklit/bklit-ui/tree/main/skills)** — Four skills for Bklit UI, open-source animated chart components for React and React Native installed from the @bklit shadcn registry: install, compose and theme charts, style them from plain-language descriptions, migrate from Recharts, shadcn/ui charts or TanStack Charts, and name chart parts. Install with npx skills add bklit/bklit-ui
  <sub>TypeScript · MIT · in-repo · pushed 2026-12-24</sub>
  <sub>`git clone https://github.com/bklit/bklit-ui.git && cd bklit-ui/skills`</sub>

## Documentation

- **[humanpen-skill](https://github.com/humanpen/humanpen-skill)** — Agent skill for document translation, citation conversion, condensation, and rewriting through the credit-based HumanPen API
  <sub>★ 76 · Python · Apache-2.0 · clone · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/humanpen/humanpen-skill`</sub>
- **[ste-lite](https://github.com/dtnghla/ste-lite)** — Apply ASD-STE100 Simplified Technical English to agent replies, with examples and a checker script
  <sub>★ 3 · JavaScript · MIT · npx · pushed 2026-11-03 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add dtnghla/ste-lite`</sub>
- **[adding-api-docs](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/adding-api-docs/SKILL.md)** — Generate OpenAPI/Swagger documentation with interactive docs UI
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/adding-api-docs/SKILL.md`</sub>
- **[anthropic-doc-coauthoring](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring)** — Structured workflow for co-authoring technical documentation with an AI agent
  <sub>Python · in-repo · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/anthropics/skills.git && cd skills/skills/doc-coauthoring`</sub>
- **[anthropic-docx](https://github.com/anthropics/skills/tree/main/skills/docx)** — Generate Word documents (DOCX) programmatically with formatting, tables, and images
  <sub>Python · in-repo · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/anthropics/skills.git && cd skills/skills/docx`</sub>
- **[anthropic-pdf](https://github.com/anthropics/skills/tree/main/skills/pdf)** — Generate PDF documents with layouts, charts, and structured content
  <sub>Python · in-repo · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/anthropics/skills.git && cd skills/skills/pdf`</sub>
- **[anthropic-pptx](https://github.com/anthropics/skills/tree/main/skills/pptx)** — Create PowerPoint presentations with slides, layouts, and visual content
  <sub>Python · in-repo · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/anthropics/skills.git && cd skills/skills/pptx`</sub>
- **[anthropic-xlsx](https://github.com/anthropics/skills/tree/main/skills/xlsx)** — Build Excel spreadsheets with formulas, charts, and data formatting
  <sub>Python · in-repo · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/anthropics/skills.git && cd skills/skills/xlsx`</sub>

## Planning &amp; Architecture

- **[archify](https://github.com/tt-a1i/archify)** — Interactive diagramming skill (Apache-2.0) for Cursor, Claude Code, Codex, and Devin: 10 validated self-contained HTML diagram types, offline Direct Edit, 8 presets (incl. hand-drawn), .excalidraw/.pptx export, 8-language Code Analysis, and archify-action PR drift guard
  <sub>★ 114k · JavaScript · Apache-2.0 · npx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y skills@latest add https://archify.si --skill archify --skill archify-pr --agent cursor --global --copy --yes`</sub>
- **[Wondel.ai Skills](https://github.com/wondelai/skills)** — 67 skills that apply methods from well-known business, design and engineering books to your own product, from product discovery and pricing to interface reviews, refactoring and system design
  <sub>★ 3.9k · Shell · MIT · npx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add wondelai/skills --all --global`</sub>
- **[@hanv89/azure-arch-skill](https://github.com/hanv89/azure-icons-for-architecture-diagrams)** — Draw Microsoft Azure and Microsoft Fabric architecture diagrams in PlantUML with references to 840 first-party-MIT icons; per-vendor INDEX.md lets the agent grep by name/tag instead of guessing filenames. Install: npx @hanv89/azure-arch-skill@latest install --agent=cursor (per-project install into /.cursor/rules/)
  <sub>★ 1 · Shell · MIT · npx · pushed 2026-07-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @hanv89/azure-arch-skill@latest install --agent=claude-code`</sub>
- **[mattpocock-prd-to-issues](https://github.com/mattpocock/skills/tree/main/prd-to-issues)** — Convert a product requirements doc into a set of well-scoped GitHub issues
  <sub>Shell · MIT · in-repo · pushed 2026-12-23</sub>
  <sub>`git clone https://github.com/mattpocock/skills.git && cd skills/prd-to-issues`</sub>
- **[mattpocock-improve-architecture](https://github.com/mattpocock/skills/tree/main/improve-codebase-architecture)** — Analyze a codebase and propose concrete architecture improvements
  <sub>Shell · MIT · in-repo · pushed 2026-12-23</sub>
  <sub>`git clone https://github.com/mattpocock/skills.git && cd skills/improve-codebase-architecture`</sub>
- **[mattpocock-grill-me](https://github.com/mattpocock/skills/tree/main/grill-me)** — Challenge assumptions and push back on ideas before committing to an approach
  <sub>Shell · MIT · in-repo · pushed 2026-12-23</sub>
  <sub>`git clone https://github.com/mattpocock/skills.git && cd skills/grill-me`</sub>
- **[anthropic-mcp-builder](https://github.com/anthropics/skills/tree/main/skills/mcp-builder)** — Build Model Context Protocol servers from scratch with tool definitions and transport setup
  <sub>Python · in-repo · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/anthropics/skills.git && cd skills/skills/mcp-builder`</sub>
- **[architecture-decision-records](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/architecture-decision-records/SKILL.md)** — Document technical decisions as ADRs with context, options considered, and rationale
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/architecture-decision-records/SKILL.md`</sub>
- **[database-design](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/database-design/SKILL.md)** — Design database schemas — tables, relationships, indexes, constraints, and ORM setup
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/database-design/SKILL.md`</sub>
- **[software-product-discovery](https://github.com/zhyyhz7785/software-product-discovery/tree/main/skills/software-product-discovery)** — Web-search competitors, score them, and decide what to build before writing implementation code
  <sub>MIT · in-repo · pushed 2026-09-02</sub>
  <sub>`git clone https://github.com/zhyyhz7785/software-product-discovery.git && cd software-product-discovery/skills/software-product-discovery`</sub>

## Utilities

- **[firecrawl](https://github.com/firecrawl/skills)** — Search the web, scrape pages to Markdown or JSON, parse PDFs and documents, crawl and map sites, and click or fill forms on dynamic pages through the Firecrawl CLI. Includes skills for adding the Firecrawl API to app code and workflows such as deep research and SEO audits. Install: npx skills add firecrawl/skills
  <sub>★ 211 · ISC · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add firecrawl/skills`</sub>
- **[concise](https://github.com/Cpp1022/concise)** — Chinese-first concise mode skill. Compresses Cursor agent replies on two layers (expression + content) with auto-relax for safety, multi-step, and parameter-heavy cases. Works across Cursor, Claude Code, and Codex CLI
  <sub>★ 4 · Python · MIT · psh · pushed 2026-10-08 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`irm https://raw.githubusercontent.com/Cpp1022/concise/main/install.ps1 | iex`</sub>
- **[kudosity-messaging](https://github.com/kudosity/skills)** — Send SMS, MMS, WhatsApp and RCS from your agent via the Kudosity platform — 8 skills covering message sends, contact lists, delivery webhooks and credential setup
  <sub>★ 1 · MIT · npx · pushed 2026-11-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add kudosity/skills`</sub>
- **[exporting-to-png](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/exporting-to-png/SKILL.md)** — Export code snippets, diagrams, terminal output, or UI components to PNG images via headless browser or CLI tools
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/exporting-to-png/SKILL.md`</sub>
- **[generating-images](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/generating-images/SKILL.md)** — Generate or edit images (icons, logos, blog heroes, OG images, illustrations, mockups) using OpenAI gpt-image-2. Supports text-to-image, image-to-image, masked inpainting, and parallel batch jobs
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/generating-images/SKILL.md`</sub>
- **[prompt-engineering](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/prompt-engineering/SKILL.md)** — Write effective LLM prompts — system prompts, few-shot examples, chain-of-thought, and structured output
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/prompt-engineering/SKILL.md`</sub>
- **[gop](https://github.com/DeAI1227/God-Of-Prompt/tree/main/skills/gop)** — Turn rough requirements into six-part XML system prompts, then execute them immediately
  <sub>MIT · in-repo · pushed 2026-08-03</sub>
  <sub>`git clone https://github.com/DeAI1227/God-Of-Prompt.git && cd God-Of-Prompt/skills/gop`</sub>
- **[seo-auditing](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/seo-auditing/SKILL.md)** — Audit technical SEO — meta tags, structured data, Open Graph, sitemaps, and Core Web Vitals
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/seo-auditing/SKILL.md`</sub>
- **[seo-analysis](https://github.com/nowork-studio/toprank/blob/main/seo/seo-analysis/SKILL.md)** — Full SEO audit using Search Console, URL inspection, PageSpeed, technical crawling, metadata checks, schema review, and a prioritized 30-day action plan
  <sub>MIT · in-repo · pushed 2026-12-24</sub>
  <sub>`git clone https://github.com/nowork-studio/toprank.git && cd toprank/seo/seo-analysis/SKILL.md`</sub>
- **[writing-copy](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/writing-copy/SKILL.md)** — Write marketing copy for landing pages, CTAs, emails, microcopy, and product descriptions
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/writing-copy/SKILL.md`</sub>
- **[orkas-video-router](https://github.com/Orkas-AI/Orkas-VideoStudio/tree/main/packages/skills/video-router)** — Route video briefs to composition, editing, generation, or end-to-end assembly with the MIT-licensed OrkasVideoStudio toolkit
  <sub>TypeScript · MIT · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/Orkas-AI/Orkas-VideoStudio.git && cd Orkas-VideoStudio/packages/skills/video-router`</sub>
- **[last30days](https://github.com/mvanhorn/last30days-skill/blob/main/skills/last30days/SKILL.md)** — Research any topic across Reddit, X, YouTube, TikTok, Hacker News, Polymarket, GitHub, and the web from the last 30 days, ranked by real engagement, and get one cited brief. Install with npx skills add mvanhorn/last30days-skill -g -a cursor
  <sub>Python · MIT · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/mvanhorn/last30days-skill.git && cd last30days-skill/skills/last30days/SKILL.md`</sub>
- **[hyperframes](https://github.com/heygen-com/hyperframes/tree/main/skills/hyperframes)** — Make, edit and render videos from Cursor: the agent writes the video as HTML, CSS and GSAP animation, and the open-source (Apache 2.0) HyperFrames CLI renders it to MP4. Install with npx skills add heygen-com/hyperframes -a cursor
  <sub>TypeScript · Apache-2.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/heygen-com/hyperframes.git && cd hyperframes/skills/hyperframes`</sub>
- **[deja-search](https://github.com/vshulcz/deja-vu/blob/main/skills/deja-search/SKILL.md)** — Search the coding sessions already on your disk — Cursor, Claude Code, Codex and 20 more agents — for the fix, decision or command from an earlier session before re-deriving it; needs the deja binary
  <sub>Go · MIT · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/vshulcz/deja-vu.git && cd deja-vu/skills/deja-search/SKILL.md`</sub>
- **[free-llm-apis](https://www.skills.sh/mnfst/awesome-free-llm-apis/free-llm-apis)** — Select an LLM provider with a permanent free tier for text inference and configure the API key
  <sub>website</sub>
  <sub>`https://www.skills.sh/mnfst/awesome-free-llm-apis/free-llm-apis`</sub>

## Workflow

- **[paleo](https://github.com/mocasus/paleo)** — A collection of 6 token-saving skills for AI coding agents (compress output, trim context, budget caps, merge chatter, summarize tool output, compact JSON) — benchmarked median 53.8% fewer output tokens, zero quality loss. Installs in Cursor via npx skills add mocasus/paleo (also Claude Code, Codex, Gemini CLI, OpenCode, Qwen)
  <sub>★ 23 · Python · MIT · npx · pushed 2026-07-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add mocasus/paleo`</sub>
- **[babysitting-pr](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/babysitting-pr/SKILL.md)** — Monitor an open PR for CI failures, review comments, and merge conflicts — then fix them automatically to keep the PR merge-ready
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/babysitting-pr/SKILL.md`</sub>
- **[creating-pr](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/creating-pr/SKILL.md)** — Create clean, review-ready pull requests with conventional titles, structured descriptions, and linked issues
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/creating-pr/SKILL.md`</sub>
- **[writing-commit-messages](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/writing-commit-messages/SKILL.md)** — Write conventional commit messages with type prefixes, scopes, and meaningful descriptions
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/writing-commit-messages/SKILL.md`</sub>
- **[incident-response](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/incident-response/SKILL.md)** — Handle production incidents — triage severity, mitigate, communicate status, and write blameless postmortems
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/incident-response/SKILL.md`</sub>
- **[systematic-debugging](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/systematic-debugging/SKILL.md)** — Structured debugging methodology — reproduce, isolate, hypothesize, and verify using git bisect, binary search, and logging
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/systematic-debugging/SKILL.md`</sub>
- **[chatcrystal](https://github.com/ZengLiangYi/ChatCrystal/tree/main/skills)** — Local-first memory recall and writeback skills for AI coding sessions via ChatCrystal Core and MCP
  <sub>TypeScript · Apache-2.0 · in-repo · pushed 2026-12-24</sub>
  <sub>`git clone https://github.com/ZengLiangYi/ChatCrystal.git && cd ChatCrystal/skills`</sub>

## Infrastructure &amp; DevOps

- **[antonbabenko-terraform](https://github.com/antonbabenko/terraform-skill)** — Terraform and OpenTofu skill — testing, modules, CI/CD, and production patterns
  <sub>★ 2.5k · npx · pushed 2026-11-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add https://github.com/antonbabenko/terraform-skill`</sub>
- **[adding-docker](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/adding-docker/SKILL.md)** — Dockerize any app with a multi-stage Dockerfile, docker-compose, and .dockerignore
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/adding-docker/SKILL.md`</sub>
- **[setting-up-ci](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/setting-up-ci/SKILL.md)** — Set up a GitHub Actions CI/CD pipeline with linting, testing, type-checking, and deployment
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/setting-up-ci/SKILL.md`</sub>
- **[setting-up-terraform](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/setting-up-terraform/SKILL.md)** — Infrastructure-as-code with provider config, modules, remote state, and CI integration
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/setting-up-terraform/SKILL.md`</sub>
- **[kubernetes-deploying](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/kubernetes-deploying/SKILL.md)** — Deploy to Kubernetes — Deployments, Services, Ingress, ConfigMaps, health checks, and autoscaling
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/kubernetes-deploying/SKILL.md`</sub>
- **[dropthehassle-publish](https://github.com/bosmdavid-gif/dropthehassle-skill/tree/main/skills/dropthehassle-publish)** — Publish AI-built sites and web apps to a free HTTPS link or your own domain (buy + auto-connect, no DNS). Server part? Link it via the Backend card
  <sub>JavaScript · MIT · in-repo · pushed 2026-10-20</sub>
  <sub>`git clone https://github.com/bosmdavid-gif/dropthehassle-skill.git && cd dropthehassle-skill/skills/dropthehassle-publish`</sub>
- **[cohesivity](https://github.com/cohesivity-org/cohesivity-plugin/tree/main/skills/cohesivity)** — cohesivity.ai offers free agent native backend services. Anonymous account (no-signup) to get started through MCP or API. Hosting, postgres, email, storage, containers, LLMs, voice and third-party APIs. Includes free tiers and 5 USD/mo in AI and Search credits. Top-ups through x402
  <sub>JavaScript · MIT · in-repo · pushed 2026-11-18</sub>
  <sub>`git clone https://github.com/cohesivity-org/cohesivity-plugin.git && cd cohesivity-plugin/skills/cohesivity`</sub>
- **[Shipvela Publish](https://github.com/stefanautomateed/shipvela-codex/tree/main/plugins/shipvela/skills/publish)** — Publish static websites through an OAuth MCP connection with owner review of staged files, then inspect deployment status and logs; requires a Shipvela account (Hobby: 3 projects and 20 publishes/month)
  <sub>MIT · in-repo · pushed 2026-10-05</sub>
  <sub>`git clone https://github.com/stefanautomateed/shipvela-codex.git && cd shipvela-codex/plugins/shipvela/skills/publish`</sub>

## Dependencies

- **[updating-npm-package](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/updating-npm-package/SKILL.md)** — Safely update an npm package: check npmjs.com for the latest version, read release notes, auto-apply minor updates, and for major updates find the migration guide and produce a detailed validation report
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/updating-npm-package/SKILL.md`</sub>
- **[dependabot-triage](https://github.com/akshayrao14/git-practices/tree/main/skills/dependabot-triage)** — Defensive Dependabot triage for JS/TS repos (npm, pnpm, yarn, bun) — picks the *minimal* patched version that supersets every CVE in the cluster, maps every import site into Public/API · Client-Bundle · Internal/Dev exposure buckets, enforces npm↔pnpm lockfile parity before opening the PR, and scrapes the changelog for BREAKING / DEPRECATED / MIGRATION keywords with a safety interlock. Standard an
  <sub>Shell · MIT · in-repo · pushed 2026-09-18</sub>
  <sub>`git clone https://github.com/akshayrao14/git-practices.git && cd git-practices/skills/dependabot-triage`</sub>

## Authentication &amp; Payments

- **[authsome](https://github.com/agentrhq/authsome)** — Local credential broker for AI agents. Log in once via OAuth2 or API key, encrypted vault stores credentials, local proxy injects them at request time so Cursor's agent never sees raw secrets. 45 providers bundled including GitHub, Google, OpenAI, Linear, Slack, Notion, Resend, Stripe
  <sub>★ 114 · Python · MIT · npx · pushed 2026-07-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add agentrhq/authsome`</sub>
- **[adding-auth](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/adding-auth/SKILL.md)** — Add OAuth login, session management, and protected routes with Auth.js (NextAuth)
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/adding-auth/SKILL.md`</sub>
- **[adding-stripe](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/adding-stripe/SKILL.md)** — Integrate Stripe checkout, subscriptions, webhooks, and customer portal
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/adding-stripe/SKILL.md`</sub>
- **[eu-einvoicing-en16931-compliance](https://github.com/usernamap/eu-b2b-compliance-mcp/tree/main/skills/eu-einvoicing-en16931-compliance)** — Validate, parse, generate, and convert EU/FR 2026 EN 16931 e-invoices (Factur-X PDF/A-3, Peppol UBL, XRechnung 3.0), run live INSEE/VIES/OpenPeppol audits, and generate/parse ISO 20022 SEPA pain.001, pain.008 &amp; camt.053/054 XML via Remote MCP
  <sub>MIT · in-repo · pushed 2026-12-17</sub>
  <sub>`git clone https://github.com/usernamap/eu-b2b-compliance-mcp.git && cd eu-b2b-compliance-mcp/skills/eu-einvoicing-en16931-compliance`</sub>

## Analytics &amp; Tracking

- **[adding-analytics](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/adding-analytics/SKILL.md)** — Add PostHog event tracking, page views, feature flags, and session replay to any web app
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/adding-analytics/SKILL.md`</sub>
- **[adding-feature-flags](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/adding-feature-flags/SKILL.md)** — Add feature flags for gradual rollouts and A/B testing using PostHog or a simple local implementation
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/adding-feature-flags/SKILL.md`</sub>
- **[agent-kill-switch](https://github.com/vivekchand/clawmetry/tree/main/skills/agent-kill-switch)** — Install ClawMetry to see what the coding agents on the machine are doing and spending, stop one session on request, and hold risky tool calls for approval (website)
  <sub>Python · MIT · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/vivekchand/clawmetry.git && cd clawmetry/skills/agent-kill-switch`</sub>
- **[posthog-llm-analytics](https://github.com/PostHog/skills/tree/main/skills/posthog/llm-analytics)** — Instrument LLM calls with token usage, latency, cost tracking, and model comparison
  <sub>Shell · MIT · in-repo · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/PostHog/skills.git && cd skills/skills/posthog/llm-analytics`</sub>
- **[posthog-migrations](https://github.com/PostHog/skills/tree/main/skills/posthog/migrations)** — Migrate from other analytics providers (Amplitude, Mixpanel, GA) to PostHog
  <sub>Shell · MIT · in-repo · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/PostHog/skills.git && cd skills/skills/posthog/migrations`</sub>

## Error Tracking &amp; Monitoring

- **[adding-error-tracking](https://github.com/spencerpauly/awesome-cursor-skills/tree/HEAD/resources/adding-error-tracking/SKILL.md)** — Add Sentry crash reporting, performance monitoring, and source maps
  <sub>Python · CC0-1.0 · in-repo · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/spencerpauly/awesome-cursor-skills.git && cd awesome-cursor-skills/resources/adding-error-tracking/SKILL.md`</sub>

## Tools

- **[npx skills](https://github.com/vercel-labs/skills)** — CLI to search, install, and manage skills
  <sub>★ 45k · TypeScript · MIT · npx · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add vercel-labs/agent-skills`</sub>
- **[PostHog/context-mill](https://github.com/PostHog/context-mill)** — Assemble context for AI agents into Agent Skills-compliant packages
  <sub>★ 73 · JavaScript · source · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/PostHog/context-mill.git`</sub>
- **[Routed](https://github.com/bshea-1/Routed)** — Universal local router for Agent Skills across Cursor, Claude Code, Antigravity, and MCP with zero-token sub-20ms hybrid matching
  <sub>★ 32 · TypeScript · MIT · npm · pushed 2026-12-20 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g routed`</sub>
- **[Skills Config Manager](https://github.com/zhyyhz7785/skills-config-manager)** — Local-first library and ledger for Cursor skills and rules; the library is not in effect until you deploy
  <sub>★ 2 · Rust · MIT · npx · pushed 2026-09-02 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add zhyyhz7785/software-product-discovery --skill software-product-discovery --skill software-design-aesthetics --skill extreme-speed`</sub>
- **[Anthropic Skill Creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator)** — Official skill for drafting, testing, and optimizing custom SKILL.md files
  <sub>Python · in-repo · pushed 2026-12-22</sub>
  <sub>`git clone https://github.com/anthropics/skills.git && cd skills/skills/skill-creator`</sub>

## Cursor Rules

- **[PatrickJS/awesome-cursorrules](https://github.com/PatrickJS/awesome-cursorrules)** — The most comprehensive collection of .cursorrules files, categorized by framework and language
  <sub>★ 41.3k · JavaScript · CC0-1.0 · source · pushed 2026-05-30 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/PatrickJS/awesome-cursorrules.git`</sub>
- **[sanjeed5/awesome-cursor-rules-mdc](https://github.com/sanjeed5/awesome-cursor-rules-mdc)** — Curated .mdc format rules with a generator tool
  <sub>★ 3.6k · Python · CC0-1.0 · clone · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/sanjeed5/awesome-cursor-rules-mdc.git`</sub>
- **[tugkanboz/awesome-cursorrules](https://github.com/tugkanboz/awesome-cursorrules)** — Showcases modern Cursor Rules system with MDC format
  <sub>★ 24 · MIT · clone · pushed 2026-09-29</sub>
  <sub>`git clone https://github.com/your-org/awesome-cursor-rules`</sub>

## Directories

- **[Awesome Web Scraping Skills](https://github.com/The-Web-Scraping-Insider/awesome-web-scraping-skills)** — Curated list of Agent Skills for web scraping, crawling and browser automation
  <sub>★ 279 · Python · npm · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g scrapeless-scraping-browser`</sub>
- **[awesome-agentic-ai](https://github.com/adriannoes/awesome-agentic-ai)** — Learning hub of Cursor, Claude Code, and Codex skills, prompts, notebooks, and papers
  <sub>★ 116 · Jupyter Notebook · MIT · source · pushed 2026-12-06</sub>
  <sub>`git clone https://github.com/adriannoes/awesome-agentic-ai.git`</sub>
- **[cursor-skills GitHub Topic](https://github.com/topics/cursor-skills)** — Browse community repos tagged with cursor-skills
  <sub>website</sub>
  <sub>`https://github.com/topics/cursor-skills`</sub>
- **[skills.sh](https://skills.sh/)** — Leaderboard and directory for popular skill repositories
  <sub>website</sub>
  <sub>`https://skills.sh/`</sub>
- **[AgentDepot.dev](https://agentdepot.dev/)** — Open-source explorer for agents, skills, and rules
  <sub>website</sub>
  <sub>`https://agentdepot.dev/`</sub>
- **[CursorDirectory](https://cursor.directory/)** — Community directory for Cursor rules and configurations
  <sub>website</sub>
  <sub>`https://cursor.directory/`</sub>

## Learning

- **[Cursor Skills Documentation](https://docs.cursor.com/agent/skills)** — Official docs on creating and using skills
  <sub>website</sub>
  <sub>`https://docs.cursor.com/agent/skills`</sub>
- **[Cursor Marketplace](https://cursor.com/marketplace)** — Browse and install official plugins with bundled skills
  <sub>website</sub>
  <sub>`https://cursor.com/marketplace`</sub>
- **[Agent Skills Specification](https://agentskills.io)** — The open standard for defining agent capabilities
  <sub>website</sub>
  <sub>`https://agentskills.io`</sub>
- **[Deep Dive SKILL.md](https://abvijaykumar.medium.com/deep-dive-skill-md-part-1-2-09fc9a536996)** — In-depth walkthrough of the SKILL.md format
  <sub>website</sub>
  <sub>`https://abvijaykumar.medium.com/deep-dive-skill-md-part-1-2-09fc9a536996`</sub>


---

Snapshot 2026-12-25. Stars, language, licence and last-push come from the GitHub API and drift daily.

Filter the same data in the browser on the [Atlas site](https://aaa.jeremyfhall.com/catalog/). Spreadsheet edition: retired. The last copy, built 2026-10-22, stays available but is no longer updated. The website is the maintained edition. Its last workbooks: [dark](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-DARK.xlsx) · [light](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-LIGHT.xlsx).
