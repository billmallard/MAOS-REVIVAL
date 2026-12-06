#!/usr/bin/env python3
"""Aries wing-tank section: volume per foot and centroid against the TCDS arm.

AER-7441, MANUFACTURING, 2026-12-06. Every number is our estimate (E).

TCDS A11SW Rev 2 (FAA DRS, read 2026-12-06): "Datum 100 inches forward of wing
leading edge"; "Fuel capacity 80 gal. (2 wing tanks at +117)"; usable 76 gal.
So the tank centroid sits 17 in aft of the leading edge, 26% of the 65 in chord.

The section is a stand-in: the NACA 64-010 thickness form (Abbott and von
Doenhoff, Theory of Wing Sections, appendix I) scaled to 12% t/c, for the
Aries's "NACA 600412 modified" (study README). Camber is ignored; it moves area
and centroid very little. "Depth loss" is the depth lost to skins, stringers
and rib flanges, 0 to 1 in. "Usable" is 90% of the enclosed volume, as in the
build plan's section 4.

    python3 aries_tank_section.py
"""
import numpy as np

CHORD_IN = 65.0
X_LE = 100.0          # TCDS datum is 100 in forward of the leading edge
TANK_ARM = 117.0      # TCDS
TC = 0.12
USABLE = 0.90
IN3_PER_GAL = 231.0

# NACA 64-010 half-thickness, percent chord
X = np.array([0, .5, .75, 1.25, 2.5, 5, 7.5, 10, 15, 20, 25, 30, 35, 40, 45,
              50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100]) / 100
Y = np.array([0, .804, .969, 1.225, 1.688, 2.327, 2.805, 3.199, 3.813, 4.272,
              4.606, 4.837, 4.968, 5.002, 4.938, 4.775, 4.528, 4.214, 3.842,
              3.428, 2.981, 2.511, 2.031, 1.542, 1.039, 0]) / 100

XF = np.linspace(0, 1, 4001)
DEPTH = 2 * np.interp(XF, X, Y) * (TC / 0.10) * CHORD_IN   # section depth, in


def bay(front, rear, loss):
    """Area (in2), centroid station (in) and usable gal per ft of span."""
    m = (XF >= front) & (XF <= rear)
    t = np.clip(DEPTH[m] - loss, 0, None)
    x = XF[m] * CHORD_IN
    area = np.trapezoid(t, x)
    xc = np.trapezoid(t * x, x) / area
    return area, X_LE + xc, area * 12 / IN3_PER_GAL * USABLE


def main():
    print("Spar box assumed in the build plan (15-20% to 55-60% chord)")
    for front, rear in [(.15, .60), (.20, .55), (.15, .55), (.20, .60)]:
        for loss in (0.0, 1.0):
            a, xc, g = bay(front, rear, loss)
            print(f"  {front:.0%}-{rear:.0%}, depth loss {loss:.0f} in: "
                  f"centroid +{xc:.1f} ({(xc - X_LE) / CHORD_IN:.0%} chord), {g:.1f} gal/ft")
    print(f"\nBays whose centroid falls at the TCDS arm (+{TANK_ARM:.0f}), depth loss 1 in")
    for front in (0.0, .02, .05, .08, .10):
        rears = np.arange(.30, .62, .005)
        best = min(rears, key=lambda r: abs(bay(front, r, 1.0)[1] - TANK_ARM))
        a, xc, g = bay(front, best, 1.0)
        print(f"  {front:.0%}-{best:.1%}: centroid +{xc:.1f}, {g:.1f} gal/ft")


if __name__ == "__main__":
    main()
