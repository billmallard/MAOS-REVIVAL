# Stage 4 rebuild weights

`rebuild_weights.json` holds, per design, the starting empty weight (with its
source and grade), each rebuild item as a signed light/heavy delta in lb with
its basis and grade, and the engine-swap change from our per-variant engine
check. `weights.py` sums them into the ranges used in `docs/MANUFACTURING.md`
and in each dossier's stage 4 section; `results.json` is its `--json` output.

    python3 weights.py          # print the tables
    python3 weights.py --json   # rewrite results.json

Everything here is a desk estimate (AER-3784, 2026-10-24). The method and the
laminate arithmetic behind the composite items are in `docs/MANUFACTURING.md`.

# Build plans (AER-3868)

`build_plans.py` holds the part-count build-up per assembly (with the make/buy
split), the tooling lines and the kit-run crossover for the Aries and both
Prescott routes. `build_plans.json` is its `--json` output. The tables in
`docs/candidates/*-manufacturing.md` come from it. Since AER-5718 the crossover
also re-pulls each glass mold every 25-45 kits and puts the kit maker's labour
on an 80% and a 90% learning curve; the original tooling / N figures are kept
alongside for comparison.

    python3 build_plans.py          # print the tables
    python3 build_plans.py --json   # rewrite build_plans.json

`aries_gear.py` prices the Aries retract gear as re-derived structure
(AER-7442): engineering hours by task, test rigs, test shipsets, job-shop set-up
and the per-kit parts, with dated public prices in its comments.
`aries_gear.json` is its `--json` output. `build_plans.py` imports its totals
into the Aries tooling line and kit price.

    python3 aries_gear.py --json   # rewrite aries_gear.json

`price-check-2026-10-25.md` holds the dated public prices for tooling board,
print bureaus and cutting services that the plans use.
