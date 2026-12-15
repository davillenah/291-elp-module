"""EP-002: soil resistivity, electrodes and touch and step voltages (port of EPC-291 calculation/grounding)."""
import math
import unittest

from earthinglightningharness.core.errors import ParameterError
from earthinglightningharness.knowledge.standards import Standards
from earthinglightningharness.modules.earthing_grid import domain as grid
from earthinglightningharness.modules.earthing_grid import parameters as grid_parameters
from earthinglightningharness.modules.soil_model import domain as soil
from earthinglightningharness.modules.soil_model.parameters import Reading
from earthinglightningharness.modules.touch_step_voltage import domain as touch
from earthinglightningharness.modules.touch_step_voltage.parameters import Parameters as TouchParameters


class SoilTest(unittest.TestCase):
    def test_wenner_apparent_resistivity(self):
        self.assertAlmostEqual(soil.apparent(2, 10), 40 * math.pi)

    def test_design_value_by_mean_or_largest_with_the_seasonal_factor(self):
        readings = (Reading(1, 10), Reading(2, 10))
        self.assertAlmostEqual(soil.design(readings, "mean", 1)[1], 30 * math.pi)
        self.assertAlmostEqual(soil.design(readings, "max", 1.5)[1], 60 * math.pi)


class ElectrodeTest(unittest.TestCase):
    def test_rod(self):
        # rho 100, L 3 m, d 16 mm: 100 / (6 pi) (ln(1500) - 1) = 33.49 ohm
        self.assertAlmostEqual(grid.rod(100, 3, 0.016), 100 / (6 * math.pi) * (math.log(1500) - 1))
        self.assertAlmostEqual(grid.rod(100, 3, 0.016), 33.49, places=2)

    def test_grid_by_sverak(self):
        self.assertAlmostEqual(grid.grid(100, 400, 200, 0.5), 100 * (1 / 200 + 1 / math.sqrt(8000) * (1 + 1 / (1 + 0.5 * math.sqrt(0.05)))))

    def test_longer_conductor_less_resistance(self):
        self.assertLess(grid.conductor(100, 40, 0.009, 0.6), grid.conductor(100, 20, 0.009, 0.6))

    def test_limit_of_a_tt_earthing(self):
        self.assertAlmostEqual(grid.limit(0.03, 24, 0.5, 40), 40)  # 400 ohm capped by the permanent largest
        self.assertAlmostEqual(grid.limit(0.3, 24, 0.5, 40), 40)
        self.assertAlmostEqual(grid.limit(1.0, 24, 0.5, 40), 12)

    def test_rods_needed(self):
        self.assertEqual(grid.rods_needed(40, 10, 0.8), 5)


class TtLimitFromTheStandardTest(unittest.TestCase):
    ROD = {"count": 1, "length_m": 1.5, "diameter_m": 0.0146, "utilisation": 1}

    def parse(self, limit):
        return grid_parameters.parse({"rods": self.ROD, "limit": limit}, Standards())

    def test_the_table_agrees_with_the_rule_it_states(self):
        table = Standards().table("aea-90364-7-771", "tt-protective-earth-resistance")
        rules = table["rules"]
        for rcd, _, ra_24, allowed in table["grids"][0]["rows"]:
            with self.subTest(rcd_a=rcd):
                self.assertAlmostEqual(grid.limit(rcd, rules["touch_voltage_limit_v"], rules["adoption_factor"], rules["largest_permanent_ohm"]),
                                       allowed, delta=0.01 * allowed + 0.05)
                self.assertAlmostEqual(ra_24, rules["touch_voltage_limit_v"] / rcd, delta=0.01 * ra_24 + 0.05)

    def test_the_values_come_from_the_named_standard(self):
        limit = self.parse({"standard": "aea-90364-7-771", "rcd_a": 0.03}).limit
        self.assertEqual((limit.touch_v, limit.adoption_factor, limit.largest_ohm, limit.standard), (24, 0.5, 40, "aea-90364-7-771"))

    def test_a_value_is_not_declared_twice(self):
        with self.assertRaisesRegex(ParameterError, "touch_v"):
            self.parse({"standard": "aea-90364-7-771", "rcd_a": 0.03, "touch_v": 50})

    def test_an_unknown_standard_is_refused(self):
        with self.assertRaisesRegex(ParameterError, "standard"):
            self.parse({"standard": "iec-60364-4-41", "rcd_a": 0.03})

    def test_declared_values_still_serve_other_jurisdictions(self):
        limit = self.parse({"rcd_a": 0.03, "touch_v": 50, "adoption_factor": 1, "largest_ohm": 100}).limit
        self.assertEqual((limit.touch_v, limit.standard), (50, ""))


class TouchStepTest(unittest.TestCase):
    def test_tolerable_voltages_and_rise_of_potential(self):
        p = TouchParameters(100, 0.5, 3000, 0.75, 0.116, 50, 1000, 1.5, 6)
        r = touch.check(p, 5)
        body = 0.116 / math.sqrt(0.5)
        self.assertAlmostEqual(r.touch_v, (1000 + 1.5 * 2250) * body)
        self.assertAlmostEqual(r.step_v, (1000 + 6 * 2250) * body)
        self.assertEqual(r.gpr_v, 500)


if __name__ == "__main__":
    unittest.main()
