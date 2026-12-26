[All topics](../README.md) · [Previous](../03-fourier-analysis/README.md) · [Next](../05-martingales/README.md)

# 04 · Probability and distributions

**Which probability changes when the condition is reversed?**

*What you need* — Fractions and the distinction between unions and intersections.

![Fifteen equally weighted squares. The ten squares in bag L and the five in bag H each include four red outcomes.](bayes-units.svg)

### Pick the denominator before counting

Choose bag L with probability $2/3$ or bag H with probability $1/3$. The bags have red proportions $2/5$ and $4/5$. To visualize the full experiment, give L ten equally weighted squares and H five.

1. Given **H**, restrict attention to the five squares in the second row. Four are red, so $P(R\mid H)=4/5$.
2. Given **red**, keep all eight red squares. Four are in H, so $P(H\mid R)=1/2$.
3. Check the same calculation without drawing squares. Each branch leading to red has probability $4/15$. Their sum is $8/15$, so the H share is $(4/15)/(8/15)$.

![A probability tree multiplies each bag probability by the conditional color probabilities to give four joint probabilities.](bayes.svg)

### Distinguish mass from cumulative probability

In a **different experiment**, draw two counters without replacement from two red and three blue counters. Of the ten possible unordered pairs, three are all blue, six are mixed and one is all red. Let $X$ count red counters.

![The CDF of the number of red counters jumps to 0.3, 0.9 and 1 at zero, one and two.](cdf.svg)

Read $P(X\le1)=0.9$ from the height. Read $P(X=1)=0.9-0.3=0.6$ from the jump.

### Independence as a proportion

![Alternating quarters A and B on a uniform interval. The first half D contains equal amounts of A and B.](independent-sets.svg)

With a uniform draw on the unit interval, $P(A)=1/2$ and $P(A\mid D)=(1/4)/(1/2)=1/2$. Learning that the point lies in the first half leaves the fraction of A unchanged. By contrast, A and B are disjoint events of positive probability.

**Try it.** In the bag experiment, change the prior probabilities to $1/2$ each. If the draw is red, what is the chance it came from H?

<details>
<summary>Rebuild the two red branches</summary>

L contributes $(1/2)(2/5)=1/5$ and H contributes $(1/2)(4/5)=2/5$. The posterior probability of H is $(2/5)/(3/5)=2/3$. The likelihoods stayed fixed while the prior changed.

</details>

## Read alongside the figures

- [MIT 18.05 · Probability readings, PDF pp. 21–22](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_probability.pdf#page=21) · Compare the branching rule with the urn tree, then find Bayes’ theorem on the following pages.
- [MIT 18.05 · Discrete random variables, PDF pp. 28–39](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_probability.pdf#page=28) · Match a mass function to its cumulative steps.
- [MIT 18.05 · Covariance and correlation, PDF pp. 103–111](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_probability.pdf#page=103) · Review why uncorrelated variables need not be independent.
- [Seeing Theory, Compound probability](https://seeing-theory.brown.edu/compound-probability/index.html) · Change a conditioning region and watch the denominator change.

[Figure credits](../CREDITS.md) · [All topics](../README.md) · [Previous](../03-fourier-analysis/README.md) · [Next](../05-martingales/README.md)
