# Data source catalog

Checked 2026-11-28. Coverage dates, request quotas, display rights and redistribution grants are unverified unless specifically recorded below. A successful documentation fetch does not establish an entitlement. Store these values against each endpoint, plan and instrument before enabling a provider.

| Provider | Classification and scope | Access and research limits | Source check |
|---|---|---|---|
| [FMP](https://site.financialmodelingprep.com/developer/docs) | Commercial vendor, equities and statements | Key and contracted endpoints. Record filing acceptance and restatement times. | Retrieved |
| [Alpha Vantage](https://www.alphavantage.co/documentation/) | Commercial vendor, equities, FX and indicators | Key required. Entitlement differs by endpoint and market. | Unverified (HTTP Error 403: Forbidden) |
| [FRED / ALFRED](https://fred.stlouisfed.org/docs/api/fred/) | Federal Reserve aggregation, US and international series | Use real-time periods for vintage queries. Underlying series owners can restrict use. | Retrieved |
| [World Bank](https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api-documentation) | Official Indicators API, country panels | First global adapter candidate. Country aggregates and revised values require explicit flags. | Retrieved |
| [IMF](https://data.imf.org/) | Official macroeconomic datasets | Resolve dataset, series dimensions and observation status before selecting an SDMX endpoint. | Unverified (HTTP Error 403: Forbidden) |
| [OECD](https://sdmx.oecd.org/public/rest/v1/dataflow) | Official SDMX catalogue | Pin dataflow version, units and frequency. Catalogue access alone grants no redistribution rights. | Unverified (HTTP Error 403: Forbidden) |
| [NSE](https://www.nseindia.com/market-data/real-time-data-subscription) | Exchange, equities, derivatives and index data | License delayed and historical feeds separately. Use entitled files for Indian research. | Retrieved |
| [India VIX](https://www.niftyindices.com/indices/volatility/india-vix) | Official implied-volatility index | Store index points and observation time. Verify historical index licensing with supplier. | Retrieved |
| [BSE](https://www.bseindia.com/) | Exchange, prices, indices, announcements and corporate actions | Obtain authorized extracts. Distinguish ex-date, record date and announcement time. | Unverified (HTTP Error 403: Forbidden) |
| [RBI DBIE](https://data.rbi.org.in/) | Official monetary, bank and government securities statistics | Record maturity, auction versus secondary-market yield, publication date and vintage. | Retrieved |
| [SEBI](https://www.sebi.gov.in/) | Official regulator, statistics and regulatory filings | Use dated documents and retain publication metadata. No blanket filings API verified. | Unverified (<urlopen error Tunnel connection failed: 403 Forbidden>) |
| [AMFI](https://www.amfiindia.com/) | Industry association, mutual fund NAVs | Identify scheme, plan and growth/distribution option. NAV is a valuation, not a tradable close. | Retrieved |
| [MoSPI](https://www.mospi.gov.in/) | Official CPI, national accounts and industrial production | Preserve base year, release time and revisions. | Retrieved |
| [Open Government Data India](https://www.data.gov.in/) | Official catalogue and resource-specific APIs/downloads | Check Government Open Data License applicability per resource, attribution and API key. | Unverified (HTTP Error 503: Service Unavailable) |
| [Kite Connect](https://kite.trade/docs/connect/v3/historical/) | Broker API, Indian historical candles | Requires user entitlement. Contract and instrument token history belong outside shared fixtures. | Unverified (HTTP Error 403: Forbidden) |
| [Yahoo via yfinance](https://ranaroussi.github.io/yfinance/) | Unofficial client, international market coverage | Personal research candidate only. No default feed or vendor data in CI. | Retrieved |
| [CCXT](https://docs.ccxt.com/) | Third-party interface to crypto venues | Public OHLCV availability, paging, missing bars and limits depend on each venue. | Retrieved |

## Evidence that affects the first adapters

A live, unauthenticated Indicators v2 request returned two annual observations for India GDP in current USD for 2022–2023 and a source update date of 2026-11-11. This verifies that exact query and interval. It does not establish original release vintages or the earliest available year. The repository contains no values from the response. [Reproduce the query](https://api.worldbank.org/v2/country/IND/indicator/NY.GDP.MKTP.CD?format=json&date=2022:2023)

FMP's individual-plan acceptable-use policy explicitly excludes commercial use. A shared terminal requires an appropriate commercial or enterprise grant before serving FMP data. API credentials alone do not authorize user-to-user display. [FMP terms and acceptable-use policy](https://site.financialmodelingprep.com/developer/docs/terms-of-service)

FRED users must review the underlying series owner's conditions alongside the API terms. Capture vintage dates when evaluating forecasts. [FRED API terms](https://fred.stlouisfed.org/docs/api/terms_of_use.html)
