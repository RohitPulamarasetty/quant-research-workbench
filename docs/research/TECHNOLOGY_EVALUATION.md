# Technology evaluation

| Decision | Benefit | Cost or trigger |
|---|---|---|
| Python 3.11+ with standard-library CSV, Decimal and unittest | Offline installation and exact decimal price inputs | Row processing targets small teaching datasets. Benchmark columnar analytics before larger imports. |
| Parquet snapshots with DuckDB for cross-sectional queries | Column pruning and portable, immutable extracts | Introduce after a schema and migration test. Track hashes, revisions and provenance outside partition paths. |
| SQLite research metadata initially, PostgreSQL for shared writers | Local transactions without a service | Migrate when concurrent teams or authorization boundaries require a server. |
| FastAPI and typed JSON at the terminal milestone | One API for browser and notebooks | Keep HTTP and dependency injection outside the calculation library. |
| React, TypeScript and Plotly for the explorer | Interactive OHLC, synchronized dates and custom filters | Benchmark downsampling, payload size and keyboard access. Avoid sending private feeds to hosted chart services. |
| Jupyter as a research client | Inspect intermediate arrays and diagnostics | Execute notebooks from clean kernels, pin environments and keep canonical math in tested functions. |
| unittest now, pytest for future adapter fixtures | Tests run wherever Python runs | Add dependencies only with a specific fixture or parametrization need. |
| Containers at first service milestone | Pin services and system libraries | Current exercise needs only Python. Redis requires measured queue or cache pressure. |

## Integration sequence

1. Evaluate World Bank Indicators for one read-only macro series and a local entitled Indian CSV for price history. Keep vintages distinct from latest-revised data.
2. Compare exchange calendar results against venue circulars and QuantStats output against hand-calculated metrics before making either optional extension available.
3. Add Qlib through versioned feature exports. Record label horizon, fold boundaries, embargo and instrument eligibility. A seeded baseline must beat a naive comparator out of sample before further complexity is justified.
4. Compare LEAN and Nautilus using the same tiny order/fill ledger. Compare net cash, shares and fees after every event. Evaluate OpenAlgo separately against a paper endpoint with no live credentials.
