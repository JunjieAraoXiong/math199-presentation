[All topics](../README.md) · [Previous](../04-probability/README.md) · [Next](../06-markov-chains/README.md)

# 05 · Conditional expectation and martingales

**How can a forecast change and still be fair?**

*What you need* — Conditional probability from 04 and projection from 02.

![Starting at the four terminal head counts, average siblings to get 1.5 and 0.5, then average those numbers to get one.](forecast.svg)

### First decide what is observable

Let $Y$ be the total number of heads in two independent fair tosses. Before either toss we know only that the final result lies in $\{HH,HT,TH,TT\}$. After the first toss we can distinguish two groups. After both tosses we know the result.

A partition into $k$ distinguishable blocks gives $2^k$ events by taking all unions of blocks. The increasing families of events are the filtration $\mathcal F_0\subseteq\mathcal F_1\subseteq\mathcal F_2$.

### Average the final values within each block

| What is known | Possible final counts | Conditional mean |
|---|---|---|
| Neither toss | 2, 1, 1, 0 | 1 |
| First toss H | 2, 1 | 1.5 |
| First toss T | 1, 0 | 0.5 |
| Both tosses | The observed count | $Y$ |

Write $M_n=E[Y\mid\mathcal F_n]$. Each value is determined by information already available and is bounded by two. Averaging the next forecast within the current block returns the current forecast. For instance, $(1.5+0.5)/2=1$. This verifies the martingale property on the tree.

### What stopping can change

Stop after the first head or after toss two, whichever occurs first. The rule uses only observations so far, and the stopping time is bounded. The stopped forecast is $1.5$ on H, $1$ on TH and $0$ on TT. Its mean is $(1/2)(1.5)+(1/4)(1)+(1/4)(0)=1$.

**Try it.** What happens if you look at both tosses and then select whichever of $M_1$ and $M_2$ was larger?

<details>
<summary>Find the hidden information</summary>

![A valid stopping rule agrees on whether to stop after H across HH and HT. Choosing the larger forecast requires looking ahead.](information.svg)

The four maxima in the order HH, HT, TH, TT are $2,1.5,1,0.5$. Their mean is $5/4$. On H you would need the second toss to decide whether to keep the first forecast. The selection rule fails the stopping-time test, so the bounded stopping theorem does not apply.

</details>

## Read alongside the figures

- [MIT 6.436J · Conditional expectations, PDF pp. 1–5](https://ocw.mit.edu/courses/6-436j-fundamentals-of-probability-fall-2018/c1ab69cb198badcebee42d5880784439_MIT6_436JF18_rec3.pdf#page=1) · Compute a conditional mean before using random-variable notation.
- [MIT 6.436J · Martingales I, PDF p. 3](https://ocw.mit.edu/courses/6-436j-fundamentals-of-probability-fall-2018/d734a5f3c245eef581b2937b53d8e6dd_MIT6_436JF18_lec25.pdf#page=3) · Connect the tree calculation to the tower property.
- [MIT 6.436J · Martingales II, PDF pp. 3–4](https://ocw.mit.edu/courses/6-436j-fundamentals-of-probability-fall-2018/f8ffbc1a27d17d83aaca980fc499d477_MIT6_436JF18_lec26.pdf#page=3) · Read the stopping hypotheses before using the gambler’s ruin formulas.
- [Random Services, Martingales](https://randomservices.org/random/martingales/index.html) · Compare the definition of a fair game with the conditional means in the table.

[Figure source](../source/05.tex) · [Figure credits](../CREDITS.md) · [All topics](../README.md) · [Previous](../04-probability/README.md) · [Next](../06-markov-chains/README.md)
