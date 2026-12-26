[All topics](../README.md) · [Previous](../07-brownian-motion/README.md) · [Next](../09-mixed-review/README.md)

# 08 · Jumps and harmonic functions

**How do jumps and boundary averages describe different kinds of change?**

*What you need* — Poisson counts from 06 and two-variable derivatives.

![The same three events are shown by count and by cumulative marks. The count increases every time but the signed total falls at the second jump.](arrivals.svg)

### Separate when from how much

Read the upper trace first. The three events occur at times $1$, $2.5$ and $4$. For the path shown, $N_1=1$ and $N_4=3$. The difference $N_4-N_1=2$ counts the arrivals in $(1,4]$. The open left end prevents double counting across adjacent time intervals.

In the lower trace, attach marks $+2,-1,+4$ to these same arrivals. The running total visits $2,1,5$. During $(1,4]$ the number of arrivals is two and the change in the running total is $-1+4=3$.

For a rate-$\lambda$ Poisson clock with independent, identically distributed marks $J_i$ independent of the clock, set $X_t=\sum_{i=1}^{N_t}J_i$. Suppose $E[J_i]=m$ and $\operatorname{Var}(J_i)=v<\infty$. Given $N_t=n$, the sum has mean $nm$ and variance $nv$. Averaging the variance and adding the variance of the conditional mean yields

$$
\operatorname{Var}(X_t)=\lambda t\,v+\lambda t\,m^2=\lambda t\,E[J_1^2].
$$

The second term measures uncertainty in how many jumps occur.

### Why averaging enters a boundary problem

Imagine a symmetric walk from an interior point. If $h$ is a probability of success at exit, conditioning on the next step gives $h$ as the average of its neighbors. In the plane, Brownian motion starting at the center of a disk exits uniformly around the circle by rotational symmetry. For continuous boundary payoffs, harmonic extension uses the corresponding circle average at the center.

![On the unit circle the signs of x squared minus y squared swap every quarter turn. The positive values of x squared plus y squared stay fixed.](circle.svg)

The length of a radial stroke encodes the absolute value. Each sector is labeled with the sign. On the unit circle, write $x=\cos\theta$ and $y=\sin\theta$. Then $x^2-y^2=\cos(2\theta)$ has average zero, matching the value at the origin. Its Laplacian is $2-2=0$ everywhere. By contrast, $x^2+y^2=1$ around the circle and equals zero at its center. Its Laplacian is $4$.

**One circle is only a test.** A mismatch rules out harmonicity in the disk. One match alone cannot establish it. For twice continuously differentiable functions, check the Laplacian throughout the domain.

**Try it.** A rate-four clock makes jumps of $+1$ or $-1$ with equal chances. Find the variance after three time units. Repeat for jumps that are always $+1$.

<details>
<summary>Locate the two sources of variance</summary>

The fair signs give $v=1$ and $m=0$. The deterministic jumps give $v=0$ and $m=1$. In both cases the variance is $12$, but in the second case all of it comes from the random count.

</details>

## Read alongside the figures

- [Gallager · Poisson processes, Figure 2.5, PDF p. 12](https://ocw.mit.edu/courses/6-262-discrete-stochastic-processes-spring-2011/3a19ce0e02d0008877351bfa24f3716a_MIT6_262S11_chap02.pdf#page=12) · Compare unit arrivals with bulk arrivals.
- [MIT 18.152 · Harmonic functions, PDF pp. 3–4](https://ocw.mit.edu/courses/18-152-introduction-to-partial-differential-equations-fall-2005/lecture1.pdf#page=3) · Follow the derivation of the mean value property.
- [Random Services, Compound Poisson processes](https://www.randomservices.org/random/poisson/Compound.html) · Compare the roles of the counting process and the jump sizes.

[Figure source](../source/08.tex) · [Figure credits](../CREDITS.md) · [All topics](../README.md) · [Previous](../07-brownian-motion/README.md) · [Next](../09-mixed-review/README.md)
