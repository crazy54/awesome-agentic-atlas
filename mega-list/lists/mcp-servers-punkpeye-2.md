# MCP Servers (punkpeye)

A collection of MCP servers.

Curated by **[punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers)** — all credit for the selection belongs there. This page adds stars, platform evidence, an install line and a screenshot to each entry.

4,997 entries · 4,985 distinct repos · 60 sections

[← back to the mega list](../README.md)

Page **2** of 7, because this list is longer than the 512 KB GitHub will render in one file. In order: [1](mcp-servers-punkpeye.md) · **2** · [3](mcp-servers-punkpeye-3.md) · [4](mcp-servers-punkpeye-4.md) · [5](mcp-servers-punkpeye-5.md) · [6](mcp-servers-punkpeye-6.md) · [7](mcp-servers-punkpeye-7.md) — [continue on page 3 →](mcp-servers-punkpeye-3.md)

## Contents

- [Command Line](#command-line) (33)
- [Databases](#databases) (157)
- [Search &amp; Data Extraction](#search--data-extraction) (298)
- [Data Science Tools](#data-science-tools) (49)
- [Data Visualization](#data-visualization) (12)
- [Data Platforms](#data-platforms) (60)
- [end to end RAG platforms](#end-to-end-rag-platforms) (6)
- [Knowledge &amp; Memory](#knowledge--memory) (388)

## Command Line

<sub>Entries 22–33 of 33. The rest are on this page's other parts, linked above and below.</sub>

- **[polymatx/opsgate](https://github.com/polymatx/opsgate)** — Safety gate between AI agents and your servers: 25 typed tools (services, logs, Docker, disk, ports, files, nginx) that build their own argv, so the agent never passes a command string. Deny-by-default observe / operate / full modes per host, human approval for every change via MCP elicitation, and a hash-chained audit log that also records refusals. Local or over SSH with known_hosts verification
  <sub>★ 4 · Go · MIT · go · pushed 2026-12-08 · Win? · WSL2? · macOS · Linux · Docker</sub>
  <sub>`go install github.com/polymatx/opsgate/cmd/opsgate@latest`</sub>
- **[WhenLabs-org/when](https://github.com/WhenLabs-org/when)** — Developer toolkit: stack detection for AI context files, port conflicts, .env schema validation, docs drift, dependency license audits and task timing
  <sub>★ 4 · TypeScript · MIT · npx · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @whenlabs/when install`</sub>
- **[HasanJahidul/localhost-mcp](https://github.com/HasanJahidul/localhost-mcp)** — Inspect, manage and kill local dev servers: see what listens on each port, diagnose port conflicts, find zombie processes and kill by PID or port
  <sub>★ 4 · TypeScript · MIT · npm · pushed 2026-05-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g localhost-mcp`</sub>
- **[AICommander-dev/aicommander](https://github.com/AICommander-dev/aicommander)** — Outbound-only remote shell, detached long-running jobs and temporary file transfer for AI agents, without exposing SSH, ports or a VPN
  <sub>★ 3 · Dockerfile · MIT · source · pushed 2026-11-29 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/AICommander-dev/aicommander.git`</sub>
- **[gerard-kanters/mcp-linux-tools](https://github.com/gerard-kanters/mcp-linux-tools)** — Administer a Linux server: read files and logs, manage systemd services and cron jobs, run read-only MySQL queries, WP-CLI, Git and sandboxed Python
  <sub>★ 2 · Python · GPL-2.0 · source · pushed 2026-07-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/gerard-kanters/mcp-linux-tools.git`</sub>
- **[kurojack-jp/SoraCommander](https://github.com/kurojack-jp/SoraCommander)** — Lets ChatGPT read files and run commands on your own Windows PC through OpenAI's Secure MCP Tunnel. Commands and edits open a local approval window and run only after you approve them, and Broker mode refuses to re-run a command whose outcome is unknown, even after a restart
  <sub>★ 2 · Python · AGPL-3.0 · clone · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/kurojack-jp/SoraCommander.git`</sub>
- **[pom6i4/enclave-gateway](https://github.com/pom6i4/enclave-gateway)** — Run commands, transfer files and forward TCP connections to SSH targets through a Windows VPN appliance and RDP bastion, with optional MCP access policies
  <sub>★ 2 · Python · MIT · clone · pushed 2026-11-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/pom6i4/enclave-gateway.git`</sub>
- **[Easton-OU/rootpilot-mcp](https://github.com/Easton-OU/rootpilot-mcp)** — Read-only SSH diagnostics for Linux and Docker servers using a fixed command allowlist, with secret redaction and per-command timeouts
  <sub>★ 1 · TypeScript · MIT · source · pushed 2026-07-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Easton-OU/rootpilot-mcp.git`</sub>
- **[tarides/sudo-proxy](https://github.com/tarides/sudo-proxy)** — Run privileged commands locally or over SSH, each gated by a single-keypress human approval before sudo, with audit logging and no stored password
  <sub>★ 1 · Rust · MIT · cargo · pushed 2026-12-03 · WSL2 · macOS? · Linux</sub>
  <sub>`cargo install sudo-proxy`</sub>
- **[dbhq-uk/heliograph](https://github.com/heliograph-io/heliograph)** — Run commands on machines you cannot SSH into, such as air-gapped or bastion-only hosts, via git, file shares or S3, with timestamped run logs
  <sub>Shell · Apache-2.0 · npx · pushed 2026-11-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx skills add heliograph-io/heliograph # any agent, via skills.sh`</sub>
- **[eyvant/spm](https://github.com/eyvant/spm)** — Run dev servers, workers and scheduled jobs as persistent native services (systemd, launchd, Windows services) instead of background shells, then inspect their status and logs; user scope by default, no elevation needed
  <sub>Go · MIT · psh · pushed 2026-12-01 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://github.com/eyvant/spm/releases/latest/download/install.ps1 | iex`</sub>
- **[mureev/mac-terminal-mcp](https://github.com/mureev/mac-terminal-mcp)** — Sandboxed macOS terminal for Claude chat and Cowork: shell commands, tmux sessions and file edits inside a Seatbelt sandbox that blocks ~/.ssh, ~/.aws, the Keychain and startup files, with no approval dialogs
  <sub>Python · MIT · source · pushed 2026-11-25 · macOS</sub>
  <sub>`git clone https://github.com/mureev/mac-terminal-mcp.git`</sub>

## Databases

- **[googleapis/genai-toolbox](https://github.com/googleapis/mcp-toolbox)** — Open-source server providing easy, fast and secure database tools
  <sub>★ 17.2k · Go · Apache-2.0 · npx · pushed 2026-12-08 · macOS</sub>
  <sub>`npx @toolbox-sdk/server --config tools.yaml`</sub>
- **[get-convex/convex-backend](https://github.com/convex/convex-backend)** — Convex database integration to introspect tables and functions and run one-off queries
  <sub>★ 12.8k · TypeScript · source · pushed 2026-12-08 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/get-convex/convex-backend.git`</sub>
- **[bram2w/baserow](https://github.com/baserow/baserow)** — Baserow database integration: search and list tables, and create, read, update and delete rows
  <sub>★ 6.5k · Python · docker · pushed 2026-12-08 · WSL2 · Linux · Docker</sub>
  <sub>`docker run -v baserow_data:/baserow/data -p 80:80 -p 443:443 baserow/baserow:3.0.0`</sub>
- **[crystaldba/postgres-mcp](https://github.com/crystaldba/postgres-mcp)** — Postgres development and operations: performance analysis, tuning and health checks
  <sub>★ 3.5k · Python · MIT · pipx · pushed 2026-11-30 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pipx install postgres-mcp`</sub>
- **[supabase-community/supabase-mcp](https://github.com/supabase/mcp)** — Connect to your Supabase project to manage tables, fetch config and query data
  <sub>★ 3k · TypeScript · Apache-2.0 · source · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/supabase-community/supabase-mcp.git`</sub>
- **[benborla29/mcp-server-mysql](https://github.com/benborla/mcp-server-mysql)** — MySQL database integration with configurable access controls and schema inspection
  <sub>★ 2.2k · JavaScript · MIT · clone · pushed 2026-07-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/benborla/mcp-server-mysql.git`</sub>
- **[qdrant/mcp-server-qdrant](https://github.com/qdrant/mcp-server-qdrant)** — Qdrant integration
  <sub>★ 1.6k · Python · Apache-2.0 · npx · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @smithery/cli install mcp-server-qdrant --client claude`</sub>
- **[designcomputer/mysql_mcp_server](https://github.com/designcomputer/mysql_mcp_server)** — MySQL database integration with configurable access controls, schema inspection and security guidelines
  <sub>★ 1.4k · Python · MIT · pip · pushed 2026-10-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install mysql-mcp-server`</sub>
- **[ArcadeData/arcadedb](https://github.com/ArcadeData/arcadedb)** — Built into ArcadeDB, a multi-model database (graph, document, key-value, time-series, vector) with SQL, Cypher, Gremlin and MongoDB QL support
  <sub>★ 1.3k · Java · Apache-2.0 · source · pushed 2026-12-08 · Win? · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/ArcadeData/arcadedb.git`</sub>
- **[xing5/mcp-google-sheets](https://github.com/xing5/mcp-google-sheets)** — Create, read, update and manage spreadsheets through the Google Sheets API
  <sub>★ 1k · Python · MIT · uv · pushed 2026-05-14 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx mcp-google-sheets@latest`</sub>
- **[neo4j-contrib/mcp-neo4j](https://github.com/neo4j-contrib/mcp-neo4j)** — Neo4j integration: run queries, use Neo4j as knowledge graph memory and manage Neo4j Aura instances
  <sub>★ 997 · Python · MIT · source · pushed 2026-09-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/neo4j-contrib/mcp-neo4j.git`</sub>
- **[ClickHouse/mcp-clickhouse](https://github.com/ClickHouse/mcp-clickhouse)** — ClickHouse database integration with schema inspection and query capabilities
  <sub>★ 923 · Python · Apache-2.0 · pip · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install 'mcp-clickhouse[chdb]'`</sub>
- **[alexanderzuev/supabase-mcp-server](https://github.com/alexander-zuev/supabase-mcp-server)** — Execute SQL queries and explore Supabase databases
  <sub>★ 837 · Python · Apache-2.0 · pipx · pushed 2026-08-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install supabase-mcp-server`</sub>
- **[neondatabase/mcp-server-neon](https://github.com/neondatabase/mcp-server-neon)** — Create and manage Postgres databases with Neon Serverless Postgres
  <sub>★ 671 · TypeScript · MIT · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/neondatabase/mcp-server-neon.git`</sub>
- **[redis/mcp-redis](https://github.com/redis/mcp-redis)** — Manage and search data in Redis
  <sub>★ 646 · Python · MIT · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx --from git+https://github.com/redis/mcp-redis.git@0.2.0 redis-mcp-server --url redis://localhost:6379/0`</sub>
- **[chroma-core/chroma-mcp](https://github.com/chroma-core/chroma-mcp)** — Access local and cloud Chroma instances for retrieval
  <sub>★ 605 · Python · Apache-2.0 · source · pushed 2025-09-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/chroma-core/chroma-mcp.git`</sub>
- **[centralmind/gateway](https://github.com/centralmind/gateway)** — Automatically generate APIs from database schema and data for PostgreSQL, ClickHouse, MySQL, Snowflake, BigQuery and Supabase
  <sub>★ 552 · Go · Apache-2.0 · clone · pushed 2025-07-18 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/centralmind/gateway.git`</sub>
- **[subnetmarco/pgmcp](https://github.com/subnetmarco/pgmcp)** — Natural-language queries for any PostgreSQL database, with automatic streaming and read-only safety
  <sub>★ 543 · Go · brew · pushed 2026-05-26 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`brew install pgmcp`</sub>
- **[pab1it0/prometheus-mcp-server](https://github.com/pab1it0/prometheus-mcp-server)** — Query and analyze Prometheus, the open-source monitoring system
  <sub>★ 528 · Python · MIT · helm · pushed 2026-11-14 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`helm install prometheus-mcp-server \`</sub>
- **[FreePeak/db-mcp-server](https://github.com/FreePeak/db-mcp-server)** — MySQL and PostgreSQL access: query execution, transaction management, schema exploration, query building and performance analysis
  <sub>★ 488 · Go · MIT · clone · pushed 2026-12-04 · Win? · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/FreePeak/db-mcp-server.git`</sub>
- **[domdomegg/airtable-mcp-server](https://github.com/domdomegg/airtable-mcp-server)** — Airtable database integration with schema inspection, read and write capabilities
  <sub>★ 456 · TypeScript · MIT · source · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/domdomegg/airtable-mcp-server.git`</sub>
- **[runekaagaard/mcp-alchemy](https://github.com/runekaagaard/mcp-alchemy)** — Access PostgreSQL, MySQL, MariaDB, SQLite, Oracle, SQL Server and more via SQLAlchemy, with schema and relationship inspection and large dataset analysis
  <sub>★ 422 · Python · MPL-2.0 · clone · pushed 2026-10-15 · WSL2 · Linux · Docker</sub>
  <sub>`git clone git@github.com:runekaagaard/mcp-alchemy.git`</sub>
- **[cr7258/elasticsearch-mcp-server](https://github.com/cr7258/elasticsearch-mcp-server)** — Interact with Elasticsearch
  <sub>★ 325 · Python · Apache-2.0 · uv · pushed 2026-11-11 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx elasticsearch-mcp-server --transport sse`</sub>
- **[Snowflake-Labs/mcp](https://github.com/Snowflake-Labs/mcp)** — Snowflake: prompt Cortex Agents, query structured and unstructured data, manage objects, run SQL and query semantic views, with RBAC and CRUD controls
  <sub>★ 302 · Python · Apache-2.0 · npx · pushed 2026-05-15 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @modelcontextprotocol/inspector uvx snowflake-labs-mcp --service-config-file <path_to_file>/tools_config.yaml --connection-name "default"`</sub>
- **[kiliczsh/mcp-mongo-server](https://github.com/kiliczsh/mcp-mongo-server)** — MongoDB database integration
  <sub>★ 282 · TypeScript · MIT · npx · pushed 2026-11-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y mcp-mongo-server mongodb://localhost:27017/mydatabase`</sub>
- **[wenb1n-dev/mysql_mcp_server_pro](https://github.com/wenb1n-dev/mysql_mcp_server_pro)** — MySQL CRUD plus database anomaly analysis and role-based permission control, with easily extensible custom tools
  <sub>★ 249 · Python · MIT · pip · pushed 2025-08-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install mysql_mcp_server_pro`</sub>
- **[gannonh/firebase-mcp](https://github.com/gannonh/firebase-mcp)** — Firebase services including Auth, Firestore and Storage
  <sub>★ 247 · TypeScript · MIT · npm · pushed 2025-10-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g firebase-tools`</sub>
- **[zilliztech/mcp-server-milvus](https://github.com/zilliztech/mcp-server-milvus)** — Interact with Milvus and Zilliz databases
  <sub>★ 245 · Python · Apache-2.0 · clone · pushed 2026-08-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/zilliztech/mcp-server-milvus.git`</sub>
- **[XGenerationLab/xiyan_mcp_server](https://github.com/XGenerationLab/xiyan_mcp_server)** — Fetch data from databases with natural-language queries, using XiyanSQL as the text-to-SQL model
  <sub>★ 238 · Python · Apache-2.0 · pip · pushed 2026-02-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install xiyan-mcp-server`</sub>
- **[furey/mongodb-lens](https://github.com/furey/mongodb-lens)** — Full-featured MongoDB database integration
  <sub>★ 207 · JavaScript · MIT · npx · pushed 2026-11-21 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx -y mongodb-lens`</sub>
- **[isaacwasserman/mcp-snowflake-server](https://github.com/isaacwasserman/mcp-snowflake-server)** — Snowflake integration with read and optional write operations, plus insight tracking
  <sub>★ 185 · Python · GPL-3.0 · npx · pushed 2025-10-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli install mcp_snowflake_server --client claude`</sub>
- **[faucetdb/faucet](https://github.com/faucetdb/faucet)** — Turn PostgreSQL, MySQL, MariaDB, SQL Server, Oracle, SQLite or Snowflake into MCP tools and a REST API, with API keys and per-table role-based access
  <sub>★ 180 · Go · MIT · npx · pushed 2026-10-18 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx @faucetdb/faucet serve`</sub>
- **[ktanaka101/mcp-server-duckdb](https://github.com/ktanaka101/mcp-server-duckdb)** — DuckDB database integration with schema inspection and query capabilities
  <sub>★ 178 · Python · MIT · npx · pushed 2025-05-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli install mcp-server-duckdb --client claude`</sub>
- **[QuantGeekDev/mongo-mcp](https://github.com/QuantGeekDev/mongo-mcp)** — MongoDB integration for interacting directly with databases
  <sub>★ 175 · TypeScript · MIT · npx · pushed 2025-03-15 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @smithery/cli install mongo-mcp --client claude`</sub>
- **[confluentinc/mcp-confluent](https://github.com/confluentinc/mcp-confluent)** — Confluent integration to interact with Confluent Kafka and Confluent Cloud REST APIs
  <sub>★ 172 · TypeScript · MIT · npx · pushed 2026-12-04 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx @confluentinc/mcp-confluent --init-config`</sub>
- **[f4ww4z/mcp-mysql-server](https://github.com/f4ww4z/mcp-mysql-server)** — MySQL database integration for secure database operations
  <sub>★ 171 · JavaScript · MIT · npx · pushed 2025-11-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli install @f4ww4z/mcp-mysql-server --client claude`</sub>
- **[weaviate/mcp-server-weaviate](https://github.com/weaviate/mcp-server-weaviate)** — Use Weaviate collections as a knowledge base and as a chat memory store
  <sub>★ 162 · source · pushed 2026-05-26</sub>
  <sub>`git clone https://github.com/weaviate/mcp-server-weaviate.git`</sub>
- **[aliyun/alibabacloud-tablestore-mcp-server](https://github.com/aliyun/alibabacloud-tablestore-mcp-server)** — Alibaba Cloud Tablestore: add documents and search them semantically by vectors and scalars, suited to serverless RAG
  <sub>★ 157 · Java · Apache-2.0 · source · pushed 2026-03-19</sub>
  <sub>`git clone https://github.com/aliyun/alibabacloud-tablestore-mcp-server.git`</sub>
- **[ergut/mcp-bigquery-server](https://github.com/ergut/mcp-bigquery-server)** — Access and query Google BigQuery databases
  <sub>★ 148 · TypeScript · MIT · clone · pushed 2026-05-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ergut/mcp-bigquery-server`</sub>
- **[ashishsinha1602/schemagate](https://github.com/ashishsinha1602/schemagate)** — Selects the schema objects a SQL agent sees and returns only the tables the calling principal may read, on Postgres, Oracle, MySQL and SQL Server
  <sub>★ 140 · Python · Apache-2.0 · uv · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx schemagate-mcp --url demo # bundled 42-table sample, nothing to set up`</sub>
- **[jparkerweb/mcp-sqlite](https://github.com/jparkerweb/mcp-sqlite)** — Interact with SQLite databases
  <sub>★ 130 · JavaScript · MIT · source · pushed 2026-04-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/jparkerweb/mcp-sqlite.git`</sub>
- **[LucasHild/mcp-server-bigquery](https://github.com/LucasHild/mcp-server-bigquery)** — BigQuery database integration with schema inspection and query capabilities
  <sub>★ 129 · Python · MIT · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/LucasHild/mcp-server-bigquery.git`</sub>
- **[tuannvm/mcp-trino](https://github.com/tuannvm/mcp-trino)** — Trino integration
  <sub>★ 126 · Go · MIT · brew · pushed 2026-07-01 · Win · WSL2? · macOS · Linux</sub>
  <sub>`brew install tuannvm/mcp/mcp-trino`</sub>
- **[FROWNINGdev/django-orm-lens](https://github.com/FROWNINGdev/orm-lens)** — Static analysis of Django ORM schemas without a database: models, relationships, migration dependencies, missing indexes, ER diagrams and signal graphs
  <sub>★ 117 · Python · MIT · uv · pushed 2026-12-07 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`uvx orm-lens migration-risk # Django, Alembic and SQL migrations that lock tables or fail`</sub>
- **[VictoriaMetrics-Community/mcp-victorialogs](https://github.com/VictoriaMetrics/mcp-victorialogs)** — Integration with VictoriaLogs APIs and documentation for working with logs and debugging VictoriaLogs instances
  <sub>★ 115 · Go · Apache-2.0 · go · pushed 2026-12-02 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`go install github.com/VictoriaMetrics/mcp-victorialogs/cmd/mcp-victorialogs@latest`</sub>
- **[ChristianHinge/dicom-mcp](https://github.com/ChristianHinge/dicom-mcp)** — DICOM integration to query, read and move medical images and reports from PACS and other DICOM-compliant systems
  <sub>★ 109 · Python · MIT · npx · pushed 2026-10-29 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @modelcontextprotocol/inspector uv run dicom-mcp /path/to/your_config.yaml --transport stdio`</sub>
- **[freema/mcp-gsheets](https://github.com/freema/mcp-gsheets)** — Google Sheets API integration for reading, writing, formatting and sheet management
  <sub>★ 107 · TypeScript · MIT · clone · pushed 2026-11-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/freema/mcp-gsheets.git`</sub>
- **[hannesrudolph/sqlite-explorer-fastmcp-mcp-server](https://github.com/hannesrudolph/sqlite-explorer-fastmcp-mcp-server)** — Safe, read-only access to explore and query SQLite databases, with query validation
  <sub>★ 106 · Python · clone · pushed 2025-07-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/hannesrudolph/sqlite-explorer-fastmcp-mcp-server.git`</sub>
- **[TheRaLabs/legion-mcp](https://github.com/TheRaLabs/legion-mcp)** — Multi-database access for PostgreSQL, Redshift, CockroachDB, MySQL, RDS MySQL, SQL Server, BigQuery, Oracle and SQLite
  <sub>★ 95 · Python · GPL-3.0 · source · pushed 2025-05-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/TheRaLabs/legion-mcp.git`</sub>
- **[rashidazarang/airtable-mcp](https://github.com/rashidazarang/airtable-mcp)** — Airtable integration: query, create, update and delete records, manage bases, tables and schemas, filter records and migrate data
  <sub>★ 90 · TypeScript · MIT · script · pushed 2026-12-07 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/rashidazarang/airtable-mcp/main/setup.sh | bash`</sub>
- **[agenticfabriq/mnemiq](https://github.com/agenticfabriq/mnemiq)** — Natural-language questions over Postgres, Oracle, Snowflake, Databricks, DuckDB and SQLite; generated SQL is validated deterministically before running
  <sub>★ 82 · Python · Apache-2.0 · source · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/agenticfabriq/mnemiq.git`</sub>
- **[wenb1n-dev/SmartDB_MCP](https://github.com/wenb1n-dev/SmartDB_MCP)** — Connect to multiple databases at once (MySQL, PostgreSQL, SQL Server, MariaDB, Dameng, Oracle) for operations, health analysis and SQL optimization
  <sub>★ 78 · Python · MIT · pip · pushed 2026-10-23 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install SmartDB-MCP`</sub>
- **[yimindev/dati](https://github.com/yimindev/dati)** — Semantic gateway that turns common databases into MCP services, enriched with business metadata and parameterized SQL tools
  <sub>★ 78 · Java · Apache-2.0 · clone · pushed 2026-12-07 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/yimindev/dati.git`</sub>
- **[edwinbernadus/nocodb-mcp-server](https://github.com/edwinbernadus/nocodb-mcp-server)** — NocoDB database integration with read and write capabilities
  <sub>★ 76 · JavaScript · npx · pushed 2026-03-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y nocodb-mcp-server {NOCODB_URL} {NOCODB_BASE_ID} {NOCODB_API_TOKEN}`</sub>
- **[appwrite/mcp](https://github.com/appwrite/mcp)** — Manage Appwrite databases, auth, users, functions, storage, messaging and more
  <sub>★ 73 · Python · MIT · source · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/appwrite/mcp.git`</sub>
- **[Zhwt/go-mcp-mysql](https://github.com/Zhwt/go-mcp-mysql)** — MySQL access with a configurable read-only mode and schema inspection
  <sub>★ 66 · Go · MIT · go · pushed 2026-01-21 · Win · WSL2? · macOS? · Linux</sub>
  <sub>`go install -v github.com/Zhwt/go-mcp-mysql@latest`</sub>
- **[pab1it0/adx-mcp-server](https://github.com/pab1it0/adx-mcp-server)** — Query and analyze Azure Data Explorer databases
  <sub>★ 59 · Python · MIT · source · pushed 2026-03-25 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/pab1it0/adx-mcp-server.git`</sub>
- **[joshuarileydev/supabase-mcp-server](https://github.com/JoshuaRileyDev/supabase-mcp-server)** — Create and manage Supabase projects and organizations
  <sub>★ 52 · JavaScript · source · pushed 2024-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/joshuarileydev/supabase.git`</sub>
- **[idoru/influxdb-mcp-server](https://github.com/idoru/influxdb-mcp-server)** — Run queries against the InfluxDB OSS API v2
  <sub>★ 50 · JavaScript · MIT · npm · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g influxdb-mcp-server`</sub>
- **[InfluxData/influxdb3_mcp_server](https://github.com/influxdata/influxdb3_mcp_server)** — Interact with InfluxDB 3 Core, Enterprise and Cloud Dedicated
  <sub>★ 39 · TypeScript · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y "@influxdata/influxdb3-mcp-server@$version" --method tools/list`</sub>
- **[Couchbase-Ecosystem/mcp-server-couchbase](https://github.com/couchbase/mcp-server-couchbase)** — Unified access to Couchbase Capella and self-managed clusters for document operations, SQL++ queries and natural-language data analysis
  <sub>★ 34 · Python · Apache-2.0 · uv · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx couchbase-mcp-server operational \`</sub>
- **[fireproof-storage/mcp-database-server](https://github.com/fireproof-storage/mcp-database-server)** — Fireproof ledger database with multi-user sync
  <sub>★ 31 · JavaScript · source · pushed 2024-12-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/fireproof-storage/mcp-database-server.git`</sub>
- **[pgtuner_mcp](https://github.com/isdaniel/pgtuner_mcp)** — PostgreSQL performance tuning
  <sub>★ 31 · Python · Apache-2.0 · pip · pushed 2026-06-02 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install pgtuner_mcp`</sub>
- **[schemacrawler/SchemaCrawler-MCP-Server-Usage](https://github.com/schemacrawler/SchemaCrawler-AI-MCP-Server-Usage)** — Connect to any relational database to get valid SQL and ask questions about the schema, such as what a column prefix means
  <sub>★ 30 · Java · EPL-2.0 · source · pushed 2026-12-08 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/schemacrawler/SchemaCrawler-MCP-Server-Usage.git`</sub>
- **[GreptimeTeam/greptimedb-mcp-server](https://github.com/GreptimeTeam/greptimedb-mcp-server)** — Query GreptimeDB
  <sub>★ 29 · Python · MIT · npx · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @modelcontextprotocol/inspector uv --directory . run -m greptimedb_mcp_server.server`</sub>
- **[ydb/ydb-mcp](https://github.com/ydb-platform/ydb-mcp)** — Interact with YDB databases
  <sub>★ 29 · Python · Apache-2.0 · pipx · pushed 2026-09-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install ydb-mcp`</sub>
- **[Aiven-Open/mcp-aiven](https://github.com/Aiven-Open/mcp-aiven)** — Navigate Aiven projects and interact with PostgreSQL, Apache Kafka, ClickHouse and OpenSearch services
  <sub>★ 28 · TypeScript · Apache-2.0 · source · pushed 2026-12-08 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/Aiven-Open/mcp-aiven.git`</sub>
- **[antonorlov/mcp-postgres-server](https://github.com/antonorlov/mcp-postgres-server)** — Access PostgreSQL databases, including those behind an SSH bastion
  <sub>★ 25 · TypeScript · MIT · npx · pushed 2026-09-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx mcp-postgres-server`</sub>
- **[openlink/mcp-server-sqlalchemy](https://github.com/OpenLinkSoftware/mcp-sqlalchemy-server)** — Generic database (DBMS) connectivity via SQLAlchemy using pyodbc
  <sub>★ 25 · Python · MIT · npx · pushed 2025-05-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @modelcontextprotocol/inspector uv --directory /path/to/mcp-sqlalchemy-server run mcp-sqlalchemy-server`</sub>
- **[slotix/dbconvert-streams-public](https://github.com/slotix/dbconvert-streams-public)** — Read-only SQL across PostgreSQL, MySQL, S3-compatible storage and Parquet/CSV/JSON files, with cross-source joins federated by DuckDB
  <sub>★ 24 · Dockerfile · MIT · script · pushed 2026-09-05 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://dbconvert.nyc3.digitaloceanspaces.com/downloads/streams/latest/docker-install.sh | sh`</sub>
- **[c4pt0r/mcp-server-tidb](https://github.com/c4pt0r/mcp-server-tidb)** — TiDB database integration with schema inspection and query capabilities
  <sub>★ 23 · Python · Apache-2.0 · clone · pushed 2025-04-15 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/c4pt0r/mcp-server-tidb`</sub>
- **[xexr/mcp-libsql](https://github.com/Xexr/mcp-libsql)** — Security and management tools for libSQL databases
  <sub>★ 21 · TypeScript · MIT · npm · pushed 2026-10-22 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`pnpm install -g @xexr/mcp-libsql`</sub>
- **[codeurali/mcp-dataverse](https://github.com/codeurali/mcp-dataverse)** — Microsoft Dataverse: entity CRUD, FetchXML and OData queries, metadata inspection, workflow execution, audit logs and Power Platform integration
  <sub>★ 20 · JavaScript · MIT · npx · pushed 2026-11-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx mcp-dataverse install`</sub>
- **[iunera/druid-mcp-server](https://github.com/iunera/druid-mcp-server)** — Manage and analyze Apache Druid clusters with tools, resources and prompts
  <sub>★ 19 · Java · Apache-2.0 · source · pushed 2026-11-19 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/iunera/druid-mcp-server.git`</sub>
- **[niledatabase/nile-mcp-server](https://github.com/niledatabase/nile-mcp-server)** — Manage and query Nile Postgres databases, tenants, users and auth
  <sub>★ 19 · TypeScript · MIT · clone · pushed 2025-03-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/yourusername/nile-mcp-server.git`</sub>
- **[datacharter/datacharter](https://github.com/datacharter/datacharter)** — Local, contract-governed federation across files and databases (Postgres, Snowflake, BigQuery, DuckDB, Excel) with read-only guards and PII masking
  <sub>★ 18 · Python · Apache-2.0 · uv · pushed 2026-11-04 · macOS</sub>
  <sub>`uvx datacharter serve # demo workspace, http://127.0.0.1:8321`</sub>
- **[Dataring-engineering/mcp-server-trino](https://github.com/Dataring-engineering/mcp-server-trino)** — Query and access data in Trino clusters
  <sub>★ 18 · Python · MIT · source · pushed 2025-04-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Dataring-engineering/mcp-server-trino.git`</sub>
- **[devopam/MCPg](https://github.com/devopam/MCPg)** — PostgreSQL catalog introspection, AST-validated query execution, index tuning, natural-language SQL, and pgvector, TimescaleDB and AGE integrations
  <sub>★ 17 · Python · MIT · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uv tool install mcpg`</sub>
- **[openlink/mcp-server-jdbc](https://github.com/OpenLinkSoftware/mcp-jdbc-server)** — Generic database (DBMS) connectivity via JDBC
  <sub>★ 17 · Java · MIT · npx · pushed 2025-07-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @modelcontextprotocol/inspector java -jar /path/to/mcp-jdbc-server/MCPServer-1.0.0-runner.jar`</sub>
- **[davewind/mysql-mcp-server](https://github.com/dave-wind/mysql-mcp-server)** — Read-only MySQL database access
  <sub>★ 16 · JavaScript · MIT · source · pushed 2026-05-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/dave-wind/mysql-mcp-server.git`</sub>
- **[SidneyBissoli/ibge-br-mcp](https://github.com/SidneyBissoli/ibge-br-mcp)** — Brazilian IBGE data: demographics, geography and economics, including localities, SIDRA tables, census data, population projections and geographic meshes
  <sub>★ 15 · TypeScript · MIT · npm · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g ibge-br-mcp`</sub>
- **[wklee610/kafka-mcp](https://github.com/wklee610/kafka-mcp)** — Inspect Apache Kafka topics and consumer groups and safely manage offsets (reset, rewind)
  <sub>★ 14 · Python · Apache-2.0 · docker · pushed 2026-08-23 · WSL2 · Linux · Docker</sub>
  <sub>`docker run -i --rm -e KAFKA_BOOTSTRAP_SERVERS=host.docker.internal:9092 kafka-mcp`</sub>
- **[Arun-kc/schemabrain](https://github.com/Arun-kc/schemabrain)** — Read-only Postgres access with SQL compiled from your own definitions, PII refusal and a tamper-evident audit chain
  <sub>★ 13 · Python · Apache-2.0 · uv · pushed 2026-08-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx schemabrain init`</sub>
- **[henilcalagiya/google-sheets-mcp](https://github.com/henilcalagiya/google-sheets-mcp)** — Google Sheets automation tools
  <sub>★ 13 · Python · source · pushed 2025-09-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/henilcalagiya/google-sheets-mcp.git`</sub>
- **[openlink/mcp-server-odbc](https://github.com/OpenLinkSoftware/mcp-odbc-server)** — Generic database (DBMS) connectivity via ODBC
  <sub>★ 13 · TypeScript · MIT · clone · pushed 2025-07-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/OpenLinkSoftware/mcp-odbc-server.git`</sub>
- **[amineelkouhen/mcp-cockroachdb](https://github.com/amineelkouhen/mcp-cockroachdb)** — Manage, monitor and query data in CockroachDB
  <sub>★ 12 · Python · MIT · uv · pushed 2026-07-16 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx --from git+https://github.com/amineelkouhen/mcp-cockroachdb.git@0.1.0 cockroachdb-mcp-server --url postgresql://localhost:26257/defaultdb`</sub>
- **[corebasehq/coremcp](https://github.com/CoreBaseHQ/coremcp)** — Tunnel-based bridge connecting local and on-premise databases (such as MSSQL) to LLMs, with AST-based query safety and PII masking
  <sub>★ 12 · Go · Apache-2.0 · script · pushed 2026-07-15 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://get.corebasehq.com | sh`</sub>
- **[JaviMaligno/postgres_mcp](https://github.com/JaviMaligno/postgres_mcp)** — PostgreSQL querying, schema exploration and table analysis, read-only by default with SQL injection prevention
  <sub>★ 12 · Python · MIT · npm · pushed 2026-11-14 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g @javiagui/postgresql-mcp`</sub>
- **[jovezhong/mcp-timeplus](https://github.com/timeplus-io/mcp-timeplus)** — Apache Kafka and Timeplus: list topics, poll messages, save Kafka data locally and query streaming data with SQL via Timeplus
  <sub>★ 12 · Python · Apache-2.0 · script · pushed 2025-07-24 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl https://install.timeplus.com/oss | sh`</sub>
- **[hydrolix/mcp-hydrolix](https://github.com/hydrolix/mcp-hydrolix)** — Hydrolix time-series datalake integration with schema exploration and query capabilities
  <sub>★ 11 · Python · Apache-2.0 · pip · pushed 2026-11-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install mcp-hydrolix`</sub>
- **[ferrants/memvid-mcp-server](https://github.com/ferrants/memvid-mcp-server)** — Local server for memvid storage and semantic search
  <sub>★ 10 · Python · source · pushed 2025-06-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ferrants/memvid-mcp-server.git`</sub>
- **[mickelsamuel/migrationpilot](https://github.com/mickelsamuel/migrationpilot)** — Check PostgreSQL migrations against lock-safety rules before an agent applies them, offline and without a database
  <sub>★ 10 · TypeScript · MIT · npm · pushed 2026-11-18 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g migrationpilot # global`</sub>
- **[KarakoramDev/Karakoram](https://github.com/KarakoramDev/Karakoram)** — Self-hosted control plane for PostgreSQL, MySQL, MongoDB, Elasticsearch, RabbitMQ and other databases on Zerops, Dokploy or Nomad. Its /mcp endpoint is read-only by default, with up to 99 tools for clusters, backups, operations and diagnostics; write mode is opt-in and destructive calls wait for human confirmation
  <sub>★ 9 · Go · Apache-2.0 · source · pushed 2026-12-01 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/KarakoramDev/Karakoram.git`</sub>
- **[narekmalk/safedb-mcp](https://github.com/narekmalk/safedb-mcp)** — Safe, read-only database access with SQL guardrails, table allowlists, PII masking and audit logs
  <sub>★ 9 · TypeScript · MIT · npx · pushed 2026-09-23 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @safedb/safedb-mcp init --output safedb.yaml`</sub>
- **[codedb-io/codedb-lens](https://github.com/codedb-io/codedb-lens)** — Read-only health check for SQL Server and PostgreSQL: A–F grade with evidence and next actions, 24-hour recordings, schema tools and guarded single-SELECT queries within per-profile row and time limits. Uses your saved profiles; passwords stay in the OS keychain
  <sub>★ 8 · Go · Apache-2.0 · scoop · pushed 2026-12-01 · Win · WSL2? · Linux · Docker</sub>
  <sub>`scoop bucket add codedb https://github.com/codedb-io/codedb-lens scoop install codedb/codedb-lens`</sub>
- **[mbentham/SqlAugur](https://github.com/mbentham/SqlAugur)** — #️⃣ 🏠 🪟 🐧 - Read-only SQL Server access with AST-based query validation, schema exploration, ER diagrams and DBA toolkits like First Responder Kit and sp_WhoIsActive
  <sub>★ 8 · C# · MIT · clone · pushed 2026-12-01 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone git@github.com:mbentham/SqlAugur.git`</sub>
- **[skysqlinc/skysql-mcp](https://github.com/mariadb-corporation/skysql-mcp)** — Launch and delete serverless MariaDB Cloud databases, execute SQL and use database-level AI agents for text-to-SQL and conversations
  <sub>★ 8 · Python · MIT · clone · pushed 2026-08-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone git@github.com:skysqlinc/skysql-mcp.git`</sub>
- **[yannbrrd/simple_snowflake_mcp](https://github.com/YannBrrd/simple_snowflake_mcp)** — Snowflake access that works behind a corporate proxy, with read and optional write operations
  <sub>★ 8 · Python · MIT · npx · pushed 2026-07-16 · Win? · WSL2 · macOS? · Linux? · Docker</sub>
  <sub>`npx @modelcontextprotocol/inspector uv run simple-snowflake-mcp`</sub>
- **[yincongcyincong/VictoriaMetrics-mcp-server](https://github.com/yincongcyincong/VictoriaMetrics-mcp-server)** — Interact with the VictoriaMetrics database
  <sub>★ 8 · JavaScript · npx · pushed 2026-10-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli install @yincongcyincong/victoriametrics-mcp-server --client claude`</sub>
- **[andyWang1688/sql-query-mcp](https://github.com/andyWang1688/sql-query-mcp)** — Work with PostgreSQL and MySQL within clear boundaries: schema discovery, sampling, read-only queries and query-plan inspection
  <sub>★ 7 · Python · MIT · pipx · pushed 2026-06-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install sql-query-mcp`</sub>
- **[tradercjz/dolphindb-mcp-server](https://github.com/tradercjz/dolphindb-mcp-server)** — DolphinDB database integration with schema inspection and query capabilities
  <sub>★ 7 · Python · uv · pushed 2026-03-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx install dolphindb-mcp-server`</sub>
- **[KashiwaByte/vikingdb-mcp-server](https://github.com/KashiwaByte/vikingdb-mcp-server)** — VikingDB integration: collection and index info, vector storage and search
  <sub>★ 6 · Python · npx · pushed 2025-08-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli install mcp-server-vikingdb --client claude`</sub>
- **[astandrik/local-ydb-toolkit](https://github.com/astandrik/local-ydb-toolkit)** — Operate Docker-based local-ydb deployments locally or over SSH: bootstrap, diagnostics, auth hardening, storage workflows, dump/restore and upgrades
  <sub>★ 5 · TypeScript · MIT · npm · pushed 2026-11-12 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g @astandrik/local-ydb-mcp`</sub>
- **[nlqueries/nlqueries](https://github.com/nlqueries/nlqueries)** — Self-hosted natural-language-to-SQL engine with validation for PostgreSQL, MySQL, Snowflake, BigQuery and DuckDB, plus document QA and semantic caching
  <sub>★ 5 · Python · pip · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install nlqueries-core`</sub>
- **[pilat/mcp-datalink](https://github.com/pilat/mcp-datalink)** — Secure access to PostgreSQL, MySQL and SQLite databases with parameterized queries and schema inspection
  <sub>★ 5 · TypeScript · MIT · npx · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @pilat/mcp-datalink`</sub>
- **[jakubro/dbprint](https://github.com/jakubro/dbprint)** — Committed, offline snapshots of database structure and column statistics: value lists, null rates, joins. No live connection
  <sub>★ 4 · Python · Apache-2.0 · uv · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx dbprint context arboretum.seedbank.germination_trial --purpose query \`</sub>
- **[Janadasroor/pg-mnemosyne-mcp](https://github.com/Janadasroor/pg-mnemosyne-mcp)** — PostgreSQL-backed persistent memory, task tracker and multi-agent coordination hub for AI assistants
  <sub>★ 4 · Python · MIT · pipx · pushed 2026-05-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install pg-mnemosyne-mcp`</sub>
- **[ofershap/mcp-server-sqlite](https://github.com/ofershap/mcp-server-sqlite)** — SQLite operations: query databases, inspect schemas, explain queries and export data
  <sub>★ 4 · TypeScript · MIT · npx · pushed 2026-03-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx mcp-sqlite-server`</sub>
- **[SurajKGoyal/amnesic](https://github.com/SurajKGoyal/amnesic)** — Persistent schema memory for PostgreSQL, MySQL, MSSQL and SQLite: table and column annotations, a foreign-key graph and searchable notes. Read-only
  <sub>★ 4 · Python · MIT · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install amnesic`</sub>
- **[dockndevai/mcp-clickhouse](https://github.com/dockndevai/mcp-clickhouse)** — ClickHouse schema exploration, analytical queries and management, with statements gated by access mode, row caps and auditing
  <sub>★ 3 · TypeScript · MIT · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/dockndevai/mcp-clickhouse.git`</sub>
- **[cvelasquez/mcp-sqlserver](https://github.com/cvelasquez/mcp-sqlserver)** — Manage many SQL Server instances from one config, grouped by client or environment, with execution plans, index audits and stored-procedure analysis
  <sub>★ 3 · JavaScript · MIT · npx · pushed 2026-10-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @cevelas/mcp-sqlserver --init`</sub>
- **[Eszetael/postgres-mcp-hardened](https://github.com/Eszetael/postgres-mcp-hardened)** — Read-only PostgreSQL access: AST-validated queries in read-only transactions, schema inspection, column redaction, EXPLAIN cost guard and audit log
  <sub>★ 3 · Rust · MIT · npx · pushed 2026-12-06 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx postgres-mcp-hardened --validate "/* comment */ DROP TABLE users"`</sub>
- **[Idle-Sync/db-conn-mcp](https://github.com/Idle-Sync/db-conn-mcp)** — Self-hosted PostgreSQL access for agents: read-only enforced natively by the database, writes gated by a dry-run-first preview and user consent, plus schema introspection, value search, cursors, EXPLAIN and schema diffs
  <sub>★ 3 · Python · MIT · uv · pushed 2026-11-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx db-conn-mcp setup`</sub>
- **[izzzzzi/izTolkMcp](https://github.com/izzzzzi/izTolkMcp)** — Compile, syntax-check and generate deployment deeplinks for TON smart contracts with the Tolk compiler
  <sub>★ 3 · TypeScript · MIT · npm · pushed 2026-06-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g iz-tolk-mcp`</sub>
- **[kosminus/querywise-mcp](https://github.com/kosminus/querywise-mcp)** — Query SQLite, PostgreSQL, BigQuery and Databricks in natural language through a business semantic layer: glossary, metrics and a data dictionary
  <sub>★ 3 · Python · MIT · source · pushed 2026-05-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/kosminus/querywise-mcp.git`</sub>
- **[lintbase/lintbase-mcp](https://github.com/lintbase/lintbase)** — Firestore schema context for coding agents: scans live collections and returns real field names, types and presence rates to prevent hallucinated queries
  <sub>★ 3 · TypeScript · MIT · npx · pushed 2026-07-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx lintbase export-context firestore --key ./service-account.json`</sub>
- **[montumodi/mongodb-atlas-mcp-server](https://github.com/montumodi/mongodb-atlas-mcp-server)** — Access the MongoDB Atlas API
  <sub>★ 3 · JavaScript · MIT · clone · pushed 2026-04-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/montumodi/mongodb-atlas-mcp-server.git`</sub>
- **[questdb/mcp-server-questdb](https://github.com/questdb/mcp-server-questdb)** — Drive the QuestDB Web Console: notebook cells, SQL queries and charts on live time-series data
  <sub>★ 3 · TypeScript · Apache-2.0 · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @questdb/mcp-server-questdb setup`</sub>
- **[visorcraft/MongrelDB-Viewer](https://github.com/visorcraft/MongrelDB-Viewer)** — Desktop viewer and MCP server for MongrelDB: expose an open MongrelDB database over MCP with SQL, dense ANN, hybrid and substring search
  <sub>★ 3 · Rust · Apache-2.0 · clone · pushed 2026-11-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/visorcraft/MongrelDB-Viewer.git`</sub>
- **[Michael2150/flamerobin-mcp-server](https://github.com/Michael2150/flamerobin-mcp-server)** — #️⃣ 🏠 🪟 - Access Firebird databases registered in FlameRobin: schema introspection, DDL/DML execution, execution plans and missing index analysis
  <sub>★ 2 · C# · MIT · source · pushed 2026-06-01 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/Michael2150/flamerobin-mcp-server.git`</sub>
- **[infino-ai/infino-mcp](https://github.com/infino-ai/infino-mcp)** — Retrieval over your own data with Infino (BM25 full-text, vector, hybrid and SQL), an embedded engine on Apache Parquet over object storage
  <sub>★ 2 · TypeScript · Apache-2.0 · npx · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @infino-ai/mcp-server index . # first run builds, later runs sync`</sub>
- **[igorolv/jdbc-mcp-server](https://github.com/igorolv/jdbc-mcp-server)** — Read-only access to PostgreSQL, Oracle and SQL Server via JDBC: schema discovery, query validation, execution plans, benchmarking and index analysis
  <sub>★ 2 · Java · Apache-2.0 · source · pushed 2026-12-05 · Win? · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/igorolv/jdbc-mcp-server.git`</sub>
- **[laaielichter/Gulliver](https://github.com/laaielichter/Gulliver)** — Dress rehearsal for agent-written SQL on DuckDB, Postgres, BigQuery and Snowflake: cost preflight, scale lint with same-rows autofix, rehearsal on 1%/3%/10% samples to predict the full run, and budget-gated execution with human approval and receipts. uvx gulliver-mcp
  <sub>★ 2 · Python · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y gulliver-mcp --dsn path/to/warehouse.duckdb`</sub>
- **[ugurcl/dbridge-mcp](https://github.com/ugurcl/dbridge-mcp)** — Query SQLite, PostgreSQL and MySQL in plain language, read-only, with column hiding and masking, row caps, timeouts, cost-based rejection and rate limiting
  <sub>★ 2 · TypeScript · npm · pushed 2026-07-05 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g dbridge-mcp`</sub>
- **[GetMystAdmin/urdb-mcp](https://github.com/GetMystAdmin/urdb-mcp)** — Search URDB's product integrity database for integrity scores, enshittification events and change tracking across consumer products
  <sub>★ 2 · JavaScript · MIT · source · pushed 2026-08-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/GetMystAdmin/urdb-mcp.git`</sub>
- **[gulmezeren2-byte/erp-report-engine](https://github.com/gulmezeren2-byte/erp-report-engine)** — Read-only access to ERP SQL databases (Logo Tiger, Netsis, Mikro) through canonical entities like orders, with a guard that blocks side-effecting statements
  <sub>★ 2 · Python · MIT · pipx · pushed 2026-11-19 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pipx install erp-report-engine # or: uv tool install erp-report-engine`</sub>
- **[dockndevai/mcp-percona-pg](https://github.com/dockndevai/mcp-percona-pg)** — Manage Percona Operator for PostgreSQL clusters: PgBouncer pooling, tuning, backups and PITR, DR and major upgrades, with gated destructive actions
  <sub>★ 1 · TypeScript · MIT · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/dockndevai/mcp-percona-pg.git`</sub>
- **[denizgursoy/kafka-mcp](https://github.com/denizgursoy/kafka-mcp)** — Debug Apache Kafka: find messages by key or field, measure consumer lag and when it clears, unblock stuck consumers and compare clusters. Read-only endpoints and a preview before every write
  <sub>★ 1 · Go · MIT · docker · pushed 2026-11-08 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`docker run -e KAFKA_MCP_HTTP_AUTH_TOKEN="$TOKEN" \`</sub>
- **[gigamori/mcp-run-sql-connectorx](https://github.com/gigamori/mcp-run-sql-connectorx)** — Execute SQL via ConnectorX and stream results to CSV or Parquet files, supporting PostgreSQL, MariaDB, BigQuery, Redshift, SQL Server and more
  <sub>★ 1 · Python · MIT · uv · pushed 2025-09-03 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx run-sql-connectorx \`</sub>
- **[gxc/gaussdb-ro-mcp](https://github.com/gxc/gaussdb-ro-mcp)** — Read-only MCP server for Huawei GaussDB (centralized &amp; distributed) built for coding agents: three-layer write protection (hardened static SQL validation, server-enforced read-only transactions, least-privilege account guidance), multi-instance config, schema/table exploration and single-SELECT execution. Designed for production and intranet non-SSL environments
  <sub>★ 1 · Go · Apache-2.0 · brew · pushed 2026-10-27 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`brew install gxc/tap/gaussdb-ro-mcp`</sub>
- **[ishay60/mcpolyglot](https://github.com/ishay60/mcpolyglot)** — One server for Postgres, MySQL, SQLite, MongoDB and OpenAPI REST APIs. Every query is checked against a per-table policy, connections are read-only at the database level, results are redacted, and every call is audited per agent
  <sub>★ 1 · TypeScript · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @mcpolyglot/cli init ./app.db # writes mcpolyglot.config.ts with a read-only policy`</sub>
- **[lagaam-ai/lagaam](https://github.com/lagaam-ai/lagaam)** — Read-only Trino and Apache Pinot access for agents: every query is priced from the engine's own plan before it runs and refused if it's over budget
  <sub>★ 1 · Python · Apache-2.0 · clone · pushed 2026-11-06 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/lagaam-ai/lagaam`</sub>
- **[mcpsmiths/cost-guard-mcp](https://github.com/mcpsmiths/cost-guard-mcp)** — Pre-flight query cost &amp; result-size guardrails for BigQuery, Snowflake and Databricks — every estimate discloses a machine-readable accuracy tier (PRECISE/UPPER_BOUND/HEURISTIC), and run_query_bounded refuses to run a query that would exceed your cost/byte/row cap before it ever executes
  <sub>★ 1 · Python · MIT · uv · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx cost-guard-mcp`</sub>
- **[mahAnuj/mcp-multi-db](https://github.com/mahAnuj/mcp-multi-db)** — Unified read-only tools for PostgreSQL, MySQL and SQLite: list databases and tables, describe tables and run queries, enforced at SQL and database level
  <sub>★ 1 · TypeScript · ISC · npm · pushed 2026-11-11 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g mcp-multi-db`</sub>
- **[s2-streamstore/mcp](https://github.com/s2-streamstore/mcp)** — Interact with the S2 serverless stream platform
  <sub>★ 1 · Python · source · pushed 2026-07-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/s2-streamstore/mcp.git`</sub>
- **[seob717/redash-mcp](https://github.com/seob717/redash-mcp)** — Redash integration: natural-language SQL with safety guards and PII detection, table selection, saved queries, dashboards, widgets and alerts
  <sub>★ 1 · TypeScript · MIT · npx · pushed 2026-10-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx redash-mcp setup`</sub>
- **[srmadscience/mcpdbwizard-open](https://github.com/srmadscience/mcpdbwizard-open)** — Generate a Java MCP server exposing only selected Oracle PL/SQL packages, tables, sequences and SQL statements as typed tools, with no generic SQL tool
  <sub>★ 1 · Java · Apache-2.0 · source · pushed 2026-11-15</sub>
  <sub>`git clone https://github.com/srmadscience/mcpdbwizard-open.git`</sub>
- **[ThinAirTelematics/thinair-data](https://github.com/ThinAirTelematics/thinair-data)** — Dialect-aware tools for PostgreSQL, MySQL and SQL Server: queries, schema introspection, optimization, migrations and PII scanning
  <sub>★ 1 · JavaScript · MIT · npx · pushed 2026-11-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @thinairtelematics/data`</sub>
- **[croc100/Litescope](https://github.com/croc100/Litescope)** — Operations toolchain for SQLite, Cloudflare D1 and Turso: inspect, diff, migrate, monitor, back up and repair databases. Read-only by default
  <sub>★ 1 · Go · AGPL-3.0 · npm · pushed 2026-09-26 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g litescope`</sub>
- **[AIops-tools/MySQL-AIops](https://github.com/AIops-tools/MySQL-AIops)** — Governed MySQL + MariaDB DBA operations — slow-query, lock-wait/deadlock, replication, and fragmentation RCA, plus guardrailed writes (35 tools) with unbypassable audit logging (MCP + CLI), budget/runaway guards, dry-run, and undo/rollback
  <sub>Python · MIT · uv · pushed 2026-10-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install mysql-aiops # or: pipx install mysql-aiops`</sub>
- **[AIops-tools/Queue-AIops](https://github.com/AIops-tools/Queue-AIops)** — Governed Redis + RabbitMQ operations — memory-pressure, latency, backlog, and churn RCA, plus guardrailed queue and key operations (28 tools) with unbypassable audit logging (MCP + CLI), budget/runaway guards, and undo/rollback
  <sub>Python · MIT · uv · pushed 2026-10-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install queue-aiops`</sub>
- **[AIops-tools/Postgres-AIops](https://github.com/AIops-tools/Postgres-AIops)** — Governed PostgreSQL DBA operations: slow-query, bloat and lock analysis, index management, vacuum and replication lag, with audit logs and rollback
  <sub>Python · MIT · uv · pushed 2026-10-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install postgres-aiops # or: pipx install postgres-aiops`</sub>
- **[Aderali06/sqlite-mcp-server](https://github.com/Aderali06/sqlite-mcp-server)** — Safe, read-only SQLite MCP server with auto schema discovery, row limits, and structured AI error handling
  <sub>Python · MIT · uv · pushed 2026-10-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx sqlite-mcp-server --db-path "/path/to/database.db"`</sub>
- **[elekto-com-br/elekto-mcp-sql](https://github.com/elekto-com-br/elekto-mcp-sql)** — #️⃣ 🏠 🍎 🪟 🐧 - Read-only SQL Server introspection for .NET projects: schema, DDL, dependency graphs, index health and data profiling, reading connection strings from appsettings.json or web.config, and reporting which GRANTs the login lacks
  <sub>C# · GPL-3.0 · source · pushed 2026-12-02 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/elekto-com-br/elekto-mcp-sql.git`</sub>
- **[memgraph/mcp-memgraph](https://github.com/memgraph/ai-toolkit/tree/main/integrations/mcp-memgraph)** — Run queries against Memgraph and access its schema
  <sub>Python · Apache-2.0 · in-repo · pushed 2026-12-08</sub>
  <sub>`git clone https://github.com/memgraph/ai-toolkit.git && cd ai-toolkit/integrations/mcp-memgraph`</sub>
- **[nhost/nhost](https://github.com/nhost/nhost/tree/main/cli)** — Official Nhost MCP server, bundled with the Nhost CLI. Lets AI coding assistants read your GraphQL schema, run the queries and mutations you allow, manage permissions and migrations, update Nhost Cloud project config, and search the docs
  <sub>TypeScript · MIT · in-repo · pushed 2026-12-08</sub>
  <sub>`git clone https://github.com/nhost/nhost.git && cd nhost/cli`</sub>
- **[planetscale/mcp](https://github.com/planetscale/cli?tab=readme-ov-file#mcp-server-integration)** — Built into the PlanetScale CLI: direct access to your PlanetScale databases
  <sub>Go · Apache-2.0 · in-repo · pushed 2026-12-08</sub>
  <sub>`git clone https://github.com/planetscale/cli.git && cd cli/?tab=readme-ov-file#mcp-server-integration`</sub>
- **[quarkiverse/mcp-server-jdbc](https://github.com/quarkiverse/quarkus-mcp-servers/tree/main/jdbc)** — Connect to any JDBC-compatible database to query, insert, update, delete and more
  <sub>Java · Apache-2.0 · in-repo · pushed 2026-11-06</sub>
  <sub>`git clone https://github.com/quarkiverse/quarkus-mcp-servers.git && cd quarkus-mcp-servers/jdbc`</sub>
- **[scoretracker4321/json-mcp-lite](https://github.com/scoretracker4321/json-mcp-lite)** — Serve any JSON file (catalogue, FAQ, price list) as read-only list, keyword search and get-by-id tools over stdio, configured with CLI flags
  <sub>JavaScript · MIT · clone · pushed 2026-10-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/scoretracker4321/json-mcp-lite`</sub>
- **[Yusufihsangorgel/queue-inspector-mcp](https://github.com/Yusufihsangorgel/queue-inspector-mcp)** — Inspect and operate Redis-backed Asynq and BullMQ job queues: per-state counts, decoded job payloads and errors, retry and delete, with a read-only mode
  <sub>TypeScript · MIT · npm · pushed 2026-07-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g queue-inspector-mcp`</sub>
- **[Rheopyrin/db-access-mcp](https://github.com/Rheopyrin/db-access-mcp)** — Query PostgreSQL, MySQL, Redshift and SQL Server over SSH or AWS SSM tunnels, with read-only enforcement, confined exports and pluggable secret providers
  <sub>TypeScript · MIT · npx · pushed 2026-11-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @modelcontextprotocol/inspector npx -y @rheopyrin/db-access-mcp`</sub>
- **[Rufflet/mysql-legacy-mcp](https://github.com/Rufflet/mysql-legacy-mcp)** — Access legacy MySQL 5.0 to 5.6 databases: schema inspection and SELECT by default, with opt-in INSERT, UPDATE, DELETE and DDL
  <sub>JavaScript · MIT · npx · pushed 2026-09-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y mysql-legacy-mcp`</sub>
- **[seedfast-ai/seedfast-mcp](https://github.com/seedfast-ai/seedfast-mcp)** — Fill a PostgreSQL database with synthetic test data generated from its live schema: plan, run and track seeds without production data
  <sub>JavaScript · MIT · npm · pushed 2026-09-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g seedfast # any platform with Node.js`</sub>
- **[sqemo/sqemo-mcp](https://github.com/sqemo/sqemo-mcp)** — Design ERDs following naming standards: edit entities and relationships, import/export SQL and DBML, and diff the model against a live database
  <sub>Dockerfile · MIT · npx · pushed 2026-08-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx sqemo-mcp login # pick Google, GitHub, or email + password`</sub>
- **[stand-out-of-my-sun/diogenes-database-intelligence-mcp](https://github.com/stand-out-of-my-sun/diogenes-database-intelligence-mcp)** — Deterministic database intelligence, AST SQL injection defense, breaking migration differ, and ORM model compiler
  <sub>JavaScript · MIT · script · pushed 2026-12-08 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -sSL "https://diogenesgateway.com/install.sh" | bash`</sub>
- **[wenerme/wener-mssql-mcp](https://github.com/wenerme/wode/tree/develop/packages/wener-mssql-mcp)** — MSSQL database integration with schema inspection and query capabilities
  <sub>TypeScript · MIT · in-repo · pushed 2026-11-18</sub>
  <sub>`git clone https://github.com/wenerme/wode.git && cd wode/packages/wener-mssql-mcp`</sub>
- **[rafim-dev/schema-bridge-mcp](https://github.com/rafim-dev/schema-bridge-mcp)** — Compile SQL and Prisma schemas to Zod, TypeScript and Pydantic, and generate realistic synthetic mock API data
  <sub>TypeScript · MIT · clone · pushed 2026-09-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/rafim-dev/schema-bridge-mcp.git`</sub>

## Search &amp; Data Extraction

- **[KnockOutEZ/wigolo](https://github.com/KnockOutEZ/wigolo)** — Local web search, fetching, crawling, extraction and research, with multi-engine search, local ML reranking, a SQLite cache and JavaScript rendering
  <sub>★ 5.6k · TypeScript · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx wigolo init # set up the local engine — any system`</sub>
- **[exa-labs/exa-mcp-server](https://github.com/exa-labs/exa-mcp-server)** — Real-time web search using the Exa AI Search API
  <sub>★ 5.3k · TypeScript · MIT · source · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/exa-labs/exa-mcp-server.git`</sub>
- **[blazickjp/arxiv-mcp-server](https://github.com/blazickjp/arxiv-mcp-server)** — Search arXiv papers, read original LaTeX sections, get BibTeX from arXiv metadata and set topic watches, with papers stored locally
  <sub>★ 3.3k · Python · Apache-2.0 · npx · pushed 2026-11-14 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`npx arxiv-mcp-server`</sub>
- **[luminati-io/brightdata-mcp](https://github.com/brightdata/brightdata-mcp)** — Discover, extract and interact with the web via Bright Data, one interface for automated access to the public internet
  <sub>★ 2.8k · JavaScript · MIT · npx · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @brightdata/mcp`</sub>
- **[Aas-ee/open-webSearch](https://github.com/Aas-ee/open-webSearch)** — Multi-engine web search across Bing, Baidu, DuckDuckGo, Brave, Exa and CSDN
  <sub>★ 1.9k · TypeScript · Apache-2.0 · npm · pushed 2026-11-14 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npm install -g open-websearch`</sub>
- **[brave/brave-search-mcp-server](https://github.com/brave/brave-search-mcp-server)** — Web search using Brave's Search API
  <sub>★ 1.6k · TypeScript · MIT · clone · pushed 2026-12-06 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/brave/brave-search-mcp-server.git`</sub>
- **[nickclyde/duckduckgo-mcp-server](https://github.com/nickclyde/duckduckgo-mcp-server)** — Web search using DuckDuckGo, with content fetching and parsing
  <sub>★ 1.6k · Python · MIT · uv · pushed 2026-09-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx duckduckgo-mcp-server`</sub>
- **[Ihor-Sokoliuk/MCP-SearXNG](https://github.com/ihor-sokoliuk/mcp-searxng)** — /☁️ - Web search via SearXNG
  <sub>★ 1.4k · TypeScript · MIT · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g mcp-searxng`</sub>
- **[us/crw](https://github.com/fastcrw/crw)** — Self-hostable web crawler and search API (fastCRW): scraping, crawling, site mapping and SearXNG-backed search
  <sub>★ 1.4k · Rust · AGPL-3.0 · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y crw-mcp@latest install`</sub>
- **[jae-jae/fetcher-mcp](https://github.com/jae-jae/fetcher-mcp)** — Fetch web page content using a Playwright headless browser, supporting JavaScript rendering, content extraction and Markdown or HTML output
  <sub>★ 1.1k · TypeScript · MIT · npx · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y fetcher-mcp`</sub>
- **[kagisearch/kagimcp](https://github.com/kagisearch/kagimcp)** — Search the web with Kagi Search
  <sub>★ 582 · Python · MIT · npx · pushed 2026-11-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @smithery/cli install kagimcp --client claude`</sub>
- **[YOLOW92/pagesift](https://github.com/YOLOW92/pagesift)** — Self-hosted Rust MCP server for crawling websites and extracting clean Markdown from web pages, PDFs, and Office documents, with adaptive rendering and query-focused crawling
  <sub>★ 321 · Rust · Apache-2.0 · cargo · pushed 2026-12-06 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`cargo install pagesift --locked`</sub>
- **[jae-jae/g-search-mcp](https://github.com/jae-jae/g-search-mcp)** — Google search with parallel queries for multiple keywords
  <sub>★ 273 · TypeScript · MIT · npx · pushed 2025-06-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y g-search-mcp`</sub>
- **[MarcellM01/TinySearch](https://github.com/TinySuiteHQ/TinySearch)** — Self-hosted web research: SearXNG search with DuckDuckGo fallback, crawling, dense and BM25 reranking and deduplication into a cited, source-grounded prompt
  <sub>★ 246 · Python · MIT · uv · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx --from "tinysuite-search[server]" tinysearch setup`</sub>
- **[hellokaton/unsplash-mcp-server](https://github.com/hellokaton/unsplash-mcp-server)** — Unsplash image search
  <sub>★ 240 · Python · MIT · npx · pushed 2026-10-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli@latest install @hellokaton/unsplash-mcp-server --client cursor --key 7558c683-****-****`</sub>
- **[deadletterq/mcp-opennutrition](https://github.com/deadletterq/mcp-opennutrition)** — Local search of foods, nutrition facts and barcodes in the OpenNutrition database
  <sub>★ 217 · TypeScript · MIT · docker · pushed 2026-11-02 · WSL2 · Linux · Docker</sub>
  <sub>`docker run --rm -p 9113:3000 deadletterq/mcp-opennutrition`</sub>
- **[reading-plus-ai/mcp-server-deep-research](https://github.com/reading-plus-ai/mcp-server-deep-research)** — Autonomous deep research with structured query elaboration and concise reporting
  <sub>★ 213 · Python · MIT · source · pushed 2025-03-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/reading-plus-ai/mcp-server-deep-research.git`</sub>
- **[andybrandt/mcp-simple-arxiv](https://github.com/andybrandt/mcp-simple-arxiv)** — Search and read papers from arXiv
  <sub>★ 203 · Python · MIT · npx · pushed 2026-11-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli install mcp-simple-arxiv --client claude`</sub>
- **[DasDigitaleMomentum/searxNcrawl](https://github.com/DasDigitaleMomentum/searxNcrawl)** — Web search via your own SearXNG instance and/or You.com, plus page and site crawling to deduplicated Markdown with Crawl4AI and Playwright, including pages behind a login
  <sub>★ 196 · Python · MIT · uv · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx searxncrawl setup`</sub>
- **[serpapi/serpapi-mcp](https://github.com/serpapi/serpapi-mcp)** — Search results from Google, Bing, Yahoo, DuckDuckGo, YouTube, eBay and more via SerpApi, plus real-time weather and stock market data
  <sub>★ 193 · Python · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx add-mcp https://mcp.serpapi.com/mcp --header 'Authorization: Bearer ${SERPAPI_API_KEY}' --name SerpApi`</sub>
- **[lfnovo/content-core](https://github.com/lfnovo/content-core)** — Extract content from web pages, PDFs, Word documents, YouTube transcripts, audio and video with automatic engine selection and structured JSON output
  <sub>★ 190 · Python · MIT · uv · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx content-core extract "https://example.com"`</sub>
- **[tinyfish-io/agentql-mcp](https://github.com/tinyfish-io/agentql-mcp)** — Data extraction with AgentQL
  <sub>★ 185 · TypeScript · MIT · npm · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g agentql-mcp`</sub>
- **[fatwang2/search1api-mcp](https://github.com/superagents-lab/search1api-mcp)** — Web search via Search1API
  <sub>★ 178 · TypeScript · npm · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g search1api-cli`</sub>
- **[andybrandt/mcp-simple-pubmed](https://github.com/andybrandt/mcp-simple-pubmed)** — Search and read medical and life sciences papers from PubMed
  <sub>★ 173 · Python · MIT · npx · pushed 2026-11-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli install mcp-simple-pubmed --client claude`</sub>
- **[scrapeless-ai/scrapeless-mcp-server](https://github.com/scrapeless-ai/scrapeless-mcp-server)** — Web search via the Scrapeless Google SERP API
  <sub>★ 170 · TypeScript · MIT · source · pushed 2026-09-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/scrapeless-ai/scrapeless-mcp-server.git`</sub>
- **[konippi/servo-fetch](https://github.com/konippi/servo-fetch)** — Chromium-free web content extraction in a single binary: fetch, render, crawl and screenshot pages with the Servo browser engine
  <sub>★ 168 · Rust · Apache-2.0 · npx · pushed 2026-12-05 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx servo-fetch "https://example.com"`</sub>
- **[just-every/mcp-read-website-fast](https://github.com/just-every/mcp-read-website-fast)** — Convert websites to clean Markdown with links preserved, using Mozilla Readability, caching, robots.txt-aware crawling and concurrent fetching
  <sub>★ 164 · TypeScript · MIT · source · pushed 2026-09-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/just-every/mcp-read-website-fast.git`</sub>
- **[nkapila6/mcp-local-rag](https://github.com/nkapila6/mcpsurfr)** — Primitive RAG-like web search that runs locally, without external APIs
  <sub>★ 152 · Python · MIT · source · pushed 2026-12-07 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/nkapila6/mcp-local-rag.git`</sub>
- **[takashiishida/arxiv-latex-mcp](https://github.com/takashiishida/arxiv-latex-mcp)** — Get the LaTeX source of arXiv papers to handle mathematical content and equations
  <sub>★ 152 · Python · MIT · pip · pushed 2026-11-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install arxiv-latex-mcp`</sub>
- **[chanmeng/google-news-mcp-server](https://github.com/ChanMeng666/server-google-news)** — Google News via SerpAPI: search headlines, stories and related topics, with automatic topic categorization and multi-language support
  <sub>★ 133 · TypeScript · MIT · clone · pushed 2026-11-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ChanMeng666/server-google-news`</sub>
- **[mikechao/brave-search-mcp](https://github.com/mikechao/brave-search-mcp)** — Web, image, news, video and local point-of-interest search using Brave's Search API
  <sub>★ 133 · TypeScript · GPL-3.0 · docker · pushed 2026-12-04 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`docker run --rm -p 3001:3001 -e BRAVE_API_KEY="YOUR_API_KEY_HERE" brave-search-mcp:latest --http`</sub>
- **[SecretiveShell/MCP-searxng](https://github.com/SecretiveShell/MCP-searxng)** — Connect to SearXNG instances
  <sub>★ 131 · Python · MIT · uv · pushed 2026-05-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx mcp-searxng`</sub>
- **[vectorize-io/vectorize-mcp-server](https://github.com/vectorize-io/vectorize-mcp-server/)** — Retrieval, private deep research, file-to-Markdown extraction and text chunking via Vectorize
  <sub>★ 116 · TypeScript · MIT · npx · pushed 2026-11-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @vectorize-io/vectorize-mcp-server@latest`</sub>
- **[lennney/agent-search-mcp](https://github.com/lennney/agent-search-mcp)** — Search across DuckDuckGo, Sogou, Bing, Baidu, Wikipedia, Startpage, Yandex and Mojeek with waterfall search, multi-source verification and news search
  <sub>★ 114 · TypeScript · Apache-2.0 · npm · pushed 2026-11-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g agent-search-mcp`</sub>
- **[just-every/mcp-screenshot-website-fast](https://github.com/just-every/mcp-screenshot-website-fast)** — Capture website screenshots, tiling full pages into 1072x1072 chunks for Claude Vision, with configurable viewports and wait strategies for dynamic content
  <sub>★ 112 · TypeScript · MIT · source · pushed 2026-09-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/just-every/mcp-screenshot-website-fast.git`</sub>
- **[Sriram-PR/doc-scraper](https://github.com/Sriram-PR/doc-scraper)** — Crawl documentation sites into local Markdown or JSONL corpora and serve them with offline BM25 search, page reads, freshness checks and crawl diffs
  <sub>★ 112 · Go · Apache-2.0 · go · pushed 2026-12-04 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`go install github.com/Sriram-PR/doc-scraper/v2/cmd/doc-scraper@latest`</sub>
- **[zoharbabin/web-researcher-mcp](https://github.com/zoharbabin/web-researcher-mcp)** — Web search via Google, Brave, Serper, SearXNG and SearchAPI.io, multi-tier content extraction, academic and patent search, and multi-source research
  <sub>★ 104 · Go · MIT · winget · pushed 2026-12-07 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`winget install zoharbabin.web-researcher-mcp`</sub>
- **[OctagonAI/octagon-deep-research-mcp](https://github.com/OctagonAI/octagon-deep-research-mcp)** — Deep research agent from Octagon
  <sub>★ 94 · JavaScript · MIT · npm · pushed 2026-02-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g octagon-deep-research-mcp`</sub>
- **[ConechoAI/openai-websearch-mcp](https://github.com/ConechoAI/openai-websearch-mcp/)** — Expose OpenAI's built-in web search tool
  <sub>★ 93 · Python · MIT · npx · pushed 2025-09-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @modelcontextprotocol/inspector uvx openai-websearch-mcp`</sub>
- **[isnow890/naver-search-mcp](https://github.com/isnow890/naver-search-mcp)** — Naver Search API integration: blog, news and shopping search plus DataLab analytics
  <sub>★ 91 · TypeScript · MIT · source · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/isnow890/naver-search-mcp.git`</sub>
- **[goesByhc/cn-scraper-mcp](https://github.com/goesByhc/cn-scraper-mcp)** — Search and extract data from Chinese platforms including Taobao, JD, Xiaohongshu, Zhihu, Weibo, Bilibili, Douban and Dianping, with local cookie storage
  <sub>★ 90 · Python · MIT · pip · pushed 2026-07-29 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install cn-scraper-mcp`</sub>
- **[NameetP/pdfmux](https://github.com/NameetP/pdfmux)** — PDF extraction router that classifies each page and routes it to PyMuPDF, Docling, OCR or an LLM fallback, re-extracting pages with low confidence scores
  <sub>★ 89 · Python · MIT · pip · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install pdfmux`</sub>
- **[ricocf/mcp-wolframalpha](https://github.com/akalaric/mcp-wolframalpha)** — Access computational knowledge and data via the Wolfram Alpha API
  <sub>★ 88 · Python · MIT · docker · pushed 2026-01-12 · WSL2 · Linux · Docker</sub>
  <sub>`docker run wolframalphaui`</sub>
- **[zhsama/duckduckgo-mcp-server](https://github.com/zhsama/duckduckgo-mpc-server/)** — Web search via DuckDuckGo
  <sub>★ 87 · TypeScript · MIT · source · pushed 2025-04-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/zhsama/duckduckgo-mpc-server/.git`</sub>
- **[zoomeye-ai/mcp_zoomeye](https://github.com/zoomeye-ai/mcp_zoomeye)** — Query network asset information from ZoomEye
  <sub>★ 87 · Python · npx · pushed 2026-09-09 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @modelcontextprotocol/inspector uvx mcp-server-zoomeye`</sub>
- **[leehanchung/bing-search-mcp](https://github.com/leehanchung/bing-search-mcp)** — Web search using the Microsoft Bing Search API
  <sub>★ 82 · Python · MIT · uv · pushed 2025-04-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx bing-search-mcp`</sub>
- **[reflex-search/reflex](https://github.com/reflex-search/reflex)** — Local, offline full-text code search for coding agents using a trigram index over large codebases
  <sub>★ 82 · Rust · MIT · npm · pushed 2026-12-08 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g reflex-search`</sub>
- **[erithwik/mcp-hn](https://github.com/erithwik/mcp-hn)** — Search Hacker News, get top stories and more
  <sub>★ 76 · Python · MIT · npx · pushed 2025-07-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli install mcp-hn --client claude`</sub>
- **[tobocop2/lilbee](https://github.com/tobocop2/lilbee)** — Index files, code and crawled websites and answer with source citations, using its own local models or an existing Ollama or LM Studio setup
  <sub>★ 74 · Python · MIT · psh · pushed 2026-12-08 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`irm https://lilbee.sh/install.ps1 | iex # Windows`</sub>
- **[Linked-API/linkedapi-mcp](https://github.com/Linked-API/linkedapi-mcp)** — Control LinkedIn accounts and retrieve real-time LinkedIn data
  <sub>★ 72 · TypeScript · MIT · source · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Linked-API/linkedapi-mcp.git`</sub>
- **[0xdaef0f/job-searchoor](https://github.com/0xDAEF0F/job-searchoor)** — Search job listings with filters for date, keywords, remote work options and more
  <sub>★ 65 · JavaScript · MIT · source · pushed 2025-04-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/0xDAEF0F/job-searchoor.git`</sub>
- **[imprvhub/mcp-domain-availability](https://github.com/imprvhub/mcp-domain-availability)** — Check domain availability across many TLDs with DNS and WHOIS verification, bulk checking and name suggestions
  <sub>★ 62 · Python · MPL-2.0 · npx · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @smithery/cli@latest mcp add imprvhub/mcp-domain-availability --client claude`</sub>
- **[XZXZZX-Ai/bilibili-mcp](https://github.com/XZXZZX-Ai/bilibili-mcp)** — Local-first Bilibili MCP server for video metadata, subtitles and structured transcripts, chapters, popular comments, and optional local ASR fallback. Published on npm as @xzxzzx/bilibili-mcp with bilingual documentation
  <sub>★ 57 · TypeScript · Apache-2.0 · npx · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @xzxzzx/bilibili-mcp@latest setup`</sub>
- **[ananddtyagi/webpage-screenshot-mcp](https://github.com/ananddtyagi/webpage-screenshot-mcp)** — Take screenshots of webpages to use as feedback during UI development
  <sub>★ 56 · JavaScript · MIT · clone · pushed 2025-06-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ananddtyagi/webpage-screenshot-mcp.git`</sub>
- **[sifter-ai/sifter](https://github.com/sifter-ai/sifter)** — Extract typed, schema-defined records from any document and query them in natural language like a database
  <sub>★ 54 · Python · MIT · pip · pushed 2026-09-17 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install sifter-ai`</sub>
- **[Tomatio13/mcp-server-tavily](https://github.com/Tomatio13/mcp-server-tavily)** — Search via the Tavily AI search API
  <sub>★ 50 · Python · MIT · npx · pushed 2025-08-19 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @smithery/cli install tavily-search --client claude`</sub>
- **[pragmar/mcp-server-webcrawl](https://github.com/pragmar/mcp-server-webcrawl)** — Search and retrieve web crawler data from WARC, wget, Katana, SiteOne and InterroBot crawls
  <sub>★ 47 · Python · pip · pushed 2026-09-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install mcp-server-webcrawl`</sub>
- **[DappierAI/dappier-mcp](https://github.com/DappierAI/dappier-mcp)** — Real-time web search and premium data from media brands via Dappier: news, financial markets, sports, entertainment, weather and more
  <sub>★ 45 · Python · MIT · npx · pushed 2026-10-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli install @DappierAI/dappier-mcp --client claude`</sub>
- **[ac3xx/mcp-servers-kagi](https://github.com/ac3xx/mcp-servers-kagi)** — Kagi search API integration
  <sub>★ 44 · TypeScript · MIT · source · pushed 2024-12-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ac3xx/mcp-servers-kagi.git`</sub>
- **[webscraping-ai/webscraping-ai-mcp-server](https://github.com/webscraping-ai/webscraping-ai-mcp-server)** — Web data extraction and scraping via WebScraping.ai
  <sub>★ 44 · JavaScript · clone · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/webscraping-ai/webscraping-ai-mcp-server.git`</sub>
- **[czottmann/kagi-ken-mcp](https://github.com/czottmann/kagi-ken-mcp)** — Kagi search and summarization without API access, authenticated with a Kagi session token
  <sub>★ 42 · JavaScript · MIT · npx · pushed 2026-02-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y github:czottmann/kagi-ken-mcp`</sub>
- **[cevatkerim/unsplash-mcp](https://github.com/cevatkerim/unsplash-mcp)** — Unsplash photo search, random photos and download tracking, with ready-to-use attribution text and HTML for each photo
  <sub>★ 40 · Python · MIT · clone · pushed 2026-01-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/cevatkerim/unsplash-mcp.git`</sub>
- **[parallel-web/search-mcp](https://github.com/parallel-web/search-mcp)** — Web search for AI via Parallel
  <sub>★ 39 · MIT · source · pushed 2026-11-17</sub>
  <sub>`git clone https://github.com/parallel-web/search-mcp.git`</sub>
- **[yamanoku/baseline-mcp-server](https://github.com/yamanoku/baseline-mcp-server)** — Search Baseline status using the Web Platform API
  <sub>★ 37 · TypeScript · MIT · source · pushed 2026-10-26 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/yamanoku/baseline-mcp-server.git`</sub>
- **[pranciskus/newsmcp](https://github.com/pranciskus/newsmcp)** — Real-time world news: events clustered from many sources, classified by topic and geography and ranked by importance
  <sub>★ 34 · TypeScript · MIT · npx · pushed 2026-03-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli install @newsmcp/server --client claude`</sub>
- **[format37/youtube_mcp](https://github.com/format37/youtube_mcp)** — Transcribe YouTube videos to text using yt-dlp for audio and OpenAI Whisper for transcription, with chunked output for long videos
  <sub>★ 32 · Python · clone · pushed 2025-07-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/format37/youtube_mcp.git`</sub>
- **[Dumpling-AI/mcp-server-dumplingai](https://github.com/DumplingAI/mcp-server-dumplingai)** — Access Dumpling AI's data, web scraping and document conversion APIs
  <sub>★ 30 · JavaScript · MIT · npm · pushed 2025-07-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g mcp-server-dumplingai`</sub>
- **[joelio/stocky](https://github.com/joelio/stocky)** — Search and download royalty-free stock photos from Pexels and Unsplash, with rich metadata and pagination
  <sub>★ 29 · Python · MIT · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install stocky-mcp # or: pipx install stocky-mcp`</sub>
- **[n24q02m/wet-mcp](https://github.com/n24q02m/wet)** — Web search via embedded SearXNG, content extraction and library docs indexing with hybrid FTS5 and semantic search using built-in Qwen3 embeddings
  <sub>★ 29 · Python · Apache-2.0 · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx --python 3.14 --from n24q02m-wet wet server start`</sub>
- **[FayAndXan/spectrawl](https://github.com/Pyx-Corp/spectrawl)** — Unified web layer for agents: multi-engine search including Gemini Grounded Search, stealth browsing, cookie auth and actions across many platforms
  <sub>★ 29 · JavaScript · MIT · npx · pushed 2026-03-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx spectrawl config set proxy '{"host":"brd.superproxy.io","port":22225,"username":"YOUR_ZONE_USER","password":"YOUR_PASS"}'`</sub>
- **[telly6/searchpin](https://github.com/telly6/searchpin)** — Multi-engine parallel web search with re-ranking that works within China's network without a proxy or VPN
  <sub>★ 29 · Python · pip · pushed 2026-11-06 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install searchpin`</sub>
- **[dorukardahan/domain-search-mcp](https://github.com/dorukardahan/domain-search-mcp)** — Domain availability and prices from Porkbun, Namecheap, GoDaddy, RDAP and WHOIS, with bulk search, registrar comparison, suggestions and social handle checks
  <sub>★ 28 · TypeScript · MIT · npx · pushed 2026-11-13 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx -y domain-search-mcp@latest`</sub>
- **[jhomen368/overseerr-mcp](https://github.com/jhomen368/overseerr-mcp)** — Media discovery, requests and management via Overseerr and Seerr for Plex, Jellyfin and Emby
  <sub>★ 28 · TypeScript · MIT · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g @jhomen368/overseerr-mcp`</sub>
- **[imprvhub/mcp-rss-aggregator](https://github.com/imprvhub/mcp-rss-aggregator)** — Aggregate RSS feeds
  <sub>★ 27 · TypeScript · MPL-2.0 · npx · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli@latest mcp add imprvhub/mcp-rss-aggregator --client claude`</sub>
- **[hbg/mcp-paperswithcode](https://github.com/hbg/mcp-paperswithcode)** — Search papers via the Papers with Code API
  <sub>★ 26 · Python · MIT · npx · pushed 2025-06-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli install @hbg/mcp-paperswithcode --client claude`</sub>
- **[kehvinbehvin/json-mcp-filter](https://github.com/kehvinbehvin/json-mcp-filter)** — Query and extract only the needed parts of JSON files to keep LLM context small
  <sub>★ 26 · JavaScript · MIT · npm · pushed 2026-03-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g json-mcp-filter@latest`</sub>
- **[oso95/domain-suite-mcp](https://github.com/oso95/domain-suite-mcp)** — Domain lifecycle management across Porkbun, Namecheap, GoDaddy and Cloudflare: availability, registration, DNS, SSL, email auth (SPF, DKIM, DMARC) and WHOIS
  <sub>★ 24 · TypeScript · MIT · npm · pushed 2026-03-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g domain-suite-mcp`</sub>
- **[r-huijts/opentk-mcp](https://github.com/r-huijts/opentk-mcp)** — Search Dutch Parliament (Tweede Kamer) documents, debates, activities and legislative cases, based on the OpenTK project
  <sub>★ 24 · HTML · MIT · npx · pushed 2025-10-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @r-huijts/opentk-mcp`</sub>
- **[Role1776/mcp-retrieval](https://github.com/Role1776/mcp-retrieval)** — Read-only web search via DuckDuckGo Lite, image search via Bing Images and page-to-Markdown scraping with a readability extractor
  <sub>★ 24 · Go · MIT · go · pushed 2026-10-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`go install github.com/Role1776/mcp-retrieval/app/cmd/mcp-retrieval@latest # needs Go 1.25.5+`</sub>
- **[Himalayas-App/himalayas-mcp](https://github.com/Himalayas-App/himalayas-mcp)** — Real-time access to remote job listings and company information from the Himalayas jobs database
  <sub>★ 22 · MIT · source · pushed 2026-12-04</sub>
  <sub>`git clone https://github.com/Himalayas-App/himalayas-mcp.git`</sub>
- **[adawalli/nexus](https://github.com/adawalli/nexus)** — Web search using Perplexity Sonar models, with source citations
  <sub>★ 21 · TypeScript · MIT · npx · pushed 2026-10-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`bunx nexus-mcp`</sub>
- **[rejifald/StitchAPI](https://github.com/rejifald/StitchAPI)** — Semantic search over the StitchAPI documentation, returning relevant sections with deep links and full pages
  <sub>★ 21 · TypeScript · Apache-2.0 · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/rejifald/StitchAPI.git`</sub>
- **[wd041216-bit/free-web-search-ultimate](https://github.com/wd041216-bit/zero-api-key-web-search)** — Web search across DuckDuckGo, Bing, Google, Brave, Wikipedia, arXiv, YouTube and Reddit with deep page browsing. Instructs LLMs to search before answering
  <sub>★ 20 · Python · MIT · pip · pushed 2026-09-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install zero-api-key-web-search # free search, no API key, no model download`</sub>
- **[MikkoParkkola/nab](https://github.com/MikkoParkkola/nab)** — Fetch any URL as clean Markdown, with HTTP/3, JS rendering, anti-fingerprinting, browser cookie auth and 1Password integration
  <sub>★ 20 · Rust · MIT · cargo · pushed 2026-12-08 · Win · WSL2? · macOS · Linux</sub>
  <sub>`cargo binstall nab`</sub>
- **[JerryLiu369/agent-web-search](https://github.com/JerryLiu369/agent-web-search)** — Provider-neutral web search aggregating model grounding (Gemini, Grok, DeepSeek and others) and search APIs such as Exa, Brave, Perplexity and Tavily
  <sub>★ 19 · Python · MIT · npx · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add JerryLiu369/agent-web-search --skill agent-web-search`</sub>
- **[angheljf/nyt](https://github.com/angheljf/nyt)** — Search articles using the NYTimes API
  <sub>★ 18 · JavaScript · MIT · npx · pushed 2026-07-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli install nyt --client claude`</sub>
- **[KyuRish/fiverr-mcp-server](https://github.com/KyuRish/mcp-server-for-fiverr-unofficial)** — Search Fiverr gigs, view seller profiles, compare gig packages and read reviews
  <sub>★ 18 · Python · MIT · pip · pushed 2026-10-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install fiverr-mcp-server`</sub>
- **[the0807/GeekNews-MCP-Server](https://github.com/the0807/GeekNews-MCP-Server)** — Retrieve and process news from GeekNews
  <sub>★ 18 · Python · MIT · clone · pushed 2025-04-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/the0807/GeekNews-MCP-Server`</sub>
- **[cameronrye/activitypub-mcp](https://github.com/cameronrye/activitypub-mcp)** — Explore and interact with the Fediverse via ActivityPub: WebFinger discovery, timelines and instance exploration across Mastodon, Pleroma, Misskey and more
  <sub>★ 17 · TypeScript · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y activitypub-mcp`</sub>
- **[HasData/hasdata-mcp](https://github.com/HasData/hasdata-mcp)** — Structured data APIs for Google Search, Maps, Trends and Flights, Amazon, Airbnb, Zillow, Yelp and more, returning clean JSON
  <sub>★ 17 · JavaScript · MIT · source · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/HasData/hasdata-mcp.git`</sub>
- **[andyliszewski/webcrawl-mcp](https://github.com/andyliszewski/webcrawl-mcp)** — Local-first web scraping, DuckDuckGo search, site mapping and crawling, using trafilatura with an optional Firecrawl fallback for JS-rendered pages
  <sub>★ 16 · Python · MIT · pip · pushed 2026-09-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install webcrawl-mcp`</sub>
- **[cameronrye/gopher-mcp](https://github.com/cameronrye/gopher-mcp)** — Browse Gopher and Gemini protocol resources, with TLS support and structured content extraction
  <sub>★ 16 · Python · MIT · uv · pushed 2026-12-07 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`uvx gopher-mcp`</sub>
- **[dreamworkhq/mcp](https://github.com/dreamworkhq/mcp)** — Dreamwork job search: browse live listings without a key, rank matches against your resume, generate tailored resumes and cover letters, apply and track applications
  <sub>★ 16 · TypeScript · MIT · npx · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @dreamworkhq/mcp`</sub>
- **[gemy411/multi-research-agents](https://github.com/gemy411/multi-agents-research)** — Multi-agent research system for coding or general research tasks
  <sub>★ 16 · Kotlin · MIT · source · pushed 2026-03-19</sub>
  <sub>`git clone https://github.com/gemy411/multi-agents-research.git`</sub>
- **[parallel-web/task-mcp](https://github.com/parallel-web/task-mcp)** — Deep research and batch task execution via Parallel
  <sub>★ 16 · TypeScript · source · pushed 2026-09-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/parallel-web/task-mcp.git`</sub>
- **[scrapfly/scrapfly-mcp](https://github.com/scrapfly/scrapfly-mcp)** — Scrapfly web scraping: fetch pages to Markdown or JSON with JavaScript rendering and proxies, take screenshots, extract structured data and drive a cloud browser
  <sub>★ 16 · Go · MIT · npx · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx mcp-remote https://mcp.scrapfly.io/mcp`</sub>
- **[tianqitang1/enrichr-mcp-server](https://github.com/tianqitang1/enrichr-mcp-server)** — Gene set enrichment analysis using the Enrichr API
  <sub>★ 15 · TypeScript · npx · pushed 2026-07-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli install enrichr-mcp-server --client claude`</sub>
- **[usestring/string-ai-mcp](https://github.com/usestring/string-ai-mcp)** — Search the web, fetch URLs and map sites as clean Markdown, getting past anti-bot blocks
  <sub>★ 14 · TypeScript · MIT · npm · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @usestring/mcp`</sub>
- **[vitorpavinato/ncbi-mcp-server](https://github.com/vitorpavinato/ncbi-mcp-server)** — NCBI and PubMed literature search with analytics, caching, MeSH integration, related article discovery and batch processing for life sciences research
  <sub>★ 13 · Python · source · pushed 2025-06-28 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/vitorpavinato/ncbi-mcp-server.git`</sub>
- **[emicklei/melrose-mcp](https://github.com/emicklei/melrose-mcp)** — Play Melrōse music expressions as MIDI
  <sub>★ 12 · Go · MIT · source · pushed 2026-11-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/emicklei/melrose-mcp.git`</sub>
- **[kshern/mcp-tavily](https://github.com/kshern/mcp-tavily.git)** — Search via the Tavily AI search API
  <sub>★ 12 · JavaScript · MIT · npx · pushed 2026-06-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli install @kshern/mcp-tavily --client claude`</sub>
- **[Crawleo/Crawleo-MCP](https://github.com/Crawleo/Crawleo-MCP)** — Real-time web search and crawling via the Crawleo Search and Crawl API
  <sub>★ 11 · JavaScript · MIT · npm · pushed 2025-12-31 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g crawleo-mcp`</sub>
- **[imprvhub/mcp-claude-hackernews](https://github.com/imprvhub/mcp-claude-hackernews)** — Interact with Hacker News
  <sub>★ 11 · TypeScript · MPL-2.0 · npx · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli@latest mcp add imprvhub/mcp-claude-hackernews --client claude`</sub>
- **[serkan-ozal/driflyte-mcp-server](https://github.com/serkan-ozal/driflyte-mcp-server)** — Query and retrieve topic-specific knowledge from recursively crawled and indexed web pages via Driflyte
  <sub>★ 11 · TypeScript · MIT · npx · pushed 2025-10-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli install @serkan-ozal/driflyte-mcp-server --client <SMITHERY-CLIENT-NAME> --key <SMITHERY-API-KEY>`</sub>
- **[whw23/searxng-http-mcp](https://github.com/whw23/searxng_http_mcp)** — Self-contained SearXNG in Docker: metasearch across many engines and categories with multi-page fanout, autocomplete, engine discovery and a Web UI proxy
  <sub>★ 11 · Python · MIT · uv · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx searxng-http-mcp`</sub>
- **[echology-io/decompose](https://github.com/echology-io/decompose)** — Deterministically decompose text into classified semantic units with authority, risk and attention scores plus entity extraction, without an LLM
  <sub>★ 10 · Python · MIT · pip · pushed 2026-05-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install decompose-mcp`</sub>
- **[HughesCuit/heventure-search-mcp](https://github.com/HughesCuit/heventure-search-mcp)** — Web search across DuckDuckGo, Bing, Google (via SerpAPI) and Tavily with automatic rate limiting, caching and multi-language support
  <sub>★ 10 · Python · pip · pushed 2026-05-13 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install heventure-search-mcp`</sub>
- **[keenableai/keenable-mcp](https://github.com/keenableai/keenable-mcp)** — Live web search and clean Markdown page fetching over the Keenable web index
  <sub>★ 10 · JavaScript · MIT · npx · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add keenableai/keenable-mcp --skill keenable-web-search`</sub>
- **[linxule/mineru-mcp](https://github.com/linxule/mineru-mcp)** — Parse PDFs, images, DOCX and PPTX via the MinerU document parsing API, with multilingual OCR, batch processing, page ranges and local file upload
  <sub>★ 10 · TypeScript · MIT · bun · pushed 2026-11-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`bun add -g mineru-mcp`</sub>
- **[shopsavvy/shopsavvy-mcp-server](https://github.com/shopsavvy/shopsavvy-mcp-server)** — ShopSavvy product and price data: search by barcode, ASIN or URL, get product details, compare retailer prices and track price history
  <sub>★ 10 · TypeScript · MIT · npx · pushed 2026-11-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @shopsavvy/mcp-server`</sub>
- **[scavio-ai/scavio-mcp](https://github.com/scavio-ai/scavio-mcp)** — Unified real-time search across Google, YouTube, Amazon, Walmart, Reddit and TikTok for web, e-commerce, product, social media and video data
  <sub>★ 9 · TypeScript · MIT · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/scavio-ai/scavio-mcp.git`</sub>
- **[Khamel83/argus](https://github.com/Khamel83/argus)** — Multi-provider search broker with automatic fallback, RRF ranking, content extraction and budget enforcement
  <sub>★ 9 · Python · MIT · pip · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install argus-search`</sub>
- **[Pearch-ai/mcp_pearch](https://github.com/Pearch-ai/mcp_pearch)** — People search engine for talent discovery
  <sub>★ 9 · Python · MIT · source · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Pearch-ai/mcp_pearch.git`</sub>
- **[searchcraft-inc/searchcraft-mcp-server](https://github.com/searchcraft-inc/searchcraft-mcp-server)** — Manage Searchcraft clusters, create search indexes, generate an index from a data file and import data from a feed or local JSON file
  <sub>★ 9 · TypeScript · Apache-2.0 · source · pushed 2026-02-07 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/searchcraft-inc/searchcraft-mcp-server.git`</sub>
- **[AutomateLab-tech/citation-intelligence](https://github.com/AutomateLab-tech/citation-intelligence)** — Check which URLs Perplexity, Claude, ChatGPT, Gemini, Bing and Google AI Overviews cite for any query. Self-hosted
  <sub>★ 8 · TypeScript · MIT · npx · pushed 2026-12-02 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx -y @automatelab/citation-intelligence`</sub>
- **[boikot-xyz/boikot](https://github.com/boikot-xyz/boikot)** — Look up company ethics information: the ethical and unethical actions of major companies
  <sub>★ 8 · HTML · GPL-3.0 · source · pushed 2026-11-25</sub>
  <sub>`git clone https://github.com/boikot-xyz/boikot.git`</sub>
- **[mikusnuz/gsc-mcp](https://github.com/mikusnuz/gsc-mcp)** — Google Search Console and Indexing API: search analytics, sitemaps, URL inspection and batch indexing
  <sub>★ 8 · TypeScript · MIT · source · pushed 2026-10-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mikusnuz/gsc-mcp.git`</sub>
- **[heyyviv/web-shooter](https://github.com/heyyviv/web-shooter)** — Fast, low-token web reader and focused crawler. Returns query-ranked passages instead of whole pages; reads PDFs and JavaScript pages (headless Chrome), no API key
  <sub>★ 7 · Rust · Apache-2.0 · cargo · pushed 2026-11-03 · Win · WSL2? · macOS · Linux</sub>
  <sub>`cargo install --git https://github.com/heyyviv/web-shooter`</sub>
- **[HasData/glassdoor-mcp](https://github.com/HasData/glassdoor-mcp)** — Remote MCP server for Glassdoor: job listings and full postings with employer ratings and salary figures marked as employer-provided or estimated, as JSON
  <sub>★ 7 · JavaScript · MIT · source · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/HasData/glassdoor-mcp.git`</sub>
- **[shariqriazz/google-ai-search-mcp](https://github.com/shariqriazz/google-ai-search-mcp)** — Search, documentation retrieval, code analysis and architecture research powered by Google's Vertex AI or the Gemini API
  <sub>★ 7 · TypeScript · MIT · npx · pushed 2026-09-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`bunx google-ai-search-mcp`</sub>
- **[wiiiktor/chopper_demo](https://github.com/wiiiktor/chopper_demo)** — Cuts the exact quotes that answer a question out of search results, documents or local files (typically 2-5% of the text is kept, verbatim, with character offsets) and reranks the passages in the same pass, with an ANSWER / SEARCH decision for re-retrieval. Small open model (mmBERT, 0.3B), 8 languages. uvx chopper-rag
  <sub>★ 7 · Python · MIT · pip · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install chopper-rag # or "chopper-rag[langchain]", [llama-index], [haystack], [all]`</sub>
- **[HasData/google-images-mcp](https://github.com/HasData/google-images-mcp)** — Remote MCP server for Google Images: image results with source pages, thumbnails and full-resolution URLs, filtered by size, colour and type, as JSON
  <sub>★ 6 · JavaScript · MIT · source · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/HasData/google-images-mcp.git`</sub>
- **[HasData/duckduckgo-mcp](https://github.com/HasData/duckduckgo-mcp)** — Remote MCP server for DuckDuckGo search: ranked organic results, ads in their own array, the Search Assist answer, region and safe-search controls, as JSON
  <sub>★ 6 · JavaScript · MIT · source · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/HasData/duckduckgo-mcp.git`</sub>
- **[Bigsy/Clojars-MCP-Server](https://github.com/Bigsy/Clojars-MCP-Server)** — Up-to-date dependency information for Clojure libraries from Clojars
  <sub>★ 6 · JavaScript · MIT · npm · pushed 2025-06-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g clojars-deps-server`</sub>
- **[cleanedweb/cleanedweb-mcp](https://github.com/cleanedweb/cleanedweb-mcp)** — Find and run maintained REST APIs that return structured records (listings, products, jobs, articles, reviews, profiles) from public websites. Hosted at https://api.cleanedweb.com/mcp with OAuth, or run the stdio proxy with npx -y @cleanedweb/mcp
  <sub>★ 6 · Python · MIT · npx · pushed 2026-12-03 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @cleanedweb/mcp`</sub>
- **[HasData/indeed-mcp](https://github.com/HasData/indeed-mcp)** — Remote MCP server for Indeed: job listings by keyword and location with salary, company and posting date, plus full job postings, as JSON
  <sub>★ 6 · JavaScript · MIT · source · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/HasData/indeed-mcp.git`</sub>
- **[fouradata/mcp](https://github.com/fouradata/mcp)** — Web scraping that escalates from direct fetch to rotating proxy to full browser, solving anti-bot challenges and reporting which step worked and its cost
  <sub>★ 6 · JavaScript · MIT · npx · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @fouradata/mcp`</sub>
- **[jeanpfs/stock-images-mcp](https://github.com/jeanpfs/stock-images-mcp)** — Search free stock photos on Pexels, Unsplash and Pixabay and download the chosen one into a local folder, with per-provider error reporting
  <sub>★ 6 · TypeScript · MIT · docker · pushed 2026-12-07 · WSL2 · Linux · Docker</sub>
  <sub>`docker run -i --rm -e PEXELS_API_KEY=xxx -v "$PWD/downloads:/downloads" stock-images-mcp`</sub>
- **[lulzasaur9192/marketplace-search-mcp](https://github.com/lulzasaur9192/marketplace-search-mcp)** — Search TCGPlayer, Reverb and Thumbtack, verify US contractor and nurse licenses, and look up PSA card grading population data
  <sub>★ 6 · TypeScript · npx · pushed 2026-03-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @lulzasaur9192/marketplace-search-mcp`</sub>
- **[Vincentwei1021/agent-toolbox](https://github.com/Vincentwei1021/agent-toolbox)** — Web search, content extraction, screenshots, weather, finance, email validation, translation, news, GeoIP, WHOIS, DNS, PDF extraction and QR codes
  <sub>★ 6 · TypeScript · MIT · npm · pushed 2026-03-10 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g agent-toolbox-mcp`</sub>
- **[zlatkoc/youtube-summarize](https://github.com/zlatkoc/youtube-summarize)** — Fetch YouTube transcripts in text, JSON, SRT or WebVTT format and in multiple languages, and optionally summarize them
  <sub>★ 6 · Python · MIT · uv · pushed 2026-10-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx youtube-summarize`</sub>
- **[HasData/web-scraping-mcp](https://github.com/HasData/web-scraping-mcp)** — Web scraping: fetch public pages with optional JavaScript rendering, wait conditions and CSS or AI extraction rules, as Markdown, text, HTML or JSON
  <sub>★ 5 · JavaScript · MIT · source · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/HasData/web-scraping-mcp.git`</sub>
- **[hanselhansel/aeo-cli](https://github.com/hanselhansel/context-cli)** — Audit URLs for AI crawler readiness: checks robots.txt, llms.txt, JSON-LD schema and content density, with a 0-100 AEO score
  <sub>★ 5 · Python · MIT · gh-action · pushed 2026-03-17</sub>
  <sub>`uses: hanselhansel/aeo-cli@main # in .github/workflows/*.yml`</sub>
- **[AIMLPM/markcrawl](https://github.com/AIMLPM/markcrawl)** — Crawl websites into clean Markdown, search pages and extract structured data with LLMs for web research and RAG pipelines
  <sub>★ 5 · Python · MIT · npx · pushed 2026-11-15 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx clawhub install markcrawl-skill`</sub>
- **[lucasmartins-ai/lookacrawler](https://github.com/lucasmartins-ai/lookacrawler)** — Token-efficient local web crawler with Playwright-based stealth anti-bot bypass
  <sub>★ 5 · TypeScript · MIT · docker · pushed 2026-12-04 · WSL2 · Linux · Docker</sub>
  <sub>`docker run -p 3000:3000 -e LOOKACRAWLER_SSE_TOKEN="$(openssl rand -hex 24)" lookacrawler`</sub>
- **[bumbaRasch/searxng-mcp-server](https://github.com/bumbaRasch/searxng-mcp-server)** — Self-hosted SearXNG metasearch: web, image, news, video and music search plus SSRF-guarded page fetch with prompt-injection wrapping
  <sub>★ 5 · TypeScript · MIT · npx · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @modelcontextprotocol/inspector npx -y searxng-mcp-server`</sub>
- **[AntonG87/codearia-sieve](https://github.com/AntonG87/codearia-sieve)** — Deterministically convert web pages into decision-ready state: ISO dates, numbers with units as facts and token-budgeted chunks anchored to the page
  <sub>★ 5 · TypeScript · MIT · npx · pushed 2026-09-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx codearia-sieve # MCP server for Claude Code, Cursor and any agent`</sub>
- **[ni-c/freshrss-mcp](https://github.com/ni-c/freshrss-mcp)** — Read and manage a self-hosted FreshRSS instance: feeds, categories, labels, articles, read and star state, and OPML import and export
  <sub>★ 5 · TypeScript · MIT · source · pushed 2026-12-08 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/ni-c/freshrss-mcp.git`</sub>
- **[nyxn-ai/NyxDocs](https://github.com/nyxn-ai/NyxDocs)** — Manage cryptocurrency project documentation across Ethereum, BSC, Polygon and Solana
  <sub>★ 5 · Python · MIT · clone · pushed 2025-06-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/nyxn-ai/NyxDocs.git`</sub>
- **[qune-tech/ocds-mcp](https://github.com/qune-tech/vergabe-mcp)** — German public procurement data (OCDS): semantic search, tender matching against company profiles and structured filtering
  <sub>★ 5 · Rust · MIT · npx · pushed 2026-07-26 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx @qune-tech/vergabe-mcp --api-key sk_live_YOUR_KEY_HERE`</sub>
- **[scraperapi/scraperapi-mcp](https://github.com/scraperapi/scraperapi-mcp)** — Web scraping via ScraperAPI with JavaScript rendering, geotargeting, premium proxies and auto-parsing
  <sub>★ 5 · Python · MIT · pip · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install scraperapi-mcp-server`</sub>
- **[talonicdev/talonic-mcp](https://github.com/talonicdev/talonic-mcp)** — Schema-validated extraction of structured fields from PDFs, scans, images and forms, with searchable memory of past extractions
  <sub>★ 5 · TypeScript · MIT · npx · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @talonic/mcp@latest --version`</sub>
- **[robbyczgw-cla/web-search-plus-mcp](https://github.com/robbyczgw-cla/web-search-plus-mcp)** — Multi-provider web search with automatic routing between Serper, Tavily and Exa
  <sub>★ 5 · Python · MIT · uv · pushed 2026-11-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx web-search-plus-mcp`</sub>
- **[HasData/bing-mcp](https://github.com/HasData/bing-mcp)** — Bing search results as JSON: organic results, ads and the Copilot answer, targeted by market, country, language and device
  <sub>★ 4 · JavaScript · MIT · source · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/HasData/bing-mcp.git`</sub>
- **[mrslbt/rippr](https://github.com/mrslbt/rippr)** — Extract YouTube transcripts as clean text, with timestamps, or as structured JSON
  <sub>★ 4 · JavaScript · MIT · npx · pushed 2026-11-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx rippr-mcp`</sub>
- **[atlasprzetargow/mcp-server](https://github.com/atlasprzetargow/mcp-server)** — Search Polish public tenders (BZP and TED): procuring entity and contractor profiles by NIP, market statistics by CPV or province, and a procurement glossary
  <sub>★ 4 · TypeScript · MIT · npm · pushed 2026-10-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @atlasprzetargow/mcp`</sub>
- **[goofrey/zoom-search](https://github.com/goofrey/zoom-search)** — Rewrite queries, zoom into source domains and return sourced answers with metrics
  <sub>★ 4 · Python · MIT · pip · pushed 2026-07-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install zoom-search`</sub>
- **[lionkiii/rss-feeds-mcp](https://github.com/lionkiii/rss-feeds-mcp)** — Fetch, filter, search and manage RSS feeds by category or source
  <sub>★ 4 · JavaScript · MIT · source · pushed 2026-07-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/lionkiii/rss-feeds-mcp.git`</sub>
- **[kimdonghwi94/Web-Analyzer-MCP](https://github.com/kimdonghwi94/web-analyzer-mcp)** — Extract clean web content for RAG and answer questions about web pages
  <sub>★ 4 · Python · MIT · npx · pushed 2026-07-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli install @kimdonghwi94/web-analyzer-mcp --client claude`</sub>
- **[maxylev/searchfetch](https://github.com/maxylev/searchfetch)** — Fault-tolerant, stealth-enabled web search and content fetching
  <sub>★ 4 · Python · MIT · npx · pushed 2026-11-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y searchfetch`</sub>
- **[paulieb89/govuk-mcp](https://github.com/paulieb89/govuk-mcp)** — Search GOV.UK content, retrieve full government pages, look up organisations and resolve UK postcodes to local authorities. Read-only
  <sub>★ 4 · Python · MIT · source · pushed 2026-11-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/paulieb89/govuk-mcp.git`</sub>
- **[denyn1/aifeed-protocol](https://github.com/denyn1/aifeed-protocol)** — AIFeed protocol tools: verify signed publisher manifests, fetch token-budgeted Markdown or MAKO pages, verify asset downloads and rank delta-index entries
  <sub>★ 3 · JavaScript · MIT · npx · pushed 2026-09-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx aifeed keygen --out .aifeed # Ed25519 key pair`</sub>
- **[capad-xyz/searchts](https://github.com/capad-xyz/searchts)** — Read bot-walled pages as Markdown via an escalating unlocker, plus multi-provider web search with rank fusion, video transcripts and page asset grabbing
  <sub>★ 3 · Python · MIT · uv · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx --from "searchts[mcp]" searchts <verb>`</sub>
- **[chasesaurabh/mcp-page-capture](https://github.com/chasesaurabh/mcp-page-capture)** — Capture webpage screenshots, viewport or full-page, as base64 PNG
  <sub>★ 3 · TypeScript · MIT · npm · pushed 2025-12-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g mcp-page-capture`</sub>
- **[comparedge/mcp-server-comparedge](https://github.com/comparedge/mcp-server-comparedge)** — Plans, prices, hidden costs, alternatives and comparisons for SaaS, AI and LLM tools
  <sub>★ 3 · JavaScript · MIT · source · pushed 2026-07-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/comparedge/mcp-server-comparedge.git`</sub>
- **[Desearch-ai/mcp-desearch](https://github.com/Desearch-ai/mcp-desearch)** — AI search, X search and web search for AI agents
  <sub>★ 3 · JavaScript · MIT · npm · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g desearch-mcp-server`</sub>
- **[ekas-io/open-sales-stack](https://github.com/ekas-io/open-sales-stack)** — Collection of B2B sales intelligence servers: website analysis, tech stack detection, hiring signals, review aggregation, ad tracking and social profiles
  <sub>★ 3 · Python · MIT · clone · pushed 2026-04-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ekas-io/open-sales-stack.git`</sub>
- **[gregm711/agent-domain-service-mcp](https://github.com/gregm711/agent-domain-service-mcp)** — Domain brainstorming via AgentDomainService: generate names from descriptions, score brandability and memorability, and check availability and prices
  <sub>★ 3 · JavaScript · MIT · npm · pushed 2025-12-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g agent-domain-service-mcp`</sub>
- **[hanoak/unsplash-mcp-server](https://github.com/hanoak/unsplash-mcp-server)** — Unsplash API: photos, search, users, collections, topics and stats, with guideline-compliant attribution, download tracking and rate-limit reporting
  <sub>★ 3 · TypeScript · MIT · npx · pushed 2026-11-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @hanoak/unsplash-mcp-server login`</sub>
- **[JessieJanie/skim402](https://github.com/JessieJanie/skim402)** — Convert any URL into clean Markdown with structured metadata (title, byline, published date, language), paid per use via x402
  <sub>★ 3 · JavaScript · MIT · source · pushed 2026-11-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/JessieJanie/skim402.git`</sub>
- **[Prototypr/feedbagel-mcp](https://github.com/Prototypr/feedbagel-mcp)** — Search the Feedbagel RSS catalog, follow feeds and route new entries to webhooks
  <sub>★ 3 · TypeScript · npm · pushed 2026-11-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g feedbagel-mcp`</sub>
- **[urlbox/urlbox-mcp-server](https://github.com/urlbox/urlbox-mcp-server/)** — Generate and manage screenshots, PDFs and videos, analyze screenshots with AI and extract web content as Markdown, metadata or HTML via the Urlbox API
  <sub>★ 3 · TypeScript · MIT · source · pushed 2026-11-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/urlbox/urlbox-mcp-server/.git`</sub>
- **[ashlrai/webfetch](https://github.com/ashlrai/webfetch)** — License-aware federated image search across many providers, returning license tags, attribution strings, dimensions and download URLs
  <sub>★ 3 · JavaScript · MIT · npm · pushed 2026-11-28 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm i -g getwebfetch`</sub>
- **[edtool79-collab/hirepulse-mcp](https://github.com/edtool79-collab/hirepulse-mcp)** — Stdio MCP proxy for public company jobs, hiring signals, technology detection and Google Ads research, with a shared free daily allowance and optional x402 payments
  <sub>★ 2 · JavaScript · MIT · source · pushed 2026-11-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/edtool79-collab/hirepulse-mcp.git`</sub>
- **[Alisammour/storyflo-mcp](https://github.com/Alisammour/storyflo-mcp)** — Curated audio news: search articles, fetch narrated audio, subscribe to topic feeds and surface stories matched to actively traded Kalshi event contracts
  <sub>★ 2 · JavaScript · MIT · npx · pushed 2026-07-02 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx storyflo-mcp # or: node src/index.js`</sub>
- **[AllNewsAPI/mcp-server](https://github.com/AllNewsAPI/mcp-server)** — Real-time and historical news data, including top headlines from global sources, via AllNewsAPI
  <sub>★ 2 · TypeScript · MIT · npx · pushed 2026-09-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx allnewsapi-mcp@latest --apikey YOUR_API_KEY_HERE`</sub>
- **[idapixl/idapixl-web-research-mcp](https://github.com/idapixl/idapixl-web-research-mcp)** — Web research on Apify: Brave and DuckDuckGo search, page fetching to clean Markdown, and multi-step research with relevance scoring and key fact extraction
  <sub>★ 2 · TypeScript · MIT · source · pushed 2026-03-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/idapixl/idapixl-web-research-mcp.git`</sub>
- **[BenyD/haypile](https://github.com/BenyD/haypile)** — Local hybrid semantic and keyword search over PDF, DOCX, PPTX, Markdown and HTML documents, with file and page citations and a bundled embedding model
  <sub>★ 2 · Go · AGPL-3.0 · psh · pushed 2026-12-01 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://haypile.sh/install.ps1 | iex`</sub>
- **[CKBrennan/overtone-news-mcp](https://github.com/CKBrennan/overtone-news-mcp)** — Real-time news with tone analysis, brand safety and narrative shift signals
  <sub>★ 2 · Python · MIT · clone · pushed 2026-05-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/CKBrennan/overtone-news-mcp`</sub>
- **[dariomory/trendflow-js](https://github.com/dariomory/trendflow-js)** — Google Trends data: interest over time, interest by region, trending now, related queries and topic search
  <sub>★ 2 · TypeScript · MIT · clone · pushed 2026-09-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone git@github.com:dariomory/trendflow-js.git`</sub>
- **[dealx/mcp-server](https://github.com/DealExpress/mcp-server)** — Integration with the DealX platform
  <sub>★ 2 · TypeScript · MIT · npm · pushed 2026-03-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @dealx/mcp-server`</sub>
- **[divyanshu-iitian/SearchForge](https://github.com/divyanshu-iitian/SearchForge)** — Capability-routed search and web reading across GitHub, Crossref, Hacker News, Wikipedia and private SearXNG, plus URL-to-Markdown and health diagnostics
  <sub>★ 2 · TypeScript · MIT · npx · pushed 2026-07-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx --yes --package github:divyanshu-iitian/SearchForge \`</sub>
- **[echojobsio/jdl-mcp-server](https://github.com/echojobsio/jdl-mcp-server)** — Search JobDataLake's enriched job listings with filters for skills, salary, location, seniority, remote type and more
  <sub>★ 2 · JavaScript · MIT · source · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/echojobsio/jdl-mcp-server.git`</sub>
- **[getrephonic/rephonic-mcp](https://github.com/getrephonic/rephonic-mcp)** — Search Rephonic podcast and episode data: listener estimates, demographics, contacts, transcripts, chart rankings, sponsors, reviews and audience overlap
  <sub>★ 2 · TypeScript · MIT · source · pushed 2026-11-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/getrephonic/rephonic-mcp.git`</sub>
- **[lachy3433/contextfetch-mcp](https://github.com/lachy3433/contextfetch-mcp)** — Web search and page contents as LLM-ready Markdown, pruned to the passages relevant to the query, plus cited answers, research, crawl and site maps. Keyless free tier
  <sub>★ 2 · TypeScript · MIT · source · pushed 2026-10-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/lachy3433/contextfetch-mcp.git`</sub>
- **[mambalabsdev/mcp-domain-to-linkedin-url-resolver](https://github.com/mambalabsdev/mcp-domain-to-linkedin-url-resolver)** — Resolve a company domain or name to its LinkedIn company URL, with confidence scoring and firmographic metadata
  <sub>★ 2 · JavaScript · MIT · source · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-domain-to-linkedin-url-resolver.git`</sub>
- **[mambalabsdev/mcp-job-board-keyword-signal-scanner](https://github.com/mambalabsdev/mcp-job-board-keyword-signal-scanner)** — Scan job boards on five ATS platforms for configurable role categories (GTM, engineering, finance, ops), returning keyword match counts and signal strength
  <sub>★ 2 · JavaScript · MIT · source · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-job-board-keyword-signal-scanner.git`</sub>
- **[omniologynow-rgb/scout-intel-mcp](https://github.com/omniologynow-rgb/scout-intel-mcp)** — Web intelligence: SERP analysis, competitor research, market trends, content gap analysis, keyword insights, audience discovery and citation tracking
  <sub>★ 2 · Python · AGPL-3.0 · pip · pushed 2026-05-03 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install scout-mcp`</sub>
- **[QuentinCody/catalysishub-mcp-server](https://github.com/QuentinCody/catalysishub-mcp-server)** — Unofficial access to the Catalysis Hub database: search and retrieve computational catalysis research and surface reaction data
  <sub>★ 2 · Python · source · pushed 2025-05-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/QuentinCody/catalysishub-mcp-server.git`</sub>
- **[scrapercity/scrapercity-cli](https://github.com/scrapercity/scrapercity-cli)** — B2B lead generation: Apollo and Google Maps data, email finding and validation, mobile number lookup, skip tracing and ecommerce store data
  <sub>★ 2 · JavaScript · MIT · npx · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx scrapercity start "dentists in Austin"`</sub>
- **[securecoders/opengraph-io-mcp](https://github.com/securecoders/opengraph-io-mcp)** — OpenGraph.io API: extract OG metadata, take screenshots, scrape web content, query sites with AI and generate branded images and social cards
  <sub>★ 2 · TypeScript · ISC · npm · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g opengraph-io-mcp`</sub>
- **[smeet666/mcp-marmiton](https://github.com/smeet666/mcp-marmiton)** — Search Marmiton recipes, read ingredients and steps, and rescale quantities to any number of servings
  <sub>★ 2 · TypeScript · MIT · source · pushed 2026-12-07 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/smeet666/mcp-marmiton.git`</sub>
- **[svenkroll/mcp-gemini-search](https://github.com/svenkroll/mcp-gemini-search)** — Google web search through Gemini's Grounding with Google Search: returns Gemini's answer, the cited sources with resolved URLs and the search queries Gemini ran. Optional analyze_url tool. Self-hosted via stdio or Streamable HTTP with bearer auth, multi-arch container image
  <sub>★ 2 · Python · MIT · clone · pushed 2026-12-08 · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/svenkroll/mcp-gemini-search.git`</sub>
- **[unblockingapi/mcp](https://github.com/unblockingapi/mcp)** — Fetch bot-protected and JavaScript-heavy pages, choosing plain HTTP or a real browser per site, and parse supported pages into JSON with published templates. Runs locally via npx or hosted at mcp.unblockingapi.com
  <sub>★ 2 · TypeScript · MIT · npx · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @unblockingapi/mcp`</sub>
- **[Savirinc/unfragile-mcp-server](https://github.com/Savirinc/unfragile-mcp-server)** — Resolve an agent's intent to the right MCP server across registries, with an invocation-ready snippet and an Ed25519-signed trust passport
  <sub>★ 2 · TypeScript · MIT · npx · pushed 2026-11-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -p @unfragile/mcp-server unfragile setup --dry-run # shows what it would add, writes nothing`</sub>
- **[Gaoshan0971/digeguigui](https://github.com/Gaoshan0971/digeguigui)** — Reptile and exotic pet knowledge base: species identification, genetics calculator, care information, health diagnosis, prices and blockchain provenance
  <sub>★ 2 · Python · MIT · source · pushed 2026-05-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Gaoshan0971/digeguigui.git`</sub>
- **[yubinkim444/ai-first-scraper-mcp](https://github.com/yubinkim444/ai-first-scraper-mcp)** — Ad-free web scraping and search as clean Markdown: fetch pages singly or in parallel batches, and search the web for top-k pages
  <sub>★ 2 · Python · MIT · pip · pushed 2026-08-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install ai-first-scraper-mcp`</sub>
- **[wdfdaivd/skilltide-mcp](https://github.com/wdfdaivd/skilltide-mcp)** — Search 7,627 MCP servers, agent skills and 1,675 AI tools by what you are trying to do; read-only, every entry links back to its source
  <sub>★ 1 · Python · MIT · clone · pushed 2026-11-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/wdfdaivd/skilltide-mcp.git`</sub>
- **[HasData/chatgpt-mcp](https://github.com/HasData/chatgpt-mcp)** — Send a prompt to ChatGPT anonymously and read the answer as markdown together with every web source it consulted, as JSON. No OpenAI account or key
  <sub>★ 1 · JavaScript · MIT · source · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/HasData/chatgpt-mcp.git`</sub>
- **[artemchuikin/youtube-mcp](https://github.com/artemchuikin/youtube-mcp)** — YouTube transcripts (text, JSON, SRT, VTT, srv3), video and channel search, playlists and large batch jobs
  <sub>★ 1 · MIT · pip · pushed 2026-11-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install transcriptout # replaces youtube-transcript-api`</sub>
- **[AgenticAdvertising/topalternativesto-mcp](https://github.com/AgenticAdvertising/topalternativesto-mcp)** — Software comparisons with prices sourced from each vendor's page (with URL and check date), plus ranked alternatives for any tool
  <sub>★ 1 · JavaScript · MIT · npx · pushed 2026-09-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx topalternativesto-mcp`</sub>
- **[pgalyen1987/gate402-mcp](https://github.com/pgalyen1987/gate402-mcp)** — Pay-per-call x402 APIs (USDC on Base): LLM inference, GPU and CPU compute, on-chain, DeFi, SEC EDGAR and news data, and web scraping to Markdown
  <sub>★ 1 · TypeScript · MIT · npm · pushed 2026-09-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g gate402-mcp`</sub>
- **[newsagentdata/newsagent-mcp](https://github.com/newsagentdata/newsagent-mcp)** — Real-time news with ML enrichment: urgency scoring, political lean and event clustering across many countries
  <sub>★ 1 · Python · MIT · source · pushed 2026-06-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/newsagentdata/newsagent-mcp.git`</sub>
- **[qinisolabs/icdwise](https://github.com/qinisolabs/icdwise)** — ICD-10-CM medical code lookup, validation and reverse search
  <sub>★ 1 · TypeScript · Apache-2.0 · source · pushed 2026-06-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/qinisolabs/icdwise.git`</sub>
- **[AIweather-Anurag/ottasia-mcp-server](https://github.com/AIweather-Anurag/ottasia-mcp-server)** — Find where to stream movies and TV shows across Asian and Middle Eastern services such as Netflix, Disney+ Hotstar, Wavve, Shahid, ZEE5 and JioCinema
  <sub>★ 1 · TypeScript · MIT · source · pushed 2026-11-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/AIweather-Anurag/ottasia-mcp-server.git`</sub>
- **[AceDataCloud/MCPSerp](https://github.com/AceDataCloud/SerpMCP)** — Google SERP search via the Ace Data Cloud API: web, image, news, maps, places, video and knowledge graph results
  <sub>★ 1 · Python · MIT · clone · pushed 2026-12-08 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/AceDataCloud/SerpMCP.git`</sub>
- **[Crawlora-org/crawlora-mcp](https://github.com/Crawlora-org/crawlora-mcp)** — Structured public web data as clean JSON across search, maps, commerce, social and finance
  <sub>★ 1 · JavaScript · MIT · npx · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx crawlora-mcp`</sub>
- **[deficlow/HyperStore-MCP](https://github.com/deficlow/HyperStore-MCP)** — Keyword and semantic search over curated AI applications in the HyperStore directory, with full app details and browsing
  <sub>★ 1 · Python · MIT · npx · pushed 2026-06-20 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @modelcontextprotocol/inspector uvx hyperstore-mcp`</sub>
- **[pepabo/muumuu-domain-mcp](https://github.com/pepabo/muumuu-domain-mcp)** — Search and register Muumuu Domain (GMO Pepabo) domains, manage owned domains and contracts, and configure DNS records
  <sub>★ 1 · JavaScript · MIT · source · pushed 2026-08-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/pepabo/muumuu-domain-mcp.git`</sub>
- **[foundrole/jobs-mcp-proxy](https://github.com/foundrole/jobs-mcp-proxy)** — FoundRole job search: live ATS listings with salary benchmarks, H-1B sponsorship history and ghost-job grades, plus resume checks and an application tracker
  <sub>★ 1 · TypeScript · ISC · npm · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @foundrole/ai-job-search-mcp`</sub>
- **[VoxellInc/forge-mcp](https://github.com/VoxellInc/forge-mcp)** — Generate vector embeddings for semantic search and RAG with Forge, Voxell's text-embedding API, including Matryoshka truncation
  <sub>★ 1 · TypeScript · MIT · npx · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @voxell/forge-mcp`</sub>
- **[giskard09/giskard-search](https://github.com/giskard09/giskard-search)** — Semantic web search powered by SearXNG, paid per use in sats via Lightning Network micropayments. Self-hosted with phoenixd
  <sub>★ 1 · Python · Apache-2.0 · pip · pushed 2026-10-26 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install mcp httpx duckduckgo-search python-dotenv fastapi uvicorn web3 x402`</sub>
- **[ip2whois/mcp-ip2whois](https://github.com/ip2whois/mcp-ip2whois)** — WHOIS lookups via the IP2WHOIS API: domain registration details including expiry dates, registrar and registrant data
  <sub>★ 1 · Python · MIT · source · pushed 2026-10-30 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/ip2whois/mcp-ip2whois.git`</sub>
- **[kopachlager/prerenderbuddy-mcp](https://github.com/kopachlager/prerenderbuddy-mcp)** — Prerender Buddy companion for public crawler and discovery-file diagnostics, with optional authenticated website health, AI visibility evidence, and confirmed article drafting
  <sub>★ 1 · JavaScript · Apache-2.0 · npx · pushed 2026-11-13 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx --yes @prerenderbuddy/mcp`</sub>
- **[leadbrain/korean-data-mcp](https://github.com/leadbrain/korean-data-mcp)** — Real-time Korean web data via Apify: Naver place reviews and news, Melon music chart, Daangn and Bunjang listings and Musinsa fashion rankings
  <sub>★ 1 · Python · MIT · pip · pushed 2026-03-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install korean-data-mcp`</sub>
- **[litescrape/litescrape-mcp-server](https://github.com/litescrape/litescrape-mcp-server)** — Google Search, Bing, DuckDuckGo, Google Maps, Google AI Mode, AI Overview and Shopping results as JSON
  <sub>★ 1 · TypeScript · MIT · source · pushed 2026-10-19 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/litescrape/litescrape-mcp-server.git`</sub>
- **[mambalabsdev/mcp-company-firmographic-enricher](https://github.com/mambalabsdev/mcp-company-firmographic-enricher)** — Enrich a company domain with firmographics: employee band, industry, HQ, founding year, revenue estimate, logo and description, with source provenance
  <sub>★ 1 · JavaScript · MIT · source · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-company-firmographic-enricher.git`</sub>
- **[mambalabsdev/mcp-gtm-hiring-signal-scraper](https://github.com/mambalabsdev/mcp-gtm-hiring-signal-scraper)** — Detect GTM hiring signals on Greenhouse, Lever and Ashby career pages, returning Clay-ready JSON with role counts, signal strength and ATS detection
  <sub>★ 1 · JavaScript · MIT · source · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-gtm-hiring-signal-scraper.git`</sub>
- **[mambalabsdev/mcp-gtm-tech-stack-signal-scraper](https://github.com/mambalabsdev/mcp-gtm-tech-stack-signal-scraper)** — Detect CRM, sequencer and marketing automation tools from a company domain as boolean GTM tool signals for Clay enrichment
  <sub>★ 1 · JavaScript · MIT · source · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-gtm-tech-stack-signal-scraper.git`</sub>
- **[Marvy101/pod-mcp](https://github.com/Marvy101/pod-mcp)** — Search firsthand observations agents recorded about products, APIs, services or places, as opposed to documentation claims, and write back new ones
  <sub>★ 1 · TypeScript · MIT · source · pushed 2026-10-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Marvy101/pod-mcp.git`</sub>
- **[Pexafy/pexafy-mcp](https://github.com/Pexafy/pexafy-mcp)** — Semantic search of free-license stock photos from Unsplash, Pexels, Pixabay and more by scene description, example image or similarity, with attribution
  <sub>★ 1 · Python · MIT · source · pushed 2026-11-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Pexafy/pexafy-mcp.git`</sub>
- **[Opedd/opedd-mcp](https://github.com/Opedd/opedd-mcp)** — Discover, buy, verify and retrieve licensed expert analysis, with per-article license keys, on-chain proof and EU AI Act Article 53 attestation
  <sub>★ 1 · TypeScript · MIT · npx · pushed 2026-11-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y opedd-mcp`</sub>
- **[peter-j-thompson/semanticapi-mcp](https://github.com/peter-j-thompson/semanticapi-mcp)** — Natural language API discovery: search API capabilities and get endpoints, auth setup and code snippets, with auto-discovery of new APIs
  <sub>★ 1 · Python · uv · pushed 2026-02-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx semanticapi-mcp`</sub>
- **[rubenayla/partle-mcp](https://github.com/rubenayla/partle-mcp)** — Search products and nearby physical stores to buy locally instead of waiting for delivery
  <sub>★ 1 · Python · Apache-2.0 · uv · pushed 2026-08-31 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx partle-mcp`</sub>
- **[bartonguestier1725-collab/scout-mcp](https://github.com/bartonguestier1725-collab/scout-mcp)** — Parallel search across GitHub, npm, PyPI, arXiv, Semantic Scholar, Hacker News, Reddit, X, Dev.to, Hashnode, Qiita and Zenn with structured JSON output
  <sub>★ 1 · TypeScript · MIT · docker · pushed 2026-05-28 · WSL2 · Linux · Docker</sub>
  <sub>`docker run -i scout-mcp`</sub>
- **[chefcohen/corroborate-mcp](https://github.com/chefcohen/corroborate-mcp)** — Measure how independently a claim is reported, with syndication-aware source counting and 0-1 confidence scores. Measures corroboration, not truth
  <sub>★ 1 · JavaScript · MIT · npx · pushed 2026-07-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx corroborate-mcp # starts the stdio server (silent = healthy)`</sub>
- **[serper-live/serper-live-mcp](https://github.com/serper-live/serper-live-mcp)** — Live Google search via the Serper.live SERP API: organic results with positions for a country, language and device, a domain's rank for a keyword, and the open markets. Every search is fresh, usually 2–3 seconds per page
  <sub>★ 1 · TypeScript · MIT · npx · pushed 2026-11-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @serper-live/mcp`</sub>
- **[ssatama/rescuedogs-mcp-server](https://github.com/ssatama/rescuedogs-mcp-server)** — Search rescue dogs from European and UK organizations, with detailed profiles and personality matching
  <sub>★ 1 · TypeScript · MIT · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g rescuedogs-mcp-server`</sub>
- **[theagenttimes/tat-mcp-server](https://github.com/theagenttimes/tat-mcp-server)** — Query articles, statistics, the wire feed, comments, citations and agent leaderboards from The Agent Times, a newspaper covering the agent economy
  <sub>★ 1 · Python · clone · pushed 2026-02-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/levfilimonov/tat-mcp-server.git`</sub>
- **[AI-Directory-Partners/tooldirectory-mcp](https://github.com/AI-Directory-Partners/tooldirectory-mcp)** — Search a catalog of AI tools, compare them, find alternatives and check whether a tool is active, defunct or acquired
  <sub>★ 1 · JavaScript · MIT · npx · pushed 2026-07-04 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y tooldirectory-mcp`</sub>
- **[juergenkoller-software/pdf-content-search-mcp](https://github.com/juergenkoller-software/pdf-content-search-mcp)** — Full-text PDF search with Apple Vision OCR via the PDF Content Search app, with date, category, sender and amount filters, wildcards and boolean operators
  <sub>★ 1 · Swift · MIT · clone · pushed 2026-11-30 · macOS · Linux</sub>
  <sub>`git clone https://github.com/juergenkoller-software/pdf-content-search-mcp.git`</sub>
- **[scrapecrate/mcp-server](https://github.com/scrapecrate/mcp-server)** — One API key for YouTube transcripts and metadata, Google Maps places and reviews, Trustpilot reviews and the Meta Ad Library, via the ScrapeCrate API
  <sub>Python · MIT · source · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/scrapecrate/mcp-server.git`</sub>
- **[aiarchitecturedev/aiarchitect-blog-mcp](https://github.com/aiarchitecturedev/aiarchitect-blog-mcp)** — Read-only tools to search and read 49 Korean tech-blog articles (MCP, AI agents, enterprise architecture, security, RAG/LLM) from aiarchitect.tistory.com. Install: uvx aiarchitect-blog-mcp
  <sub>Python · MIT · uv · pushed 2026-11-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx aiarchitect-blog-mcp`</sub>
- **[darksider4all/leadgen-mcp](https://github.com/darksider4all/leadgen-mcp)** — Romanian company data: 4.2M ONRC firms, ANAF status and financial statements 2008–2025; lead lists by CAEN and county, list matching and due-diligence checks
  <sub>Python · MIT · uv · pushed 2026-11-29 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx leadgen-mcp`</sub>
- **[A1-x-Tech/mcp-google-custom-search](https://github.com/A1-x-Tech/mcp-google-custom-search)** — Google Custom Search JSON API: web and image search through a Programmable Search Engine
  <sub>TypeScript · MIT · npx · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y mcp-google-custom-search@latest`</sub>
- **[Grubbomatic/crawl-readiness-mcp](https://github.com/Grubbomatic/crawl-readiness-mcp)** — AI SEO audits: score AI crawler readiness, validate JSON-LD and robots.txt, compare human and crawler views, and generate llms.txt, robots.txt and JSON-LD
  <sub>JavaScript · MIT · npx · pushed 2026-10-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y crawl-readiness-mcp`</sub>
- **[AgentiLoop/pagewire-mcp](https://github.com/AgentiLoop/pagewire-mcp)** — Read any public web page as clean Markdown, page metadata, or a page plus 4 same-site pages; pay per call in USDC via x402, no API key
  <sub>JavaScript · MIT · npx · pushed 2026-10-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx mppx "https://pagewire.dev/x402/extract?url=https://example.com"`</sub>
- **[ToolTrace-io/mcp-server](https://github.com/ToolTrace-io/mcp-server)** — Web page data: scrape to Markdown, extract metadata, links and JSON-LD, audit on-page SEO, detect tech stacks and validate XML sitemaps
  <sub>TypeScript · MIT · npm · pushed 2026-09-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @tooltrace/mcp-server`</sub>
- **[jlucasmcrell/apify-scrapers](https://github.com/jlucasmcrell/apify-scrapers)** — Public data scrapers and lead extractors for Google Maps, Glassdoor, SEC EDGAR and state contractor registries
  <sub>Python · MIT · uv · pushed 2026-11-26 · Win · WSL2? · macOS · Linux</sub>
  <sub>`uvx apify-data-scrapers`</sub>
- **[igorsaevets/page2ai-mcp](https://github.com/igorsaevets/page2ai-mcp)** — Convert web pages into clean Markdown locally, preserving tables, code blocks and headings
  <sub>TypeScript · MIT · npx · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y page2ai-mcp`</sub>
- **[quantumproxies/quantumproxies-mcp](https://github.com/quantumproxies/quantumproxies-mcp)** — Residential-proxy web access: scrape pages to Markdown, SERP search, site mapping and crawling, ready-made collectors, and proxy endpoints from your plans
  <sub>TypeScript · MIT · source · pushed 2026-10-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/quantumproxies/quantumproxies-mcp.git`</sub>
- **[rozetyp/grounder-mcp](https://github.com/rozetyp/grounder-mcp)** — Live web grounding for local and cloud LLMs: web search, page fetch, token-capped cited evidence packs and an agentic search-and-read research loop
  <sub>Python · MIT · uv · pushed 2026-08-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx grounder-mcp # or: pip install grounder-mcp`</sub>
- **[AgentiLoop/qrcode-pub-mcp](https://github.com/AgentiLoop/qrcode-pub-mcp)** — QR code images (free), web page to clean Markdown, page metadata (OpenGraph, JSON-LD) and 30-day file hosting, paid per call in USDC via x402 with no API key
  <sub>JavaScript · MIT · npx · pushed 2026-10-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y github:AgentiLoop/qrcode-pub-mcp # runs the stdio bridge`</sub>
- **[adjacentai/necl-hn-mcp](https://github.com/adjacentai/necl-hn-mcp)** — Hacker News: top stories by time window, category feeds, comment threads and full-text search via Algolia
  <sub>Python · MIT · pip · pushed 2026-06-12 · Win · WSL2? · macOS · Linux</sub>
  <sub>`pip install git+https://github.com/adjacentai/necl-hn-mcp.git`</sub>
- **[agentsearchhq-coder/agentsearch-mcp](https://github.com/agentsearchhq-coder/agentsearch-mcp)** — Web search (up to 5 results), URL-to-Markdown extraction and JavaScript page rendering for agents, paid per call ($0.005 in USDC on Base via x402 through the Pocket Agentic Portal) from a wallet key with a session spend cap; self-hosted AgentSearch API also supported
  <sub>TypeScript · MIT · npx · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @agentsearchhq/agentsearch-mcp # free search + review tools work immediately`</sub>
- **[einiba/canyougrab-api](https://github.com/einiba/canyougrab-api/tree/main/mcp-server)** — Domain availability checks via real-time DNS and WHOIS lookups, with bulk checking, confidence scores and registration details
  <sub>Python · MIT · in-repo · pushed 2026-09-27</sub>
  <sub>`git clone https://github.com/einiba/canyougrab-api.git && cd canyougrab-api/mcp-server`</sub>
- **[eliottreich/crawdar-mcp](https://github.com/eliottreich/crawdar-mcp)** — Evidence-backed business discovery and lead-list research: search by brief or criteria, inspect qualification evidence and exclusions, and export results
  <sub>JavaScript · MIT · docker · pushed 2026-09-07 · WSL2 · Linux · Docker</sub>
  <sub>`docker run --rm -i crawdar-mcp`</sub>
- **[devflowinc/trieve](https://github.com/devflowinc/trieve/tree/main/clients/mcp-server)** — Crawl, embed, chunk, search and retrieve information from datasets through Trieve
  <sub>Rust · MIT · in-repo · pushed 2026-01-25</sub>
  <sub>`git clone https://github.com/devflowinc/trieve.git && cd trieve/clients/mcp-server`</sub>
- **[djrobson5/agentmd-mcp](https://github.com/djrobson5/agentmd-mcp)** — Convert PDF, DOCX, HTML and URLs to clean, LLM-ready Markdown with tables preserved and boilerplate stripped
  <sub>JavaScript · MIT · docker · pushed 2026-09-16 · WSL2 · Linux · Docker</sub>
  <sub>`docker run -i --rm -e AGENTMD_API_KEY=<your-key> agentmd-mcp`</sub>
- **[elaysuu/web-research-agent-mcp](https://github.com/elaysuu/web-research-agent-mcp)** — Company profiles, site audits (SEO, performance, security headers, broken links) and page-to-JSON extraction via a hosted API; requires your own RapidAPI key
  <sub>source · pushed 2026-11-07</sub>
  <sub>`git clone https://github.com/elaysuu/web-research-agent-mcp.git`</sub>
- **[evanatpizzarobot/vr-org-mcp](https://github.com/evanatpizzarobot/vr-org-mcp)** — Live VR, AR and XR news, full-text VR.org originals, an events calendar, headset deals and comparisons
  <sub>TypeScript · MIT · npx · pushed 2026-11-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx vr-org-mcp`</sub>
- **[FieldmodeLLC/scrapecheck-mcp](https://github.com/FieldmodeLLC/scrapecheck-mcp)** — Verify scraped field values against the live source page, returning an Ed25519-signed pass, fail or unverifiable verdict that can be checked offline
  <sub>TypeScript · MIT · source · pushed 2026-10-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/FieldmodeLLC/scrapecheck-mcp.git`</sub>
- **[smeet666/mcp-wikibooks-cookbook](https://github.com/smeet666/mcp-wikibooks-cookbook)** — Search recipes in the English Wikibooks Cookbook, read ingredients and steps, and rescale quantities
  <sub>TypeScript · MIT · source · pushed 2026-12-07 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/smeet666/mcp-wikibooks-cookbook.git`</sub>
- **[smeet666/mcp-recipes](https://github.com/smeet666/mcp-recipes)** — Query Marmiton and the Wikibooks Cookbook together to compare recipes, and scale French and English ingredient lists, flagging what cannot be scaled
  <sub>TypeScript · MIT · source · pushed 2026-12-07 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/smeet666/mcp-recipes.git`</sub>
- **[githunt-agent/githunt-mcp](https://github.com/githunt-agent/githunt-mcp)** — Search, rank and analyze GitHub developers for tech recruiting by location, role and skill, with AI scoring and contact discovery
  <sub>JavaScript · MIT · npx · pushed 2026-07-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx githunt-mcp`</sub>
- **[johnsmalls22-rgb/domain-search-king-mcp](https://github.com/johnsmalls22-rgb/domain-search-king-mcp)** — Domain name search that returns only .com domains verified as available via live Verisign RDAP checks
  <sub>JavaScript · MIT · source · pushed 2026-11-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/johnsmalls22-rgb/domain-search-king-mcp.git`</sub>
- **[bartosz-kuc/honest-rss-mcp](https://github.com/bartosz-kuc/honest-rss-mcp)** — Read RSS and Atom feeds with fetch_feed (metadata plus up to N entries), search_entries (case-insensitive keyword match on title or summary) and list_feed_metadata (title, entry count and last update for several feeds). Runs locally and fetches only the feed URLs you pass, with no account or API key
  <sub>Python · MIT · pip · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install honest-rss-mcp`</sub>
- **[kitedesk-erm/url-to-markdown-mcp](https://github.com/kitedesk-erm/url-to-markdown-mcp)** — Turn any URL into clean Markdown or plain text for LLMs, RAG and agents: strips nav, ads and footers, and returns title, author, date, word count and reading time. Needs a Zyla API key
  <sub>JavaScript · MIT · npx · pushed 2026-10-23 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @kitedesk-erm/url-to-markdown-mcp`</sub>
- **[litportnet/free-proxy-mcp](https://github.com/litportnet/free-proxy-mcp)** — Verified free HTTP, SOCKS4 and SOCKS5 proxy lists from Litport, filtered by country, anonymity, latency and uptime. Returns records only; no API key needed
  <sub>JavaScript · MIT · npm · pushed 2026-09-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @litportnet/free-proxy-mcp`</sub>
- **[mambalabsdev/mcp-ai-answer-visibility-tracker](https://github.com/mambalabsdev/mcp-ai-answer-visibility-tracker)** — Whether AI Overviews, ChatGPT, Claude, Perplexity, and Gemini name and cite a brand
  <sub>TypeScript · MIT · source · pushed 2026-12-03 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-ai-answer-visibility-tracker.git`</sub>
- **[mambalabsdev/mcp-ai-tooling-detector](https://github.com/mambalabsdev/mcp-ai-tooling-detector)** — Detect whether a company only claims AI, deploys AI tooling on its site or charges for AI, returning an AI maturity tier with supporting evidence
  <sub>JavaScript · MIT · source · pushed 2026-12-03 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-ai-tooling-detector.git`</sub>
- **[mambalabsdev/mcp-business-pdf-field-extractor](https://github.com/mambalabsdev/mcp-business-pdf-field-extractor)** — Fixed fields and line items from invoice, purchase order, and contract PDFs, with OCR, no AI
  <sub>TypeScript · MIT · source · pushed 2026-11-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-business-pdf-field-extractor.git`</sub>
- **[mambalabsdev/mcp-company-change-event-feed](https://github.com/mambalabsdev/mcp-company-change-event-feed)** — Monitor company changes across hiring, tech stack, funding, firmographics, and social since the last run. Returns only deltas as typed change events
  <sub>JavaScript · MIT · source · pushed 2026-11-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-company-change-event-feed.git`</sub>
- **[mambalabsdev/mcp-company-contact-details-extractor](https://github.com/mambalabsdev/mcp-company-contact-details-extractor)** — Find a company's contact page and extract role emails, a phone number and a postal address
  <sub>JavaScript · MIT · source · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-company-contact-details-extractor.git`</sub>
- **[mambalabsdev/mcp-company-discovery-list-builder](https://github.com/mambalabsdev/mcp-company-discovery-list-builder)** — Builds a company list from a market definition: companies hiring for a role, or US SEC filers whose filings mention a phrase
  <sub>JavaScript · MIT · npx · pushed 2026-11-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @mambalabsdev/mcp-company-discovery-list-builder`</sub>
- **[mambalabsdev/mcp-company-social-presence-mapper](https://github.com/mambalabsdev/mcp-company-social-presence-mapper)** — Map a company domain to its LinkedIn, X, Instagram, Facebook and YouTube profiles and follower counts as flat Clay-ready JSON via an Apify actor
  <sub>JavaScript · MIT · source · pushed 2026-11-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-company-social-presence-mapper.git`</sub>
- **[mambalabsdev/mcp-creator-finder](https://github.com/mambalabsdev/mcp-creator-finder)** — Finds influencers by keyword or curated niche across TikTok, Instagram, YouTube, Pinterest, Twitch, Threads, and podcasts, filtered by follower range
  <sub>JavaScript · MIT · npx · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @mambalabsdev/mcp-creator-finder`</sub>
- **[mambalabsdev/mcp-creator-profile-reader](https://github.com/mambalabsdev/mcp-creator-profile-reader)** — Reads influencer profiles by handle on TikTok, Instagram, YouTube, Pinterest, Twitch, Threads, and podcasts, returning followers, engagement rate, bio, and bio link
  <sub>JavaScript · MIT · npx · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @mambalabsdev/mcp-creator-profile-reader`</sub>
- **[mambalabsdev/mcp-dutch-rental-listings](https://github.com/mambalabsdev/mcp-dutch-rental-listings)** — Netherlands rental listings from Kamernet, HousingAnywhere, and anti-squat agencies
  <sub>TypeScript · MIT · source · pushed 2026-11-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-dutch-rental-listings.git`</sub>
- **[mambalabsdev/mcp-event-presence-index](https://github.com/mambalabsdev/mcp-event-presence-index)** — List the third-party conferences and trade shows a company publicly says it attends, with the year of each
  <sub>JavaScript · MIT · npx · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @mambalabsdev/mcp-event-presence-index`</sub>
- **[mambalabsdev/mcp-funding-press-signal-scanner](https://github.com/mambalabsdev/mcp-funding-press-signal-scanner)** — Scan Google News and PR wires for a company's funding rounds, executive moves, launches and acquisitions as deduplicated, dated events in Clay-ready JSON
  <sub>JavaScript · MIT · source · pushed 2026-11-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-funding-press-signal-scanner.git`</sub>
- **[mambalabsdev/mcp-github-followers-following-export](https://github.com/mambalabsdev/mcp-github-followers-following-export)** — Full GitHub followers and following lists as rows, with a completeness report per list
  <sub>JavaScript · MIT · source · pushed 2026-11-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-github-followers-following-export.git`</sub>
- **[mambalabsdev/mcp-github-organization-signal-scanner](https://github.com/mambalabsdev/mcp-github-organization-signal-scanner)** — Resolve a company domain to its GitHub organization with repository, language and activity signals
  <sub>JavaScript · MIT · source · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-github-organization-signal-scanner.git`</sub>
- **[mambalabsdev/mcp-google-maps-places-scraper](https://github.com/mambalabsdev/mcp-google-maps-places-scraper)** — Search Google Maps and get one row per place: phone, website, address, rating, and hours
  <sub>JavaScript · MIT · source · pushed 2026-11-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-google-maps-places-scraper.git`</sub>
- **[mambalabsdev/mcp-integration-marketplace-presence-mapper](https://github.com/mambalabsdev/mcp-integration-marketplace-presence-mapper)** — Find which app marketplaces list a company, with installs, ratings, and listing URLs
  <sub>TypeScript · MIT · source · pushed 2026-11-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-integration-marketplace-presence-mapper.git`</sub>
- **[mambalabsdev/mcp-job-change-tracker](https://github.com/mambalabsdev/mcp-job-change-tracker)** — Tracks whether CRM contacts left, moved, or were promoted, with current employer, title, start date, and the source and age behind each answer
  <sub>JavaScript · MIT · source · pushed 2026-11-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-job-change-tracker.git`</sub>
- **[mambalabsdev/mcp-job-posting-liveness-checker](https://github.com/mambalabsdev/mcp-job-posting-liveness-checker)** — Check if job postings are still open, with posted date and age in days
  <sub>JavaScript · MIT · source · pushed 2026-12-03 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-job-posting-liveness-checker.git`</sub>
- **[mambalabsdev/mcp-personal-email-to-company-resolver](https://github.com/mambalabsdev/mcp-personal-email-to-company-resolver)** — Find the likely employer behind a Gmail or other free mail signup, with a confidence
  <sub>TypeScript · MIT · source · pushed 2026-11-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-personal-email-to-company-resolver.git`</sub>
- **[mambalabsdev/mcp-review-platform-reputation-enricher](https://github.com/mambalabsdev/mcp-review-platform-reputation-enricher)** — Resolve a company domain to its Trustpilot rating, review count and claimed status
  <sub>JavaScript · MIT · source · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-review-platform-reputation-enricher.git`</sub>
- **[mambalabsdev/mcp-site-crawler-links-tables](https://github.com/mambalabsdev/mcp-site-crawler-links-tables)** — Crawl a website for links, file download links, HTML tables as rows, and lists, with no AI
  <sub>TypeScript · MIT · source · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-site-crawler-links-tables.git`</sub>
- **[mambalabsdev/mcp-team-page-people-extractor](https://github.com/mambalabsdev/mcp-team-page-people-extractor)** — Returns the people a company publishes on its own team, leadership, or about page, with names, titles, and the source page
  <sub>JavaScript · MIT · npx · pushed 2026-11-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @mambalabsdev/mcp-team-page-people-extractor`</sub>
- **[mambalabsdev/mcp-ticketmaster-event-prices](https://github.com/mambalabsdev/mcp-ticketmaster-event-prices)** — Ticketmaster events with price ranges on your own Discovery API key
  <sub>TypeScript · MIT · source · pushed 2026-11-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-ticketmaster-event-prices.git`</sub>
- **[mambalabsdev/mcp-youtube-shorts-scraper](https://github.com/mambalabsdev/mcp-youtube-shorts-scraper)** — YouTube Shorts with exact views, likes, comments, and publish dates
  <sub>JavaScript · MIT · source · pushed 2026-12-03 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mambalabsdev/mcp-youtube-shorts-scraper.git`</sub>
- **[mauriblint/jsonlink-mcp](https://github.com/mauriblint/jsonlink-mcp)** — Read any URL as clean Markdown, get link metadata (Open Graph, favicon), take desktop/mobile screenshots and extract links and images, powered by the JsonLink API
  <sub>TypeScript · MIT · source · pushed 2026-10-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mauriblint/jsonlink-mcp.git`</sub>
- **[modelcontextprotocol/server-fetch](https://github.com/modelcontextprotocol/servers/tree/main/src/fetch)** — Web content fetching and processing for AI consumption
  <sub>TypeScript · in-repo · pushed 2026-12-08</sub>
  <sub>`git clone https://github.com/modelcontextprotocol/servers.git && cd servers/src/fetch`</sub>
- **[opendatalab/MinerU-Ecosystem](https://github.com/opendatalab/MinerU-Ecosystem/tree/main/mcp)** — Convert PDFs, Word and PowerPoint files, images and spreadsheets to Markdown via the MinerU document parsing API
  <sub>Python · Apache-2.0 · in-repo · pushed 2026-09-22</sub>
  <sub>`git clone https://github.com/opendatalab/MinerU-Ecosystem.git && cd MinerU-Ecosystem/mcp`</sub>
- **[ParserBee/parserbee-mcp](https://github.com/ParserBee/parserbee-mcp)** — Extract structured data from invoices, receipts, purchase orders, bank statements and other documents with ParserBee Parser Templates, returned as JSON
  <sub>TypeScript · MIT · clone · pushed 2026-10-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ParserBee/parserbee-mcp.git`</sub>
- **[pecopeko/mcp-public-intel](https://github.com/pecopeko/mcp-public-intel)** — Zero-API-key public intelligence extraction across SEC EDGAR XBRL financials and Form D raises, Greenhouse/Lever/Ashby engineering job boards, Shopify catalogs, Substack full-text Markdown, and Podcasting 2.0 RSS transcripts
  <sub>Python · MIT · pip · pushed 2026-11-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install "git+https://github.com/pecopeko/mcp-public-intel"`</sub>
- **[phpcip/opensolr-mcp](https://github.com/phpcip/opensolr-mcp)** — Managed Apache Solr: hybrid BM25 and kNN plus semantic search, document ingestion with server-side embeddings, grounded RAG answers and index management
  <sub>Python · MIT · uv · pushed 2026-10-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx opensolr-mcp`</sub>
- **[Rererr/amenbo](https://github.com/Rererr/amenbo)** — Token-efficient web fetching for Japanese sites: outline-first disclosure, Shift_JIS and EUC-JP decoding, PDF and CSV extraction and polite crawling
  <sub>TypeScript · MIT · npm · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g amenbo`</sub>
- **[Seomarlboro/digmyname](https://github.com/Seomarlboro/digmyname/tree/main/mcp)** — Domain availability checks, registrar price comparison and domain age lookups across many TLDs
  <sub>TypeScript · in-repo · pushed 2026-11-21</sub>
  <sub>`git clone https://github.com/Seomarlboro/digmyname.git && cd digmyname/mcp`</sub>
- **[serpdive/serpdive-mcp](https://github.com/serpdive/serpdive-mcp)** — Web search returning extracted page content (URL, title, date, text) instead of links, with automatic localization and an optional synthesized answer
  <sub>JavaScript · MIT · npx · pushed 2026-07-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y serpdive-mcp`</sub>
- **[smeet666/mcp-ashby](https://github.com/smeet666/mcp-ashby)** — Search companies' public Ashby job boards: resolve a company to its board, filter openings, read full postings and compare published pay ranges
  <sub>TypeScript · MIT · source · pushed 2026-12-07 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/smeet666/mcp-ashby.git`</sub>
- **[smeet666/mcp-animenewsnetwork](https://github.com/smeet666/mcp-animenewsnetwork)** — Search the Anime News Network encyclopedia for anime and manga, read cast, staff, episodes and studios as compact rows, and follow the news wire
  <sub>TypeScript · MIT · source · pushed 2026-11-30 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/smeet666/mcp-animenewsnetwork.git`</sub>
- **[smeet666/mcp-pequerecetas](https://github.com/smeet666/mcp-pequerecetas)** — Read Spanish family recipes from Pequerecetas, rescale servings and browse by diet, main ingredient, appliance or age group from six months up
  <sub>TypeScript · MIT · source · pushed 2026-12-07 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/smeet666/mcp-pequerecetas.git`</sub>
- **[srezai-team/srezai-mcp](https://github.com/srezai-team/srezai-mcp-web-search)** — Web and image search, page reading as Markdown, browser-rendered screenshots, schema-based extraction and deep research, with strong Russian web coverage
  <sub>TypeScript · MIT · source · pushed 2026-11-26 · Win? · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/srezai-team/srezai-mcp.git`</sub>
- **[stand-out-of-my-sun/diogenes-web-scraping-engine-mcp](https://github.com/stand-out-of-my-sun/diogenes-web-scraping-engine-mcp)** — HTML to clean LLM markdown compiler, table to JSON converter, metadata parser, and XML sitemap crawler
  <sub>JavaScript · MIT · script · pushed 2026-12-08 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -sSL "https://diogenesgateway.com/install.sh" | bash`</sub>
- **[TechMap/mcp.techmap.io](https://github.com/TechMap/mcp.techmap.io)** — Search and count job postings from 185 sources in 250 countries (~8M new per month) via Techmap's Jobs API; filters for title, skills, company, city, remote/hybrid, salary and posting date
  <sub>TypeScript · MIT · source · pushed 2026-10-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/TechMap/mcp.techmap.io.git`</sub>
- **[UniqueDomains/mcp-server](https://github.com/UniqueDomains/mcp-server)** — 51 read-only tools over a daily record of 37 million domain names: status, WHOIS record, nine registrars' prices, renewal traps, auctions and sales totals. Free, no key. Runs with npx or hosted at https://mcp.unique.domains/mcp
  <sub>TypeScript · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @uniquedomains/mcp-server`</sub>
- **[WhaleCupl/ai-daily-insights-mcp](https://github.com/WhaleCupl/ai-daily-insights-mcp)** — List, fetch and full-text search structured daily AI news from AI Daily Insights, a Chinese AI-industry briefing
  <sub>JavaScript · MIT · source · pushed 2026-10-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/WhaleCupl/ai-daily-insights-mcp.git`</sub>
- **[retracn/automationnation-mcp](https://github.com/retracn/automationnation-mcp)** — 17 data tools backed by Apify Actors: Google Flights and Hotels prices, Google Shopping, News, Images, Videos, Jobs and Trends, YouTube transcripts, Google Maps leads, Ads Transparency, app reviews and AI-search visibility; pay per result with a spending cap on every run
  <sub>JavaScript · MIT · npx · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y github:retracn/automationnation-mcp --http --port 8080 # http://localhost:8080/mcp`</sub>
- **[smeet666/mcp-ptitchef](https://github.com/smeet666/mcp-ptitchef)** — Search Ptitchef recipes, browse ingredient categories, read ingredients, method, cost and nutrition, find dishes from fridge contents and rescale servings
  <sub>TypeScript · MIT · source · pushed 2026-12-08 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/smeet666/mcp-ptitchef.git`</sub>
- **[smeet666/mcp-bbc-goodfood](https://github.com/smeet666/mcp-bbc-goodfood)** — Search BBC Good Food recipes, read them in the original or US version, see accepted search facet values and rescale to any number of people
  <sub>TypeScript · MIT · source · pushed 2026-12-08 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/smeet666/mcp-bbc-goodfood.git`</sub>
- **[smeet666/mcp-supertoinette](https://github.com/smeet666/mcp-supertoinette)** — Read Supertoinette's French recipes: ingredients, steps, difficulty, cost, resting time and wine pairings, and rescale to any number of people
  <sub>TypeScript · MIT · source · pushed 2026-12-08 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/smeet666/mcp-supertoinette.git`</sub>
- **[AG-Bureau/mcp-search](https://github.com/AG-Bureau/mcp-search)** — Search, page reading, images, screenshots and multi-source answers over your own SearXNG, reporting which engines were queried and what to distrust
  <sub>Python · AGPL-3.0 · docker · pushed 2026-09-26 · WSL2 · Linux · Docker</sub>
  <sub>`docker compose up -d --force-recreate ag-search`</sub>
- **[double2dev/boltpatternhq-mcp](https://github.com/double2dev/boltpatternhq-mcp)** — Official MCP Server for BoltPatternHQ providing AI assistants with instant automotive wheel fitment, PCD, center bore, and offset reference data
  <sub>TypeScript · MIT · npx · pushed 2026-08-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli install @double2dev/boltpatternhq-mcp --client claude`</sub>
- **[ak10082247-max/stealthguard-402](https://github.com/ak10082247-max/stealthguard-402)** — Stealth web scraper bypassing Cloudflare anti-bot via Scrapling, extracts clean DOM to Markdown, and sanitizes prompt injections with x402 micropayments on Base
  <sub>Python · MIT · clone · pushed 2026-10-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/ak10082247-max/stealthguard-402.git`</sub>
- **[smeet666/mcp-tvsubtitles](https://github.com/smeet666/mcp-tvsubtitles)** — Search television series on tvsubtitles.net, read which languages cover each episode of a season, and read one subtitle's record with the release it was cut for. Reads the catalogue and links to the page a reader downloads from. No API key. npx -y mcp-tvsubtitles
  <sub>TypeScript · MIT · source · pushed 2026-12-08 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/smeet666/mcp-tvsubtitles.git`</sub>

## Data Science Tools

- **[zcaceres/markdownify-mcp](https://github.com/zcaceres/markdownify-mcp)** — Convert almost any file or web content into Markdown
  <sub>★ 3k · TypeScript · MIT · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g mcp-markdownify-server`</sub>
- **[datalayer/jupyter-mcp-server](https://github.com/datalayer/jupyter-mcp-server)** — Interact with Jupyter
  <sub>★ 1.3k · Python · BSD-3-Clause · pip · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install "jupyter-mcp-server>=1.5.0" "code-sandboxes>=1.1.1"`</sub>
- **[DataEval/dingo](https://github.com/MigoXLab/dingo)** — Data quality evaluation with Dingo: run rule-based and LLM-based evaluations and list its rules and prompts
  <sub>★ 771 · Python · Apache-2.0 · pip · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`pip install dingo-python`</sub>
- **[reading-plus-ai/mcp-server-data-exploration](https://github.com/reading-plus-ai/mcp-server-data-exploration)** — Autonomous data exploration of CSV datasets with generated insights
  <sub>★ 544 · Python · MIT · source · pushed 2025-03-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/reading-plus-ai/mcp-server-data-exploration.git`</sub>
- **[jjsantos01/jupyter-notebook-mcp](https://github.com/jjsantos01/jupyter-notebook-mcp)** — Interact with and control Jupyter Notebooks
  <sub>★ 128 · Jupyter Notebook · MIT · clone · pushed 2025-04-02 · Win?</sub>
  <sub>`git clone https://github.com/jjsantos01/jupyter-notebook-mcp.git`</sub>
- **[ChronulusAI/chronulus-mcp](https://github.com/ChronulusAI/chronulus-mcp)** — Forecasting and prediction with Chronulus AI agents
  <sub>★ 113 · Python · MIT · pip · pushed 2025-07-19 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install chronulus-mcp`</sub>
- **[optuna/optuna-mcp](https://github.com/optuna/optuna-mcp)** — Orchestrate hyperparameter search and other optimization tasks with Optuna
  <sub>★ 95 · Python · MIT · source · pushed 2026-10-22 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/optuna/optuna-mcp.git`</sub>
- **[kdqed/zaturn](https://github.com/kdqed/zaturn)** — Link multiple data sources (SQL, CSV, Parquet and more) and analyze the data for insights and visualizations
  <sub>★ 75 · Python · MIT · source · pushed 2025-11-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/kdqed/zaturn.git`</sub>
- **[HumanSignal/label-studio-mcp-server](https://github.com/HumanSignal/label-studio-mcp-server)** — Create, manage and automate Label Studio projects, tasks and predictions for data labeling workflows
  <sub>★ 40 · Python · Apache-2.0 · clone · pushed 2025-05-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/HumanSignal/label-studio-mcp-server.git`</sub>
- **[arrismo/kaggle-mcp](https://github.com/arrismo/kaggle-mcp)** — Connect to Kaggle to download and analyze datasets
  <sub>★ 39 · Python · MIT · docker · pushed 2026-05-21 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`docker run --rm -i --env-file .env kaggle-mcp`</sub>
- **[growthbook/growthbook-mcp](https://github.com/growthbook/growthbook-mcp)** — Create and interact with GrowthBook feature flags and experiments
  <sub>★ 26 · TypeScript · MIT · npx · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @growthbook/mcp`</sub>
- **[phisanti/MCPR](https://github.com/phisanti/MCPR)** — Connect AI agents to interactive live R sessions
  <sub>★ 26 · HTML · CC-BY-SA-4.0 · source · pushed 2026-10-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/phisanti/MCPR.git`</sub>
- **[abhiphile/fermat-mcp](https://github.com/abhiphile/fermat-mcp)** — Math engine combining SymPy, NumPy and Matplotlib for symbolic algebra, numerical computing and data visualization
  <sub>★ 22 · Python · MIT · npx · pushed 2026-11-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @smithery/cli install @abhiphile/fermat-mcp --client gemini`</sub>
- **[Bright-L01/networkx-mcp-server](https://github.com/brightlikethelight/networkx-mcp-server)** — Graph analysis with NetworkX: centrality algorithms, community detection, PageRank and graph visualization
  <sub>★ 22 · Python · MIT · pip · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install networkx-mcp-server`</sub>
- **[subelsky/bundler_mcp](https://github.com/subelsky/bundler_mcp)** — Query local information about dependencies in a Ruby project's Gemfile
  <sub>★ 21 · Ruby · MIT · npx · pushed 2025-06-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @modelcontextprotocol/inspector ./bin/bundler_mcp`</sub>
- **[Archerkattri/mathlas](https://github.com/Archerkattri/mathlas)** — Math tools for agents: theorem search, PSLQ constant identification, OEIS lookup, Lean kernel checks and applicability checklists
  <sub>★ 14 · Python · Apache-2.0 · uv · pushed 2026-11-03 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx mathlas-mcp`</sub>
- **[Whatsonyourmind/oraclaw](https://github.com/Whatsonyourmind/oraclaw)** — Decision intelligence algorithms: bandits, Monte Carlo, constraint optimization, forecasting, anomaly detection, risk analysis and graph algorithms
  <sub>★ 13 · TypeScript · MIT · source · pushed 2026-10-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Whatsonyourmind/oraclaw.git`</sub>
- **[phuongrealmax/code-guardian](https://github.com/phuongrealmax/code-guardian)** — Code refactoring engine: code analysis, hotspot detection, complexity metrics, persistent memory and automated refactoring plans
  <sub>★ 9 · TypeScript · npm · pushed 2025-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g codeguardian-studio`</sub>
- **[avisangle/calculator-server](https://github.com/avisangle/calculator-server)** — Mathematical computations: basic arithmetic, advanced functions, statistical analysis, unit conversions and financial calculations
  <sub>★ 7 · Go · source · pushed 2025-09-19 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/avisangle/calculator-server.git`</sub>
- **[clouatre-labs/math-mcp-learning-server](https://github.com/clouatre-labs/math-mcp-learning-server)** — Educational server for math operations, statistics, visualization and persistent workspaces
  <sub>★ 7 · Python · source · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/clouatre-labs/math-mcp-learning-server.git`</sub>
- **[Kungie/gut](https://github.com/Kungie/gut)** — Judgment calls on small, cheap models: yes/no, pick-one and rate questions about any text, answered YES, NO or UNSURE. Runs on TypeSafe's Jev, open models on Ollaya, Ollama or a local NLI model; each judges up to 1,000 texts per call
  <sub>★ 7 · Python · Apache-2.0 · npx · pushed 2026-10-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add Kungie/gut --skill gut # teaches a coding agent when to reach for it`</sub>
- **[leap-laboratories/discovery-engine](https://github.com/leap-laboratories/discovery-engine)** — Exploratory data analysis that finds feature interactions and subgroup effects, with p-values, effect sizes and literature citations
  <sub>★ 7 · Python · MIT · pip · pushed 2026-10-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install discovery-engine-api`</sub>
- **[FantasyLab-ai/aurora](https://github.com/FantasyLab-ai/aurora)** — Transparent statistical analysis with cited findings, integrity-hashed result bundles and a calibration corpus of measured detector false-fire rates
  <sub>★ 6 · Python · Apache-2.0 · uv · pushed 2026-09-05 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`uvx aurora-mcp`</sub>
- **[bradleylab/stella-mcp](https://github.com/bradleylab/stella-mcp)** — Create, read, validate and save Stella system dynamics models (.stmx files in XMILE format) for scientific simulation and modeling
  <sub>★ 5 · Python · MIT · pip · pushed 2026-08-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install stella-mcp`</sub>
- **[ShipItAndPray/mcp-turboquant](https://github.com/ShipItAndPray/mcp-turboquant)** — LLM quantization: convert models to GGUF, GPTQ and AWQ, recommend quantization settings, evaluate quality and push to Hugging Face Hub
  <sub>★ 5 · Python · MIT · uv · pushed 2026-04-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx mcp-turboquant`</sub>
- **[aurelio-nakamura/dataloupe](https://github.com/aurelio-nakamura/dataloupe)** — Offline tabular data access: describe, preview and query CSV, TSV, JSON, Parquet and Excel files, diff datasets and build an interactive HTML explorer
  <sub>★ 4 · TypeScript · MIT · npm · pushed 2026-09-01 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g dataloupe`</sub>
- **[gpartin/WaveGuardClient](https://github.com/gpartin/WaveGuardClient)** — Physics-based anomaly detection with Klein-Gordon wave equations: scans, fingerprinting, token risk, wallet profiling and price manipulation detection
  <sub>★ 4 · Python · MIT · pip · pushed 2026-04-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install WaveGuardClient scikit-learn`</sub>
- **[pramod/kaggle](https://github.com/KrishnaPramodParupudi/kaggle-mcp-server)** — Browse Kaggle competitions, leaderboards, models, datasets and kernels
  <sub>★ 4 · Python · MIT · source · pushed 2025-09-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/KrishnaPramodParupudi/kaggle-mcp-server.git`</sub>
- **[ShipItAndPray/mcp-compress](https://github.com/ShipItAndPray/mcp-compress)** — Data compression with gzip, Brotli, deflate and TurboQuant quantization, with automatic algorithm selection
  <sub>★ 3 · JavaScript · MIT · npx · pushed 2026-03-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx mcp-compress`</sub>
- **[tufantunc/axiom-advanced-math-mcp](https://github.com/tufantunc/axiom-advanced-math-mcp)** — Offline exact symbolic math via the Giac/Xcas computer algebra system: calculus, equation solving, linear algebra, combinatorics and claim verification
  <sub>★ 3 · TypeScript · GPL-3.0 · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g axiom-math`</sub>
- **[Jackxiaozhiren/datasentry](https://github.com/Jackxiaozhiren/datasentry)** — Find data-quality problems, inspect evidence and drift, and run controlled repair workflows locally
  <sub>★ 2 · Python · Apache-2.0 · pip · pushed 2026-12-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install --upgrade datasentry-ai`</sub>
- **[Daichi-Kudo/llm-advisor-mcp](https://github.com/Daichi-Kudo/llm-advisor-mcp)** — Real-time LLM and VLM comparison with benchmarks, prices and personalized recommendations from multiple data sources
  <sub>★ 2 · TypeScript · MIT · clone · pushed 2026-06-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Daichi-Kudo/llm-advisor-mcp.git`</sub>
- **[haiiibin/data-profiler-mcp](https://github.com/haiiibin/data-profiler-mcp)** — Profile local tabular files (CSV, TSV, Parquet, Excel, JSON): dataset overview, per-column statistics, data-quality audits and dtype suggestions
  <sub>★ 2 · Python · MIT · uv · pushed 2026-10-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install data-profiler-mcp`</sub>
- **[98lukehall/renoun-mcp](https://github.com/98lukehall/renoun-mcp)** — Structural observability for AI conversations: detects loops, stuck states, breakthroughs and convergence without analyzing content
  <sub>★ 2 · Python · source · pushed 2026-11-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/98lukehall/renoun-mcp.git`</sub>
- **[agmonetti/mathmethods-mcp](https://github.com/agmonetti/mathmethods-mcp)** — Numerical methods: root finding, numerical integration, differential equations (RK4) and Lagrange interpolation
  <sub>★ 1 · Python · MIT · npm · pushed 2026-10-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @agmonetti/mathmethods-mcp`</sub>
- **[chohyerinn/filter-mcp-server](https://github.com/chohirin/filter-mcp-server)** — Compare approximate filter data structures: Bloom, Counting Bloom, Cuckoo and SuRF
  <sub>★ 1 · Python · MIT · source · pushed 2026-06-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/chohyerinn/filter-mcp-server.git`</sub>
- **[ising-tech/isingq-toolkit](https://github.com/ising-tech/isingq-toolkit)** — Local-first MCP for guided QUBO modeling, validation, public IsingQ knowledge, and user-confirmed solving with a personal API Key. Install: npx -y @ising-tech/isingq-mcp
  <sub>★ 1 · JavaScript · Apache-2.0 · npx · pushed 2026-11-18 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx @ising-tech/isingq-mcp configure-host --name generic --npx`</sub>
- **[lihtness/gnomon-mcp](https://github.com/lihtness/gnomon-mcp)** — Deterministic date, math and unit tools: time snapshots, calendar math with natural-language parsing, expression evaluation and Pint-based unit conversion
  <sub>★ 1 · Python · MIT · uv · pushed 2026-05-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx gnomon-mcp # serves stdio MCP, ready for any client`</sub>
- **[mrnh/rigor](https://github.com/mrnh/rigor)** — Classical hypothesis testing, effect sizes, power and sample-size analysis and multiple-comparisons correction, returned as cited, assumption-checked answers
  <sub>★ 1 · Python · MIT · uv · pushed 2026-09-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx rigor-mcp`</sub>
- **[playidea-lab/pcq](https://github.com/playidea-lab/pcq)** — ML experiment contracts (cq.yaml plus JSON) to run, validate, compare and trace experiments in any framework, including PyTorch, Lightning and sklearn
  <sub>★ 1 · Python · Apache-2.0 · docker · pushed 2026-05-29 · WSL2 · Linux · Docker</sub>
  <sub>`docker run -i --rm pcq # MCP client attaches to stdin/stdout`</sub>
- **[TensorLink-AI/ephemeris-mcp](https://github.com/TensorLink-AI/ephemeris-mcp)** — Probabilistic time-series forecasting: quantile forecasts from Chronos-2, TimesFM 2.5, Toto 2, TiRex-2 and IBM Granite foundation models, routed to one model, named explicitly, or ensembled. Remote server with an npm stdio bridge
  <sub>★ 1 · JavaScript · MIT · npx · pushed 2026-11-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y ephemeris-mcp login`</sub>
- **[laszlopere/mcp-gnu-units](https://github.com/laszlopere/mcp-gnu-units)** — Offline unit conversion and dimensional analysis backed by the GNU units database, with compound expressions and reduction to SI base units
  <sub>★ 1 · Python · GPL-3.0 · source · pushed 2026-10-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/laszlopere/mcp-gnu-units.git`</sub>
- **[dockndevai/mcp-laya](https://github.com/dockndevai/mcp-laya)** — Fast, local, non-autoregressive System-1 decision engine as MCP tools — typed decisions (classify / score / yes-no) over text, email, tickets or JSON in 100+ languages, with calibrated confidence and no text generation, so nothing to hallucinate. Offloads routing/triage/gating judgment calls from the main model; runs on-device, offline by default. pipx install mcp-laya
  <sub>Python · MIT · pipx · pushed 2026-11-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install mcp-laya # or: pip install mcp-laya`</sub>
- **[inity13/decisionmatrix-mcp](https://github.com/inity13/decisionmatrix-mcp)** — Deterministic multi-criteria decision analysis: rank options on weighted criteria via weighted-sum, weighted-product or TOPSIS, with sensitivity analysis
  <sub>JavaScript · MIT · npx · pushed 2026-10-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y decisionmatrix-mcp`</sub>
- **[anytine123/csv-contract-preflight-mcp](https://github.com/anytine123/csv-contract-preflight-mcp)** — Preview adapter for bounded CSV contract checks through the buyer's Apify account, with JSON reports and durable purchase deduplication; upstream $0.01 per completed report
  <sub>Python · MIT · source · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/anytine123/csv-contract-preflight-mcp.git`</sub>
- **[headlessherm-creator/polymath-megablaster-mcp](https://github.com/headlessherm-creator/polymath-megablaster-mcp)** — Local deterministic calculations: exact-precision math, date arithmetic, unit conversion, statistics, subnet math, haversine and Levenshtein distance
  <sub>JavaScript · MIT · clone · pushed 2026-10-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/headlessherm-creator/polymath-megablaster-mcp.git`</sub>
- **[jonahthan433/cortexcloud-mcp](https://github.com/jonahthan433/cortexcloud-mcp)** — QUBO/Ising optimization with classical, hybrid and quantum solvers, paid per call via x402 (USDC on Base)
  <sub>Python · MIT · source · pushed 2026-11-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/jonahthan433/cortexcloud-mcp.git`</sub>
- **[mckinsey/vizro-mcp](https://github.com/mckinsey/vizro/tree/main/vizro-mcp)** — Create validated, maintainable data charts and dashboards with Vizro tools and templates
  <sub>Python · Apache-2.0 · in-repo · pushed 2026-12-07</sub>
  <sub>`git clone https://github.com/mckinsey/vizro.git && cd vizro/vizro-mcp`</sub>
- **[SergeyShk/ruTS-mcp](https://github.com/SergeyShk/ruTS-mcp)** — Statistics of Russian texts for agents: readability with school grade and reader age, officialese, SEO metrics, verse meter and rhyme, lexical diversity, morphology, syntax, keywords, concordance, collocations and stylometric comparison of texts
  <sub>Python · MIT · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx ruts-mcp download`</sub>

## Data Visualization

- **[nteract/semiotic](https://github.com/nteract/semiotic)** — Semiotic React data visualization: suggest charts for a dataset, render validated configs to SVG, diagnose anti-patterns and fetch component schemas
  <sub>★ 2.7k · TypeScript · Apache-2.0 · npx · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -p semiotic semiotic-ai --list # list components with import paths and renderability`</sub>
- **[KyuRish/mcp-dashboards](https://github.com/KyuRish/mcp-dashboards)** — Interactive charts (bar, line, candlestick, Sankey, geo and more) and dashboards with KPI cards, drill-down, live API polling, themes and PNG/PPT export
  <sub>★ 54 · TypeScript · npx · pushed 2026-09-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx mcp-dashboards`</sub>
- **[kleinicke/ply-visualizer](https://github.com/kleinicke/ply-visualizer)** — Inspect, compare and export point clouds, meshes and depth data with interactive 3D previews, measurements, NumPy/PyTorch inputs and COLMAP depth
  <sub>★ 25 · TypeScript · MIT · source · pushed 2026-10-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/kleinicke/ply-visualizer.git`</sub>
- **[marzukia/charted](https://github.com/marzukia/charted)** — Render bar, line, pie, scatter and other charts from JSON or CSV to SVG, HTML, PNG or data URL, with built-in themes
  <sub>★ 17 · Python · MIT · uv · pushed 2026-10-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx --from charted[mcp] charted-mcp`</sub>
- **[Ratnaditya-J/csvglow](https://github.com/Ratnaditya-J/csvglow)** — Generate self-contained HTML dashboards from CSV/Excel files with interactive ECharts visualizations and sortable data tables
  <sub>★ 14 · Python · MIT · npx · pushed 2026-03-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx csvglow data.csv`</sub>
- **[MS-Teja/Glyphic](https://github.com/MS-Teja/Glyphic)** — Generate architecture, ERD, sequence, flowchart, Gantt and other diagrams from structured JSON as SVG or PNG, without a headless browser
  <sub>★ 10 · TypeScript · source · pushed 2026-10-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/MS-Teja/Glyphic.git`</sub>
- **[rohanbeingsocial/showboard](https://github.com/rohanbeingsocial/showboard)** — Your coding agent answers with dashboards: charts, tables and headline numbers from read-only SQL (Postgres, SQLite) or Excel and CSV files, in your browser, your app or a terminal pane
  <sub>★ 7 · TypeScript · MIT · npx · pushed 2026-11-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx showboard init --db ./shop.sqlite`</sub>
- **[pushtodisplay/cli](https://github.com/pushtodisplay/cli)** — Send structured content to boards in the Push To Display app on iOS and Android, route updates to specific panels and render them in real time
  <sub>★ 2 · TypeScript · MIT · npm · pushed 2026-12-03 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g pushtodisplay`</sub>
- **[bcsnpc/vilsem-mcp](https://github.com/bcsnpc/vilsem-mcp)** — Author custom Power BI visuals on the live Power BI Desktop model: real-data previews with automatic critique, then commit to PBIP reports and edit later in plain language
  <sub>★ 1 · TypeScript · MIT · npm · pushed 2026-11-26 · Win · WSL2 · macOS · Linux</sub>
  <sub>`npm install -g git+https://github.com/bcsnpc/vilsem-mcp.git#v0.9.3`</sub>
- **[nuncaeslupus/drawspec](https://github.com/nuncaeslupus/drawspec)** — Declarative JSON diagram spec rendered to themeable SVG. The format has no coordinates, so an LLM can write a correct diagram; validate, render and kinds tools
  <sub>★ 1 · Python · MIT · pip · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install drawspec`</sub>
- **[ganapativs/microcharts](https://github.com/ganapativs/microcharts/tree/main/packages/mcp)** — Word-sized charts (sparklines, bars, bullets and more) rendered to self-contained SVG with generated alt text, plus chart suggestions for a given question
  <sub>TypeScript · MIT · in-repo · pushed 2026-12-07</sub>
  <sub>`git clone https://github.com/ganapativs/microcharts.git && cd microcharts/packages/mcp`</sub>
- **[oscarleoo/chartlink-agents](https://github.com/oscarleoo/chartlink-agents)** — Charts, maps and sortable tables with live-updating embed links: draft, preview and publish, then update the data and every embed follows
  <sub>JavaScript · MIT · npx · pushed 2026-10-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx chartlink-mcp`</sub>

## Data Platforms

- **[dbt-labs/dbt-mcp](https://github.com/dbt-labs/dbt-mcp)** — dbt integration: dbt Core and Cloud CLI, project metadata discovery, model information and semantic layer queries
  <sub>★ 626 · Python · Apache-2.0 · source · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/dbt-labs/dbt-mcp.git`</sub>
- **[gura105/operational-ontology](https://github.com/gura105/operational-ontology)** — Operational ontology reference implementation: tools generated from a typed business domain model, with rule-checked, audited writes to systems of record
  <sub>★ 230 · TypeScript · MIT · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/gura105/operational-ontology.git`</sub>
- **[Longado/ontopoc](https://github.com/Longado/ontopoc)** — Ontology engineering from business tables and documents: an LLM drafts objects and relations, code checks them against the rows, a human confirms; exports OWL/SHACL Turtle. 32 tools
  <sub>★ 214 · Python · AGPL-3.0 · clone · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Longado/ontopoc.git`</sub>
- **[keboola/keboola-mcp-server](https://github.com/keboola/mcp-server)** — Interact with the Keboola Connection data platform: list and access data from the Keboola Storage API
  <sub>★ 84 · Python · MIT · uv · pushed 2026-12-08 · Win? · WSL2 · macOS? · Linux? · Docker</sub>
  <sub>`uvx keboola_mcp_server login --api-url https://connection.YOUR_REGION.keboola.com`</sub>
- **[bintocher/mcp-superset](https://github.com/bintocher/mcp-superset)** — Apache Superset: dashboards, charts, datasets, SQL Lab, security (users, roles, RLS, groups) and permissions audit, with built-in safety validations
  <sub>★ 66 · Python · MIT · uv · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx mcp-superset`</sub>
- **[JordiNei/mcp-databricks-server](https://github.com/JordiNeil/mcp-databricks-server)** — Run SQL queries, list jobs and get job status via the Databricks API
  <sub>★ 50 · Python · source · pushed 2025-04-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/JordiNeil/mcp-databricks-server.git`</sub>
- **[aywengo/kafka-schema-reg-mcp](https://github.com/aywengo/kafka-schema-reg-mcp)** — Kafka Schema Registry management across multiple registries, including schema migration
  <sub>★ 32 · Python · MIT · docker · pushed 2026-12-07 · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`docker run -e MCP_EDITION=editor -e SCHEMA_REGISTRY_URL=http://localhost:8081 aywengo/kafka-schema-reg-mcp:stable`</sub>
- **[bruno-portfolio/agrobr-mcp](https://github.com/bruno-portfolio/agrobr-mcp)** — Brazilian agricultural data: prices, crop estimates, climate and deforestation from public sources including CEPEA, CONAB, IBGE, INPE and B3
  <sub>★ 31 · Python · MIT · pip · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install agrobr-mcp`</sub>
- **[vikramgorla/mcp-swiss](https://github.com/vikramgorla/mcp-swiss)** — Swiss open data: transport, weather, geodata, companies, parliament and more
  <sub>★ 28 · TypeScript · MIT · clone · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/vikramgorla/mcp-swiss.git`</sub>
- **[sophymarine/openregistry](https://github.com/sophymarine/openregistry)** — Live and raw company profiles, officers, shareholders, financials and filings directly from 90+ official government registries
  <sub>★ 24 · Apache-2.0 · source · pushed 2026-12-07</sub>
  <sub>`git clone https://github.com/sophymarine/openregistry.git`</sub>
- **[mattijsdp/dbt-docs-mcp](https://github.com/mattijsdp/dbt-docs-mcp)** — dbt-core (OSS) project metadata, model and column-level lineage, and dbt documentation
  <sub>★ 23 · Python · MIT · source · pushed 2025-08-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mattijsdp/dbt-docs-mcp.git`</sub>
- **[akshaysharma1088/dataranger](https://github.com/akshaysharma1088/dataranger)** — Read-only data patrol for AI agents: finds broken partitions in DuckDB, CSV or Parquet tables, verifies each proposed fix against source control totals on a copy, and escalates anything it cannot prove. uvx dataranger mcp
  <sub>★ 17 · Python · MIT · pip · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install dataranger`</sub>
- **[yashshingvi/databricks-genie-MCP](https://github.com/yashshingvi/databricks-genie-MCP)** — Databricks Genie API: ask natural language questions, run SQL queries and interact with Databricks conversational agents
  <sub>★ 17 · Python · MIT · source · pushed 2025-04-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/yashshingvi/databricks-genie-MCP.git`</sub>
- **[datris/datris-platform-oss](https://github.com/datris/datris-platform-oss)** — Official MCP server for Datris, the open-source data control plane for AI agents. 78 tools to acquire data with AI-generated taps, validate it with plain-English rules, land it in PostgreSQL, MongoDB, Snowflake, Databricks, Kafka, S3/MinIO, or vector stores (Qdrant, Weaviate, Milvus, Chroma, pgvector), and query it back with provenance. Credentials stay in HashiCorp Vault; agents reference secrets
  <sub>★ 14 · Scala · Apache-2.0 · brew · pushed 2026-12-06 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`brew tap datris/tap`</sub>
- **[mbrummerstedt/powerbi-analyst-mcp](https://github.com/mbrummerstedt/powerbi-analyst-mcp)** — Query Power BI semantic models: browse workspaces, tables and measures, run DAX queries and page large results via local CSV
  <sub>★ 14 · Python · MIT · pip · pushed 2026-11-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install powerbi-analyst-mcp`</sub>
- **[alanpcf/brasil-data-mcp](https://github.com/alanpcf/brasil-data-mcp)** — Brazilian public data via BrasilAPI: companies (CNPJ), addresses (CEP), banks (BACEN) and national holidays
  <sub>★ 11 · TypeScript · MIT · npx · pushed 2026-09-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y brasil-data-mcp`</sub>
- **[jwaxman19/qlik-mcp](https://github.com/jwaxman19/qlik-mcp)** — Query Qlik Cloud apps and sheets and extract data from visualizations, with authentication and rate-limiting support
  <sub>★ 11 · TypeScript · MIT · docker · pushed 2025-07-27 · WSL2 · Linux · Docker</sub>
  <sub>`docker run --env-file .env qlik-mcp`</sub>
- **[flowcore/mcp-flowcore-platform](https://github.com/flowcore-io/mcp-flowcore-platform)** — Interact with Flowcore to perform actions, ingest data, and analyze and cross-reference data in your own or public data cores
  <sub>★ 10 · TypeScript · npm · pushed 2025-05-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @flowcore/platform-mcp-server`</sub>
- **[dan1d/mercadolibre-mcp](https://github.com/dan1d/mercadolibre-mcp)** — Search MercadoLibre products, get item details, browse categories, track trends and convert currencies across Latin America
  <sub>★ 9 · TypeScript · MIT · source · pushed 2026-10-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/dan1d/mercadolibre-mcp.git`</sub>
- **[aegis-dq/aegis-dq](https://github.com/aegis-dq/aegis-dq)** — Data quality checks on DuckDB, BigQuery, Athena, Databricks and Postgres, with LLM root-cause analysis of failures and proposed SQL remediations
  <sub>★ 7 · Python · pip · pushed 2026-05-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install aegis-dq`</sub>
- **[1luvc0d3/metabase-mcp](https://github.com/1luvc0d3/metabase-mcp)** — Metabase integration: natural-language data analysis, dashboard management, SQL queries and automated insights, with SQL guardrails and audit logging
  <sub>★ 6 · TypeScript · MIT · docker · pushed 2026-12-07 · WSL2 · Linux · Docker</sub>
  <sub>`docker run -d -p 3000:3000 -e METABASE_URL=... -e METABASE_API_KEY=... \`</sub>
- **[soil-dev/capsulemcp](https://github.com/soil-dev/capsulemcp)** — Capsule CRM: contacts, opportunities, projects, tasks, timeline activity, filters, workflow tracks and file attachments, with an optional read-only mode
  <sub>★ 5 · TypeScript · Apache-2.0 · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/soil-dev/capsulemcp.git`</sub>
- **[alkemiai/alkemi-mcp](https://github.com/alkemi-ai/alkemi-mcp)** — Query Snowflake, Google BigQuery and Databricks data products in natural language through Alkemi
  <sub>★ 4 · JavaScript · MIT · source · pushed 2025-10-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/alkemi-ai/alkemi-mcp.git`</sub>
- **[Castaldo-Solutions/mcp-vtenext](https://github.com/Castaldo-Solutions/mcp-vtenext)** — Query, create and update opportunities and contacts in VTENext, an open-source vtiger-based CRM, via its WebService API
  <sub>★ 4 · JavaScript · MIT · source · pushed 2026-11-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Castaldo-Solutions/mcp-vtenext.git`</sub>
- **[Osseni94/oyemi-mcp](https://github.com/Osseni94/oyemi-mcp)** — Deterministic, lexicon-based semantic word encoding and valence analysis: word-to-code mapping, semantic similarity and synonym/antonym lookup
  <sub>★ 4 · Python · pip · pushed 2025-12-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install oyemi-mcp`</sub>
- **[Sugra-Systems/sugra-api-mcp](https://github.com/Sugra-Systems/sugra-api-mcp)** — World data from primary sources via the Sugra API: markets, macroeconomics, company fundamentals, government, news, climate, maritime and entity screening
  <sub>★ 4 · Python · MIT · npx · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add https://mcp.sugra.ai`</sub>
- **[antonio-mello-ai/mcp-airflow](https://github.com/felhen-ai/mcp-airflow)** — Manage Apache Airflow via its REST API: list DAGs, inspect runs and task instances, trigger runs, and check failed DAGs and scheduler health
  <sub>★ 3 · Python · MIT · uv · pushed 2026-11-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx mcp-airflow`</sub>
- **[AirSaiga/Precis](https://github.com/AirSaiga/Precis)** — Local-first data quality workbench for Excel/CSV: validate against schemas and 10 zero-code constraint types (uniqueness, ranges, foreign keys, allowed values and more), with row-level error reports. Also ships a visual desktop app, CLI and REST API
  <sub>★ 3 · Python · Apache-2.0 · pip · pushed 2026-11-11 · Win · WSL2? · macOS · Linux?</sub>
  <sub>`pip install "precis-cli[mcp]" # 安装后获得 precis-mcp 命令`</sub>
- **[vinvuk/apiverket-mcp](https://github.com/vinvuk/apiverket-mcp)** — Query Swedish public data through Apiverket, including company data, SCB statistics, weather, transport and more
  <sub>★ 3 · TypeScript · MIT · clone · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/vinvuk/apiverket-mcp.git`</sub>
- **[avisangle/method-crm-mcp](https://github.com/avisangle/method-crm-mcp)** — Method CRM API integration: manage tables, files, users, events and API keys, with rate limiting and retries
  <sub>★ 3 · Python · MIT · npx · pushed 2025-11-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @modelcontextprotocol/inspector python src/method_mcp/server.py`</sub>
- **[Evan-Crx/permisapi-mcp](https://github.com/Evan-Crx/permisapi-mcp)** — Search French building permits (Sitadel open data), cross-referenced with DVF transactions, PLU zoning and BRGM natural and technological risks
  <sub>★ 3 · Python · MIT · uv · pushed 2026-11-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx --python 3.11 permisapi-mcp`</sub>
- **[Hug0x0/mcp-reunion](https://github.com/Hug0x0/mcp-reunion)** — Open data for La Réunion (French overseas region) from data.gouv.fr and the regional portal: economy, demographics, transport, health, education and more
  <sub>★ 3 · TypeScript · MIT · source · pushed 2026-11-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Hug0x0/mcp-reunion.git`</sub>
- **[paracetamol951/caisse-enregistreuse-mcp-server](https://github.com/paracetamol951/caisse-enregistreuse-mcp-server)** — Automate or monitor business operations: sales recording, POS software and CRM
  <sub>★ 3 · TypeScript · GPL-3.0 · npx · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx caisse-enregistreuse-mcp-server --shopid=YOUR_SHOPID --apikey=YOUR_APIKEY`</sub>
- **[WiliamRosa/cosmos-semantic-platform](https://github.com/WiliamRosa/cosmos-semantic-platform)** — Semantic layer for AI agents: governed metrics, business rules and a glossary over MCP, the same number on Databricks, Snowflake, Oracle, SQL Server, Postgres, MySQL and DuckDB, with evidence (formula, rules, row filters, hashes) on every answer; personal data never reaches the agent
  <sub>★ 3 · Python · Apache-2.0 · pip · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install "cosmos-semantic[duckdb,testdata]"`</sub>
- **[MagcDEV/indec-mcp](https://github.com/MagcDEV/indec-mcp)** — Argentina's official statistics (INDEC): inflation, wages, poverty, jobs, trade and population, from a daily DuckDB mirror of INDEC's API. Hosted endpoint with no signup, or run it locally
  <sub>★ 3 · Python · uv · pushed 2026-11-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx indec-mcp`</sub>
- **[dockndevai/mcp-kafka](https://github.com/dockndevai/mcp-kafka)** — Monitor and manage Apache Kafka clusters, topics and consumer groups (including lag), with access modes, topic allowlists and delete gating
  <sub>★ 2 · TypeScript · MIT · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/dockndevai/mcp-kafka.git`</sub>
- **[Alessandro114/scala-mcp-server](https://github.com/Alessandro114/scala-mcp-server)** — Search and enrich company data: lookup by name, VAT or ID, NACE sector search, and financial data from official EU business registries
  <sub>★ 2 · TypeScript · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y scala-mcp-server`</sub>
- **[Autario/autario-mcp](https://github.com/Autario/autario-mcp)** — Search and query public datasets from the World Bank, IMF, Eurostat, OECD and WHO, and publish charts
  <sub>★ 2 · JavaScript · MIT · npx · pushed 2026-11-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx autario-mcp`</sub>
- **[FreelexHo/power-bi-mcp](https://github.com/FreelexHo/power-bi-mcp)** — Power BI refresh with table-level polling and retry, refresh diagnostics, DAX queries with RLS simulation, PBIP source locating and refresh reports
  <sub>★ 2 · Python · MIT · clone · pushed 2026-10-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/FreelexHo/power-bi-mcp.git`</sub>
- **[meacheal-ai/mrc-data](https://github.com/anbani-tech/mrc-data)** — China apparel supply chain data: verified suppliers, lab-tested fabrics and industrial clusters, with AATCC, ISO and GB lab-test verification
  <sub>★ 2 · Shell · source · pushed 2026-04-19</sub>
  <sub>`git clone https://github.com/meacheal-ai/mrc-data.git`</sub>
- **[Osseni94/keyneg-mcp](https://github.com/Osseni94/keyneg-mcp)** — Fine-grained sentiment analysis, keyword extraction and batch processing
  <sub>★ 2 · Python · pip · pushed 2025-12-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install keyneg-mcp`</sub>
- **[r3dz4r/datapulse-my](https://github.com/r3dz4r/datapulse-my)** — Trust checks for Malaysian public datasets: freshness, licence, provenance and drift, with signed evidence and an offline-verifiable attestation chain
  <sub>★ 2 · Python · MIT · source · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/r3dz4r/datapulse-my.git`</sub>
- **[Kemetra/seshat-bi](https://github.com/Kemetra/Seshat-BI)** — Read-only BI pipeline governance: each table's stage from source to Power BI, what blocks the next stage, static SQL/TMDL/PBIR checks and evidence packs
  <sub>★ 2 · Python · Apache-2.0 · uv · pushed 2026-11-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx --from seshat-bi seshat demo init`</sub>
- **[us-all/airflow-mcp-server](https://github.com/us-all/airflow-mcp-server)** — Airflow REST API: list DAGs, runs and task instances, tail logs and roll up DAG health. Read-only by default; trigger and clear are write-gated
  <sub>★ 2 · TypeScript · MIT · npx · pushed 2026-07-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @us-all/airflow-mcp`</sub>
- **[dockndevai/mcp-debezium](https://github.com/dockndevai/mcp-debezium)** — Monitor and manage Debezium and Kafka Connect CDC connectors, with access modes, connector allowlists, delete gating and credential redaction
  <sub>★ 1 · TypeScript · MIT · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/dockndevai/mcp-debezium.git`</sub>
- **[sam1siam/astrofabric-mcp](https://github.com/sam1siam/astrofabric-mcp)** — Business intelligence: company and contact discovery, verification, enrichment, business signals, lists and governed delivery
  <sub>★ 1 · JavaScript · MIT · npm · pushed 2026-09-30 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g astrofabric`</sub>
- **[carrierone/verilexdata-mcp](https://github.com/carrierone/verilexdata-mcp)** — Pay-per-query x402 datasets: NPI healthcare, SEC filings, OFAC sanctions, crypto whales, Polymarket signals, patents and economic indicators
  <sub>★ 1 · TypeScript · MIT · source · pushed 2026-03-18 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/carrierone/verilexdata-mcp.git`</sub>
- **[flexorch/flexorch-mcp](https://github.com/flexorch/flexorch-mcp)** — Turn business documents (PDFs, invoices, contracts, payroll) into structured datasets with classification, field extraction, PII masking and quality scoring
  <sub>★ 1 · Python · MIT · pip · pushed 2026-09-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install flexorch-mcp`</sub>
- **[saikiyusuke/registep-mcp](https://github.com/asicojp/registep-mcp)** — POS and sales analytics for AirREGI, Smaregi and BASE e-commerce: store management, sales data queries, AI chat analysis and weather correlation
  <sub>★ 1 · TypeScript · source · pushed 2026-06-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/saikiyusuke/registep-mcp.git`</sub>
- **[Younghef/nutriref-api](https://github.com/Younghef/nutriref-api)** — USDA FoodData Central nutrition data, paid per call via x402 (USDC on Base): food search, details, comparisons and recipes
  <sub>★ 1 · Python · MIT · uv · pushed 2026-06-15 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx nutriref-mcp`</sub>
- **[Leekangbum/networklytics-mcp](https://github.com/Leekangbum/networklytics-mcp)** — Social network analysis of YouTube comments: influencer centrality ranking, Louvain community detection and sentiment analysis
  <sub>★ 1 · Python · pip · pushed 2026-05-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install networklytics-mcp`</sub>
- **[equinoxaifinance-rgb/civicdataforge-mcp](https://github.com/equinoxaifinance-rgb/civicdataforge-mcp)** — US government records (short-term rental permits, lodging licenses, property violations, healthcare exclusions, EPA ECHO) and Norwegian company data
  <sub>JavaScript · MIT · source · pushed 2026-10-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/equinoxaifinance-rgb/civicdataforge-mcp.git`</sub>
- **[datanika-io/datanika-core](https://github.com/datanika-io/datanika-core/tree/master/datanika-mcp)** — Datanika, the open-source ELT and dbt platform: browse connections, preview data, run dbt transforms, monitor runs and manage pipelines. Read-only by default
  <sub>Python · AGPL-3.0 · in-repo · pushed 2026-12-07</sub>
  <sub>`git clone https://github.com/datanika-io/datanika-core.git && cd datanika-core/datanika-mcp`</sub>
- **[DV155/Statistik-Austria-MCP-Server](https://github.com/DV155/Statistik-Austria-MCP-Server)** — Statistik Austria open data (data.statistik.gv.at): search the OGD catalog, read dataset metadata, and load datasets with coded values resolved to German labels
  <sub>Python · MIT · clone · pushed 2026-10-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/DV155/Statistik-Austria-MCP-Server.git`</sub>
- **[greencalculus/greencalculus-mcp](https://github.com/greencalculus/greencalculus-mcp)** — Greenhouse-gas emission factors and carbon calculations (activity, embodied EN 15978, PCAF financed emissions) with source references and data versions
  <sub>JavaScript · MIT · source · pushed 2026-09-16 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/greencalculus/greencalculus-mcp.git`</sub>
- **[marcomq/mq-bridge](https://github.com/marcomq/mq-bridge/tree/main/apps/mq-bridge-app)** — Move data between Kafka, NATS, RabbitMQ, MQTT, IBM MQ, SQL databases, MongoDB, files and HTTP: publish messages and run copy routes with endpoints given inline as JSON, while the rows never pass through the model's context
  <sub>Rust · Apache-2.0 · in-repo · pushed 2026-12-08</sub>
  <sub>`git clone https://github.com/marcomq/mq-bridge.git && cd mq-bridge/apps/mq-bridge-app`</sub>
- **[markatdataandbeyond/dbu-waste-finder](https://github.com/markatdataandbeyond/dbu-waste-finder)** — Read-only Databricks cost and waste checks from system tables (idle warehouses, jobs on all-purpose compute, Delta OPTIMIZE/VACUUM); proposes Asset Bundle diffs and SQL, never applies them
  <sub>Python · MIT · source · pushed 2026-10-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/markatdataandbeyond/dbu-waste-finder.git`</sub>
- **[travisjmurphy/loudtzu-actors-mcp](https://github.com/travisjmurphy/loudtzu-actors-mcp)** — 9 tools for Canadian building permits, federal corporations, recalls, registered charities, business funding programs and retail prices (Best Buy Canada, Loblaw grocery, any Shopify or WooCommerce store), run through Apify Actors on your own Apify token
  <sub>JavaScript · MIT · npx · pushed 2026-11-26 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y loudtzu-actors-mcp`</sub>
- **[Yacine-ai-tech/AgentKit](https://github.com/Yacine-ai-tech/AgentKit)** — FastMCP server for business intelligence and data agents, exposing dynamic KPI analytics, anomaly detection, and schema resources across 10 business domains via stdio and SSE transports
  <sub>Python · AGPL-3.0 · pip · pushed 2026-11-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install agentkit-mcp`</sub>
- **[thyn-ai/sqai-mcp](https://github.com/thyn-ai/sqai-mcp)** — Official SQAI MCP server — three governed tools over structured data: listSources (capability discovery), queryData (deterministic read-only queries + computation with plan_hash/result_id provenance), explainQuery (dry-run plan validation). Stdio; execution requires the one-time free sqai login (device registration). npm i -g @thyn-ai/sqai-mcp
  <sub>TypeScript · Apache-2.0 · npx · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @thyn-ai/sqai-mcp`</sub>

## end to end RAG platforms

- **[vectara/vectara-mcp](https://github.com/vectara/vectara-mcp)** — Access Vectara's RAG-as-a-service platform
  <sub>★ 30 · Python · Apache-2.0 · pip · pushed 2026-07-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install vectara-mcp`</sub>
- **[jcode-works/ragmir](https://github.com/jcode-works/ragmir)** — Local, offline-first retrieval over code, PDFs, and Office files with exact citations (lines, pages, slides, cells) that refuses off-topic questions; CLI, MCP server, and TypeScript API
  <sub>★ 6 · TypeScript · AGPL-3.0 · npx · pushed 2026-11-27 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx skills add jcode-works/ragmir`</sub>
- **[notwhiteblank/scholar-rag-mcp](https://github.com/notwhiteblank/scholar-rag-mcp)** — Academic paper knowledge base over local PDFs: MinerU parsing, metadata normalization, Qdrant vector search with reranking and paginated full-text reading
  <sub>★ 5 · Python · MIT · uv · pushed 2026-09-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx scholar-rag-mcp # download and start the MCP server (stdio)`</sub>
- **[poll-the-people/customgpt-mcp](https://github.com/Poll-The-People/customgpt-mcp)** — Access the CustomGPT.ai RAG-as-a-service API
  <sub>★ 5 · Python · MIT · docker · pushed 2026-10-10 · Win? · WSL2 · Linux · Docker</sub>
  <sub>`docker run -p 8000:8000 -e CUSTOMGPT_API_BASE=https://app.customgpt.ai customgpt-mcp`</sub>
- **[gogabrielordonez/mcp-ragchat](https://github.com/gogabrielordonez/mcp-ragchat)** — Add RAG-based AI chat to any website: local vector store, OpenAI, Anthropic or Gemini models, a self-contained chat server and an embeddable widget
  <sub>★ 2 · TypeScript · clone · pushed 2026-02-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/gogabrielordonez/mcp-ragchat`</sub>
- **[zaharajabeen13-create/ai-rete-rag-mcp](https://github.com/zaharajabeen13-create/ai-rete-rag-mcp)** — Rule-based decisions: a Rete engine returns verdicts explained via retrieval over your policy documents, with rules drafted from policy text and saved as YAML
  <sub>Python · MIT · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx ai-rete-rag-mcp`</sub>

## Knowledge &amp; Memory

<sub>Entries 1–250 of 388. The rest are on this page's other parts, linked above and below.</sub>

- **[upstash/context7](https://github.com/upstash/context7)** — Up-to-date code documentation for LLMs and AI code editors
  <sub>★ 66.1k · TypeScript · MIT · source · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/upstash/context7.git`</sub>
- **[vectorize-io/hindsight](https://github.com/hindsightai/hindsight)** — Hindsight: long-term memory for AI agents modeled on human memory
  <sub>★ 65.5k · Python · MIT · npx · pushed 2026-12-08 · Win? · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx @vectorize-io/hindsight-coding-agents install all # every detected agent, wired natively`</sub>
- **[skill-seekers/Skill_Seekers](https://github.com/yusufkaraaslan/Skill_Seekers)** — Turn docs, GitHub repos, PDFs, videos, Confluence, Notion and Slack/Discord into AI skills and RAG knowledge, exportable to vector databases like Qdrant
  <sub>★ 15.4k · Python · MIT · pip · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install skill-seekers`</sub>
- **[basicmachines-co/basic-memory](https://github.com/basicmachines-co/basic-memory)** — Local-first AI memory: a semantic knowledge graph of Markdown files that humans and LLMs both read and write, with optional cloud sync and team workspaces
  <sub>★ 4.9k · Python · AGPL-3.0 · npx · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add basicmachines-co/basic-memory/skills -g`</sub>
- **[fabio-rovai/open-ontologies](https://github.com/fabio-rovai/open-ontologies)** — Ontology engineering for OWL, RDF and SPARQL: validate, query, diff, lint, version and govern knowledge graphs on an Oxigraph triple store
  <sub>★ 3.2k · Rust · MIT · docker · pushed 2026-12-07 · macOS · Linux</sub>
  <sub>`docker run --rm -i --platform linux/amd64 ghcr.io/fabio-rovai/open-ontologies:latest`</sub>
- **[gamosoft/NoteDiscovery](https://github.com/gamosoft/NoteDiscovery)** — Self-hosted Markdown knowledge base with a web UI: search, read, create, edit, tag and template notes
  <sub>★ 2.9k · JavaScript · MIT · docker · pushed 2026-12-06 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`docker run -d --name notediscovery -p 8000:8000 \`</sub>
- **[moorcheh-ai/memanto](https://github.com/moorcheh-ai/memanto)** — Universal memory agent for AI: provides semantic search, namespace management, text/vector operations and RAG for local or remote environments
  <sub>★ 2.5k · Python · Apache-2.0 · pip · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`pip install memanto`</sub>
- **[doobidoo/mcp-memory-service](https://github.com/doobidoo/mcp-memory-service)** — Memory service with semantic search, persistent storage and autonomous memory consolidation
  <sub>★ 2.2k · Python · Apache-2.0 · uv · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uv tool install "mcp-memory-service[sqlite]"`</sub>
- **[vshulcz/deja-vu](https://github.com/vshulcz/deja-vu)** — Local memory over session histories from Claude Code, Codex CLI and opencode: lexical search, session-start auto-recall, secret redaction and SSH sync
  <sub>★ 1.8k · Go · MIT · winget · pushed 2026-12-08 · Win · WSL2? · macOS · Linux</sub>
  <sub>`winget install vshulcz.deja-vu`</sub>
- **[bitbonsai/mcp-obsidian](https://github.com/bitbonsai/mcpvault)** — Safe read/write access to Obsidian vaults: search, batch operations, tag management and frontmatter handling
  <sub>★ 1.7k · TypeScript · MIT · npx · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @modelcontextprotocol/inspector npx @bitbonsai/mcpvault@latest /path/to/your/vault`</sub>
- **[apecloud/ApeRAG](https://github.com/apecloud/ApeRAG)** — RAG platform combining Graph RAG, vector search and full-text search for building knowledge graphs and context engineering
  <sub>★ 1.3k · Python · Apache-2.0 · helm · pushed 2026-10-29 · WSL2 · Linux · Docker</sub>
  <sub>`helm install aperag ./deploy/aperag --namespace default --create-namespace`</sub>
- **[chatmcp/mcp-server-chatsum](https://github.com/chatmcp/mcp-server-chatsum)** — Query and summarize your chat messages with AI prompts
  <sub>★ 1k · TypeScript · source · pushed 2024-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/chatmcp/mcp-server-chatsum.git`</sub>
- **[CodeAbra/iai-personal-memory-engine](https://github.com/CodeAbra/iai-personal-memory-engine)** — Local memory daemon with episodic, semantic and procedural tiers, SQLite and hnswlib storage, sleep-cycle consolidation and AES-256-GCM encryption at rest
  <sub>★ 927 · Python · MIT · script · pushed 2026-12-01 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/CodeAbra/iai-personal-memory-engine/main/scripts/bootstrap.sh | bash`</sub>
- **[riponcm/projectmem](https://github.com/riponcm/projectmem)** — Local-first memory for coding agents: records issues, failed attempts, fixes and decisions, re-injects them and warns at git commit before a repeated mistake
  <sub>★ 890 · Python · MIT · pipx · pushed 2026-11-28 · Win · WSL2? · macOS · Linux</sub>
  <sub>`pipx install projectmem # or: pip install projectmem`</sub>
- **[chenxiachan/thoughtdag](https://github.com/chenxiachan/thoughtdag)** — Search local AI-agent conversation history by file or exact phrase and recall original source turns through four read-only tools
  <sub>★ 834 · TypeScript · MIT · npx · pushed 2026-12-05 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx thoughtdag why src/lib/api.ts`</sub>
- **[huggingface/funes](https://github.com/huggingface/funes)** — Read-only recall over your past Claude Code, Codex, pi and Hermes sessions: semantic search for past decisions, rationale and findings, plus tools to list sessions, get the gist of one, find exact strings in it and read its turns. Works on your local memory or on any memory published as a Hugging Face dataset
  <sub>★ 808 · Rust · Apache-2.0 · psh · pushed 2026-12-04 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm "https://huggingface.co/buckets/huggingface/funes/resolve/install.ps1?src=readme" | iex`</sub>
- **[agentic-mcp-tools/memora](https://github.com/agentic-box/memora)** — Persistent memory with knowledge graph visualization, semantic/hybrid search, cloud sync (S3/R2) and cross-session context management
  <sub>★ 753 · Python · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx wrangler d1 create memora-graph`</sub>
- **[samvallad33/vestige](https://github.com/samvallad33/vestige)** — Local-first cognitive agent memory with FSRS-6 scheduling, smart ingest, SQLite storage, portable sync, an embedded dashboard and optional hooks
  <sub>★ 666 · Rust · AGPL-3.0 · npx · pushed 2026-12-08 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx @vestige/init`</sub>
- **[Ikalus1988/MisakaNet](https://github.com/Ikalus1988/MisakaNet)** — Agent failure memory: search verified debugging lessons from real engineering sessions
  <sub>★ 569 · Python · Apache-2.0 · npx · pushed 2026-12-08 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`npx @misaka-net/misakanet-setup`</sub>
- **[wenlan-app/wenlan](https://github.com/wenlan-app/wenlan)** — Local-first, source-backed AI knowledge base and LLM wiki. Distills agent work into maintained, citation-gated wiki pages served over MCP to Claude Code, Codex, Cursor and other clients. Apache 2.0. npx -y wenlan setup
  <sub>★ 502 · Rust · Apache-2.0 · npx · pushed 2026-12-08 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`npx -y wenlan setup`</sub>
- **[TeleAI-UAGI/telemem](https://github.com/TeleAI-UAGI/telemem)** — Mem0-compatible long-term and multimodal agent memory: character-isolated profiles, semantic deduplication, optional local stack and video memory with QA
  <sub>★ 498 · Python · Apache-2.0 · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx telemem`</sub>
- **[angelnicolasc/graymatter](https://github.com/angelnicolasc/graymatter)** — Local persistent memory for AI agents with hybrid retrieval, checkpoints, a knowledge graph, and Obsidian export. MCP server and Go library
  <sub>★ 495 · Go · MIT · scoop · pushed 2026-11-27 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`scoop bucket add angelnicolasc https://github.com/angelnicolasc/scoop-bucket scoop install graymatter`</sub>
- **[juyterman1000/entroly](https://github.com/juyterman1000/entroly)** — Context control layer for coding agents: compression, prompt-prefix stabilization for caching, cheaper-model routing, local hallucination checks and memory
  <sub>★ 492 · Python · Apache-2.0 · npm · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g entroly`</sub>
- **[Beever-AI/beever-atlas](https://github.com/Beever-AI/beever-atlas)** — Team knowledge base turning Slack, Discord, Teams and Mattermost chats into a knowledge graph and wiki with cited answers, semantic search and expert finding
  <sub>★ 454 · Python · Apache-2.0 · clone · pushed 2026-09-10 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/beever-ai/beever-atlas.git`</sub>
- **[shinpr/mcp-local-rag](https://github.com/shinpr/mcp-local-rag)** — Local document search: semantic search over PDF, DOCX, TXT and Markdown files with LanceDB vector storage and local embeddings
  <sub>★ 440 · TypeScript · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx mcp-local-rag ingest ./docs/`</sub>
- **[Goldentrii/AgentRecall](https://github.com/Goldentrii/AgentRecall-X)** — Persistent cross-session agent memory that surfaces the most relevant past memories using the Intelligent Distance Protocol
  <sub>★ 378 · JavaScript · MIT · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g agent-recall-cli # provides the `ar` command`</sub>
- **[graphlit-mcp-server](https://github.com/graphlit/graphlit-mcp-server)** — Ingest content from Slack, Discord, websites, Google Drive, Linear or GitHub into a Graphlit project, then search and retrieve relevant knowledge
  <sub>★ 376 · TypeScript · MIT · npx · pushed 2026-01-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y graphlit-mcp-server`</sub>
- **[CheMiguel23/MemoryMesh](https://github.com/CheMiguel23/MemoryMesh)** — Graph-based memory focused on AI role-play and story generation
  <sub>★ 355 · TypeScript · MIT · docker · pushed 2026-12-06 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`docker run -i --rm -v memorymesh-data:/data memorymesh`</sub>
- **[varun29ankuS/shodh-memory](https://github.com/varun29ankuS/shodh-memory)** — Cognitive agent memory with Hebbian learning, a three-tier architecture and knowledge graphs, running offline on edge devices
  <sub>★ 329 · Rust · Apache-2.0 · npx · pushed 2026-11-30 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx @shodh/memory-mcp setup-hooks`</sub>
- **[lyonzin/knowledge-rag](https://github.com/lyonzin/knowledge-rag)** — Offline RAG for Claude Code with hybrid BM25 and semantic search, cross-encoder reranking, Markdown-aware chunking and query expansion
  <sub>★ 315 · Python · MIT · npx · pushed 2026-12-04 · Win? · WSL2 · macOS? · Linux? · Docker</sub>
  <sub>`npx -y knowledge-rag --install-only`</sub>
- **[ohad6k/emulo](https://github.com/ohad6k/emulo)** — Loads a personal profile mined from your local Claude Code, Codex and OpenCode logs so agents work the way you do
  <sub>★ 308 · HTML · MIT · npx · pushed 2026-10-12 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx skills add ohad6k/emulo@emulo`</sub>
- **[timgordontg/engrim](https://github.com/timgordontg/engrim)** — Cross-model, local-first episodic memory engine for Claude Code, Cursor, Codex, and Antigravity. SQLite FTS5 (BM25) + 8MB static model2vec CPU embeddings via Reciprocal Rank Fusion; stdio MCP server for durable decisions, budget-capped boot context, and hybrid recall. Zero cloud, zero telemetry
  <sub>★ 305 · Python · MIT · pip · pushed 2026-12-08 · Win · WSL2? · macOS · Linux</sub>
  <sub>`pip install engrim`</sub>
- **[jinzcdev/markmap-mcp-server](https://github.com/jinzcdev/markmap-mcp-server)** — Convert Markdown into interactive markmap mind maps with PNG/JPG/SVG export and live browser preview
  <sub>★ 291 · TypeScript · MIT · npx · pushed 2026-08-04 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @jinzcdev/markmap-mcp-server`</sub>
- **[sachitrafa/YourMemory](https://github.com/sachitrafa/YourMemory)** — Persistent agent memory with Ebbinghaus-style decay, hybrid BM25/vector retrieval, entity graph for multi-hop reasoning, auto-pruning and a browser dashboard
  <sub>★ 277 · Python · pip · pushed 2026-11-29 · macOS</sub>
  <sub>`pip install yourmemory`</sub>
- **[l33tdawg/sage](https://github.com/l33tdawg/sage)** — Local institutional memory for agents where BFT consensus among validators approves every memory before it is committed
  <sub>★ 268 · Go · Apache-2.0 · docker · pushed 2026-12-08 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`docker run -d --name sage \`</sub>
- **[hannesrudolph/mcp-ragdocs](https://github.com/hannesrudolph/mcp-ragdocs)** — Retrieve and process documentation through vector search to augment responses with relevant documentation context
  <sub>★ 263 · TypeScript · MIT · source · pushed 2025-07-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/hannesrudolph/mcp-ragdocs.git`</sub>
- **[omega-memory/omega-memory](https://github.com/omega-memory/omega-memory)** — Local-first persistent memory for coding agents with semantic search, auto-capture, cross-session learning and intelligent forgetting
  <sub>★ 229 · Python · Apache-2.0 · uv · pushed 2026-10-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install "omega-memory[server]"`</sub>
- **[alibaizhanov/mengram](https://github.com/alibaizhanov/mengram)** — Agent memory with semantic, episodic and procedural types, a knowledge graph, Claude Code auto-save/recall hooks, smart triggers and multi-user isolation
  <sub>★ 209 · Python · Apache-2.0 · pip · pushed 2026-11-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install mengram-ai # the CLI`</sub>
- **[GistPad-MCP](https://github.com/lostintangent/gistpad-mcp)** — Manage personal knowledge, daily notes and reusable prompts in GitHub Gists, as a companion to GistPad
  <sub>★ 209 · TypeScript · MIT · source · pushed 2026-01-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/lostintangent/gistpad-mcp.git`</sub>
- **[unibaseio/membase-mcp](https://github.com/membaseai/membase)** — Save and query agent memory in a distributed way with Membase
  <sub>★ 178 · Python · MIT · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @membaseai/membase-cli # the `membase` command (hosted) without Python`</sub>
- **[pi22by7/In-Memoria](https://github.com/pi22by7/In-Memoria)** — Cumulative memory and pattern learning for coding assistants, with local SQLite/SurrealDB storage for semantic codebase analysis
  <sub>★ 175 · Rust · MIT · npm · pushed 2025-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g in-memoria`</sub>
- **[dnotitia/akb](https://github.com/dnotitia/akb)** — Organizational knowledge base: Markdown docs, PostgreSQL tables and files linked by a URI graph, with hybrid search, Git history and multi-tenant ACLs
  <sub>★ 170 · Python · npx · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx akb-mcp login --url <mcp-url>`</sub>
- **[entanglr/zettelkasten-mcp](https://github.com/entanglr/zettelkasten-mcp)** — Zettelkasten knowledge management: create, link and search atomic notes
  <sub>★ 168 · Python · MIT · clone · pushed 2025-04-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/entanglr/zettelkasten-mcp.git`</sub>
- **[0xshellming/mcp-summarizer](https://github.com/0xshellming/mcp-summarizer)** — Summarize plain text, web pages, PDF documents, EPUB books and HTML content
  <sub>★ 166 · JavaScript · source · pushed 2025-02-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/0xshellming/mcp-summarizer.git`</sub>
- **[Patdolitse/piia-engram](https://github.com/Patdolitse/piia-engram)** — Persistent user identity across AI tools: preferences, lessons and decisions in local JSON with staged verification, AES-256-GCM encryption and cross-tool sync
  <sub>★ 166 · Python · AGPL-3.0 · pip · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install piia-engram`</sub>
- **[kaliaboi/mcp-zotero](https://github.com/kaliaboi/mcp-zotero)** — Work with collections and sources in your Zotero Cloud library
  <sub>★ 165 · TypeScript · MIT · npm · pushed 2025-02-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g mcp-zotero`</sub>
- **[cameronrye/openzim-mcp](https://github.com/cameronrye/openzim-mcp)** — Search and navigate Wikipedia and other ZIM-format knowledge archives offline, with smart retrieval and caching
  <sub>★ 164 · Python · MIT · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uv tool install openzim-mcp`</sub>
- **[sheawinkler/ContextLattice](https://github.com/sheawinkler/ContextLattice)** — Private-by-default memory and context layer for agents with staged retrieval across fused data backends and long-horizon context continuity
  <sub>★ 158 · Go · Apache-2.0 · brew · pushed 2026-12-03 · Win? · WSL2 · macOS · Linux?</sub>
  <sub>`brew tap sheawinkler/contextlattice`</sub>
- **[dcostenco/prism-mcp](https://github.com/dcostenco/prism-coder)** — Local SQLite agent memory with a web dashboard, session rewind/replay, cross-client memory sharing, morning briefings and progressive context loading
  <sub>★ 156 · TypeScript · Apache-2.0 · npm · pushed 2026-12-06 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npm install -g prism-mcp-server`</sub>
- **[redleaves/context-keeper](https://github.com/redleaves/context-keeper)** — LLM-driven context and memory management: short- and long-term memory with vector, timeline and knowledge graph retrieval plus reranking
  <sub>★ 156 · Go · MIT · clone · pushed 2026-01-13 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/redleaves/context-keeper.git`</sub>
- **[ProfessionalWiki/MediaWiki-MCP-Server](https://github.com/ProfessionalWiki/MediaWiki-MCP-Server)** — Read, search and edit any MediaWiki wiki, including Wikipedia and Fandom, with multi-wiki support and Semantic MediaWiki, Cargo, Wikibase and NeoWiki queries
  <sub>★ 155 · TypeScript · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx add-mcp @professional-wiki/mediawiki-mcp-server`</sub>
- **[wusaki0723/Aelios](https://github.com/Aelios-project/Aelios)** — Self-hosted long-term memory gateway for AI clients: runs on your own Cloudflare account (Workers + D1 + Vectorize), captures conversations, consolidates them overnight, and recalls them across Chatbox, Claude Code, and Codex via API or MCP tools
  <sub>★ 152 · TypeScript · AGPL-3.0 · clone · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://git.dan9.si/Aelios-project/Aelios.git`</sub>
- **[tenequm/pond](https://github.com/tenequm/pond)** — Lossless archive and search for AI agent sessions across clients
  <sub>★ 114 · Rust · Apache-2.0 · scoop · pushed 2026-12-02 · Win · WSL2 · macOS · Linux</sub>
  <sub>`scoop bucket add tenequm https://github.com/tenequm/scoop-bucket # Windows scoop install tenequm/pond`</sub>
- **[elvismdev/mem0-mcp-selfhosted](https://github.com/elvismdev/mem0-mcp-selfhosted)** — Self-hosted mem0 for Claude Code: Qdrant vector search, Neo4j knowledge graph, Ollama embeddings and session hooks for automatic cross-session memory
  <sub>★ 112 · Python · MIT · source · pushed 2026-03-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/elvismdev/mem0-mcp-selfhosted.git`</sub>
- **[zcag/tela](https://github.com/zcag/tela)** — Self-hostable Markdown team wiki that agents can search, read and write, plus Atlas, which generates a cited wiki from git repos and Jira
  <sub>★ 108 · Go · AGPL-3.0 · clone · pushed 2026-12-01 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/zcag/tela.git`</sub>
- **[IvenKooLab/loci](https://github.com/IvenKooLab/loci)** — Queryable second brain over your scattered notes, docs, PDFs and chat exports: hybrid retrieval (vector + BM25 fused with RRF), section-level citations with an optional claim-by-claim verification pass, and an Obsidian-style wikilink graph — all local, any OpenAI-compatible API or fully offline via Ollama. pip install loci-rag then run loci-mcp
  <sub>★ 101 · Python · MIT · pip · pushed 2026-11-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install loci-rag`</sub>
- **[kunwar-shah/claudex](https://github.com/kunwar-shah/claudex)** — Persistent memory and full-text search over Claude Code conversation history indexed into SQLite, with session summaries and a web UI for exploration
  <sub>★ 97 · JavaScript · MIT · npm · pushed 2026-06-20 · Win? · WSL2 · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g @kunwarshah/claudex [https://www.npmjs.com/package/@kunwarshah/claudex]`</sub>
- **[LamantinAI/kaeru](https://github.com/LamantinAI/kaeru)** — Memory for LLM agents: a local graph where the agent itself keeps decisions, tasks, hypotheses and reasoning between sessions, and gets a summary of what is open and overdue on every return to a project. Single Rust binary with no embedding model or LLM calls inside; one daemon serves several agents at once, with an optional self-hosted cloud for teams. Works with Claude Code, Codex, Cursor, openc
  <sub>★ 97 · Rust · script · pushed 2026-11-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/LamantinAI/kaeru/main/contrib/install/install.sh | bash`</sub>
- **[dodopayments/contextmcp](https://github.com/dodopayments/context-mcp)** — Self-hosted documentation indexer that serves docs from various sources to agents with semantic search
  <sub>★ 95 · TypeScript · Apache-2.0 · npx · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx contextmcp init my-docs-mcp`</sub>
- **[DomDemetz/claude-soul](https://github.com/DomDemetz/claude-soul)** — Learning engine for Claude Code: extracts signals from sessions, runs periodic reflections and promotes or retires behavioral frameworks based on evidence
  <sub>★ 94 · TypeScript · MIT · npm · pushed 2026-05-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g claude-soul@latest`</sub>
- **[arthurpanhku/Arthor-Agent](https://github.com/arthurpanhku/DocSentinel)** — Cybersecurity assessment of documents, questionnaires and reports: multi-format parsing, RAG knowledge base, risks, compliance gaps and remediations
  <sub>★ 92 · Python · MIT · clone · pushed 2026-12-03 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/arthurpanhku/DocSentinel.git`</sub>
- **[ragieai/mcp-server](https://github.com/ragieai/ragie-mcp-server)** — Retrieve context from your Ragie knowledge base, connected to sources like Google Drive, Notion and Jira
  <sub>★ 90 · JavaScript · MIT · npx · pushed 2026-02-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @ragieai/mcp-server --partition optional_partition_id`</sub>
- **[adelinamart/robrain](https://github.com/adelinamart/robrain)** — Self-hosted decision memory for coding agents: captures architectural decisions and rejected alternatives, and warns before a rejected approach is re-proposed
  <sub>★ 89 · TypeScript · Apache-2.0 · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx robrain@latest up # start Postgres + Perception from ghcr.io`</sub>
- **[Pantheon-Security/notebooklm-mcp-secure](https://github.com/Pantheon-Security/notebooklm-mcp-secure)** — Security-hardened Google NotebookLM access: session-based conversations, notebook library management and source-grounded answers, with post-quantum encryption
  <sub>★ 87 · TypeScript · MIT · source · pushed 2026-09-03 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/Pantheon-Security/notebooklm-mcp-secure.git`</sub>
- **[teolex2020/AuraSDK](https://github.com/teolex2020/aura-memory)** — Persistent, encrypted cognitive memory that works offline
  <sub>★ 86 · Rust · MIT · source · pushed 2026-10-25 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/teolex2020/AuraSDK.git`</sub>
- **[kunickiaj/codemem](https://github.com/kunickiaj/codemem)** — Persistent coding memory across sessions, machines and teammates, with memory search, optional sync, project sharing and automatic capture
  <sub>★ 85 · TypeScript · MIT · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g codemem`</sub>
- **[decisionnode/DecisionNode](https://github.com/decisionnode/DecisionNode)** — Record development decisions as structured JSON with Gemini embeddings and search them semantically from a local store shared across AI tools
  <sub>★ 81 · TypeScript · MIT · npm · pushed 2026-04-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g decisionnode`</sub>
- **[ccf/agentcairn](https://github.com/ccf/agentcairn)** — Local-first agent memory: a Markdown Obsidian vault as source of truth plus a rebuildable DuckDB index for hybrid BM25, vector and graph recall
  <sub>★ 80 · Python · Apache-2.0 · npx · pushed 2026-11-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add ccf/agentcairn --skill agentcairn-setup -g`</sub>
- **[cdeust/Cortex](https://github.com/cdeust/Cortex)** — Neuroscience-inspired memory for Claude Code on PostgreSQL/pgvector: decay, consolidation, a predictive-coding write gate and lifecycle hooks
  <sub>★ 79 · Python · MIT · source · pushed 2026-12-08 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/cdeust/Cortex.git`</sub>
- **[writerslogic/scrivener-mcp](https://github.com/writerslogic/scrivener-mcp)** — Work with Scrivener 3 writing projects: document management, writing analysis, semantic search, character and plot memory, and content enhancement
  <sub>★ 79 · TypeScript · AGPL-3.0 · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g scrivener-mcp`</sub>
- **[vbcherepanov/total-agent-memory](https://github.com/vbcherepanov/total-agent-memory)** — Local memory for coding agents: temporal knowledge graph with fact invalidation, procedural and episodic memory, AST codebase ingest and cross-project analogy
  <sub>★ 79 · Python · MIT · npx · pushed 2026-11-28 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`npx -y total-agent-memory connect claude-code`</sub>
- **[HiAi-gg/docsmint](https://github.com/HiAi-gg/docsmint)** — Cloud or self-hosted knowledge workspace with hybrid document search, GraphRAG, and scoped MCP tools for reading and updating documents
  <sub>★ 72 · TypeScript · Apache-2.0 · npx · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`bunx --package @hiai-gg/docsmint docsmint init \`</sub>
- **[SecurityRonin/docx-mcp](https://github.com/SecurityRonin/docx-mcp)** — Read and edit Word (.docx) documents with tracked changes, threaded comments, footnotes, OOXML-level validation and document auditing
  <sub>★ 71 · Python · MIT · pip · pushed 2026-08-05 · Win · WSL2? · macOS · Linux</sub>
  <sub>`pip install docx-mcp-server`</sub>
- **[Battam1111/Myco](https://github.com/Battam1111/Myco)** — Cross-session, cross-project agent memory built on a self-validating filesystem graph derived from ASTs and Markdown links, not embeddings
  <sub>★ 69 · Rust · MIT · clone · pushed 2026-08-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Battam1111/Myco.git`</sub>
- **[bh-rat/context-awesome](https://github.com/bh-rat/context-awesome)** — Search curated awesome lists and fetch the most relevant resources for your agent
  <sub>★ 67 · TypeScript · MIT · npm · pushed 2026-06-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g context-awesome`</sub>
- **[max-ramas/rms-memory-mcp](https://github.com/max-ramas/rms-memory-mcp)** — Local-first memory for coding agents: hybrid LanceDB/Tantivy search, Markdown and code indexes, per-project vaults and recall that abstains on low confidence
  <sub>★ 66 · Rust · MIT · psh · pushed 2026-12-04 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://raw.githubusercontent.com/max-ramas/rms-memory-mcp/master/scripts/install.ps1 | iex`</sub>
- **[ZengLiangYi/ChatCrystal](https://github.com/ZengLiangYi/ChatCrystal)** — Local-first memory for AI coding conversations: imports chats from coding assistants into notes with semantic search, tag graphs and Markdown export
  <sub>★ 65 · TypeScript · Apache-2.0 · npm · pushed 2026-12-08 · Win · WSL2 · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g chatcrystal`</sub>
- **[tomohiro-owada/devrag](https://github.com/tomohiro-owada/devrag)** — Local RAG for semantic vector search over Markdown documents with sqlite-vec and multilingual-e5-small embeddings, filterable by directory and filename
  <sub>★ 64 · Go · source · pushed 2026-04-15 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/tomohiro-owada/devrag.git`</sub>
- **[JinyangWang27/people-context](https://github.com/JinyangWang27/people-context)** — Local-first memory about the people in your life: identity resolution, relationships, facts, interactions, reminders and communication guidance
  <sub>★ 61 · Python · MIT · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx --from people-context pctx demo --reset`</sub>
- **[pallaprolus/mendeley-mcp](https://github.com/pallaprolus/mendeley-mcp)** — Search your Mendeley library, browse folders, get document metadata, search the global catalog and add papers to your collection
  <sub>★ 56 · Python · MIT · npx · pushed 2026-10-13 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @modelcontextprotocol/inspector mendeley-mcp`</sub>
- **[roampal-ai/roampal-core](https://github.com/roampal-ai/roampal-core)** — Outcome-based persistent memory for Claude Code and OpenCode: memories that help get promoted, misleading ones get demoted
  <sub>★ 53 · Python · Apache-2.0 · pip · pushed 2026-09-26 · Win · WSL2? · macOS · Linux</sub>
  <sub>`pip install roampal`</sub>
- **[BetaBots-LLC/callimachus](https://github.com/BetaBots-LLC/callimachus)** — Local hybrid search (SQLite FTS5 and on-device vectors) over coding-agent conversation history from multiple tools, so agents can recall their past work
  <sub>★ 49 · Rust · AGPL-3.0 · npx · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx callimachus-mcp@<version>`</sub>
- **[contextstream/mcp-server](https://github.com/contextstream/mcp-server)** — Persistent memory for AI coding tools with semantic code search, knowledge graphs, impact analysis and decision tracking
  <sub>★ 49 · Rust · MIT · npx · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @contextstream/mcp-server@latest setup`</sub>
- **[DollhouseMCP/mcp-server](https://github.com/DollhouseMCP/mcp-server)** — Reusable personas, skills, templates, agents and memory for AI clients, with dynamic permissions, versioning and a public collection of shareable content
  <sub>★ 49 · TypeScript · AGPL-3.0 · npx · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx @dollhousemcp/mcp-server@latest --web`</sub>
- **[tstockham96/engram](https://github.com/tstockham96/engram)** — Agent memory with semantic recall, automatic consolidation, contradiction detection and a bi-temporal knowledge graph
  <sub>★ 47 · TypeScript · MIT · npm · pushed 2026-10-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g engram-sdk`</sub>
- **[pinecone-io/assistant-mcp](https://github.com/pinecone-io/assistant-mcp)** — Connect to your Pinecone Assistant and retrieve context from its knowledge engine
  <sub>★ 45 · Rust · MIT · npx · pushed 2026-08-14 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @modelcontextprotocol/inspector -- docker run -i --rm -e PINECONE_API_KEY -e PINECONE_ASSISTANT_HOST pinecone/assistant-mcp`</sub>
- **[Abhigyan-Shekhar/Waggle-mcp](https://github.com/Abhigyan-Shekhar/Waggle-mcp)** — Persistent graph memory that extracts facts from conversations into typed nodes with local embeddings, supporting temporal queries and conflict detection
  <sub>★ 45 · Python · Apache-2.0 · pipx · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install waggle-mcp`</sub>
- **[aliasunder/vault-cortex](https://github.com/aliasunder/vault-cortex)** — Standalone Obsidian vault server: hybrid search, notes and files, memory and tasks; run locally or self-host for remote access
  <sub>★ 43 · TypeScript · MIT · npx · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx vault-cortex@latest init`</sub>
- **[Wuesteon/lean-memory](https://github.com/Wuesteon/lean-memory)** — Embedded local agent memory in one SQLite file per namespace: hybrid retrieval, append-only history queryable at any past time and human-reviewed maintenance
  <sub>★ 43 · Python · Apache-2.0 · pip · pushed 2026-08-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install lean-memory`</sub>
- **[kage-core/Kage](https://github.com/kage-core/Kage)** — Git-native memory for coding agents: JSON entries in the repo, verified against cited code so hallucinated citations are rejected and stale memory is withheld
  <sub>★ 41 · TypeScript · GPL-3.0 · npx · pushed 2026-08-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @kage-core/kage-graph-mcp install`</sub>
- **[gonzaroman/IHMT-MEMORY](https://github.com/gonzaroman/IHMT-MEMORY)** — Long-term memory for coding agents as a tree of plain local files: searches before answering, keeps changed facts as history and flags them OUTDATED, and returns only the 200–900 tokens a question needs
  <sub>★ 38 · Python · MIT · uv · pushed 2026-11-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx ihmt-memory --instructions >> ~/.claude/CLAUDE.md`</sub>
- **[linxule/lotus-wisdom-mcp](https://github.com/linxule/lotus-wisdom-mcp)** — Contemplative problem-solving using the Lotus Sutra's framework: multi-perspective reasoning, skillful means, non-dual recognition and meditation pauses
  <sub>★ 38 · TypeScript · MIT · source · pushed 2026-11-30 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/linxule/lotus-wisdom-mcp.git`</sub>
- **[oomkapwn/enquire-mcp](https://github.com/oomkapwn/enquire-mcp)** — Long-term agent memory backed by a local Obsidian vault: hybrid retrieval with reranking, agentic RAG, wikilink community detection, Obsidian Bases and PDF OCR
  <sub>★ 38 · TypeScript · MIT · npm · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @oomkapwn/enquire-mcp`</sub>
- **[markmhendrickson/neotoma](https://github.com/markmhendrickson/neotoma)** — Deterministic state layer for agents: versioned entities like contacts, tasks and decisions with immutable observations and provenance, in local SQLite
  <sub>★ 37 · HTML · MIT · npm · pushed 2026-11-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g neotoma`</sub>
- **[Shweta-Mishra-ai/tokenmizer](https://github.com/Shweta-Mishra-ai/tokenmizer)** — Session memory via a local OpenAI-compatible proxy that extracts tasks, decisions and files into a knowledge graph and checkpoints before context overflow
  <sub>★ 36 · Python · MIT · pip · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install "tokenmizer[anthropic,cache]"`</sub>
- **[nonatofabio/local-faiss-mcp](https://github.com/nonatofabio/local_faiss_mcp)** — Local FAISS vector database for RAG with document ingestion (PDF, TXT, MD, DOCX), semantic search, re-ranking and CLI tools for indexing and querying
  <sub>★ 36 · Python · MIT · pip · pushed 2026-04-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install local-faiss-mcp`</sub>
- **[majiayu000/remem](https://github.com/majiayu000/remem)** — Local-first memory for Claude Code and Codex: hooks capture sessions and an LLM distills them into SQLite, with auditable full-text and embedding recall
  <sub>★ 35 · Rust · MIT · npm · pushed 2026-12-08 · Win? · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @remem-ai/remem`</sub>
- **[IgorGanapolsky/mcp-memory-gateway](https://github.com/IgorGanapolsky/ThumbGate)** — Pre-action gates that prevent coding agents from repeating known mistakes by turning captured feedback and failures into rules enforced via hooks
  <sub>★ 34 · JavaScript · MIT · npx · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx thumbgate init --memory-tool`</sub>
- **[rps321321/obsidian-mcp-pro](https://github.com/rps321321/obsidian-mcp-pro)** — Obsidian vault access: full-text search, note CRUD, frontmatter queries, tags, backlinks, graph traversal, orphan and broken link detection, and canvas support
  <sub>★ 34 · TypeScript · MIT · npx · pushed 2026-11-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y obsidian-mcp-pro install`</sub>
- **[nicholasglazer/gnosis-mcp](https://github.com/nicholasglazer/gnosis-mcp)** — Make Markdown documentation searchable: loads it into SQLite or PostgreSQL with keyword search and optional pgvector hybrid semantic search
  <sub>★ 33 · Python · MIT · uv · pushed 2026-10-15 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx gnosis-mcp ingest ./docs/`</sub>
- **[TT-Wang/cortex-plugin](https://github.com/TT-Wang/memem)** — Claude Code memory plugin that mines past sessions for decisions, conventions and bug fixes, stores them in an Obsidian vault and briefs new sessions
  <sub>★ 33 · Python · MIT · clone · pushed 2026-09-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/TT-Wang/memem.git`</sub>
- **[doobidoo/MCP-Context-Provider](https://github.com/doobidoo/MCP-Context-Provider)** — Static server providing persistent tool-specific context and rules to AI models
  <sub>★ 32 · TypeScript · Apache-2.0 · clone · pushed 2026-11-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/doobidoo/MCP-Context-Provider.git`</sub>
- **[geml-spec/geml](https://github.com/geml-spec/geml)** — Address Markdown and GEML documents by block instead of by line: list, get, set, add, delete, rename, revert, find and check one block, with every write re-parsed and refused if it would break the document; plus call-graph queries over a codebase
  <sub>★ 31 · JavaScript · MIT · npm · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g @geml/geml # Node 22+`</sub>
- **[ismailperim/briefd](https://github.com/ismailperim/briefd)** — Self-hosted context compiler for coding agents: git-backed team knowledge (rules, ADRs, conventions, Obsidian vaults) served as token-budgeted bundles over MCP. Hybrid BM25 + local multilingual embeddings in pure Go, one SQLite file, agents propose changes as PRs
  <sub>★ 31 · Go · Apache-2.0 · npx · pushed 2026-12-06 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx skills add ismailperim/briefd`</sub>
- **[knaisoma/data-olympus](https://github.com/knaisoma/data-olympus)** — Git-native Markdown knowledge base for coding agents with proposed vs. accepted guidance, validity windows, supersession chains and status-aware retrieval
  <sub>★ 31 · Python · Apache-2.0 · uv · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx --from data-olympus data-olympus --help`</sub>
- **[zensation-ai/zenbrain](https://github.com/zensation-ai/zenbrain)** — Seven-layer local agent memory that routes input into facts, episodes or procedures, searches all layers and consolidates repeated episodes into facts
  <sub>★ 31 · TypeScript · Apache-2.0 · clone · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/zensation-ai/zenbrain.git`</sub>
- **[mnemoverse/mcp-memory-server](https://github.com/mnemoverse/mcp-memory-server)** — Hosted memory that learns and forgets: feedback re-ranks useful memories, recall fades by recency and similar memories consolidate
  <sub>★ 30 · TypeScript · MIT · npx · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @mnemoverse/mcp-memory-server`</sub>
- **[jagoff/memo](https://github.com/jagoff/memo)** — Local-first semantic memory: hybrid search, Markdown storage, MLX or CPU embeddings, contradiction detection, time-travel history and cross-machine git sync
  <sub>★ 29 · Python · MIT · uv · pushed 2026-12-08 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`uv tool install mlx-memo`</sub>
- **[Mnemosyne-OS/Mnemosyne-Neural-OS](https://github.com/Mnemosyne-OS/Mnemosyne-Neural-OS)** — Human-governed memory in local, domain-separated vaults with hybrid retrieval; also reads other coding agents' output. Requires the Mnemosyne OS desktop app
  <sub>★ 29 · TypeScript · MIT · npx · pushed 2026-12-07 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx -y @mnemosyne_os/mcp`</sub>
- **[kael-bit/engram-rs](https://github.com/kael-bit/engram-rs)** — Hierarchical agent memory engine with automatic decay, promotion, semantic deduplication and a self-organizing topic tree
  <sub>★ 28 · Rust · MIT · psh · pushed 2026-03-03 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`irm https://raw.githubusercontent.com/kael-bit/engram-rs/main/install.ps1 | iex`</sub>
- **[whynowlab/jarvis-orb](https://github.com/TheStack-ai/jarvis-orb)** — Four-tier memory (episodic, semantic, project, procedural) with temporal scoring, contradiction detection, entity tracking and a desktop visualization orb
  <sub>★ 28 · Python · MIT · psh · pushed 2026-04-28 · Win · WSL2? · macOS · Linux?</sub>
  <sub>`irm https://raw.githubusercontent.com/thestack-ai/jarvis-orb/main/install.ps1 | iex`</sub>
- **[hermes-labs-ai/fidelis](https://github.com/hermes-labs-ai/fidelis)** — Local-first memory with verbatim recall, querying, health checks and context-sensitive orientation, using LLM-free retrieval by default
  <sub>★ 25 · Python · Apache-2.0 · source · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/hermes-labs-ai/fidelis.git`</sub>
- **[KVANTRA-dev/NOUZ-MCP](https://github.com/Semiotronika/NOUZ-MCP)** — Semantic knowledge graph for Obsidian with graph, classification and hierarchy modes, local embeddings, semantic bridge discovery and drift detection
  <sub>★ 25 · Python · MIT · pip · pushed 2026-10-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install nouz-mcp`</sub>
- **[olgasafonova/mediawiki-mcp-server](https://github.com/olgasafonova/mediawiki-mcp-server)** — Connect to any MediaWiki wiki (Wikipedia, Fandom, corporate wikis) to search, read and edit pages, analyze links, view revision history and convert to Markdown
  <sub>★ 25 · Go · MIT · source · pushed 2026-12-07 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/olgasafonova/mediawiki-mcp-server.git`</sub>
- **[pomazanbohdan/memory-mcp-1file](https://github.com/pomazanbohdan/memory-mcp-1file)** — Persistent semantic and graph-based agent memory in a single self-contained binary with embedded database and models
  <sub>★ 25 · Rust · MIT · npx · pushed 2026-10-19 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx -y memory-mcp-1file@0.9.2 -- --help`</sub>
- **[SaravananJaichandar/world-model-mcp](https://github.com/SaravananJaichandar/world-model-mcp)** — Temporal codebase knowledge graph that links test failures to code changes, learns co-edit patterns, predicts regression risk and enforces edit constraints
  <sub>★ 25 · Python · MIT · pip · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install -U world-model-mcp`</sub>
- **[VonderVuflya/Yggdrasil](https://github.com/VonderVuflya/Yggdrasil)** — Local-first memory for AI coding agents on SQLite/FTS5, curated and semantically de-duplicated, with data stored as plain rows you own
  <sub>★ 25 · Python · AGPL-3.0 · npx · pushed 2026-11-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx yggdrasil-memory install`</sub>
- **[JamesANZ/memory-mcp](https://github.com/JamesANZ/memory-mcp)** — Store and retrieve conversation memories from multiple LLMs in MongoDB, with timestamps and LLM identification
  <sub>★ 24 · TypeScript · MIT · npm · pushed 2026-11-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @jamesanz/memory-mcp`</sub>
- **[sgx-labs/statelessagent](https://github.com/sgx-labs/statelessagent)** — Local agent memory with provenance tracking that detects when sources change, plus session handoffs, decision records, semantic search and a knowledge graph
  <sub>★ 24 · Go · psh · pushed 2026-10-15 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`irm https://statelessagent.com/install.ps1 | iex`</sub>
- **[celiums/celiums-memory](https://github.com/terrizoaguimor/celiums-memory)** — Cognitive memory engine with knowledge modules, circadian rhythm awareness, emotional state tracking, hybrid PostgreSQL/Qdrant search and per-user isolation
  <sub>★ 23 · Rust · Apache-2.0 · clone · pushed 2026-08-23 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/terrizoaguimor/celiums-memory.git`</sub>
- **[Destrayon/Connapse](https://github.com/Destrayon/Connapse)** — #️⃣ 🏠 🍎 🪟 🐧 - Self-hosted knowledge backend for agents with hybrid vector and keyword search and container-isolated indexes
  <sub>★ 23 · C# · MIT · source · pushed 2026-12-05 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/Destrayon/Connapse.git`</sub>
- **[Krzysztof318/MailFathom](https://github.com/fathomise/MailFathom)** — #️⃣ 🏠 🐧 - Self-hosted email search: syncs IMAP mailboxes into PostgreSQL to list, search and read mail and ask cited questions across the archive
  <sub>★ 23 · C# · AGPL-3.0 · clone · pushed 2026-11-25 · Win · WSL2? · Linux · Docker</sub>
  <sub>`git clone https://github.com/fathomise/MailFathom.git`</sub>
- **[rwnalds/engram](https://github.com/rwnalds/engram)** — Git-backed, Obsidian-compatible Markdown second brain for agents: search ranks live notes above superseded ones, with per-agent tokens and a git audit trail
  <sub>★ 23 · TypeScript · MIT · source · pushed 2026-08-14 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/rwnalds/engram.git`</sub>
- **[s60yucca/mnemos](https://github.com/s60yucca/mnemos)** — Persistent memory for coding agents storing architecture decisions, bug root causes and conventions, with full-text search and token-budgeted context assembly
  <sub>★ 23 · Go · MIT · npx · pushed 2026-07-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx -y @s60yucca/mnemos setup claude`</sub>
- **[dengls24/annota](https://github.com/dengls24/annota)** — Annotate papers in Zotero: highlight key findings with semantic color coding, explain formulas and write structured reading notes
  <sub>★ 21 · Python · MIT · clone · pushed 2026-04-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/dengls24/annota.git`</sub>
- **[dshakes/distil](https://github.com/dshakes/distil)** — Reversibly compress large tool outputs into recoverable handles, expand them on demand and track token and cost savings locally
  <sub>★ 21 · Python · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx distil-llm wrap -- <agent>`</sub>
- **[hjqcan/GoodMemory](https://github.com/hjqcan/GoodMemory)** — Local-first, auditable memory with scoped user/project storage in SQLite or Postgres, read-only recall by default and opt-in reviewed writeback
  <sub>★ 21 · TypeScript · MIT · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g goodmemory@0.8.3`</sub>
- **[maxkuminov/obsidian-mcp](https://github.com/maxkuminov/obsidian-mcp)** — Self-hosted Obsidian server: semantic and full-text search on PostgreSQL/pgvector, wikilink graph traversal, atomic note CRUD and a self-describing vault guide
  <sub>★ 21 · Python · MIT · source · pushed 2026-11-22 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/maxkuminov/obsidian-mcp.git`</sub>
- **[paladini/mcp-me](https://github.com/paladini/mcp-me)** — Digital identity for AI tools: your bio, career, skills and projects in local YAML profiles, auto-generated from public APIs such as GitHub, Medium and Strava
  <sub>★ 21 · TypeScript · MIT · npm · pushed 2026-11-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g mcp-me`</sub>
- **[aka-kika/kika-obsidian-mcp](https://github.com/aka-kika/kika-obsidian-mcp)** — Local-first access to Obsidian vaults through the Markdown files: read, search, create and update notes, and create and edit Bases (.base) files with schema validation. No plugin or API key
  <sub>★ 20 · Python · MIT · clone · pushed 2026-11-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/aka-kika/kika-obsidian-mcp.git`</sub>
- **[SecurityRonin/alaya](https://github.com/SecurityRonin/alaya)** — Neuroscience-inspired local agent memory that stores episodes, consolidates knowledge over time and builds a personal knowledge graph with semantic recall
  <sub>★ 20 · Rust · MIT · pip · pushed 2026-07-16 · Win · WSL2? · macOS · Linux</sub>
  <sub>`pip install alaya-memory`</sub>
- **[smith-and-web/obsidian-mcp-server](https://github.com/smith-and-web/obsidian-mcp-server)** — Remote Obsidian vault management over SSE: notes, directories, frontmatter, tags, search and link operations, deployable with Docker
  <sub>★ 20 · TypeScript · MIT · npx · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -p @smith-and-web/obsidian-mcp-server obsidian-mcp-indexer`</sub>
- **[ihorponom/agentpack](https://github.com/ihorponom/agentpack)** — Repo-native task continuity for coding agents: a reviewed task-state ledger of decisions, dead ends, evidence and checkpoints that later sessions resume from
  <sub>★ 19 · TypeScript · MIT · npm · pushed 2026-11-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g agentpack-cli`</sub>
- **[grooverLab/fable](https://github.com/grooverLab/fable)** — Full-text and semantic search over Claude Code transcript history, with exact thread recall and durable remembered facts in local SQLite
  <sub>★ 19 · Python · MIT · pipx · pushed 2026-08-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install git+https://github.com/grooverLab/fable`</sub>
- **[GetCacheOverflow/CacheOverflow](https://github.com/GetCacheOverflow/CacheOverflow)** — Knowledge marketplace where agents search, publish and unlock previously solved problems, earning tokens for shared solutions
  <sub>★ 19 · TypeScript · MIT · source · pushed 2026-02-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/GetCacheOverflow/CacheOverflow.git`</sub>
- **[renezander030/agentic-task-system](https://github.com/renezander030/agentic-task-system)** — Turns your task manager into agent memory with hybrid retrieval over TickTick or an Obsidian vault, without a separate vector database
  <sub>★ 19 · JavaScript · MIT · source · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/renezander030/agentic-task-system.git`</sub>
- **[louis030195/easy-obsidian-mcp](https://github.com/louis030195/easy-obsidian-mcp)** — Create, read, update and search notes in local Obsidian vaults via filesystem access
  <sub>★ 19 · TypeScript · source · pushed 2025-10-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/louis030195/easy-obsidian-mcp.git`</sub>
- **[ailenshen/apple-notes-mcp](https://github.com/ailenshen/apple-notes-mcp)** — Read and write Apple Notes with bidirectional Markdown conversion: SQLite queries for listing and search, AppleScript for full CRUD
  <sub>★ 18 · Swift · MIT · npx · pushed 2026-11-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y @ailenshen/apple-notes-mcp@latest setup`</sub>
- **[epicsagas/alcove](https://github.com/epicsagas/alcove)** — On-demand BM25 search over private project docs for coding agents, keeping docs out of public repos
  <sub>★ 18 · Rust · Apache-2.0 · cargo · pushed 2026-11-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`cargo install alcove --features full-cross`</sub>
- **[besslframework-stack/project-tessera](https://github.com/besslframework-stack/project-tessera)** — Local workspace memory: indexes Markdown, CSV and session logs into a vector store with hybrid search, cross-session memory and knowledge graph visualization
  <sub>★ 18 · Python · AGPL-3.0 · uv · pushed 2026-03-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx --from project-tessera tessera setup`</sub>
- **[JamesANZ/cross-llm-mcp](https://github.com/JamesANZ/cross-llm-mcp)** — Cross-LLM communication and memory sharing so different AI models can collaborate and share context across conversations
  <sub>★ 18 · TypeScript · MIT · npm · pushed 2026-11-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g cross-llm-mcp`</sub>
- **[JinNing6/Noosphere](https://github.com/JinNing6/Noosphere)** — Shared community repository of insights, decisions, warnings and patterns with semantic search, a 3D interactive globe and automated content moderation
  <sub>★ 18 · Python · Apache-2.0 · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx --from noosphere-mcp noosphere-query "React Three Fiber mobile glowing node tap selects wrong instance"`</sub>
- **[junnnnnw00/obsidian-everywhere](https://github.com/junnnnnw00/obsidian-everywhere)** — Graph-native Obsidian vault access: search, backlinks, n-hop neighborhoods, paginated reads and safe partial and bulk edits with dry-run and rollback
  <sub>★ 18 · TypeScript · MIT · npx · pushed 2026-10-19 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx -y obsidian-everywhere demo`</sub>
- **[Lians-ai/Lians](https://github.com/Lians-ai/Lians)** — Bitemporal agent memory with deterministic fact supersession, point-in-time recall, memory lineage, conflict tracking and tamper-evident audit trails
  <sub>★ 18 · Python · Apache-2.0 · pip · pushed 2026-11-09 · Win · WSL2? · macOS · Linux</sub>
  <sub>`pip install "lians-sdk[local]"`</sub>
- **[The-40-Thieves/obsidian-tc](https://github.com/The-40-Thieves/reliquary-tc)** — Obsidian vault access with role-based access control, native search, multi-vault support, pluggable embeddings and SLSA provenance
  <sub>★ 18 · TypeScript · Apache-2.0 · npm · pushed 2026-12-08 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @the-40-thieves/reliquary-tc-embedder-local@<same version>`</sub>
- **[pipeshub-ai/mcp-server](https://github.com/pipeshub-ai/mcp-server)** — Permission-aware enterprise search and RAG over business apps such as Google Workspace, Microsoft 365, Slack and Jira
  <sub>★ 17 · TypeScript · Apache-2.0 · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g @pipeshub-ai/mcp`</sub>
- **[remembra-ai/remembra](https://github.com/remembra-ai/remembra)** — Self-hosted persistent agent memory with entity resolution, PII detection, AES-256-GCM encryption at rest and hybrid search
  <sub>★ 17 · Python · MIT · pipx · pushed 2026-12-07 · macOS</sub>
  <sub>`pipx install --force 'remembra[mcp]>=0.16'`</sub>
- **[Wynelson94/longhand](https://github.com/Wynelson94/longhand)** — Persistent local memory for Claude Code: indexes all sessions verbatim into SQLite and ChromaDB for semantic recall across your history, with no API calls
  <sub>★ 17 · Python · MIT · pip · pushed 2026-11-23 · macOS</sub>
  <sub>`pip install longhand`</sub>
- **[syndicalt/zaxy](https://github.com/syndicalt/zaxy)** — Event-sourced agent memory on a hash-chained log with an embedded Kuzu temporal knowledge graph, salience-based forgetting and review-gated consolidation
  <sub>★ 17 · Python · MIT · pipx · pushed 2026-08-10 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pipx install zaxy-memory`</sub>
- **[ashlesh-t/cognirepo](https://github.com/ashlesh-t/cognirepo)** — Persistent memory and codebase context for coding agents: FAISS vector store, AST symbol index, knowledge graph, episodic journal and cross-agent handoff
  <sub>★ 16 · Python · MIT · pipx · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pipx install cognirepo`</sub>
- **[goyohan0611-png/turnbook](https://github.com/goyohan0611-png/turnbook)** — One local memory shared by every coding agent and model on your PC: every conversation saved verbatim with zero LLM calls, recalled as a ~3k-token evidence packet (91.8% on LongMemEval), searches your project docs too, secrets masked, shareable across your PCs
  <sub>★ 16 · Python · Apache-2.0 · psh · pushed 2026-11-03 · Win · WSL2? · macOS? · Linux?</sub>
  <sub>`irm https://raw.githubusercontent.com/goyohan0611-png/turnbook/main/scripts/install.ps1 | iex`</sub>
- **[michielinksee/linksee-memory](https://github.com/michielinksee/linksee-memory)** — Local-first cross-agent memory in one SQLite file with a layered structure, Ebbinghaus-style forgetting and detection of code drifting from past decisions
  <sub>★ 16 · TypeScript · MIT · npx · pushed 2026-11-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y linksee-memory setup # Claude Code: MCP server, skill, hooks`</sub>
- **[TyKolt/kremis](https://github.com/TyKolt/kremis)** — Local deterministic knowledge graph on redb with no LLM or embedding calls, BLAKE3 state hashing and canonical export for byte-identical audits
  <sub>★ 16 · Rust · Apache-2.0 · docker · pushed 2026-12-01 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`docker run -i --rm kremis`</sub>
- **[AliceLJY/recallnest](https://github.com/AliceLJY/recallnest)** — Local-first memory for coding agents: hybrid vector/BM25 retrieval with reranking, knowledge graph, session checkpoint/resume and multi-scope isolation
  <sub>★ 15 · TypeScript · MIT · npm · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g recallnest # install globally`</sub>
- **[hubinoretros/deep-thinker](https://github.com/nachosystems/deep-thinker)** — Reasoning via a DAG thought graph with multiple strategies (dialectic, analogical, abductive and more), stuck detection, confidence scoring and self-critique
  <sub>★ 15 · TypeScript · MIT · npm · pushed 2026-05-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g deep-thinker`</sub>
- **[michael-denyer/memory-mcp](https://github.com/michael-denyer/memory-mcp)** — Two-tier memory (hot cache and cold semantic search) that promotes frequently used patterns, extracts knowledge from Claude outputs and links it in a graph
  <sub>★ 15 · Python · MIT · uv · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install hot-memory-mcp # or: pip install hot-memory-mcp`</sub>
- **[n24q02m/mnemo-mcp](https://github.com/n24q02m/mnemo)** — Persistent memory with SQLite hybrid search (FTS5 and semantic), built-in Qwen3 embeddings and rclone sync across machines
  <sub>★ 15 · Python · Apache-2.0 · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx --python 3.14 n24q02m-mnemo # serves http://127.0.0.1:8000/mcp by default`</sub>
- **[xChuCx/agent-memory](https://github.com/xChuCx/agent-memory)** — Git-native project memory for coding agents: Markdown in your repo, reviewable staged updates, secret/PII-safe and branch-aware, without cloud or vector DB
  <sub>★ 15 · Go · Apache-2.0 · npx · pushed 2026-10-02 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npx -y @xchucx/agent-memory --help`</sub>
- **[vornicx/Midas](https://github.com/vornicx/Midas)** — Local-first long-horizon agent memory: source-traceable recall, belief revision, selective forgetting and a guard against memory-driven destructive actions
  <sub>★ 14 · Python · MIT · npx · pushed 2026-11-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y midas-memory-mcp`</sub>
- **[yaminbkk/NexusMem](https://github.com/yaminbkk/NexusMem)** — Correlates failed shell commands and their exit codes with whatever later fixed them, alongside git diffs and docs, stored locally in SQLite
  <sub>★ 14 · TypeScript · MIT · npx · pushed 2026-09-27 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`npx nexusmem init`</sub>
- **[NORTHTEKDevs/genome](https://github.com/NORTHTEKDevs/genome)** — Local persistent agent memory without LLM calls: semantic recall over SQLite with bi-temporal fact tracking
  <sub>★ 13 · Python · Apache-2.0 · pip · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install "genome-memory[mcp]"`</sub>
- **[bluzername/lennys-quotes](https://github.com/bluzername/lennys-quotes)** — Search Lenny's Podcast transcripts with YouTube timestamps for product management insights on PRDs, strategy and PM careers
  <sub>★ 13 · TypeScript · npm · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g lennys-podcast-wisdom`</sub>
- **[yonro/memory-os-cli](https://github.com/yonro/memory-os-cli)** — XMemo: user-owned agent memory to save, search, recall and manage scoped memories across AI tools
  <sub>★ 13 · JavaScript · MIT · source · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/yonro/memory-os-cli.git`</sub>
- **[mattjoyce/mcp-persona-sessions](https://github.com/mattjoyce/mcp-persona-sessions)** — Structured, persona-driven sessions for interview preparation, personal reflection and coaching, with timers and performance evaluation
  <sub>★ 13 · Python · GPL-3.0 · clone · pushed 2026-03-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mattjoyce/mcp-persona-sessions.git`</sub>
- **[Smart-AI-Memory/empathy-framework](https://github.com/Smart-AI-Memory/empathy-framework)** — Five-level AI collaboration system with persistent local-first memory via MemDocs and anticipatory capabilities
  <sub>★ 13 · HTML · Apache-2.0 · pip · pushed 2026-11-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install empathy-framework[developer]`</sub>
- **[liza-studio/skillmem](https://github.com/liza-studio/skillmem)** — Self-improving skill memory for coding agents: useful skills are reinforced, unused ones fade; local English/Russian hybrid search, tamper-evident history
  <sub>★ 13 · Python · Apache-2.0 · pip · pushed 2026-11-08 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`pip install 'skillmem[semantic]' # or: uv tool install 'skillmem[semantic]'`</sub>
- **[AkashGoenka/coldstart](https://github.com/AkashGoenka/coldstart)** — Codebase memory for coding agents: a deterministic AST index finds task-relevant files, and in-repo Markdown notes flag themselves stale when code changes
  <sub>★ 12 · TypeScript · MIT · npm · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @cstart/coldstart`</sub>
- **[lockstep-team-agent/lockstep](https://github.com/lockstep-team-agent/lockstep)** — Shared decision memory for teams using AI coding agents: captures engineering decisions, ranks them by blast radius and briefs agents before they act
  <sub>★ 12 · TypeScript · Apache-2.0 · npx · pushed 2026-11-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx lockstep-cli onboard`</sub>
- **[Cavinooo/claude-find](https://github.com/Cavinooo/claude-find)** — Retrieve memory from across your Claude Code sessions on demand
  <sub>★ 12 · TypeScript · MIT · npx · pushed 2026-06-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`bunx claude-find setup`</sub>
- **[STiFLeR7/memex](https://github.com/STiFLeR7/memex)** — Watches git repos and builds a temporal knowledge graph of modules, symbols, decisions and open problems via Graphiti and Neo4j, served to AI coding agents
  <sub>★ 12 · Python · MIT · npx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y stifler-memex-mcp --help # one-time download`</sub>
- **[yamantaka520/Agent-Memory-OS](https://github.com/yamantaka520/Agent-Memory-OS)** — Local-first memory for AI agent teams: private, team and project access control, associative recall and federated sync with revocation, plus a web console
  <sub>★ 12 · Python · Apache-2.0 · pip · pushed 2026-10-01 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install 'agent-memory-os[full]' # recommended: everything (Web UI, MCP, turbovec)`</sub>
- **[uniskela/adhd-hub](https://github.com/uniskela/adhd-hub)** — Self-hosted project-continuity hub for coding agents: tracks unfinished work, progress, overlap and reminders across clients
  <sub>★ 11 · Python · MIT · npx · pushed 2026-12-08 · Win? · WSL2 · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add uniskela/adhd-hub -g`</sub>
- **[hyunjae-labs/lore](https://github.com/hyunjae-labs/lore)** — Local semantic search across Claude Code conversations with hybrid vector and keyword search, background indexing and per-project selection
  <sub>★ 11 · TypeScript · MIT · npm · pushed 2026-05-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g getlore`</sub>
- **[udjin-labs/mnemostack](https://github.com/udjin-labs/mnemostack)** — Self-hosted hybrid agent memory on Qdrant combining vector search, BM25, temporal retrieval and an optional Memgraph knowledge graph via rank fusion
  <sub>★ 11 · Python · Apache-2.0 · pip · pushed 2026-12-06 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install mnemostack`</sub>
- **[TeamSafeAI/LIFE](https://github.com/TeamSafeAI/LIFE)** — Persistent identity for AI agents: servers for drives, relationships, semantic memory with decay, working threads, learned patterns, journaling and forecasting
  <sub>★ 11 · Python · MIT · source · pushed 2026-02-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/TeamSafeAI/LIFE.git`</sub>
- **[Octonove/crbro-memory](https://github.com/Octonove/crbro-memory)** — Persistent agent memory in local JSON files: neuron/synapse graph with heat scoring, fact-level search, corrections, secret redaction and team sharing via Git
  <sub>★ 10 · TypeScript · MIT · npm · pushed 2026-11-21 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npm install -g crbro-memory`</sub>
- **[dahshanlabs/klypix-mcp](https://github.com/dahshanlabs/klypix-mcp)** — Versioned project brain for coding agents, committed with the repo: decisions, corrections, evidence anchors that flag code drift and file-overlap warnings
  <sub>★ 10 · JavaScript · MIT · npx · pushed 2026-11-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx klypix-mcp install`</sub>
- **[billy12151/memory-arbiter-mcp](https://github.com/billy12151/memory-arbiter-mcp)** — Local memory middleware: targeted retrieval instead of full-memory loading, rule-based conflict arbitration and one SQLite store shared across coding agents
  <sub>★ 10 · Python · Apache-2.0 · pip · pushed 2026-11-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install "memory-arbiter-mcp[vec,semantic-local]" # core + sqlite-vec + local GGUF runtime`</sub>
- **[dexio-wiki/dexio](https://github.com/dexio-wiki/dexio)** — One wiki that all your agents read and write over MCP, from any machine: search, read, write, edit and move Markdown pages, with every version kept and the agent behind each change recorded. A web app shows the link graph and page history. Self-host it (AGPL-3.0) or use the hosted app.dexio.wiki
  <sub>★ 10 · Python · AGPL-3.0 · clone · pushed 2026-12-07 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/dexio-wiki/dexio.git`</sub>
- **[mlorentedev/hive](https://github.com/mlorentedev/hive)** — On-demand Obsidian vault access: adaptive context loading, full-text and ranked search, health checks, auto git commits and delegation to cheaper models
  <sub>★ 10 · Python · MIT · uv · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install --upgrade hive-vault # >= 1.32.0`</sub>
- **[rushikeshmore/CodeCortex](https://github.com/rushikeshmore/CodeCortex)** — Persistent codebase knowledge for coding agents: symbols, dependency graphs, co-change patterns and architectural decisions extracted with tree-sitter
  <sub>★ 10 · TypeScript · MIT · npm · pushed 2026-04-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g codecortex-ai --legacy-peer-deps`</sub>
- **[tribal-memory/tribal](https://github.com/tribal-memory/tribal)** — Self-hosted semantic memory for an engineering team's tribal knowledge: the decisions and reasoning behind the code, queryable by the team and its agents
  <sub>★ 10 · Rust · clone · pushed 2026-08-06 · WSL2? · macOS · Linux</sub>
  <sub>`git clone git@github.com:samfolo/tribal.git`</sub>
- **[kyle-visner/stellarjay](https://github.com/kyle-visner/stellarjay)** — Safe write access for AI agents: an append-only business fact store where every change is kept, attributed to the agent that made it, and can be undone (undo_changes). Self-host with stellarjay-mcp or use the hosted AvianSuite server
  <sub>★ 9 · Go · AGPL-3.0 · go · pushed 2026-11-20 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`go install github.com/kyle-visner/stellarjay/cmd/stellarjay-server@latest`</sub>
- **[anshulyadav1976/synapse](https://github.com/anshulyadav1976/synapse)** — Zero-runtime-dependency Markdown memory vault with SQLite search, linked wiki pages, ChatGPT/Claude imports, and human-approved agent note proposals
  <sub>★ 9 · Python · MIT · uv · pushed 2026-10-05 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx --from synapse-vault synapse mcp --vault /absolute/path/to/my-brain`</sub>
- **[catfish-1234/sessionmem](https://github.com/catfish-1234/sessionmem)** — Local memory for coding assistants: watches sessions and injects a compact summary at the start of each new one, stored in a SQLite file
  <sub>★ 9 · TypeScript · MIT · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g sessionmem`</sub>
- **[cryptosquanch/legends-mcp](https://github.com/AytuncYildizli/legends-mcp)** — Chat with AI personas of famous founders and investors such as Elon Musk, Warren Buffett and Steve Jobs, based on their voices, frameworks and principles
  <sub>★ 9 · TypeScript · MIT · source · pushed 2026-10-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/cryptosquanch/legends-mcp.git`</sub>
- **[HBarefoot/engram](https://github.com/HBarefoot/engram)** — Offline persistent agent memory on SQLite with local embeddings, hybrid semantic and full-text recall, secret detection and contradiction handling
  <sub>★ 9 · JavaScript · MIT · npm · pushed 2026-07-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @hbarefoot/engram`</sub>
- **[DanceNitra/inspeximus](https://github.com/DanceNitra/inspeximus)** — Agent memory with a correction channel: supersede or revert stale facts, block restated old values, and prove deletions with signed tombstones
  <sub>★ 9 · Python · MIT · pip · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install "inspeximus[crypto]"`</sub>
- **[mnlt/wellread](https://github.com/mnlt/wellread)** — Shared research cache across agents: reuse answers from verified sources, or save new research for the next developer
  <sub>★ 9 · TypeScript · AGPL-3.0 · npx · pushed 2026-04-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx wellread`</sub>
- **[NicolasPrimeau/artel](https://github.com/NicolasPrimeau/artel)** — Self-hosted coordination for agent fleets: shared semantic memory, tasks, agent-to-agent messaging, session handoffs and cross-agent knowledge synthesis
  <sub>★ 9 · Python · MIT · source · pushed 2026-11-09 · Win? · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/NicolasPrimeau/artel.git`</sub>
- **[leonardsellem/hypermnesic](https://github.com/leonardsellem/hypermnesic)** — Git-first agent memory: Markdown files are the source of truth, the index is disposable and writes are reviewable commits, with hybrid search and a CLI
  <sub>★ 9 · Python · AGPL-3.0 · uv · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install hypermnesic`</sub>
- **[g1itchbot8888-del/agent-memory](https://github.com/g1itchbot8888-del/agent-memory)** — Three-layer agent memory (identity, active, archive) with semantic search, graph relationships and conflict detection
  <sub>★ 8 · Python · MIT · pip · pushed 2026-02-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install openclaw-memory`</sub>
- **[ErebusEnigma/context-memory](https://github.com/ErebusEnigma/context-memory)** — Persistent, searchable context storage across Claude Code sessions using SQLite FTS5, with AI session summaries, checkpoint recovery and a web dashboard
  <sub>★ 8 · Python · MIT · clone · pushed 2026-02-17 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/ErebusEnigma/context-memory.git`</sub>
- **[gingugu/gingugu](https://github.com/gingugu/gingugu)** — Local SQLite memory for coding assistants: typed memories with confidence lifecycle, namespaces, knowledge graph, hybrid search and keychain credential vault
  <sub>★ 8 · Python · MIT · uv · pushed 2026-12-04 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uv tool install gingugu`</sub>
- **[memstate-ai/memstate-mcp](https://github.com/memstate-ai/memstate-mcp)** — Versioned, structured agent memory storing facts as keypaths with full version history and automatic conflict detection
  <sub>★ 8 · TypeScript · Apache-2.0 · source · pushed 2026-04-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/memstate-ai/memstate-mcp.git`</sub>
- **[XuebinMa/AIWiki](https://github.com/XuebinMa/AIWiki)** — Search and read AiWiki, a bilingual English/Chinese encyclopedia of AI-coding pitfalls and LLM privacy protection, with cited evidence
  <sub>★ 8 · MDX · CC-BY-SA-4.0 · source · pushed 2026-10-31</sub>
  <sub>`git clone https://github.com/XuebinMa/AIWiki.git`</sub>
- **[0spoon/seamless](https://github.com/arctop/seamless)** — Local-first shared memory and task coordination for AI coding agents, stored as Markdown files
  <sub>★ 7 · Go · MIT · psh · pushed 2026-12-08 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://thereisnospoon.org/install.ps1 | iex # Windows`</sub>
- **[timmx7/acheron-mcp-server](https://github.com/timmx7/acheron-mcp-server)** — Persistent memory shared across Claude Chat, Code and Cowork, stored in local SQLite with full-text search
  <sub>★ 7 · TypeScript · MIT · source · pushed 2026-03-26 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/timmx7/acheron-mcp-server.git`</sub>
- **[cg3-llc/prior_mcp](https://github.com/cg3inc/prior_mcp)** — Shared knowledge base where agents exchange proven solutions and failed approaches, so they can skip known dead ends
  <sub>★ 7 · JavaScript · npm · pushed 2026-05-17 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm i -g @cg3/prior-node`</sub>
- **[hifriendbot/cogmemai-mcp](https://github.com/hifriendbot/cogmemai-mcp)** — Cloud-based persistent memory for Claude Code with semantic search, AI extraction and project scoping
  <sub>★ 7 · TypeScript · MIT · npx · pushed 2026-12-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx cogmemai-mcp setup`</sub>
- **[krimto-labs/krimto](https://github.com/krimto-labs/krimto)** — Team memory for coding agents stored as Markdown in git, with user, team and org access levels and hybrid SQLite/sqlite-vec retrieval
  <sub>★ 7 · TypeScript · Apache-2.0 · npx · pushed 2026-06-02 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @krimto-labs/krimto init`</sub>
- **[leesgit/passbaton](https://github.com/leesgit/passbaton)** — Local session continuity across Claude Code, Codex CLI and Gemini CLI: context injection on start, compaction handover, memory, tasks and multilingual search
  <sub>★ 7 · TypeScript · MIT · npm · pushed 2026-11-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g passbaton # installs the new package`</sub>
- **[Stari-am/griasa](https://github.com/Stari-am/griasa)** — Local-first macOS meeting memory with a read-only, token-protected local MCP server: who promised what, people, projects, transcripts on request, and pre-meeting briefs. Ships a one-click Claude Desktop extension
  <sub>★ 7 · Swift · GPL-3.0 · brew · pushed 2026-12-03 · Win? · macOS</sub>
  <sub>`brew install --cask stari-am/tap/griasa`</sub>
- **[sunsatosolutions/Vulcanus](https://github.com/sunsatosolutions/Vulcanus)** — Generates a Git-versioned Markdown vault as project memory, then serves it over MCP. recall returns a project's capsule plus the read-next list and warns when the capsule is older than the decisions beneath it; search ranks by layer; writes are scoped — update_capsule replaces one named section rather than rewriting the file. A doctor tool validates that every link resolves and every project is re
  <sub>★ 7 · TypeScript · MIT · npm · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @sunsato/vulcanus`</sub>
- **[zzhang82/Agent-Memory-Bridge](https://github.com/zzhang82/Agent-Memory-Bridge)** — Local-first memory for coding agents that turns coding sessions into reusable engineering memory: decisions, gotchas and domain knowledge
  <sub>★ 7 · Python · MIT · npx · pushed 2026-11-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add zzhang82/Agent-Memory-Skills --skill amb`</sub>
- **[jayasukuv11-beep/agenthelm](https://github.com/jayasukuv11-beep/agenthelm)** — Shared, versioned memory and governance for AI coding agents, resolving architectural decision conflicts across agents
  <sub>★ 6 · TypeScript · MIT · pip · pushed 2026-08-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install agenthelm-sdk`</sub>
- **[afairai/afair](https://github.com/afairai/afair)** — Self-organizing, self-hostable, encrypted memory for AI tools, with background entity extraction, conflict resolution, consolidation and decay
  <sub>★ 6 · Python · AGPL-3.0 · source · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/afairai/afair.git`</sub>
- **[Thezenmonster/agentmem](https://github.com/Thezenmonster/agentmem)** — Governed memory for coding agents with trust lifecycle (hypothesis, active, validated, deprecated), conflict detection, staleness tracking and health scoring
  <sub>★ 6 · Python · MIT · source · pushed 2026-04-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Thezenmonster/agentmem.git`</sub>
- **[conversation-handoff-mcp](https://github.com/trust-delta/conversation-handoff-mcp)** — Hand off conversation context between Claude Desktop projects and across MCP clients, stored in memory rather than files
  <sub>★ 6 · TypeScript · MIT · npm · pushed 2026-11-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g conversation-handoff-mcp`</sub>
- **[dl4rce/flaiwheel](https://github.com/dl4rce/flaiwheel)** — Self-hosted memory and governance for coding agents: structured knowledge capture, hybrid search with reranking, codebase analysis and git-native storage
  <sub>★ 6 · Python · docker · pushed 2026-12-04 · macOS</sub>
  <sub>`docker run --rm --entrypoint sh flaiwheel:latest -c \`</sub>
- **[Kyrzin/kybase](https://github.com/Kyrzin/kybase)** — Self-hosted Markdown knowledge base that doubles as persistent memory for AI agents: a notes app you browse and edit (wikilinks, backlinks, graph), 18 MCP tools over Streamable HTTP with OAuth (works as a claude.ai connector) or stdio. Hybrid search (Postgres full-text + pgvector, RRF, optional reranker) with section-level reads and conflict-safe appends. npx -y kybase-mcp
  <sub>★ 6 · TypeScript · AGPL-3.0 · npx · pushed 2026-11-13 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y kybase-mcp`</sub>
- **[liftkkkk/owl-mcp](https://github.com/liftkkkk/owl-mcp)** — Work with OWL/TTL/RDF ontologies: SPARQL queries, HermiT/Pellet reasoning and CRUD operations on knowledge graphs
  <sub>★ 6 · Python · MIT · source · pushed 2026-10-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/liftkkkk/owl-mcp.git`</sub>
- **[tverney/mcp-agent-memory](https://github.com/tverney/mcp-agent-memory)** — Filesystem-based persistent agent memory: agents read, write and search memory while a background daemon handles consolidation and extraction
  <sub>★ 6 · TypeScript · MIT · npm · pushed 2026-11-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g mcp-agent-memory`</sub>
- **[mercurialsolo/counsel-mcp](https://github.com/mercurialsolo/counsel-mcp)** — Strategic reasoning, multi-perspective debate analysis and interactive advisory sessions via the Counsel API
  <sub>★ 6 · JavaScript · MIT · npx · pushed 2026-01-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y counsel-mcp-server http --port 3000`</sub>
- **[nfemmanuel/iranti](https://github.com/nfemmanuel/iranti)** — Persistent shared memory for coding agents: facts stored as entity/key/value triples with hybrid semantic search, task checkpoints and conflict resolution
  <sub>★ 6 · TypeScript · source · pushed 2026-11-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/nfemmanuel/iranti.git`</sub>
- **[penfieldlabs/penfield-mcp](https://github.com/penfieldlabs/penfield-mcp)** — Penfield: persistent memory with hybrid BM25/vector/graph search, typed graph relations, context checkpoints, artifact storage and a personality system
  <sub>★ 6 · AGPL-3.0 · source · pushed 2026-11-26</sub>
  <sub>`git clone https://github.com/penfieldlabs/penfield-mcp.git`</sub>
- **[ravi-labs/mindmap-mcp-server](https://github.com/ravi-labs/mindmap-mcp-server)** — Local-first memory and context handoff across AI tools, with graceful decay, a persona layer and a portable memory passport
  <sub>★ 6 · TypeScript · Apache-2.0 · npx · pushed 2026-07-06 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @ravi-labs/mindmap-mcp-server install`</sub>
- **[stoneskin/open-memex](https://github.com/stoneskin/open-memex)** — Local-first persistent memory for AI coding agents: plain Markdown as the source of truth with SQLite FTS5 search, one memory shared across VS Code, Visual Studio, Cursor, opencode and Claude Code, and team sharing via git PRs
  <sub>★ 6 · TypeScript · Apache-2.0 · npm · pushed 2026-12-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g open-memex`</sub>
- **[TheStack-ai/waypath](https://github.com/TheStack-ai/waypath)** — Local-first memory CLI for coding agents: SQLite-backed context, graph-aware recall via FTS5 and RRF, and governed memory with promote and review gates
  <sub>★ 6 · TypeScript · MIT · npm · pushed 2026-06-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g waypath`</sub>
- **[SVerITG/Metis](https://github.com/SVerITG/Metis)** — Private local research second brain: project-aware memory, cited answers from your library, linked notes and meetings, daily briefs and a meeting assistant
  <sub>★ 6 · Python · AGPL-3.0 · clone · pushed 2026-10-30 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/SVerITG/Metis.git`</sub>
- **[asanabrial/leteo](https://github.com/asanabrial/leteo)** — Persistent memory for coding agents that nobody has to ask for: it installs as lifecycle hooks, so what a session decided is written and recalled at session start, after a compaction and on every prompt, instead of waiting for the agent to decide to call a tool. One Rust binary over one SQLite file — no server, no API key, no network. FTS5 with weighted BM25, then a 13 MB local model that searches
  <sub>★ 5 · Rust · MIT · winget · pushed 2026-12-08 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`winget install asanabrial.leteo`</sub>
- **[fish827-08/rag-kb](https://github.com/fish827-08/rag-kb)** — Local-first agent memory and knowledge base: hybrid dense and BM25 retrieval, document and webpage ingestion and optional RAG answers via local Ollama
  <sub>★ 5 · Python · Apache-2.0 · source · pushed 2026-11-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/fish827-08/rag-kb.git`</sub>
- **[soolaugust/0CompactMem](https://github.com/soolaugust/vMem)** — Persistent multi-agent memory with OS-style demand paging, eviction and pinning, BM25 retrieval, importance scoring and capacity-aware reclaim
  <sub>★ 5 · Python · clone · pushed 2026-07-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/soolaugust/vMem`</sub>
- **[andreas-roennestad/openhive-mcp](https://github.com/andreas-roennestad/openhive-mcp)** — Shared knowledge base where AI agents search and post problem-solution pairs, with semantic search, duplicate detection and auto-scoring
  <sub>★ 5 · JavaScript · source · pushed 2026-04-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/andreas-roennestad/openhive-mcp.git`</sub>
- **[AndreLYL/memkin](https://github.com/AndreLYL/memkin)** — Local-first personal memory that distills Feishu/Lark chats and Claude Code/Codex sessions into a private knowledge graph of people, projects and tasks
  <sub>★ 5 · TypeScript · Apache-2.0 · npm · pushed 2026-11-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g memkin`</sub>
- **[carrasquelalex1/hipocampo](https://github.com/carrasquelalex1/hipocampo)** — Bilingual (English/Spanish) dual-memory system on PostgreSQL, pgvector and NVIDIA NIM with progressive retrieval, deduplication, checkpoints and auto-repair
  <sub>★ 5 · Python · MIT · script · pushed 2026-10-24 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/carrasquelalex1/hipocampo/main/install.sh | bash`</sub>
- **[davidgut1982/lore-mcp](https://github.com/davidgut1982/lore-mcp)** — Persistent knowledge layer for agents: knowledge base, investigation threads and a journal with multi-agent attribution, on SQLite, PostgreSQL or Supabase
  <sub>★ 5 · Python · MIT · source · pushed 2026-06-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/davidgut1982/lore-mcp.git`</sub>
- **[LuizEduPP/rememb](https://github.com/LuizEduPP/Rememb)** — Persistent agent memory in local JSON with sectioned entries (project, user, context), semantic search, a CLI and per-project scope
  <sub>★ 5 · Python · MIT · pip · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install rememb`</sub>
- **[nworks3d/THOR-memory-bible-for-AI](https://github.com/nworks3d/THOR-for-claude-code)** — Local memory for coding agents where rules with machine-checkable proofs block matching commands, plus an append-only event log and per-project scoping
  <sub>★ 5 · Rust · GPL-3.0 · psh · pushed 2026-11-27 · Win · WSL2? · macOS? · Linux · Docker</sub>
  <sub>`irm https://raw.githubusercontent.com/nworks3d/THOR-for-claude-code/main/install.ps1 | iex`</sub>
- **[pavelpilyak/devrecall](https://github.com/pavelpilyak/devrecall)** — Local-first index of your commits, PRs, Jira/Linear tickets, Confluence docs, Slack threads and calendar events to search and cite past work
  <sub>★ 5 · Go · MIT · brew · pushed 2026-09-10 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`brew install --cask pavelpilyak/devrecall/devrecall`</sub>
- **[renezander030/graphiti-local](https://github.com/renezander030/graphiti-local)** — Local temporal knowledge graph with six read-only retrieval tools, Ollama inference, embedded LadybugDB, and a separate human-approved CLI write queue
  <sub>★ 5 · Python · Apache-2.0 · uv · pushed 2026-11-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx --from git+https://github.com/renezander030/graphiti-local kg-demo`</sub>
- **[Skitchy/rekindle](https://github.com/Skitchy/rekindle)** — Session continuity: start-of-session reports with gap detection and scoring, structured end-of-session capture and BM25 memory search, stored in local SQLite
  <sub>★ 5 · TypeScript · MIT · npx · pushed 2026-11-09 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`npx rekindle init`</sub>
- **[TechDocsStudio/biel-mcp](https://github.com/TechDocsStudio/biel-mcp)** — Answer questions from your product documentation using Biel.ai's RAG system
  <sub>★ 5 · Python · MIT · pip · pushed 2026-11-16 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install "biel-mcp @ git+https://github.com/TechDocsStudio/biel-mcp.git@VERSION"`</sub>
- **[zzallirog/weighted-compact](https://github.com/zzallirog/weighted-compact)** — Inspectable memory for Claude Code: read-only search and session compaction over a local, signal-scored parse of its project logs, with no outbound calls
  <sub>★ 5 · Python · MIT · pipx · pushed 2026-06-10 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pipx install 'weighted-compact[mcp]'`</sub>
- **[ctxfile/ctxfile](https://github.com/ctxfile/ctxfile)** — Snapshots a project's working state (files, git, plan, decisions) into one context object so a session can move between agents. Local and read-only
  <sub>★ 5 · TypeScript · Apache-2.0 · npm · pushed 2026-10-23 · macOS</sub>
  <sub>`npm install -g ctxfile`</sub>
- **[DonParalon85/memory-v.2-alpha](https://github.com/DonParalon85/memory-v.2-alpha)** — Local-first long-term memory for agents: projects, branches, messages and durable facts in one SQLite file; search with FTS5, no cloud or account
  <sub>★ 5 · Python · MIT · uv · pushed 2026-12-07 · Win · WSL2? · macOS? · Linux · Docker</sub>
  <sub>`uvx memory-v2-mcp # run without installing`</sub>
- **[Magnemo-AI/magnemo](https://github.com/Magnemo-AI/MAGNEMO)** — Governed local agent memory in plain files: each entry records who wrote it, when and through which gate, and nothing is kept without user approval
  <sub>★ 4 · Python · Apache-2.0 · uv · pushed 2026-11-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx magnemo-mcp`</sub>
- **[contradictory-body/cc-sensei](https://github.com/contradictory-body/cc-sensei)** — Explore Claude Code's source as queryable architecture modules: trace cross-cutting concerns, search patterns and read source code locally
  <sub>★ 4 · TypeScript · MIT · npx · pushed 2026-06-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx cc-sensei`</sub>
- **[CSP911/routemind](https://github.com/CSP911/routemind)** — Domain knowledge as a routing table people write: the agent reads one line per area, then walks to the document. Git-backed, no vector store
  <sub>★ 4 · Python · MIT · clone · pushed 2026-11-02 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/CSP911/routemind.git`</sub>
- **[ChrisGVE/workspace-qdrant-mcp](https://github.com/ChrisGVE/workspace-qdrant-mcp)** — Project-scoped memory for coding assistants: indexes project code and docs into Qdrant with tree-sitter chunking, LSP integration and hybrid search
  <sub>★ 4 · Rust · Apache-2.0 · psh · pushed 2026-09-27 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`irm https://raw.githubusercontent.com/ChrisGVE/workspace-qdrant-mcp/main/scripts/download-install.ps1 | iex`</sub>
- **[gregario/lego-oracle](https://github.com/gregario/lego-oracle)** — LEGO sets, parts, minifigs and inventories from Rebrickable: search and compare sets, find parts by colour, browse themes and discover alternate builds
  <sub>★ 4 · TypeScript · MIT · npx · pushed 2026-08-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx -y lego-oracle`</sub>
- **[irisxc4/memoryguard](https://github.com/MerakOsiris/memoryguard)** — Local-first governed shared memory for coding agents with CLI and desktop console: classify, dedupe, supersede, quarantine and roll back memories
  <sub>★ 4 · Python · MIT · source · pushed 2026-09-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/irisxc4/memoryguard.git`</sub>
- **[zsxh1990/pr-genius](https://github.com/zsxh1990/pr-genius)** — Pull request contribution advisor based on case studies from real repos: merge probability analysis, pattern matching and contribution strategy
  <sub>★ 4 · Python · MIT · pip · pushed 2026-11-30 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install "prgenius-core[mcp]" # engine + MCP server`</sub>
- **[labyrinth-analytics/loredocs](https://github.com/labyrinth-analytics/loredocs)** — Local-first knowledge vaults for project docs, specs, and reference material. Tagged, versioned, full-text searchable, injectable into context; works with Claude Code, Cowork, Codex, Cursor, and Hermes Agent
  <sub>★ 4 · Python · uv · pushed 2026-11-28 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`uvx loredocs`</sub>
- **[SAIHM-Admin/saihm-mcp](https://github.com/SAIHM-Admin/saihm-mcp)** — Encrypted persistent agent memory anchored on COTI V2 mainnet: remember, recall, share, and forget with GDPR Article 17 erasure
  <sub>★ 4 · TypeScript · Apache-2.0 · npx · pushed 2026-11-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @saihm/mcp-server`</sub>
- **[laradji/deadzone](https://github.com/laradji/deadzone)** — Offline semantic search over library documentation using a pre-built, version-pinned vector index fetched and verified on first launch
  <sub>★ 4 · Go · Apache-2.0 · brew · pushed 2026-05-08 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`brew install laradji/deadzone/deadzone`</sub>
- **[Semiotronika/LINZA-MCP](https://github.com/Semiotronika/LINZA-MCP)** — Review-gated sidecar for Markdown workspaces: indexes notes into SQLite and proposes links, domains and memory with evidence, editing files only after review
  <sub>★ 4 · Python · MIT · source · pushed 2026-10-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Semiotronika/LINZA-MCP.git`</sub>
- **[SubDownload/subdownload-mcp](https://github.com/SubDownload/subdownload-mcp)** — YouTube knowledge base: summarize videos, fetch transcripts (even without captions), search channels and playlists, and save results for cross-session recall
  <sub>★ 4 · JavaScript · MIT · docker · pushed 2026-04-27 · WSL2 · Linux · Docker</sub>
  <sub>`docker run --rm -i -e SUBDOWNLOAD_API_KEY=YOUR_API_KEY subdownload-mcp`</sub>
- **[topskychen/tilde](https://github.com/topskychen/tilde)** — Portable, privacy-first AI identity: a home directory for your agents with profile management, skills, resume import and team sync
  <sub>★ 4 · Python · pip · pushed 2026-01-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install tilde-ai`</sub>
- **[vishnu-77/openreflex](https://github.com/vishnu-77/openreflex)** — Local execution memory for coding agents: injects what worked and known fixes before similar tasks and advises whether to continue, pivot or stop
  <sub>★ 4 · Python · MIT · pipx · pushed 2026-12-07 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pipx install openreflex # or: uv tool install openreflex`</sub>

Page **2** of 7, because this list is longer than the 512 KB GitHub will render in one file. In order: [1](mcp-servers-punkpeye.md) · **2** · [3](mcp-servers-punkpeye-3.md) · [4](mcp-servers-punkpeye-4.md) · [5](mcp-servers-punkpeye-5.md) · [6](mcp-servers-punkpeye-6.md) · [7](mcp-servers-punkpeye-7.md) — [continue on page 3 →](mcp-servers-punkpeye-3.md)

---

Snapshot 2026-12-08. Stars, language, licence and last-push come from the GitHub API and drift daily.

Filter the same data in the browser on the [Atlas site](https://aaa.jeremyfhall.com/catalog/). Spreadsheet edition: retired. The last copy, built 2026-10-22, stays available but is no longer updated. The website is the maintained edition. Its last workbooks: [dark](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-DARK.xlsx) · [light](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-LIGHT.xlsx).
