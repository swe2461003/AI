import math
import unittest

from scripts.calculate_tc import calculate_tc


class CriticalTemperatureTests(unittest.TestCase):
    def test_mono_lic6(self):
        self.assertAlmostEqual(calculate_tc(0.61, 277.8), 8.17, places=2)

    def test_sensitivity(self):
        base = calculate_tc(0.61, 277.8)
        self.assertGreater(calculate_tc(1.0, 277.8), base)
        self.assertAlmostEqual(calculate_tc(0.61, 555.6), 2 * base)
        self.assertLess(calculate_tc(0.61, 277.8, 0.13), base)

    def test_invalid_parameters(self):
        for params in [(0, 277.8), (0.03, 277.8), (0.61, -1), (math.nan, 277.8)]:
            with self.subTest(params=params), self.assertRaises(ValueError):
                calculate_tc(*params)

