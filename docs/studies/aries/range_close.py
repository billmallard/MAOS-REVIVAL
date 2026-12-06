"""AER-7433: does the Aries close 1,000 nm at or above the speed floor?

The AER-3867 deep check (aries_check.py) left the Aries on the AM20T at
905 / 930 nm on 76 gal at continuous power, no reserve, and sized the fuel
that closes it on the stage 3 cooling and propeller assumptions. Two bands
landed after it and were never applied to the added-fuel case: the cooling
band for the liquid-cooled AM20T (AER-6292, shortlist/check/cooling_band.py)
and the propeller-efficiency band (AER-5717, shortlist/check/eta_band.py).
This script crosses the three levers on the AER-3867 model:

  fuel     76 gal (TCDS) up to whatever closes; tank mass 0.5-1.0 lb per added
           gal integral (Raymer 15.53 / MANUFACTURING AER-3868), or +30-45 lb
           for welded tanks (MANUFACTURING AER-6945); CG from TCDS stations;
  cooling  stage 3 Raymer (air-cooled formula), liquid low (good duct),
           liquid high (poor duct), and no cooling drag at all (the physics
           bound of the lever);
  eta      stage 3 formula (Froude ideal x 0.85), 0.75 and 0.85 held fixed,
           drag held (reading (a) of AER-5717: the propeller is new, the
           airframe drag was measured on the old one).

and reports, per corner and both assumed engine cases: continuous-power
speed, range on 76 and 90 gal (no reserve and 45 min), the fuel that makes
1,000 nm at continuous power, and the fastest speed that makes 1,000 nm on
90 gal. Every number is ours (E); the AM20T ratings are assumed, as in the
stage 3 check.

Run from the repo root:  python3 docs/studies/aries/range_close.py
Writes docs/studies/aries/range_close.json and range_close.md.
"""
import copy
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import aries_check as A  # noqa: E402  (patches perf: fractional last step)
import perf  # noqa: E402
from cooling_band import COMMON  # noqa: E402

MTOW, EMPTY, STD_GAL, PLAN_GAL, CLOSE_GAL = 3150.0, 1850.0, 76.0, 90.0, 95.0
TARGET = 1000.0
FLOOR = 160.0           # KTAS, the brief's floor ("above 160")
K = json.load(open(os.path.join(HERE, "results.json")))["calibration"]["k"]   # 1.29, AER-3867

COOLING = (("Raymer (stage 3)", None),
           ("liquid, good duct", dict(COMMON, coolant_frac=0.7, zeta=0.35)),
           ("liquid, poor duct", dict(COMMON, coolant_frac=1.0, zeta=0.90)))
ETAS = (("formula", None), ("0.75", 0.75), ("0.85", 0.85))
CASES = ("AM-low", "AM-high")

# TCDS A11SW Rev 2 (T): datum 100 in forward of the wing leading edge; fuel
# 2 wing tanks at +117; seats +112 / +147; baggage +174; CG at 3,150 lb
# +118.5 to +121.8; gear retraction moment +1,417 in-lb.
ARM = {"fuel": 117.0, "front": 112.0, "rear": 147.0, "bag": 174.0}
CG_FWD, CG_AFT = 118.5, 121.8
CHORD_IN = 65.0


def model(cool, eta):
    m, wet = A.load()
    m = copy.deepcopy(m)
    m["drag_factor"] = K
    if cool == "zero":
        m["cooling_factor"] = 0.0
    elif cool is not None:
        m["cooling_liquid"] = cool
    if eta is not None:
        m["prop"]["eta_fixed"] = eta
    return m, wet


def cont_speed(m, wet, eng, h):
    P = perf.power_avail(eng, h, eng["cont_hp"] / eng["hp"])
    return A.setting_speed(m, wet, eng, h, P, MTOW), P


def fastest(m, wet, eng, h, gal, resv, vcap_kt):
    for kt in range(int(vcap_kt), 120, -1):
        if A.fly(m, wet, eng, h, kt * A.FT_PER_KT, MTOW, gal * A.DENS, resv) >= TARGET:
            return kt
    return None


def corner(cool, eta, case, bsfc=0.45, with_fast=True):
    m, wet = model(cool, eta)
    eng = A.engine(case, bsfc=bsfc)
    h = A.CRUISE_ALT[case]
    V, P = cont_speed(m, wet, eng, h)
    kt = V / A.FT_PER_KT
    r = {"ktas": kt, "hp": P}
    for gal in (STD_GAL, PLAN_GAL, CLOSE_GAL):
        for resv in (0.0, 45.0):
            r[f"nm_{gal:.0f}_{resv:.0f}"] = A.fly(m, wet, eng, h, V, MTOW, gal * A.DENS, resv)
    r["gal_0"] = A.gal_for(m, wet, eng, h, V, MTOW, 0.0)
    r["gal_45"] = A.gal_for(m, wet, eng, h, V, MTOW, 45.0)
    if with_fast:
        r["fast90_0"] = fastest(m, wet, eng, h, PLAN_GAL, 0.0, kt)
        r["fast90_45"] = fastest(m, wet, eng, h, PLAN_GAL, 45.0, kt)
        r["fast76_45"] = fastest(m, wet, eng, h, STD_GAL, 45.0, kt)
        r["fast95_45"] = fastest(m, wet, eng, h, CLOSE_GAL, 45.0, kt)
    return r


def eta_ideal(case):
    """Froude (actuator-disk) ideal efficiency at the continuous cruise point:
    the ceiling no propeller reaches."""
    m, wet = model(None, None)
    eng = A.engine(case)
    h = A.CRUISE_ALT[case]
    V, P = cont_speed(m, wet, eng, h)
    W = 0.92 * MTOW
    rho = perf.atmos(h)[0]
    Dq, _ = perf.parasite_Dq(m, wet, h, V, P)
    D = 0.5 * rho * V * V * (Dq + perf.induced_Dq(m, W, h, V))
    eta, eta_i = perf.prop_eff(m, D, h, V)
    return eta, eta_i


def eta_to_close(case, cool, resv):
    """Fixed installed eta at which 76 gal makes 1,000 nm at continuous power."""
    def rng(e):
        m, wet = model(cool, e)
        eng = A.engine(case)
        h = A.CRUISE_ALT[case]
        V, _ = cont_speed(m, wet, eng, h)
        return A.fly(m, wet, eng, h, V, MTOW, STD_GAL * A.DENS, resv)
    lo, hi = 0.70, 0.99
    if rng(hi) < TARGET:
        return None
    for _ in range(14):
        mid = 0.5 * (lo + hi)
        lo, hi = (lo, mid) if rng(mid) >= TARGET else (mid, hi)
    return hi


def floor_gal(cool, eta, case, kt, resv):
    """Usable gal to make 1,000 nm at a set speed (kt) from MTOW."""
    m, wet = model(cool, eta)
    eng = A.engine(case)
    return A.gal_for(m, wet, eng, A.CRUISE_ALT[case], kt * A.FT_PER_KT, MTOW, resv)


def zeta_limit(gal, eta, frac, case, kt, resv):
    """Largest duct loss zeta (coolant heat frac x shaft power) at which gal
    usable still makes 1,000 nm at kt from MTOW."""
    def ok(z):
        m, wet = model(dict(COMMON, coolant_frac=frac, zeta=z), eta)
        eng = A.engine(case)
        h = A.CRUISE_ALT[case]
        V, _ = cont_speed(m, wet, eng, h)
        if V / A.FT_PER_KT < kt:
            return False
        return A.fly(m, wet, eng, h, kt * A.FT_PER_KT, MTOW, gal * A.DENS, resv) >= TARGET
    lo, hi = 0.0, 0.99
    if ok(hi):
        return hi
    if not ok(lo):
        return None
    for _ in range(12):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if ok(mid) else (lo, mid)
    return lo


def payload_full(gal, tank_per_gal):
    return MTOW - EMPTY - (gal - STD_GAL) * tank_per_gal - gal * A.DENS


def cg_rows():
    """CG effect of the added fuel, from TCDS stations. The empty CG of no
    Aries is published, so this is the shift, not the position."""
    out = []
    for gal in (90.0, 95.0, 100.0):
        add = (gal - STD_GAL) * A.DENS
        for seat, arm in (("rear seats (+147)", ARM["rear"]), ("baggage (+174)", ARM["bag"])):
            # at gross: payload traded one for one for fuel at +117
            out.append({"gal": gal, "fuel_lb": add, "traded_from": seat,
                        "shift_in": -add * (arm - ARM["fuel"]) / MTOW})
    # burn-off of the added fuel, CG taken mid-band at gross (+120.15, E)
    mid = 0.5 * (CG_FWD + CG_AFT)
    burn = [{"gal": g, "burn_shift_in": (g - STD_GAL) * A.DENS * (mid - ARM["fuel"])
             / (MTOW - g * A.DENS)} for g in (90.0, 95.0, 100.0)]
    return out, burn, mid


def main():
    res = {"k": K, "corners": {}, "zero_cooling": {}, "eta": {}, "bsfc": {}}
    for cname, c in COOLING:
        for ename, e in ETAS:
            for case in CASES:
                res["corners"][f"{cname}|{ename}|{case}"] = corner(c, e, case)
                print("done", cname, ename, case, file=sys.stderr)
    for case in CASES:
        res["zero_cooling"][case] = corner("zero", None, case, with_fast=False)
        eta, eta_i = eta_ideal(case)
        res["eta"][case] = {"formula": eta, "ideal": eta_i,
                            "to_close_0": eta_to_close(case, None, 0.0),
                            "to_close_45": eta_to_close(case, None, 45.0),
                            "to_close_0_poor": eta_to_close(case, COOLING[2][1], 0.0)}
        for b in (0.42, 0.48):
            res["bsfc"][f"{b}|{case}"] = corner(None, None, case, bsfc=b, with_fast=False)
    res["floor"] = {}
    for cname, c in COOLING:
        for ename, e in ETAS:
            for case in CASES:
                res["floor"][f"{cname}|{ename}|{case}"] = {
                    "gal_161_0": floor_gal(c, e, case, 161.0, 0.0),
                    "gal_161_45": floor_gal(c, e, case, 161.0, 45.0)}
    res["zeta"] = {}
    for gal in (90.0, 95.0):
        for ename, e in (("formula", None), ("0.75", 0.75)):
            for frac in (0.7, 1.0):
                for kt in (161.0, 175.0):
                    res["zeta"][f"{gal:.0f}|{ename}|{frac}|{kt:.0f}"] = zeta_limit(gal, e, frac, "AM-low", kt, 45.0)
    print("floor and zeta done", file=sys.stderr)
    cg, burn, mid = cg_rows()
    res["cg"], res["cg_burn"], res["cg_mid"] = cg, burn, mid
    json.dump(res, open(os.path.join(HERE, "range_close.json"), "w"), indent=1)
    write_md(res)


def f0(x, unit=""):
    return "-" if x is None else f"{x:,.0f}{unit}"


def span(a, b, fmt=f0):
    sa, sb = fmt(a), fmt(b)
    return sa if sa == sb else f"{sa} / {sb}"


def write_md(r):
    L = []
    P = L.append
    C = r["corners"]
    P("# AER-7433 Aries range closure: generated tables (range_close.py)\n")
    P(f"AER-3867 model, drag factor k {r['k']:.3f} (six measured points on the prototype). MTOW 3,150 lb (T), "
      "empty 1,850 lb (F), AM20T at the assumed 195 hp continuous and BSFC 0.45, critical altitude and cruise "
      "at 8,000 ft (AM-low) / 16,000 ft (AM-high); each cell reads **AM-low / AM-high**. Ranges are still "
      "air from MTOW with the taxi and climb allowance, no descent credit. All numbers are ours (E).\n")

    P("## 1. Every corner: speed, range, and the fuel that closes 1,000 nm at continuous power\n")
    P("eta is held fixed with drag held (AER-5717 reading (a)); \"formula\" is the stage 3 McCormick ideal x 0.85, "
      "about 0.83 here. Gal to close: usable fuel that makes 1,000 nm at continuous power from MTOW.\n")
    P("| Cooling | eta | KTAS, continuous | 76 gal: nm, no res / 45 min | 90 gal: nm, no res / 45 min "
      "| Gal to close, no reserve | Gal to close, 45 min | Fastest KTAS for 1,000 nm on 90 gal, no res / 45 min "
      "| Fastest on 76 gal, 45 min | 95 gal: nm, no res / 45 min | Fastest on 95 gal, 45 min |")
    P("|---|---|---|---|---|---|---|---|---|---|---|")
    for cname, _ in COOLING:
        for ename, _ in ETAS:
            lo, hi = C[f"{cname}|{ename}|AM-low"], C[f"{cname}|{ename}|AM-high"]
            P(f"| {cname} | {ename} | {span(lo['ktas'], hi['ktas'])} "
              f"| {span(lo['nm_76_0'], hi['nm_76_0'])} ; {span(lo['nm_76_45'], hi['nm_76_45'])} "
              f"| {span(lo['nm_90_0'], hi['nm_90_0'])} ; {span(lo['nm_90_45'], hi['nm_90_45'])} "
              f"| {span(lo['gal_0'], hi['gal_0'], lambda x: f'{x:.1f}')} "
              f"| {span(lo['gal_45'], hi['gal_45'], lambda x: f'{x:.1f}')} "
              f"| {span(lo['fast90_0'], hi['fast90_0'])} ; {span(lo['fast90_45'], hi['fast90_45'])} "
              f"| {span(lo['fast76_45'], hi['fast76_45'])} "
              f"| {span(lo['nm_95_0'], hi['nm_95_0'])} ; {span(lo['nm_95_45'], hi['nm_95_45'])} "
              f"| {span(lo['fast95_45'], hi['fast95_45'])} |")
    P("\nIn a fastest-speed cell, the continuous-power speed (to within 1 kt: the scan steps in whole knots) means "
      "the fuel is not the limit; \"-\" means no speed above 120 KTAS makes it.\n")

    P("## 2. The physics bound of each lever\n")
    P("| Lever | Bound | AM-low | AM-high |")
    P("|---|---|---|---|")
    z = r["zero_cooling"]
    P(f"| Cooling | no cooling drag at all (no duct does better; Meredith thrust not credited): KTAS, 76 gal nm no res "
      f"| {z['AM-low']['ktas']:.0f}, {z['AM-low']['nm_76_0']:,.0f} | {z['AM-high']['ktas']:.0f}, "
      f"{z['AM-high']['nm_76_0']:,.0f} |")
    P(f"| Cooling | gal to close at continuous, no res / 45 min, with no cooling drag "
      f"| {z['AM-low']['gal_0']:.1f} / {z['AM-low']['gal_45']:.1f} | {z['AM-high']['gal_0']:.1f} / "
      f"{z['AM-high']['gal_45']:.1f} |")
    e = r["eta"]
    P(f"| Propeller | Froude ideal at the continuous cruise point (no real propeller reaches it) "
      f"| {e['AM-low']['ideal']:.3f} | {e['AM-high']['ideal']:.3f} |")
    P(f"| Propeller | stage 3 formula (ideal x 0.85) | {e['AM-low']['formula']:.3f} | {e['AM-high']['formula']:.3f} |")
    for key, lab in (("to_close_0", "installed eta that closes 1,000 nm on 76 gal at continuous, no reserve, stage 3 cooling"),
                     ("to_close_45", "the same, 45 min reserve"),
                     ("to_close_0_poor", "the same, no reserve, poor duct")):
        cell = [("none below 0.99" if e[c][key] is None else format(e[c][key], ".3f")) for c in CASES]
        P(f"| Propeller | {lab} | {cell[0]} | {cell[1]} |")
    P("")
    P("## 3. The engine's fuel burn (an assumption, not a lever)\n")
    P("| BSFC, lb/hp/h | KTAS | 76 gal nm, no res / 45 min | Gal to close, no res / 45 min |")
    P("|---|---|---|---|")
    for b in ("0.42", "0.45", "0.48"):
        if b == "0.45":
            lo, hi = C["Raymer (stage 3)|formula|AM-low"], C["Raymer (stage 3)|formula|AM-high"]
        else:
            lo, hi = r["bsfc"][f"{b}|AM-low"], r["bsfc"][f"{b}|AM-high"]
        P(f"| {b} | {span(lo['ktas'], hi['ktas'])} | {span(lo['nm_76_0'], hi['nm_76_0'])} ; "
          f"{span(lo['nm_76_45'], hi['nm_76_45'])} | {span(lo['gal_0'], hi['gal_0'], lambda x: f'{x:.1f}')} ; "
          f"{span(lo['gal_45'], hi['gal_45'], lambda x: f'{x:.1f}')} |")
    P("")
    P("## 3a. At the speed floor: fuel for 1,000 nm at 161 KTAS\n")
    P("| Cooling | eta | Gal, no reserve | Gal, 45 min |")
    P("|---|---|---|---|")
    for cname, _ in COOLING:
        for ename, _ in ETAS:
            lo, hi = r["floor"][f"{cname}|{ename}|AM-low"], r["floor"][f"{cname}|{ename}|AM-high"]
            P(f"| {cname} | {ename} | {span(lo['gal_161_0'], hi['gal_161_0'], lambda x: f'{x:.1f}')} "
              f"| {span(lo['gal_161_45'], hi['gal_161_45'], lambda x: f'{x:.1f}')} |")
    P("")
    P("## 3b. The duct requirement: largest duct loss that still makes 1,000 nm + 45 min\n")
    P("AM-low (the worse engine case), from MTOW. zeta is the duct's internal total-pressure loss in freestream "
      "dynamic pressures (cooling_band.py); Ve/V = sqrt(1 - zeta) is the exit velocity ratio. The good-duct end "
      "of the band is 0.35, the poor end 0.90.\n")
    P("| Usable gal | eta | Coolant heat, x shaft power | at 161 KTAS: zeta (Ve/V) | at 175 KTAS: zeta (Ve/V) |")
    P("|---|---|---|---|---|")
    for gal in ("90", "95"):
        for ename in ("formula", "0.75"):
            for frac in ("0.7", "1.0"):
                cells = []
                for kt in ("161", "175"):
                    z = r["zeta"][f"{gal}|{ename}|{frac}|{kt}"]
                    cells.append("none (even zeta 0)" if z is None else
                                 ("0.99 or more" if z >= 0.985 else f"{z:.2f} ({math.sqrt(1 - z):.2f})"))
                P(f"| {gal} | {ename} | {frac} | {cells[0]} | {cells[1]} |")
    P("")
    P("## 4. What the added fuel costs: payload at full fuel, MTOW held\n")
    P("Useful load is MTOW less empty, so it moves only by the tank mass. Payload with full fuel is what the "
      "fuel displaces at the same MTOW.\n")
    P("| Usable gal | Useful load, lb, integral (0.5-1.0 lb/gal) | Payload at full fuel, lb, integral "
      "| Useful load, lb, welded (+30-45 lb) | Payload at full fuel, welded |")
    P("|---|---|---|---|---|")
    for gal in (76.0, 85.0, 90.0, 95.0, 100.0, 105.0, 110.0):
        ul_hi = MTOW - EMPTY - (gal - STD_GAL) * 0.5
        ul_lo = MTOW - EMPTY - (gal - STD_GAL) * 1.0
        pf_hi, pf_lo = payload_full(gal, 0.5), payload_full(gal, 1.0)
        if gal == STD_GAL:
            P(f"| {gal:.0f} (standard) | {ul_hi:,.0f} | {pf_hi:,.0f} | - | - |")
            continue
        P(f"| {gal:.0f} | {ul_lo:,.0f}-{ul_hi:,.0f} | {pf_lo:,.0f}-{pf_hi:,.0f} "
          f"| {MTOW - EMPTY - 45:,.0f}-{MTOW - EMPTY - 30:,.0f} "
          f"| {MTOW - EMPTY - 45 - gal * A.DENS:,.0f}-{MTOW - EMPTY - 30 - gal * A.DENS:,.0f} |")
    P("")
    P("## 5. CG travel of the added fuel (TCDS stations)\n")
    P(f"TCDS A11SW: fuel at +117 (17 in aft of the leading edge, {17 / CHORD_IN * 100:.0f}% of the 65 in chord); "
      f"gross CG band +{CG_FWD} to +{CG_AFT} ({(CG_FWD - 100) / CHORD_IN * 100:.0f}-{(CG_AFT - 100) / CHORD_IN * 100:.0f}% "
      "of chord). Added bay assumed at the same chordwise station (constant chord, the original tank arm; E). "
      "Shift at gross when the added fuel displaces payload one for one:\n")
    P("| Usable gal | Added fuel, lb | Payload removed from | CG shift at gross, in |")
    P("|---|---|---|---|")
    for x in r["cg"]:
        P(f"| {x['gal']:.0f} | {x['fuel_lb']:.0f} | {x['traded_from']} | {x['shift_in']:+.2f} |")
    P(f"\nBurning the added fuel, with the CG at mid-band (+{r['cg_mid']:.2f}, E):\n")
    P("| Usable gal | Extra aft shift from burning the added fuel, in |")
    P("|---|---|")
    for x in r["cg_burn"]:
        P(f"| {x['gal']:.0f} | {x['burn_shift_in']:+.2f} |")
    P("")
    open(os.path.join(HERE, "range_close.md"), "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
