# Verify the routing results

Run from the repository root with Python 3.10 or newer.

```bash
python3 verification/run_all.py
python3 verification/check_phase_ties.py
python3 verification/check_mixed_routing.py
python3 verification/check_noisy_reports.py
```

The scripts use the standard library. They enumerate fault patterns and assignments for the ideal syndrome model and the independent report-error extension, with exact integer or rational arithmetic for the fault counts and most probabilities.

| Check | Reproduces |
|---|---|
| Whole-source faults | All 32 histories, 16 complementary history pairs, the zero-syndrome yield and error, and the error when accepting every syndrome and correcting the more probable history. A layout with a collinear triple has a single-source undetected fault. |
| Independent local faults | All 32,768 raw-slot fault masks, combined with all 32 source histories by syndrome and Hamming weight. Direct acceptance and logical-error masses match the Walsh formulas at six rational parameter pairs, including cases with either noise component absent. |
| Mixed-noise decoding | At whole-source and local flip rates of 0.001, accepting every syndrome and correcting the likelier parity gives logical error 0.000181781255 for the rank-four layout and 0.000180799110 for a rank-three layout. Whole-source syndrome dominance applies when local flips are absent. |
| Globally optimal mixed-noise routing | All 1,401,400 unordered layouts fall into nine profiles. Direct signed and unsigned fault counts match the formulas at seven rational noise pairs for all nine profiles. The test checks the exact full-yield ties and compares all profiles at the same near-unit acceptance. |
| Partial bursts | One accepted whole-plus-pair event in the explicit assignment. Among rank-four layouts containing the fixed triple `(1, 2, 4)`, 840 layouts have one such event, 2,160 have three, and 2,136 have five. Any noncollinear triple is equivalent to the fixed triple under an invertible binary relabeling, which preserves these event counts. |
| Noisy native report routing | Exact integer DP counts all $2^{20}$ burst/slot histories for each of the 969 five-column multisets with zero XOR, including a superset of physical layouts. The high-weight layout has exactly seven undominated triples of source, slot and report fault counts; every multiset contains cheaper or equal witnesses for all seven bounds. The seven-source orbit fixture validates the scalable parity-weight identity and exact local minimum counts. The finite fidelity example evaluates the counted probability polynomial in floating point. |
| Larger codes | The coset allocation partitions 511 slots into nine odd bundles of size 55–57 and 1,023 slots into 11 bundles of size 93. The cyclic construction partitions 15 and 63 slots into five and seven equal bundles, respectively. Exhaustion in each case finds only the empty and all-source histories at zero syndrome. |
| Phase-tied receivers | Exact integer charge differences and rational span tests for all four receivers, disjoint carrier supports, all 32 burst histories per receiver, exact yields, and the mismatch exponent test for all 16 syndromes. |

The checks implement the [syndrome and parity model](../science/model.md) and [phase-tied receiver](../science/phase-tied-receivers.md). See the [assignment and syndrome proof](../science/routing.md), [noise calculations](../science/noise.md), [global mixed routing](../science/mixed-routing.md), and [larger-code construction](../science/scaling.md) for the general arguments. The scripts model ideal Clifford operations and syndrome measurements, with independent classical report flips included only in the noisy-report check. See the [sharp noisy-report theorem](../science/noisy-report-routing.md) for the analytic proof.

## Hosted mathematical rendering

The read-only pull-request workflow runs the four scientific verifiers above at the exact PR head and uses the pinned browser tools to probe the noisy-report proof, then capture all tracked Markdown at 1440 and 760 pixels on GitHub. The artifact records exact source, rendered formula structure, and screenshots. Passing local calculations or source inventory alone does not establish hosted rendering; inspect the captured pages. The three scripts in `hosted/` are the matched, unmodified collector/checker/probe from Guinevere commit `3a9fe4fcdfccdfffa177a5cbc3103a414612624c`.
