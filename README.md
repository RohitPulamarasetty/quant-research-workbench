![Quant Research Workbench — four synthetic closing prices from the first research exercise](docs/assets/workbench.svg)

[![Offline research tests](https://github.com/RohitPulamarasetty/quant-research-workbench/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/RohitPulamarasetty/quant-research-workbench/actions/workflows/test.yml) [![License: Apache 2.0](https://img.shields.io/badge/license-Apache_2.0-274b53)](LICENSE) [![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-275f51)](#quick-start)

**Quant Research Workbench** pairs a ten-track quantitative finance curriculum with small Python experiments you can audit from source data to result. Start with returns and drawdown, then explore the design of an India-first research terminal.

[Learning Hub](learning/README.md) · [First experiment](learning/PRICE_STUDY.md) · [Research library](docs/research/PROJECT_LANDSCAPE.md) · [Roadmap](TASKS.md)

## Why this project exists

A backtest can change when a single close is missing, a price series switches adjustment basis, or a benchmark follows a different calendar. Those decisions are easy to lose between a textbook, a notebook and a dashboard. This workbench keeps the lesson, input data, calculation and test together so you can trace a result back to its assumptions.

## Inside the first experiment

**Can the average return be positive while an investor loses money?** Start with one fictional asset and four closing prices.

| Session | Close | Session return | Drawdown from peak |
|---|---:|---:|---:|
| Thursday | 100 | — | 0% |
| Friday | 110 | +10.0% | 0% |
| Monday | 88 | −20.0% | −20% |
| Tuesday | 99 | +12.5% | −10% |

The three session returns average **+0.83%**. One unit bought for 100 finishes at 99, a **1% loss**. Run the study to reproduce both the compounded result and the **20% maximum loss from a peak**. Then remove Monday’s price and see which validation check catches it.

| If you want to… | Start here |
|---|---|
| Learn the mathematics behind a result | [Ten-track curriculum](learning/README.md) |
| Run or change the calculation | [Quick start](#quick-start) and [worked exercise](learning/PRICE_STUDY.md) |
| Choose a library or a dataset | [19-project comparison](docs/research/PROJECT_LANDSCAPE.md) and [data catalog](docs/research/DATA_SOURCE_CATALOG.md) |
| Help build the research terminal | [Architecture decisions](docs/research/ARCHITECTURE_DECISIONS.md) and [milestones](TASKS.md) |

## Quick start

From the repository root, use Python 3.11 or later. The first exercise requires no package installation, API key or network connection.

```sh
python -m quant_research_hub
python -m unittest discover -s tests -v
```

The fixture represents one fictional instrument over four synthetic sessions. The JSON report labels its provenance, fingerprints the prices and calendar, and reports three dated simple returns, −1% cumulative price return and −20% maximum drawdown. The default volatility convention is sample standard deviation times √252. Use the [worked exercise](learning/PRICE_STUDY.md) to derive each result.

For one locally licensed price series with no corporate actions during the study window, supply both input files and an appropriate session frequency.

    python -m quant_research_hub --prices my_closes.csv --calendar my_sessions.txt --periods 252

Use the header `session,close` with one positive finite price per date. The calendar is a newline-delimited list of increasing ISO session dates. Supply the venue's actual expected sessions. The adapter checks agreement with the supplied schedule. It does not independently certify exchange holidays. Keep source files outside Git.

## Markets and research terminal

The current engine accepts a single local series denominated in one currency. Market coverage comes from the user's data rights and calendar. Sample mode uses an invented calendar. India is the first planned equity research market, with separate designs for NSE/BSE prices, filings, mutual fund NAVs and official macro releases. World Bank indicators are the first international macro candidate. US, European, Asian, FX, commodity and crypto feeds require provider-specific validation.

## Architecture

```mermaid
flowchart LR
    prices[Closing prices] --> validate[Validate sessions]
    schedule[Expected calendar] --> validate
    validate --> metrics[Calculate returns and risk]
    metrics --> report[JSON report with input hashes]
```

The proposed terminal adds immutable Parquet snapshots, DuckDB queries, a read-only FastAPI backend and a React/TypeScript explorer. Simulation, ML training and execution have separate contracts. [Decisions](docs/research/ARCHITECTURE_DECISIONS.md) · [Stack and integration sequence](docs/research/TECHNOLOGY_EVALUATION.md)

## Research and integration decisions

| Start here | What you can inspect |
|---|---|
| [Project landscape](docs/research/PROJECT_LANDSCAPE.md) | Interfaces, installation cost, contributor samples, releases and source revisions |
| [Data catalog](docs/research/DATA_SOURCE_CATALOG.md) | Indian and global providers, contracts, coverage caveats and verification gaps |
| [License audit](docs/research/LICENSE_AUDIT.md) | Pinned upstream texts, commercial restrictions and integration gates |
| [Learning Hub](learning/README.md) | Ten tracks, prerequisites, assessments, books and papers |
| [Python package](quant_research_hub/) and [tests](tests/) | CSV/calendar contract, financial calculations and regression checks |
| [Milestone ledger](TASKS.md) | Progress, validation gates and publication handoff |

## Contributing and use

Read [CONTRIBUTING.md](CONTRIBUTING.md) and the [code of conduct](CODE_OF_CONDUCT.md). Original materials carry the [Apache 2.0 license](LICENSE). See [third-party attribution](THIRD_PARTY_NOTICES.md) for external works and tooling.

Research and education only. Price returns exclude dividends, costs and taxes. Historical or synthetic results do not establish investable performance. Obtain permission for any market data you access or display.


## Community activity

[![GitHub stars](https://img.shields.io/github/stars/RohitPulamarasetty/quant-research-workbench?style=flat&label=GitHub%20stars)](https://github.com/RohitPulamarasetty/quant-research-workbench/stargazers)

<!-- traffic:start -->
**Unique repository visitors, last 14 days:** awaiting the first GitHub traffic snapshot.
<!-- traffic:end -->

GitHub counts unique visitors across the repository. The star badge reads GitHub’s public count after publication. Maintainers can refresh the dated visitor snapshot with `python scripts/update_traffic.py` using an authenticated GitHub CLI account with traffic access. [GitHub traffic documentation](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository)
