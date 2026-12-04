"""Adapted from the thesis Supplementary Material, Sections 3.1–3.3.

Small, self-contained example of observed-information timing.
NOT the complete original simulation or empirical research pipeline.
"""
from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class ForecastOrigin:
    """Origin t is close-of-day t; forecasts at horizon h target t+h."""
    t: int
    T_full: int
    train_end: int

    def __post_init__(self):
        if not (0 <= self.t < self.T_full):
            raise ValueError(f'Origin t={self.t} outside available grid')
        if not (0 <= self.train_end <= self.T_full):
            raise ValueError('Training endpoint outside grid')

    def target(self, horizon: int) -> int:
        if horizon < 1:
            raise ValueError('Forecast horizon must be positive')
        return self.t + horizon

    def target_valid(self, horizon: int) -> bool:
        return self.target(horizon) < self.T_full

    def y_slice(self) -> slice:
        return slice(0, self.t + 1)

    def check_y_index(self, index: int):
        if not (0 <= index <= self.t):
            raise ValueError('Future or invalid target observation')

    def check_hf_index(self, index: int):
        if not (0 <= index <= self.t):
            raise ValueError('Future or invalid market measurement')

    def check_macro_release(self, release_day: int):
        if not (0 <= release_day <= self.t):
            raise ValueError('Unreleased or invalid macro observation')


def releases_to_daily_step(T: int, scheduled_releases):
    """Latest observed macro value as of each day, NaN until first release.

    scheduled_releases: iterable of (release_day, numeric_value).
    This is release-calendar logic, NOT a real macro vintage database.
    """
    if T < 1:
        raise ValueError('T must be positive')
    values = np.full(T, np.nan)
    for day, val in sorted(scheduled_releases):
        if not (0 <= day < T) or not np.isfinite(val):
            raise ValueError('Bad release date or value')
        values[day] = val
    current = np.nan
    for day in range(T):
        if np.isfinite(values[day]):
            current = values[day]
        else:
            values[day] = current
    return values


def main():
    origin = ForecastOrigin(t=37, T_full=100, train_end=60)
    releases = [(12, 1.1), (35, 1.3), (64, 1.7)]
    step = releases_to_daily_step(100, releases)
    print(f'At origin {origin.t}, macro={step[origin.t]:.1f} (release at 64 unavailable)')
    print(f'Horizon-5 target day={origin.target(5)}')
    try:
        origin.check_macro_release(64)
    except ValueError:
        print('Future macro release correctly rejected')


if __name__ == '__main__':
    main()
