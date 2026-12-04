"""Educational mixed-frequency demonstration: NOT the full 2026 thesis pipeline.

Simulates a latent persistent state observed through noisy daily measurements
and a sparse monthly-release-like measurement. No real financial data or APIs.

The Kalman filter is given the true synthetic DGP parameters (an *oracle* demo),
so its RMSE must not be interpreted as a fair estimated-model comparison with
AR or the MIDAS-style weighted-lag regression.
"""

from pathlib import Path
import argparse
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

SEED = 2026
N = 1100
FIRST_ORIGIN = 80
TRAIN_END = 760
MARKET_LAGS = 20
PARAMS = {
    'mu': -0.5,
    'phi': 0.965,
    'process_sd': 0.16,
    'target_sd': 0.60,
    'market_sd': 0.27,
    'release_sd': 0.15,
}


def generate_data(n=N, seed=SEED):
    """Produce observations; sparse signal appears ONLY on its release day."""
    rng = np.random.default_rng(seed)
    mu, phi = PARAMS['mu'], PARAMS['phi']
    q = PARAMS['process_sd']
    x = np.empty(n)
    x[0] = rng.normal(mu, q / np.sqrt(1 - phi**2))
    for t in range(1, n):
        x[t] = mu + phi * (x[t - 1] - mu) + rng.normal(0, q)

    y = x + rng.normal(0, PARAMS['target_sd'], n)
    market = x + rng.normal(0, PARAMS['market_sd'], n)
    release = np.full(n, np.nan)
    release_days = np.arange(20, n, 21)
    release[release_days] = x[release_days] + rng.normal(
        0, PARAMS['release_sd'], len(release_days)
    )
    # This demo treats each sparse observation as measuring the state ON its
    # release day. Real macro releases often refer to earlier periods and
    # require a more elaborate observation equation/timing treatment.
    return {'state': x, 'target': y, 'market': market, 'release': release,
            'release_days': release_days}


def last_released_value(releases):
    """No back-filling: values appear only from their publication date onward."""
    result = np.full(len(releases), np.nan)
    observed = np.nan
    for t, val in enumerate(releases):
        if np.isfinite(val):
            observed = val
        result[t] = observed
    return result


def kalman_filter(observations, include_market=True, include_release=True):
    """Scalar Gaussian filter with optional daily and sparse measurements."""
    n = len(observations['target'])
    mu = PARAMS['mu']
    phi = PARAMS['phi']
    qvar = PARAMS['process_sd'] ** 2
    var = qvar / (1 - phi**2)
    mean = mu
    filtered = np.empty(n)
    for t in range(n):
        if t:
            mean = mu + phi * (mean - mu)
            var = phi * phi * var + qvar
        candidates = [(observations['target'][t], PARAMS['target_sd']**2)]
        if include_market:
            candidates.append((observations['market'][t], PARAMS['market_sd']**2))
        if include_release and np.isfinite(observations['release'][t]):
            candidates.append((observations['release'][t], PARAMS['release_sd']**2))
        for obs, measurement_var in candidates:
            gain = var / (var + measurement_var)
            mean = mean + gain * (obs - mean)
            var = (1 - gain) * var
        filtered[t] = mean
    return filtered


def beta_lag_weights(k=MARKET_LAGS, a=1.05, b=3.0):
    """Fixed positive beta-shaped lag weights; NOT re-estimated MIDAS weights."""
    u = (np.arange(k) + 0.5) / k
    weights = u ** (a - 1) * (1 - u) ** (b - 1)
    return weights / weights.sum()


def regression_features(data, horizon, use_extra):
    """Origin t predicts target[t+h]; only data available by t enter."""
    latest = last_released_value(data['release'])
    origins = np.arange(FIRST_ORIGIN, len(data['target']) - horizon)
    y_target = data['target'][origins + horizon]
    if not use_extra:
        features = data['target'][origins, None]
    else:
        weights = beta_lag_weights()
        lagged_market = np.array([
            data['market'][t - np.arange(MARKET_LAGS)] for t in origins
        ])
        market_block = lagged_market @ weights
        features = np.column_stack([
            data['target'][origins], market_block, latest[origins]
        ])
    return origins, features, y_target


def fit_ols(train_x, train_y):
    x = np.column_stack([np.ones(len(train_x)), train_x])
    return np.linalg.lstsq(x, train_y, rcond=None)[0]


def predict_ols(beta, test_x):
    return np.column_stack([np.ones(len(test_x)), test_x]) @ beta


def evaluate(data, horizon=1):
    origins_ar, x_ar, y = regression_features(data, horizon, False)
    origins_mf, x_mf, y_mf = regression_features(data, horizon, True)
    assert np.array_equal(origins_ar, origins_mf)
    assert np.allclose(y, y_mf)
    train = origins_ar < TRAIN_END
    test = ~train
    ar = predict_ols(fit_ols(x_ar[train], y[train]), x_ar[test])
    mf = predict_ols(fit_ols(x_mf[train], y[train]), x_mf[test])

    # Oracle KF: parameters are the TRUE synthetic DGP parameters.
    filtered_pure = kalman_filter(data, False, False)
    filtered_full = kalman_filter(data, True, True)
    mu, phi = PARAMS['mu'], PARAMS['phi']
    pred_pure = mu + (phi**horizon) * (filtered_pure[origins_ar[test]] - mu)
    pred_full = mu + (phi**horizon) * (filtered_full[origins_ar[test]] - mu)
    rmse = lambda a, b: float(np.sqrt(np.mean((a - b) ** 2)))
    return {
        'origin_count': int(np.sum(test)),
        'AR (estimated)': rmse(y[test], ar),
        'Lag-weighted regression (estimated)': rmse(y[test], mf),
        'KF target-only (oracle)': rmse(y[test], pred_pure),
        'KF + daily + sparse (oracle)': rmse(y[test], pred_full),
    }


def main(output):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    data = generate_data()
    result = evaluate(data, 1)
    for h in [1, 5, 21]:
        record = evaluate(data, h)
        print(f'Horizon {h} trading day(s), test origins={record["origin_count"]}:')
        for key, val in record.items():
            if key != 'origin_count':
                print(f'  {key}: RMSE={val:.4f}')
    filtered_pure = kalman_filter(data, False, False)
    filtered_full = kalman_filter(data, True, True)
    t = np.arange(350, 520)
    fig, ax = plt.subplots(figsize=(11, 4.7))
    ax.plot(t, data['state'][t], label='Simulated latent state', lw=2)
    ax.plot(t, filtered_pure[t], label='KF: target only', alpha=.85)
    ax.plot(t, filtered_full[t], label='KF: target + daily + sparse', alpha=.9)
    release_in_range = data['release_days'][
        (data['release_days'] >= t[0]) & (data['release_days'] <= t[-1])]
    for r in release_in_range:
        ax.axvline(r, lw=.5, color='gray', alpha=.2)
    ax.set(title='Synthetic signal extraction (known DGP parameters)',
           xlabel='Illustrative trading day', ylabel='Latent signal (arbitrary units)')
    ax.legend(loc='upper left', fontsize=9)
    ax.grid(alpha=.12)
    fig.tight_layout()
    fig.savefig(output / 'synthetic_signal_extraction.svg', bbox_inches='tight')
    plt.close(fig)

    metrics = {k:v for k,v in result.items() if k != 'origin_count'}
    fig, ax = plt.subplots(figsize=(10.5, 4.5))
    bars = ax.barh(list(metrics), list(metrics.values()))
    ax.invert_yaxis()
    ax.set(xlabel='RMSE on simulated out-of-sample observations',
           title='Illustrative one-day forecast errors (KF uses oracle parameters)')
    for rect, val in zip(bars, metrics.values()):
        ax.text(rect.get_width(), rect.get_y()+rect.get_height()/2,
                f'  {val:.3f}', va='center', fontsize=9)
    ax.set_xlim(0, max(metrics.values())*1.21)
    fig.tight_layout()
    fig.savefig(output / 'synthetic_forecast_rmse.svg', bbox_inches='tight')
    plt.close(fig)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', default='figures')
    args = parser.parse_args()
    main(args.output)
