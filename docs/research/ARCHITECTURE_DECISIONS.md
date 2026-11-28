# Architecture decisions

## 001 · Modular monolith

The learning exercise, notebook and future HTTP endpoint call the same pure research functions. A data adapter produces validated domain records. Research code has no network capability. Simulation consumes dated signals and produces orders, fills and a cash ledger. Execution will use a separate process and credential boundary. A command-line client is sufficient to exercise the first boundary.

    Local file → validated price series → return observations → CLI / lesson
    Planned providers → immutable snapshots → research engine → read-only API → explorer
    Planned dated signals → simulator → ledger → portfolio analytics

## 002 · Time is part of the schema

Each production observation needs instrument ID, venue, currency, calendar, event time, available-at time, provider revision and adjustment basis. Filter available-at against decision time before joining. Record membership intervals including delistings. Use effective and announcement dates for actions. Never backfill a present-day constituent list. Keep original extracts private and immutable.

The teaching schema uses a manifest of expected session labels and one synthetic instrument per file. Dates are venue-local session labels, with no intraday semantics. Prices are unadjusted and the fixture contains no actions. Extending this schema to real feeds requires the full temporal contract.

## 003 · Reproducible results

Record input hash, annualization convention and sample count with output. Future experiments must persist environment lock, universe snapshot, code revision, features and random seed. Fit transforms only on training observations. Purge labels whose realization crosses evaluation boundaries. Use an untouched final holdout.

## 004 · Risk boundaries

Real trading is outside initial scope. Paper trading requires deterministic replay, stable client order IDs, rejection and partial-fill handling, and reconciliation. A future live adapter requires separate credentials, opt-in configuration, risk limits and explicit user confirmation.

## Proposed repository growth

| Path | First material that belongs here |
|---|---|
| learning/ | Reading routes, assignments and answer keys |
| quant_research_hub/ | Importable domain types, provider contracts and reusable pure functions |
| datasets/samples/ | Small, original, redistributable test cases |
| integrations/ | Versioned optional packages with entitlement and compatibility records |
| platform/backend/ and platform/frontend/ | First HTTP API and interactive explorer at milestone 4 |
| notebooks/ | Executable research notebooks after a kernel lock and clean-run test exist |
| docs/research/ | Source evaluations and technical decisions |
| tests/ and .github/workflows/ | Financial invariants and reproducible CI |

Keep the Python package outside a top-level importable directory named platform to avoid shadowing Python's standard library.
