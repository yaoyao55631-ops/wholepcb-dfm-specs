import unittest
from tools.ipc2221_trace_calculator import (
    calc_ipc2221_trace_width,
    calc_microstrip_impedance,
)


class TestIPC2221Calculator(unittest.TestCase):
    def test_external_1oz_3a_10c(self):
        res = calc_ipc2221_trace_width(current_a=3.0, temp_rise_c=10.0, copper_oz=1.0, layer="external")
        # Standard IPC-2221 reference for 3A, 10C rise, 1oz external is ~56 mil (~1.42 mm)
        self.assertGreater(res.width_mil, 50.0)
        self.assertLess(res.width_mil, 62.0)
        self.assertEqual(res.recommended_min_clearance_mil, 4.0)

    def test_internal_requires_wider_trace_than_external(self):
        ext = calc_ipc2221_trace_width(current_a=5.0, temp_rise_c=10.0, copper_oz=2.0, layer="external")
        internal = calc_ipc2221_trace_width(current_a=5.0, temp_rise_c=10.0, copper_oz=2.0, layer="internal")
        self.assertGreater(internal.width_mil, ext.width_mil * 2.0)
        self.assertEqual(ext.recommended_min_clearance_mil, 6.0)

    def test_heavy_copper_etch_clearance(self):
        res = calc_ipc2221_trace_width(current_a=30.0, temp_rise_c=20.0, copper_oz=4.0, layer="external")
        self.assertEqual(res.recommended_min_clearance_mil, 10.0)
        self.assertGreater(res.width_mm, 5.0)

    def test_50ohm_microstrip(self):
        # 7.2 mil trace over 4.0 mil prepreg (Er=4.1, 1 oz) ≈ 45-53 Ohm
        res = calc_microstrip_impedance(width_mil=7.2, height_mil=4.0, copper_oz=1.0, er=4.1)
        self.assertGreater(res.z0_ohm, 44.0)
        self.assertLess(res.z0_ohm, 56.0)


if __name__ == "__main__":
    unittest.main()
