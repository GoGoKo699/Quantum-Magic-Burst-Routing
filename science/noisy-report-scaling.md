# Noisy reports in larger equal-size source groups

## Equal-size construction and native check basis

The result extends to the existing [equal-size construction](scaling.md#exactly-equal-sizes-for-odd-prime-source-counts). Fix an odd prime *k* at least five, put $`m=k-1`$ and supply $`N=2^m-1`$ raw states in *k* equal odd bundles of size $`N/k`$. The existing cyclic-orbit partition is in the even-parity subspace of binary *k*-tuples. Identify that space with the native *m*-bit check space by deleting the last coordinate. Its source columns become the *m* complements of individual coordinate vectors, together with the all-one vector:

```math
s_i=\mathbf 1+e_i\quad(1\le i\le m),
\qquad s_k=\mathbf 1 .
```

The existing equal-size construction proves the choice of orbit representatives with these syndromes for every such prime. Equivalently a linear slot permutation preserves bundle sizes, but the *physical native check coordinates* remain fixed. This is not a free basis change of an already observed record.

For imperfect report bits we specify the enlarged phase-gadget circuit on an output and *m* checks, using every nonzero binary slot vector:

```math
U=\prod_{v\ne0}
\exp\!\left(-i\pi Z_{\rm out} Z_{\rm checks}^{v}/8\right).
```

On a check bitstring *x* the sum of the slot characters is

```math
\sum_{v\ne0}(-1)^{v\cdot x}
=\begin{cases}2^m-1&x=0,\\-1&x\ne0.\end{cases}
```

These two values differ by $`2^m`$, divisible by 16 for *m* at least four. Thus the ideal product acts as the same output phase rotation on every check branch, with the fixed ideal Clifford phase conversion, and leaves the checks unchanged. Faulty injections append their output-and-check Pauli as in the 15-to-1 model. This justifies the parity law even when a **nonzero true syndrome** is incorrectly reported as zero.

For this source family the sharp nonvanishing-yield order at each fixed *k* is

```math
F_*=\Theta\!\left(p^k+pr^{k-2}+p^{k-2}r
+qr+q^3+pq^2+p^2q\right).
```

For a burst history written as $`(x,z)`$ with *x* a binary *m*-tuple and *z* its last bit, if its weight $`j=|x|+z`$ is odd then its syndrome is $`\mathbf 1+x`$. Its Hamming weight is $`m-j+z`$. Except for all *k* bursts, the least weight at each odd *j* from one to $`k-2`$ is $`k-1-j`$, attained at `z=0`. The products

```math
p^j r^{k-1-j}
\quad(j=1,3,\ldots,k-2)
```

are bounded above by the larger of the two endpoint products, since their ratios form a geometric progression. The four mixed local terms have the same derivation as in the [five-source theorem](noisy-report-routing.md#converse-for-every-layout-and-acceptance-rule). Conversely all sources give an odd invisible history; at least one column has weight at most $`k-2`$ by the zero-sum condition; and either full rank gives an odd preimage of a unit syndrome of weight at most $`k-2`$, or a rank-deficient kernel contains such an odd history already. The same local-fault witnesses and nonvanishing-yield argument establish the converse for any odd-size partition at these fixed $`N,k,m`$.

Consequently if local noise is absent, keeping the ideal order $`p^k`$ requires and suffices that $`r=O(p^2)`$, independently of the fixed source count. Coordinate-column layouts (with weight-one native source columns) instead need $`r=O(p^{k-1})`$. With local noise, preserving that order requires additionally $`q=O(p^{k-2})`$. The construction retains the ideal bundle sizes and uses $`2^{k-1}-1`$ supplied states and $`k-1`$ native reports per attempt; there is no favorable large-*k* raw-state cost claim, and constants are not uniform in *k*.


The independence and nonvanishing-yield assumptions are the same as in the [five-source theorem](noisy-report-routing.md). No uniform-in-source-count constants or general noisy-Clifford threshold follow.

[Five-source theorem](noisy-report-routing.md) · [Equal-size construction](scaling.md) · [Verification](../verification/README.md)
