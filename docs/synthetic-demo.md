# Synthetic demonstration — independent from the original thesis

The file [`src/synthetic_mixed_frequency_demo.py`](../src/synthetic_mixed_frequency_demo.py) is **new educational code**, not a copy or complete reproduction of the 2026 thesis.

## Goal
Explain how a latent persistent volatility-like state can be inferred from noisy daily target observations, daily market-like signals and an additional **sparse, monthly-release-like** observation.

A simple regression uses fixed beta-shaped lag weights across 20 recent daily market observations, alongside the latest **already-released** sparse measurement. A scalar Kalman filter illustrates noisy-measurement fusion.

## Exact limitations

1. **Synthetic data only.** No real S&P 500, FRED or hourly ETF data.
2. **Not the thesis' estimated MIDAS:** the beta-shaped lag weights are *fixed*, not fitted through the full nonlinear MIDAS design.
3. **Oracle Kalman filter:** the filter receives the *true* DGP parameters. Its test RMSE **cannot** be presented as a fair estimated-parameter comparison against fitted AR and lag-weighted regression.
4. **Simplified monthly timing:** the sparse measurement represents the latent state **on its release day**. Real macro releases often describe an earlier reference period and require the release-alignment mechanism from the actual thesis.
5. The script runs only horizons **1, 5 and 21 days**. The original thesis tested **1, 5, 21 and 63** days.
6. Simulated numbers and figures **are not** the original empirical 7.93% or the original 18/20 wins. Those belong to the separate report-derived [Table 13 CSV](../results/empirical_headline_table13.csv).

## Run locally

```bash
python -m pip install -r requirements.txt
python src/synthetic_mixed_frequency_demo.py --output figures
python -m unittest discover -s tests -v
```

This creates `synthetic_signal_extraction.svg` and `synthetic_forecast_rmse.svg` under `figures/`.

## Verification

The source has been run with the chosen deterministic seed (`2026`) in a Python environment, and **4 automated unit/smoke tests passed**. Expected one-day outputs in that environment:

| Method | RMSE (illustrative) |
|---|---:|
| AR estimated on training data | 0.7227 |
| Lag-weighted regression estimated on training data | 0.6474 |
| Kalman target-only (oracle parameters) | 0.6549 |
| Kalman target + daily + sparse (oracle parameters) | 0.6128 |

**Never interpret these as thesis results**, a live financial edge or comparative evidence of filter superiority.

## Key competency demonstrated
A *reproducible, source-labelled* teaching example with explicit train/test periods, an information-set rule, parameter transparency, plotted diagnostics and tests.
