# Quantum Magic Burst Routing

**Can a 15-to-1 magic-state factory detect correlated source failures by changing only which input slots the sources feed?** When five sources must each supply three raw $`T`$ states, their output bundles can be assigned to the existing injection slots so that the four standard checks distinguish every whole-bundle fault pattern up to its complement.

For independent sources that each flip their entire bundle with probability $`p`$, the factory accepts only when no source fails or all five fail. The latter event flips the output state. The acceptance probability and the conditional infidelity are

```math
A=(1-p)^5+p^5,\qquad \epsilon=\frac{p^5}{A}.
```

| Result | What the assignment achieves |
|---|---|
| Whole-bundle faults | Fifth-order suppression at zero syndrome. A bundle placed on a zero-syndrome triple can give a first-order error. |
| Syndrome-dependent acceptance | The four checks retain the maximum information attainable by any placement of the five bundles. Each syndrome determines a pair of complementary source histories. |
| Partial bundles | Every fault confined to one source is detected. Among fifth-order placements, the assignment minimizes the number of undetected events consisting of one whole bundle and two states from another source. |
| Independent per-input faults | A closed form gives the zero-syndrome yield and error. With full yield, the best assignment switches from syndrome rank four to three to two as the local fault rate increases within the stated model. |
| Imperfect native check reports | Optimized routing preserves fifth-order burst suppression at nonvanishing yield with report error $r=O(p^2)$ rather than the original layout's $O(p^4)$ requirement, when independent slot faults are absent. |

The [mixed-noise result](science/mixed-routing.md) compares all 1,401,400 unordered assignments through nine syndrome profiles. The layout that gives the lowest error at full yield can differ from the one at a stricter acceptance target.

With independent slot phase flips of probability $q$ and independent native report flips of probability $r$, the [noisy-report theorem](science/noisy-report-routing.md) solves the optimal conditional infidelity order at nonvanishing yield:

```math
F_*=\Theta(p^5+pr^3+p^3r+qr+q^3+pq^2+p^2q).
```

The high-weight source columns change only the assignment of the 15 raw states, not the physical check basis or count. Fifth order survives jointly when $r=O(p^2)$ and $q=O(p^3)$. For the existing equal-size odd-prime-source family, the same construction preserves the ideal $k$-th-order law with report error $O(p^2)$ at each fixed $k$ if slot faults are absent. These are independent terminal report-error guarantees, not circuit-level noise thresholds.

The result uses 15 raw states and the usual checks per attempted output. Rejected attempts count toward cost. Slot assignment can leave the logical check circuit fixed, but physical delivery, waiting and faulty checks require their own accounting. The [schedule analysis](science/scheduling.md) makes that accounting explicit for a serial injection port.

## Sister project

[Quantum Common-Mode Magic Distillation](https://github.com/GoGoKo699/Quantum-Common-Mode-Magic-Distillation) extracts a T state by preserving coherence between two strings with the same unknown phase. The [phase-tied receiver](science/phase-tied-receivers.md) uses that projection to measure the same complementary burst histories as the routed factory when the 15 inputs also carry continuous phase drift. Four phase ties suffice for fifth-order suppression, and a fifth improves the displayed yield by a factor of 16.

## Read the science

Start with the [circuit, fault model and claims](science/model.md). The [routing theorem](science/routing.md) gives the five bundles and derives the reliability–yield tradeoff. The [noise analysis](science/noise.md) proves the partial-burst optimum and evaluates independent local errors. The [mixed routing proof](science/mixed-routing.md) covers all layouts and acceptance targets. The [noisy-report routing theorem](science/noisy-report-routing.md) compares all layouts with imperfect native readout at nonvanishing yield. The [larger Reed–Muller construction](science/scaling.md) extends the mechanism to more sources with an explicit raw-state budget. The [science index](science/README.md) connects these results to the [prior work](references/RELATED_WORK.md).

## Learn the project

The [30-milestone map](learning/MILESTONES.md) traces the argument from binary Pauli syndromes to source-aware input assignment, phase-tied extraction, noisy report tolerance and resource accounting. The single educational anchor is Daniel Gottesman's *An Introduction to Quantum Error Correction and Fault-Tolerant Quantum Computation*. The [Gottesman bridge](learning/GOTTESMAN_BRIDGE.md) maps its stabilizer, transversal-gate and injection sections to the proofs.

Use the [learning entry point](learning/README.md) for a self-directed route or the [LLM reading guide](llms.txt) to locate a claim or derivation.

## Reproduce the finite checks

```bash
python3 verification/run_all.py
python3 verification/check_phase_ties.py
python3 verification/check_mixed_routing.py
python3 verification/check_noisy_reports.py
```

The [verification guide](verification/README.md) identifies the enumerated fault histories, exact probability comparisons, phase-tied receivers, larger constructions, and the exact fault-count comparison with noisy reports. The written proofs supply the general statements.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
