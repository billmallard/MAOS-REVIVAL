# Bellanca (Anderson-Greenwood) T-250 Aries

Stage 1 stub (extended in stage 3 below), generated from `docs/longlist/candidates.json` by `docs/longlist/make_stubs.py`. Published numbers only; nothing here is our own performance check yet.

## Identity

| | |
|---|---|
| Origin | certified, out of production |
| Designer / maker | Marvin Greenwood, Anderson, Greenwood & Co. (Houston) |
| Years | first flight 1973; TC A11SW 28 Jul 1976 (Model 51), Model 51A Jun 1980; production stopped with Bellanca receivership 1980 |
| Number built | 4 flying airframes (prototype s/n 0001 + s/n 0003-0005) plus 1 static-test airframe |
| Survivors / registered | 4 registered, all valid (FAA registry 2026-10-24); 3 standard + prototype as experimental |
| Seats | 4 |
| Configuration | Low wing single, 4-5 seats, T-tail stabilator, retractable tricycle gear |
| Construction | All-aluminum, flat skins and single curves, flush riveted; laminar constant-chord wing |
| Engine | Lycoming O-540-A4D5, 250 hp, carbureted (51A: IO-540-C4B5) |

## Published numbers

Grades: F factory/brochure/designer claim; T type certificate data sheet; P flight test, POH or magazine pilot report; B builder-fleet, registry or owner data; R measured record; E estimate (whose is stated).

| Quantity | Value | Grade | Source | Note |
|---|---|---|---|---|
| MTOW | 3,150 lb | T | [source](https://drs.faa.gov/api/content/alf/5b718d89-7d42-46a1-b537-9a3fbe563124) | - |
| Empty weight | 1,850 lb | F | [source](https://aeroresourcesinc.com/uploads/197703-1977%20Bellanca%20Aries%20T-250.pdf) | dry; Plane & Pilot 2010 lists 1,888 |
| Useful load | 1,300 lb | F | [source](https://aeroresourcesinc.com/uploads/197703-1977%20Bellanca%20Aries%20T-250.pdf) | AOPA spec table; 1,262 using P&P empty |
| Useful load, fleet or as-weighed | not found | | | |
| Usable fuel | 76 US gal | T | [source](https://drs.faa.gov/api/content/alf/5b718d89-7d42-46a1-b537-9a3fbe563124) | usable (80 total) |
| Published range | 1,017 nm | F | [source](https://aeroresourcesinc.com/uploads/197703-1977%20Bellanca%20Aries%20T-250.pdf) | published 1,170 statute miles at economy cruise with 45-min reserve (AOPA table labels the power 55%, its economy speed line says 65%); 990 sm (860 nm) at 75% with 45-min reserve; altitude not stated |

Cruise settings (P = screened as published, M = screened as measured; the basis follows the grade unless a setting states it):

| KTAS | Altitude, ft | Power | Fuel flow, gph | Grade | Source | Note |
|---|---|---|---|---|---|---|
| 180.7 M | 6500 | 73% | - | P | [source](https://aeroresourcesinc.com/uploads/197703-1977%20Bellanca%20Aries%20T-250.pdf) | AOPA Pilot flight check Mar 1977, prototype N51AG, 208 mph TAS, 22.5 inHg full throttle / 2300 rpm, partially loaded (weight not stated) |
| 180.7 P | - | 75% | - | F | [source](https://aeroresourcesinc.com/uploads/197703-1977%20Bellanca%20Aries%20T-250.pdf) | manufacturer normal cruise 208 mph; altitude not stated |
| 173.8 | - | 65% | - | F | [source](https://aeroresourcesinc.com/uploads/197703-1977%20Bellanca%20Aries%20T-250.pdf) | manufacturer economy cruise 200 mph; altitude not stated |

## Screen (published numbers; like for like)

Two screens, never mixed: the maker's figures as published, and measured or reported data. Useful load and range are targets: a miss is reported with its size, and payload against range is the tradeoff to read. Cruise above 160 KTAS is a floor.

- **As published: pass, speed unconditioned**
  - Useful load: 1,300 lb (pass) against 1,000 lb.
  - Range: 1,017 nm (pass; published 1,170 statute miles at economy cruise with 45-min reserve (AOPA table labels the power 55%, its economy speed line says 65%); 990 sm (860 nm) at 75% with 45-min reserve; altitude not stated) against 1,000 nm.
  - Cruise: 181 KTAS at an unstated altitude (pass+) against >160 KTAS (>180 preferred).
  - Payload at 1,000 nm, lb, no reserve / 45 min: 879 / cannot @ 174 kt, 12.2 gph (est. flow).
- **Measured or reported: partial: speed pass**
  - Useful load: - lb (?) against 1,000 lb.
  - Range: - nm (?; none found) against 1,000 nm.
  - Cruise: 181 KTAS at 6,500 ft (pass+) against >160 KTAS (>180 preferred).
  - Payload at 1,000 nm, lb, no reserve / 45 min: cannot be computed on this basis.
- Aeromomentum fit (first cut): Yes: AM20T (260 hp) for 250 hp.

Sanity flags:

- screen speed has no altitude, or is below 6,000 ft

## Why it died

Anderson Greenwood took control of a struggling Bellanca to build the Aries at Alexandria MN. The Viking plant was nearly idle in 1977 and A-G still had to raise production capital (AOPA 1977). Bellanca went into receivership in 1980 (Plane & Pilot), reportedly drained by the Skyrocket II program. Only about 4 flying airframes were completed. No safety or technical failure is recorded.

## Idea ledger (what a new airplane should keep; AERO's judgement)

- A laminar, constant-chord, flush-riveted metal wing on a fuselage built from flat and single-curve skins to cut production cost: speed (181 KTAS at 6,500 ft on 73% of 250 hp, AOPA 1977) from a design meant to be cheap to build.
- A 250 hp, 1,300 lb useful, four-to-five-seat airframe that is a direct AM20T-class fit; its type certificate (A11SW) is still current and apparently dormant.
- Lesson: it died with its producer (Bellanca's 1980 receivership), not on a technical or safety failure; one NTSB record in about 50 years, on four aircraft.

## Rights and provenance (known so far; research, not legal advice)

TCDS A11SW (Current, Rev 2 1980): holder Anderson, Greenwood and Company, Houston; "(Bellanca)" appears only in the heading. The A-G valve business later passed via Keystone/Tyco/Pentair to Emerson (secondary sources, unverified), so the TC may sit dormant with a valve company. Stage 2 file: [docs/rights/bellanca-t-250-aries.md](../rights/bellanca-t-250-aries.md) (Elon, AER-3805, first pass 2026-10-24).

## Safety record

One NTSB record in about 50 years: FTW83LA173 (1983, N51AG prototype), a taxi brake failure with gear collapse and no injuries. AOPA test noted narrow gear track and weak yaw damping.

<!-- stage3:start -->

## Stage 3: shortlist rank 1 of 6 (AER-3783)

Our own check, from published geometry and weights, calibrated against published flight data. Method, calibration and the Aeromomentum assumptions are in [docs/SHORTLIST.md](../SHORTLIST.md). Rights are research, not legal advice. Nobody has been contacted.

### Bill's call

Bill, 2026-10-24: not in the first long list; "add it, and shortlist it if the numbers support that." They do.

### Verdict

**Rank 1.** As published it meets all three targets: 1,300 lb useful, 1,017 nm at economy cruise with a 45-minute reserve, and 181 KTAS at 75% (altitude not stated); AOPA measured 181 KTAS at 6,500 ft on 73% in 1977. Our check agrees with the published speed (drag factor 1.26-1.34 on AOPA's two points, inside the fleet band), so the airframe is as clean as claimed. It reads the published range about 10% optimistic: 1,008 nm still air with no reserve at 65% and 8,000 ft on 76 gal. On an AM20T it is a direct fit (250 hp to 260 hp take-off, similar cruise power): 185-197 KTAS, 1,300 lb useful (factory; no fleet figure exists for four aircraft), 906-919 nm on full fuel at continuous power, and over 1,000 nm at economy power (859-861 lb with a 45 min reserve), but only at 154-161 KTAS, on or under the 160 KTAS floor. At continuous power it carries 923-925 lb 600 nm and 484-711 lb 800 nm with a 45 min reserve, and nothing 1,000 nm with one (payload-range table below). Its record is clean (one NTSB event in about 50 years, on four aircraft), it died with its producer rather than for any flaw, it was designed from flat and single-curve skins to be cheap to build, and its type certificate is still current. Its weaknesses: only four exist, so there is no fleet record to judge, and range at continuous power is 906-919 nm on standard fuel, 8-9% short of the 1,000 nm target. **That miss closes on fuel (AER-7433):** at 95 gal usable, with a well-designed radiator duct, it flies 1,000 nm with a 45 min reserve at full continuous power, 184-196 KTAS, and keeps 1,281-1,290 lb useful (E; [below](#closing-the-range-aer-7433)).

### Idea ledger (what a new airplane should keep)

- A laminar (NACA 6-series), constant-chord, flush-riveted metal wing on a fuselage built from flat and single-curve skins to cut production cost: speed from a design meant to be cheap to build (Plane & Pilot; AOPA 1977).
- Mains that retract inward under the rear seat so the wing can stay thin; the price was a car-width track and sluggish ground steering (AOPA 1977).
- A 250 hp, 1,300 lb useful airframe that is a direct AM20T-class fit, with a current type certificate (A11SW).
- Lesson: it died with its producer (Bellanca's 1980 receivership), not on a technical or safety failure.

### Published, measured and our check, side by side

Read across a row only within one column's basis. Useful load and range are targets; cruise above 160 KTAS is a floor.

| | As published | Measured or reported | Our check, original engine |
|---|---|---|---|
| Useful load | 1,300 lb (pass) | not found | 1,300 lb (the empty weight the model uses: 1,850 lb) |
| Range | 1,017 nm (pass; published 1,170 statute miles at economy cruise with 45-min reserve (AOPA table labels the power 55%, its economy speed line says 65%); 990 sm (860 nm) at 75% with 45-min reserve; altitude not stated) | not found | 1,008 nm, still air, no reserve, full fuel from MTOW, at 162 hp and 8,000 ft |
| Cruise | 181 KTAS at altitude not stated (pass+) | 181 KTAS at 6,500 ft (pass+) | 172 KTAS at 162 hp and 8,000 ft |
| Screen | pass, speed unconditioned | partial: speed pass | see the verdict |

### The deep-dive axes: storage, home-shop construction, safety, ride

**Aspect ratio 5.8**: a moderate, constant-chord wing, on the conventional side of the planform study (AER-3807, `docs/studies/planform/`).

- **Storage.** 31.3 ft span, 8 ft 7 in high (AOPA): fits a 40 ft T-hangar door with room to spare. No folding; not trailerable without removing the wings.
- **Construction with home-shop tools.** This is its strongest axis. The wing is constant-chord, so every rib is the same: one set of CNC-routed form blocks makes them all. The skins are flat or single-curve aluminium, designed that way to cut production cost; blanks can be routed, but bending them needs a brake and the riveting is hand work. The largest part is a 15.7 ft half-wing; the root spar is about 7.8 in deep, a machined or built-up metal spar that may need a service. Fittings suit a small CNC mill.
- **Safety.** Published stalls 63 kt clean and 56 kt in landing configuration (72 and 64 mph); AOPA measured 69 and 63 mph IAS. AOPA described no stall break, so stall character is unrecorded; it did note weak yaw damping after a rudder input. Best L/D about 15.7 at 114 KTAS. Spin behaviour: not on record. One NTSB event in about 50 years, on four aircraft, proves little.
- **Ride comfort.** Gust dn 1.66: the roughest of the shortlist with the Meyers, because its 18.5 lb/ft2 wing loading is low. Cabin 45 in wide, 115 in long, 48.5 in high (AOPA): roomy for the class. Noise: not recorded.

### Independent performance check

Model: `docs/shortlist/check/models/bellanca-t250-aries.json`; result: `docs/shortlist/check/results/bellanca-t250-aries.json`. Method in [SHORTLIST.md](../SHORTLIST.md#method).

**Wetted areas (OpenVSP CompGeom, parametric model from published dimensions):** Fuselage 235 ft2, Wing 321 ft2, HTail 57 ft2, Fin 25 ft2; total 638 ft2.

**Model assumptions** (grade E unless a source is named):

- Wing span 31.33 ft, area 170 ft2 (F, AOPA Pilot Mar 1977 spec table; Jane's 1980-81); constant chord 5.43 ft closes the area (E; Plane & Pilot describes a constant-chord wing). NACA 6-series laminar section, 12% t/c (B/F: '60-412' per Lednicer, '600412 modified' per Jane's).
- Fuselage length 26.17 ft (F); max width 4.0 ft and height 4.4 ft from the 45 in cabin width and 48.5 in cabin height plus structure (E, ours). Slab-sided fuselage of flat and single-curve skins, flush riveted (Plane & Pilot): form factor not adjusted.
- T-tail stabilator 28 ft2 (11 ft x 2.55 ft) and swept fin 15 ft2: E, ours, sized by volume coefficient (Vh about 0.5 for a stabilator, Vv 0.04, tail arm 14 ft). No tail dimensions are published.
- Laminar run x_tr: wing 0.25 (flush-riveted metal laminar wing; less credit than a composite), tails 0.15, fuselage 0.05.
- Retractable gear with sealed nose-gear doors and flush main doors: no fixed gear drag.
- Air-cooled O-540 with a single inlet and no cowl flaps (AOPA 1977): cooling factor 1.0 (Raymer 12.39 as-is).
- Original installed engine mass 455 lb = O-540 dry about 395 lb x 1.15 (E, ours; dry weight not taken from the research file, which did not look it up).
- Published points: AOPA's 73% at 6,500 ft (full throttle 22.5 in / 2,300 rpm) and full throttle at 1,000 ft; weights not stated, so 0.9 x MTOW is used. hp: 73% of 250 by AOPA's calculation; 1,000 ft full throttle at Gagg-Ferrar lapse (E).

**Published points against the raw build-up** (drag factor 1.00):

| Published KTAS | Density alt, ft | hp | gph | Grade | Our KTAS (raw build-up) | Difference | Drag factor to match | Our hp for the published speed | Conditions |
|---|---|---|---|---|---|---|---|---|---|
| 181 | 6,500 | 182.5 | - | P | 197 | +9% | 1.26 | 148 | AOPA Pilot flight check Mar 1977, prototype N51AG: 208 mph TAS, 22.5 in full throttle / 2,300 rpm, 73% by AOPA's calculation; 'partially loaded', weight not stated |
| 189 | 1,000 | 242 | - | P | 210 | +11% | 1.34 | 182 | AOPA: 217 mph TAS full throttle, 2,575 rpm, choppy air; hp E (Gagg-Ferrar at 1,000 ft) |

**Drag factor used: 1.30** (own published points; fleet calibration 1.29, range 1.16-1.36). Optimistic bound: 1.29.

**Drag build-up at 6,500 ft, 182.5 hp, 2,835 lb, with the factor applied:** 179 KTAS, CD0 0.0161 on S = 170.0 ft2, propeller efficiency 0.83, L/D 10.3.

| Item | D/q, ft2 | Basis |
|---|---|---|
| Wing | 0.943 | Swet 320.9 ft2, Re 8.9M, Cf 0.00230, FF 1.276, Q 1.00, x_tr 0.25 |
| HTail | 0.225 | Swet 56.9 ft2, Re 4.2M, Cf 0.00297, FF 1.233, Q 1.08, x_tr 0.15 |
| Fin | 0.093 | Swet 25.4 ft2, Re 5.6M, Cf 0.00281, FF 1.236, Q 1.05, x_tr 0.15 |
| Fuselage | 0.650 | Swet 234.8 ft2, Re 42.8M, Cf 0.00224, FF 1.237, Q 1.00, x_tr 0.05 |
| cooling | 0.088 | Raymer 12.39 x 1.00 |
| leakage+protuberance | 0.100 | 5% of the rest |
| calibration factor | 0.631 | x1.300 on the build-up (calibration; basis stated above) |
| induced | 0.376 | Oswald (Raymer 12.48), lift split stated above |

**Original engine, our numbers:** 162.5 hp at 8,000 ft gives 172 KTAS; still-air range on full usable fuel from MTOW 1,008 nm (climb allowance 25 lb); payload at 1,000 nm 848 lb with no reserve, none with 45 min from gross weight (the tanks do not hold the fuel).

**On the Aeromomentum line (AM20T), our numbers.** Installed-mass change -64 lb. The headline useful load takes no credit for a lighter engine (CG ballast assumed to eat it); the number in brackets takes the full saving and the optimistic drag factor.

| Candidate | Engine | Cruise alt | KTAS at continuous power (optimistic) | Useful load, lb (optimistic) | Range, nm, full fuel, no reserve | Payload @ 1,000 nm, no reserve, lb | Payload @ 1,000 nm, 45 min, lb (optimistic) | Economy (65%) KTAS: payload no res / 45 min |
|---|---|---|---|---|---|---|---|---|
| AM-low (critical alt 8,000 ft, assumed) | AM20T | 8k | 185 (186) | 1,300 (1,364) | 906 | cannot | cannot (cannot) | 154: 901 / 859 |
| AM-high (critical alt 16,000 ft, assumed) | AM20T | 16k | 197 (198) | 1,300 (1,364) | 919 | cannot | cannot (cannot) | 161: 903 / 861 |

### Engine fit with the Aeromomentum line

- **Power.** The AM20T (260 hp take-off, 195 hp assumed continuous) replaces a 250 hp O-540 that cruises at 163-188 hp (65-75%). The cruise power is about the same, so the Aries keeps its speed: 185 KTAS at 8,000 ft (low case) and 197 KTAS at 16,000 ft (high case).
- **Mass and CG.** The installed mass falls by about 64 lb (E), in the nose. That needs ballast or a longer mount; the headline useful load takes no credit for the saving.
- **Cooling.** The O-540 used a single inlet below the spinner and no cowl flaps. The AM20T is liquid-cooled (Aeromomentum's specification table, re-read 2026-11-27), so a radiator needs its own duct, not yet designed. The headline numbers carry Raymer's air-cooled cooling drag unchanged. A radiator-and-intercooler band (AER-6292, `SHORTLIST.md`, "Cooling-drag band") leaves them unchanged for a good duct. A poor duct costs 13-14 KTAS at continuous power (172-183) and cuts the range from 906-919 to 842-853 nm, 15-16% short. With the added fuel below, the duct becomes a requirement: for 95 gal to hold 1,000 nm plus 45 min at 175 KTAS on the 8,000 ft engine case, its internal loss must stay at or under 0.68 of the freestream dynamic pressure (AER-7433, E).
- **Fuel.** At continuous power the 76 gal usable gives 906-919 nm still air. That is 8-9% short of the 1,000 nm target. Economy cruise reaches it, but at 154-161 KTAS, on or under the speed floor. 95 gal usable reaches it at speed, with a 45 min reserve, on a good duct ([below](#closing-the-range-aer-7433)).

### Payload-range on the AM20T (AER-3900)

Bill's ruling (2026-10-25): useful load and range are targets to report against, with no joint pass/fail; this is the tradeoff between them. Payload is occupants and baggage, in lb, with **no reserve / 45 min reserve**, still air, on the AM20T at the stage 3 assumptions (195 hp continuous, critical altitude 8,000 or 16,000 ft and cruise there, BSFC 0.45, economy 65% of continuous; none published by Aeromomentum). "cannot" means not even an empty cabin reaches it on full tanks. Past the full-tank point the airplane leaves below gross. No seat or baggage cap is applied. Our estimate (E); script `docs/shortlist/check/payload_range.py`, all designs in `payload_range_output.md` beside it.

| Design | Power, cruise alt | KTAS | 600 nm | 800 nm | 1,000 nm | 1,200 nm | Full tanks from gross: payload, lb: range, nm |
|---|---|---|---|---|---|---|---|
| Bellanca T-250 Aries (3,150 lb, 1,850 lb empty, 76 gal, k 1.30) | continuous, 8k | 185 | 988 / 923 | 894 / 484 | cannot / cannot | cannot / cannot | 844: 906 / 777 |
| Bellanca T-250 Aries (3,150 lb, 1,850 lb empty, 76 gal, k 1.30) | continuous, 16k | 197 | 990 / 925 | 902 / 711 | 269 / cannot | cannot / cannot | 844: 919 / 805 |
| Bellanca T-250 Aries (3,150 lb, 1,850 lb empty, 76 gal, k 1.30) | economy 65%, 8k | 154 (under the 160 floor) | 1,048 / 1,005 | 974 / 931 | 901 / 859 | 629 / 37 | 844: 1,155 / 1,044 |
| Bellanca T-250 Aries (3,150 lb, 1,850 lb empty, 76 gal, k 1.30) | economy 65%, 16k | 161 | 1,042 / 1,000 | 972 / 930 | 903 / 861 | 738 / 282 | 844: 1,156 / 1,068 |

**Reading.** Useful load meets the target by 30%. Range is the miss: at continuous power the 76 gal reach 906-919 nm, 8-9% short, and with a 45 min reserve it carries 923-925 lb 600 nm but 484-711 lb 800 nm and nothing 1,000 nm. Economy power carries 859-861 lb 1,000 nm with the reserve, but at 154-161 KTAS, on or under the 160 KTAS floor. So on standard fuel it trades speed for range; more tankage is what lets it keep both ([below](#closing-the-range-aer-7433), AER-7433).

### Closing the range (AER-7433)

The Aries is the lead candidate (Bill, AER-6906), and range is its one open miss. This check crosses added fuel, radiator-duct quality on the liquid-cooled AM20T, and propeller efficiency, on the AER-3867 model (drag factor 1.29 from six measured points). Full method and tables: [docs/studies/aries/README.md, section 6](../studies/aries/README.md#6-closing-the-range-at-speed-aer-7433-2026-12-06); script `docs/studies/aries/range_close.py`. Every number here is ours (E). The AM20T ratings (195 hp continuous, BSFC 0.45) are still assumed. Cells read 8,000 / 16,000 ft engine case.

**It closes, on fuel.** At **95 gal usable**, with a well-designed radiator duct and a propeller no worse than the stage 3 formula (about 0.83), it flies **1,000 nm with a 45 min reserve at full continuous power, 184 / 196 KTAS** (1,010 / 1,043 nm with the reserve, 1,149 / 1,190 nm without). It holds **1,281-1,290 lb useful** at the TCDS 3,150 lb gross, or 1,131-1,141 lb at MANUFACTURING's heavy rebuild end. Payload with full fuel drops from 844 to 711-720 lb.

| Lever | Mass | Gross | Fuel to close 1,000 nm at continuous power, no reserve / 45 min | Limited by |
|---|---|---|---|---|
| Added fuel, integral wet wing (MANUFACTURING, AER-6945) | +0.5-1.0 lb tank per gal (welded tanks +30-45 lb) | 3,150 lb, unchanged | 83.5 / 81.2 and 94.2 / 91.9 gal (good duct, formula propeller) | the TCDS gross, not the wing's volume: every added gal is 6 lb of payload at full fuel |
| Radiator duct, good to poor | in the installation | unchanged | +0.1 gal (good), +5.4 to +5.7 gal and 13-14 KTAS slower (poor) | physics on the good side: even zero cooling drag leaves 76 gal at 921 / 947 nm; the poor side is a design outcome, so the duct is a requirement |
| Propeller, 0.75 to 0.85 installed | ±0 | unchanged | +3.3 gal and 8 KTAS slower at 0.75; -0.8 gal at 0.85 | physics: closing on 76 gal alone needs 0.985 or more, above the Froude ideal of 0.975 at this cruise point |
| BSFC 0.42 to 0.48 (an assumption, not a lever) | - | - | -5.2 to -6.0 / +5.2 to +6.0 gal | the largest unknown; Aeromomentum's measured cruise fuel flow would settle it |

**The duct is a requirement.** At the poor end of both bands together (poor duct and eta 0.75), 95 gal makes 1,000 nm with the reserve only at 156 / 167 KTAS, under the floor on the 8,000 ft case. For 95 gal to hold it at 175 KTAS on that case, the duct's internal loss must stay at or under 0.68 of the freestream dynamic pressure with the formula propeller, and 0.19-0.26 with a 0.75 propeller. MANUFACTURING's planned 90 gal makes 1,000 nm with no reserve at continuous power in every corner but that worst one; with the reserve, on a good duct, it makes it at 178 / 193 KTAS.

**Where the fuel goes, and the CG.** TCDS A11SW: two wing tanks at +117 (26% of the 65 in chord), gross CG band +118.5 to +121.8. The added 9.5 gal per side is about 1.0-1.8 ft more bay outboard of the original tank (1.0-1.25 ft in a 15-60% spar box; 1.4-1.8 ft if the tank sits forward of a main spar, as the TCDS arm suggests: MANUFACTURING, AER-7441); the wing has about 13.7 ft of span per side outboard of the fuselage, and the mains retract into the fuselage, not the wing. What sits outboard of the original tank today is unknown. At gross, 114 lb of added fuel in place of rear-seat payload moves the CG 1.1 in forward, in place of baggage 2.1 in; burning it moves the CG 0.14 in aft. The gross band is 3.3 in wide and no empty CG is published, so loading inside the band is a weight-and-balance check on the rebuilt airframe. The TCDS tank arm sits forward of the spar box MANUFACTURING first assumed; its review (AER-7441) reads that as a forward tank holding less per foot, hence the longer end of the bay range, and the CG shifts at +117 as the likelier figures. It does not change the range.

### Rights and provenance (stage 2)

Open question, with a current type certificate. Stage 2 file: [docs/rights/bellanca-t-250-aries.md](../rights/bellanca-t-250-aries.md) (Elon, AER-3805, first pass 2026-10-24). TCDS A11SW (Rev 2, 1 July 1980) is Current; its holder is still Anderson, Greenwood and Company, Houston, with "(Bellanca)" only in the heading, and production certificate 1GL (Bellanca, Alexandria MN) covered serials 3 and up (FAA DRS, P). Unverified secondary company histories say the Anderson Greenwood valve business passed through Keystone, Tyco and Pentair to Emerson, so the TC may sit dormant with a valve company. Four aircraft are registered (the prototype and serials 0003-0005). Who holds the TC and drawings today, and whether they would sell, needs research and then an attorney; any approach is Bill's call.

### Safety record

Record (NTSB CAROL, queried by make, model and every registration): one event in about 50 years, FTW83LA173 (1983, the prototype): a taxi brake failure and gear collapse, no injuries. No fatal accidents. Four aircraft is too few for a rate, so a clean record here is an absence of evidence, not evidence of safety. AOPA's 1977 flight check noted weak yaw damping after a rudder input and a narrow gear track.

### Why it died, and whether a revival fixes it

Anderson Greenwood, a Houston valve maker, designed and certified it (about $1.2 million in 1975-76) and took control of Bellanca to build it at Alexandria, Minnesota. The Bellanca plant was nearly idle by 1977 and production capital still had to be raised; Bellanca went into receivership in 1980, reportedly drained by the composite Skyrocket II programme. About four were completed. Nothing in the record is a technical or safety failure. A revival with modern manufacturing and its own financing fixes the cause directly.

### Not yet done

- Rights: who holds TC A11SW and the drawings now. The first pass is [docs/rights/bellanca-t-250-aries.md](../rights/bellanca-t-250-aries.md) (Elon, AER-3805); contact is Bill's call.
- Tail dimensions and a three-view: none are published; the tail here is sized by volume coefficient. Measuring one of the four aircraft would replace it.
- A fuel flow at a known power, which no source publishes; it would replace our BSFC assumption in the range.
- What a modern rebuild changes in mass, cost and build hours (MANUFACTURING, stage 4, AER-3784).
- The radiator duct and propeller match, now requirements for the range target (AER-7433): a duct design with its measured or computed internal loss, and a selected propeller with its cruise efficiency.
- An empty CG for any Aries, to check that 95 gal loads inside the gross CG band.
- The retract gear's engineering hours and job-shop cost: priced in the [build plan](bellanca-t250-aries-manufacturing.md), section 6 (MANUFACTURING, AER-7442). They now rest on drawing the gear parts, which no one has done.

<!-- stage3:end -->

<!-- stage4:start -->

## Stage 4: what modern manufacturing changes (AER-3784)

Full study (rank 1). Method, prices and sources are in [docs/MANUFACTURING.md](../MANUFACTURING.md); the weight table is generated by `docs/manufacturing/weights.py`. Desk study: nothing weighed or quoted by us, nobody contacted. Every E is our estimate.

**Original construction:** certified riveted aluminium, built to be cheap: flat and single-curve skins and a flush-riveted, laminar, constant-chord wing. About four were completed. Drawings and jigs sit with a dormant TC holder; a revival is a re-derivation unless the rights route recovers them.

**Modern route:** a matched-hole CNC aluminium kit (the Van's model). The design's own choice of flat and single-curve skins means no compound molds or stretch-forming. Composite molds only for the cowl, radiator duct, tips and fairings.

**First, what to delete:** carburettor, magnetos, carb heat and mixture control (EFI); the single air-cooled inlet and its baffles (radiator in a duct); 1977 avionics and vacuum system (EFIS).

**Constant chord, one rib:** every wing rib is the same shape, so one form block makes them all, and the single-curve skins are cut flat and rolled. That collapses the wing's unique-part count, which drives both kit tooling and builder hours. It is why the Aries's airframe tooling is the lowest on the list, and why extra fuel bays need no new tooling. That ranking leaves out the gear: re-deriving the Aries's retract gear costs more one-time than the rest of its tooling, and the other candidates' gear is not yet booked the same way, so the designs cannot yet be compared on tooling with gear included (MANUFACTURING, AER-7442).

**Empty weight:** rebuild **1,780-2,000 lb**, useful load **1,150-1,370 lb** (factory: 1,300). With our engine credit (-81 to -63 lb; O-540-A4D5 375 lb per TCDS E-295, without starter and alternator): 1,690-1,940 lb. 19 gal more fuel in integral wing bays (95 usable) closes 1,000 nm with a 45 min reserve at continuous power on a good radiator duct, for 9.5-19 lb empty (option, below; AERO, AER-7433).

**Cost, hours, tooling, skill floor** (detail and sources in [MANUFACTURING.md](../MANUFACTURING.md#bellanca-t-250-aries-metal-matched-hole)):

| | Modern one-off (parts from files) | Modern matched-hole kit (small run) |
|---|---|---|
| Builder hours | 3,500-5,000 (E) | 2,500-3,500 (E; RV-10 2,000 F) |
| Airframe parts or kit | $25-40k of material (E) | $100-150k (E; RV-10 $89,600 / $116,300 QB, F), plus $13-36k of retract-gear parts per kit (E, AER-7442) |
| Tooling | none | $239-944k (E): $50-185k for the airframe, the cheapest on the shortlist without gear, plus $189-759k to re-derive the retract gear. Under 10% of the kit price after 14-110 airframes at 80% learning and 13-99 at 90%; 3-20 and 4-20 without the gear (MANUFACTURING, AER-3868, revised by AER-5718 for mold life and learning and by AER-7442 for the gear; stage 4's $40-120k and 3-12 did not add up) |
| All-in to fly | $85-160k (E), without the retract gear, which needs a published design first (build plan, section 6) | $168-276k (E), with the gear parts |
| Skill floor | Medium-high | Medium: Van's-level riveting, with flush riveting to laminar-wing quality |

**Home-shop route:** SendCutSend offers 2024-T3 at 0.025 in only. OSH Cut lists it at 0.032-0.19 in for laser cutting, parts up to 119 x 47 in, and no bending ([material page](https://www.oshcut.com/materialdetails/aluminum-2024-t3), read 2026-10-26, [archived](https://web.archive.org/web/20261026040951/https://www.oshcut.com/materialdetails/aluminum-2024-t3)). Stage 4 said no service cut 0.032-0.040 in, and AER-3868 found nothing at 0.032 in; the material page corrects both. So the home router is a choice, not the only route. On its 4 ft bed the 6 ft wing-skin wrap needs a chordwise splice. OSH Cut's 119 in takes the wrap whole, but a 15.7 ft half-span skin needs a spanwise splice either way. Home-cut costs +600-1,200 h over a service-cut kit, and saves about $40-90k against one, once someone publishes the CAD files.

**Weight build-up:**

| Item | Light, lb | Heavy, lb | Basis | Grade |
|---|---|---|---|---|
| Starting empty weight | 1,850 | 1,950 | 1,850 dry (F, AOPA Pilot Mar 1977 spec table); 1,888 (F, Plane & Pilot 2010). Four aircraft exist, so no fleet figure; heavy end +100 lb for an equipped airplane against a 1977 spec-table empty weight (E) | F/E |
| Re-derived as a matched-hole CNC aluminium kit: flat and single-curve skins kept, flush riveting kept on the laminar wing | -30 | +40 | CAD-optimised gauges against kit allowances for builder-proof gauges, edge distance and splices where skins exceed the cut sheet | E |
| Panel: 1977 avionics -> EFIS | -40 | -15 | 1977 IFR panel | E |
| EFI engine: backup battery and bus | +5 | +10 | One ECU | E |
| New nose: cowl and radiator duct (the O-540 had one inlet and no cowl flaps) | -10 | +15 | Cowl similar; duct may add | E |
| **Rebuild empty weight, no engine credit** | **1,780** | **2,000** | sum, rounded to 10 lb | E |
| Option, not in the total: 19 gal more fuel in integral wing bays, 95 usable (closes 1,000 nm with a 45 min reserve at continuous power on a good radiator duct, AER-7433) | +10 | +19 | 0.5-1.0 lb per added gal (Raymer eq. 15.53; MANUFACTURING AER-3868). Constant-chord wing holds about 7.6-9.8 gal per foot of span between spars (E, MANUFACTURING AER-3868; AERO's AER-3867 has 8-9; stage 4 had 11), so about 1.0-1.25 ft more bay per side. If the TCDS tank arm (+117, 26% chord) means the original tank sits forward of a main spar, a bay of that section holds 5.4-7.0 gal per foot and the extension is 1.4-1.8 ft (MANUFACTURING, AER-7441). The span is fixed: dry ribs become sealed tank ribs; sealant and access panels | E |


**Retract gear: re-derived structure, not a catalogue part (AER-7433, from MANUFACTURING's AER-6920 finding, accepted in the week-of-2026-12-06 deck).** MANUFACTURING found no supplier that sells retract systems for manned kits (one search, 2026-11-29, marked to re-check). Even the legs alone would be custom orders (MANUFACTURING found Grove-type spring legs, for fixed gear, sold only as custom, non-returnable orders). So the Aries's retractable tricycle gear is booked as work, not as a bought line: engineering hours to re-derive the legs, trunnions, retraction kinematics, actuation, up- and down-locks and emergency extension, plus job-shop parts (machined trunnions and fittings, heat-treated legs, welded links) and a cycle-test rig. Its **mass** is already in the factory empty weight, because the Aries was built as a retract; a re-derivation should land near it (E). Its **hours and cost** are priced in the build plan, section 6 (MANUFACTURING, AER-7442): 1,260-3,630 engineer hours and $189-759k one-time with test rigs and test sets, plus $13-36k of job-shop and bought parts per kit (E, public prices read 2026-12-06). That one-time cost moves the kit-run crossover from 3-20 airframes at 80% learning and 4-20 at 90% to 14-110 and 13-99. The "bought" list in the [build plan](bellanca-t250-aries-manufacturing.md) no longer counts gear legs and retract actuators as catalogue parts. The range result above keeps the retractable gear; the drag build-up carries no gear term.

<!-- stage4:end -->
