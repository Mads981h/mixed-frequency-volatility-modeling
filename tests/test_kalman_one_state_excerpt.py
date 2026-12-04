import sys
import unittest
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from kalman_one_state_excerpt import kalman_filter_1s


class TestKalmanOneState(unittest.TestCase):
    def test_one_step_hand_calculation(self):
        r = kalman_filter_1s([1.], [0.], phi=.8, Q=.1, R=1., h0=0., P0=1.)
        self.assertAlmostEqual(r.filtered_state[0], .5)
        self.assertAlmostEqual(r.filtered_variance[0], .5)
        self.assertAlmostEqual(r.log_likelihood, -.5*(np.log(2*np.pi)+np.log(2)+.5))

    def test_arrays_and_finite_output(self):
        y = np.linspace(-1, 1, 200)
        r = kalman_filter_1s(y, np.zeros_like(y), .9, .05, .2, 0., 1.)
        self.assertEqual(len(r.filtered_state), len(y))
        self.assertTrue(np.all(np.isfinite(r.filtered_state)))
        self.assertTrue(np.all(r.filtered_variance >= 0))
        self.assertTrue(np.isfinite(r.log_likelihood))

    def test_more_precise_measurements_receive_greater_weight(self):
        a = kalman_filter_1s([1.], [0.], .8, .05, R=.1, h0=0., P0=1.)
        b = kalman_filter_1s([1.], [0.], .8, .05, R=5., h0=0., P0=1.)
        self.assertGreater(a.filtered_state[0], b.filtered_state[0])

    def test_invalid_variance_rejected(self):
        with self.assertRaises(ValueError):
            kalman_filter_1s([1.], [0.], .8, -.1, 1., 0., 1.)
        with self.assertRaises(ValueError):
            kalman_filter_1s([np.nan], [0.], .8, .1, 1., 0., 1.)


if __name__ == '__main__':
    unittest.main()
