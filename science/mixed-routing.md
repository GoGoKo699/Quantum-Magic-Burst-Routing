# Optimal routing with source bursts and slot faults

Each of five sources supplies three of the 15 inputs of the [fixed factory](model.md). A source flips its whole bundle with probability $p$, and each slot independently adds a flip with probability $q$. The two classes of events are independent. The four ideal checks report a syndrome in $\mathbb F_2^4$, and the output has a logical $Z$ error when the combined fault pattern has odd parity. At each observed syndrome the decoder may reject, or accept and choose a parity correction. Configurations use the same 15 inputs per attempt and the same check circuit. Delivery and storage must be matched separately.

## Two syndrome distributions determine the decision

Let $M$ contain the XORs of the five source triples as its columns. For the burst vector $b$, define the unsigned mass $U_M(s)=\Pr(Mb=s)$ and the signed mass $W_M(s)=\mathbb E[(-1)^{|b|}\mathbf1_{Mb=s}]$. Write $x=1-2q$ and $y=1-2p$. The measured syndrome probability $A_s$ and its signed parity mass $D_s$ are

```math
A_s=x^8 U_M(s)+\frac{1-x^8}{16},
\qquad
D_s=x^7\left(W_M(s)-\frac{(1-x^8)y^5}{16}\right).
```

Every nonzero syndrome character acts on eight of the 15 slots. Multiplication by the logical parity sign complements that support, leaving seven slots for a nonzero character and 15 for the zero character. Fourier inversion gives the local unsigned mass $x^8\mathbf1_{s=0}+(1-x^8)/16$ and signed mass $x^7\mathbf1_{s=0}-(x^7-x^{15})/16$. Convolving with the independent burst masses and using $\sum_s U_M(s)=1$, $\sum_s W_M(s)=y^5$ gives the formulas.

On a syndrome with $A_s>0$, the two logical parity masses are $(A_s\pm D_s)/2$. For an accepted output, correct toward the more likely parity. Its residual infidelity is

```math
r_s=\frac{A_s-|D_s|}{2A_s}.
```

For a desired acceptance probability $a\in(0,1]$, keep the records with smallest $r_s$ first and randomize at the last included syndrome to reach $a$. Moving accepted probability from a larger $r_s$ to a smaller one lowers the joint probability of accepting a bad state. This proves the rule for every fixed layout. To optimize over layouts, take the minimum of the nine curves described below. If a layout may be randomized before each attempt and the decoder knows the choice, take the lower convex envelope in the plane of acceptance probability and joint accepted error. Divide by $a$ to obtain conditional infidelity. When attempts are repeated independently, the raw-state cost per accepted output is $15/a$.

## Nine source syndrome profiles

Represent nonzero four-bit labels by the integers 1 through 15, with XOR as addition. Their total XOR is zero, so the five source columns sum to zero. Because sources have equal rates and the slot-fault law is invariant under invertible syndrome relabeling, permuting sources or applying an invertible binary linear map to the columns preserves the optimal decision curve.

The number $z$ of zero columns and the multiplicities of distinct nonzero columns determine the relabeling class. To see that the table is exhaustive, the entries of odd multiplicity must XOR to zero. A single nonzero vector or two distinct nonzero vectors cannot do so. For three distinct vectors that sum to zero, two form a basis; for four or five distinct vectors that sum to zero, their only relation is the total sum. In the latter cases, a second relation would yield a relation of size one or two, or its complement would. A pattern with one repeated nonzero entry and three distinct odd entries therefore has rank three: the odd entries lie in the same two-dimensional space, and the repeated entry lies outside it. Remaining cases involve at most two distinct even-multiplicity entries or one three-vector relation. Thus each listed profile determines the linear relations and extends to an invertible relabeling of the four bits.

| Zero columns | Nonzero multiplicities | Rank | Number of assignments |
|---:|---|---:|---:|
| 0 | 1, 1, 1, 1, 1 | 4 | 431,424 |
| 0 | 2, 1, 1, 1 | 3 | 473,760 |
| 0 | 3, 1, 1 | 2 | 30,240 |
| 1 | 1, 1, 1, 1 | 3 | 331,800 |
| 1 | 2, 2 | 2 | 65,520 |
| 1 | 4 | 1 | 840 |
| 2 | 1, 1, 1 | 2 | 62,720 |
| 3 | 2 | 1 | 5,040 |
| 5 | none | 0 | 56 |

The [verifier](../verification/check_mixed_routing.py) enumerates all $15!/[(3!)^5 5!]=1{,}401{,}400$ unordered partitions. It constructs a representative for every profile and checks the exact signed and unsigned distributions against direct fault counts. Source order does not affect the comparison.

## Three optimal layouts at full yield

For $0\lt p\le 1/10$ and $0\le q\lt 1/2$, put

```math
w=p^2(1-p)^2(1-2p),\qquad
c=\frac{(1-x^8)y^5}{16},\qquad t=c/w.
```

| Ratio $t$ | Optimal full-yield profile |
|---|---|
| $0\le t\lt 3/7$ | Five distinct nonzero columns, rank four |
| $3/7\lt t\lt 4/3$ | Four distinct nonzero columns with one repeated, rank three |
| $t>4/3$ | Three distinct nonzero columns with one appearing three times, rank two |

At a boundary both adjacent profiles attain the optimum. For small $p$ and $q=\kappa p^2$ with fixed $\kappa$, the ratio $t$ tends to $\kappa$. A rank-two assignment uses triples $(1,2,4)$, $(3,5,8)$, $(6,7,15)$, $(9,10,13)$, and $(11,12,14)$, with source columns $(7,14,14,14,9)$.

**Proof.** The whole-source histories fall into complementary pairs, one empty pair class, five singleton classes and ten two-source classes, indexed by the smaller history. Their contributions to $W_M$ are respectively $u=(1-p)^5-p^5$, $-v=-[p(1-p)^4-p^4(1-p)]$, and $w$. All classes contribute to their syndrome whether or not other classes have the same syndrome. In the stated range $v/w=1/[p(1-p)]-1>7$ and $u-5v-c>0$. For the latter, use $u\ge(9/10)^5-(1/10)^5$, $v\le1/10$ and $c\le1/16$.

Since $x>0$ and the total signed mass is layout independent, minimizing full-yield infidelity is equivalent to maximizing $`\sum_s (W_M(s)-c)_{+}`$, with $`h_{+}=\max(h,0)`$. The zero cell is positive in every layout by $u-5v-c>0$. Any layout with a zero column puts at least one singleton class of weight $-v$ there. Its positive sum is at most $u-c-v+10w$, strictly below $u-c+3w$.

The three remaining positive sums have the following increments over $u-c$:

```math
10(w-c)_+,\qquad w+3(2w-c)_+,\qquad 3w.
```

With rank four the two-source classes lie in ten distinct cells and the singleton cells are negative. For rank three let $a$ be the repeated column and $b,c',d$ the other three, whose sum is zero. One two-source class lies at zero. The six pairs using $a$ and one of the others give three cells of mass $2w$. The three pairs among $b,c',d$ meet negative singleton cells. For rank two, three copies of $a$ give three two-source classes at zero, and the remaining pairs all meet singleton cells. The bound $v>7w$ keeps every such nonzero cell negative after subtracting $c$. Comparing the three displayed expressions gives the breakpoints.

## How the yield changes the optimal layout

Take a fixed $\kappa>0$ and let $q=\kappa p^2$ as $p$ goes to zero. The rank-four layout accepting only the zero record has yield $1-5p+O(p^2)$ and conditional infidelity $O(p^4)$, by the [small-rate expansion](noise.md#exact-law-with-independent-per-slot-faults). It attains the best infidelity at its own zero-record yield for sufficiently small $p$: all its nonzero records have posterior error at least of order $p^2$, whereas zero has error $O(p^4)$. A singleton record has rate of order $p$. It also arises from a burst on a different source and a local flip on the slot given by the XOR of the two source columns. This opposite-parity history has probability of order $pq$, giving a conditional lower bound of order $q$. For a two-source record, both the pure two-burst event and a single local fault have probability of order $p^2$ and opposite parities.

For any rank below four, a solution at that matched yield must accept a fraction $1-O(p)$ of the zero record, since every nonzero syndrome combined has mass $O(p)$. The zero record contains a no-fault history of probability $1-O(p)$ and an odd history of probability at least of order $p^3$: a single burst if there is a zero column, and a complementary triple when two columns are equal. Every non-rank-four layout has one of these two properties. Thus its best conditional error is $\Omega(p^3)$. If a controller mixes layouts across attempts, its frontier follows the convex-envelope prescription above. The rank-four optimality statement at the matched yield here compares fixed layouts.

For example, at $p=10^{-3}$ and $q=10^{-6}$, the rank-three full-yield error is about $6.04\times10^{-6}$, compared with $9.98\times10^{-6}$ for rank four. At rank four's natural zero-record yield, about $0.99499507$, rank four is optimal and its conditional infidelity is about $1.01\times10^{-11}$. These values come from the same rational fault model and match the exact [verifier](../verification/check_mixed_routing.py).

The optimality statements concern the source assignment and the decisions after the four checks of this fixed ideal circuit. A different slot-noise distribution can break relabeling equivalence. With independent errors in the fixed physical check reports, even layouts in the same rank-four syndrome profile can differ; the [noisy-report theorem](noisy-report-routing.md) resolves the sharp nonvanishing-yield exponent in that new model. Changes in feeder delays or quantum circuit-level check reliability still require a matched hardware comparison. See [supply scheduling](scheduling.md) and [related work](../references/RELATED_WORK.md#syndrome-decisions-and-source-assignment).
