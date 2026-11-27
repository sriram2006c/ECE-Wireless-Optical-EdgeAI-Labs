"""OFDM wireless communication transceiver simulation over an AWGN channel."""

import math
import numpy as np


def _qpsk_mod(bits: np.ndarray) -> np.ndarray:
    pairs = bits.reshape(-1, 2)
    real = 1.0 - 2.0 * pairs[:, 0]
    imag = 1.0 - 2.0 * pairs[:, 1]
    return (real + 1j * imag) / math.sqrt(2.0)


def _qpsk_demod(symbols: np.ndarray) -> np.ndarray:
    b0 = (symbols.real < 0).astype(np.uint8)
    b1 = (symbols.imag < 0).astype(np.uint8)
    out = np.empty(symbols.size * 2, dtype=np.uint8)
    out[0::2] = b0
    out[1::2] = b1
    return out


def theoretical_qpsk_ber(eb_n0_db: float) -> float:
    """Analytical QPSK BER in AWGN: 0.5 * erfc(sqrt(Eb/N0))."""
    eb_n0_lin = 10.0 ** (eb_n0_db / 10.0)
    return 0.5 * math.erfc(math.sqrt(eb_n0_lin))


def simulate_ofdm_qpsk(
    eb_n0_db: float,
    num_subcarriers: int = 64,
    cp_len: int = 16,
    num_symbols: int = 500,
    seed: int = 42,
) -> float:
    """Simulate a QPSK-OFDM link with IFFT/FFT and Cyclic Prefix over AWGN."""
    rng = np.random.default_rng(seed)
    bits_per_ofdm = num_subcarriers * 2
    tx_bits = rng.integers(0, 2, size=(num_symbols, bits_per_ofdm), dtype=np.uint8)

    tx_syms = _qpsk_mod(tx_bits.ravel()).reshape(num_symbols, num_subcarriers)
    time_domain = np.fft.ifft(tx_syms, axis=1) * math.sqrt(num_subcarriers)

    # Prepend cyclic prefix
    tx_cp = np.concatenate([time_domain[:, -cp_len:], time_domain], axis=1)

    # AWGN noise scaled for unit-energy QPSK (2 bits/sym -> Es/N0 = 2 * Eb/N0)
    eb_n0_lin = 10.0 ** (eb_n0_db / 10.0)
    noise_var = 1.0 / (2.0 * eb_n0_lin)
    noise = math.sqrt(noise_var / 2.0) * (
        rng.standard_normal(tx_cp.shape) + 1j * rng.standard_normal(tx_cp.shape)
    )
    rx_cp = tx_cp + noise

    # Remove cyclic prefix & demodulate
    rx_time = rx_cp[:, cp_len:]
    rx_syms = np.fft.fft(rx_time, axis=1) / math.sqrt(num_subcarriers)
    rx_bits = _qpsk_demod(rx_syms.ravel())

    return float(np.mean(tx_bits.ravel() != rx_bits))


if __name__ == "__main__":
    print("Eb/N0 (dB) | Simulated OFDM BER | Theoretical QPSK BER")
    print("-" * 54)
    for snr in (0, 2, 4, 6, 8, 10):
        sim_ber = simulate_ofdm_qpsk(snr)
        theo_ber = theoretical_qpsk_ber(snr)
        print(f"{snr:10d} | {sim_ber:18.6f} | {theo_ber:20.6f}")
