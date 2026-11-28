# Milestone ledger

| Milestone | Status | Acceptance and next action |
|---|---|---|
| 0 · Research | Initial review recorded | Recheck outstanding source access and license terms against each pinned release before adoption. |
| 1 · Foundation | Published | Public Apache 2.0 repository. All three Python versions passed the [first hosted CI run](https://github.com/RohitPulamarasetty/quant-research-workbench/actions/runs/46158879663). |
| 2 · Learning | First exercise plus curriculum map | Expand the remaining tracks into worked projects with numerical answer keys. |
| 3 · Data | Synthetic session/price contract | Add entitled Indian import and World Bank adapter with provenance, timezone, revision and rate-limit tests. |
| 4 · Terminal | Planned | Explorer, persistent watchlists and composable screener sharing a read-only API. |
| 5 · Quant and ML | Planned | Temporal joins, factor baseline, purged walk-forward folds, tracking and holdout evaluation. |
| 6 · Simulation and portfolio | Planned | Reconcile cash and lots after every fill, test slippage, brokerage, taxes, corporate actions, annualization, aligned benchmarks, delisting and drawdown. |
| 7 · Optional integrations | Planned | Qlib experiment export, external simulator parity, paper gateway failure recovery and RL benchmarks. |

## Verified locally

Python 3.12.14 passed the offline suite and CLI smoke test. The CI matrix targets Python 3.11–3.13. Public source retrieval failures and endpoint-specific entitlement gaps are recorded in the catalogs. The fixture has no corporate actions, benchmark, changing universe or execution model. Those tests belong with the corresponding later modules.
