[All topics](../README.md) · [Previous](../06-markov-chains/README.md) · [Next](../08-jumps-and-harmonic-functions/README.md)

# 07 · Random walks and Brownian motion

**How much of two observations comes from the same noise?**

*What you need* — Independent sums from 04 and convergence from 00.

![The observation at time one uses U. The observation at time four uses the same U and an independent increment V of variance three.](shared-time.svg)

### Build the covariance from disjoint time intervals

For standard Brownian motion, an increment over an interval of length $h$ is centered normal with variance $h$. Increments on disjoint time intervals are independent. Let $U=B_1$ and $V=B_4-B_1$.

1. Independence gives $\operatorname{Cov}(U,V)=0$.
2. Thus $\operatorname{Cov}(B_1,B_4)=\operatorname{Cov}(U,U+V)=1$.
3. For $0\le s\le t$, split at $s$. The common part has variance $s$, so the general answer is $\min(s,t)$.

For jointly Gaussian observations, subtracting the best linear predictor gives an independent residual. Here $\operatorname{Cov}(B_1-aB_4,B_4)=1-4a$. Set $a=1/4$. The remaining variance is $1-2(1/4)+4(1/4)^2=3/4$. Given $B_4=y$, the law of $B_1$ is normal with mean $y/4$ and variance $3/4$.

### Decide whether the question concerns one time or the whole path

![A single simulation shown on grids of two, eight and 128 intervals. Finer grids reveal additional changes between old points.](refinement.svg)

A coarse sampling grid can miss a crossing between observations. This is why the distribution of the endpoint alone cannot answer a question about the path maximum without another argument.

![Two paths agree until hitting level a and then reflect across that level, ending on opposite sides.](reflection.svg)

For $a>0$, reflect the segment after the first hit of $a$. By the strong Markov property and symmetry, the paths that hit and finish below have the same probability as those finishing above. The normal endpoint has zero probability of equaling the barrier. Consequently, for $t>0$,

$$
P\!\left(\max_{0\le s\le t}B_s\ge a\right)=2[1-\Phi(a/\sqrt t)].
$$

Here $\Phi$ is the standard normal cumulative distribution function.

**Try it.** For the barrier $a=2$ and deadline $t=4$, what is the difference between crossing before the deadline and finishing above the barrier?

<details>
<summary>Standardize the endpoint</summary>

The endpoint standard deviation is $2$. The endpoint tail is $1-\Phi(1)\approx0.1587$. The crossing probability is twice that, approximately $0.3173$. Their difference is the mass of paths that hit but finish below the barrier.

</details>

## Read alongside the figures

- [MIT 18.S096 · Stochastic Processes I, PDF pp. 2–3](https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/f5784e4facf3de690210d17c97358eba_MIT18_S096F13_lecnote5.pdf#page=2) · Begin with a discrete walk and a boundary event.
- [MIT 18.175 · Characteristic functions, PDF pp. 10–11](https://ocw.mit.edu/courses/18-175-theory-of-probability-spring-2014/20b9ab92704112083d78d0af846ac13f_MIT18_175S14_Lecture15.pdf#page=11) · Check which limit theorem yields the normal marginal.
- [MIT 18.642 · Brownian motion, PDF pp. 35–39](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/mit18_642_f24_lec14_1.pdf#page=35) · Follow the reflected path through the maximum formula.
- [Random Services, Standard Brownian motion](https://www.randomservices.org/random/brown/Standard.html) · Review the covariance of the process and compare its paths with the three grids.

[Figure credits](../CREDITS.md) · [All topics](../README.md) · [Previous](../06-markov-chains/README.md) · [Next](../08-jumps-and-harmonic-functions/README.md)
