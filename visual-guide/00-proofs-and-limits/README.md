[All topics](../README.md) · [Next](../01-measure-and-integration/README.md)

# 00 · Proofs, limits and calculus

**When does every later term fit inside the error band?**

*What you need* — Basic algebra, inequalities and fractions.

![Alternating terms enter the strict interval from minus 0.2 to plus 0.2 permanently at n equals 6.](epsilon.svg)

### Read the quantifiers in order

1. Someone else chooses a tolerance $\varepsilon>0$. Draw two horizontal lines at distance $\varepsilon$ from the proposed limit.
2. You choose a starting index $N$. For $a_n=(-1)^n/n$, the distance to zero is $1/n$, so choose $N=\lfloor1/\varepsilon\rfloor+1$. The extra one matters when $1/\varepsilon$ is an integer.
3. For **every** $n\ge N$, the inequality $1/n\le1/N<\varepsilon$ holds. That last comparison proves the claim for the entire infinite tail.

### What counts as an endpoint?

![A contains minus one but excludes two. B excludes zero but contains three. Their intersection excludes both endpoints.](intervals.svg)

An open circle means equality fails the test. Here $A=[-1,2)$ and $B=(0,3]$. Their intersection is $(0,2)$. The same strict comparison rules out $n=5$ at tolerance $0.2$.

### One sequence, two pictures

![Lebl's drawing of ten sequence values on a graph and on a single number line.](lebl-sequence.svg)

[Jiří Lebl, *Basic Analysis I*, Figure 2.1](https://www.jirka.org/ra/html/sec_seqsandlims.html#figsequenceconvergence) · © Jiří Lebl · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · original SVG.

The upper graph retains the order of the terms. The lower line shows distances from the limit. To prove convergence, use both ideas together.

### Connect the sequence to calculus

For $f(x)=x^2$ at $x=1$, the difference quotient is $((1+h)^2-1)/h=2+h$ for $h\ne0$. Its distance from the derivative $2$ is exactly $|h|$. Choosing $0<|h|<\varepsilon$ controls the error for every sufficiently small step.

**Try it.** For $a_n=(-1)^n/n$, what is the first valid $N$ when $\varepsilon=1/8$? What if the test allows equality?

<details>
<summary>Check the boundary</summary>

The strict test gives $N=9$ because the eighth term is exactly $1/8$ away. The non-strict test gives $N=8$. Either test can define convergence if used for every positive tolerance.

</details>

## Read alongside the figures

- [Hammack · Book of Proof, §1.7, PDF p. 34](https://richardhammack.github.io/BookOfProof/Main.pdf#page=34) · Translate one Venn diagram into a membership test. For proof techniques continue to Chapters 4–6.
- [Lebl · Basic Analysis I, §2.1, PDF p. 52](https://www.jirka.org/ra/realanal.pdf#page=52) · Compare the order of the quantifiers with the shaded band.
- [Strang · Calculus, §4.1, PDF p. 217](https://ocw.mit.edu/courses/res-18-001-calculus-fall-2023/mitres_18_001_f17_full_book.pdf#page=217) · Move from one rate of change to the chain rule.

[Figure credits](../CREDITS.md) · [All topics](../README.md) · [Next](../01-measure-and-integration/README.md)
