"""ELP-MC-05: least section of the protective conductors by AEA 90364-7-771."""
import unittest

from earthinglightningharness.core import language
from earthinglightningharness.core.errors import ParameterError
from earthinglightningharness.knowledge.standards import Standards
from earthinglightningharness.modules.protective_conductor import domain, parameters
from earthinglightningharness.modules.protective_conductor.module import ProtectiveConductorModule

SIZES = [1.5, 2.5, 4, 6, 10, 16, 25, 35, 50, 70, 95, 120, 150, 185, 240, 300]


def circuit(**change):
    base = {"id": "C1", "line_mm2": 10, "line_material": "copper", "line_insulation": "pvc-70", "pe_material": "copper",
            "pe_insulation": "pvc-70", "pe_arrangement": "in_cable", "fault_current_a": 1000, "clearing_time_s": 0.4}
    return {**base, **change}


def raw(*circuits, sizes=SIZES):
    return {"standard": "aea-90364-7-771", "standard_sizes_mm2": sizes, "circuits": list(circuits)}


class TableTest(unittest.TestCase):
    def setUp(self):
        self.p = parameters.parse(raw(circuit()), Standards())

    def test_the_steps_of_table_771_18_iii(self):
        for line, pe in ((4, 4), (16, 16), (25, 16), (35, 16), (50, 25), (240, 120)):
            with self.subTest(line=line):
                self.assertEqual(domain.by_line(line, self.p.steps, 1.0), pe)

    def test_the_k_values_read_from_the_standard(self):
        self.assertEqual(self.p.k_pe[("separate", "epr-xlpe-90", "copper")], 170)  # Table 771-C.III
        self.assertEqual(self.p.k_pe[("in_cable", "pvc-70", "copper")], 115)  # Table 771-C.V
        self.assertEqual(self.p.k_line[("epr-xlpe-90", "aluminium")], 94)  # Table 771.19.II

    def test_next_standard_size(self):
        self.assertEqual(domain.next_size(16.5, SIZES), 25)
        self.assertEqual(domain.next_size(16, SIZES), 16)
        self.assertIsNone(domain.next_size(400, SIZES))


class ModuleTest(unittest.TestCase):
    def setUp(self):
        self.module = ProtectiveConductorModule()

    def check(self, *circuits, sizes=SIZES):
        p = self.module.parse(raw(*circuits, sizes=sizes))
        return p, self.module.compute(p, {})

    def test_the_larger_of_the_two_criteria_raised_to_a_standard_size(self):
        _, (x,) = self.check(circuit(fault_current_a=3000))
        self.assertAlmostEqual(x.adiabatic, 3000 * 0.4 ** 0.5 / 115)
        self.assertEqual((x.by_line, x.required), (10, 25))

    def test_another_material_scales_the_table_by_k1_over_k2(self):
        _, (x,) = self.check(circuit(line_mm2=95, line_material="aluminium", line_insulation="epr-xlpe-90",
                                     pe_insulation="epr-xlpe-90", pe_arrangement="separate", fault_current_a=1))
        self.assertAlmostEqual(x.by_line, 47.5 * 94 / 170)
        self.assertEqual(x.required, 35)

    def test_a_short_conductor_a_size_off_the_list_and_a_time_out_of_range_are_open_matters(self):
        for language_id in ("es", "en"):
            with self.subTest(language=language_id), language.use(language_id):
                p, r = self.check(circuit(pe_mm2=6, clearing_time_s=8), circuit(id="C2", fault_current_a=200000, clearing_time_s=1))
                matters = self.module.markers(p, r)["OPEN_MATTERS"]
                self.assertEqual(len(self.module.blockers(p, r)), 2)
                self.assertIn("C1", matters)
                self.assertIn("8", matters)
                self.assertIn("C2", matters)

    def test_an_insulation_the_table_does_not_hold_is_refused(self):
        with self.assertRaises(ParameterError):
            self.check(circuit(pe_insulation="paper"))
        with self.assertRaises(ParameterError):
            parameters.parse({**raw(circuit()), "standard": "iec-60364"}, Standards())


if __name__ == "__main__":
    unittest.main()
