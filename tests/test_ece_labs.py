import importlib.util
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load_module(rel_path: str, name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel_path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


ofdm = load_module("ofdm_wireless_sim/ofdm_sim.py", "ofdm_sim")
wdm = load_module("optical_wdm_link/wdm_link_budget.py", "wdm_link_budget")
edge = load_module("edge_ai_benchmarks/analyze_edge_ai.py", "analyze_edge_ai")
alu = load_module("embedded_alu/verify_alu.py", "verify_alu")


class TestECELabs(unittest.TestCase):
    def test_ofdm_ber_improves_with_snr(self):
        ber_low = ofdm.simulate_ofdm_qpsk(0.0)
        ber_high = ofdm.simulate_ofdm_qpsk(10.0)
        self.assertGreater(ber_low, ber_high)
        self.assertLess(ber_high, 1e-3)

    def test_wdm_400km_link_and_ldr_fault(self):
        res = wdm.analyze_wdm_link(wdm.WdmLinkSpec())
        self.assertEqual(res["spans"], 5)
        self.assertEqual(res["edfas"], 4)
        self.assertTrue(res["feasible"])
        self.assertEqual(wdm.classify_fiber_ldr_adc(450), "FAULT_BREAK")
        self.assertEqual(wdm.classify_fiber_ldr_adc(2900), "LINK_OK")

    def test_edge_ai_benchmarks(self):
        csv_path = ROOT / "edge_ai_benchmarks" / "iot_encryption_performance_1000_rows.csv"
        enc = edge.analyze_aes_vs_rsa(csv_path)
        self.assertEqual(enc["samples"], 1000)
        self.assertLess(enc["aes_mean_ms"], enc["rsa_mean_ms"])
        self.assertLess(enc["p_value"], 1e-6)

        den = edge.benchmark_denoising()
        self.assertLess(den["kalman_rmse"], den["noisy_rmse"])

        trf = edge.benchmark_fft_vs_haar_dwt()
        self.assertLess(trf["energy_diff"], 1e-8)

    def test_4bit_alu_operations(self):
        self.assertEqual(alu.alu_4bit(9, 10, 0), (3, True))   # 19 -> 3 + carry
        self.assertEqual(alu.alu_4bit(3, 5, 1), (14, True))   # 3 - 5 -> 14 mod 16 + borrow
        self.assertEqual(alu.alu_4bit(0b1100, 0b1010, 2), (0b1000, False))
        self.assertEqual(alu.alu_4bit(0b1100, 0b1010, 3), (0b1110, False))
        self.assertEqual(alu.alu_4bit(0b1100, 0b1010, 4), (0b0110, False))
        self.assertEqual(alu.alu_4bit(0b0101, 0, 5), (0b1010, False))


if __name__ == "__main__":
    unittest.main()
