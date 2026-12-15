"""EP-003: lightning exposure, risk and rolling sphere (port of EPC-291 calculation/lightning)."""
import math
import unittest

from earthinglightningharness.modules.lightning_risk import domain


class LightningTest(unittest.TestCase):
    def test_collection_area_of_an_isolated_structure(self):
        self.assertAlmostEqual(domain.collection_area(40, 20, 8), 800 + 48 * 60 + math.pi * 576)

    def test_a_terminal_protects_less_higher_up(self):
        self.assertAlmostEqual(domain.protected_radius(13, 0, 45), math.sqrt(13 * 77))
        self.assertGreater(domain.protected_radius(13, 8, 45), domain.protected_radius(13, 10, 45))

    def test_nothing_above_the_terminal_and_no_method_above_the_sphere(self):
        self.assertEqual(domain.protected_radius(10, 12, 45), 0.0)
        self.assertIsNone(domain.protected_radius(50, 10, 45))


if __name__ == "__main__":
    unittest.main()
