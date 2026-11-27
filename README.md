# ECE Wireless, Optical, EMF & Edge AI Labs

A collection of **Electronics & Communication Engineering (ECE)** simulations, empirical Edge AI benchmarks, Scilab electromagnetic field labs, and embedded digital logic implementations.

---

## Modules

| Directory | Domain | Key Implementation |
|---|---|---|
| [`ofdm_wireless_sim/`](ofdm_wireless_sim/) | Wireless Communication | QPSK-OFDM transceiver (`64` subcarriers, `16`-sample cyclic prefix, IFFT/FFT, AWGN channel) & theoretical BER comparison |
| [`optical_wdm_link/`](optical_wdm_link/) | Optical Communication | `400 km` 16-channel DWDM optical backbone link budget (`1550 nm` SMF-28, EDFA gain) & LDR-based fiber-break ADC classifier |
| [`edge_ai_benchmarks/`](edge_ai_benchmarks/) | Edge AI & Signal Processing | Statistical paired t-test on `1,000`-row IoT AES vs. RSA dataset, 1D Kalman Filter vs. Moving Average denoising, and FFT vs. Haar DWT |
| [`embedded_alu/`](embedded_alu/) | Digital Logic / Arduino | 4-bit Multi-Mode ALU firmware (`ADD`, `SUB`, `AND`, `OR`, `XOR`, `NOT`) with carry/borrow flag & Python reference verifier |
| [`emf_scilab_labs/`](emf_scilab_labs/) | Electromagnetics | Scilab scripts covering coordinate transformations, vector fields, and EMF laboratory experiments |

---

## Quick Start & Verification

```bash
# Run individual ECE simulations
python ofdm_wireless_sim/ofdm_sim.py
python optical_wdm_link/wdm_link_budget.py
python edge_ai_benchmarks/analyze_edge_ai.py

# Run full automated test suite
python -m unittest discover -s tests -v
```

### Dependencies
- Python 3.10+
- `numpy`, `scipy`

---

## Development Note
Includes original Scilab EMF lab scripts and the `1,000`-row IoT encryption dataset alongside **AI-assisted Python simulation and verification scripts** (`QPSK-OFDM`, `400 km` DWDM link budget, Kalman/FFT benchmarks, and 4-bit ALU verifier).
