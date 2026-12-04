# Selected original methods: forecast-timing safeguards and one-state Kalman filtering

**Source:** The author's *Supplementary Material for Master's Thesis* (5 June 2026), Section **3.1–3.4**, especially Listings **8–12** on pp. **10–13** of the supplementary document. Section 4 describes the forecast origin/refit calendar; Sections 5.4–5.6 document MIDAS and Kalman estimation.

## What was implemented in the thesis?

A forecast at origin `t` can only depend on observed information through day `t`. The data generator also stores the latent state and future macro values for simulation diagnostics, but **models do not receive those oracle quantities**.

The original supplementary document includes a `ForecastOrigin` class with explicit index checks for the target, daily/high-frequency measurements and macro-release dates. It also describes carrying the most recently released macro value forward while ensuring unreleased information is unavailable.

## This repository's small adapted example

[`src/forecast_origin_contract.py`](../src/forecast_origin_contract.py) is a **tested, lightly adapted excerpt** demonstrating the timing contract on fictional trading-day indices:

- `ForecastOrigin(t, T_full, train_end)` rejects future target, high-frequency, or macro observations.
- `releases_to_daily_step` keeps the macro series `NaN` until the first release, then carries forward the last available release.
- `tests/test_forecast_origin_contract.py` contains four execution tests.

```bash
python src/forecast_origin_contract.py
python -m unittest discover -s tests -v
```

It is **not** the complete macro calendar (which includes heterogeneous release lags, late releases, missing releases and GDP quarterly timing); **not** the full thesis estimator; and **not** an independent reproduction of thesis Table 13.

## One-state Kalman-filter excerpt (Supplement Section 5.5)

The original supplementary document **Listing 27, p. 26** records a one-state Kalman prediction-error recursion with observation error, forecast-error variance, filtered mean/variance and Gaussian prediction-error log-likelihood.

- [`src/kalman_one_state_excerpt.py`](../src/kalman_one_state_excerpt.py): a small **adaptation of that documented recursion**, with fixed parameters and basic numerical input validation.
- [`tests/test_kalman_one_state_excerpt.py`](../tests/test_kalman_one_state_excerpt.py): four tests covering a hand-computed update, finite multi-step behaviour, measurement precision and invalid inputs.

This is the **filtering recursion**, not an estimation of the full MF-KF-1S measurement system, not the two-state model, and not a reproduction of thesis forecast metrics. Both original-method excerpts were run locally and passed **eight tests together**.

## Why this matters beyond financial volatility

The code enforces the same question that matters in production forecasting: **What did the system genuinely know at the time it issued a prediction?**

For reproducible research, the 75-page supplementary PDF also explains:
- Log-OU versus CIR simulation calibration (Section 2);
- shared DGP paths across restricted information designs (Section 3.5);
- rolling model refits at approximately quarterly intervals and forecast origins every 15 trading days (Section 4);
- MIDAS nonlinear lag-decay search and KF prediction-error likelihood (Section 5);
- how the OHLC target and empirical release-aligned macro measurements were constructed (Section 6);
- empirical forecast and robustness diagnostics (Sections 7–10).

**Publication:** The entire PDF has not been uploaded because its cover contains the author's student number and other academic identification. The extracted code here contains no such fields.
