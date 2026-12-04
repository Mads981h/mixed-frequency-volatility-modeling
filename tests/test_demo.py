"""Small reproducibility checks for the new synthetic educational demo."""
import unittest
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from synthetic_mixed_frequency_demo import (
    generate_data, last_released_value, beta_lag_weights,
    regression_features, kalman_filter, evaluate,
)

class TestDemo(unittest.TestCase):
    def test_release_timing_never_backfills_future_data(self):
        data = generate_data(n=250)
        last = last_released_value(data['release'])
        self.assertTrue(np.all(np.isnan(last[:20])))
        self.assertTrue(np.isfinite(last[20]))
        self.assertTrue(np.all(last[20:41] == last[20]))
        self.assertTrue(np.isnan(data['release'][21]))

    def test_weights_are_finite_and_normalized(self):
        w = beta_lag_weights()
        self.assertTrue(np.all(w >= 0))
        self.assertAlmostEqual(float(np.sum(w)), 1.0, places=12)

    def test_target_uses_future_only_for_evaluation(self):
        data = generate_data()
        origins, features, outcomes = regression_features(data, horizon=5, use_extra=True)
        np.testing.assert_array_equal(outcomes, data['target'][origins+5])
        np.testing.assert_array_equal(features[:, 0], data['target'][origins])
        self.assertTrue(np.isfinite(features).all())

    def test_filter_and_evaluation_shapes(self):
        data = generate_data()
        a = kalman_filter(data, False, False)
        b = kalman_filter(data, True, True)
        self.assertEqual(len(a), len(data['target']))
        self.assertTrue(np.isfinite(b).all())
        res = evaluate(data, horizon=21)
        self.assertEqual(res['origin_count'], 1100-21-760)
        for k,v in res.items():
            self.assertTrue(np.isfinite(v))

if __name__ == '__main__':
    unittest.main()
