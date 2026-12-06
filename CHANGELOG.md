# Changelog

All notable changes to **CipherWatch** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-12-06

### Added
- **Zero-Payload Endpoint Agent** (`agent/`): `watchdog` filesystem monitor, `psutil` process tree monitor, USB hotplug monitor, network egress monitor, systemd daemon wrapper, and CLI (`setup`, `dev`, `start`, `stop`, `status`, `sync`, `logs`, `uninstall`, `version`).
- **FastAPI Multi-Tenant Backend** (`backend/`): Organization-scoped JWT authentication, agent token enrollment/rotation/revocation with TTL caching, batched telemetry ingestion, and WebSocket alert broadcasts.
- **Hybrid Threat & Behavioral Analytics**:
  - Real-time heuristic `ThreatEngine` rules (`FSRapidBurstRule`, `SuspiciousPathProcessRule`, `SustainedResourceSpikeRule`, `ElevatedProcessRule`, `USBStorageMountRule`).
  - `PredictiveBehaviorEngine` finite state machine with 6 MITRE ATT&CK-aligned playbooks.
  - `CompositeRiskEngine` combining `IsolationForest` ML, per-user Z-score baselines, NetworkX session DAG pattern matching, folder sensitivity, and 14-day `LongitudinalTracker` drift.
  - `IncidentExplainer` powered by Google Gemini (`gemini-2.5-flash`) with deterministic fallback.
  - Resend HTML critical threat alerting with 1-hour cooldown.
- **React 18 + Vite SOC Console** (`frontend/`): Multi-org workspace overview, predictive attack chain visualizer, endpoint telemetry drilldown, and notification center.
- **Attack Simulation Suite** (`simulator/`): `normal_day`, `exfil_burst`, and `slow_drip` scenarios.
- **CI/CD & Open Source Tooling**: GitHub Actions CI workflow, Dependabot config, pinned `requirements.txt`, Ruff configuration in `pyproject.toml`, and 84 passing automated tests.
