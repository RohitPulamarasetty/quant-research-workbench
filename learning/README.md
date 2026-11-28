# Learning Hub

Begin with markets and the [offline price study](PRICE_STUDY.md) if you already know basic Python. The sequence below lists prerequisites so mathematically experienced readers can enter at time series. Each assessment produces an artifact a second researcher can check. Reading materials remain at their original sources. Link checks attempted 2026-11-28.

## Mathematics

**Introductory.** Prerequisites include algebra and functions.

Linear algebra, single and multivariable calculus, differential equations, discrete mathematics, constrained optimization and numerical stability.

**Assessment.** Solve a least-squares hedge using QR. Perturb one column and report the residual and condition number.

**Reading.** [Linear Algebra](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/) · MIT lecture course. Basis, projection and least squares provides the foundation for this assessment. Free reading, CC BY-NC-SA with item-specific exceptions. Source retrieved 2026-11-28.

## Probability and statistics

**Intermediate.** Prerequisites include calculus and vectors.

Conditional probability, random variables and distributions, inference, hypothesis testing, Bayesian updates, regression and Monte Carlo.

**Assessment.** Estimate a tail probability with a confidence interval. Quadruple the simulation size and explain the change in standard error.

**Reading.** [Introduction to Probability and Statistics](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/) · MIT lecture course. Conditioning, distributions and inference provides the foundation for this assessment. Free reading, reuse terms unverified. Source retrieved 2026-11-28.

## Financial mathematics

**Intermediate.** Prerequisites include probability and calculus.

Discounted cash flow, bonds and rates, derivatives, Black–Scholes, Greeks, stochastic processes, Brownian motion, Itô calculus and risk-neutral valuation.

**Assessment.** Price a call on a two-step binomial tree. Reconcile discounted expectation with a replication portfolio.

**Reading.** [Options, Futures, and Other Derivatives](https://www.pearson.com/en-us/subject-catalog/p/options-futures-and-other-derivatives/P200000005938) · Commercial textbook. Replication and derivatives provides the foundation for this assessment. Paid textbook, reuse terms unverified. Source retrieved 2026-11-28.

## Financial markets

**Introductory.** Prerequisites include percentage changes.

Indian, US and European equities, FX, commodities, futures, options, bonds, crypto, books, market microstructure, spreads and liquidity.

**Assessment.** Compare the trading session, currency, settlement and holiday source for an Indian equity and a US ETF. Identify where a close-to-close comparison is asynchronous.

**Reading.** [Trading and Markets](https://www.investor.gov/introduction-investing) · SEC investor guide. Market institutions and trading provides the foundation for this assessment. Free reading, reuse terms unverified. Source retrieved 2026-11-28.

## Python for finance

**Introductory.** Prerequisites include basic python and markets.

NumPy, pandas, Polars, SciPy, statsmodels, scikit-learn, Matplotlib, Plotly, SQL, notebooks and vectorization.

**Assessment.** Run the offline price study. Delete one session, retain the calendar and explain the validation failure.

**Reading.** [NumPy tutorials](https://github.com/numpy/numpy-tutorials) · Official tutorials. Array operations and broadcasting provides the foundation for this assessment. Free reading, reuse terms unverified. Source retrieved 2026-11-28.

## Econometrics and time series

**Advanced.** Prerequisites include probability, regression and python.

Stationarity, AR/MA/ARIMA, GARCH, cointegration, VAR/VECM, volatility, regimes, statistical arbitrage and pairs.

**Assessment.** Compare a rolling mean forecast with a random-walk baseline on expanding windows. Report the forecast origin for every prediction.

**Reading.** [Forecasting Principles and Practice](https://github.com/robjhyndman/fpp3) · Author-maintained textbook companion package. Time series diagnostics and forecast evaluation provides the foundation for this assessment. Free reading, reuse terms unverified. Source retrieved 2026-11-28.

## Machine learning

**Advanced.** Prerequisites include regression and time series.

Linear/logistic regression, trees, random forests, XGBoost, LightGBM, CatBoost, feature engineering and selection, chronological validation, leakage and interpretation.

**Assessment.** Purge overlapping forward labels and fit preprocessing per fold. Contrast validation errors against an intentionally leaky diagnostic.

**Reading.** [The Elements of Statistical Learning](https://doi.org/10.1007/978-0-387-84858-7) · Author-hosted textbook. Regularization and model selection provides the foundation for this assessment. Commercial edition, reuse terms unverified. Bibliographic record verified via Crossref on 2026-11-28.

## Deep learning

**Advanced.** Prerequisites include ml and gradients.

Neural nets, LSTM, GRU, Transformers, temporal fusion Transformers, graph nets and representations.

**Assessment.** Compare an LSTM to ridge on identical rolling folds, including training time and parameter count.

**Reading.** [Dive into Deep Learning](https://github.com/d2l-ai/d2l-en) · Interactive textbook. Neural networks, attention and optimization provides the foundation for this assessment. Free reading, reuse terms unverified. Source retrieved 2026-11-28.

## Reinforcement learning

**Advanced.** Prerequisites include probability, ml and markets.

MDPs, Q-learning, DQN, actor-critic, PPO, SAC, financial environments and portfolio allocation.

**Assessment.** Design a constrained two-asset environment. Prove the cash ledger balances after a partial fill and quantify reward sensitivity to fees.

**Reading.** [Reinforcement Learning: An Introduction](http://incompleteideas.net/book/the-book-2nd.html) · Author-hosted textbook. Value functions and policies provides the foundation for this assessment. Free reading, reuse terms unverified. Source retrieved 2026-11-28.

## Advanced quantitative research

**Advanced.** Prerequisites include time series, ml and portfolio math.

Factors and alpha, mean-variance, risk parity, Kelly, market impact, execution, HFT, alternative data, systematic strategies and risk management.

**Assessment.** Submit a dated-universe factor study with attribution, turnover, cost sensitivity and a held-out benchmark.

**Reading.** [Portfolio Optimization](https://bookdown.org/palomar/portfoliooptimizationbook/) · Author-hosted textbook. Constraints, estimation error and portfolio construction provides the foundation for this assessment. Free reading, reuse terms unverified. Source retrieved 2026-11-28.

## Research seminars

Read the methods and recreate the experimental boundary before using either framework. Advanced level, after ML and time series. Both papers are free to read, and reuse terms are unverified. Abstract records retrieved 2026-11-28.

[Qlib: An AI-oriented Quantitative Investment Platform](https://arxiv.org/abs/2009.11189). Study the data-handler, signal and portfolio boundaries.

[FinRL: A Deep Reinforcement Learning Library for Automated Stock Trading in Quantitative Finance](https://arxiv.org/abs/2011.09607). Audit the state, reward and transaction-cost model before comparing policies.

See the [book seminar](BOOKS.md) for seven longer readings.
