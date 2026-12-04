"""One-state Kalman prediction-error recursion adapted from the thesis supplement.

Section 5.5 / Listing 27 of the 2026 supplementary thesis material.
This is a selected method, NOT the complete fitted MF-KF-1S system.
"""
from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class FilterResult:
    log_likelihood: float
    filtered_state: np.ndarray
    filtered_variance: np.ndarray


def kalman_filter_1s(y, x_beta, phi, Q, R, h0, P0):
    """Filter y_t = h_t + noise; h_t = x_beta[t] + phi*h_{t-1} + shock.

    h0/P0 are PRIOR moments for the first observation. x_beta[0] is not
    applied until the recursion to time 1, matching the source listing.
    Parameters are fixed inputs, not estimated by this educational function.
    """
    y = np.asarray(y, dtype=float)
    x_beta = np.asarray(x_beta, dtype=float)
    if y.ndim != 1 or x_beta.shape != y.shape or len(y) == 0:
        raise ValueError('y and x_beta must be nonempty 1D arrays of equal length')
    if not np.all(np.isfinite(y)) or not np.all(np.isfinite(x_beta)):
        raise ValueError('Inputs must be finite')
    if not all(np.isfinite(v) for v in (phi, Q, R, h0, P0)):
        raise ValueError('Parameters must be finite')
    if Q < 0 or R <= 0 or P0 < 0:
        raise ValueError('Variances Q, R, P0 must be nonnegative and R positive')
    if abs(phi) >= 1:
        raise ValueError('Use stable |phi| < 1 in this example')

    log_likelihood = 0.0
    mean_pred, var_pred = float(h0), float(P0)
    means = np.empty(len(y))
    variances = np.empty(len(y))
    for t, obs in enumerate(y):
        innovation = obs - mean_pred
        f = var_pred + R
        log_likelihood += -.5 * (np.log(2 * np.pi) + np.log(f) + innovation**2 / f)
        gain = var_pred / f
        mean_filtered = mean_pred + gain * innovation
        var_filtered = (1 - gain) * var_pred
        means[t], variances[t] = mean_filtered, var_filtered
        if t + 1 < len(y):
            mean_pred = x_beta[t + 1] + phi * mean_filtered
            var_pred = phi**2 * var_filtered + Q
    return FilterResult(float(log_likelihood), means, variances)


def main():
    rng = np.random.default_rng(2026)
    n = 140
    phi, Q, R = .92, .05, .2
    state = np.zeros(n)
    for t in range(1, n):
        state[t] = phi * state[t - 1] + rng.normal(0, np.sqrt(Q))
    observed = state + rng.normal(0, np.sqrt(R), n)
    result = kalman_filter_1s(observed, np.zeros(n), phi, Q, R, 0., 1.)
    print(f'Filtered {n} synthetic observations')
    print(f'log likelihood = {result.log_likelihood:.3f}')
    print(f'last filtered state = {result.filtered_state[-1]:.3f}')


if __name__ == '__main__':
    main()
