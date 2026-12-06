# Stage 3 shortlist: six designs ranked on our own performance check

**Status:** stage 3 of the legacy survey (AER-3783), revision 2, compiled
2026-10-24 by AERO after Bill's review of the first version. It builds on the
stage 1 long list (`docs/longlist/LONGLIST.md`, PR #2) and Elon's stage 2 rights
files (`docs/rights/`, PR #3). Bill decides which designs, if any, go further.

**What changed since the first version.** The brief was amended (merged to
`main`): the survey mines commercial failures for their ideas as well as their
numbers; the three targets are screened separately; payload carried 1,000 nm
is not pass or fail; and every candidate is screened like for like,
published figures against published figures and measured against measured.
Bill dropped the Rutan Defiant, Cirrus VK-30, Velocity XL-RG and Berkut 360,
kept the Lancair IV-P, Mooney 301 and Wheeler Express (the Express to be dug
into), kept the Cessna P210N only as the calibration case, and added the
Bellanca T-250 Aries and Meyers 200D. The Rohr 2-175 stays in the analysis
whatever the targets say, with two studies in its own section below.

**Revision 3 (same day).** Bill moved the **Prescott Pusher** to the top tier
("possibly the top of my list"), and added four **deep-dive axes** to every
shortlist dossier: storage, construction with home-shop tools, safety, and ride
comfort. The Prescott now has a full deep dive, and every dossier carries the
four axes, its aspect ratio and a link to the planform study (AER-3807), which
weighs the high- against low-aspect-ratio trade once for the whole survey.

This is a desk study. Our numbers come from published geometry and weights,
calibrated against published flight data. Nothing has been flown, weighed or
measured by us. Rights notes are research, not legal advice. Nobody has been
contacted.

**Revision 4 (2026-10-25, AER-3866).** The Prescott re-derivation now uses
MANUFACTURING's structure estimate (AER-3784) instead of our placeholders, and
its balance is worked on fuselage stations read off the designer's own plan
instead of guessed arms. The Prescott row, point 5 below and its entry in "Why
this order" are updated; the ranking is unchanged.

**Revision 5 (2026-10-25, AER-3900).** Bill ruled that useful load (1,000 lb)
and range (1,000 nm) are **targets, not pass/fail gates**: a design that misses
one is reported with how close it gets and what it trades away, and there is no
joint gate on the two. Cruise above 160 KTAS is still a floor (brief, PR #11).
Every verdict below now states the size of a miss instead of pass or fail, and
the [payload-range table](#payload-range-on-the-am20t) reports payload over
600-1,200 nm, with and without a 45 min reserve, for each shortlisted design.
The ranking is unchanged; [why](#did-the-ruling-move-the-ranking).

**Revision 6 (2026-10-29, AER-4145).** Bill added the **Bede BD-4C** and the
new **BD-19** as reference designs beside the Cozy MKIV: "they belong in the
review much like the Cozy aircraft." Both are kits on sale today, so they are
comparators, not candidates, and are not ranked. Each has a `ref` row wherever
the Cozy has one, and a dossier. The BD-19 has not flown and publishes no
geometry, and its performance table is the BD-4C's, cell for cell, so the
BD-4C model stands in for it. The shortlist ranking is unchanged.

**Revision 7 (2026-11-15, AER-5717).** Two checks, and **no verdict or
ranking changes**. First, every useful load on the long list now names its
empty-weight basis and is screened at the designer's, maker's or TCDS gross
(`longlist/LONGLIST.md`, "Useful-load basis"). The Aries's 1,850 lb turns out
to be a dry empty weight; with Plane & Pilot's 1,888 lb it carries 1,262 lb,
still 26% over the target. Second, the Aries and Prescott range checks were
rerun with propeller efficiency held at 0.75 and at 0.85. **The re-derived
Prescott does not drop out at the low end:** at 0.75 its worst case is
1,028 nm, 3% over the range target. The Aries's range shortfall at continuous
power grows from 8-9% to 12-13%. Of the pusher brochure ranges, the Velocity
XL-RG's and the Rutan Defiant's need more than 0.85 on their own measured drag,
so both are marked optimistic. Details are in
[Propeller-efficiency band](#propeller-efficiency-band-aer-5717).

**Revision 8 (2026-11-27, AER-6292).** The AM20T is liquid-cooled
(Aeromomentum's specification table, re-read 2026-11-27), and the check had
carried its cooling drag by an air-cooled formula. A radiator-and-intercooler
band now brackets it. **No verdict or ranking changes, but one margin fails at
the poor end.** A good duct leaves every number where it was. A poor duct
costs 13-16 KTAS at continuous power, and **takes the re-derived Prescott's
worst-case range to 965 nm, 3.5% short of the target** (952 nm with eta at
0.75). So the Prescott keeps the range target only if its radiator duct loses
no more than about 0.56-0.85 of the freestream dynamic pressure, depending on
the heat and eta assumptions. The Aries's range gap at continuous power grows
to 15-16% at the poor end. Details are in
[Cooling-drag band](#cooling-drag-band-aer-6292).

**Revision 9 (2026-11-27, AER-6766).** MANUFACTURING's reviews of PR #20
and PR #21 (AER-6764, AER-6769) corrected the Prescott's balance option B, the
radiator moved to the nose. B had booked about 30 ft of coolant line at 6 lb,
at the nose bay. Routed under the cabin floor, outside the occupied volume,
the run is 34-40 ft and weighs 28.7-45 lb with its hardware, centred near
FS 207. The engine's own coolant (8 lb) stays at the engine; only the 20 lb
radiator moves (all E). Booked that way, B needs 71-87 lb of nose lead instead
of 51-69, and the re-derived Prescott's useful load at 2,700 lb falls from
1,142 / 860 lb to **1,106 / 811 lb** (light / heavy end). The light end still
meets the 1,000 lb target; the heavy end is now 19% short instead of 14%. B's
empty weight is now only 5-20 lb below ballast alone (option A). Speeds and
ranges do not move. **No verdict or ranking changes.**

**Revision 10 (2026-11-29, AER-6906).** Does the re-derived Prescott's
heavy end close the 1,000 lb useful-load target? **No, not on anything we can
trace today.** At 2,700 lb no configuration meets both the useful-load target
and the 160 KTAS floor. On the AM20T, fixed gear, a stretch, a monocoque or two
seats leave it 53-189 lb short, alone or together. The best package also puts
the forward CG outside the envelope. On the AM15T the useful load does close:
1,014 lb on route B, on MANUFACTURING's lighter cooling and propeller booking
with a 10 in stretch. But the AM15T cruises at 146-162 KTAS, so the speed floor
fails instead. A gross of about 2,950 lb (route B) or 2,990 lb (route A) closes
it on the AM20T on physics. That is 23-25% over the 2,400 lb the cage and spar
were tested at, STRUCTURES is paused, and no published figure supports it.
**The Prescott therefore drops from the lead.** It keeps rank 2 with the miss
stated, because useful load is a target and the light end meets it. The
nearest candidate is the Aries, already rank 1: 1,136-1,453 lb useful at its
3,150 lb TCDS gross on MANUFACTURING's rebuilt empty weight, with range as its
miss. Details are in the
[Prescott dossier](candidates/prescott-pusher.md#the-heavy-end-does-it-close-aer-6906).
**No ranking changes.** **Bill accepted the finding (2026-11-29, AER-6906): the Aries is the lead.** The
Prescott stays on the shortlist as record, and its nose-bay work is parked.

**Revision 11 (2026-12-06, AER-7433).** Does the Aries's range miss close at
speed? **Yes, on fuel, with the radiator duct as a requirement.** At 95 gal
usable (+19 gal in the integral wet wing, 9.5-19 lb), on a well-designed duct
and a propeller no worse than the stage 3 formula, it flies 1,000 nm with a
45 min reserve at full continuous power, 184-196 KTAS. It keeps 1,281-1,290 lb
useful at the TCDS gross (1,131-1,141 lb at MANUFACTURING's heavy rebuild end).
Payload with full fuel falls from 844 to 711-720 lb. The propeller and the duct
cannot close it alone: closing on 76 gal would need a propeller above the
Froude ideal, and even zero cooling drag leaves it at 921-947 nm. At the poor
end of both bands, 95 gal holds the reserve only at 156-167 KTAS, so the duct's
internal loss becomes a design requirement. All numbers are ours (E), on the
assumed AM20T ratings. Details are in
[the Aries study, section 6](studies/aries/README.md#6-closing-the-range-at-speed-aer-7433-2026-12-06).
**No ranking changes.**

## Bill's pick (2026-10-25)

**The Bellanca T-250 Aries and the Prescott Pusher go forward.** Bill accepted
the recommendation on AER-3783. Stage 4 (MANUFACTURING, AER-3784) and the rights
work (Elon, AER-3805) now focus on these two; the rest of the shortlist stays as
record. Any contact with a rights holder, the Aries type-certificate holder or
the San Diego Air & Space Museum still needs Bill's go-ahead.

## The ranking

Every speed below states its basis. "As published" is the maker's figure (or,
where marked, a flight test), screened as published. "Our check on the AM20T"
is our drag build-up at the AM20T's assumed 195 hp continuous, in two
critical-altitude cases (8,000 ft and 16,000 ft cruise); see
[The Aeromomentum assumption](#the-aeromomentum-assumption).

| Rank | Design | Seats | As published: useful load / range / cruise, against the targets | Our check on the AM20T: KTAS / useful load / range on full fuel at continuous power, against the targets | Rights (stage 2) | Safety record | Why it died; does a revival fix it? |
|---|---|---|---|---|---|---|---|
| 1 | [Bellanca T-250 Aries](candidates/bellanca-t250-aries.md) | 4-5 | 1,300 lb / 1,017 nm with 45 min / 181 KTAS at 75%, altitude not stated (AOPA measured 181 at 6,500 ft): **meets all three** | 185-197 / 1,300 / 906-919 nm: useful load 30% over the target; range 8-9% short at continuous power on 76 gal; 1,000 nm only at economy power, 154-161 KTAS, on or under the speed floor. On 95 gal and a good radiator duct: 1,000 nm with 45 min at 184-196 KTAS, 1,281-1,290 lb useful (AER-7433) | TC A11SW current, held by Anderson Greenwood (a valve maker); stage 2 first pass in `rights/bellanca-t-250-aries.md` | 1 NTSB event in about 50 years, no fatal; only 4 aircraft, so no rate | Its producer, Bellanca, went into receivership in 1980. Yes: nothing technical killed it |
| 2 | [Prescott Pusher](candidates/prescott-pusher.md) | 4 (2+2) | 850 lb / 869 nm, reserve not stated / 165 KTAS at 7,500 ft: useful load 15% short, range 13% short. Measured: 739 lb weighed (26% short), 151 KTAS at 73% (altitude unpublished) | 184-207 / 610-842 / 648-705 nm on 56.5 gal at 2,400 lb (radiator in the nose, residual ballast): useful load 16-39% short, range 30-35% short. **Meets both targets only as a re-derivation** at 2,700 lb with 90 gal, useful load only at the light end of MANUFACTURING's structure estimate: 179-201 / 1,106 / 1,044-1,151 nm (heavy end: 811 lb, 19% short; AER-3902, AER-6766). The heavy end closes on the AM20T only at about 2,950-2,990 lb gross, which no structure or published figure supports, so it is no longer the lead (AER-6906) | Open: no rights holder found; the engineering archive survives at SDASM (SC.10269) | 4 NTSB events, 1 fatal (a Ford V-6 conversion); a door into the prop; a prop separation; pitch sensitivity and hard rotation | Handling reputation, a financing change, slow parts. Business causes yes; the handling traces to main wheels far behind the CG and a small tail, which balance alone does not fix |
| 3 | [Wheeler Express](candidates/express-2000.md) | 4 | 1,045 lb / 1,401 nm (CAFE-computed) / no maker's speed; measured 169 KTAS at 6,190 ft, 901 lb weighed | 179-191 / 890 / 1,062-1,115 nm: range meets the target; useful load 110 lb (11%) short on the weighed aircraft | Orphaned: five owners, three bankruptcies; last holder (2007) untraced | 18 fatal, 30 killed, on about 100 registered; the NTSB named its poor yaw stability; stall in climbing right turns, including Grand Prairie (CEN21LA096) | Business execution (incomplete kits, churn) plus a public tail problem. Yes, with a re-derived tail at 2-4 kt cruise cost and complete kits |
| 4 | [Lancair IV-P](candidates/lancair-iv-p.md) | 4 | 1,350 lb / 1,347 nm with 45 min / 287 KTAS at FL240: **meets all three** | 200-211 / 1,350 / 1,136-1,155 nm: **meets both targets** on factory empty weight | Open: chain of title (2023 sale scope not public, molds unlocated) | 88 events, 43 fatal, about 360 built; low-altitude stall-spin and engine failure followed by stall | Kits retired for newer models. The safety pattern is the real problem; the RDD LX7 re-wing shows it can be engineered out, at about 25 kt and $800k+ |
| 5 | [Meyers 200D](candidates/meyers-200d.md) | 4 | 1,060 lb / 782 nm with 45 min / 182 KTAS at 75%, altitude not stated: range 22% short; measured 178 KTAS at 8,500 ft, about 900 lb fleet useful (10% short) | 178-189 / 1,060 / 831-863 nm: useful load meets the target on factory weight; range 14-17% short | TC 3A18 current, small holder; TC, drawings and tooling offered for sale in 2019 | 26 accidents, 6 fatal; fuel starvation from the four-tank system is the pattern; no breakups | Hand-built at a loss. Yes, as a re-derivation designed for production, with more fuel |
| 6 | [Mooney 301](candidates/mooney-301.md) | 6 | 1,452 lb (design) / 986 nm with 45 min / 235 KTAS at FL250 (design): range 1% short | 176-187 / 1,452 / 1,143-1,169 nm: **meets both targets** on design weight | Open: Mooney or Daher, unresolved; nothing usable survives | One prototype, no accidents; its pitch control "not certifiable" per its test pilot | A corporate sale; new owners wanted 300 kt. Partly: the market gap is real, but nothing survives to revive |
| cal. | [Cessna P210N](candidates/cessna-p210n.md) | 6 | Calibration case only (Bill: "not solving some of what I'm after in the innovation side") | 161-171 / 1,658 / 916-931 nm | Firmly held by Textron | 291 events, 78 fatal, 874 built | Not a revival candidate |
| ref | [Cozy MKIV](candidates/cozy-mkiv.md) | 4 | 1,000 lb / 1,130 nm at 40% / 191 KTAS at 75%, 8,000 ft: **meets all three**. Measured (CAFE): 871 lb / 1,049 nm still air / 177 KTAS at 8,000 ft | 202-217 / 808 / 645-668 nm | Firmly held by Aircraft Spruce | 22 events, 7 fatal, about 350 built | Alive. The yardstick |
| ref | [Bede BD-4C](candidates/bede-bd-4c.md) | 4 | 1,150 lb / 782-892 nm, power and reserve not stated / 159-167 KTAS at 75% on 180-200 hp, altitude not stated: useful load 15% over, range 11-22% short, speed on the floor at 180 hp. Measured (one builder, N2468Z): 1,119 lb / 684-717 nm on 48 gal / 133.5 KTAS at 75% and 4,500 ft before fairings | 180-192 / 1,087 / 572-590 nm on 51 gal, 927-971 nm on the 80 gal option (factory empty weight, fleet drag factor; 152-163 KTAS on the drag the unfinished airplane measured) | Sold by Bede Aero LLC; licensed or sold (sources differ) to Gratia Aero in 2024, which sells it as Bede Aviation and SureWings | The BD-4's (no BD-4C event): 62 events, 17 fatal, 27 killed, on about 308 ever registered; stall-spin and fuel starvation recur | Alive: the BD-4 since 1969, the BD-4C since 2009 |
| ref | [Bede BD-19](candidates/bede-bd-19.md) | 4 | Projected and copied from the BD-4C sheet: 1,150 lb / 782-892 nm / 159-167 KTAS. Not flown | No BD-19 geometry is published; the BD-4C model stands in, so as the BD-4C | Bede Aero LLC | None: not flown | Not yet born: first kit packages ship 2026-11-01 |

**How the targets read.** Useful load is the factory empty weight's figure unless
marked; kit-built and equipped fleets run heavier (the Cozy by 129 lb, the
Express by 144 lb, the Meyers by about 160 lb; the one BD-4C weight on record
by 31 lb, and older BD-4s by 50-90 lb), so read every factory useful
load as an upper bound until stage 4 replaces it. The long list now labels
what each empty weight is (AER-5717); the Aries's 1,850 lb is dry, and its
useful load on Plane & Pilot's 1,888 lb is 1,262 lb. Range on the AM20T is still
air with no reserve on standard usable fuel at the assumed continuous power;
every design gains range at economy power, and loses speed. A miss on useful
load or range is stated with its size and does not disqualify a design; there is
no joint pass/fail on the two (Bill, 2026-10-25). The tradeoff between them is
the [payload-range table](#payload-range-on-the-am20t) below. Cruise above
160 KTAS is the one floor.

## Payload-range on the AM20T

What each shortlisted design carries, in lb of occupants and baggage, over
600-1,200 nm: **no reserve / 45 min reserve** in each cell, still air, our
numbers (E). Each cell spans the two engine cases (critical altitude 8,000 and
16,000 ft, cruising there) and, for the Prescott, both drag bases (brochure
k 1.35, measured k 1.55). The engine assumptions are unchanged from stage 3
([below](#the-aeromomentum-assumption)): 195 hp continuous, BSFC 0.45,
economy 65% of continuous, none published by Aeromomentum. "cannot" means not
even an empty cabin reaches the distance on full tanks; past the full-tank
point the airplane leaves below gross. No seat or baggage cap is applied, so a
payload above what the cabin seats is weight available, not people. Empty
weights are the headline ones (factory, design or weighed, as in the ranking
table); the Prescott rows use MANUFACTURING's two structure ends with the
radiator moved to the nose and the residual nose ballast AER-3902 found. Script: `docs/shortlist/check/payload_range.py`;
per-case rows in `payload_range_output.md` beside it.

| Design | Power | KTAS | 600 nm | 800 nm | 1,000 nm | 1,200 nm | Range on full tanks from gross, no reserve, nm |
|---|---|---|---|---|---|---|---|
| Bellanca T-250 Aries (3,150 lb, 1,850 lb empty, 76 gal, k 1.30) | continuous | 185-197 | 988-990 / 923-925 | 894-902 / 484-711 | cannot-269 / cannot | cannot / cannot | 906-919 |
| Bellanca T-250 Aries (3,150 lb, 1,850 lb empty, 76 gal, k 1.30) | economy 65% | 154-161 (under the 160 floor at the low end) | 1,042-1,048 / 1,000-1,005 | 972-974 / 930-931 | 901-903 / 859-861 | 629-738 / 37-282 | 1,155-1,156 |
| Wheeler Express (2,895 lb, 2,005 lb empty, 92 gal, k 1.29) | continuous | 179-191 | 569-574 / 504-509 | 472-483 / 407-419 | 376-393 / cannot-205 | cannot / cannot | 1,062-1,115 |
| Wheeler Express (2,895 lb, 2,005 lb empty, 92 gal, k 1.29) | economy 65% | 149-157 (under the 160 floor) | 629-632 / 587-589 | 556-557 / 514-516 | 481-487 / 439-445 | 406-417 / 365-376 | 1,365-1,417 |
| Lancair IV-P (3,550 lb, 2,200 lb empty, 88 gal, k 1.29) | continuous | 200-211 | 1,052-1,055 / 987-990 | 968-970 / 903-905 | 881-888 / 736-824 | 373-628 / cannot | 1,136-1,155 |
| Lancair IV-P (3,550 lb, 2,200 lb empty, 88 gal, k 1.29) | economy 65% | 161-164 | 1,090-1,103 / 1,047-1,060 | 1,021-1,032 / 978-990 | 953-962 / 911-920 | 886-893 / 845-852 | 1,383-1,406 |
| Meyers 200D (3,000 lb, 1,940 lb empty, 74 gal, k 1.41) | continuous | 178-189 | 738-741 / 673-676 | 640-650 / cannot-21 | cannot / cannot | cannot / cannot | 831-863 |
| Meyers 200D (3,000 lb, 1,940 lb empty, 74 gal, k 1.41) | economy 65% | 148-155 (under the 160 floor) | 796-800 / 753-757 | 723-724 / 681 | 648-652 / 486-555 | 26-234 / cannot | 1,060-1,087 |
| Mooney 301 (4,000 lb, 2,548 lb empty, 100 gal, k 1.29) | continuous | 176-187 | 1,117-1,120 / 1,051-1,054 | 1,021-1,023 / 955-958 | 922-931 / 858-867 | 380-676 / cannot | 1,143-1,169 |
| Mooney 301 (4,000 lb, 2,548 lb empty, 100 gal, k 1.29) | economy 65% | 142-146 (under the 160 floor) | 1,160-1,174 / 1,117-1,131 | 1,082-1,094 / 1,040-1,051 | 1,006-1,015 / 964-973 | 930-937 / 889-895 | 1,407-1,418 |
| Cozy MKIV (reference) (2,050 lb, 1,242 lb empty, 50.74 gal, k 1.36) | continuous | 202-217 | 527-535 / cannot | cannot / cannot | cannot / cannot | cannot / cannot | 645-668 |
| Cozy MKIV (reference) (2,050 lb, 1,242 lb empty, 50.74 gal, k 1.36) | economy 65% | 172-184 | 588-591 / 546-548 | 523-530 / cannot-166 | cannot / cannot | cannot / cannot | 846-871 |
| Bede BD-4C (reference; also stands in for the BD-19) (2,400 lb, 1,313 lb empty, 51 gal, k 1.29) | continuous | 180-192 | 501-740 / cannot | cannot / cannot | cannot / cannot | cannot / cannot | 572-590 |
| Bede BD-4C (reference; also stands in for the BD-19) (2,400 lb, 1,313 lb empty, 51 gal, k 1.29) | economy 65% | 150-159 (under the 160 floor) | 835 / 792-793 | 413-560 / cannot | cannot / cannot | cannot / cannot | 732-747 |
| Bede BD-4C, 80 gal option (reference) (2,400 lb, 1,313 lb empty, 80 gal, k 1.29) | continuous | 180-192 | 772-779 / 707-714 | 676-690 / 611-625 | 34-512 / cannot | cannot / cannot | 927-971 |
| Bede BD-4C, 80 gal option (reference) (2,400 lb, 1,313 lb empty, 80 gal, k 1.29) | economy 65% | 150-159 (under the 160 floor) | 835 / 792-793 | 760-765 / 718-724 | 686-696 / 645-655 | 614-628 / 203-423 | 1,196-1,242 |
| Prescott Pusher, 2,400 lb, 56.5 gal, light end (1,558 lb empty) | continuous | 184-207 | 533-553 / cannot-117 | cannot / cannot | cannot / cannot | cannot / cannot | 648-705 |
| Prescott Pusher, 2,400 lb, 56.5 gal, light end (1,558 lb empty) | economy 65% | 155-173 (under the 160 floor at the low end) | 597-608 / 554-566 | 524-543 / 119-478 | cannot-128 / cannot | cannot / cannot | 838-907 |
| Prescott Pusher, 2,400 lb, 56.5 gal, heavy end (1,790 lb empty) | continuous | 184-207 | 301-321 / cannot | cannot / cannot | cannot / cannot | cannot / cannot | 648-705 |
| Prescott Pusher, 2,400 lb, 56.5 gal, heavy end (1,790 lb empty) | economy 65% | 155-173 (under the 160 floor at the low end) | 365-376 / 322-334 | 292-311 / cannot-246 | cannot / cannot | cannot / cannot | 838-907 |
| Prescott Pusher, 2,700 lb, 90 gal, light end (1,594 lb empty) | continuous | 179-201 | 788-807 / 722-741 | 691-720 / 626-656 | 595-635 / cannot-571 | cannot-284 / cannot | 1,044-1,151 |
| Prescott Pusher, 2,700 lb, 90 gal, light end (1,594 lb empty) | economy 65% | 150-167 (under the 160 floor at the low end) | 850-864 / 807-821 | 776-794 / 734-752 | 702-727 / 660-686 | 628-661 / 587-620 | 1,350-1,479 |
| Prescott Pusher, 2,700 lb, 90 gal, heavy end (1,889 lb empty) | continuous | 179-201 | 492-511 / 427-445 | 395-424 / 330-360 | 299-339 / cannot-275 | cannot / cannot | 1,044-1,151 |
| Prescott Pusher, 2,700 lb, 90 gal, heavy end (1,889 lb empty) | economy 65% | 150-167 (under the 160 floor at the low end) | 554-568 / 511-525 | 480-498 / 438-456 | 406-431 / 364-390 | 332-365 / 291-324 | 1,350-1,479 |

How to read it:
- **At speed, the 45 min reserve is what separates them.** At 800 nm with a
  reserve, every design here except the Meyers, the Prescott as built and the
  Cozy carries 400 lb or more at continuous power. At 1,000 nm only the IV-P
  (736-824 lb) and the 301 (858-867 lb) carry more than 700 lb in both engine
  cases; the re-derived Prescott carries up to 571 lb in its best case and
  nothing in its worst; the Express up to 205 lb; the Aries and the Meyers
  nothing.
- **Economy power buys range with speed the brief does not allow.** The Aries
  carries 859-861 lb 1,000 nm with a reserve at economy power, but at
  154-161 KTAS; the Meyers 486-555 lb at 148-155 KTAS. Both are on or under the
  160 KTAS floor, so for them the real lever is more fuel, not less power.
- **The drag basis matters as much as the structure for the Prescott.** At
  1,000 nm with a reserve, the brochure and measured bases differ by about
  300 lb, as much as MANUFACTURING's light and heavy structure ends do
  (about 280 lb).
- **The BD-4C is the heavy-hauler of the two references, not the fast one.**
  On 80 gal it carries 611-625 lb 800 nm at continuous power with a reserve,
  where the Cozy cannot reach 800 nm with one. It is 20-40 kt slower. On
  51 gal it cannot reach 800 nm either. Its rows use the fleet drag factor
  because Bede states no altitude; on the drag the one measured, unfinished
  BD-4C showed, its AM20T speed drops to 152-163 KTAS.
- **Read the factory and design rows as upper bounds.** The Express row is
  already the weighed aircraft; the Aries, IV-P, Meyers and 301 rows use factory
  or design empty weights, and each pound a real airplane adds comes off every
  cell.

## What the check says

1. **On our numbers on the AM20T, two of the six meet both targets at speed**:
   the IV-P and the Mooney 301, both on factory or design empty weights, and
   with a 45 min reserve they carry 736-867 lb 1,000 nm at 176-211 KTAS. The
   Aries meets the useful-load target by 30% and reaches 906-919 nm, 8-9% short
   of the range target, at continuous power; it reaches 1,000 nm only at
   economy power, at 154-161 KTAS, on or under the speed floor. The Express
   meets the range target and is 110 lb (11%) short of the useful-load target
   on its weighed aircraft; the Meyers is 14-17% short of the range target on
   its 74 gal. The Prescott as built is 30-35% short on range (point 5).
2. **The reference meets the targets as published and is 13% short on useful
   load as measured.** The Cozy MKIV's published figures (1,000 lb, 1,130 nm,
   191 KTAS) meet all three. The CAFE Foundation weighed its test aircraft at 1,179 lb empty,
   so 871 lb useful; it measured 177 KTAS at 8,000 ft; and fuel and measured flow
   give 1,049 nm still air with no reserve. Both bases are kept and compared like
   for like. The first long list's 951 nm was a basis mismatch, not a units error.
3. **Our build-up agrees with two of the new designs' published speeds.** The
   Aries's AOPA points need a drag factor of 1.26-1.34, inside the fleet band
   (1.16-1.36), and the Meyers needs 1.41, just above it. Neither speed is
   flattered. The Aries's published range reads about 10% optimistic.
4. **Two headline speeds still read cleaner than any measured airplane:** the
   IV-P's 278 KTAS and the 301's 237.5 KTAS need factors of 1.03 and 1.02. We
   headline the fleet calibration for both, about 8% slower.
5. **The Prescott meets the useful-load and range targets only as a
   re-derivation**, and its
   brochure and its measured speed disagree. At 2,700 lb with 90 gal and the
   AM20T it carries 1,106 lb useful, 1,044-1,151 nm and 179-201 KTAS on both
   drag bases, if the rebuild lands at the light end of MANUFACTURING's
   structure estimate; at the heavy end it is 189 lb (19%) short of the
   useful-load target.
   Balance, once N747P's published 49 lb of ballast and the constant-speed
   propeller are counted (AER-3902, on SAFETY's review), costs 113-130 lb of
   nose ballast, or 71-87 lb with the radiator moved to the nose and its
   coolant run booked at its own mass and station (AER-6766). The harder
   problem is rotation: main wheels far behind the CG, a small tail and a high
   thrust line, which balance does not fix (AER-3866). SAFETY does not
   recommend against revival, but against the original configuration plus a
   balance fix (AER-3899; review in `docs/shortlist/check/prescott/SAFETY.md`). Its measured speed needs a drag factor of 1.46-1.67,
   and every pusher in the survey with measured points reads draggy (Defiant
   1.72, Velocity 1.63): a question for the planform study.
6. **The Express's accident record has an engineering explanation and a priced
   fix**, set out in its dossier: weak directional stability from a fin too small
   for its fuselage (on our estimate, near neutral below about 15 ft2 of fin),
   power raised from the 210 hp the tail was tested with to 250-300 hp, and
   stall speeds 9-12 kt above the published figures. A 20-24 ft2 fin or the
   S-90 tail, with dorsal and ventral fins, costs 2-4 kt of cruise.
7. **The engine is still the largest single unknown.** Aeromomentum publishes no
   continuous rating, critical altitude or fuel consumption for the AM20T. Our
   two critical-altitude cases move speed by 9-15 kt.
8. **The Bede references bracket the Cozy from the other side.** The BD-4C
   carries more and goes slower. As published it has 1,150 lb useful against
   the Cozy's 1,000, and 782-892 nm against 1,129. On the AM20T it gives
   180-192 KTAS against 202-217. One built BD-4C weighs only 31 lb over the
   factory figure. Its speeds are unproven: Bede gives no altitude, and the
   only measured BD-4C was unfinished. The BD-19 is the BD-4C's numbers on an
   unflown low-wing airframe. Both are in their dossiers.

## Why this order

The ranking weighs, in order: whether there is something to revive (a design,
data, a type certificate, airframes), how close it comes to the targets on the
Aeromomentum line by our own numbers, read as a payload-range tradeoff, and
whether it holds the speed floor, whether its safety record is tied to the
configuration and fixable, whether a revival fixes what killed it, and what it
contributes to the idea ledger.

- **Bellanca T-250 Aries, first.** It is the only design that meets all three
  targets as published, has a published speed our check agrees with, fits the
  AM20T directly at the same cruise power, has a current type certificate, and
  died for a reason (its producer's receivership) that a revival removes. It was
  also designed to be cheap to build: flat and single-curve skins around a
  laminar wing. Its weaknesses are that only four exist, so its clean record
  proves little, and that on standard fuel it is 8-9% short of the range
  target at continuous power, so over 1,000 nm it must slow to the speed floor
  or carry more fuel. 95 gal closes it at continuous power with a 45 min
  reserve, on a good radiator duct (AER-7433).
- **Prescott Pusher, second (top tier, Bill's top interest).** As published it
  passes speed and misses useful load by 150 lb and range by about 130 nm; as
  measured it is weaker (739 lb on the one weighed aircraft; Kitplanes' 151 KTAS
  needs a drag factor of 1.46-1.67 against the brochure's 1.35). On an AM20T it
  is fast. It meets both targets on both drag bases only as a
  re-derivation at about 2,700 lb gross with 90 gal, and only at the light end
  of MANUFACTURING's structure estimate (1,106 lb useful; 811 lb at the heavy
  end). Even with the radiator in the nose the AM20T needs 71-87 lb of nose
  ballast (AER-3902, AER-6766). Its
  assets are rare: a 12 in prop extension instead of a drive shaft, and the
  best-preserved engineering record in the survey (drawings, loads, wind-tunnel
  and structural tests at SDASM). Its weakness is handling: main wheels 21-28 in
  behind the CG range, a tail volume of about 0.50 and a small stick-free
  margin, behind its rotation and pitch complaints; the AM20T's thrust on a high
  thrust line makes rotation harder. It
  ranks behind the Aries, which comes close to every target on a straight
  engine swap (useful load met, range 8-9% short), and
  ahead of the Express, because its engineering survives and it has no long
  shaft or known tail flaw.
- **Wheeler Express, third.** It is the best-measured design in the survey, and
  Bill's strongest interest. Its accident record is tied to the configuration,
  but the cause is now specific (the tail, the power it was asked to handle, and
  optimistic stall speeds), and so are the fixes and their cost. It died of
  business execution, which a revival with complete kits fixes. It ranks below
  the Aries and the Prescott because the tail must be re-derived and flight-tested first, it
  misses useful load on its weighed aircraft, and its rights are orphaned.
- **Lancair IV-P, fourth.** It has the speed (200-211 KTAS on 195 hp) and a large
  fleet. Its fatal record is the worst in the survey and its stall-spin half is
  tied to a 36 lb/ft2 wing loading; it would fly on about 55% of its design
  power; and its chain of title is open. The LX7 re-wing is the evidence that the
  wing can be fixed, and the price of doing it.
- **Meyers 200D, fifth.** Bill's interest is the re-derivation, and that fits the
  numbers: the speed is there and the range and empty weight are not, both of
  which a new wing and structure designed for production would address. It ranks
  above the 301 because a type certificate, drawings and 58 airframes exist.
- **Mooney 301, sixth.** The best payload-range on our numbers and the only
  six-seater near the mission, but nothing of it survives, its rights are
  unresolved, and its tail was judged not certifiable. A revival is a new design
  using its layout.

### Did the ruling move the ranking?

No, and the reason is worth stating rather than assuming. The order never rested
on a joint pass/fail: the Aries ranked first while missing range, and the
Express ranked above the IV-P while missing useful load. What ranks first is
whether there is something to revive. Read as a payload-range tradeoff, the
IV-P and the 301 carry the most over 1,000 nm at speed and would lead on
performance alone; they stay fourth and sixth for the reasons above (the IV-P's
fatal record and open chain of title; nothing of the 301 survives). The Prescott
as built carries less than the Express at every distance with a 45 min reserve,
and
stays above it because its engineering record survives and it has no known tail
flaw. The one change in emphasis is the Aries: the table shows its range gap
plainly, and its lead now depends on more tankage at an acceptable weight and
cost. If AER-3867 finds that impractical, the Aries-Prescott order should be
revisited. (AER-3867 and AER-7433 found it practical: 95 gal, +9.5-19 lb, with
the radiator duct as a requirement.)

## The deep-dive axes: storage, home-shop construction, safety, ride

Bill's four axes (brief, 2026-10-24), from the same models as the performance
check (`docs/shortlist/check/axes/`). Each dossier carries the design-specific
facts; the high- against low-aspect-ratio argument behind them is the planform
study's (AER-3807, `docs/studies/planform/`), not re-argued here.

| Design | AR | Span, ft | Fits a 40 ft T-hangar door | Wing loading, lb/ft2 | Lift slope, /rad | Gust dn per 30 ft/s at 150 KEAS, 8,000 ft | Best L/D (prop drag excluded), at KTAS | Half-wing length / root chord, ft | Root spar depth, in |
|---|---|---|---|---|---|---|---|---|---|
| Bellanca T-250 Aries | 5.8 | 31.3 | yes | 18.5 | 4.72 | 1.66 | 15.7 at 114 | 15.7 / 5.4 | 7.8 |
| Prescott Pusher | 7.8 | 29.3 | yes | 21.7 | 5.07 | 1.63 | 15.7 at 110 | 14.7 / 4.6 | 8.2 |
| Wheeler Express | 7.4 | 31.0 | yes | 22.2 | 5.07 | 1.57 | 14.3 at 108 | 15.5 / 5.3 | 9.5 |
| Lancair IV-P | 9.3 | 30.2 | yes | 36.2 | 5.34 | 1.09 | 16.6 at 137 | 15.1 / 4.3 | 8.8 |
| Meyers 200D | 5.8 | 30.5 | yes | 18.6 | 4.72 | 1.66 | 14.5 at 109 | 15.2 / 7.1 | 12.7 |
| Mooney 301 | 9.0 | 36.7 | yes | 26.7 | 5.31 | 1.40 | 16.7 at 119 | 18.4 / 5.4 | 9.8 |
| Cozy MKIV (reference) | 9.1 | 28.1 | yes | 23.6 | 4.96 | 1.51 | 16.3 at 102 | 14.0 / 3.5 | 5.8 |
| Bede BD-4C (reference; the BD-19 uses the same wing) | 6.6 | 26.2; wings come off, folded width 7 ft (F) | yes | 23.1 | 4.92 | 1.49 | 12.3 at 107 | 13.1 / 4.0 | 7.1 |
| Rohr 2-175 as built (for comparison) | 2.2 | 20.0, folds to garage width | yes | 8.1 | 2.66 | 1.78 | - | - | about 21 (sparless) |
| Rohr scaled to four seats, AR 2.2 | 2.2 | 21.5 | yes | 13.8 | 2.65 | 1.17 | about 9-10 | - | - |

How to read it:
- **Storage.** Every design fits a 40 ft T-hangar door (our assumption of the
  door; the owner's hangar governs). Only the Rohr folds as built. The Bede
  BD-4C's wings bolt onto a centre-section spar and come off. Bede lists a
  folding option at 7 ft wide, but says it rarely sells.
- **Construction.** Half-wing length and root spar depth set mold, jig and
  spar sizes. Per design: the Aries's constant-chord wing (one rib jig for all
  ribs), the Prescott's and Meyers's welded tube cages, and the Rohr's foam
  cores suit a home CNC router and welder. The molded composites (Express,
  IV-P) and the pressurised metal 301 need tooling at a scale that is a
  service's or a kit maker's. The Bede BD-4C (reference) is the shortest
  build in the survey at about 700 h (F). It is a bolted aluminium-angle truss
  with no welding and no jig, and a bonded wet wing on factory-made honeycomb
  ribs. It scores 4 of 5 on the dossier's home-shop scale. MANUFACTURING
  (AER-3784) owns the home-tools envelope.
- **Safety.** Best L/D excludes propeller drag, so real engine-out glide is
  worse. The Rohr's low-aspect-ratio glide (about 9-10) is the outlier; the
  conventional wings sit at 14-17.
- **Ride.** Pratt gust response at a common 150 KEAS and 8,000 ft: lower is
  smoother. High wing loading (IV-P) and a low lift-curve slope (the Rohr's
  low-aspect-ratio wing) both smooth the ride; the light, moderate-aspect-ratio
  wings (Aries, Meyers, Prescott) are the roughest. The Rohr row is the
  low-aspect-ratio school's strongest argument; AER-3807 weighs it against the
  glide and landing-speed cost.

## The Rohr 2-175: the two studies

Kept in the analysis whatever the targets say (Bill: "The planform, the layout
meets much of what I'm after"). Not ranked. Both studies are in its dossier,
[docs/candidates/rohr-2-175.md](candidates/rohr-2-175.md):

1. **Scale-up:** the 2-175's configuration taken to four seats on an AM20T, and
   where it stops working.
2. **Reconstructability:** what survives (photographs, three-views, the TWITT
   talk, the patent, the SDASM collection, the tribute book) and what it yields.

**Scale-up, in short.** The 2-175's own design target (152 kt at 10,000 ft on
150 hp) is credible on our check: its geometry gives 142-151 KTAS on the power
available. Taken to four seats on an AM20T (2,900 lb, an estimated 1,060 lb
useful, 105 gal), the pure low-aspect-ratio delta sits on the 160 KTAS floor at
8,000 ft; with aspect ratio 3-4 it reaches 159-172 KTAS at 8,000 ft and
167-183 KTAS at 16,000 ft, with 1,090-1,180 nm on 105 gal. That meets the load
and range targets on paper, and the speed floor except at the low end
(159 KTAS at 8,000 ft), about 15-20 kt below the Express and the Aries on the
same engine. It stops working at:
- **landing speed**, as wing loading must about double from the 2-175's
  8.1 lb/ft2;
- **balance**, with the engine behind two rows of seats on a tailless wing;
- **the drive shaft**, the weak point of every buried-engine pusher in this
  survey;
- **the weight estimate**, which is unproven.

**Reconstructability, in short.** More survives than the stage 1 and 2 files
knew. A Rohr engineer's labelled three-view settles the geometry (span 20 ft,
not 30; wing 180 ft2). A dimensioned Rohr duct, fan and stator sketch and
ten factory photographs (SDASM, 2025-26) also survive. Together they rebuild
the outer lines and propulsor layout to about 5-10%. The structure, airfoil,
flown propeller, weights and performance do not survive and would be
re-engineered and then measured.

**The book.** *The Rohr 2-175 (71X) FanJet: A Tribute* (Fraser with
Westergren, self-published about 2012, 166 pages, ISBN 978-0-615-59079-0). It
has been out of print since at least 2019. No listing or library copy was found
in the catalogues we could reach. WorldCat, eBay, Biblio and Alibris block
automated access and need a few minutes in a browser. Buying a copy is Bill's
call.

## Dropped by Bill, and why

| Design | Bill, 2026-10-24 | What stays |
|---|---|---|
| Rutan Defiant | "no chance. Rutan has it and it's not what I'm after." | Long-list row; stage 3 check in its dossier; centreline thrust in the idea ledger |
| Cirrus VK-30 | "no thanks" | Long-list row; check in its dossier; its shaft-drive lessons for any buried-engine pusher, the Rohr included |
| Velocity XL-RG | "no chance." | Long-list row; check in its dossier; a note on Peter Muller's Raptor (the successor attempt Bill held a reservation for) in its idea ledger |
| Berkut 360 | "not likely. These were expensive to build." | Long-list row; check in its dossier |

## Not shortlisted, and why

| Design | Reason |
|---|---|
| Piper PA-46-310P, Mooney Acclaim Type S, Cessna TTx, Socata TB-21 | Live type families held firmly by large OEMs (stage 2). The realistic path is modifying existing airframes |
| Epic LT | Turbine; no Aeromomentum equivalent |
| Bellanca Skyrocket II | 435 hp, no fuel capacity found. Kept on the long list as a configuration reference |
| Piper Comanche 400, Mooney M22 | 400 and 310 hp: far from 195 hp continuous |
| Lancair Super ES | Same holder as the IV-P; the IV-P covers the family |
| Wing Derringer and its analogs | The Derringer (an abandoned TC) stays on the long list. Its current analogs, led by the Alpi Pioneer 800 Twin shown at AERO 2026, are four-seat Rotax twins; none is a two-seater, and none has a published range and fuel flow to screen fully (long list) |
| Windecker Eagle | A near miss with thin geometry; the first certified all-composite airplane, in the idea ledger |
| Extra EA-400 | The published numbers do not add up (stage 1) |
| Evektor SuperCobra, Grob GF 200 | No fuel flow or no empty weight |
| 210-class kits (Bearhawk 5, Murphy Moose and others) | Noted in the long list at Bill's request; fixed-gear utility kits, none a retractable 210 copy |

## Ideas worth a look: commercial failures outside the long list

Bill asked for further failures whose ideas deserve a look even where the
numbers miss. These are proposals for the long list, not yet screened; the
figures are as published and graded in the research note
(`docs/shortlist/ideas/README.md`).

| Design | Years, built | Idea worth keeping | Why it failed |
|---|---|---|---|
| Mooney M20L PFM | 1988-89, 41 | An automotive-derived (Porsche) engine with single-lever electronic power control in a certified four-seater: the closest precedent to an Aeromomentum installation | Support and liability, not the airframe |
| Toyota FV2400 engine (and the TAA-1) | 1991-2002 | A certified automotive-derived V8 with dual-channel FADEC, flown in a Cessna 340 testbed | A car maker judged the market too small and the cost too high |
| Cessna 182 JT-A diesel | 2007-15, not certified | A four-seat piston at 1,018 lb useful and 1,025 nm on paper (maker's figures), on a 227 hp diesel | The engine supplier and the certification timeline |
| Diamond DA50 (2007 programme) | 2007-09, prototypes | An airframe designed from the start for gasoline, diesel or turboprop up to 350 hp; fixed gear at 180 kt | Programme shelved |
| Scaled Composites Catbird | 1988, 1 | A three-surface, flapless laminar composite five-seater: 192 mph average on 8.9 gph over a CAFE course (R) | A one-off demonstrator |
| Commander 114TC | 1995-2002 | A roomy, strong turbocharged four-seater: 187 KTAS at 75% (P) | Capital and market |
| Adam A500 | 2002-08, 7 | Centreline push-pull twin, and a warning: about 160 lb of payload with full fuel as built against 2,100 lb planned (via Wikipedia) | Bankruptcy in 2008, after empty-weight growth (via Wikipedia) |
| AASI Jetcruzer | 1989-2002, 5 | A canard pusher certified against spin-resistance criteria | Money; wrong size and engine for us |
| Wassmer WA-50 series | 1966-77, 154 | The first certified all-composite production four-seater | Working-capital problems; receivership in 1977 (via Wikipedia) |
| Seawind 300C | 1982-2021, about 80 kits | A composite amphibian that still carried 1,100 lb (F) | Certification and funding |
| Lear Fan 2100 | 1981-85, 3 | Buried engines driving one pusher prop through shafts, in a pressurised composite fuselage: the Rohr's propulsion idea at a larger scale | Certification cost and money |

## Propeller-efficiency band (AER-5717)

Range is linear in installed propeller efficiency (Breguet: range ~ eta x L/D
/ BSFC). The stage 3 check carries one eta per design from a formula:
McCormick's actuator-disk ideal, times 0.85 for profile and swirl, times an
installation factor (0.95 for the Prescott's pusher prop in the fuselage
wake). That gives 0.79 for the Prescott and 0.83 for the Aries at cruise.
Here eta is held at 0.75 and at 0.85, with everything else unchanged. Script:
`shortlist/check/eta_band.py`; full tables in `eta_band_output.md` beside it.
All numbers are ours (E), on the AM20T assumptions above.

**Where 0.75 comes from, and what it is not.** NASA TP-2382 (Yip, 1985,
[NTRS 19850011615](https://ntrs.nasa.gov/citations/19850011615), PDF p. 9,
fig. 23) measured a maximum propeller efficiency of 0.75 on a full-scale
canard pusher in the Langley 30 x 60 ft tunnel. The report says the propeller
was of low pitch for climb and "not properly matched for cruise conditions",
and that the low value "may also be associated to some degree with the
pusher arrangement". It tested no tractor. So 0.75 is the low end of the band
as a measured value for a mismatched prop on a pusher; it is **not** a
measured pusher penalty. The 0.85 is the high end for a well-matched
constant-speed prop, installed.

**Two readings, because a published speed pins eta / k, not either alone.**
(a) *Drag held:* only eta moves. That is the band asked for, and the worst
case. (b) *Drag re-matched:* if eta really is 0.75, the same published speed
means less drag, and k is re-solved so each basis keeps its reference speed.
Both the Aries's factor and the Prescott's two factors are matched to
published speeds, so (b) is the honest reading and (a) a bound.

| Design, on the AM20T at continuous power | eta | (a) KTAS | (a) range on full tanks, nm | (a) payload 1,000 nm, no res / 45 min | (b) range, nm |
|---|---|---|---|---|---|
| Aries, 3,150 lb, 76 gal | formula (0.83) | 185-197 | 906-919 | cannot-269 / cannot | 906-919 |
| Aries | 0.75 | 177-189 | 868-880 | cannot / cannot | 905-918 |
| Aries | 0.85 | 187-199 | 915-930 | cannot-338 / cannot | 906-921 |
| Prescott as built, 2,400 lb, 56.5 gal, both drag bases | formula (0.79) | 184-207 | 648-705 | cannot / cannot | 648-705 |
| Prescott as built | 0.75 | 181-203 | 637-692 | cannot / cannot | 648-706 |
| Prescott as built | 0.85 | 190-213 | 670-729 | cannot / cannot | 646-704 |
| Prescott re-derived, 2,700 lb, 90 gal, light end (route B: carbon wing and tail), both drag bases | formula (0.79) | 179-201 | 1,044-1,151 | 595-635 / cannot-571 | 1,044-1,151 |
| Prescott re-derived, light end | 0.75 | 176-197 | 1,028-1,131 | 587-627 / cannot-512 | 1,046-1,153 |
| Prescott re-derived, light end | 0.85 | 185-208 | 1,080-1,190 | 611-649 / 82-584 | 1,041-1,150 |
| Prescott re-derived, heavy end | 0.75 | 176-197 | 1,028-1,131 | 291-331 / cannot-216 | 1,046-1,153 |

What it says:
- **The Prescott re-derivation keeps the range target across the band.** Its
  worst case, measured drag at eta 0.75 and the 8,000 ft engine case, is
  1,028 nm on full tanks: 28 nm (3%) of margin, before any reserve. With a
  45 min reserve the best case at 1,000 nm falls from 571 to 512 lb; the
  worst case could not carry a reserve 1,000 nm before, and still cannot. As
  built, on 56.5 gal, it was 30-35% short and stays so. The light end is
  MANUFACTURING's route B (carbon wing and tail). Route A (metal wing and
  tail) is 89 lb heavier at the light end and 29 lb at the heavy end
  (`candidates/prescott-pusher-manufacturing.md`): every payload cell drops by
  that much, and the ranges do not change.
- **The Aries's range gap at continuous power grows from 8-9% to 12-13%** on
  reading (a), and does not move on reading (b), because its drag factor
  comes from AOPA's two measured points. Its economy-power speed at 0.75,
  146-153 KTAS, sits under the 160 KTAS floor in both engine cases.
- **eta matters to range only where the drag is known independently of the
  prop.** Where a type is calibrated on its own measured speeds, a wrong eta
  is mostly absorbed into k. It counts where a type borrows the fleet factor,
  as the Prescott as built does in the results table.

**The eta each pusher brochure range needs.** For each pusher with a stage 3
model, the eta at which our model, on the original engine and standard fuel,
flies the published range. This is generous to the brochure: from gross, no
taxi, climb or descent allowance, the brochure's own reserve, and the most
favourable altitude. Where no power or speed is stated, the airplane flies at
the slowest cruise speed, the speed our model gives at 55% power. Without
that floor almost any range is reachable by flying slowly enough. Any range
needing more than 0.85 at the design's own drag factor is marked optimistic.

<!-- eta-brochure:start -->
| Design | Published range, as stated | Stage 3 k | eta needed at stage 3 k | eta needed at k 1.16 | Open conditions, any speed, stage 3 k | Reading |
|---|---|---|---|---|---|---|
| cozy-mkiv | 1,129 nm: 1,300 mi at 40% power, 12,000 ft, reserve not stated | 1.36 | 0.63 | 0.58 | - | within the band |
| berkut-360 | 1,315 nm: economy cruise (187 kt at 7.7 gph), 30 min reserve | 1.29 | 0.75 | 0.69 | - | within the band |
| velocity-xl-rg | 1,150 nm: 65% power, reserve not stated | 1.63 | over 1.30 | 1.14 | - | **optimistic** even on the cleanest fleet drag |
| cirrus-vk-30 | 1,130 nm: 1,300 mi, conditions not stated | 1.29 | 0.62 | 0.59 | 0.47 | within the band |
| rutan-defiant | 1,128 nm: conditions not stated (push-pull twin) | 1.72 | 0.97 | 0.85 | 0.44 | **optimistic** at its own drag; within the band only on the cleanest fleet drag |
| prescott-pusher | 869 nm: 1,000 mi, conditions not stated | 1.29 | 0.60 | 0.57 | 0.52 | within the band |
| bellanca-t250-aries | 1,017 nm: 1,170 mi at economy cruise with 45 min reserve (tractor: control) | 1.30 | 0.88 | 0.80 | - | **optimistic** at its own drag; within the band only on the cleanest fleet drag (tractor control) |
<!-- eta-brochure:end -->

The Velocity XL-RG's 1,150 nm at 65% power is out of reach of any propeller
on its measured drag, and the Rutan Defiant's needs 0.97 on its own. Both are
dropped designs and are kept as record. The Prescott's 869 nm needs about
0.60, so it is modest, not optimistic. The Aries, a tractor run as a control,
needs 0.88. That matches the independent reading below, that its published
range is about 10% optimistic, which is some evidence that this test reads
correctly.

## Cooling-drag band (AER-6292)

The AM20T is liquid-cooled. Aeromomentum's specification table says
"Cooling: Liquid" (https://aeromomentum.com/am20t-230hp-300hp/, re-read
2026-11-27, grade F). The stage 3 check carries every AM20T installation's
cooling drag by Raymer's piston formula (eq. 12.39), which is an air-cooled
correlation. So the survey's engine-fit column assumes each airframe keeps
its speed after re-engining. This band replaces that one term with a radiator
and an intercooler, sized for the heat the AM20T rejects in turbocharged
cruise at altitude, and leaves everything else in the stage 3 check as it was.
Script: `shortlist/check/cooling_band.py`; full tables in
`cooling_band_output.md` beside it. All numbers are ours (E).

**Method.** The heat to reject is the coolant heat (oil included) plus the
charge-air heat. The charge-air heat comes from the compressor outlet
temperature at the pressure ratio that holds the manifold pressure at
altitude: 2.1 at 8,000 ft and 2.9 at 16,000 ft. Cooling air is that heat over
its temperature rise. The drag is the momentum the cooling air loses:
D = m V (1 - Ve/V), with Ve/V = sqrt(1 - zeta), where zeta is the duct's
internal total-pressure loss in freestream dynamic pressures. No
heat-addition (Meredith) thrust is credited. The term sits inside the
build-up, so the drag factor k multiplies it, as it multiplied Raymer's term.

**Band ends, all our assumptions, none published by Aeromomentum.**
- *Low, a good duct:* coolant heat 0.7 x shaft power, zeta 0.35. The core
  face is at about 0.2 of flight speed and the exit at 0.81 of it.
- *High, a poor duct:* coolant heat 1.0 x shaft power, zeta 0.90. The core
  face is at about 0.3 of flight speed and the exit at 0.32 of it.

At 195 hp that is 102-145 kW of coolant heat and 9-13 kW of charge-air heat,
and 2.0-3.1 kg/s of cooling air through a core face of 0.9-2.1 ft2. The
cooling term is 4% of total drag at the low end, about what Raymer's
air-cooled term gave, and 18% at the high end.

| Design, AM20T at continuous power, both engine cases | eta | Cooling | KTAS | Range on full tanks, nm | Payload 1,000 nm, no res / 45 min |
|---|---|---|---|---|---|
| Aries, 3,150 lb, 76 gal | formula (0.83) | Raymer (stage 3) | 185-197 | 906-919 | cannot-269 / cannot |
| Aries | formula | liquid, low | 185-197 | 905-918 | cannot-260 / cannot |
| Aries | formula | liquid, high | 172-183 | 842-853 | cannot / cannot |
| Prescott as built, 2,400 lb, 56.5 gal, both drag bases | formula (0.79) | Raymer (stage 3) | 184-207 | 648-705 | cannot / cannot |
| Prescott as built | formula | liquid, high | 169-191 | 596-650 | cannot / cannot |
| Prescott re-derived, 2,700 lb, 90 gal, light end, both drag bases | formula (0.79) | Raymer (stage 3) | 179-201 | 1,044-1,151 | 595-635 / cannot-571 |
| Prescott re-derived, light end | formula | liquid, low | 179-201 | 1,047-1,154 | 596-636 / cannot-572 |
| Prescott re-derived, light end | formula | liquid, high | 165-185 | 965-1,066 | 399-601 / cannot-173 |
| Prescott re-derived, light end | 0.75 | Raymer (stage 3) | 176-197 | 1,028-1,131 | 587-627 / cannot-512 |
| Prescott re-derived, light end | 0.75 | liquid, high | 163-183 | 952-1,050 | 286-593 / cannot-76 |

What it says:
- **A good duct changes nothing that matters.** At the low end every speed is
  within 1 KTAS of the stage 3 number, every range within 3 nm, and every
  payload within 21 lb (most of them within 2 lb). The engine-fit
  column's assumption holds only for a well-designed radiator installation.
- **A poor duct is a finding for the Prescott: its range margin fails.** The
  2,700 lb re-derivation's worst case (measured drag, the 8,000 ft engine
  case) falls from 1,044 to 965 nm on full tanks, **35 nm (3.5%) short of the
  target**. With eta also at 0.75, the low end of the propeller band, it is
  952 nm, 48 nm (4.8%) short. The 3% margin from AER-5717 does not survive the
  poor end of this band.
- **The duct therefore has a requirement.** For the worst case to keep
  1,000 nm, the duct's internal loss must stay at or under zeta 0.69 if the
  coolant heat equals the shaft power (exit at 0.56 of flight speed or
  faster), and at or under 0.56 if eta is also 0.75 (exit at 0.66 or faster).
  At a coolant heat of 0.7 x shaft power the limits are 0.85 and 0.72. Option
  B already puts the radiator in the nose, in clean air (AER-3902), but the
  nose is also the shortest and most crowded bay on the airplane: the duct is
  not yet packaged against the nose gear, battery and hydraulic pack
  (MANUFACTURING, AER-6764). The duct is not designed, so this is a
  requirement, not a result.
- **The Aries's continuous-power range gap grows from 8-9% to 15-16% at the
  high end**, and its continuous speed falls to 172-183 KTAS, still over the
  160 KTAS floor. At economy power its range stays over 1,000 nm
  (1,081-1,086 nm), at a speed already under the floor.
- **The speed floor holds at continuous power in every case**, the closest
  being the Prescott re-derivation on measured drag at eta 0.75 with a poor
  duct: 163-173 KTAS.
- **No verdict or ranking changes.** The headline numbers stay on Raymer's
  term, which matches the good-duct end. Both picks were already conditional
  on a radiator installation that is not yet designed, and the dossiers now
  say what that installation has to achieve.

What this does not cover: the duct's external drag (inlet lip, spillage and
the exit fairing) beyond the internal loss, climb cooling (a hot-day climb at
low speed usually sizes the radiator, and it is not computed here), and any
Meredith thrust. The heat fractions, the manifold pressure and the presence
of an intercooler are ours; Aeromomentum publishes none of them.

## The Aeromomentum assumption

Aeromomentum publishes, for the AM20T: 260 hp at 5,800 rpm, 300 hp for 5 min,
285 lb dry, liquid-cooled, $27,995 (grade F,
https://aeromomentum.com/am20t-230hp-300hp/, re-read 2026-10-24). Re-read
2026-11-27 for AER-6292
([Wayback](https://web.archive.org/web/20261127165349/https://aeromomentum.com/am20t-230hp-300hp/)):
its specification table still says "Cooling: Liquid", 260 hp at 5,800 rpm,
285 lb and a typical price of $27,995. The page heading now also prices the
version of up to 300 hp at $29,700. It does not publish a continuous rating,
a critical altitude, a fuel consumption, or whether the turbo is intercooled. Every
number in this document that uses the AM20T or AM15T rests on these
assumptions, which are **ours**:

| Item | Assumed | Basis |
|---|---|---|
| Continuous power | 75% of the take-off rating: 195 hp (AM20T), 120 hp (AM15T) | The usual GA cruise rating convention. Not published |
| Critical altitude | Two cases: 8,000 ft (AM-low) and 16,000 ft (AM-high); Gagg-Ferrar lapse above | Brackets a single-turbo automotive installation. Not published |
| BSFC | 0.45 lb/hp/h | The same estimate as stage 1 (Gudmundsson ch. 7). Not published |
| Installed mass | dry x 1.25 (Aeromomentum's own installation note) + 35 lb for radiator, coolant and plumbing | The 35 lb is ours |
| Cooling drag | Raymer's piston formula, the same as air-cooled, in every headline number | Bracketed for the Aries and Prescott by a radiator and intercooler band: see [Cooling-drag band](#cooling-drag-band-aer-6292). No Meredith credit |

This is an **open risk**, and it can only be closed by data from Aeromomentum or by
a test. Bill decided on AER-3800 (2026-10-25) that the survey carries these
assumptions as they stand, and that he will contact Aeromomentum himself for the
continuous rating and critical altitude. Until his answer arrives, every AM20T
number here, the payload-range table included, rests on this table.

## Results on the Aeromomentum line

Our numbers, from `docs/shortlist/check/results/` (regenerate with
`report.py`). Bracketed values are the optimistic bound: the other drag factor
and full credit for a lighter engine. The payload-at-1,000 nm columns follow the
stage 3 rule: fuel loaded at gross, "cannot" where the tanks do not hold it. The
[payload-range table](#payload-range-on-the-am20t) also solves a lighter take-off
on full tanks, so a few "cannot" cells there become small payloads (the Aries at
16,000 ft: 269 lb with no reserve).
The four designs Bill dropped are kept at the bottom as record. The Prescott row uses the fleet calibration
(k 1.29) and no CG ballast, like every row here; its dossier's levers table adds
the nose ballast an engine in the tail cone needs, and both of its own drag bases
(brochure-consistent 1.35, measured-consistent 1.55), so its headline numbers
there are lower.

| Candidate | Engine | Cruise alt | KTAS at continuous power (optimistic) | Useful load, lb (optimistic) | Range, nm, full fuel, no reserve | Payload @ 1,000 nm, no reserve, lb | Payload @ 1,000 nm, 45 min, lb (optimistic) | Economy (65%) KTAS: payload no res / 45 min |
|---|---|---|---|---|---|---|---|---|
| Bellanca (Anderson Greenwood) T-250 Aries (Model 51, O-540 250 hp) [AM-low] | AM20T | 8k | 185 (186) | 1,300 (1,364) | 906 | cannot | cannot (cannot) | 154: 901 / 859 |
| Bellanca (Anderson Greenwood) T-250 Aries (Model 51, O-540 250 hp) [AM-high] | AM20T | 16k | 197 (198) | 1,300 (1,364) | 919 | cannot | cannot (cannot) | 161: 903 / 861 |
| Prescott Pusher (prototype 2 standard, O-360 180 hp) [AM-low] | AM20T | 8k | 197 (205) | 789 (789) | 694 | cannot | cannot (cannot) | 166: cannot / cannot |
| Prescott Pusher (prototype 2 standard, O-360 180 hp) [AM-high] | AM20T | 16k | 210 (219) | 789 (789) | 718 | cannot | cannot (cannot) | 176: cannot / cannot |
| Wheeler Express FT (CAFE N360EZ) [AM-low] | AM20T | 8k | 179 (186) | 890 (890) | 1,062 | 376 | cannot (cannot) | 149: 481 / 439 |
| Wheeler Express FT (CAFE N360EZ) [AM-high] | AM20T | 16k | 191 (199) | 890 (890) | 1,115 | 393 | cannot (347) | 157: 487 / 445 |
| Lancair IV-P (TSIO-550, 30.2 ft wing) [AM-low] | AM20T | 8k | 200 (218) | 1,350 (1,592) | 1,136 | 881 | cannot (1,094) | 161: 962 / 920 |
| Lancair IV-P (TSIO-550, 30.2 ft wing) [AM-high] | AM20T | 16k | 211 (231) | 1,350 (1,592) | 1,155 | 888 | 824 (1,100) | 164: 953 / 911 |
| Meyers / Aero Commander 200D (IO-520-A 285 hp) [AM-low] | AM20T | 8k | 178 (184) | 1,060 (1,149) | 831 | cannot | cannot (cannot) | 148: 648 / cannot |
| Meyers / Aero Commander 200D (IO-520-A 285 hp) [AM-high] | AM20T | 16k | 189 (196) | 1,060 (1,149) | 863 | cannot | cannot (cannot) | 155: 652 / cannot |
| Mooney 301 (TIO-540 360 hp prototype) [AM-low] | AM20T | 8k | 176 (193) | 1,452 (1,659) | 1,143 | 922 | 858 (1,107) | 142: 1,015 / 973 |
| Mooney 301 (TIO-540 360 hp prototype) [AM-high] | AM20T | 16k | 187 (205) | 1,452 (1,659) | 1,169 | 931 | 867 (1,114) | 146: 1,006 / 964 |
| Cessna P210N (TSIO-520-P, 1980 POH) [AM-low] | AM20T | 8k | 161 (162) | 1,658 (1,819) | 916 | cannot | cannot (cannot) | 130: 1,183 / 1,142 |
| Cessna P210N (TSIO-520-P, 1980 POH) [AM-high] | AM20T | 16k | 171 (171) | 1,658 (1,819) | 931 | cannot | cannot (cannot) | 132: 1,173 / 1,132 |
| Cozy MKIV (CAFE N494CZ, IO-360 180 hp) [AM-low] | AM20T | 8k | 202 (206) | 808 (808) | 645 | cannot | cannot (cannot) | 172: cannot / cannot |
| Cozy MKIV (CAFE N494CZ, IO-360 180 hp) [AM-high] | AM20T | 16k | 217 (221) | 808 (808) | 668 | cannot | cannot (cannot) | 184: cannot / cannot |
| Bede BD-4C (factory 180 hp figures, 51 gal; also stands in for the BD-19) [AM-low] | AM20T | 8k | 180 (187) | 1,087 (1,087) | 572 | cannot | cannot (cannot) | 150: cannot / cannot |
| Bede BD-4C (factory 180 hp figures, 51 gal; also stands in for the BD-19) [AM-high] | AM20T | 16k | 192 (200) | 1,087 (1,087) | 590 | cannot | cannot (cannot) | 159: cannot / cannot |
| Bede BD-4C, 80 gal option (factory 180 hp figures) [AM-low] | AM20T | 8k | 180 (187) | 1,087 (1,087) | 927 | cannot | cannot (cannot) | 150: 686 / 645 |
| Bede BD-4C, 80 gal option (factory 180 hp figures) [AM-high] | AM20T | 16k | 192 (200) | 1,087 (1,087) | 971 | cannot | cannot (cannot) | 159: 696 / 655 |
| Rutan Defiant (Model 40, 2x O-320 160 hp) [AM-low] | 2x AM15T | 8k | 178 (197) | 1,350 (1,358) | 1,094 | 721 | cannot (709) | 150: 858 / 807 |
| Rutan Defiant (Model 40, 2x O-320 160 hp) [AM-high] | 2x AM15T | 16k | 190 (212) | 1,350 (1,358) | 1,156 | 747 | 669 (732) | 159: 871 / 821 |
| Cirrus VK-30 (IO-540 290 hp prototype) [AM-low] | AM20T | 8k | 199 (208) | 1,350 (1,471) | 1,225 | 880 | 815 (954) | 165: 973 / 931 |
| Cirrus VK-30 (IO-540 290 hp prototype) [AM-high] | AM20T | 16k | 212 (221) | 1,350 (1,471) | 1,257 | 890 | 825 (963) | 174: 973 / 930 |
| Velocity XL-RG, optional 100 gal tanks [AM-low] | AM20T | 8k | 186 (203) | 1,000 (1,104) | 1,213 | 505 | 440 (583) | 157: 613 / 571 |
| Velocity XL-RG, optional 100 gal tanks [AM-high] | AM20T | 16k | 199 (217) | 1,000 (1,104) | 1,275 | 522 | 457 (597) | 167: 620 / 578 |
| Velocity XL-RG (IO-550 310 hp) [AM-low] | AM20T | 8k | 186 (203) | 1,000 (1,104) | 825 | cannot | cannot (cannot) | 157: 613 / cannot |
| Velocity XL-RG (IO-550 310 hp) [AM-high] | AM20T | 16k | 199 (217) | 1,000 (1,104) | 860 | cannot | cannot (cannot) | 167: 620 / cannot |
| Berkut 360 (IO-360 205 hp) [AM-low] | AM20T | 8k | 239 (249) | 949 (949) | 873 | cannot | cannot (cannot) | 205: 650 / 608 |
| Berkut 360 (IO-360 205 hp) [AM-high] | AM20T | 16k | 256 (266) | 949 (949) | 906 | cannot | cannot (cannot) | 218: 658 / 616 |

## Our numbers against the published ones, on the original engines

| Design | Published claim | Our number at the same power and altitude | Gap | Verdict |
|---|---|---|---|---|
| Prescott Pusher | 165 KTAS at 7,500 ft, 75% (F, brochure); 151 KTAS at 73%, altitude unpublished (P, Kitplanes 1988) | brochure matched with 1.35; Kitplanes needs 1.46-1.67 | draggy as measured | The brochure fits the geometry; the measurement says the airplane was 10-25% draggier, or the 73% was optimistic. Both bases are carried |
| Bellanca T-250 Aries | 181 KTAS at 6,500 ft, 73%; 189 KTAS at 1,000 ft, full throttle (P, AOPA 1977) | matched with 1.26-1.34 | - | Agrees: inside the fleet band. The published 1,017 nm with a 45 min reserve reads about 10% optimistic against our 1,008 nm still air with no reserve at 65% |
| Meyers 200D | 178 KTAS at 8,500 ft, about 67% (P, AOPA 1991) | matched with 1.41 | draggy | Slightly above the fleet band, consistent with an old riveted airframe; its own factor is used |
| Lancair IV-P | 278 KTAS at FL230, 262 hp (P) | 255 KTAS at the fleet calibration | -8% | Published figure optimistic, or this airplane is the cleanest measured. Unproven |
| Mooney 301 | 237.5 KTAS at 17,500 ft, 270 hp (P) | 217 KTAS | -9% | Same as the IV-P |
| Wheeler Express | 169 KTAS at 6,190 ft DA, ~169 hp (P, CAFE) | 164 KTAS | -3% | Agrees: this is a calibration case |
| Cessna P210N | 152-193 KTAS at 10,000-23,000 ft (POH) | matched with 1.26-1.32 across seven points | - | Calibration case; the spread is tight |
| Cozy MKIV | 169-182 KTAS at 850-12,000 ft DA (R, CAFE) | matched with 1.32-1.39 across four points | - | Calibration case |
| Bede BD-4C (reference) | 151-167 KTAS at 65-75% of 180-200 hp, altitude not stated (F); 133.5 KTAS at 75% of 200 hp, 4,500 ft, unfinished airframe (B, builder) | the brochure needs 1.15-1.20 at 8,000 ft (more at any lower altitude); the unfinished airplane 1.76-1.78 | - | The brochure sits at the clean end of the fleet band, plausible only at altitude. No finished airplane has been measured, so the fleet factor is used and it is not a calibration case (`check/bede/`) |
| Bede BD-19 (reference) | the BD-4C sheet, copied (F, projected) | - | - | Nothing to check: not flown, no geometry |

Do the published power and fuel flow agree with each other? For every
published point with both, the implied BSFC (gph x 6 / hp) is 0.39-0.51 lb/hp/h:
0.39-0.42 for the leaned or lean-of-peak points (Express, IV-P, Mooney 301,
Velocity) and 0.43-0.51 for best-power and handbook points (Cozy, Defiant,
VK-30, P210N). That is the normal range for these engines, so no published
speed here hides an impossible power. Once a type's drag factor matches its
published speed, our fuel flow at that speed checks only our BSFC (0.45, or the
POH-derived 0.50 for the P210N and 0.42 for the lean-of-peak IV-P and 301), so
it is not counted as independent evidence.

The four designs Bill dropped keep their comparison rows in their dossiers and in the first version of this file (PR #4 history).

## Method

One pipeline for every type, in `docs/shortlist/check/`:

1. **Geometry.** A parametric OpenVSP model per type (`vspgen.py`): wing,
   canard or tail, fins or winglets, strakes, and a fuselage on a generic
   station profile scaled to the published length, width and height. Every
   dimension is sourced and graded in `geometry/<id>.json`; what we had to
   estimate (tail areas by volume coefficient, fuselage cross-sections, chords
   that close a published area) is listed in each model's `assumptions`. OpenVSP
   CompGeom gives the wetted area of each component, with buried area removed.
   Fidelity: about +/-3% on the lifting surfaces and +/-10% on the fuselage. This
   is not a lofted reproduction.
2. **Parasite drag.** A component build-up (Raymer, *Aircraft Design* ch. 12;
   Hoerner, *Fluid-Dynamic Drag* ch. 6 and 8 for form and interference): mixed
   laminar-turbulent skin friction with a stated laminar run per component, form
   factors by component type, interference factors 1.00-1.05, a fixed-gear
   allowance where the gear is fixed, cooling drag by Raymer's piston formula
   (eq. 12.39) with an installation factor, and 5% for leakage and protuberances.
3. **Calibration.** We match the build-up to every published point that states
   altitude and power by scaling parasite drag by a factor k. The factor absorbs
   power-estimate, propeller and drag errors together; it is not a pure drag
   number. The fleet calibration is the median of the three instrumented or
   handbook cases (1.29; range 1.16-1.36). Each type uses the larger of its own
   factor and the fleet's, so no type is flattered by its own brochure.
4. **Induced drag.** Oswald efficiency (Raymer eq. 12.48). For canards the
   lift is split between the surfaces (18-20% on the canard) and each surface
   takes its own CL^2/(pi A e). Canard-wing interference is not modelled.
   Induced drag is 5-18% of the total at the reference cruise point for
   these types, so a 20% error in it moves speed by about 1% at most.
5. **Propeller.** McCormick's actuator-disk ideal efficiency at the cruise thrust
   and disk area, times 0.85 for profile and swirl losses, times a stated
   installation factor (0.95-0.97 for fixed-pitch or wake-immersed props). The
   cruise efficiencies come out at 0.79-0.84. For the Aries and the Prescott,
   range is also run at a fixed 0.75 and 0.85
   ([Propeller-efficiency band](#propeller-efficiency-band-aer-5717)).
6. **Power.** Normally aspirated engines lapse by Gagg-Ferrar. Turbocharged
   engines are flat-rated to a critical altitude, then lapse by Gagg-Ferrar.
   Where a flight test gives manifold pressure and rpm but not power (the CAFE
   reports), we estimate power at full throttle only, grade E.
7. **Range and payload.** A constant-altitude, constant-speed cruise integrated
   in 5-10 lb fuel steps. This is the exact form of the Breguet range relation
   for that schedule, with the power required recomputed as weight falls. Each
   flight also carries a taxi and climb allowance (10 lb plus twice the ideal
   potential-energy fuel), and no descent credit. Payload at 1,000 nm is solved
   from MTOW, with and without a 45 min reserve at the end-of-cruise power.

**What this method cannot see.** It does not resolve laminar-flow loss from
bugs or rain, real cooling-system design, trim drag beyond the canard lift
split, or propeller-airframe interaction for pushers. Dynamic stability, spin
behaviour and flutter are outside it entirely. Where the safety record raises
those, it is reported from the record and labelled as such; nothing here
clears or condemns a design on handling.

**Tail study (Express).** `docs/shortlist/check/express/tail_study.py`
builds directional stability from the fuselage (Raymer eq. 16.47) and a
parametric fin (Raymer eq. 12.6 lift slope; DATCOM sidewash), scales CAFE's
measured stalls to weight and bank, and runs each tail fix through the same
calibrated model. Its fin areas are parametric because no Express fin dimension
is published.

## Hand-offs

- **To Bill:** one card on AER-3783 asks which designs to take further.
- **To MANUFACTURING (AER-3784, stage 4):** the revised shortlist. The
  Prescott structure delta is folded in (AER-3866); its "nose ballast avoided"
  line used our old 1.3 lb-per-lb ratio, and is about 9-25 lb at the plan's
  0.6. Five of six designs are new to stage 4 or changed:
  the Prescott (a tube cage with shells; a re-derivation at about 2,700 lb), the Aries (an all-metal design built
  for low production cost), the Meyers (a re-derivation: steel-tube cage, new
  wing with more fuel), the Express (with a re-derived tail), and the 301 (a new
  design from its layout). The useful load of each moves pound for pound with the
  empty weight a modern rebuild achieves.
- **To MANUFACTURING (note, not assigned; AER-4145):** the Bede BD-4C's
  bonded-sheet-on-bolted-truss construction is a third route beside the
  riveted-metal and molded-composite ones the home-shop table costs. The
  note is on AER-3784.
- **To Elon (stage 2, AER-3805):** the Prescott lead "Pusher Aircraft Inc"
  (Wichita; held the second prototype until 2018); rights files for the Aries
  (TC A11SW) and the Derringer analogs; the Meyers re-derivation question; the Lancair holders and
  Bill's Austin company; the Rohr book and the SDASM catalogue.
- **SAFETY is not part of this stage.** Three patterns would need SAFETY before any
  development decision: the Express's stall in climbing turns, the IV-P's
  low-altitude stall-spin record, and the Prescott's rotation and pitch handling
  (the list of what desk analysis cannot clear is in its dossier, AER-3866). Per
  the epic, that is asked on AER-3785 first.

## Reproduce

```sh
# from a host where `maos` is available (OpenVSP runs in the maos-aero-tools container)
cp -r docs/shortlist/check /maos-work/aero/analysis/AER-3783
cd /maos-work/aero/analysis/AER-3783
for m in models/*.json; do python3 run_check.py "$m" > "results/$(basename "$m" .json).txt"; done   # writes vsp/, results/<id>.json; stdout is results/<id>.txt
python3 report.py                                            # writes results/tables.md, results/<id>_stage3.md
python3 express/tail_study.py > express/tail_study_output.md # the Express tail study
python3 prescott/levers.py > prescott/levers_output.md       # the Prescott engine and levers study
python3 axes/axes.py > axes/axes_output.md                   # the deep-dive axes
python3 payload_range.py > payload_range_output.md           # payload-range, all designs
python3 bede/bede_check.py > bede/bede_check_output.md       # the Bede BD-4C / BD-19 reference check (AER-4145)
python3 eta_band.py > eta_band_output.md                     # prop-efficiency band, Aries and Prescott; eta behind pusher brochure ranges (AER-5717)
python3 cooling_band.py > cooling_band_output.md             # radiator and intercooler drag band, Aries and Prescott (AER-6292)
```

`vspgen.py` expects the folder at `/maos-work/aero/analysis/AER-3783`, which the
container sees as `/workspace/analysis/AER-3783`; change `CONTAINER` in that file
to run it elsewhere. Copy results back into the repo by reading and writing the
files, not with plain `cp`: on this host's network share, `cp` has written NUL
holes into fresh files.
