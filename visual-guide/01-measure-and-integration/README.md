[All topics](../README.md) · [Previous](../00-proofs-and-limits/README.md) · [Next](../02-linear-algebra/README.md)

# 01 · Measure and integration

**Can the area stay fixed when every point tends to zero?**

*What you need* — Intervals, limits and geometric sums from 00.

![Three rectangles with heights 2, 4 and 8 and widths one half, one quarter and one eighth, each of area one.](spikes.svg)

### Work in two different orders

Take $f_n(x)=n\mathbf{1}_{(0,1/n)}(x)$ on $[0,1]$ with ordinary length.

1. **Fix a point.** For $x>0$, choose an integer $N>1/x$. Once $n\ge N$, the point lies outside the rectangle. At zero the interval is open. The pointwise limit is zero everywhere.
2. **Measure the support.** The set on which the function is nonzero has length $1/n$. Every integral is $n(1/n)=1$.
3. **Check the missing hypothesis.** On each disjoint interval $(1/(k+1),1/k)$, a common nonnegative bound $g$ must dominate $f_k=k$ almost everywhere. This costs at least $k(1/k-1/(k+1))=1/(k+1)$ in area. The harmonic tail diverges. No integrable common bound exists.

### Count each piece once

![Three intervals with an overlap of length one in the first pair.](overlap.svg)

The lengths sum to $2+2+1.5$, with one unit counted twice. The union has length $4.5$. Disjoint pieces let us add exactly, as in the preceding lower bound.

### Compare with bounded functions

![Powers of x become flatter on the left while remaining fixed at the point one.](pointwise-limit.svg)

For $x^n$ on $[0,1]$, the endpoint $1$ survives. A single point has zero length and the constant $1$ bounds all the functions. Dominated convergence applies, giving the same answer as $\int_0^1 x^n\,dx=1/(n+1)\to0$.

![Lebl's illustration of a whole graph fitting between the two error curves around a limiting function.](lebl-uniform.svg)

[Jiří Lebl, *Basic Analysis I*, Figure 6.3](https://www.jirka.org/ra/html/sec_puconv.html#fig_uniformconv) · © Jiří Lebl · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · original SVG.

Uniform convergence needs one index that works over the entire domain. For the powers, choosing $x_n=2^{-1/n}$ gives error $1/2$ at every stage. The integrals still converge.

**Try it.** Replace the rectangle height by $\sqrt n$. Can you both compute the new area and find an integrable bound?

<details>
<summary>Check both approaches</summary>

The area becomes $1/\sqrt n$. On the active interval $x<1/n$, so $\sqrt n\le x^{-1/2}$. Take the bound to be zero at $x=0$. Its integral is $2$, and the pointwise limit is still zero.

</details>

## Read alongside the figures

- [Axler · Measure, Integration & Real Analysis, §2A, PDF p. 29](https://measure.axler.net/MIRA.pdf#page=29) · Start with coverings and the cost of overlapping intervals.
- [Axler · Theorem 3.31, PDF p. 107](https://measure.axler.net/MIRA.pdf#page=107) · Compare the dominating function hypothesis with the spike example.
- [Lebl · Basic Analysis I, §6.1, PDF p. 230](https://www.jirka.org/ra/realanal.pdf#page=230) · Use the error strip to distinguish uniform from pointwise convergence.

[Figure credits](../CREDITS.md) · [All topics](../README.md) · [Previous](../00-proofs-and-limits/README.md) · [Next](../02-linear-algebra/README.md)
