import unittest
from analysis import forecast


class ForecastTest(unittest.TestCase):
    def test_known_decay(self):
        self.assertAlmostEqual(forecast([1, 3], [8, 4], 5)[0], 2)

    def test_late_visit_excluded(self):
        with self.assertRaises(ValueError):
            forecast([1, 6], [8, 4], 6)
