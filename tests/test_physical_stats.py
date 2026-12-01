"""Unit tests for coin physical statistics (volume + material weights).

100% Python Standard Library — Zero External Dependencies.
"""

import math
import unittest

from badge3d_coin_generator.ui_server import (
    DENSITY_TABLE,
    CoinParameters,
    compute_physical_statistics,
)


def _params(**kw):
    base = {"radius": 10.0, "thickness": 2.0, "rim_width": 0.5,
            "rim_height": 0.0}
    base.update(kw)
    fields = CoinParameters.__dataclass_fields__
    return CoinParameters(**{k: v for k, v in base.items() if k in fields})


class TestPhysicalStatistics(unittest.TestCase):
    def test_plain_cylinder_volume(self):
        stats = compute_physical_statistics(_params())
        expect = math.pi * 100.0 * 2.0 / 1000.0
        self.assertAlmostEqual(stats["volume_cm3"], round(expect, 3), places=3)

    def test_weights_follow_density_table(self):
        stats = compute_physical_statistics(_params())
        vol = stats["volume_cm3"]
        for key, density in DENSITY_TABLE.items():
            self.assertAlmostEqual(stats["weights_grams"][key], round(vol * density, 2), places=1)

    def test_rim_geometry_changes_volume(self):
        plain = compute_physical_statistics(_params())
        rimmed = compute_physical_statistics(_params(rim_width=2.0, rim_height=0.4))
        self.assertGreater(rimmed["volume_cm3"], 0)
        self.assertNotEqual(rimmed["volume_cm3"], plain["volume_cm3"])

    def test_out_of_range_inputs_raise(self):
        with self.assertRaises(ValueError):
            compute_physical_statistics(_params(radius=-50.0))
        with self.assertRaises(ValueError):
            compute_physical_statistics(_params(thickness=9999.0))

    def test_slicing_estimates_present(self):
        stats = compute_physical_statistics(_params())
        sl = stats["slicing_estimates"]
        self.assertEqual(sl["layer_count"], math.ceil(2.0 / 0.12))
        self.assertGreater(sl["estimated_print_time_minutes"], 0)


if __name__ == "__main__":
    unittest.main()
