# 🛡️ CipherWatch

<div align="center">

```
  ██████╗██╗██████╗ ██╗  ██╗███████╗██████╗ ██╗    ██╗ █████╗ ████████╗ ██████╗██╗  ██╗
 ██╔════╝██║██╔══██╗██║  ██║██╔════╝██╔══██╗██║    ██║██╔══██╗╚══██╔══╝██╔════╝██║  ██║
 ██║     ██║██████╔╝███████║█████╗  ██████╔╝██║ █╗ ██║███████║   ██║   ██║     ███████║
 ██║     ██║██╔═══╝ ██╔══██║██╔══╝  ██╔══██╗██║███╗██║██╔══██║   ██║   ██║     ██╔══██║
 ╚██████╗██║██║     ██║  ██║███████╗██║  ██║╚███╔███╔╝██║  ██║   ██║   ╚██████╗██║  ██║
  ╚═════╝╚═╝╚═╝     ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝ ╚══╝╚══╝ ╚═╝  ╚═╝   ╚═╝    ╚═════╝╚═╝  ╚═╝
```

### **Zero-Payload Insider Threat Detection & Behavioral Telemetry Analytics**

[![CI](https://img.shields.io/github/actions/workflow/status/GhananilShirpurkar/Cipher-Watch/ci.yml?branch=main&style=for-the-badge&label=CI)](https://github.com/GhananilShirpurkar/Cipher-Watch/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110%2B-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React 18](https://img.shields.io/badge/React-18-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://react.dev/)
[![Vite](https://img.shields.io/badge/Vite-6.0-646CFF?style=for-the-badge&logo=vite&logoColor=white)](https://vitejs.dev/)
[![Google Gemini](https://img.shields.io/badge/Google%20Gemini-2.5%20Flash-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)
[![Zero Payload](https://img.shields.io/badge/Privacy-Zero--Payload%20Guarantee-brightgreen?style=for-the-badge)](#-zero-payload-privacy-guarantee)

<br/>

**CipherWatch** solves the insider threat dilemma by decoupling threat detection from invasive payload inspection.  
Traditional DLP software operates like spyware—scraping screens, logging keystrokes, and inspecting private files.  
CipherWatch reconstructs attack sequences using **pure metadata topology, session graphs, and behavioral anomaly AI**.

[Privacy Guarantee](#-zero-payload-privacy-guarantee) •
[Key Highlights](#-key-highlights) •
[Architecture](#-architecture) •
[Threat Engine](#-threat-analytics-engine) •
[Design Decisions](#-design-decisions) •
[Gemini AI Explainer](#-google-gemini-incident-explainer) •
[Quick Start](#-quick-start) •
[Agent CLI](#-endpoint-agent-cli) •
[Attack Simulator](#-attack-simulation-suite) •
[Detection Accuracy](#-detection-accuracy) •
[API Reference](#-api-reference)

</div>

---

## 🛡️ Zero-Payload Privacy Guarantee

Enterprise Data Loss Prevention (DLP) solutions historically suffer from employee distrust and compliance liability under GDPR, CCPA, and HIPAA due to intrusive surveillance. **CipherWatch is built from the ground up on a Zero-Payload Privacy Architecture:**

### Comprehensive Privacy Specification

| Data Category | Monitored by CipherWatch? | Captured Attributes | What We NEVER Touch |
| :--- | :---: | :--- | :--- |
| **Filesystem** | ✅ **METADATA ONLY** | Action (`create`, `modify`, `delete`), Extension (`.7z`, `.py`), Size delta | 🚫 File content, code, document text |
| **Process Tree** | ✅ **METADATA ONLY** | Process name, PID, PPID, CLI flags, CPU/RAM % | 🚫 In-memory buffers, variables, memory dumps |
| **USB Storage** | ✅ **METADATA ONLY** | `vendor_id`, `product_id`, device label, mount path | 🚫 Stored file contents on USB drives |
| **Network Egress** | ✅ **METADATA ONLY** | Destination IP/host, remote port, egress byte volume | 🚫 Packet payloads, TLS/SSL decrypted streams |
| **Keystrokes** | 🚫 **NEVER** | None | 🚫 No keylogger hooks or input sniffing |
| **Display / Screen** | 🚫 **NEVER** | None | 🚫 No screenshots or frame buffer reads |
| **Clipboard** | 🚫 **NEVER** | Burst counter only (copy count metric) | 🚫 No copied strings, passwords, or images |

```
┌──────────────────────────────────────────────────────────────────────────────┐
│                         CIPHERWATCH PRIVACY BOUNDARY                         │
│                                                                              │
│    [ COLLECTED METADATA ]                    [ FORBIDDEN PAYLOADS ]          │
│    • File paths & extensions                 ✗ File contents or text         │
│    • Byte size changes & deltas              ✗ Screen captures / video       │
│    • Process names, PIDs & CLI flags         ✗ Keystrokes & passwords        │
│    • USB Vendor ID & Product ID              ✗ Clipboard contents            │
│    • Socket destinations & byte counts       ✗ Audio / Microphone streams    │
│    • User ID & Device UUID                   ✗ Email body or chat messages   │
└──────────────────────────────────────────────────────────────────────────────┘
```

---

## ⚡ Key Highlights

- 🔒 **Zero-Payload Privacy Guarantee:** Strictly monitors metadata streams (*file paths, extensions, byte deltas, process lineage, USB descriptors, socket counters*). Never reads file contents, captures screen frames, or monitors keystrokes.
- 🕸️ **Topological Session Graph Correlator:** Constructs Directed Acyclic Graphs (DAGs) using `NetworkX` to link multi-stage exfiltration chains (*Process Launch $\rightarrow$ Bulk Archive Creation $\rightarrow$ USB Storage Mount $\rightarrow$ Outbound Egress*).
- 🧠 **Hybrid Anomaly Engine:** Combines statistical per-user baseline deviations ($Z$-scores) with unsupervised `Isolation Forest` machine learning (`scikit-learn`).
- 🤖 **Google Gemini 2.5 Flash Incident Explainer:** Generates automated, plain-English executive briefings for SOC analysts with root-cause analysis, intent classification, and concrete containment actions.
- 🎯 **Pre-Loaded MITRE-Aligned Behavior Playbooks:** Built-in detection models for USB Exfiltration, Cloud Egress, Ransomware Staging, Credential Access, and Insider Reconnaissance.
- 🖥️ **Standalone Linux Endpoint Daemon:** Standalone Python/PyInstaller background service featuring kernel filesystem hooks (`watchdog`), process monitoring (`psutil`), and USB hotplug detection.
- 📊 **Real-Time SOC Console:** High-density React 18 + Vite dashboard with live fleet telemetry streams, risk matrices, interactive timeline inspection, and alert simulation.
- 📧 **Automated Alerting & Cooldown Management:** Instant security alerts dispatched via Resend API with intelligent 1-hour anti-spam cooldown protection.
- 🧪 **Built-In Attack Simulation Engine:** Test detection capabilities immediately using automated scenarios (`normal_day`, `exfil_burst`, `slow_drip`).

---

## 🏗 Architecture

```mermaid
flowchart TD
    subgraph Endpoint ["Target Workstation (Linux / macOS / Windows)"]
        FS[Filesystem Monitor\nwatchdog] --> AG[Agent Collector Daemon\ncipherwatch-agent]
        PROC[Process Monitor\npsutil] --> AG
        USB[USB Hotplug Monitor\nsysfs / udev] --> AG
        NET[Network Egress Monitor\nsockets] --> AG
        AG -->|HTTPS / Bearer Auth Token| API[FastAPI Ingestion Gateway\n/api/v1/agent/events]
    end

    subgraph Backend ["CipherWatch Orchestration Backend"]
        API --> Cache[(Auth & Token TTL Cache)]
        API --> DB[(SQLite / Supabase PostgreSQL)]
        
        subgraph Pipeline ["Threat Intelligence & Analytics Pipeline"]
            SC[Session Correlator] --> DAG[NetworkX Session DAG]
            DAG --> Rules[Heuristic Rule Engine]
            DAG --> ML[Isolation Forest ML & Baselines]
            Rules --> Scorer[Composite Risk Scorer\n0 - 100%]
            ML --> Scorer
            Scorer --> Intent[Behavior Intent Classifier]
            Intent --> Explainer[Google Gemini 2.5 Flash\nIncident Explainer]
        end
        
        DB <--> Pipeline
        Pipeline --> Alerts[Alert & Notification Service]
    end

    subgraph Operations ["SOC Analyst Experience"]
        Alerts -->|Resend API| Email[HTML Alert Dispatch]
        Backend -->|REST API / JSON| UI[React 18 + Vite SOC Dashboard]
        UI -->|Acknowledge / Mitigate| Backend
    end
```

### Telemetry Processing Lifecycle

```
 ┌────────────────┐     ┌────────────────┐     ┌────────────────┐     ┌────────────────┐
 │ 1. Kernel Hook │ ──> │ 2. Ingestion   │ ──> │ 3. DAG Graph   │ ──> │ 4. Gemini AI   │
 │    Metadata    │     │    & Token Auth│     │    Correlation │     │    Briefing    │
 └────────────────┘     └────────────────┘     └────────────────┘     └────────────────┘
   • watchdog             • Bearer Hash TTL      • NetworkX DAG         • Gemini 2.5 Flash
   • psutil               • SQLite / Supabase    • Isolation Forest     • Plain-English SOC
   • USB Hotplug          • Multi-Tenant Org     • Rule Boosters        • Remediation Steps
```

---

## 🧠 Threat Analytics Engine

CipherWatch evaluates endpoint sessions across multiple analytical layers to prevent false positives while catching subtle data staging:

### 1. Topological Session Graph (`NetworkX`)
Instead of evaluating events in isolation, CipherWatch builds a Directed Acyclic Graph of session interactions:
- **Node Types:** Process nodes, File nodes, Device nodes, Network nodes.
- **Edges:** Parent-child execution, filesystem modification, mount interactions, socket transfers.
- **Pattern Queries:** Detects high-risk sequences, such as an unapproved binary archiving files in sensitive directories (`/Finance`, `/SourceCode`) immediately followed by an external USB device connection.

### 2. Isolation Forest & Statistical Baselines
- **Unsupervised Anomaly Model:** Pre-trained `IsolationForest` estimator evaluates session multi-dimensional feature vectors (file mutation frequency, archive ratio, egress volume, off-hours execution).
- **Longitudinal Baseline Tracker:** Computes per-user rolling averages and flags statistical deviations ($Z$-score $> 2.5$).
- **Deterministic 0% Baseline:** Completely idle systems or routine developer workflows produce a baseline zero score.

### 3. Pre-Configured MITRE-Aligned Behavior Playbooks

```
├── 📁 Suspicious Reconnaissance & Discovery   (MITRE T1083 / T1057)
├── 📁 USB Data Exfiltration                   (MITRE T1052.001)
├── 📁 Ransomware Staging & Attack Chain       (MITRE T1486)
├── 📁 Insider Data Collection                 (MITRE T1005 / T1074)
├── 📁 Credential Theft & Privilege Escalation (MITRE T1003 / T1068)
└── 📁 Cloud Data Exfiltration                 (MITRE T1567)
```

---

## 🧭 Design Decisions

- **Why Z-Score + Isolation Forest Hybrid?**
  Static thresholds generate alert fatigue when legitimate developer workloads spike, while pure ML models lack interpretability and cold-start context. Combining per-user statistical baselines ($Z$-score deviations in [baseline_engine.py](backend/analytics/baseline_engine.py) and [feedback_adapter.py](backend/engine/feedback_adapter.py)) with an unsupervised 5-feature `IsolationForest` ([isolation_forest.py](backend/analytics/isolation_forest.py)) catches novel multi-dimensional anomalies while adapting sensitivity to each user's confirmed false-positive history.
- **Why NetworkX DAG vs. a Pure Rule Engine?**
  Flat rule engines evaluate events in isolation and miss low-signal multi-step chains (or misfire on single benign actions). Modeling each session as a directed graph (`User -> Session -> Archive -> Destination`) with [SessionGraphBuilder](backend/graph/session_graph.py) and [GraphPatternQueryEngine](backend/graph/pattern_queries.py) enables causal path detection (`TRIPLE_EXFILTRATION_CHAIN`, `STAGED_ARCHIVE_EXFILTRATION`, `SCREEN_CLIPBOARD_EXFILTRATION`) and partial-match scoring multipliers (`1.25x`–`1.50x`) across correlated steps.
- **Why Zero-Payload (Metadata-Only)?**
  Inspecting file contents, keystrokes, or screen captures creates severe GDPR/CCPA/HIPAA compliance scope and erodes employee trust. Restricting telemetry to structural metadata (extensions, byte deltas, process lineage, USB IDs, destination categories) prevents sensitive data from ever entering the analytics store or LLM prompts while preserving full attack-chain visibility.
- **Why MITRE ATT&CK Alignment?**
  Mapping behavioral FSM stages in [backend/behavior_templates/](backend/behavior_templates/) to MITRE ATT&CK technique IDs (e.g., `T1005`, `T1560`, `T1041`, `T1486`, `T1567`) gives SOC analysts standardized, immediately actionable context that integrates directly with existing SIEM/SOAR triage workflows and incident playbooks.

---

## 🤖 Google Gemini Incident Explainer

CipherWatch features deep integration with the **Google Gemini API** (`gemini-2.5-flash` via the official `google-genai` SDK).

When an endpoint session triggers a high or critical alert, the Incident Explainer synthesizes session graph topology, heuristic rule activations, and machine learning telemetry into an actionable report:

```markdown
### Executive Overview
CipherWatch detected a CRITICAL severity security incident (Risk Score: 94.20%) for user `usr_eve`. 
The correlated endpoint session matches operational pattern: Exfiltration Staging.

### Key Telemetry Highlights
- Creation of encrypted archive file (.7z, 150 MB) in sensitive directory: /Finance/Q3_Audit.
- External USB storage device insertion recorded: SanDisk Ultra (Vendor: 0x0781, Product: 0x5581).
- Outbound network connection initiated to unrecognized host: anonfiles.com (Port 443).

### Risk Analysis & Intent Assessment
The hybrid risk engine flagged this session due to rapid sequence timing (< 15 mins) between archive 
generation and mass storage attachment. The observed behavior strongly correlates with MITRE T1052.001.

### Recommended SOC Actions
1. Host Isolation: Enforce network quarantine on workstation `WIN-FINANCE-02`.
2. Hardware Audit: Immediately confiscate external storage device mounted at `/Volumes/EXT_DRIVE_EXFIL`.
3. Account Suspension: Temporarily revoke Active Directory credentials for `usr_eve`.
```

> **Self-Healing Fallback:** If a Gemini API key is not configured, CipherWatch automatically falls back to a deterministic rule-based synthesis engine, ensuring zero disruption to SOC operations.

---

## ⚡ Quick Start

You can run CipherWatch in **less than 2 minutes** using any of the three approaches below:

### Prerequisites
- **Python:** 3.10, 3.11, or 3.12 (`uv` package manager recommended)
- **Node.js:** v18.0 or higher + `npm`
- **OS:** Linux (Ubuntu/Debian/Fedora/Arch), macOS, or Windows

---

### Option A: One-Command Master Demo (Recommended)

Clone the repository and run the automated bash orchestrator. This initializes the database, starts the FastAPI backend, injects an automated attack scenario, and readies the dashboard:

```bash
# 1. Clone the repository
git clone https://github.com/GhananilShirpurkar/Cipher-Watch.git
cd CipherWatch

# 2. Run the demo script (uses uv)
chmod +x scripts/demo_run.sh
./scripts/demo_run.sh
```

In a second terminal, start the SOC Analyst Dashboard:

```bash
cd frontend
npm install
npm run dev
```

Open **`http://localhost:5173`** in your browser.

---

### Option B: Python Supervisor (`start.py`)

A cross-platform Python runner that launches both the backend and frontend simultaneously:

```bash
# 1. Install dependencies
uv venv && source .venv/bin/activate    # or: python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 2. Run the supervisor
python start.py
```

---

### Option C: Manual Development Setup

If you prefer to run services individually:

#### 1. Backend Ingestion Server
```bash
# Set up Python environment
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Configure environment
cp .env.example .env

# Initialize database schema
python -c "from backend.db.session import init_db; init_db()"

# Start FastAPI server
uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
```
API Documentation will be live at **`http://localhost:8000/docs`**.

#### 2. Frontend SOC Dashboard
```bash
cd frontend
npm install
npm run dev
```
Access the dashboard at **`http://localhost:5173`**.

---

## 🖥️ Endpoint Agent CLI

The CipherWatch endpoint daemon (`cipherwatch-agent`) runs on monitored endpoints. It provides an intuitive CLI:

```
$ cipherwatch-agent --help

usage: cipherwatch-agent [-h] [-v] {setup,dev,start,stop,restart,status,sync,logs,uninstall,version} ...

CipherWatch Standalone Linux Endpoint Security Agent CLI
```

### Agent Commands

| Command | Usage | Description |
| :--- | :--- | :--- |
| `setup` | `cipherwatch-agent setup` | Interactive wizard to enroll the agent with server URL & organization key |
| `dev` | `cipherwatch-agent dev` | Run agent in the foreground with verbose logs (ideal for testing) |
| `start` | `sudo cipherwatch-agent start` | Start the background `systemd` daemon service |
| `status` | `cipherwatch-agent status` | Display real-time telemetry stats, connection state & uptime |
| `sync` | `cipherwatch-agent sync` | Trigger an immediate heartbeat handshake and configuration sync |
| `logs` | `cipherwatch-agent logs -n 50` | Stream the last 50 log lines from `/var/log/cipherwatch/` |
| `stop` | `sudo cipherwatch-agent stop` | Safely stop the background daemon |
| `uninstall` | `sudo cipherwatch-agent uninstall --purge` | Remove binary, clean systemd units, and purge `/etc/cipherwatch` |

### Building the Standalone Linux Binary

To package the agent into a single C-compiled / PyInstaller executable:

```bash
chmod +x build.sh
./build.sh

# Output executable and systemd unit files are located in build/
cd build
sudo ./install.sh
```

---

## 🧪 Attack Simulation Suite

CipherWatch includes a built-in attack generator (`simulator/`) to test detection algorithms without compromising live machines:

```bash
# Simulate a routine, benign developer day (Low risk score < 0.25)
python -m simulator.main --scenario normal_day --delay 0.1

# Simulate high-risk mass archive & USB exfiltration burst (Critical risk score > 0.85)
python -m simulator.main --scenario exfil_burst --delay 0.2

# Simulate multi-hour low-and-slow data drip
python -m simulator.main --scenario slow_drip --delay 0.1
```

Watch the **SOC Dashboard** update dynamically as risk scores surge, session graphs populate, and critical threat alerts dispatch in real time!

---

## 📊 Detection Accuracy

Measured by running `PYTHONPATH=. python simulator/main.py --scenario <name> --delay 0.0` against a clean FastAPI + SQLite backend instance (`ThreatEngine`, `PredictiveBehaviorEngine`, and `CompositeRiskEngine`):

| Scenario | Events | Ingestion Alerts | Behavioral Sessions | Composite Risk Score | Notes |
|---|---:|---:|---:|---:|---|
| `normal_day` | 4 | 0 | 0 | 14.3 / 100 | Zero-FP baseline (`Routine Workspace Activity`); routine `.py`/`.md` edits & `github.com` egress |
| `exfil_burst` | 4 | 1 | 1 | 47.7 / 100 | Triggers `USB_REMOVABLE_STORAGE_MOUNT` (`warning`), starts `usb_data_exfiltration` (Stage 1/5), matches `TRIPLE_EXFILTRATION_CHAIN` (`USB Exfiltration Staging`) |
| `slow_drip` | 8 | 0 | 0 | 31.2 / 100 | 8 encrypted `.tar.gz` HR archives over 8h stay below `FSRapidBurstRule` (15 events/30s); flagged as `Mass Archive Staging` with elevated `IsolationForest` score (`0.65` vs `0.27` baseline) |

> **Note:** Single-batch ingestion via `simulator/main.py` posts each scenario's event list in one `POST /api/agents/{id}/events` payload. In multi-day operation, `LongitudinalTracker` adds up to `10.0` extra drift points to `CompositeRiskEngine` (`50.7 / 100` on `exfil_burst` with destination tracking).

---

## ⚙ Configuration (`.env`)

Configure CipherWatch via environment variables or a root `.env` file:

```ini
# ==============================================================================
# Database Configuration
# ==============================================================================
# SQLite (Local Development Default)
DATABASE_URL=sqlite:///./cipherwatch.db

# Supabase / PostgreSQL (Production)
# DATABASE_URL=postgresql://postgres.xxx:[PASSWORD]@aws-0-ap-northeast-2.pooler.supabase.com:6543/postgres
# SUPABASE_URL=https://xxx.supabase.co
# SUPABASE_KEY=your_supabase_anon_key

# ==============================================================================
# Security & JWT Secrets
# ==============================================================================
JWT_SECRET_KEY=cipherwatch_super_secret_production_key_change_me
JWT_ALGORITHM=HS256
JWT_EXPIRY_HOURS=24

# ==============================================================================
# AI & Incident Explanation (Google Gemini)
# ==============================================================================
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-2.5-flash

# ==============================================================================
# Email & Alerting (Resend API)
# ==============================================================================
RESEND_API_KEY=re_your_resend_api_key
SENDER_EMAIL=alerts@yourverifieddomain.com

# ==============================================================================
# Operational Flags
# ==============================================================================
DEBUG=true
LOG_LEVEL=INFO
```

---

## 📡 API Reference

Interactive OpenAPI documentation is accessible at **`http://localhost:8000/docs`**.

### Key Endpoints

| Category | Method | Endpoint | Description |
| :--- | :---: | :--- | :--- |
| **Agent** | `POST` | `/api/v1/agent/{id}/heartbeat` | Agent heartbeat & online status beacon |
| **Agent** | `POST` | `/api/v1/agent/{id}/events` | Ingest batched filesystem, process, USB & network events |
| **Agent** | `GET` | `/api/v1/agent/{id}/config` | Retrieve remote agent monitoring policy |
| **Alerts** | `GET` | `/api/alerts` | List all active threat alerts and risk verdicts |
| **Alerts** | `GET` | `/api/alerts/{id}/explanation` | Fetch Gemini AI plain-English incident narrative |
| **Alerts** | `POST` | `/api/alerts/{id}/feedback` | Submit SOC analyst verdict (`benign` / `malicious`) |
| **Admin** | `GET` | `/api/admin/systems` | Fleet inventory with status, risk score & OS info |
| **Admin** | `GET` | `/api/admin/systems/{id}/timeline`| Chronological metadata event history for an endpoint |
| **Admin** | `POST` | `/api/admin/email/test` | Trigger interactive Resend alert email test |
| **Behavior** | `GET` | `/api/behavioral/templates` | List pre-loaded MITRE attack behavior playbooks |
| **Auth** | `POST` | `/api/auth/login` | SOC analyst JWT login |

---

## 🗂 Project Structure

```
CipherWatch/
├── agent/                          # Standalone Endpoint Agent
│   ├── cli.py                      # Interactive CLI (setup, dev, start, status, sync)
│   ├── config.py                   # Agent configuration & privacy boundaries
│   ├── monitors/                   # Multithreaded telemetry collectors
│   │   ├── filesystem.py           # Kernel filesystem watchdog
│   │   ├── process.py              # Process tree & execution lineage (psutil)
│   │   ├── usb.py                  # USB storage device hotplug monitor
│   │   └── network.py              # Socket count & egress byte counters
│   ├── publisher.py                # Retry-capable HTTPS event transmitter
│   └── service.py                  # Systemd daemon manager
├── backend/                        # FastAPI Orchestration Engine
│   ├── analytics/                  # Threat intelligence core
│   │   ├── threat_engine.py        # Threat pipeline coordinator
│   │   ├── risk_scorer.py          # Composite risk scoring (0-100%)
│   │   ├── isolation_forest.py     # Scikit-learn unsupervised anomaly model
│   │   ├── baseline_engine.py      # User baseline deviation tracking (Z-scores)
│   │   └── rule_engine.py          # Multi-variable heuristic rules
│   ├── behavior_templates/         # MITRE-aligned insider threat playbooks
│   ├── graph/                      # Topological Session Graph Engine
│   │   ├── session_graph.py        # NetworkX DAG event linkage
│   │   └── pattern_queries.py      # Staging & exfiltration graph queries
│   ├── llm/                        # GenAI SOC Analyst Assistant
│   │   ├── incident_explainer.py   # Google Gemini 2.5 Flash synthesis engine
│   │   └── prompt_builder.py       # Security prompt template builder
│   ├── routes/                     # REST API route handlers
│   ├── db/                         # SQLAlchemy database models & sessions
│   └── main.py                     # FastAPI application entrypoint
├── frontend/                       # React 18 + Vite SOC Dashboard
│   ├── src/
│   │   ├── components/             # High-density SOC views & widgets
│   │   │   ├── AdminDashboard.jsx  # Fleet overview & risk matrix
│   │   │   ├── UserDetailDashboard.jsx # Endpoint deep-dive investigation
│   │   │   ├── SessionTimeline.jsx # Unified event timeline
│   │   │   └── NotificationCenter.jsx # Alert feeds & email previews
│   │   ├── index.css               # Cyber-brutalist theme & animations
│   │   └── App.jsx                 # Application shell & routing
│   └── vite.config.js              # Vite build configuration
├── simulator/                      # Synthetic Scenario Injection Suite
│   ├── scenarios.py                # Pre-defined test attack scenarios
│   ├── injector.py                 # Direct API event poster
│   └── main.py                     # Simulator CLI entrypoint
├── scripts/                        # Automation & Migration Tools
│   ├── demo_run.sh                 # Master one-command demo runner
│   └── migrate_multi_agent.py      # Multi-tenant migration helper
├── pyproject.toml                  # Python package specifications
├── requirements.txt                # Pip dependency manifest
└── build.sh                        # Linux agent packaging script
```

---

## 🛠 Tech Stack

| Domain | Technology | Rationale |
| :--- | :--- | :--- |
| **Backend Framework** | [FastAPI](https://fastapi.tiangolo.com/) | Async high-throughput ingestion with native Pydantic v2 validation |
| **Frontend Framework** | [React 18](https://react.dev/) + [Vite](https://vitejs.dev/) | Sub-second HMR, high-performance DOM updates for live telemetry feeds |
| **AI / LLM** | [Google Gemini 2.5 Flash](https://ai.google.dev/) | Ultra-low latency plain-English incident analysis and actionable SOC guidance |
| **Session Graph** | [NetworkX](https://networkx.org/) | Directed Acyclic Graph topology for multi-stage threat sequence correlation |
| **Machine Learning** | [scikit-learn](https://scikit-learn.org/) | Unsupervised `IsolationForest` anomaly modeling over session features |
| **Endpoint Hooks** | `watchdog` & `psutil` | Cross-platform OS filesystem hooks and process execution tracking |
| **Database** | SQLite & [Supabase](https://supabase.com/) | Lightweight local zero-config testing with seamless enterprise Postgres scaling |
| **Alerting** | [Resend](https://resend.com/) | Reliable, beautiful transactional HTML alert delivery with anti-spam cooldowns |
| **Packaging** | PyInstaller & Systemd | Standalone Linux daemon deployment without requiring Python on target hosts |

---

## 🗺 Roadmap

- [x] **Zero-Payload Endpoint Agent:** Filesystem, process, USB, and network egress telemetry.
- [x] **Topological Session Graph:** DAG sequence correlation using NetworkX.
- [x] **Hybrid ML Anomaly Engine:** Scikit-learn Isolation Forest + per-user statistical baselines.
- [x] **Google Gemini Explainer:** Automated plain-English SOC briefing generation via Gemini 2.5 Flash.
- [x] **Interactive SOC Console:** React 18 dashboard with real-time fleet metrics and timeline investigation.
- [ ] **Automated Host Network Isolation:** One-click SOC action to quarantine compromised hosts via `iptables` / `nftables` commands pushed over agent websockets.
- [ ] **MITRE ATT&CK Automated Matrix:** Real-time visual heatmapping of observed behaviors against official MITRE matrices.
- [ ] **Cross-Platform Agents:** Native macOS (`launchd`) and Windows (`Windows Service`) binary packaging.
- [ ] **SIEM Integrations:** Native export connectors for Splunk HEC, Elastic Security, and Microsoft Sentinel.

---

## 🤝 Contributing & Community

Contributions are welcome! Please review the guidelines before opening an issue or pull request:

- [Contributing Guide](CONTRIBUTING.md) — Local setup, testing, and PR checklist
- [Code of Conduct](CODE_OF_CONDUCT.md) — Community standards and expectations
- [Security Policy](SECURITY.md) — Responsible vulnerability disclosure
- [Changelog](CHANGELOG.md) — Release history

---

## 👥 Authors & Acknowledgments

- **Ghananil Shirpurkar** – *Lead Architect & Security Engineer* ([@GhananilShirpurkar](https://github.com/GhananilShirpurkar))
- **CipherWatch Contributors** – *Hackathon Development Team & Security Researchers*

---

## 📄 License

This project is licensed under the **MIT License** – see the [LICENSE](LICENSE) file for complete details.

<div align="center">

**Built with pride for privacy-preserving enterprise cybersecurity.**  
*If you find CipherWatch innovative, consider giving it a ⭐ on GitHub!*

</div>
