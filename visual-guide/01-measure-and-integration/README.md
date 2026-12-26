[All topics](../README.md) · [Previous](../00-proofs-and-limits/README.md) · [Next](../02-linear-algebra/README.md)

# 01 · Measure and integration

**Can the area stay fixed when the height tends to zero at every point?**

*What you need* — Intervals, limits and geometric sums from 00.

![Three rectangles double in height and halve in width while keeping their area equal to one.](concentration.svg)

### Work in two different orders

Take $f_n(x)=n\mathbf{1}_{(0,1/n)}(x)$ on $[0,1]$ with ordinary length.

1. **Fix a point.** For $x>0$, choose an integer $N>1/x$. Once $n\ge N$, the point lies outside the rectangle. At zero the interval is open. The pointwise limit is zero everywhere.
2. **Measure the support.** The set on which the function is nonzero has length $1/n$. Every integral is $n(1/n)=1$.
3. **Check the missing hypothesis.** On each disjoint interval $(1/(k+1),1/k)$, a common nonnegative bound $g$ must dominate $f_k=k$ almost everywhere. This costs at least $k(1/k-1/(k+1))=1/(k+1)$ in area. The harmonic tail diverges. No integrable common bound exists.

### Count each piece once

For the three intervals $(0,2)$, $(1,3)$ and $(4,5.5)$, the lengths sum to $2+2+1.5$, with one unit counted twice. The union has length $4.5$. Disjoint pieces let us add exactly, as in the preceding lower bound.

### Compare with bounded functions

![As powers of x steepen near one, their intersections with the horizontal line at one half move right.](moving-error.svg)

First ignore the right endpoint and follow the four dots in the figure. Then restore the endpoint. For $x^n$ on $[0,1]$, the endpoint $1$ survives. A single point has zero length and the constant $1$ bounds all the functions. Dominated convergence applies, giving the same answer as $\int_0^1 x^n\,dx=1/(n+1)\to0$.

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

[Figure source](../source/01.tex) · [Figure credits](../CREDITS.md) · [All topics](../README.md) · [Previous](../00-proofs-and-limits/README.md) · [Next](../02-linear-algebra/README.md)
