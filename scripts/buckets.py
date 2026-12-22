"""Group each source list's sections into buckets, in the order a list's rows are published.

`16_build_all.order_rows` sorts a list's rows by bucket, in the order a map below names them, then by
stars; a section a map does not name keeps its own name as its bucket and sorts after the named ones.
That order is what the Markdown edition's per-list pages and the site inherit.

The maps were written for the Excel workbooks, whose validated palette had exactly eight hues, so every
map here has at most eight buckets and several fold a long list (e2b tags 24 sections, harness 21) into
them. The spreadsheet edition was retired in November 2026 and the eight-bucket cap went with it: a map
may now have as many buckets as reads well, and the comments below that talk about a "ninth hue" are
the history of why two sections share a bucket, not a rule. Every row still prints its own section name.
"""
import drift

# source key -> [(bucket name, [section names folded into it]), ...]
BUCKETS: dict[str, list[tuple[str, list[str]]]] = {
    "agents": [
        ("Frameworks", ["Frameworks"]),
        ("Software Development", ["Software Development"]),
        ("Conversational Agents", ["Conversational / General Agents"]),
        ("Automation", ["Automation"]),
        # Two spellings of one section: renamed upstream to `Memory - Knowledge Management` (2026-09).
        # Both are folded here on purpose. A section absent from this map keeps its own name as its
        # bucket, so listing only the new spelling would give this eight-bucket sheet a ninth that the
        # palette has no hue for -- the docstring's rule breaking quietly rather than loudly.
        ("Knowledge Management", ["Knowledge Management", "Memory - Knowledge Management"]),
        ("Research", ["Research"]),
        ("Testing & Evaluation", ["Testing and Evaluation"]),
        ("Game & Simulation", ["Game / Simulation"]),
    ],
    "e2b": [
        ("Coding", ["Coding"]),
        ("General Purpose", ["General purpose", "Open Source"]),
        ("Build-Your-Own & Dev Tools", [
            "Build-your-own", "Build your own", "Developer tools",
            "Tool for agents", "Technical challenges of building AI products"]),
        ("Productivity & Assistants", ["Productivity", "Personal assistant"]),
        ("Data & Business Intelligence", ["Data analysis", "Business intelligence", "Finance"]),
        ("Research & Science", ["Research", "Science"]),
        ("Multi-Agent & Memory", ["Multi-agent", "Memory management"]),
        ("Creative, Sales & Other", [
            "Content creation", "Design", "Web design", "Sales", "HR",
            "Blockchain", "Uncategorised"]),
    ],
    # Four sections arrived upstream after this map was written -- Configuration, Testing, Multi-Purpose and
    # Open Source Software -- and because an unmapped section keeps its own name as its bucket, they took
    # this sheet from eight buckets to twelve and stopped the run in `10_parse_sources.py`. They are folded
    # into the existing eight rather than given hues of their own: the palette has exactly eight, and the
    # rule in the docstring is to group rather than to cycle.
    "claudecode": [
        ("Official & Start Here", ["Start Here", "From Anthropic"]),
        # Testing joins observability rather than the workflow bucket that already holds Linting. Both
        # readings are defensible; this one keeps the hue meaning "checks the work rather than does it",
        # which is what TDD Guard and the QA auditors have in common. The row still prints "Testing".
        ("Observability & Monitoring", ["Observability & Monitoring", "Testing"]),
        # The two bundle sections land here because a bundle is what they are -- curated collections, which
        # is already what this bucket groups. Neither names a technique any other bucket carries.
        ("Docs, Knowledge & Research", [
            "Documentation, Knowledge & Learning", "Research & Scientific Inquiry",
            "Multi-Purpose", "Open Source Software", "Open Source Contribution & Maintenance",
            "Lists & Collections"]),
        ("Security", ["Security"]),
        ("Orchestration", ["Agent Orchestration"]),
        ("Memory & Context", ["Memory & Context Persistence"]),
        ("Clients & Infrastructure", [
            "Alternative Clients", "Providers, Runtime & Integration Infrastructure",
            "Infrastructure & DevOps"]),
        # Configuration sits with Status Lines and Design & UI/UX: this is already the bucket for reshaping
        # the client you have, which is what tweakcc's themes and Rulesync's generated configs do. Mods
        # (2026-10; prismantis's reply themes) is the same thing, and would otherwise have been a ninth hue.
        ("Workflow, UI & Media", [
            "Remote Control, Notifications & Voice I/O", "Design & UI/UX", "Linting",
            "Status Lines", "Skills", "Creative Media", "Writing & Prose Quality",
            "Configuration", "Mods"]),
    ],
    "harness": [
        ("Foundations & Tutorials", ["Foundations", "Tutorials & Educational"]),
        ("Agent Loop & Planning", ["Agent Loop", "Planning & Task Decomposition"]),
        ("Context & Memory", ["Context Delivery & Compaction", "Memory & State"]),
        ("Tools, Skills & MCP", ["Tool Design", "Skills & MCP"]),
        ("Security & Permissions", [
            "Security, Sandbox & Permissions", "Permissions & Authorization"]),
        ("Orchestration & Human-in-the-Loop", [
            "Task Runners & Orchestration", "Human-in-the-Loop"]),
        ("Evals, Tracing & Debugging", [
            "Evals & Verification", "Verification & CI Integration",
            "Observability & Tracing", "Debugging & Developer Experience"]),
        ("Implementations & Infrastructure", [
            "Demo Harnesses", "Generators & Meta-Harnesses",
            "Production Infrastructure & Operations", "Adjacent Collections",
            "Related Awesome Lists"]),
    ],
    "agents2026": [
        ("Coding Agents", ["Coding Agents"]),
        ("Frameworks & Platforms", ["Agent Frameworks", "Multi-Agent Platforms"]),
        ("Browser, Desktop & Workflow", [
            "Browser and Desktop Agents", "Task and Workflow Agents"]),
        ("Creative & Voice", ["Creative AI", "Voice Agents"]),
        ("Data, Research & Ops", [
            "Data and Research Agents", "Observability and Evaluation",
            "Protocols and Standards"]),
        ("Support, CRM & Sales", ["Customer Support and CRM Agents"]),
        ("Local & Open Models", ["Local and Self-Hosted AI", "Open-Source Models for Agents"]),
        ("Safety, Governance & Health", [
            "AI Governance and Compliance", "AI Safety and Guardrails",
            "Cybersecurity Agents", "Healthcare and Therapy Agents"]),
    ],
    "skills": [
        ("AI Platforms & Models", ["AI Platforms & Models", "Claude and Anthropic"]),
        ("Business & Productivity", ["Business, Productivity & Marketing"]),
        ("Cloud & Infrastructure", ["Cloud & Infrastructure"]),
        # `Agent Skills Specification` (new upstream, 2026-10; the SKILL.md spec) is the sheet's other
        # developer-facing shelf, so it shares that hue rather than spending the last one on a single row.
        ("Developer Tools & Frameworks", [
            "Developer Tools & Frameworks", "Model Context Protocol (MCP)",
            "GitHub Copilot", "Agent Skills Specification"]),
        ("Security & Web Intelligence", ["Security & Web Intelligence"]),
        ("Community Skills", ["Community Skills"]),
        ("Google Ecosystem", ["Google Ecosystem"]),
    ],
    "llmapps": [
        ("Starter Agents", ["Starter AI Agents"]),
        ("Advanced Agents", ["Advanced AI Agents"]),
        ("Multi-Agent & Autonomous", [
            "Multi-agent Teams", "Always-on Agents", "Autonomous Game-Playing Agents"]),
        ("RAG", ["RAG (Retrieval Augmented Generation)"]),
        ("Memory & Chat-with-X", ["LLM Apps with Memory", "Chat with X"]),
        ("MCP & Skills", ["MCP AI Agents", "Agent Skills"]),
        ("Voice & Generative UI", [
            "Voice AI Agents", "Generative UI and Agentic Frontends"]),
        # `AI Browser Tools` is new upstream and would have been this sheet's ninth bucket, which the
        # palette has no hue for. It joins the bucket named after what it is -- tooling around a model
        # rather than an agent built on one -- and the row still prints its own section name.
        # `Standalone Apps & Tools` (2026-10) was the next ninth bucket, and joins it for the same reason.
        ("Tooling & Courses", [
            "LLM Optimization Tools", "LLM Fine-tuning", "AI Browser Tools", "Standalone Apps & Tools",
            "AI Agent Framework Crash Courses"]),
    ],
    "opencode": [
        ("Official Repositories", ["Official Repositories"]),
        ("Plugins", ["PLUGINS"]),
        ("Agents", ["AGENTS"]),
        ("Themes", ["THEMES"]),
        ("Projects", ["PROJECTS"]),
        ("Resources", ["RESOURCES"]),
    ],
    "skills_aas": [
        ("Official Sources", ["Official Sources"]),
        ("Community Contributors", ["Community Contributors"]),
        ("Community", ["Community"]),
        ("Inspirations", ["Inspirations"]),
        ("Additional Sources", ["Additional Sources"]),
    ],
    "patterns": [
        ("Orchestration & Control", ["Orchestration & Control"]),
        ("Context & Memory", ["Context & Memory"]),
        ("Tool Use & Environment", ["Tool Use & Environment"]),
        ("Reliability & Eval", ["Reliability & Eval"]),
        ("Security & Safety", ["Security & Safety"]),
        ("Feedback Loops", ["Feedback Loops"]),
        ("UX & Collaboration", ["UX & Collaboration"]),
        ("Learning & Adaptation", ["Learning & Adaptation"]),
    ],
    # The original list already ships eight sections and its own palette order.
    "orchestrators": [
        ("Parallel Coding Agents — Terminal (TUI/CLI)", []),
        ("Parallel Coding Agents — Desktop & Web", []),
        ("Multi-Agent Swarms", []),
        ("Autonomous Loop Runners", []),
        ("Autonomous Task Runners", []),
        ("Agent Infrastructure & Primitives", []),
        ("Personal Assistants", []),
        ("Resting (no recent pushes)", []),
    ],
    "llmops_tensorchord": [
        ("Models & Fine Tuning", [
            "Large Language Model", "CV Foundation Model", "Audio Foundation Model",
            "Robotics Foundation Model", "Foundation Model Fine Tuning", "Model Editing"]),
        ("Serving & Inference", [
            "Large Model Serving", "Frameworks/Servers for Serving", "Optimizations", "ML Compiler"]),
        ("Training & AutoML", [
            "Frameworks for Training", "AutoML", "Federated ML", "Experiment Tracking"]),
        ("LLMOps Platforms", ["LLMOps", "ML Platforms"]),
        ("Search & Vector DBs", ["Vector search", "Hybrid search"]),
        ("Data & Features", [
            "Data Management", "Data Storage", "Data Tracking", "Feature Engineering",
            "Data/Feature enrichment"]),
        ("Observability, Profiling & Security", [
            "Observability", "Visualization", "Profiling", "Frameworks for LLM security"]),
        ("Deployment, Workspaces & Lists", [
            "Workflow", "Scheduling", "Model Management", "IDEs and Workspaces", "Code AI",
            "Awesome Lists"]),
    ],
    "mcp_devops_rohitg00": [
        ("Cloud & Infrastructure", [
            "Infrastructure as Code", "Container Orchestration", "Cloud Providers",
            "Database Management"]),
        ("Command Line & Version Control", ["Command Line", "Version Control"]),
        ("Security", ["Security"]),
        ("CI/CD, Build & Testing", [
            "Continuous Integration", "Mobile CI/CD", "DevOps Visibility", "Dependency Analysis",
            "Testing & Chaos Engineering", "Code Execution"]),
        ("Coding Agents & Browser Automation", ["Coding Agents", "Browser Automation"]),
        ("Aggregators & Frameworks", ["Aggregators", "Frameworks"]),
        ("Monitoring & Observability", [
            "Metrics & Monitoring", "Application Performance Monitoring",
            "Alerting & Notification", "Social Media Monitoring"]),
        ("Project, Memory & Resources", [
            "Ticketing Systems", "Project Management", "CMS & Web Platforms", "Memory & Context",
            "API Cost Management", "Related Resources"]),
    ],
    "mcp_punkpeye": [
        ("Developer Tools & Code", [
            "Developer Tools", "Coding Agents", "Version Control", "Command Line",
            "Code Execution", "Frameworks", "OS Automation"]),
        ("Data, Databases & Search", [
            "Search & Data Extraction", "Databases", "Data Platforms", "Data Science Tools",
            "Data Visualization", "end to end RAG platforms"]),
        ("Knowledge, Files & Research", [
            "Knowledge & Memory", "File Systems", "Research", "Education"]),
        ("Finance & Commerce", [
            "Finance & Fintech", "E-Commerce", "Legal", "Delivery", "Real Estate", "Cryptography"]),
        # `Identity` is new upstream and was the ninth bucket this sheet grew, which is one more hue than the
        # palette has. It joins Security, which is the shelf an identity or auth server shares in practice.
        # `Security & Governance` arrived the same way `Identity` did and joins it here, next to the
        # `Security` shelf it is a narrower spelling of.
        ("Cloud, Security & Monitoring", [
            "Security", "Identity", "Security & Governance", "Aggregators", "Cloud Platforms", "Monitoring", "Embedded System",
            "Home Automation", "Industrial & IoT"]),
        ("Communication & Marketing", [
            "Communication", "Marketing", "Social Media", "Customer Data Platforms",
            "Support & Service Management", "Conversational AI", "Translation Services"]),
        ("Browser, Media & Creative", [
            "Browser Automation", "Art & Culture", "Gaming", "Multimedia Process",
            "Architecture & Design", "Text-to-Speech", "Podcasts", "Speech-to-Text"]),
        # `Jobs` (2026-10, job-search servers) would have been the ninth hue; it is a working-life domain, so here.
        ("Workplace & Other Domains", [
            "Other Tools and Integrations", "Workplace & Productivity", "Travel & Transportation",
            "Location Services", "Biology, Medicine and Bioinformatics", "Sports",
            "Product Management", "Spirituality & Esoterica", "Environment & Nature",
            "Aerospace & Astrodynamics", "Agreements & Coordination", "Health & Wellness",
            "Accessibility", "Jobs"]),
    ],
    "aiagents_jenqyang": [
        ("Frameworks", ["Frameworks"]),
        ("Autonomous Task Solvers", ["Autonomous Agent Task Solver Projects"]),
        ("Multi-Agent & Simulation", [
            "Multi-Agent Task Solver Projects", "Agent Society Simulation"]),
        ("Tools & Components", ["Tools", "Advanced Components"]),
        ("Benchmarks & Evaluators", ["Benchmark/Evaluator"]),
        ("Platforms & APIs", ["Platforms/API"]),
        ("Papers & Surveys", ["Survey", "Paper-List Repo"]),
        ("Lists & Blogs", ["Reference Repo", "Blog"]),
    ],
    "cc_plugins": [
        ("Development & Engineering", [
            "Development Engineering", "Git Workflow", "Official Claude Code Plugins"]),
        ("Workflow Orchestration", ["Workflow Orchestration"]),
        ("Quality, Testing & Security", ["Code Quality Testing", "Security, Compliance, & Legal"]),
        ("Automation & DevOps", ["Automation DevOps"]),
        ("Business, Marketing & Product", [
            "Marketing Growth", "Project & Product Management", "Business Sales",
            "Lifestyle & Entertainment"]),
        ("Data, Docs & Knowledge", [
            "Data Analytics", "Documentation", "Knowledge Management",
            "Thinking & Knowledge Management"]),
        ("Design, Media & Integrations", [
            "Design UX", "AI & Speech", "Audio & Media", "Communication & Integrations",
            "Companion Apps & Tools"]),
        ("MCP, Skills & Marketplaces", [
            "MCP Servers", "Skills & Frameworks", "External Marketplaces", "Marketplaces",
            "Resources"]),
    ],
    "cc_subagents_voltagent": [
        ("01. Core Development", ["01. Core Development"]),
        ("02. Language Specialists", ["02. Language Specialists"]),
        ("03. Infrastructure", ["03. Infrastructure"]),
        ("04. Quality & Security", ["04. Quality & Security"]),
        ("05. Data & AI", ["05. Data & AI"]),
        ("06. Developer Experience", ["06. Developer Experience"]),
        ("07. Specialized Domains", ["07. Specialized Domains"]),
        ("Business, Meta & Research", [
            "08. Business & Product", "09. Meta & Orchestration", "10. Research & Analysis"]),
    ],
    "cc_toolkit_rohitg00": [
        ("Plugins", ["All Plugins", "Featured"]),
        ("Agents", [
            "Core Development", "Language Experts", "Infrastructure", "Quality Assurance",
            "Data & AI", "Developer Experience", "Specialized Domains", "Business & Product",
            "Orchestration", "Research & Analysis"]),
        ("Skills", ["Community Agent Tools", "Community Skills", "Skills", "SKY-lv Skills"]),
        ("Commands", [
            "Git", "Testing", "Architecture", "Documentation", "Security", "Refactoring",
            "DevOps", "Workflow"]),
        ("Ecosystem & Companion Apps", ["Ecosystem", "Companion Apps & GUIs"]),
        ("Hooks & MCP Configs", ["Hook Scripts", "Related SDKs", "MCP Configs"]),
        ("Rules, Contexts & Templates", ["Rules", "Contexts", "Templates"]),
        ("Docs & Examples", ["Resources", "Related Awesome Lists", "Examples"]),
    ],
    "claudecode_jq": [
        ("Official & Guides", ["Official Resources", "Guides & Learning"]),
        ("Agents & Orchestration", ["Agents & Orchestration"]),
        ("Agent Skills", ["Agent Skills"]),
        ("Plugins & IDE Integrations", ["Claude Plugins", "IDE & Editor Integrations"]),
        ("Tools & Utilities", ["Tools & Utilities"]),
        ("Clients & GUIs", ["Clients & GUIs"]),
        ("Infrastructure & SDKs", ["Infrastructure & Proxies", "SDKs & Development Kits"]),
        ("Usage & Observability", ["Usage & Observability"]),
    ],
    "codexcli": [
        ("Official & Getting Started", ["Official Resources", "Getting Started"]),
        ("Skills, Subagents & Templates", ["Skills", "Subagents", "AGENTS.md Templates"]),
        ("MCP Servers", ["MCP Servers"]),
        ("Clients, IDE & Remote", [
            "GUI & Desktop Apps", "IDE & Editor Integrations", "Remote Access", "Shell & Terminal"]),
        ("Plugins & Hooks", ["Plugins", "Hooks"]),
        ("Sessions, Providers & Automation", [
            "Session & Workflow Management", "Model Providers & Proxies", "Account & Auth",
            "Cross-Agent Tools", "CI/CD & Automation"]),
        ("Monitoring & Sandboxing", ["Monitoring & Analytics", "Docker & Sandboxing"]),
        ("Docs & Community", ["Tutorials & Articles", "Comparisons", "Community"]),
    ],
    "codingtools_a4d": [
        ("Editors & Completion", ["Code Editors and Assistants", "Code Completion"]),
        ("Agents & CLI", ["Coding Agents", "CLI Tools"]),
        ("Builders & UI", ["App Builders", "UI Generators"]),
        ("Review, Testing & QA", ["Code Review and Refactoring", "Testing and QA"]),
        ("Search, Docs & Lists", ["Code Search and Navigation", "Documentation", "Related Lists"]),
        ("Models & Local Runtimes", ["Code Models", "Local LLM Tools"]),
        ("Frameworks, MCP & Data", [
            "AI Frameworks and SDKs", "MCP Servers and Directories", "Database and API Tools"]),
        ("Productivity, DevOps & Security", [
            "Developer Productivity Tools", "DevOps and Infrastructure", "Security"]),
    ],
    "cursorrules": [
        ("Frontend & UI", [
            "Frontend Frameworks and Libraries", "CSS and Styling", "State Management"]),
        ("Backend & Data", ["Backend and Full-Stack", "Database and API"]),
        ("Language-Specific", ["Language-Specific"]),
        ("Build Tools & Development", ["Build Tools and Development"]),
        ("Testing", ["Testing"]),
        ("Mobile Development", ["Mobile Development"]),
        ("Games & Graphics", ["Games and Graphics"]),
        ("Ops, Security & Reference", [
            "Hosting and Deployments", "Security", "Documentation", "Directories"]),
    ],
    "devtools_murdza": [
        ("Development Environments", ["AI-Native IDEs", "IDE Extensions"]),
        ("Terminal", ["Terminal Agents", "CLI Utilities"]),
        ("Web-Based Tools", [
            "App Builders", "UI Generators", "Coding Agents", "Codebase Intelligence",
            "Database & SQL", "Snippet & Utility Tools"]),
        ("Desktop & Mobile", ["Desktop & Mobile Applications"]),
        ("Automated Workflows", ["PR & Code Review Bots", "CI/CD & Testing Automation"]),
        ("Agent Infrastructure", [
            "Multi-Agent Orchestration", "Sandboxing & Isolation",
            "Configuration & Context Management", "Usage Analytics & Cost Tracking"]),
        ("Specialized Tools", ["Git & Commit Helpers", "Documentation Generation"]),
        ("Resources", ["Resources"]),
    ],
    "geminicli": [
        ("Official & Forks", ["Official", "Forks"]),
        ("Commands, Extensions & Prompts", ["Commands & Extensions", "Prompts"]),
        ("MCP Servers", ["MCP Servers"]),
        ("Orchestration & Frameworks", ["Agent Orchestration & CLI Tools", "Frameworks"]),
        ("Dev Tools & Utilities", ["Development Tools & Utilities"]),
        ("Interfaces & Editor Plugins", [
            "Interfaces", "Neovim Plugins", "Browser Extensions", "Fun"]),
        ("Bridges & SDKs", ["API Bridges & Proxies", "SDKs"]),
        ("Docs & Adjacent", [
            "Documentation & Examples", "Non-Gemini CLI", "Education & Study Tools"]),
    ],
    "llmagents_kaushikb11": [
        ("Core Frameworks", ["Core Frameworks"]),
        ("Multi-Agent Orchestration", [
            "Multi-Agent Orchestration", "Autonomous Agents (2023 wave)"]),
        ("CLI Agent Harnesses", ["CLI Agent Harnesses"]),
        ("Builders & Infrastructure", ["Low-Code & Visual Builders", "Agent Infrastructure"]),
        ("Memory, Retrieval & Data", ["Memory & Context", "Retrieval & Data"]),
        ("Safety, Security & Evaluation", ["Safety, Security & Evaluation"]),
        ("Domain-Specific Agents", ["Domain-Specific Agents"]),
        ("Research & Inactive", ["Research & Experimental", "Inactive"]),
    ],
    "llmops_inftyai": [
        ("Inference Engines & Platforms", [
            "Inference Engine", "Inference Platform", "Middleware", "Simulator"]),
        ("Routers & Gateways", ["LLM Router", "AI Gateway"]),
        ("Frameworks, Tools & Output", ["Agent Framework", "Tool", "Output"]),
        ("Agents & Terminals", ["AI Terminal", "AI Agent", "Code Agent"]),
        ("Workflow & Self-Evolving", ["Workflow", "Evolutionary Framework", "Evolve Agent"]),
        ("RAG & Databases", ["RAG", "Database"]),
        ("Training & Fine-Tuning", ["Framework", "FineTune", "RLHF", "Agentic RL"]),
        ("Observability, Benchmarks & Clients", [
            "Application Framework", "Observation", "Benchmark", "Chatbot", "Sandbox"]),
    ],
    "skills_cursor_spencerpauly": [
        ("Cursor-Native", ["Cursor-Native"]),
        ("Plugins", ["Plugins"]),
        ("Code Quality & Testing", ["Code Quality & Security", "Testing"]),
        ("Frontend & Documentation", ["Frontend & UI", "Documentation"]),
        ("Workflow, Planning & Utilities", ["Workflow", "Planning & Architecture", "Utilities"]),
        ("Infrastructure & Dependencies", ["Infrastructure & DevOps", "Dependencies"]),
        ("Analytics, Auth & Monitoring", [
            "Analytics & Tracking", "Authentication & Payments", "Error Tracking & Monitoring"]),
        ("Cursor Resources", ["Cursor Rules", "Learning", "Directories", "Tools"]),
    ],
    "prompteng_promptslab": [
        ("Coding Agents", ["Vibe Coding and AI Coding Assistants"]),
        ("Frameworks & Optimizers", ["Agent Frameworks", "Prompt Optimization Tools"]),
        ("MCP", ["MCP (Model Context Protocol)"]),
        ("Autonomous Loops & Ports", [
            "General-Purpose Descendants", "Platform Ports & Hardware Forks"]),
        ("Research Agents", ["Research-Agent Systems"]),
        ("Domain Adaptations", ["Domain-Specific Adaptations"]),
        ("Prompt Evals & Security", [
            "Prompt Management and Testing", "LLM Evaluation Tools", "Evaluation & Benchmarks",
            "Red Teaming and Prompt Security"]),
        ("Guides & Collections", ["Other Notable Repositories", "Related Resources"]),
    ],
    # The scout's ten sections are atlas categories, so the folds follow the category list: the two
    # "build an agent" shelves together, and the two "check the agent" shelves together.
    "scout": [
        ("Orchestration & Frameworks", ["Orchestrators & Multi-Agent", "Frameworks & SDKs"]),
        ("Coding Agents", ["Coding Agents"]),
        ("Agent Skills", ["Agent Skills"]),
        ("MCP Servers", ["MCP Servers"]),
        ("Context, Memory & RAG", ["Context, Memory & RAG"]),
        ("Security & Evals", ["Sandbox, Security & Governance", "Observability & Evals"]),
        ("Assistants & Domain Agents", ["Assistants & Domain Agents"]),
        ("Plugins & Clients", ["Plugins, Themes & Clients"]),
    ],
}
# The GitLab scout's sections are the GitHub scout's, so it folds the same way.
BUCKETS["gitlab"] = BUCKETS["scout"]


def bucket_map(source: str) -> dict[str, str]:
    """section name -> bucket name for one source.

    Under AAA_PROVISIONAL this also carries the run's placements from `drift.py`: a section that
    replaced one a map names takes that section's bucket for this run, with an annotation saying so.
    The curated map wins where both name a section. Without the env var there are no placements, so a
    local run sees exactly the map written here.
    """
    out: dict[str, str] = {s: b for s, b in drift.bucket_overrides(source).items()}
    for bucket, sections in BUCKETS.get(source, []):
        for s in sections:
            out[s] = bucket
    return out


def bucket_order(source: str) -> list[str]:
    return [b for b, _ in BUCKETS.get(source, [])]


def check() -> None:
    for k, v in BUCKETS.items():
        names = [b for b, _ in v]
        if len(names) != len(set(names)):
            raise SystemExit(f"duplicate bucket in {k}")
    print(f"{len(BUCKETS)} sources, buckets per list: "
          + ", ".join(f"{k}={len(v)}" for k, v in BUCKETS.items()))


if __name__ == "__main__":
    check()
