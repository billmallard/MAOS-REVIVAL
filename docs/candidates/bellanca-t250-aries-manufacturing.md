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
| Tooling | $50-185k (E) | builder's own tools, $20-34k (stage 4 home shop) |
| Kit-run crossover | tooling under 10% of a $100-150k kit after 3-20 airframes at 80% learning, 4-20 at 90% (section 3) | not applicable |
| Builder hours, at the pace of a maker's figure | 2,500-3,500 (E, stage 4) | 3,500-5,000 (E, stage 4) |
| Builder hours, first-time builder | 3,750-10,500 (E) | 5,250-15,000 (E) |
| Empty weight | 1,780-2,000 lb before engine credit; 1,690-1,940 lb with it (stage 4), plus 9.5-19 lb for 95 gal | same |
| Skill floor | Medium: Van's-level riveting, countersinking or dimpling to laminar-wing quality, tank sealing | Medium-high: fitting and final-drilling without matched holes |
| Retract gear | re-derived by the kit maker: engineering and a cycle-test rig as tooling, job-shop legs, trunnions and actuators per kit; not yet priced (section 1) | needs a published, tested gear design, which nobody has yet; re-deriving it is engineering work, not builder skill |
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
compound curves and no stretch-forming.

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
cycle-test rig. They are not a catalogue line. Hours and cost: not yet priced
(MANUFACTURING). The part counts in section 1 still count the gear assembly;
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
largest open item in this plan.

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
| **Total** | **$50-185k** | |
| Option: laminar skin molds, about 230 ft2 | $28-83k | same rate; one set serves both wings only if the wing is untwisted |

**One-off builder against a kit run.** A one-off builder pays no kit tooling.
They pay for their own tools (stage 4's home shop, $20-34k) and 600-1,200 more
hours of cutting, deburring and drilling. That works only once someone has
published the CAD files, and whether that is lawful is a rights question for
Elon. A kit run spreads $50-185k across the airframes. At 10 kits it adds
$5-19k to each.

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

| Run | Tooling per kit, before (tooling / N) | Tooling per kit, after (with mold re-pulls) | Kit price against a 10-kit run, 80% / 90% learning |
|---|---|---|---|
| 10 kits | $5.0-18.5k | $5.0-18.5k | x1.00 / x1.00 |
| 25 kits | $2.0-7.4k | $2.0-7.4k | x0.91-0.94 / x0.95-0.97 |
| 50 kits | $1.0-3.7k | $1.1-4.1k | x0.85-0.91 / x0.92-0.95 |

Tooling falls under 10% of the kit price after **3-20 airframes at 80%
learning and 4-20 at 90%**, against 4-19 before. Learning makes the change, not
mold life. The Aries molds are only $8-25k of the bill. A second set first
appears past 25-45 kits and adds $0.1-0.4k a kit at 50. A caution on the kit price: the $100-150k
band is anchored on Van's RV-10 price, which comes from a run of thousands. A
10-kit run would not get that labour rate, so the band is optimistic for a small
run.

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
  configuration is **95 gal usable**: +19 gal, about 1.0-1.25 ft more bay per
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

## What would replace these estimates

- The Aries drawings, through the TC-holder route (Elon). They would replace
  every part count above with a count off the drawing tree.
- One measured airframe (contact is Bill's call). It would settle the wing
  twist, the tank-bay boundaries and the tail geometry.
- A gear-leg source and its price.
