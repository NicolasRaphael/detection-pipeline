# detection-pipeline

`Local-First` | `Synthetic Data Only` | `Python + DuckDB` | `Zero Cloud Credentials`

## Overview

`detection-pipeline` is a local-first Detection Data Engineering and Security Engineering project focused on deterministic anomaly detection for data exfiltration and IAM privilege escalation. It ingests structured JSONL telemetry, enforces strict schema validation and redaction, evaluates declarative YAML/SQL detection rules in DuckDB, and outputs reproducible triage findings. Everything runs locally on synthetic data with no cloud credentials or external API dependencies.

## Architecture

```mermaid
flowchart LR
    A["JSONL Events"] --> B["Schema Validation & Redaction"]
    B -->|Valid| C["DuckDB Store"]
    B -->|"Invalid / Replay"| F["Quarantine Sink"]
    C --> D["YAML / SQL Rules"]
    D --> E["Findings & Triage Report"]
```

## Detection Scope (Roadmap)

| Rule ID | Detection | Severity | Primary Evasion Scenario | Status |
| :--- | :--- | :--- | :--- | :--- |
| `DET-001` | Off-hours bulk object downloads | High | Slow drip / chunked transfer | Planned |
| `DET-002` | Repeated 403 authorization bursts | Medium | Distributed actors / retry jitter | Planned |
| `DET-003` | Critical IAM role assignment / escalation | Critical | Indirect group / nested assumption | Planned |

## Repository Layout

```text
detection-pipeline/
├── .github/
│   └── workflows/          # GitHub Actions CI workflow (ruff + pytest)
├── docs/
│   ├── adr/                # Architecture Decision Records
│   ├── assets/             # Future diagrams and illustrations
│   └── runbooks/           # Triage and incident response runbooks
├── rules/                  # Declarative YAML/SQL detection rules
├── src/
│   └── pipeline/           # Core ingestion, validation, and rule engine package
├── tests/
│   ├── fixtures/           # 100% synthetic JSONL telemetry fixtures
│   └── test_smoke.py       # Minimal package import smoke test
├── .env.example            # Local-only runtime configuration template
├── .gitignore              # Ignores secrets, local DBs, artifacts, and caches
├── pyproject.toml          # Project metadata, pytest, and ruff configuration
├── requirements.txt        # Minimal pinned dependency ranges
└── README.md               # Project overview and quickstart
```

## Quickstart

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
ruff check .
pytest
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
ruff check .
pytest
```

## Data Hygiene & Security Posture

- **Synthetic data only:** This repository never accepts real IAM exports, production logs, tenant identifiers, secrets, tokens, or personally identifiable information (PII).
- **Fail-closed ingestion:** Malformed records, schema violations, and replay anomalies are rejected from the analytics store and routed to a dedicated quarantine sink for inspection.
- **No cloud credentials:** Local execution and CI tests operate without cloud SDK authentication or external network calls.
- **Parameterized SQL:** Detection queries will use bound parameters in DuckDB to prevent injection and ensure deterministic results across local and CI environments.

## Next Milestones

1. **ADR 0001:** Architecture decision record for event schema, redaction, and quarantine contracts.
2. **Ingestion & Quarantine:** Pydantic schema validation, replay deduplication, DuckDB loader, and quarantine sink.
3. **`DET-001` & Evasion Suite:** Off-hours bulk download detection with slow-drip/chunked transfer regression tests.
4. **`DET-002`:** Repeated 403 authorization burst detection with distributed-actor and jitter tests.
5. **`DET-003`:** Critical IAM role assignment/escalation detection with nested group/assumption tests.
