# Contributing to CipherWatch

Thank you for your interest in contributing to **CipherWatch**! Every contribution—bug reports, documentation improvements, behavior playbooks, frontend polish, or backend/agent features—is welcome.

---

## Core Architectural Principle: Zero-Payload Privacy

All contributions **must preserve CipherWatch's Zero-Payload Privacy Guarantee**:

- Never read, store, transmit, or log file contents, keystrokes, screenshots/pixels, clipboard text, audio, or decrypted packet payloads.
- Telemetry schemas in `shared/schemas.py` and `agent/monitors/` must capture metadata attributes only (paths, extensions, byte deltas, process lineage, USB descriptors, socket metadata).
- LLM prompts in `backend/llm/prompt_builder.py` must only consume computed metadata and engine outputs.

---

## Local Development Setup

### Prerequisites
- Python **3.11+** (`uv` recommended, or `python -m venv`)
- Node.js **18+** and `npm`

### 1. Backend & Agent Setup

```bash
git clone https://github.com/GhananilShirpurkar/Cipher-Watch.git
cd Cipher-Watch

# Create virtual environment and install dependencies
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Configure local environment
cp .env.example .env
# Edit .env and set DATABASE_URL=sqlite:///./cipherwatch.db for local dev

# Initialize SQLite database
python -c "from backend.db.session import init_db; init_db()"

# Start FastAPI backend
uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```

### 2. Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

---

## Running Tests & Verification

Run the full Python test suite before opening a PR:

```bash
DATABASE_URL=sqlite:///./test.db PYTHONPATH=. pytest tests/ -v --tb=short
```

Verify the frontend production build:

```bash
cd frontend && npm run build
```

If you have `ruff` installed, run linting configured in `pyproject.toml`:

```bash
ruff check .
```

You can also validate threat detection changes against the built-in simulator:

```bash
PYTHONPATH=. python simulator/main.py --scenario normal_day --delay 0.0
PYTHONPATH=. python simulator/main.py --scenario exfil_burst --delay 0.0
PYTHONPATH=. python simulator/main.py --scenario slow_drip --delay 0.0
```

---

## Pull Request Workflow

1. Fork the repository and create a feature branch from `main` (e.g., `feat/mitre-playbook-xyz` or `fix/usb-monitor-edge-case`).
2. Keep changes focused and add or update unit/integration tests in `tests/` for behavioral changes.
3. Ensure `pytest tests/ -v --tb=short` and `npm run build` pass cleanly.
4. Fill out the Pull Request template checklist and link any related issue.

---

## Code of Conduct

All contributors are expected to uphold the [Code of Conduct](CODE_OF_CONDUCT.md).
