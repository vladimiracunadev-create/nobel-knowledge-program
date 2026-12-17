import importlib.util
import math
import unittest
from pathlib import Path

p = Path(__file__).resolve().parents[1] / "premios/fisica/1921/einstein/laboratorios/fotoelectrico.py"
spec = importlib.util.spec_from_file_location("fotoelectrico", p)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class PhotoTests(unittest.TestCase):
    def test_threshold(self):
        self.assertTrue(563 < mod.threshold_nm(2.2) < 564)

    def test_long_wave_below_threshold(self):
        self.assertEqual(mod.experiment(700, 2.2)["emision_umbral_ideal"], "no")

    def test_short_wave_above_threshold(self):
        r = mod.experiment(400, 2.2)
        self.assertEqual(r["emision_umbral_ideal"], "si")
        self.assertAlmostEqual(r["k_max_eV"], 0.899605, places=4)

    def test_bad_wavelength(self):
        with self.assertRaises(ValueError):
            mod.photon_energy_ev(0)

    def test_bad_work(self):
        with self.assertRaises(ValueError):
            mod.experiment(400, 0)

if __name__ == "__main__":
    unittest.main()
