# Bellanca T-250 Aries: build plan

**AER-3868, 2026-10-25, MANUFACTURING.** This plan turns the stage 4 notes
(`docs/MANUFACTURING.md`, PR #5) into a build plan, now that Bill has picked the
Aries (AER-3783). It sits on AERO's independent check (AER-3867, PR #13 at
`866543e`, `docs/studies/aries/`). That check keeps the standard airframe
(MTOW 3,150 lb, factory empty 1,850 lb, 76 gal usable) and shows range closing
on 84-94 gal. This plan built in 90 gal; it now builds in 95. Revised 2026-11-15 (AER-5718): the
hours now say what work they cover and what builder they assume, and the kit-run
crossover now counts mold life and the kit maker's learning curve. Revised
2026-12-06 (AER-7441): the plan builds in 95 gal, AERO's range closure
(AER-7433), and books the retract gear as re-derived structure (AER-6920).
Revised 2026-12-06 (AER-7442): the retract gear is priced (section 6), and its
one-time cost moves the tooling bill and the kit-run crossover.

Everything here is our estimate (E) unless a source is named. No drawing of
the Aries has been found: the TCDS (A11SW) gives no dimensions, and Jane's
gives the planform and little else. So the part counts below are built up from
the configuration, not counted off drawings. Prices are from public pages read
on 2026-10-25 ([price check](../manufacturing/price-check-2026-10-25.md)). No
shop, holder or museum has been contacted. Script:
`docs/manufacturing/build_plans.py`.

## The plan in brief

| | Modern matched-hole kit (small run) | One-off builder, parts cut from files |
|---|---|---|
| Route | CNC-cut, matched-hole 2024-T3 kit; the design's flat and single-curve skins kept; composite cowl, duct and fairings; AM20T; 95 gal integral | the same files, cut by OSH Cut or a home router, holes final-drilled by hand |
| Parts (excluding standard hardware) | 900-1,280, of which 460-690 unique | same |
| Made from files or molds / bought | 780-1,100 / 120-190 | same |
| Tooling | $239-944k (E): $50-185k for the airframe, $189-759k for re-deriving the retract gear (section 6) | builder's own tools, $20-34k (stage 4 home shop) |
| Kit-run crossover | tooling under 10% of a $113-186k kit after 14-110 airframes at 80% learning, 13-99 at 90%; 3-20 and 4-20 without the gear (section 3) | not applicable |
| Builder hours, at the pace of a maker's figure | 2,500-3,500 (E, stage 4) | 3,500-5,000 (E, stage 4) |
| Builder hours, first-time builder | 3,750-10,500 (E) | 5,250-15,000 (E) |
| Empty weight | 1,780-2,000 lb before engine credit; 1,690-1,940 lb with it (stage 4), plus 9.5-19 lb for 95 gal | same |
| Skill floor | Medium: Van's-level riveting, countersinking or dimpling to laminar-wing quality, tank sealing | Medium-high: fitting and final-drilling without matched holes |
| Retract gear | re-derived by the kit maker: 1,260-3,630 engineer hours, $189-759k one-time with the test rigs and test sets; $13-36k of job-shop and bought parts per kit (section 6) | not buildable until a tested gear design is published: drawings, rigging and test procedures, and test reports. Used Piper gear parts cost $10-16k a set, but adapting them still takes 500-1,400 engineer hours (section 6) |
| Fuel-tank route | 95 gal integral wet wing in the spar box, sealed with polysulfide; the tank is wing structure and is tested only once the wing is built. Welded 5052 tanks are the lower-skill option at +30-45 lb (E) (section 4) | same |

**What the hours cover, and for whom.** They are the builder's own hours, from
opening the kit (or, one-off, ordering the first cut parts) to first flight. They
cover the airframe, flight controls, gear, the 95 gal tanks, installing the AM20T
from a bought firewall-forward package, and wiring a simple bought panel. They
leave out paint and elaborate avionics, which Van's names as large time adders,
and a custom interior (our exclusion, E). The first hours row is the pace of a maker's own figure. Its
anchor is Van's 2,000-2,200 h for an RV-10 from the Standard kit, which Van's
says is "based on builder reports" and will "complete" the airplane
([time to build](https://www.vansaircraft.com/time-to-build/), read
2026-11-15). The Aries band sits 14-75% above that anchor, for retractable gear
and countersunk flush riveting on a laminar wing. The second row is a first-time
builder. Kitplanes' editors say builder speed and experience vary "widely
enough as to double or triple the hours for many" ([Letters, 2018-10-19](https://www.kitplanes.com/?p=12448)).
That sources 2-3 times; we take 1.5 times as the low end (E). So that row runs
from the first row's low end x 1.5 to its high end x 3. The one-off
column adds the cutting, deburring and final-drilling that matched holes save.
Van's puts its matched-hole RV-14 at 1,000-1,300 h, against 2,000-2,200 for the
RV-10. A fully matched-hole Aries kit might therefore come in under the band. We
have not taken that credit, because it needs an hours build-up by part.

**A correction to stage 4.** Stage 4 put the Aries tooling at $40-120k and its
crossover at 3-12 airframes. Its own lines did not add up: they sum to about
$41-155k, and that left out the CAD and CNC programs. Priced as separate lines
here, the total is $50-185k and the crossover 4-19 airframes (revised in
section 3 for mold life and learning, AER-5718). The Aries is still
the cheapest design on the shortlist to tool, and the reason is unchanged: no
compound curves and no stretch-forming. That comparison leaves out the gear.
The Aries' retract gear, priced in section 6, costs more to re-derive than the
rest of its tooling, and the other plans have not yet booked their gear the
same way.

## 1. Part count and the make/buy split

Built by `build_plans.py`. Columns are how each part gets made: **cut** (a flat
part cut from a file), **formed** (cut, then flanged on a block, braked or
rolled), **machined** (a fitting), **molded** (composite), **bought** (an
assembly or catalogue part, counted once).

| Assembly | Parts | Unique | Cut | Formed | Machined | Molded | Bought |
|---|---|---|---|---|---|---|---|
| Wing structure, both halves (spars, ribs, skins, stringers, tank bay, gear bay) | 258-340 | 55-80 | 130-170 | 110-140 | 12-20 | | 6-10 |
| Flaps and ailerons (4 surfaces) | 70-95 | 25-35 | 25-35 | 40-50 | 4-8 | | 1-2 |
| T-tail: stabilator, fin, rudder, anti-servo tab | 90-130 | 60-90 | 40-55 | 40-60 | 8-12 | | 2-3 |
| Fuselage (frames, longerons, stringers, skins, floor, carry-through, doors) | 250-350 | 150-220 | 120-165 | 100-140 | 15-25 | | 15-20 |
| Landing gear and doors (retractable tricycle) | 40-60 | 25-35 | 12-18 | 10-15 | 8-12 | | 10-15 |
| Flight controls | 60-90 | 40-60 | 15-20 | 10-15 | 20-30 | | 15-25 |
| Fuel system, 95 gal integral | 25-40 | 15-25 | 8-12 | 4-8 | 2-4 | | 11-16 |
| Firewall forward, AM20T | 30-50 | 25-40 | 8-12 | 4-8 | 3-6 | 3-5 | 12-19 |
| Composite fairings (cowl, tips, fin cap, fillets, gear-door fairings) | 12-18 | 10-14 | | | | 12-18 | |
| Cabin, windows, panel, seats, interior | 40-70 | 30-50 | 10-20 | 5-10 | | 0-4 | 25-36 |
| Electrical and avionics | 25-40 | 25-40 | | | | | 25-40 |
| **Total** | **900-1,283** | **460-689** | 368-507 | 323-446 | 72-117 | 15-27 | 122-186 |

**Why the wing is cheap.** The wing is constant-chord, so 16 rib stations of
three pieces each, on both wings, make 96 ribs. They come from three standard
shapes plus 10-15 specials (root, tank ends, gear bay, hinge ribs). The wing is
over a quarter of the airframe's parts but about an eighth of its unique parts. The
fuselage and the tail carry most of the unique-part count. No tail drawing has
been found, so we assume the tail surfaces are tapered, with unique ribs.

**What gets bought:** wheels and brakes; the
engine and its welded mount; the propeller; the radiator and exhaust; fuel
pumps, selector, senders and filters; windows and windshield (formed acrylic);
seats or seat frames; avionics and wiring. We have not found a catalogue main
gear for a 3,150 lb retractable single, so the gear has moved off this list
(below).

**Retract gear is re-derived structure, not a bought part** (AER-7433,
2026-12-06, from MANUFACTURING's AER-6920 finding, accepted in the weekly deck
for the week of 2026-12-06). No supplier was found that sells retract systems
for manned kits. The legs, trunnions, kinematics, actuation, locks and
emergency extension are engineering hours plus job-shop parts, with a
cycle-test rig. They are not a catalogue line. Hours and cost are priced in
section 6 (AER-7442). The part counts in section 1 still count the gear assembly;
its "bought" column now means made to drawing by a job shop.

How the cost splits (MANUFACTURING, AER-7441). For a kit run, the
re-derivation and the cycle-test rig are one-time engineering. They belong
in section 3's tooling, spread over the run like the CAD. The legs,
trunnions, links and actuators are a per-kit job-shop cost inside the kit
price. The builder's hours to install the gear are already in the hours
above. A one-off builder has no kit maker to do the re-derivation. They need
a published, tested gear design, and none exists. Re-deriving a retract
mechanism is design engineering and testing, not a builder skill. So until
someone publishes one, the gear is what limits the one-off column. It is the
largest open item in this plan. Section 6 prices both halves and lists what
would have to be published.

**What never comes from a home shop:** gear legs, the engine mount, heat-treated
fittings (the wing carry-through and the stabilator hinge and torque tube if
they are heat-treated), and anything a service brakes in 2024-T3 at a radius the
builder cannot check.

## 2. What is cut, formed, molded or printed, and by whom

| Work | Route | Service named (public page, 2026-10-25) | Limit found |
|---|---|---|---|
| Skins, ribs, frames, doublers in 2024-T3, 0.032 in and up | laser-cut from files, pilot-holed | OSH Cut lists 2024-T3 at 0.032, 0.04, 0.05, 0.063, 0.08, 0.09, 0.1, 0.125, 0.19 in ([material page](https://www.oshcut.com/materialdetails/aluminum-2024-t3), read 2026-10-26) | maximum part 119 x 47 in; no 2024-T3 bending. The 6 ft chord wrap fits within 119 in, but a 15.7 ft half-span skin needs at least one spanwise splice |
| Thin 2024-T3 (0.025 in) | laser-cut | SendCutSend, 0.025 in only, instant pricing to 30 x 44 in | small parts only |
| Parts over 119 x 47 in | home router (Avid PRO4896, stage 4) or a full-service shop (not contacted) | | 4 x 8 ft bed; or splice to fit |
| Rib, frame and stringer flanges | hand or press forming on routed form blocks; long bends at a brake service | form blocks routed from HDU or MDF; brake service not priced | 2024-T3 needs larger bend radii than the 5052 and mild steel that brake services are set up for |
| Fittings, bellcranks, hinge brackets | CNC-machined | Xometry, Protolabs (instant quote by upload; not run) | heat-treated fittings to a service with certs |
| Cowl, radiator duct, tips, fin cap, fillets, gear-door fairings | room-temperature infusion in glass/epoxy molds from HDU plugs | plug board: Precision Board PBLT-15, $62.63 for 0.5 x 20 x 60 in (Interstate) | 65-70 ft2 of mold surface |
| Small molds, drill guides, jigs | printed | Xometry FDM to 24 x 36 x 36 in; Additive Plus FGF to 2 m (both price by upload) | no public price |

**The optional laminar wing skin.** AERO's check puts the biggest single drag
item at the wing's laminar run: from 25% to 40% chord is worth about +6 KTAS and
+24 nm (AER-3867). That needs a smooth bonded or composite skin, a manufacturing
choice. The Aries makes it unusually cheap to tool. Its section is constant
along the span, so one upper and one lower skin mold of about 230 ft2 of mold
surface ($28-83k, E) could make both wings, if the wing has no twist. Nobody has
yet confirmed whether it does. **That skin is load-bearing.** A composite wing
skin is primary structure, and its laminate schedule is a STRUCTURES job. The
metal kit above does not depend on it.

## 3. Tooling, for a small kit run

| Line | Cost (E) | Basis |
|---|---|---|
| CAD and CNC programs (cut files, form-block files) | $10-30k | E; one engineer re-deriving and checking a drawing set from a measured airframe |
| Form blocks and dies, 150-250 unique formed parts | $22-100k | $150-400 per block or die (stage 4) |
| Assembly jigs (wing, fuselage, tail) | $10-30k | E |
| Molds: cowl, radiator duct, tips, fairings, 65-70 ft2 | $8-25k | $120-360 per ft2 of mold surface (stage 4). The HDU price check supports the $15-40 per ft2 plug-material line inside it |
| Retract gear re-derivation: engineering, cycle- and drop-test rigs, test shipsets, job-shop NRE | $189-759k | section 6 (AER-7442); `docs/manufacturing/aries_gear.py` |
| **Total** | **$239-944k** | $50-185k without the gear |
| Option: laminar skin molds, about 230 ft2 | $28-83k | same rate; one set serves both wings only if the wing is untwisted |

**One-off builder against a kit run.** A one-off builder pays no kit tooling.
They pay for their own tools (stage 4's home shop, $20-34k) and 600-1,200 more
hours of cutting, deburring and drilling. That works only once someone has
published the CAD files, and whether that is lawful is a rights question for
Elon. A kit run spreads $239-944k across the airframes. At 10 kits it adds
$24-94k to each, of which the gear is $19-76k ($5-19k without it).

**The crossover, with mold life and learning (AER-5718).** Two corrections to
spreading tooling as tooling / N:

- **Molds wear out.** A room-temperature glass/epoxy production mold gives
  about 25-45 pulls before repair becomes a burden. That figure is a
  practitioner's, and the source is weak. A longer run pulls a new mold off the
  kept plug, at about 72% of the mold line, because the plug is $35-100 of the
  $120-360 per ft2. The form blocks, jigs and CAD are taken to last a 50-kit
  run (E, not sourced).
- **The kit maker learns; the builder does not.** The maker's labour per kit
  falls along a Wright curve. 80% fits hand-labour-heavy work and 90% fits
  punched and formed sheet (Stewart, *Cost Estimator's Reference Manual*). This
  kit is mostly sheet, so 90% is the likelier rate. We take the maker's labour as
  25-40% of the kit price (E; no published kit cost breakdown was found), and we
  read the $100-150k band as the price in a 10-kit run. Every amateur builds
  unit 1, so the builder's hours above do not change.

| Run | Tooling per kit, without the gear (tooling / N) | Without the gear, with mold re-pulls | With the gear, with mold re-pulls | Kit price against a 10-kit run, 80% / 90% learning |
|---|---|---|---|---|
| 10 kits | $5.0-18.5k | $5.0-18.5k | $23.9-94.4k | x1.00 / x1.00 |
| 25 kits | $2.0-7.4k | $2.0-7.4k | $9.6-37.8k | x0.91-0.94 / x0.95-0.97 |
| 50 kits | $1.0-3.7k | $1.1-4.1k | $4.9-19.2k | x0.85-0.91 / x0.92-0.95 |

The kit-price factors apply to the $100-150k band. The gear's $13-36k of
job-shop and bought parts per kit (section 6) is added flat on top, because
the band is anchored on a fixed-gear RV-10. Those parts are bought at a 10-kit
batch price and are not put on the learning curve (E).

Without the gear, tooling falls under 10% of the kit price after **3-20
airframes at 80% learning and 4-20 at 90%**, against 4-19 before AER-5718.
Learning made that change, not mold life. The Aries molds are only $8-25k of the
bill. A second set first appears past 25-45 kits and adds $0.1-0.4k a kit at 50.

**With the gear (AER-7442), the crossover moves to 14-110 airframes at 80%
learning and 13-99 at 90%** (13-84 on tooling / N). The kit price rises to
$113-186k, but the one-time bill rises about fivefold. The gear's one-time
cost is larger than the rest of the tooling at both ends of the band. A run of
10 kits pays $19-76k a kit for the gear alone, and the high end of the band
needs a run of about 100 kits. Section 6 names what would bring it down: the original gear drawings, or a gear
design paid for once and published.

A caution on the kit price: the $100-150k band is anchored on Van's RV-10 price,
which comes from a run of thousands. A 10-kit run would not get that labour
rate, so the band is optimistic for a small run.

## 4. The 95 gallons

**The plan now builds in 95 gal usable (AER-7441, 2026-12-06).** AERO's range
closure (AER-7433, `docs/studies/aries/README.md`, section 6) applies the
cooling and propeller bands to the added fuel. It needs 94.2 gal for 1,000 nm
plus a 45 min reserve at full continuous power on a good radiator duct, on the
8,000 ft engine case, so it closes on 95. That is 19 gal over the standard 76,
or 9.5 gal per wing.

- **Length.** 1.0-1.8 ft more bay per wing. The 1.0-1.25 ft end is the spar
  box below. The 1.4-1.8 ft end is a bay with the original tank's section, if
  the TCDS arm means what we think it does (next bullet). The wing has about
  13.7 ft of span per side outboard of the fuselage (AERO). The original tank
  takes about 4-7 ft of it, so 95 gal fits on either reading. The span is
  fixed, so this adds no ribs and no tooling. It moves the tank-end rib
  outboard. Ribs that were dry become sealed tank ribs with baffle holes. The
  bay gains sealant, longer access-panel runs and perhaps one more baffle.
  Section 1's fuel-system count (25-40 parts) covers it.
- **The TCDS arm reads the other way.** TCDS A11SW (re-read on FAA DRS,
  2026-12-06) puts the datum "100 inches forward of wing leading edge" and the
  "2 wing tanks at +117". So the tank centroid is at 26% of the 65 in chord.
  AERO noticed that this sits forward of our spar box. The box's centroid is
  +123 to +126, at 35-40% chord. We ran the section numbers
  (`docs/manufacturing/aries_tank_section.py`). The section is a NACA 64-series
  thickness form at 12% t/c, a stand-in for the Aries's modified 6-series
  section, with 0-1 in of depth lost to skins and stringers. A bay that reaches
  the leading edge and still has its centroid at 26% must end at 43-45% chord.
  It holds 6.5-7.0 gal per foot, or 5.4 if it runs only from 10% to 40%. So a
  tank further forward holds *less* per foot than the 15-60% box, not more. The
  extension would be longer, not shorter. The arm fits the original tank
  sitting forward of a main spar at about 40-45% chord, in the leading edge.
  That is our inference from one number, not a drawing. Whether the tanks
  were integral or bladders is not known either. Neither reading changes the
  range. The added fuel then sits at about +117 rather than +124, so AERO's
  CG shifts at +117 are the likelier ones.
- **Weight.** 9.5-19 lb empty: 0.5-1.0 lb per added gallon (Raymer eq. 15.53,
  as AERO used, up to our stage 4 rate). Fuel and payload trade as in AERO's
  payload-range table: at the TCDS gross every added gallon is 6 lb of payload
  at full fuel.
- **Hours.** Sealing 1.0-1.8 ft more bay per wing is inside the wing hours, as
  the 90 gal was. It does not move the hours band. It adds sealing sessions,
  not find-and-fix loops, so the 2-4 weeks of tank calendar per wing stand (E).
- **What we can't see.** No drawing shows where the original tank bay ends,
  where the spars sit, or what is outboard of the tank. Without a drawing, the
  1.0-1.8 ft is an envelope, not a tank design. A measured airframe would
  settle it (contact is Bill's call).

**The earlier 90 gal sizing (AER-3868, 2026-10-25), kept for the record.**
AERO's closers need 84.7-86.4 gal usable for 1,000 nm plus 45 minutes at 65%
of take-off power, and 91.8-94.1 gal at full continuous (AER-3867), against 76 gal standard. We planned 90 gal.

- **Volume per foot of bay.** Stage 4 put it at 11 gal per foot of span
  between the spars. A spar box from 15-20% to 55-60% chord, at an average 11%
  of the 65 in chord and 90% usable, holds 7.6-9.8 gal per foot (E). AERO's
  8-9 sits inside that, so stage 4's 11 was high, and this corrects it.
- **Length.** 14 more gallons is 0.7-0.9 ft more bay per wing, or 0.9-1.2 ft for
  the 18 gal AERO's AM-low case needs at full continuous power. The constant
  chord means it is more of the same ribs, with no new tooling.
- **Weight.** 7-14 lb empty (Raymer's 0.5 lb per gal, as AERO used, up to our
  stage 4 rate). Fuel and payload trade as in AERO's payload-range table.
- **What we can't see.** We don't know where the original tank bay ends or what
  sits outboard of it. Without a drawing, the 0.7-1.2 ft is an envelope, not a
  tank design.
- **AERO's range closure (AER-7433, 2026-12-06).** With the cooling and
  propeller bands applied, 90 gal makes 1,000 nm with no reserve at continuous
  power in every corner but the worst (poor radiator duct and propeller
  efficiency 0.75). For a 45 min reserve at full continuous power on a good
  duct, it takes 94.2 gal on the 8,000 ft engine case, so AERO's closing
  configuration is **95 gal usable**: +19 gal, about 1.0-1.8 ft more bay per
  wing, 9.5-19 lb. 90 gal makes it with the reserve at 178-193 KTAS
  (`docs/studies/aries/README.md`, section 6). AERO's question for this
  plan: TCDS A11SW puts the tanks at +117, 26% of the 65 in chord, which is
  forward of the centroid of the 15-60% spar box above (about +122 to +125).
  The original tanks may reach forward of the front spar. If so, the volume
  per foot is higher than 7.6-9.8 gal. (Answered above: a tank centred at 26%
  chord holds less per foot, not more.)

**The tank route (AER-6945, 2026-11-29).** The Aries is the lead candidate
(AER-6906), and its range target rests on these 95 gal (90 when this route
was written). So the tank gets its own
line here instead of being folded into the wing.

- **Route: integral metal wet wing.** The spar webs, the tank-end ribs and the
  wing skins form the tank. Every seam and fastener in the bay is sealed with
  AMS-S-8802 class B polysulfide, for example PR-1422. Use B-2 (2 h work life) for
  the rib and skin sessions, and B-1/2 for fillets and fixes (PPG data sheet). The
  kit parts are the same cut and formed 2024-T3 as the rest of the wing. The bay
  adds only the tank-end ribs, baffles, access-panel doublers and fittings that
  section 1 counts under "Fuel system" (25-40 parts). It is the lightest route.
  Its base weight is already in the stage 4 empty weight, and the 95 gal adds
  9.5-19 lb (above).
- **Skill floor.** Sealing is the one tank skill the builder must own. It is a
  Van's-kit skill, so it does not move the plan's Medium floor. But a leak found
  after closing is a structural repair: open the bay, strip it and reseal. Never
  use a slosh coating as the seal. Slosh coating is a documented failure mode:
  FAA SAIB CE-09-23 (2009) reports coating peeling off and blocking fuel outlets.
- **Hours and calendar.** The labour is inside the wing hours above; it is not
  broken out. Sealing also costs calendar time. The sealant is tack-free in
  under 20 h and reaches 35 Shore A at 48 h (B-2, PPG data sheet at 77 F). It
  holds real pressure only after a week or more. Each find-and-fix loop repeats
  that wait, so we count 2-4 weeks of tank calendar per wing (E).
- **Test basis.** The builder's leak check is about 1 psi with a balloon on the
  vent (Van's practice). That checks for leaks; it does not prove the structure.
  As a ruler, the old certification rule (14 CFR 23.965, pre-Amendment 23-64)
  tests an integral tank at the limit-acceleration fuel pressure together with
  the critical limit structural loads. It adds a 25 h vibration test where the
  sealing method is unproven. An integral tank can only be tested after its wing
  is built, so a failed test lands late in the build. Whether any of this is
  required for an amateur-built Aries is not our ruling.
- **Fuel compatibility.** This is a metal tank, so the resin coupon issue of a
  composite wet wing does not apply. The sealant's data sheet must cover every
  fuel the airplane will burn (100LL, and any unleaded or E10 fuel). We have not
  checked that. Which fuels the airplane must burn is not our ruling.
- **The lower-skill option: discrete welded tanks.** Two 5052-H32 tanks, 0.040
  in, TIG-welded to a drawing by a welding shop, strapped into the same bay.
  Aircraft Spruce sells stock homebuilt tanks at $819-2,067 with 2-3 weeks lead
  time, but none fits this bay. An EAA builder article puts a custom tank at about
  8 h of shop time at about $90/h (both read 2026-11-22). The sheet works out
  at about 33 ft2 and 19 lb per wing tank. That is a 23-29 x 7.2 in box, 4.6-5.9
  ft long, with two baffles (E; 0.56 lb per ft2). With straps and fittings, and
  less the sealant it saves, that is **+30-45 lb empty (E)**. The tank also sits
  inside the spar box with clearance, so the bay grows by about 10% (E). In
  return, each tank is pressure-tested on the bench before it goes in, a leak is
  a tank swap, and sealing leaves the critical path. The Aries' 136-453 lb margin
  over 1,000 lb useful (AERO, AER-6906) can carry that weight. **The plan stays
  integral**, because weight is the currency and sealing is learnable. The welded
  tank is the one-off builder's choice if they would rather buy a tested part
  than learn to seal. Neither tank has been designed. The bay structure and the
  tank loads are STRUCTURES work, and STRUCTURES is paused.

## 5. Is the structure load-bearing work we can't do?

- **The metal kit, as planned:** no laminate. Gauges come from the original
  drawings if the rights route recovers them (Elon, AER-3805). Otherwise they
  come from a measured airframe, and re-deriving gauges for primary structure is
  a STRUCTURES job.
- **The laminar skin option:** yes. It is a load-bearing composite skin, and the
  laminate schedule is a STRUCTURES job.
- **A higher MTOW** for 1,000 lb of payload over 1,000 nm (+160 to +280 lb,
  AER-3867) is a structural re-substantiation. It is not in this plan.
- **The retract gear:** yes. The legs, trunnions and their attach fittings
  carry the landing loads into the wing and fuselage. Section 6 prices the hours, but the
  ground loads and the airframe side of the fittings are STRUCTURES work, and
  STRUCTURES is paused.

## 6. The retract gear, priced (AER-7442)

**Scope and basis.** This section prices re-deriving the Aries' retractable
tricycle gear: the legs, trunnions, retraction kinematics, actuation, up- and
down-locks, emergency extension and doors. It splits the cost into a one-time
bill for the kit maker and a per-kit cost. Every number is our estimate (E)
unless a source is named, and public pages were read on 2026-12-06. Nobody was
contacted. The gear's **mass is not re-booked**: the Aries was built as a
retract, so the gear is already in the factory empty weight. Script:
`docs/manufacturing/aries_gear.py`; `build_plans.py` takes its totals into
section 3.

**No instant quote was run, and this is why.** An instant quote needs a CAD
file, and no gear part has one yet. Drawing the parts is the engineering
priced below. Xometry's "Get an Instant Quote" button also leads to a login
page, so even a stand-in part would need an account. We have not opened one.
Machining is therefore costed as hours times a published 2026 rate band:
3-axis $35-80/h, 4-axis $60-125/h, lathe $35-85/h (jiga.io, "Custom CNC
machining costs 2026", 2026-06-05). It is cross-checked against dated listings
for used certified gear parts. Running real quotes needs the drawings first,
then an account (Bill's go-ahead).

### 6.1 One-time: engineering

**Rate: $120-165 an hour, loaded (E).** Two bases agree. BLS gives a median
aerospace-engineer wage of $134,960, or $64.89 an hour, in May 2025. Times
1.85-2.5 for overhead, benefits and profit (E), that is $120-162. Gudmundsson's
GA cost model uses $92 an hour in 2012 dollars, about $129 today at a CPI
factor of 1.4 (E).

**Hours: 1,260-3,630 (E, built up by task).** The low end assumes the gear
geometry comes from the original drawings or a measured airframe, so the
kinematics are copied and re-substantiated. The high end assumes they are
re-derived from photographs and published dimensions. The shock struts are
designed in both cases, not adapted.

| Task | Hours (E) |
|---|---|
| Requirements and ground loads: load cases, gear geometry against the airframe (track, tip-back, turnover), retracted envelope in the fuselage under the rear seat, and the nose bay | 80-200 |
| Retraction kinematics: main and nose linkages, over-centre locks, clearances, mechanism CAD | 120-300 |
| Legs: two main and one nose shock strut (oleo or trailing link), sized and detailed | 150-400 |
| Trunnions, attach fittings and their stress (with STRUCTURES for the airframe side) | 120-300 |
| Actuation: bought hydraulic power pack, cylinders, plumbing, electrical | 80-200 |
| Up- and down-locks, position indication, squat switch, gear warning | 80-200 |
| Emergency extension: free-fall with assist, or hand pump | 60-150 |
| Gear doors and their linkages | 60-160 |
| Drawings: about 25-35 unique parts at 4-8 h each, with materials, heat-treat and NDT callouts | 120-280 |
| Kit manual section: installation, rigging, adjustment, ground-test procedure | 80-200 |
| Test programme: rig design, test plan, running the cycle and drop tests, report | 150-400 |
| Subtotal | 1,100-2,790 |
| Rework after the first rig results, +15-30% | |
| **Total** | **1,260-3,630** |

That is **$151-599k of engineering**. As an upper bracket, Gudmundsson's GA
engineering-hours relation gives 46,200-53,400 hours for the whole Aries
airframe as a clean-sheet certificated programme. Our inputs are 1,000-1,200
lb of structure, 200 KTAS and 10 aircraft (E). The gear's share of that by
weight (about 230 lb, Torenbeek, AER-6920) is about 10,200-10,600 hours. A
re-derivation from a flying configuration, with no certification, should sit
well under that, and the build-up lands at 12-36% of it. The relation bounds
the build-up. It does not confirm it.

### 6.2 One-time: test rigs, test sets and job-shop set-up

| Line | Cost (E) |
|---|---|
| Cycle-test rig: frame at the real attach geometry, power, airload springs or cylinders, cycle counter and lock-state logging | $8-25k |
| Drop-test rig: guided carriage, drop weight to the main-gear static load, 15.5 in drop height, load cell and accelerometer logging | $12-35k |
| Job-shop NRE: CAM programs, fixtures and weld jigs for 25-35 unique parts at $200-800 each | $5-28k |
| Test shipsets consumed: one, or two if the first fails, at the per-kit cost below | $13-72k |

**Why a drop rig as well as a cycle rig.** The issue asked for a cycle-test
rig. A re-derived shock strut also has to be shown to absorb a landing, and
that is a drop test. As a ruler, the old certification rule drops the gear
from h = 3.6 (W/S)^0.5 inches, at least 9.2 and at most 18.7 (14 CFR
23.725(a), 1-1-10 edition). At 3,150 lb on 170 ft2 that is 15.5 in. The
retraction mechanism is proved by operation tests (23.729). Whether any of
this is required for an amateur-built Aries is not our ruling. These are the
tests a kit maker would want before selling the gear.

**The one-time total is $189-759k**: engineering plus the lines above. It goes
into section 3's tooling and moves the crossover to 14-110 airframes.

### 6.3 Per kit: job-shop and bought parts

Batch of 10, with the set-up costs paid once above. Hydraulic actuation is
chosen because the power pack is a bought part with a public price. An
electric gear was not priced.

| Part | Qty | Each | Basis |
|---|---|---|---|
| Main trunnions, 4130 or 7075 billet, 4-axis | 2 | $450-1,600 | 4-8 h at $60-125/h, billet $80-250, heat-treat and NDT share $100-300 (E) |
| Nose trunnion and steering fitting | 1 | $350-1,200 | as above, smaller (E) |
| Other machined fittings: axles, pivots, bushings, lock hooks, bellcranks, actuator ends | 5-9 | $120-500 | 1-3 h at $35-85/h, material, anodise or plate (E). Section 1 counts 8-12 machined gear parts |
| Main shock struts, made to drawing | 2 | $1,500-4,000 | 10-25 h of machining, seals, chrome or heat-treat (E). Used Piper Arrow mains list at $2,000 each and Malibu mains at $3,500 each ([Barnstormers](https://www.barnstormers.com/category-21287-Piper-Parts--Landing-Gear.html), posted 2026-11-25) |
| Nose shock strut, made to drawing | 1 | $1,200-3,500 | E. A used PA-28R nose strut lists at $1,595 (posted 2026-11-09) and a PA-32R at $1,995 (posted 2026-11-18), same page |
| Welded links: drag and side braces, torque links, retract links, 4130, normalised | 6-10 | $150-450 | 2-4 h of TIG at about $90/h plus tube (EAA builder article, read 2026-11-22) |
| Hydraulic power pack, bought new | 1 | $3,685-3,800 | Prestolite HYC5005 $3,685 (Piper; backordered); HYC5006 and HYC5001 $3,795 and $3,800 (Cessna 210; out of stock) ([Aircraft Spruce](https://www.aircraftspruce.com/catalog/appages/prestolite-hydraulic-powerpack.php)) |
| Actuating cylinders, made to drawing or industrial | 3 | $400-1,500 | E. An exchange Piper PA-34 gear cylinder lists at CAD 5,383 ([Aircraft Spruce Canada](https://www.aircraftspruce.ca/catalog/lgpages/piper-actuator-558-010.php)), so certified-fleet cylinders are not the low end |
| Locks, position switches, squat switch, warning | 1 set | $400-1,500 | E; not price-checked |
| Emergency extension: free-fall valve and assist springs, or hand pump | 1 set | $300-1,200 | E; not price-checked |
| **Total per kit** | | **$13-36k** | |

Wheels and brakes stay on the bought list (section 1), so they are not in
this total. The used listings are a floor check, not a route for a kit run.
A part made new to drawing in a batch of 10 should not cost less than a used
certified part of the same job, and the low ends above sit near that floor.

### 6.4 Does anyone sell a retract system for a manned kit? Re-checked

AER-6920 said no, on one search on 2026-11-29. Two more searches and the
vendor pages on 2026-12-06 leave the answer unchanged for a new, standalone
system at 3,150 lb. What turned up:

- **Marc Ingegno** (Italy) makes gear, wheels and brakes for light and
  ultralight aircraft, and "out of series" designs for customers. Its home page
  says it makes "mechanical parts for UAVs with MTOW up to 2000 kg". Its
  main-gear catalogue lists 11 items, all for named airframes (Asso X-Ray,
  Sky Ranger, Zenair 701, Kitfox and others), with no retractable unit, rating
  or price shown. A search summary credits it with retractable UAV gear. Its
  own pages do not say so, so we do not count it.
- **Aero Telemetry** sells hydraulic UAV gear for "Unmanned Air Vehicles up to
  2200 lbs (1000Kg)", 30 lb a main leg and 30 lb for the nose, with 2,000 psi
  actuators. It is unmanned only, and the price is on request. (AER-6920 read a
  different Aero Telemetry page: about 3,000 lb, 20 lb a main, 1,000 psi.)
- **ASTM work item WK98338**, "New Specification for Light Sport Category
  Aircraft Retractable Landing Gear Systems", appeared in the search results.
  Its page returned 403, so we know only the title. A standard in work is a
  sign that a supplier market may form for light-sport retracts. It is not a
  product, and it would not reach 3,150 lb.
- **Kit-specific retracts** still come inside their own kits. The Sonex
  SubSonex kit includes pneumatic retractable gear (Sonex page, read
  2026-12-06); the Velocity RG is another (Wikipedia).
- **Used certified retract parts are sold openly.** Barnstormers listed Piper
  Arrow and Malibu main gears, PA-28R and PA-32R nose struts and a Piper main
  trunnion in November 2026, at $1,595-3,500 a part (the trunnion at $2,698; the rest in the table above). That is a
  real market, but for used parts sized to other airplanes, not a system for a
  kit.

So the claim stands, with a sharper wording. Nobody we found sells a new
retract system for a manned kit of this weight. The nearest new hardware is
UAV gear of up to 2,200 lb, and the nearest manned hardware is used
certified-fleet parts.

### 6.5 The donor route: used certified gear

A builder can reuse gear whose design someone else has already paid for. At
quantity 1 that is usually the cheapest way to get a fatigue-critical part.
Used Piper parts cost about **$10-16k a set (E)**: two mains at $2,000-3,500
each, a nose strut at $1,595-1,995, $1,000-3,000 of inspection, NDT and
overhaul (E), and a new power pack at $3,685-3,800. The engineering does not go
away. The strut and actuator design drops out, but the loads, the kinematics
in the Aries' fuselage bay under the rear seat, the attach fittings, the locks, the
emergency extension and the tests stay: **500-1,400 hours, $60-231k (E)**. A
donor's rated gross weight and wheel well must also suit a 3,150 lb Aries.
The Arrow is a lighter airplane than the Aries, and the PA-32R and Malibu are
heavier (we have not re-read their TCDS for this). Supply is used parts, so
this suits a one-off or a few kits, not a 50-kit run. Whether used certified
parts suit an amateur-built airplane is not our ruling.

### 6.6 The one-off builder: what has to be published first

The one-off column is not buildable until someone pays the one-time
engineering and publishes the result. A single builder carrying $151-599k of
engineering is not a realistic plan. To make the gear buildable from files, it
needs:

1. **A drawing set for every gear part.** Legs, trunnions, links, locks,
   emergency extension and doors, with materials, heat-treat, plating and NDT
   callouts. A STEP file for each machined part, so it can be uploaded to an
   instant-quote service.
2. **The installation drawings.** Where the gear attaches to the wing and
   fuselage, the bay under the rear seat that the mains retract into, and the reinforcement there. These are STRUCTURES drawings,
   and they depend on the airframe drawings (Elon's rights route) or a measured
   airframe.
3. **A bought-parts list with part numbers.** Power pack, cylinders, switches,
   squat switch, warning, wheels and brakes.
4. **Rigging and ground-test procedures with pass/fail criteria.** Retraction
   on jacks, lock engagement, emergency extension, and the warning and squat
   switch logic.
5. **The evidence.** Cycle-test and drop-test reports from the rigs above, so
   the builder is not the first person to land on the design.
6. **Job-shop packages.** Per-part notes on which shop class makes each part
   (CNC, heat-treat with certs, welding), so a builder can order without a
   shop of their own.
7. **The right to publish all of this.** If the gear is copied from the
   original Bellanca drawings, publishing it is a rights question for Elon,
   not our ruling.

Until that set exists, the builder's skill floor for the gear is not a
builder skill at all: it is design engineering and testing. Once it exists,
the floor is Medium: ordering parts from files, plus fitting, rigging and
plumbing a hydraulic system. Welding and heat treatment stay with the shops.

## What would replace these estimates

- The Aries drawings, through the TC-holder route (Elon). They would replace
  every part count above with a count off the drawing tree. They would also
  move the gear engineering to the low end of section 6.1.
- One measured airframe (contact is Bill's call). It would settle the wing
  twist, the tank-bay boundaries, the tail geometry and the gear geometry.
- Instant quotes for the gear parts, once they are drawn. That needs an
  account on Xometry or a peer (Bill's go-ahead).
