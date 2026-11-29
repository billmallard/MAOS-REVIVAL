"""Prescott Pusher: does the heavy end close the 1,000 lb useful-load target?
(AER-6906)

  python3 heavy_end.py > heavy_end_output.md

With PRs #20-#22 the re-derived Prescott (AM20T, 2,700 lb, 90 gal, balance
option B) carries 1,106 lb useful at the light end of MANUFACTURING's
structure estimate and 811 lb (route B, carbon wing and tail) or 781 lb
(route A, metal) at the heavy end. This script asks which way the heavy end
closes: a lighter configuration, a higher gross weight, or not at all.

Everything is run through balance.py, unchanged: the same datum (N747P's
49 lb of ballast at FS 100), the same stations, option B's radiator split and
routed coolant run, the constant-speed propeller, and the residual nose lead
re-solved for every case. Speeds and ranges come from perf.py through
balance.model_for(), on both drag bases (brochure k 1.35, measured k 1.55)
and both critical altitudes (8,000 / 16,000 ft), still air, no reserve, full
fuel from gross, at continuous power. Every number is ours (E) unless a grade
is given.

Inputs this script adds (all E unless graded):
  AM15T: 160 hp at 5,800 rpm, 215 lb, liquid-cooled, $17,700 (F, Aeromomentum,
    https://aeromomentum.com/am15t-160hp/, re-read 2026-11-29; Wayback
    https://web.archive.org/web/20261129140751/https://aeromomentum.com/am15t-160hp/).
    Installed as balance.py installs the AM20T: dry x 1.25. Continuous 75%
    (120 hp), critical altitudes 8,000 / 16,000 ft: our assumptions, as for
    the AM20T. The radiator, coolant run and constant-speed propeller are
    kept at the AM20T's booking in the headline rows (no credit for the
    smaller heat load or a lighter propeller). SMALL_RAD is MANUFACTURING's
    lighter booking (review of PR #24, AER-6914), run as a sensitivity in
    section 4: cooling scaled to 160/260 of the heat load (radiator core wet
    20 -> 13 lb, jacket coolant and header tank 8 -> 6 lb, routed run
    28.7 / 45.0 -> 21 / 33 lb at the same coolant velocity), and a 2-blade
    constant-speed composite with spinner at 40 / 45 lb in place of the
    3-blade set's 54.2 / 61.3 lb (MANUFACTURING's estimate, no vendor sheet:
    the soft figure).
    The rest of Aeromomentum's line (the site's engine menu, 2026-11-29):
    AM13, AM15 and AM20, whose pages mention no turbocharger (the AM20 page
    lists 140 hp at 5,800 rpm and 200 lb). So the AM15T is the only lighter
    turbocharged model.
  Fixed gear: the Prescott was sold as a fixed- or a retractable-gear kit
    (P, AOPA Pilot 1986, kit prices $29,500 fixed / $36,500
    retractable, as cited in the dossier's stage 4 section). The weight difference is not
    published. Retraction system removed: 25-50 lb (E: hydraulic pack and
    reservoir, three actuators, retract linkage, lines and doors, less the
    fixed gear's fairings), split 40% at the hydraulic pack (FS 100, in the
    nose, P SA86), 20% at the nose gear (FS 142.4) and 40% at the mains
    (FS 240). Drag: D/q 0.6 ft2, three faired wheels and legs, the value the
    Express and BD-4C models use (E, Gudmundsson ch. 15 faired-wheel range).
  Carbon monocoque in place of the 4130 cage: MANUFACTURING's stage 4 option,
    not in its total (docs/MANUFACTURING.md): -70 light / -30 heavy, centred
    at FS 210 (E, the cage's middle). Needs STRUCTURES, which is paused.
  Rear seats out (a two-seater): -15 lb at FS 220 (E, two seat frames and
    the rear interior). Shown only to size it.
  B plus a short stretch: option B with a forward-fuselage plug sized to take
    out B's residual lead, built exactly as balance.py's option C (plug at
    FS 190, 270 lb ahead of it, 0.8 lb per inch, the aft limit moving forward
    with the neutral-point loss, NP_PER_IN at 1.2), but on B's airplane.
  Gross weight above 2,700 lb: MANUFACTURING's structure growth for
    2,400 -> 2,700 lb (+30 light / +85 heavy) split, on MANUFACTURING's
    review (AER-6914), into the 90 gal tankage step (+10 / +20 lb), which
    does not grow because the fuel stays at 90 gal, and a rate for the rest
    (20 / 65 lb per 300 lb of gross) taken as linear beyond 2,700 lb. The
    wing and tail grow with gross to hold the stall speed (balance.model_for
    does this). With the area growing, wing weight goes roughly as
    S^0.76 W^0.49, about W^1.25 (Raymer), so linear is slightly light; over
    2,700-3,000 lb that is a few lb (MANUFACTURING's check).
"""
import copy
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import balance as b  # noqa: E402

perf = b.perf
TARGET = 1000.0
MFG0 = copy.deepcopy(b.MFG)
AM20T_ENGINE0 = b.AM20T_ENGINE
AM15T_ENGINE = 215.0 * 1.25
RETRACT = {"low": 25.0, "high": 50.0}
GEAR_DQ = 0.6
MONO = {"light": -70.0, "heavy": -30.0}
TANK_STEP = {"light": 10.0, "heavy": 20.0}
GROWTH_PER_LB = {e: (MFG0[e]["growth_2700"] - TANK_STEP[e]) / 300.0 for e in MFG0}
SMALL_RAD = {"core": 13.0, "eng": 6.0, "lines": {"light": 21.0, "heavy": 33.0}}
SMALL_PROP = {"light": 40.0, "heavy": 45.0}
B0 = {k: copy.deepcopy(getattr(b, k)) for k in
      ("AM20T_RAD_CORE", "AM20T_RAD_ENG", "NOSE_LINES", "PROP_CS")}


def reset():
    b.MFG.clear()
    b.MFG.update(copy.deepcopy(MFG0))
    b.AM20T_ENGINE = AM20T_ENGINE0
    for k, v in B0.items():
        setattr(b, k, copy.deepcopy(v))


def am15t(cooling=False, prop=False):
    b.AM20T_ENGINE = AM15T_ENGINE
    if cooling:
        b.AM20T_RAD_CORE = SMALL_RAD["core"]
        b.AM20T_RAD_ENG = SMALL_RAD["eng"]
        b.NOSE_LINES = dict(SMALL_RAD["lines"])
    if prop:
        b.PROP_CS = dict(SMALL_PROP)


def route_a():
    for end in b.MFG:
        b.MFG[end]["items"] = [i for i in b.MFG[end]["items"] if "carbon" not in i[0]]


def add_item(name, w, fs, ends=("light", "heavy")):
    for end in ends:
        ww = w[end] if isinstance(w, dict) else w
        b.MFG[end]["items"].append((name, ww, fs))


def gross_growth(gross):
    for end in b.MFG:
        b.MFG[end]["growth_2700"] = TANK_STEP[end] + GROWTH_PER_LB[end] * (gross - 2400.0)


def option_b(gross=2700.0, fuel=90.0):
    rows = b.solve_options(b.HEADLINE, gross=gross, fuel_gal=fuel)
    return {end: rows[("O2", end)] for end in ("light", "heavy")}


def b_with_stretch(end, gross=2700.0, fuel=90.0, np_f=1.2):
    """Option B's airplane with a plug ahead of the spar sized to remove its
    residual lead (balance.py option C's construction). Returns
    (stretch in, residual lead, empty, most-aft FS, most-forward FS, aft limit)."""
    ffs = b.FS["fuel90"] if fuel > 56.5 else b.FS["fuel"]
    base = b.rebuilt_empty(end, gross, "nose") + [(-15.0, b.FS["panel"]), (15.0, b.FS["nosebay"])]
    for dx in range(0, 61):
        st = base + [(-270.0, 150.0), (270.0, 150.0 - dx), (0.8 * dx, 190.0)]
        lim = b.CG_AFT - b.NP_PER_IN[np_f] * dx * b.MAC / 100.0
        lead = b.ballast_for(st, gross, fuel, ffs, limit=lim, shift=dx)
        if lead <= 0.0:
            break
    it = st + [(lead, b.FS["ballast"])]
    ew, ex, fwd, aft = b.envelope(it, gross, fuel, ffs, shift=dx)
    return dx, lead, ew, aft[0], fwd[0], lim


def perf_case(gross, empty, fuel_gal, k, crit, hp=260.0, extra_dq=0.0, stretch_in=0.0):
    m, wet = b.model_for(gross, k, stretch_in)
    if extra_dq:
        m["fixed_Dq"] = list(m.get("fixed_Dq", [])) + [["fixed gear, faired", extra_dq]]
    eng = {"hp": hp, "cont_hp": 0.75 * hp, "crit_alt_ft": crit, "bsfc": 0.45}
    P = perf.power_avail(eng, crit, 0.75)
    sp = perf.solve_speed(m, wet, eng, 0.92 * gross, crit, P)
    fuel_lb = fuel_gal * 6.0
    clb = 10 + 2 * 0.45 * (gross * crit / 0.75) / (550 * 3600)
    rng, _ = perf.cruise_range(m, wet, gross - clb, fuel_lb - clb, crit, sp["V_fts"], 0.45)
    pl45, _ = perf.payload_at(m, wet, gross - clb, empty, 1000.0, crit, sp["V_fts"], 0.45,
                              fuel_lb - clb, 1, 45.0)
    return {"ktas": sp["ktas"], "range": rng, "pl45": pl45}


def perf_band(gross, empty, fuel=90.0, hp=260.0, extra_dq=0.0, stretch_in=0.0):
    """KTAS and range spans over both drag bases and both critical altitudes."""
    ks, rs = [], []
    for k in (1.35, 1.55):
        for crit in (8000.0, 16000.0):
            r = perf_case(gross, empty, fuel, k, crit, hp, extra_dq, stretch_in)
            ks.append(r["ktas"])
            rs.append(r["range"])
    return min(ks), max(ks), min(rs), max(rs)


def stall_kcas(gross, area):
    """Flaps-down stall at gross, CLmax 1.6 (balance.rotation's take-off
    figure, E), sea-level density: a ratio check against the original, not a
    published stall speed."""
    return math.sqrt(2 * gross / (0.0023769 * area * 1.6)) / 1.68781


def fmt_span(a, c, d=0):
    return f"{a:,.{d}f}-{c:,.{d}f}"


def short(ul):
    return f"{ul - TARGET:+,.0f}"


def main():
    out = []
    p = out.append
    p("# Prescott Pusher: closing the heavy end (AER-6906)\n")
    p("Generated by `heavy_end.py` on top of `balance.py` (unchanged). Every number is ours (E) unless a grade is given; inputs and their sources are in the script header. "
      "Useful load is at gross; balance option B with its residual nose lead re-solved in every row; KTAS and range span both drag bases (k 1.35 / 1.55) and both critical altitudes (8,000 / 16,000 ft), still air, no reserve, full fuel from gross, continuous power. "
      "Target: 1,000 lb useful load (a target), 1,000 nm (a target), 160 KTAS (a floor).\n")

    # ------------------------------------------------------------ 1. levers
    p("## 1. Each lever alone, at 2,700 lb and 90 gal\n")
    p("| Lever | Route | Lead, light / heavy, lb | Empty, light / heavy, lb | Useful load, light / heavy, lb | Heavy end against 1,000 lb | KTAS | Range, nm | What it costs |")
    p("|---|---|---|---|---|---|---|---|---|")

    def row(label, route, cost, hp=260.0, dq=0.0, setup=None):
        reset()
        if route == "A":
            route_a()
        if setup:
            setup()
        r = option_b()
        lead = (r["light"][6], r["heavy"][6])
        emp = (r["light"][1], r["heavy"][1])
        ul = (2700.0 - emp[0], 2700.0 - emp[1])
        k0, k1, r0, r1 = perf_band(2700.0, emp[1], hp=hp, extra_dq=dq)
        p(f"| {label} | {route} | {lead[0]:.0f} / {lead[1]:.0f} | {emp[0]:,.0f} / {emp[1]:,.0f} | {ul[0]:,.0f} / {ul[1]:,.0f} | {short(ul[1])} | {fmt_span(k0, k1)} | {fmt_span(r0, r1)} | {cost} |")
        return ul

    base = {}
    for route in ("B", "A"):
        base[route] = row("As merged (AM20T, retractable, cage)", route, "-")
    am15 = {}
    for route in ("B", "A"):
        am15[route] = row("AM15T in place of the AM20T", route,
                          "speed: see the KTAS column against the 160 floor",
                          hp=160.0, setup=lambda: setattr(b, "AM20T_ENGINE", AM15T_ENGINE))
    for lo_hi in ("low", "high"):
        w = RETRACT[lo_hi]
        row(f"Fixed gear, retraction {w:.0f} lb out", "B", f"D/q +{GEAR_DQ} ft2",
            dq=GEAR_DQ, setup=lambda w=w: (add_item("retract pack", -0.4 * w, 100.0),
                                           add_item("retract nose", -0.2 * w, 142.4),
                                           add_item("retract mains", -0.4 * w, 240.0)))
    row("Carbon monocoque for the cage", "B", "needs STRUCTURES (paused); loses the cage's crash protection",
        setup=lambda: add_item("monocoque", MONO, 210.0))
    row("Rear seats out (two seats)", "B", "two seats",
        setup=lambda: add_item("rear seats", -15.0, 220.0))
    p("")

    # B with a short stretch
    p("### Option B plus a short stretch to take out B's lead\n")
    p("| Route | End | Stretch, in | Residual lead, lb | Empty, lb | Useful load, lb | Most-aft CG / aft limit, FS | Most-forward CG, FS (fwd limit 216.2) | KTAS | Range, nm |")
    p("|---|---|---|---|---|---|---|---|---|---|")
    stretch = {}
    for route in ("B", "A"):
        reset()
        if route == "A":
            route_a()
        for end in ("light", "heavy"):
            dx, lead, ew, aft, fwd, lim = b_with_stretch(end)
            k0, k1, r0, r1 = perf_band(2700.0, ew, stretch_in=dx)
            stretch[(route, end)] = (dx, ew)
            flag = " **ahead of the limit**" if fwd < b.CG_FWD - 0.05 else ""
            p(f"| {route} | {end} | {dx} | {lead:.0f} | {ew:,.0f} | {2700 - ew:,.0f} | {aft:.1f} / {lim:.1f} | {fwd:.1f}{flag} | {fmt_span(k0, k1)} | {fmt_span(r0, r1)} |")
    p("")

    # ------------------------------------------------- 2. lighter configuration
    p("## 2. The lightest configuration on the AM20T, at 2,700 lb\n")
    p("Everything above that does not need STRUCTURES or cost the four seats, together: fixed gear (retraction 50 lb out, the kind end), option B plus the stretch, rear seats kept. Then the monocoque on top, which does need STRUCTURES.\n")
    p("| Package | Route | Stretch, in | Lead, lb | Empty, heavy end, lb | Useful load, light / heavy, lb | Heavy end against 1,000 lb | Most-forward CG, heavy end, FS (fwd limit 216.2) | KTAS | Range, nm |")
    p("|---|---|---|---|---|---|---|---|---|---|")
    pkg = {}
    for mono in (False, True):
        for route in ("B", "A"):
            res = {}
            for end in ("light", "heavy"):
                reset()
                if route == "A":
                    route_a()
                w = RETRACT["high"]
                add_item("retract pack", -0.4 * w, 100.0)
                add_item("retract nose", -0.2 * w, 142.4)
                add_item("retract mains", -0.4 * w, 240.0)
                if mono:
                    add_item("monocoque", MONO, 210.0)
                res[end] = b_with_stretch(end)
            dx, lead, ew, aft, fwd, lim = res["heavy"]
            fflag = " **ahead of the limit**" if fwd < b.CG_FWD - 0.05 else ""
            k0, k1, r0, r1 = perf_band(2700.0, ew, extra_dq=GEAR_DQ, stretch_in=dx)
            label = "fixed gear + B + stretch" + (" + monocoque" if mono else "")
            pkg[(mono, route)] = 2700.0 - ew
            p(f"| {label} | {route} | {dx} | {lead:.0f} | {ew:,.0f} | {2700 - res['light'][2]:,.0f} / {2700 - ew:,.0f} | {short(2700 - ew)} | {fwd:.1f}{fflag} | {fmt_span(k0, k1)} | {fmt_span(r0, r1)} |")
    p("")

    # ------------------------------------------------------- 3. gross weight
    p("## 3. The gross weight that closes the heavy end\n")
    p("Option B as merged (AM20T, retractable gear, cage), 90 gal. Structure grows linearly in gross past 2,700 lb at MANUFACTURING's 2,400-2,700 rate less the 90 gal tankage step; the wing and tail grow with gross to hold the stall speed.\n")
    p("| Gross, lb | Route | Over the 2,400 lb tested gross | Wing area, ft2 | Empty, heavy end, lb | Lead, lb | Useful load, light / heavy, lb | Heavy end against 1,000 lb | KTAS | Range, nm | Flaps-down stall, KCAS (CLmax 1.6) |")
    p("|---|---|---|---|---|---|---|---|---|---|---|")
    close = {}
    for route in ("B", "A"):
        for g in (2700.0, 2800.0, 2900.0, 3000.0, 3100.0):
            reset()
            if route == "A":
                route_a()
            gross_growth(g)
            r = option_b(gross=g)
            ul_l, ul_h = g - r["light"][1], g - r["heavy"][1]
            k0, k1, r0, r1 = perf_band(g, r["heavy"][1])
            area = 113.0 * (g / 2400.0)
            p(f"| {g:,.0f} | {route} | {100 * (g / 2400 - 1):.0f}% | {area:.0f} | {r['heavy'][1]:,.0f} | {r['heavy'][6]:.0f} | {ul_l:,.0f} / {ul_h:,.0f} | {short(ul_h)} | {fmt_span(k0, k1)} | {fmt_span(r0, r1)} | {stall_kcas(g, area):.0f} |")
        # solve the closing gross
        lo, hi = 2700.0, 3600.0
        for _ in range(30):
            g = 0.5 * (lo + hi)
            reset()
            if route == "A":
                route_a()
            gross_growth(g)
            r = option_b(gross=g)
            if g - r["heavy"][1] < TARGET:
                lo = g
            else:
                hi = g
        close[route] = hi
    p("")
    for route in ("B", "A"):
        g = close[route]
        p(f"- Route {route}: the heavy end reaches 1,000 lb useful at about **{g:,.0f} lb gross**, {100 * (g / 2400 - 1):.0f}% over the 2,400 lb the cage and spar were tested at, and {100 * (g / 2700 - 1):.0f}% over the 2,700 lb re-derivation.")
    # with the lightest no-STRUCTURES package
    p("")
    for route in ("B", "A"):
        lo, hi = 2700.0, 3600.0
        for _ in range(30):
            g = 0.5 * (lo + hi)
            reset()
            if route == "A":
                route_a()
            gross_growth(g)
            w = RETRACT["high"]
            add_item("retract pack", -0.4 * w, 100.0, ("heavy",))
            add_item("retract nose", -0.2 * w, 142.4, ("heavy",))
            add_item("retract mains", -0.4 * w, 240.0, ("heavy",))
            dx, lead, ew, *_ = b_with_stretch("heavy", gross=g)
            if g - ew < TARGET:
                lo = g
            else:
                hi = g
        p(f"- Route {route} with the section 2 package (fixed gear, B plus stretch): about **{hi:,.0f} lb gross**.")
    p("")
    p("Stall-speed reference: the original at 2,400 lb on 113 ft2 is "
      f"{stall_kcas(2400.0, 113.0):.0f} KCAS on the same CLmax 1.6; holding it is what grows the wing with gross.\n")

    # --------------------------------------------------- 4. AM15T speed check
    p("## 4. The AM15T: useful load against the speed floor\n")
    p("Heavy end, 2,700 lb, 90 gal, option B with the residual lead re-solved. 'As in the PR' keeps the AM20T's cooling and 3-blade propeller; the two lighter bookings are MANUFACTURING's (AER-6914, script header). KTAS by drag basis at the 8,000 / 16,000 ft critical altitudes.\n")
    p("| Booking | Route | Lead, lb | Useful load, lb | B plus short stretch: stretch, in / useful load, lb / most-forward CG, FS (fwd limit 216.2) | KTAS, brochure basis, 8k / 16k | KTAS, measured basis, 8k / 16k | Range, nm |")
    p("|---|---|---|---|---|---|---|---|")
    for label, cool, prop in (("As in the PR", False, False), ("Cooling scaled", True, False),
                              ("Cooling scaled and 2-blade CS", True, True)):
        for route in ("B", "A"):
            if route == "A" and label == "Cooling scaled":
                continue
            reset()
            if route == "A":
                route_a()
            am15t(cool, prop)
            r = option_b()["heavy"]
            ew = r[1]
            dx, lead2, ew2, aft, fwd, lim = b_with_stretch("heavy")
            fflag = " **ahead**" if fwd < b.CG_FWD - 0.05 else ""
            cells, rngs = [], []
            for k in (1.35, 1.55):
                ks = []
                for crit in (8000.0, 16000.0):
                    c = perf_case(2700.0, ew, 90.0, k, crit, hp=160.0)
                    ks.append(c["ktas"])
                    rngs.append(c["range"])
                cells.append(f"{ks[0]:.0f} / {ks[1]:.0f}")
            p(f"| {label} | {route} | {r[6]:.0f} | {2700 - ew:,.0f} | {dx} / {2700 - ew2:,.0f} / {fwd:.1f}{fflag} | {cells[0]} | {cells[1]} | {min(rngs):,.0f}-{max(rngs):,.0f} |")
    p("")
    reset()
    print("\n".join(out))


if __name__ == "__main__":
    main()
