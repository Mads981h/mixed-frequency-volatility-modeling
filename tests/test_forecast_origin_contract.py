import sys
import unittest
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from forecast_origin_contract import ForecastOrigin, releases_to_daily_step


class TestTimingContract(unittest.TestCase):
    def test_only_observed_data_allowed(self):
        o = ForecastOrigin(t=15, T_full=40, train_end=24)
        o.check_y_index(15)
        o.check_hf_index(15)
        o.check_macro_release(12)
        for method in (o.check_y_index, o.check_hf_index, o.check_macro_release):
            with self.assertRaises(ValueError):
                method(16)

    def test_no_macro_leak_before_release(self):
        values = releases_to_daily_step(50, [(10, .1), (31, .3)])
        self.assertTrue(np.all(np.isnan(values[:10])))
        self.assertTrue(np.all(values[10:31] == .1))
        self.assertTrue(np.all(values[31:] == .3))

    def test_valid_horizons(self):
        o = ForecastOrigin(t=38, T_full=40, train_end=30)
        self.assertEqual(o.target(1), 39)
        self.assertFalse(o.target_valid(5))
        self.assertEqual(o.y_slice().stop, 39)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            ForecastOrigin(t=40, T_full=40, train_end=30)
        with self.assertRaises(ValueError):
            releases_to_daily_step(20, [(21, 1.0)])


if __name__ == '__main__':
    unittest.main()
