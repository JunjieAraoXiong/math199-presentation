[All topics](../README.md) · [Previous](../08-jumps-and-harmonic-functions/README.md)

# 09 · Mixed review

**What changes when you ask for a waiting time instead of a probability?**

*What you need* — Conditional means from 05 and transition rules from 06.

![A line joins the success probabilities on a corridor of length five. Starting at two gives a probability of two fifths.](boundary.svg)

### Solve a single problem from four directions

A particle starts at $2$ on the integer segment from $0$ to $5$. Each step independently moves left or right with equal probability. Stop at the first endpoint. Call the stopping time $T$.

**1. Identify the boundary data.** Write $h_i$ for the probability of reaching $5$ first from $i$, and $m_i$ for the expected time to either endpoint. At $0$ success is impossible. At $5$ success is certain. At either endpoint no more time is required.

$$
h_0=0,\quad h_5=1,\qquad m_0=m_5=0.
$$

![The plotted mean times are zero, four, six, six, four and zero. At two, the mean wait of six sits one unit above its neighbors’ average.](duration.svg)

**2. Condition on the first step.** At an interior point one step of time passes even if the walk exits immediately.

$$
h_i=\tfrac12(h_{i-1}+h_{i+1}),\qquad
m_i=1+\tfrac12(m_{i-1}+m_{i+1}).
$$

**3. Solve using differences.** The first equation makes successive increments equal, so $h_i=i/5$. In the second equation, $m_{i+1}-2m_i+m_{i-1}=-2$. The term $-i^2$ has this second difference. Add a straight line to meet both endpoint conditions. This gives $m_i=i(5-i)$.

**4. Check by stopping.** From any interior state four consecutive positive steps force an exit. Thus $P(T>4k)\le(15/16)^k$, giving finite mean time. The stopped position $S_{T\wedge n}$ is bounded between zero and five. Apply bounded stopping first to $S_n$ and then to $S_n^2-n$. Let $n$ tend to infinity using bounded convergence for the positions and monotone convergence for the times.

$$
5P(S_T=5)=2,\qquad E[T]=25P(S_T=5)-2^2=6.
$$

### When you get stuck

| Symptom | Picture to revisit | First move |
|---|---|---|
| A limit test fails only at an endpoint | [Error band](../00-proofs-and-limits/cutoff.svg) | Check strict inequality. |
| A pointwise limit loses area | [Shrinking rectangles](../01-measure-and-integration/concentration.svg) | Multiply height by width. |
| A fit looks plausible | [Perpendicular error](../02-linear-algebra/geometry.svg) | Test the residual against every allowed direction. |
| A frequency vanishes | [Moving average](../03-fourier-analysis/cancellation.svg) | Count cycles inside the window. |
| A conditional probability seems reversed | [Equally weighted squares](../04-probability/conditioning.svg) | Restrict to the observed event. |
| A stopping rule seems too profitable | [Decision table](../05-martingales/information.svg) | Identify the information available at the decision. |
| A process has several possible next states | [Two starting states](../06-markov-chains/mixing.svg) | Condition on the first step. |
| A barrier and an endpoint give different answers | [Reflection](../07-brownian-motion/barrier.svg) | Pair paths after the first hit. |
| A boundary average seems wrong | [Two circles](../08-jumps-and-harmonic-functions/circle.svg) | Compare the center and the circle mean. |

**Try it.** Start instead at $3$. Which answer changes? Verify the time equation at $3$ directly from the plotted values.

<details>
<summary>Check the symmetry</summary>

The success chance increases to $3/5$. The mean time remains $6$ because reflection across the midpoint swaps the endpoints. The recurrence gives $1+(6+4)/2=6$.

</details>

## Read alongside the figures

- [MIT 18.S096 · Random walk boundaries, PDF p. 3](https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/f5784e4facf3de690210d17c97358eba_MIT18_S096F13_lecnote5.pdf#page=3) · Translate the starting point to zero and compare the two barriers.
- [MIT 6.436J · Optional stopping, PDF pp. 3–4](https://ocw.mit.edu/courses/6-436j-fundamentals-of-probability-fall-2018/f8ffbc1a27d17d83aaca980fc499d477_MIT6_436JF18_lec26.pdf#page=3) · Check why a bounded stopped position helps when the time is unbounded.

[Figure source](../source/09.tex) · [Figure credits](../CREDITS.md) · [All topics](../README.md) · [Previous](../08-jumps-and-harmonic-functions/README.md)
