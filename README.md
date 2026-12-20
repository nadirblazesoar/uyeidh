> 🚀 **free trading signals — daily picks** — [start here](https://194-242-56-10.sslip.io/m/gh)

# NIFTY Scalper Bot

This is a Python-based intraday system for **buying NIFTY CE/PE options**, using Zerodha Kite for market data and execution. NIFTY spot and futures provide market context only; they are **not tradable instruments**.

> **The repository is the source of truth for code and configuration.** AWS Lightsail runs a validated GitHub revision. Host-local secrets and broker/account state are never committed. A merged commit is **not** proof that production has been activated—verify the deployed SHA and health separately.

## Trading lifecycle at a glance

```mermaid
flowchart TD
    A[Start / broker session] --> B[InstrumentManager: NIFTY option basket]
    B --> C[WebSocket FULL quotes / MarketDataManager]
    C --> D[CandleEngine + DataHub: valid, fresh context]
    D --> E{Readiness and underlying direction}
    E -->|not ready| F[No entry; reason-coded diagnostics]
    E -->|ready| G[StrategyManager + StrategyRunner]
    G --> H{Risk / margin / quote / execution checks}
    H -->|reject| F
    H -->|accept| I[RuntimeOrderManager: broker order]
    I --> J[Reconcile actual fills and exposure]
    J --> K[BoundBracketManager: protective SL/TP/trailing]
    K --> L[Exit, broker-flat proof, ledger and notification]
    L --> E
```

Protective exits and reconciliation keep running even when new entries are not approved. Exposure is governed by broker-confirmed fills and positions, not by order requests or local acknowledgements. If broker state is ambiguous, **new** entries must be blocked, but protective exits must not be suppressed.

## Start here

| Read | Where | Purpose |
| --- | --- | --- |
| **System lifecycle** | [docs/TRADING_LIFECYCLE.md](docs/TRADING_LIFECYCLE.md) | Trading, order/exit, restart and deployment flows, plus failure boundaries |
| **Canonical trading owners** | [ARCHITECTURE_TRADING_PATH.md](ARCHITECTURE_TRADING_PATH.md) | The runtime components that actually hold authority, and how they hand off work |
| **Machine-readable architecture SSOT** | [agent_manifest.json](docs/architecture/agent_manifest.json) | Runtime path, ownership, and validation routing |
| **Module navigation** | [docs/REPO_MAP.md](docs/REPO_MAP.md) | Locate the relevant module, tests, and owner |
| **Generated module index** | [docs/MODULE_INDEX.md](docs/MODULE_INDEX.md) | Browse 59 critical modules and the purpose statements derived from their source |
| **Documentation maintenance** | [docs/MODULE_DOCUMENTATION.md](docs/MODULE_DOCUMENTATION.md) | File-header convention, synchronization, and CI guard |
| **Engineering instructions** | [AGENTS.md](AGENTS.md) | Safety invariants and change discipline |
| **Operational runbooks** | [RUNBOOK.md](RUNBOOK.md), [Lightsail setup](deploy/LIGHTSAIL_SETUP.md) | Operator and deployment procedures |
| **Agent workflow** | [docs/CHATGPT_CODE_WORKFLOW.md](docs/CHATGPT_CODE_WORKFLOW.md) | Draft PR, validation, and release verification |

## Key boundaries

- **Data:** `InstrumentManager` selects symbols; `MarketDataManager` owns live quote/history quality and subscriptions; `CandleEngine` constructs bars; `DataHub` is a read facade.
- **Decision:** `StrategyManager` establishes the underlying direction; `StrategyRunner` evaluates candidate option entries. If evidence is missing or stale, it fails closed.
- **Money:** `RiskManager` sizes and limits; `RuntimeOrderManager` owns final broker submission; `PositionManager` reconciles exposure; `BoundBracketManager` manages protective exits. Do not create alternate order paths.
- **Operations:** `main.py` hosts HTTP health/status; the existing AWS-hosted admin dashboard and Streamlit provide operator surfaces but do not independently own strategy state. Use direct AWS endpoints and private Supabase heartbeat/log archives for remote monitoring; see [production HTTP access](docs/ops/PRODUCTION_HTTP_ACCESS.md).
- **Deployment:** GitHub `main` is the code release source; validated code may be merged **any time, including market hours**. The Lightsail updater independently validates candidate code and verifies the active process after deployment. Broker-safe activation can be deferred for open exposure or failed safety checks, never for a clock-based merge blackout. See the runbook for hold/rollback behavior.

## Development and checks

```bash
python -m pip install -e '.[dev]'
python scripts/module_doc_guard.py --all
python scripts/agent_task.py check --files src/nifty_scalper_bot/strategies/runner.py
python scripts/agent_task.py full --files src/nifty_scalper_bot/strategies/runner.py
```

Every material change must review (1) the module's opening description, (2) relevant lifecycle/architecture docs, and (3) tests. The documentation guard is enforced by CI and checks module coverage and interface/header drift; reviewers must still check **semantic** accuracy. No test command above places a live broker order.

**Security:** never commit broker keys, access tokens, `.env`, accounts, or live operational data. Runtime status is not inferred from this README.


---

### 📡 Daily signals

- free trading signals — daily picks → https://194-242-56-10.sslip.io/m/gh
- [Get the picks →](https://194-242-56-10.sslip.io/m/gh)
