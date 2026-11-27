"""Optical WDM/DWDM 400 km link budget & fiber-break LDR fault detector model."""

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class WdmLinkSpec:
    """Parameters for a multi-span DWDM optical fiber backbone."""

    distance_km: float = 400.0
    span_length_km: float = 80.0
    fiber_attenuation_db_per_km: float = 0.20  # SMF-28 @ 1550 nm
    connector_loss_db: float = 0.5
    num_connectors: int = 4
    mux_demux_loss_db: float = 6.0
    tx_power_per_ch_dbm: float = 0.0
    edfa_gain_db: float = 18.0
    rx_sensitivity_dbm: float = -24.0
    channels: int = 16
    channel_spacing_ghz: float = 100.0  # ITU-T DWDM grid


def analyze_wdm_link(spec: WdmLinkSpec) -> dict:
    """Compute span count, total passive loss, amplifier gain, and power margin."""
    num_spans = math.ceil(spec.distance_km / spec.span_length_km)
    num_edfas = max(num_spans - 1, 0)

    fiber_loss = spec.distance_km * spec.fiber_attenuation_db_per_km
    passive_loss = fiber_loss + spec.connector_loss_db * spec.num_connectors + spec.mux_demux_loss_db
    total_gain = num_edfas * spec.edfa_gain_db

    rx_power_dbm = spec.tx_power_per_ch_dbm - passive_loss + total_gain
    margin_db = rx_power_dbm - spec.rx_sensitivity_dbm
    total_spectrum_ghz = (spec.channels - 1) * spec.channel_spacing_ghz

    return {
        "spans": num_spans,
        "edfas": num_edfas,
        "fiber_loss_db": round(fiber_loss, 2),
        "total_passive_loss_db": round(passive_loss, 2),
        "total_edfa_gain_db": round(total_gain, 2),
        "rx_power_dbm": round(rx_power_dbm, 2),
        "link_margin_db": round(margin_db, 2),
        "dwdm_bandwidth_ghz": round(total_spectrum_ghz, 1),
        "feasible": margin_db > 3.0,
    }


def classify_fiber_ldr_adc(adc_value: int, break_threshold: int = 1200) -> str:
    """Classify optical fiber continuity from an ESP32 12-bit ADC LDR reading (0-4095)."""
    if not 0 <= adc_value <= 4095:
        raise ValueError("12-bit ESP32 ADC reading must be in [0, 4095].")
    return "FAULT_BREAK" if adc_value < break_threshold else "LINK_OK"


if __name__ == "__main__":
    summary = analyze_wdm_link(WdmLinkSpec())
    print("=== 400 km DWDM Optical Backbone Link Budget ===")
    for k, v in summary.items():
        print(f"{k:24s}: {v}")
