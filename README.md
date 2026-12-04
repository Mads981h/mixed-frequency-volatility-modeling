# Mixed-Frequency Volatility Modeling
### When does using information at different frequencies improve forecasting?

![Automated Python tests](https://github.com/Mads981h/mixed-frequency-volatility-modeling/actions/workflows/python-tests.yml/badge.svg)

**MSc Mathematics–Economics thesis · Aarhus University · June 2026**  
**Python · Forecasting · MIDAS · Kalman filtering · State-space modelling · Statistical validation**

**[🇩🇰 Dansk case: problem, teknisk tilgang og resultat](docs/case-dansk.md)** · [Original empirical results and caveats](docs/empirical-results.md)

> **The problem:** Market measurements arrive daily or intradaily, while macroeconomic series are published on monthly and quarterly calendars. Can their information be combined without losing timeliness or accidentally using future releases?

> **My approach:** Compare mixed-frequency MIDAS and Kalman-filter models with AR, ARIMA and GARCH under the **same observed information set, release dates, forecast origins and evaluation criteria**.

## The findings — original empirical research

| Finding | Thesis result |
|---|---:|
| Comparisons where the best mixed-frequency model beat the best benchmark | **18 / 20** |
| Average out-of-sample RMSE improvement | **7.93%** |
| Comparisons with one-sided MSE support at **10% significance** | **10 / 20** |

![Heatmap of actual out-of-sample RMSE gains from Table 13](figures/empirical_rmse_heatmap.svg)

**Read this carefully:** These results are **not universal** or all statistically significant. In particular, the richest high-dimensional information case (**All**) underperformed at one-month and one-quarter horizons. It was evaluated on **11** forecast origins, whereas the other four cases had **51** origins.

**[Explore the 20 results and methodology](docs/empirical-results.md)** · [Download transcribed Table 13 as CSV](results/empirical_headline_table13.csv)

## 1. The business and analytical question

Financial risk models rely on forecasts of volatility — a latent state measured only imperfectly. The practical challenge is not simply to add more variables, but to decide **which signals are timely, trustworthy and useful at the chosen forecast horizon**.

A macroeconomic figure observed for a particular month may not have been published on that month's last day. A model that uses it too early creates **information leakage**, making its results look better than a real forecasting system could achieve.

## 2. Research design

| Aspect | Main thesis design |
|---|---|
| Baselines | AR, ARIMA, GARCH |
| Mixed-frequency models | MIDAS, MF-KF-1S, MF-KF-2S |
| Structural simulation | Log-OU and CIR volatility processes |
| Main empirical target | S&P 500 log-OHLC realized-variance proxy |
| Information cases | Pure, Macro, Daily, Macro–Daily, All |
| Forecast horizons | 1, 5, 21, 63 trading days |
| Validation | RMSE, one-sided MSE comparisons and additional diagnostics |

The Monte Carlo study explored **when** different architectures should work, including how Kalman models behave under Gaussian vs nonlinear/non-Gaussian volatility dynamics. The empirical comparison then tested the mechanisms on noisy observed market and macro-financial measurements.

```mermaid
flowchart TD
    A["Observed S&P 500 volatility proxy"] --> E["Fair forecast comparison"]
    B["Daily market information"] --> C["Release-aligned information set"]
    D["Monthly and quarterly macro releases"] --> C
    C --> E
    E --> F["AR · ARIMA · GARCH"]
    E --> G["MIDAS · MF-KF-1S · MF-KF-2S"]
    F --> H["Out-of-sample evaluation"]
    G --> H
    H --> I["RMSE · tests · diagnostics"]
```

## 3. What the results taught me

- **Timing matters:** data can only enter after they become observable.
- **More data is not always better:** redundant predictors, parameter uncertainty and short effective samples can offset information gains.
- **Architecture matters conditionally:** MIDAS is a practical direct forecasting method; Kalman filtering can add value when signals are noisy and a latent state must be estimated.
- **Model selection needs uncertainty:** a lower RMSE point estimate is not necessarily a statistically decisive victory.
- **Horizon matters:** a useful daily market signal and a slow macroeconomic release contribute on different timescales.

These lessons transfer to forecasting, risk analysis, demand planning and other data-driven decision problems.

## 4. Reproducible, educational Python demonstration

The repository includes **new, self-contained code** to illustrate the concepts on *synthetic data*:

- [`src/synthetic_mixed_frequency_demo.py`](src/synthetic_mixed_frequency_demo.py): simulate a persistent latent state; create noisy daily and sparse released signals; compare a fitted AR model with a fixed lag-weighted regression; illustrate Kalman signal extraction.
- [`tests/test_demo.py`](tests/test_demo.py): tests for release timing, features, weights and filter outputs.
- [`docs/synthetic-demo.md`](docs/synthetic-demo.md): all important limitations, including **oracle Kalman parameters**.

### What the simulation actually looks like

![Synthetic latent-signal extraction comparing noisy observations and Kalman filters](figures/synthetic_signal_extraction.svg)

*New Python-generated example: a synthetic latent state and noisy daily/sparse measurements. The Kalman filters are supplied with the **true simulated parameters**; this is **not** a fair fitted-model competition or a reproduction of thesis Table 13.*

[See the synthetic one-day RMSE comparison](figures/synthetic_forecast_rmse.svg) — illustrative forecasts only, **not** the empirical 7.93% result.

Run from repository root:

```bash
python -m pip install -r requirements.txt
python src/synthetic_mixed_frequency_demo.py --output figures
python -m unittest discover -s tests -v
```

This creates two SVG figures locally. The demonstration uses **no FRED, Yahoo Finance or other external data sources**.

**Important:** The Python demonstration is **not the original estimated MIDAS/Kalman research pipeline**. Its results must not be confused with the empirical 18/20 or 7.93%. The Kalman example is given true synthetic model parameters, while the AR and lag-weighted regression parameters are fitted.

## 5. Selected original methodology: the forecast-timing contract

The newly supplied **75-page Supplementary Material (June 2026)** documents implementation decisions and selected source excerpts. It confirms, for example, that a forecast at day `t` can only use observations and macro releases known by the close of that day.

I have adapted its `ForecastOrigin` and macro-release-availability rules into a **small executable Python example**, rather than uploading the full, personally identifying PDF:

- [Original-method excerpt: documentation and source references](docs/original-method-excerpt.md)
- [`src/forecast_origin_contract.py`](src/forecast_origin_contract.py) — reconstructed timing contract with explicit guards against future observations
- [`tests/test_forecast_origin_contract.py`](tests/test_forecast_origin_contract.py) — four tests for release timing and index validity
- [`src/kalman_one_state_excerpt.py`](src/kalman_one_state_excerpt.py) — selected, source-derived one-state prediction-error Kalman filtering from **Supplementary Listing 27**.
- [`tests/test_kalman_one_state_excerpt.py`](tests/test_kalman_one_state_excerpt.py) — four tests of the Kalman recursion

**These are tested adaptations of two genuine thesis methods (timing safeguards and the one-state filter recursion).** They do not reproduce the estimated MIDAS/MF-KF models or the empirical forecast results.

## 6. Original research notebook and provenance

The original diagnostic notebook contains substantial code for the measurement-system extension, but it has machine-specific paths, external API dependencies and cached output. It is also **not the full thesis codebase**, so I have not uploaded it unreviewed.

- [Notebook audit and publication checklist](docs/notebook-audit.md)
- [Reproducibility roadmap](docs/reproducibility.md)

The original 187-page PDF is not hosted here because its front matter contains personal academic identifiers. All reported findings above are from the actual thesis, including **Table 13, page 70**.

## Status

- [x] Verified the headline numbers against the original thesis.
- [x] Added all 20 case–horizon comparisons and a visual heatmap.
- [x] Added a standalone synthetic Python demo; executed it with a fixed seed.
- [x] Passed **12** Python tests: four synthetic forecast-demo tests, four release-timing tests and four one-state Kalman-filter tests.
- [x] Added a cleaned, original-method-derived timing excerpt from the Supplementary Material (not the full notebook).
- [ ] Prepare and re-run additional original MIDAS/Kalman source where feasible, with required dependencies and data documented.
- [x] Publish the source-labelled case and synthetic examples. Reproducing the full original research notebook remains optional future work.

---
**Portfolio message:** My interest lies in combining mathematical modelling, sound data foundations and clear decision-focused communication — not merely applying the most complicated model.


## The wider portfolio

**Data and forecasting:** design leakage-resistant evaluation, compare technical alternatives and communicate uncertainty before making decisions.

This is one of four complementary case studies spanning **business analysis, data analytics, process automation and quantitative modelling**.

[Business process automation](https://github.com/Mads981h/business-process-automation) · [State-space pairs trading](https://github.com/Mads981h/state-space-pairs-trading) · [High-frequency price modelling](https://github.com/Mads981h/applied_time_series_econometrics_project)

All four portfolio cases are publicly available; see the linked projects above.
