"""EP-002: soil resistivity, electrodes and touch and step voltages (port of EPC-291 calculation/grounding)."""
import math
import unittest

from earthinglightningharness.modules.earthing_grid import domain as grid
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
