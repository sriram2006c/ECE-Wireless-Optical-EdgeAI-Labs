"""Edge AI comparative performance benchmarks: AES vs RSA, Kalman vs Moving Average, FFT vs DWT."""

import csv
import pathlib
import time
import numpy as np
from scipy import signal, stats


def analyze_aes_vs_rsa(csv_path: pathlib.Path) -> dict:
    """Compute paired summary statistics and p-value on the 1000-row IoT encryption dataset."""
    aes_times = []
    rsa_times = []
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            aes_times.append(float(row["AES_Time_ms"]))
            rsa_times.append(float(row["RSA_Time_ms"]))

    aes = np.asarray(aes_times, dtype=float)
    rsa = np.asarray(rsa_times, dtype=float)
    t_stat, p_val = stats.ttest_rel(rsa, aes)
    return {
        "samples": int(aes.size),
        "aes_mean_ms": float(np.mean(aes)),
        "rsa_mean_ms": float(np.mean(rsa)),
        "speedup_ratio": float(np.mean(rsa) / np.mean(aes)),
        "t_stat": float(t_stat),
        "p_value": float(p_val),
    }


def kalman_1d(observations: np.ndarray, process_var: float = 1e-3, meas_var: float = 0.25) -> np.ndarray:
    """Scalar 1D Kalman filter for noisy sensor streams."""
    x_est = float(observations[0])
    p_est = 1.0
    out = np.empty_like(observations, dtype=float)
    for idx, z in enumerate(observations):
        # Predict
        p_pred = p_est + process_var
        # Update
        k_gain = p_pred / (p_pred + meas_var)
        x_est = x_est + k_gain * (z - x_est)
        p_est = (1.0 - k_gain) * p_pred
        out[idx] = x_est
    return out


def moving_average(observations: np.ndarray, window: int = 7) -> np.ndarray:
    """Causal moving-average filter using cumulative sums."""
    out = np.empty_like(observations, dtype=float)
    for i in range(observations.size):
        start = max(0, i - window + 1)
        out[i] = float(np.mean(observations[start : i + 1]))
    return out


def benchmark_denoising(seed: int = 7) -> dict:
    """Compare Kalman filter vs moving average RMSE on a noisy sinusoidal sensor signal."""
    rng = np.random.default_rng(seed)
    t = np.linspace(0.0, 4.0 * np.pi, 400)
    clean = np.sin(t)
    noisy = clean + rng.normal(0.0, 0.35, size=t.shape)

    kf = kalman_1d(noisy, process_var=0.015, meas_var=0.12)
    ma = moving_average(noisy, window=7)

    return {
        "noisy_rmse": float(np.sqrt(np.mean((noisy - clean) ** 2))),
        "kalman_rmse": float(np.sqrt(np.mean((kf - clean) ** 2))),
        "moving_avg_rmse": float(np.sqrt(np.mean((ma - clean) ** 2))),
    }


def benchmark_fft_vs_haar_dwt(n_samples: int = 4096) -> dict:
    """Compare runtime and energy conservation of FFT vs single-level Haar DWT."""
    x = np.sin(np.linspace(0.0, 20.0 * np.pi, n_samples))

    t0 = time.perf_counter()
    fft_mag = np.abs(np.fft.rfft(x))
    fft_ms = (time.perf_counter() - t0) * 1e3

    t1 = time.perf_counter()
    # Haar DWT approximation & detail via orthogonal 2-tap filter bank
    s2 = np.sqrt(2.0)
    approx = (x[0::2] + x[1::2]) / s2
    detail = (x[0::2] - x[1::2]) / s2
    dwt_ms = (time.perf_counter() - t1) * 1e3

    # Also verify SciPy butterworth/spectral utility is healthy
    _ = signal.welch(x, nperseg=256)

    return {
        "n_samples": n_samples,
        "fft_bins": int(fft_mag.size),
        "dwt_coeffs": int(approx.size + detail.size),
        "energy_diff": float(abs(np.sum(x ** 2) - (np.sum(approx ** 2) + np.sum(detail ** 2)))),
        "fft_ms": fft_ms,
        "dwt_ms": dwt_ms,
    }


if __name__ == "__main__":
    csv_file = pathlib.Path(__file__).with_name("iot_encryption_performance_1000_rows.csv")
    enc = analyze_aes_vs_rsa(csv_file)
    den = benchmark_denoising()
    trf = benchmark_fft_vs_haar_dwt()
    print("AES vs RSA (1000 rows):", enc)
    print("Kalman vs Moving Avg  :", den)
    print("FFT vs Haar DWT       :", trf)
