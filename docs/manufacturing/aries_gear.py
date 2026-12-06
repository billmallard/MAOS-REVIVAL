#!/usr/bin/env python3
"""Aries retract gear priced as re-derived structure (AER-7442, 2026-12-06).

Three blocks:
  ENGINEERING  one-time hours to re-derive the gear, by task, at a loaded rate
  ONE_TIME     the rest of the one-time bill: test rigs, test shipsets, job-shop NRE
  PER_KIT      the per-kit job-shop and bought-part cost, at a 10-kit batch

Every number is our estimate (E) unless a source is named in the comment beside
it. Public pages were read on 2026-12-06; nobody was contacted. No instant
quote was run: the gear has no CAD to upload, and Xometry's "Get an Instant
Quote" button leads to a login page. Machining is therefore costed as hours x a
published 2026 rate band, cross-checked against dated used-part listings.

The gear's mass is already in the factory empty weight (the Aries was built as
a retract); nothing here re-books it.

Usage:
    python3 aries_gear.py          # print the tables used in the build plan
    python3 aries_gear.py --json   # also writes aries_gear.json
"""
import json
import sys

# ---------------------------------------------------------------------------
# Engineering rate, $/h, loaded (E). Two bases agree:
#  - BLS OOH: aerospace engineers' median wage $134,960, "$64.89 per hour",
#    May 2025 (read 2026-12-06), x 1.85-2.5 for overhead, benefits and profit (E).
#  - Gudmundsson, General Aviation Aircraft Design: $92/h in 2012 dollars (as
#    used by computationaldesignlab.github.io's cost notes, read 2026-12-06),
#    x about 1.4 CPI to 2026 = about $129/h (E).
# ---------------------------------------------------------------------------
ENG_RATE = (120, 165)

# Engineer hours by task (E, bottom-up). The low end assumes the gear geometry
# comes from the original drawings or a measured airframe, so kinematics are
# copied and re-substantiated; the high end assumes they are re-derived from
# photographs and published dimensions. Shock struts are designed, not adapted.
ENGINEERING = [
    ("Requirements and ground loads: load cases, gear geometry against the airframe "
     "(track, tip-back, turnover), retracted envelope in the fuselage under the rear seat, and the nose bay", (80, 200)),
    ("Retraction kinematics: main and nose linkages, over-centre locks, clearances, mechanism CAD", (120, 300)),
    ("Legs: two main and one nose shock strut (oleo or trailing link), sized and detailed", (150, 400)),
    ("Trunnions, attach fittings and their stress (with STRUCTURES for the airframe side)", (120, 300)),
    ("Actuation: bought hydraulic power pack, cylinders, plumbing, electrical", (80, 200)),
    ("Up- and down-locks, position indication, squat switch, gear warning", (80, 200)),
    ("Emergency extension: free-fall with assist, or hand pump", (60, 150)),
    ("Gear doors and their linkages", (60, 160)),
    ("Drawings: about 25-35 unique parts at 4-8 h each, materials, heat-treat and NDT callouts", (120, 280)),
    ("Kit manual section: installation, rigging, adjustment, ground-test procedure", (80, 200)),
    ("Test programme: rig design, test plan, running the cycle and drop tests, report", (150, 400)),
]
REWORK = (0.15, 0.30)   # redesign after the first rig results, as a share of the above (E)

# ---------------------------------------------------------------------------
# The rest of the one-time bill (E).
# Drop height, as a ruler: 14 CFR 23.725(a) (1-1-10 edition, read 2026-12-06),
# h = 3.6 (W/S)^0.5 in, not less than 9.2 and not more than 18.7 in. Whether any
# of Part 23 applies to an amateur-built Aries is not our ruling.
# ---------------------------------------------------------------------------
MTOW, WING_AREA = 3150, 170.0          # lb, ft2 (dossier: TCDS A11SW; AOPA Pilot Mar 1977)
DROP_H = min(18.7, max(9.2, 3.6 * (MTOW / WING_AREA) ** 0.5))

ONE_TIME = [
    ("Cycle-test rig: frame at the real attach geometry, power, airload springs or "
     "cylinders, cycle counter and lock-state logging", (8_000, 25_000)),
    (f"Drop-test rig: guided carriage, drop weight to the main-gear static load, "
     f"{DROP_H:.1f} in drop height, load cell and accelerometer logging", (12_000, 35_000)),
    ("Job-shop NRE: CAM programs, fixtures and weld jigs for 25-35 unique parts at $200-800 each", (5_000, 28_000)),
]
TEST_SHIPSETS = (1, 2)   # gear sets consumed by testing: one, or two if the first fails (E)

# ---------------------------------------------------------------------------
# Per-kit cost, batch of 10, NRE paid once above. (name, qty (lo, hi), unit $ (lo, hi), basis)
# Machine rates: jiga.io, "Custom CNC machining costs 2026" (2026-06-05, read
# 2026-12-06): 3-axis $35-80/h, 4-axis $60-125/h, 5-axis $100-200+/h, lathe $35-85/h.
# Welding: about $90/h shop rate (EAA builder article, read 2026-11-22, AER-6945).
# ---------------------------------------------------------------------------
PER_KIT = [
    ("Main trunnions, 4130 or 7075 billet, 4-axis", (2, 2), (450, 1_600),
     "4-8 h at $60-125/h, billet $80-250, heat-treat and NDT share $100-300"),
    ("Nose trunnion and steering fitting", (1, 1), (350, 1_200), "as above, smaller"),
    ("Other machined fittings: axles, pivots, bushings, lock hooks, bellcranks, actuator ends",
     (5, 9), (120, 500), "1-3 h at $35-85/h, material, anodize or plate"),
    ("Main shock struts, made to drawing", (2, 2), (1_500, 4_000),
     "10-25 h machining, seals, chrome or heat-treat; used Piper Arrow mains list at $2,000 each "
     "and Malibu mains at $3,500 each (Barnstormers, posted 2026-11-25)"),
    ("Nose shock strut, made to drawing", (1, 1), (1_200, 3_500),
     "used PA-28R nose strut $1,595 (posted 2026-11-09), PA-32R $1,995 (posted 2026-11-18)"),
    ("Welded links: drag and side braces, torque links, retract links, 4130, normalised",
     (6, 10), (150, 450), "2-4 h TIG at about $90/h plus tube"),
    ("Hydraulic power pack, bought new", (1, 1), (3_685, 3_800),
     "Prestolite HYC5005 $3,685 (Piper; backordered), HYC5006/HYC5001 $3,795/$3,800 "
     "(Cessna 210; out of stock), Aircraft Spruce, read 2026-12-06"),
    ("Actuating cylinders, made to drawing or industrial", (3, 3), (400, 1_500),
     "E; an exchange Piper PA-34 gear cylinder lists at CAD 5,383 (Aircraft Spruce Canada, "
     "read 2026-12-06), so certified-fleet cylinders are not the low end"),
    ("Locks, position switches, squat switch, warning", (1, 1), (400, 1_500), "E; not price-checked"),
    ("Emergency extension: free-fall valve and assist springs, or hand pump", (1, 1), (300, 1_200),
     "E; not price-checked"),
]

# ---------------------------------------------------------------------------
# The donor route, for comparison (E): adapt used certified-fleet retract parts,
# whose design someone else has already paid for. Engineering drops the strut and
# actuator design but keeps loads, kinematics, attachments, locks, emergency
# extension and test. A donor's rated gross has to cover 3,150 lb. Supply is used
# parts, so it suits a one-off or a few kits, not a 50-kit run.
# ---------------------------------------------------------------------------
DONOR_ENG_HOURS = (500, 1_400)
DONOR_PER_SET = [
    ("Two used main gears", (2 * 2_000, 2 * 3_500), "Arrow $2,000 each, Malibu $3,500 each (Barnstormers, 2026-11-25)"),
    ("Used nose strut", (1_595, 1_995), "PA-28R $1,595, PA-32R $1,995 (Barnstormers, 2026-11)"),
    ("Inspection, NDT and overhaul of used parts", (1_000, 3_000), "E"),
    ("Power pack, new", (3_685, 3_800), "Aircraft Spruce, 2026-12-06"),
]


# ---------------------------------------------------------------------------
# Cross-check, an upper bracket only: Gudmundsson's GA engineering-hours CER,
# H = 0.0396 W^0.791 V_H^1.526 N^0.183 F_cert F_cf F_comp F_press (W = airframe
# structural weight, lb; V_H = max level speed, KTAS; N = units in 5 years; as
# quoted by computationaldesignlab.github.io, read 2026-12-06). It is fitted to
# clean-sheet certificated programmes, so it bounds a re-derivation from above.
# Inputs (E): airframe structure 1,000-1,200 lb (1,850 lb empty less engine
# installation, avionics and furnishings); V_H 200 KTAS; N 10; factors 1.0.
# Gear share: Torenbeek retract tricycle about 230 lb at 3,100 lb gross
# (MANUFACTURING, AER-6920), spread as a weight share of the airframe.
# ---------------------------------------------------------------------------
CER_W, CER_VH, CER_N, GEAR_LB = (1_000, 1_200), 200, 10, 230


def cer_gear_hours():
    full = [0.0396 * w ** 0.791 * CER_VH ** 1.526 * CER_N ** 0.183 for w in CER_W]
    return full, [f * GEAR_LB / w for f, w in zip(full, CER_W)]


def lo_hi(rows, f):
    return sum(f(r)[0] for r in rows), sum(f(r)[1] for r in rows)


def summary():
    h = lo_hi(ENGINEERING, lambda r: r[1])
    hours = (round(h[0] * (1 + REWORK[0]), -1), round(h[1] * (1 + REWORK[1]), -1))
    eng = (hours[0] * ENG_RATE[0], hours[1] * ENG_RATE[1])
    per_kit = lo_hi(PER_KIT, lambda r: (r[1][0] * r[2][0], r[1][1] * r[2][1]))
    rigs = lo_hi(ONE_TIME, lambda r: r[1])
    tests = (TEST_SHIPSETS[0] * per_kit[0], TEST_SHIPSETS[1] * per_kit[1])
    one_time = (eng[0] + rigs[0] + tests[0], eng[1] + rigs[1] + tests[1])
    donor_set = lo_hi(DONOR_PER_SET, lambda r: r[1])
    donor_eng = (DONOR_ENG_HOURS[0] * ENG_RATE[0], DONOR_ENG_HOURS[1] * ENG_RATE[1])
    full, share = cer_gear_hours()
    return {
        "cer_airframe_hours": [round(x, -2) for x in full], "cer_gear_share_hours": [round(x, -2) for x in share],
        "eng_hours_before_rework": h, "eng_hours": hours, "eng_rate": ENG_RATE, "eng_cost": eng,
        "rigs_and_nre": rigs, "test_shipsets": tests, "one_time": one_time,
        "per_kit": per_kit, "drop_height_in": round(DROP_H, 1),
        "donor": {"eng_hours": DONOR_ENG_HOURS, "eng_cost": donor_eng, "per_set": donor_set},
    }


def k(v):
    return f"${v[0] / 1000:,.0f}-{v[1] / 1000:,.0f}k"


def main():
    s = summary()
    print("### One-time engineering, hours (E)\n\n| Task | Hours |\n|---|---|")
    for n, (lo, hi) in ENGINEERING:
        print(f"| {n} | {lo}-{hi} |")
    eh = s["eng_hours_before_rework"]
    print(f"| Subtotal | {eh[0]:,}-{eh[1]:,} |")
    print(f"| Rework after the first rig results, +{REWORK[0]:.0%}-{REWORK[1]:.0%} | |")
    print(f"| **Total** | **{s['eng_hours'][0]:,.0f}-{s['eng_hours'][1]:,.0f}** |")
    print(f"\nAt ${ENG_RATE[0]}-{ENG_RATE[1]}/h: {k(s['eng_cost'])}.\n")
    c, g = s["cer_airframe_hours"], s["cer_gear_share_hours"]
    print(f"Cross-check (upper bracket): Gudmundsson CER, whole airframe {c[0]:,.0f}-{c[1]:,.0f} h; "
          f"gear's weight share {min(g):,.0f}-{max(g):,.0f} h.\n")
    print("### One-time, the rest (E)\n\n| Line | Cost |\n|---|---|")
    for n, v in ONE_TIME:
        print(f"| {n} | {k(v)} |")
    print(f"| Test shipsets consumed, {TEST_SHIPSETS[0]}-{TEST_SHIPSETS[1]} at the per-kit cost | {k(s['test_shipsets'])} |")
    print(f"\n**Gear one-time total: {k(s['one_time'])}** (engineering plus the lines above).\n")
    print("### Per kit, batch of 10 (E unless a source is named)\n\n| Part | Qty | Each | Basis |\n|---|---|---|---|")
    for n, q, u, b in PER_KIT:
        qs = f"{q[0]}" if q[0] == q[1] else f"{q[0]}-{q[1]}"
        print(f"| {n} | {qs} | ${u[0]:,}-{u[1]:,} | {b} |")
    print(f"| **Total per kit** | | **{k(s['per_kit'])}** | |")
    d = s["donor"]
    print(f"\n### Donor route (E)\n\nEngineering {d['eng_hours'][0]:,}-{d['eng_hours'][1]:,} h, {k(d['eng_cost'])}; "
          f"parts per set {k(d['per_set'])}.")
    if "--json" in sys.argv:
        with open("aries_gear.json", "w") as f:
            json.dump(s, f, indent=1)
    return s


if __name__ == "__main__":
    main()
