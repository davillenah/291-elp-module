"""ELP-MC-01: two-layer earth fitted to the Wenner readings."""
import math
import unittest

from earthinglightningharness.core import language
from earthinglightningharness.core.errors import ParameterError
from earthinglightningharness.modules.soil_model import domain, parameters
from earthinglightningharness.modules.soil_model.module import SoilModelModule

SPACINGS = (1, 2, 4, 8, 16)
SEARCH = {"depth_m": [0.5, 5, 0.5], "reflection_factor": [-0.9, 0.9, 0.1], "series_terms": 40}


def readings_of(rho1, rho2, depth):
    k = (rho2 - rho1) / (rho2 + rho1)
    return [{"spacing_m": a, "resistance_ohm": domain.two_layer_apparent(rho1, k, depth, a, 40) / (2 * math.pi * a)} for a in SPACINGS]


class TwoLayerTest(unittest.TestCase):
    def test_a_uniform_earth_gives_its_own_resistivity(self):
        self.assertAlmostEqual(domain.two_layer_apparent(100, 0.0, 2, 4, 20), 100)

    def test_a_known_two_layer_earth_is_found_again(self):
        p = parameters.parse({"readings": readings_of(50, 450, 2.0), "adoption": "mean", "seasonal_factor": 1, "two_layer": SEARCH})
        rho1, rho2, depth, error = domain.fit_two_layer(p.readings, p.two_layer.depths_m, p.two_layer.factors, p.two_layer.terms)
        self.assertAlmostEqual(rho1, 50, delta=0.5)
        self.assertAlmostEqual(rho2, 450, delta=5)
        self.assertEqual(depth, 2.0)
        self.assertLess(error, 1e-6)

    def test_the_search_is_checked(self):
        base = {"readings": readings_of(50, 450, 2.0), "adoption": "mean", "seasonal_factor": 1}
        for bad in ({**SEARCH, "reflection_factor": [-1, 0.9, 0.1]}, {**SEARCH, "depth_m": [2, 1, 0.5]}):
            with self.subTest(search=bad), self.assertRaises(ParameterError):
                parameters.parse({**base, "two_layer": bad})
        with self.assertRaises(ParameterError):
            parameters.parse({**base, "readings": base["readings"][:2], "two_layer": SEARCH})

    def test_the_report_says_it_in_both_languages_and_the_design_value_stays(self):
        module = SoilModelModule()
        raw = {"readings": readings_of(50, 450, 2.0), "adoption": "mean", "seasonal_factor": 1}
        uniform, layered = module.compute(module.parse(raw), {}), module.compute(module.parse({**raw, "two_layer": SEARCH}), {})
        self.assertEqual(uniform.design, layered.design)
        for code in ("es", "en"):
            with self.subTest(language=code), language.use(code):
                self.assertIn("450", module.markers(module.parse({**raw, "two_layer": SEARCH}), layered)["TWO_LAYER"])


if __name__ == "__main__":
    unittest.main()
