#!/usr/bin/env python3
"""
IPC-2221 PCB Trace Width / Ampacity & IPC-2141A Microstrip Impedance Calculator.
Published by WholePCB Engineering (https://wholepcb.com/calculator/) under CC BY 4.0.
Zero external dependencies (Python 3.8+ standard library only).
"""

from __future__ import annotations

import argparse
import json
import math
from dataclasses import asdict, dataclass

# Copper constants
MIL_PER_OZ_COPPER = 1.378  # 1 oz/ft^2 ≈ 35 µm ≈ 1.378 mil
MM_PER_MIL = 0.0254
COPPER_RESISTIVITY_20C = 1.68e-8  # Ohm·m
COPPER_TEMP_COEFF = 0.00393  # /°C


@dataclass(frozen=True)
class TraceResult:
    current_a: float
    temp_rise_c: float
    copper_oz: float
    layer: str
    cross_section_mil2: float
    width_mil: float
    width_mm: float
    resistance_mohm_per_100mm: float
    voltage_drop_mv_per_100mm: float
    recommended_min_clearance_mil: float


@dataclass(frozen=True)
class MicrostripResult:
    width_mil: float
    height_mil: float
    copper_oz: float
    er: float
    z0_ohm: float


def recommended_etch_clearance_mil(copper_oz: float) -> float:
    """Typical production minimum trace-to-trace clearance by finished copper weight."""
    if copper_oz <= 1.0:
        return 4.0
    if copper_oz <= 2.0:
        return 6.0
    if copper_oz <= 3.0:
        return 8.0
    if copper_oz <= 4.0:
        return 10.0
    return 14.0


def calc_ipc2221_trace_width(
    current_a: float,
    temp_rise_c: float = 10.0,
    copper_oz: float = 1.0,
    layer: str = "external",
    ambient_c: float = 25.0,
) -> TraceResult:
    """
    Calculate minimum PCB trace width per IPC-2221 empirical formula:
        I = k * (dT ^ 0.44) * (A ^ 0.725)
    where k = 0.048 (external layers), k = 0.024 (internal layers), A is area in mil^2.
    """
    if current_a <= 0 or temp_rise_c <= 0 or copper_oz <= 0:
        raise ValueError("current_a, temp_rise_c, and copper_oz must be positive.")
    layer_clean = layer.strip().lower()
    if layer_clean not in ("external", "internal"):
        raise ValueError("layer must be 'external' or 'internal'.")

    k = 0.048 if layer_clean == "external" else 0.024
    area_mil2 = (current_a / (k * (temp_rise_c ** 0.44))) ** (1.0 / 0.725)
    thickness_mil = copper_oz * MIL_PER_OZ_COPPER
    width_mil = area_mil2 / thickness_mil
    width_mm = width_mil * MM_PER_MIL

    # Resistance per 100 mm at operating temperature (ambient + temp_rise)
    area_m2 = area_mil2 * (MM_PER_MIL * 1e-3) ** 2
    operating_c = ambient_c + temp_rise_c
    rho = COPPER_RESISTIVITY_20C * (1.0 + COPPER_TEMP_COEFF * (operating_c - 20.0))
    r_100mm_ohm = rho * 0.100 / area_m2
    r_mohm = r_100mm_ohm * 1000.0
    v_drop_mv = r_mohm * current_a

    return TraceResult(
        current_a=round(current_a, 3),
        temp_rise_c=round(temp_rise_c, 2),
        copper_oz=round(copper_oz, 2),
        layer=layer_clean,
        cross_section_mil2=round(area_mil2, 2),
        width_mil=round(width_mil, 2),
        width_mm=round(width_mm, 3),
        resistance_mohm_per_100mm=round(r_mohm, 2),
        voltage_drop_mv_per_100mm=round(v_drop_mv, 2),
        recommended_min_clearance_mil=recommended_etch_clearance_mil(copper_oz),
    )


def calc_microstrip_impedance(
    width_mil: float,
    height_mil: float,
    copper_oz: float = 1.0,
    er: float = 4.1,
) -> MicrostripResult:
    """
    Estimate single-ended surface microstrip characteristic impedance (IPC-2141A):
        Z0 = (87 / sqrt(Er + 1.41)) * ln(5.98 * H / (0.8 * W + T))
    Valid for typical FR-4 / Rogers ratios where 0.1 < W/H < 2.0.
    """
    if width_mil <= 0 or height_mil <= 0 or copper_oz <= 0 or er <= 1.0:
        raise ValueError("All geometric inputs must be positive and Er > 1.0.")
    thickness_mil = copper_oz * MIL_PER_OZ_COPPER
    denom = 0.8 * width_mil + thickness_mil
    ratio = (5.98 * height_mil) / denom
    if ratio <= 1.0:
        raise ValueError("Trace width is too wide relative to dielectric height for IPC-2141A microstrip formula.")
    z0 = (87.0 / math.sqrt(er + 1.41)) * math.log(ratio)
    return MicrostripResult(
        width_mil=round(width_mil, 3),
        height_mil=round(height_mil, 3),
        copper_oz=round(copper_oz, 2),
        er=round(er, 3),
        z0_ohm=round(z0, 2),
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="IPC-2221 PCB Trace Width & IPC-2141A Microstrip Impedance Calculator (WholePCB Engineering)"
    )
    parser.add_argument("--microstrip", action="store_true", help="Compute surface microstrip impedance Z0")
    parser.add_argument("--current", type=float, default=3.0, help="Trace current in Amps (default: 3.0)")
    parser.add_argument("--temp-rise", type=float, default=10.0, help="Allowed temperature rise in °C (default: 10.0)")
    parser.add_argument("--copper-oz", type=float, default=1.0, help="Finished copper weight in oz/ft^2 (default: 1.0)")
    parser.add_argument("--layer", choices=["external", "internal"], default="external", help="PCB layer type")
    parser.add_argument("--width-mil", type=float, default=7.2, help="Trace width in mil (microstrip mode)")
    parser.add_argument("--height-mil", type=float, default=4.0, help="Dielectric height H in mil (microstrip mode)")
    parser.add_argument("--er", type=float, default=4.1, help="Substrate dielectric constant Er (default: 4.1)")
    args = parser.parse_args()

    if args.microstrip:
        res = calc_microstrip_impedance(args.width_mil, args.height_mil, args.copper_oz, args.er)
    else:
        res = calc_ipc2221_trace_width(args.current, args.temp_rise, args.copper_oz, args.layer)

    print(json.dumps(asdict(res), indent=2))


if __name__ == "__main__":
    main()
