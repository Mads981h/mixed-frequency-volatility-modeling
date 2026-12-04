# Mixed-Frequency Volatility Modeling
#### MSc Thesis · Aarhus University · June 2026

**The challenge:** How can we forecast volatility when market data arrives daily or intradaily, while macroeconomic information is released monthly or quarterly — often with delays?

**My contribution:** Compare models under the *same observed-only information set*, ensuring release-aligned forecasts rather than using information that would not yet have been available.

## Problem → Method → Result

### Problem
Aggregating everything to a common frequency discards timely information. Ignoring publication dates introduces look-ahead bias. We need a fair comparison of approaches to volatility forecasting.

### Methods
- **Benchmarks:** AR, ARIMA and GARCH.
- **Mixed-frequency:** MIDAS and one-/two-state Kalman-filter state-space models.
- **Simulation:** latent-volatility Log-OU and CIR designs with different measurement conditions.
- **Empirical forecast target:** a daily S&P 500 log-OHLC realized-variance proxy.
- **Information:** daily market data, release-aligned macro data and intraday ETF aggregates.
- **Horizons:** 1, 5, 21 and 63 trading days.
- **Evaluation:** common forecast origins, out-of-sample RMSE, statistical tests and diagnostic robustness checks.

### Results from the *original* thesis

| Finding | Value |
|---|---:|
| Best mixed-frequency model beat best benchmark | **18 of 20** case–horizon comparisons |
| Average RMSE improvement | **7.93%** |
| Case–horizon comparisons with one-sided MSE support | **10 of 20** |

These results are **conditional, not universal**: timely and relevant information helps; redundant measurements, weaker identification and shorter effective samples can hurt. **18/20 is not 18 statistically significant wins.**

## Technical thinking

```text
Market + release-aligned macro + intraday signals
                     ↓
         Common observed information set
                     ↓
        ┌────────────┴─────────────┐
   AR / ARIMA / GARCH        MIDAS / MF-KF-1S / MF-KF-2S
        └────────────┬─────────────┘
                     ↓
          Comparable OOS forecasts
                     ↓
    RMSE · uncertainty · model diagnostics
```

## What this demonstrates

**Python, quantitative modelling, experimental design, model validation and interpretation.** The most transferable lesson is that data timing, measurement quality and model complexity matter as much as algorithm choice.

## Status and source

This README is based on my original 187-page thesis, *Mixed-Frequency Volatility Modeling: A Comparative Study of MIDAS, State-Space Models, and Single-Frequency Benchmarks* (submitted 5 June 2026).

A separate diagnostic notebook exists, but it contains dependencies on external data and is **not the entire thesis codebase**. It will only be included after additional technical review. See [reproducibility notes](docs/reproducibility.md).

**Current status:** Accurate report-based presentation, not yet a complete public one-click reproduction. The original PDF is omitted because it includes personal academic identifiers.

*For recruiters: this project illustrates disciplined forecasting, data integrity and making complex models explainable to decision-makers.*