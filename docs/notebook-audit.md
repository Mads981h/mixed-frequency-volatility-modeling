# Original notebook review — publication audit

**Reviewed input:** `Christensen_Style_Volatility_Measurement_Diagnostic_SIM_CASES_OPTIMIZED_EXTENDED.ipynb`.

## What it contains

A substantial **diagnostic measurement-system research notebook** with 29 cells and large code sections. It includes:
- FRED and Yahoo Finance/yfinance data retrieval;
- volatility-proxy construction, released macro data and optional hourly market measurements;
- AR, ARIMA, GARCH, MIDAS-style and mixed-frequency Kalman approaches;
- simulation-aligned information cases `Pure`, `Macro`, `Daily`, `MacroDaily`, `All`;
- out-of-sample comparisons, loss-difference tests, model-set uncertainty and additional diagnostics.

**It is not the complete research codebase** that independently reproduces all of the thesis' Monte Carlo and empirical evidence.

## Why the notebook is not uploaded as-is

The original contains:
- **machine-specific absolute paths**, including a personal macOS home directory;
- references to local CSV tables and figure directories that are not in the repository;
- cached output cells that make the file significantly larger;
- reliance on external data APIs and packages (`yfinance`, FRED, `arch`, `statsmodels`, `sklearn`, `scipy`, `numba` and others);
- potentially time-sensitive data downloads whose revised values may differ from the study's original inputs.

This does **not** mean the notebook is unsafe or that credentials were detected. It means publication and reproducibility require deliberate review.

## Next steps before uploading a cleaned copy

1. Replace local absolute paths with `pathlib.Path` expressions under a repo-local `data/` or `outputs/`.
2. Introduce a config cell and `requirements.txt` or environment lockfile for the original notebook's additional dependencies.
3. Clear cached cell outputs, execution counts, and metadata that is machine-specific.
4. Redact personal academic identifiers and inspect strings for private data, license-restricted data and secrets.
5. Separate sections that can run with generated data from those that require external APIs.
6. Rerun from top to bottom using a clean environment and document which parts succeed or fail.
7. Document which exact sections reproduce published thesis tables; do not silently substitute new estimates for those from the thesis.
8. Add only **small reviewed figures** to the GitHub repository.

## What IS currently provided

- A [transcription of the original Table 13](../results/empirical_headline_table13.csv) and a source-labelled visualization.
- A [tested, new synthetic educational Python script](../src/synthetic_mixed_frequency_demo.py) that illustrates some core ideas without external dependencies except NumPy and Matplotlib.
- Its explicit [limitations and setup](synthetic-demo.md).

## Intellectual honesty

The synthetic model script **does not claim to run the original thesis**. Its Kalman filter is an oracle-parameter illustration, its lag weights are fixed, and its sparse-release signal is simplified. These differences are stated on purpose.
