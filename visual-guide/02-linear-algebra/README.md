[All topics](../README.md) · [Previous](../01-measure-and-integration/README.md) · [Next](../03-fourier-analysis/README.md)

# 02 · Linear algebra and Hilbert spaces

**Why must the best fit have a perpendicular residual?**

*What you need* — Simultaneous equations and sums of squares.

![Projection onto the horizontal axis and the associated squared-error parabola with its minimum at t equals 3.](minimum.svg)

### Minimize a distance two ways

A target $x=(3,2)$ must be approximated by a point $y=(t,0)$ on the horizontal line. The error is $(3-t,2)$. Its squared length is $(3-t)^2+4$. The only free term is nonnegative and vanishes exactly at $t=3$.

![Vector x splits into its horizontal projection p and a perpendicular residual x minus p.](projection.svg)

For a closed subspace $M$ of a Hilbert space, let $p\in M$ and suppose $x-p$ is perpendicular to every vector in $M$. For any candidate $y\in M$, the vector $p-y$ also lies in $M$. Pythagoras gives

$$
\|x-y\|^2=\|x-p\|^2+\|p-y\|^2.
$$

The last term measures the cost of changing the fit. This proves optimality and uniqueness once you have found such a $p$. In infinite dimensions, closedness is what guarantees that the nearest point exists for every target.

### From coordinates to a fitted line

![Two copies of vector (2,1) followed by three copies of (1,2) reach (7,8).](vectors.svg)

Every allowed prediction is a linear combination of the chosen directions. The picture gives $2(2,1)+3(1,2)=(7,8)$. For a line fitted at times $-1,0,1$, the directions become $u=(1,1,1)$ and $v=(-1,0,1)$.

![Three measurements at times minus one, zero and one with vertical residuals to a line of slope 1.5.](least-squares.svg)

The observations are $y=(2,5,5)$. Since $u\cdot v=0$, dividing $y\cdot u$ and $y\cdot v$ by the respective squared lengths gives intercept $4$ and slope $3/2$. The residual $(-1/2,1,-1/2)$ has zero dot product with both directions. The orthogonality lives in the three-dimensional space of readings.

**Try it.** Fit the same observations with a constant. How much squared error does adding the slope remove?

<details>
<summary>Compare the errors</summary>

The best constant is the mean $4$, with squared error $4+1+1=6$. The fitted line leaves $1/4+1+1/4=3/2$. Adding the slope removes $9/2$, exactly the squared length of the added vector $(3/2)v$.

</details>

## Read alongside the figures

- [Strang · Calculus, §11.2, PDF p. 489](https://ocw.mit.edu/courses/res-18-001-calculus-fall-2023/mitres_18_001_f17_full_book.pdf#page=489) · Review perpendicular directions and projections.
- [Axler · Linear Algebra Done Right, §6C, PDF pp. 228–232](https://linear.axler.net/LADR4e.pdf#page=228) · Follow the projection definition to the closest-point proof on p. 231.
- [Axler · Measure, Integration & Real Analysis, §8B, PDF p. 239](https://measure.axler.net/MIRA.pdf#page=239) · See how orthogonality works for functions.
- [3Blue1Brown, Dot products and duality](https://www.3blue1brown.com/lessons/dot-products/) · Pause at the projection and predict which vectors have negative dot product.

[Figure credits](../CREDITS.md) · [All topics](../README.md) · [Previous](../01-measure-and-integration/README.md) · [Next](../03-fourier-analysis/README.md)
