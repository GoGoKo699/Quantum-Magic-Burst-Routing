# Sharp routing with imperfect check reports

The [ideal-report model](mixed-routing.md) showed that the rank of the source syndrome map can determine the best fidelity at a requested yield. Independent errors in the **native check reports** distinguish layouts that have the same rank. The Hamming weight of a source column now matters: it counts the physical report flips needed to hide that source error.

## Model and optimum

Keep the fixed 15-to-1 phase-gadget factory, five source triples, 15 raw states and four native check bits in the [model](model.md). The injection circuit and the order and basis of the four physical check measurements stay fixed. The controller changes only the assignment of the source triples to the slots before an attempt. As in the existing mixed source and slot model, each source bursts with probability $p$, and each slot independently adds a $Z$ fault with probability $q$. In addition, independently invert each of the four classical check reports with probability $r$ after the ideal quantum measurement. All three sets of fault bits are independent. Other circuit locations are ideal.

If the source-column matrix is $M$, the burst vector is $b$, the local-fault slot set is $L$, and the report-flip vector is $e$, the observed report and actual logical error are

```math
y=Mb\oplus\bigoplus_{v\in L}v\oplus e,
\qquad \ell=(|b|+|L|)\bmod 2.
```

Here $v$ labels a nonzero four-bit vector. Adding faults on the same slot cancels their Pauli operators and preserves this parity rule. The controller knows the chosen layout and rates, sees only $y$, and may reject or accept with a logical $Z$ correction. Report errors do not change the state itself. Use conditional infidelity on accepted shots and charge every attempt, including rejections.

**Theorem.** Fix an acceptance lower bound $a_0$ strictly between zero and one. As the nonnegative rates $p,q,r$ tend to zero with $p$ positive, the minimum conditional infidelity over all layouts and report-based decisions with yield at least $a_0$ is

```math
F_*=\Theta\!\left(p^5+pr^3+p^3r
+qr+q^3+pq^2+p^2q\right).
```

The bounds hold uniformly for sufficiently small rates, including $q=0$ or $r=0$, and permit randomized layouts when the controller knows which one is used. The construction has yield tending to one; randomized thinning attains the same order at any fixed desired acceptance strictly between zero and one. This is a nonvanishing-yield result, **not** a deterministic full-yield optimum.

In particular let $r=\Theta(p^\alpha)$ and $q=\Theta(p^\beta)$ for positive exponents. The optimal infidelity is $\Theta(p^E)$, with

```math
E=\min\{5,1+3\alpha,3+\alpha,
\beta+\alpha,3\beta,1+2\beta,2+\beta\}.
```

Fifth-order suppression is possible exactly when the report error is $O(p^2)$ and the slot error is $O(p^3)$. When the independent slot error is absent, only the report condition remains. By contrast, the [original assignment](routing.md#an-assignment-for-five-sources) has a source column of weight one, and retaining fifth-order suppression with no slot error requires report error $O(p^4)$ even with the optimal report-based acceptance at nonvanishing yield.

## A layout that achieves the law

| Source | Three assigned slots | Native check column |
|---|---|---|
| 1 | 1, 2, 4 | 7 |
| 2 | 3, 5, 13 | 11 |
| 3 | 6, 7, 12 | 13 |
| 4 | 8, 9, 15 | 14 |
| 5 | 10, 11, 14 | 15 |

Every slot appears once. The columns are all four weight-three vectors and the weight-four vector. They have rank four and sum to zero. Accept exactly when the *reported* syndrome is zero and use identity correction. Since the no-fault history has probability tending to one, the acceptance tends to one.

Let $j$ denote the number of source bursts, $t$ the number of local flips and $h$ the Hamming weight of the true syndrome. An odd history with reported syndrome zero has needed exactly $h$ independently flipped report bits. Its probability is bounded above and below by constant multiples of

```math
p^j q^t r^h.
```

The constants can be uniform for sufficiently small rates, with a zero rate excluding histories requiring that fault. The following table gives the undominated mechanisms. The three exponents are integer fault counts, not a fit to data.

| Source bursts | Local flips | Report flips | Error scale |
|---:|---:|---:|---|
| 5 | 0 | 0 | $p^5$ |
| 1 | 0 | 3 | $pr^3$ |
| 3 | 0 | 1 | $p^3r$ |
| 0 | 1 | 1 | $qr$ |
| 0 | 3 | 0 | $q^3$ |
| 1 | 2 | 0 | $pq^2$ |
| 2 | 1 | 0 | $p^2q$ |

To see that no cheaper history was missed, first take no local flips. The source count must be odd. A single burst has native weight at least three; three bursts have the syndrome of their complementary pair of distinct columns, which is nonzero; all five have syndrome zero. The weight bounds for one and three are attained. If the source count is zero and there are local flips, their count is odd. One local flip has a nonzero syndrome, and three or more local flips are bounded by the cubic term. One source burst with local flips requires at least two local flips; two or more source bursts with at least one local flip are bounded by the two-source, one-local term (and parity only strengthens that bound). Every listed minimal mechanism occurs, as checked by the [exact-count verifier](../verification/check_noisy_reports.py). A finite sum of nonnegative history probabilities therefore gives the stated order.

## Converse for every layout and acceptance rule

As the rates tend to zero, the probability of a nonzero *reported* syndrome is uniformly small: it is bounded by the probability that any source, slot or report fault occurs. Thus any controller of nonvanishing yield must accept a nonvanishing fraction of the zero report. On that report an even (no-fault) history has probability tending to one and odd histories have total probability tending to zero. Identity correction is optimal there. Even if an arbitrary correction is permitted, the residual wrong-parity mass per accepting fraction of that report cannot be smaller than the odd mass.

Each of the seven terms above has an odd zero-report witness of at most its displayed resource cost, in **every** layout:

- All five bursts sum to zero and have odd parity.
- Some source column has weight at most three. Five copies of the unique weight-four vector would violate the zero-sum condition. One burst and the corresponding report flips suffice.
- At rank four any weight-one native syndrome has two complementary source preimages; the odd one has weight one or three, since the all-source history maps to zero. At lower rank the kernel contains a vector other than zero and all-ones, so one member of its complementary pair is an odd, nonempty zero-syndrome history of weight at most three. Either case has cost at most three bursts and one report flip.
- A local flip on slot 1 combined with the same report flip gives zero report.
- Local flips on slots 1, 2 and 3 have zero XOR and odd parity.
- If a source column is nonzero, two distinct nonzero local labels can XOR to it, giving an odd whole-plus-two-local history. If the chosen column is zero, the single burst alone already costs less.
- If two source columns differ, their XOR is a nonzero slot label, and adding one local flip there gives zero true syndrome and odd parity. If all columns are equal, their sum and the odd source count force every column to be zero; a single invisible burst already costs less.

The same lower bounds apply when source assignment is randomized: the layout-conditioned even mass tends to one uniformly, and all layouts incur the individual odd witnesses. Taking the maximum of the seven witness bounds is equivalent to their sum up to a fixed factor. A fixed positive acceptance requires a nonvanishing fraction of such zero reports, so neither postselection nor correction evades the lower bound. This conclusion does not assume a fixed rank or restrict the decoder to a prescribed rejection rule.

A change of binary basis *after* a noisy report cannot reproduce this improvement: the physical Hamming weights determine which native bits were independently flipped. The layout is a physical permutation of input supply within the unchanged check circuit.

## Larger equal-size source groups

The result extends to the existing [equal-size construction](scaling.md#exactly-equal-sizes-for-odd-prime-source-counts). Fix an odd prime $k$ at least five, put $m=k-1$ and supply $N=2^m-1$ raw states in $k$ equal odd bundles of size $N/k$. The existing cyclic-orbit partition is in the even-parity subspace of binary $k$-tuples. Identify that space with the native $m$-bit check space by deleting the last coordinate. Its source columns become the $m$ complements of individual coordinate vectors, together with the all-one vector:

```math
s_i=\mathbf 1+e_i\quad(1\le i\le m),
\qquad s_k=\mathbf 1 .
```

The existing equal-size construction proves the choice of orbit representatives with these syndromes for every such prime. Equivalently a linear slot permutation preserves bundle sizes, but the *physical native check coordinates* remain fixed. This is not a free basis change of an already observed record.

For imperfect report bits we specify the enlarged phase-gadget circuit on an output and $m$ checks, using every nonzero binary slot vector:

```math
U=\prod_{v\ne0}
\exp\!\left(-i\pi Z_{\rm out} Z_{\rm checks}^{v}/8\right).
```

On a check bitstring $x$ the sum of the slot characters is

```math
\sum_{v\ne0}(-1)^{v\cdot x}
=\begin{cases}2^m-1&x=0,\\-1&x\ne0.\end{cases}
```

These two values differ by $2^m$, divisible by 16 for $m$ at least four. Thus the ideal product acts as the same output phase rotation on every check branch, with the fixed ideal Clifford phase conversion, and leaves the checks unchanged. Faulty injections append their output-and-check Pauli as in the 15-to-1 model. This justifies the parity law even when a **nonzero true syndrome** is incorrectly reported as zero.

For this source family the sharp nonvanishing-yield order at each fixed $k$ is

```math
F_*=\Theta\!\left(p^k+pr^{k-2}+p^{k-2}r
+qr+q^3+pq^2+p^2q\right).
```

For a burst history written as $(x,z)$ with $x$ a binary $m$-tuple and $z$ its last bit, if its weight $j=|x|+z$ is odd then its syndrome is $\mathbf 1+x$. Its Hamming weight is $m-j+z$. Except for all $k$ bursts, the least weight at each odd $j$ from one to $k-2$ is $k-1-j$, attained at $z=0$. The products

```math
p^j r^{k-1-j}
\quad(j=1,3,\ldots,k-2)
```

are bounded above by the larger of the two endpoint products, since their ratios form a geometric progression. The four mixed local terms have the same derivation as for five sources. Conversely all sources give an odd invisible history; at least one column has weight at most $k-2$ by the zero-sum condition; and either full rank gives an odd preimage of a unit syndrome of weight at most $k-2$, or a rank-deficient kernel contains such an odd history already. The same local-fault witnesses and nonvanishing-yield argument establish the converse for any odd-size partition at these fixed $N,k,m$.

Consequently if local noise is absent, keeping the ideal order $p^k$ requires and suffices that $r=O(p^2)$, independently of the fixed source count. Coordinate-column layouts (with weight-one native source columns) instead need $r=O(p^{k-1})$. With local noise, preserving that order requires additionally $q=O(p^{k-2})$. The construction retains the ideal bundle sizes and uses $2^{k-1}-1$ supplied states and $k-1$ native reports per attempt; there is no favorable large-$k$ raw-state cost claim, and constants are not uniform in $k$.

## Matched finite comparison and scope

For the five-source factory at $p=0.001$, $q=p^5$ and $r=p^2$, the exact-count polynomial gives the following zero-reported-syndrome values.

| Layout | Yield | Conditional infidelity |
|---|---:|---:|
| Original columns 7, 1, 4, 10, 8 | 0.995006012960 | 3.00301 × 10⁻⁹ |
| High-weight columns 7, 11, 13, 14, 15 | 0.995006009975 | 5.01707 × 10⁻¹⁵ |

For an exactly matched acceptance strictly below both values one can thin the accepted outputs: this leaves both conditional infidelities unchanged. Both layouts have the same 15 raw inputs, four checks and attempt clock. Under the common selectable serial feeder in [Supply scheduling](scheduling.md), the peak buffer and total pre-injection waiting time likewise remain the same.

This establishes a report-noise tolerance result for the specified independent assignment channels on the native detector bits. Correlated report flips, nonideal quantum Clifford operations, nonuniform slot noise, source delays, and constrained routing geometry can change the result. The proof is not a full circuit-level fault-tolerance threshold and does not replace the ideal-report full-yield ranking or the separate phase-tied receiver.

[Verification](../verification/README.md) · [Related work](../references/RELATED_WORK.md)
