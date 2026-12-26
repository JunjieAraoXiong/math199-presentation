# Math 199 · Visual guide

**Ten topic folders, 20 illustrated explanations and ten problems with worked answers.** Start with a question, follow the calculation, then try the problem before expanding its solution. Each chapter pairs a central idea on a dark background with a second argument on a light background. Zoom in on any figure to inspect the notation.

![Starting at the four terminal head counts, average siblings to get 1.5 and 0.5, then average those numbers to get one.](05-martingales/forecast.svg)

*Read the drawing from right to left.* Average the two outcomes after the first head to get 1.5. Do the same after the first tail to get 0.5. Their mean is 1. That backward calculation connects probability trees, conditional expectation and fair games.

## Choose a starting point

| Topic | Question to answer |
|---|---|
| [00 · Proofs, limits and calculus](00-proofs-and-limits/README.md) | When does every later term fit inside the error band? |
| [01 · Measure and integration](01-measure-and-integration/README.md) | Can the area stay fixed when the height tends to zero at every point? |
| [02 · Linear algebra and Hilbert spaces](02-linear-algebra/README.md) | Why must the best fit have a perpendicular residual? |
| [03 · Fourier series and transforms](03-fourier-analysis/README.md) | Which frequencies survive averaging? |
| [04 · Probability and distributions](04-probability/README.md) | Which probability changes when the condition is reversed? |
| [05 · Conditional expectation and martingales](05-martingales/README.md) | How can a forecast change and still be fair? |
| [06 · Markov chains and renewal](06-markov-chains/README.md) | How fast does a chain forget its starting state? |
| [07 · Random walks and Brownian motion](07-brownian-motion/README.md) | How much of two observations comes from the same noise? |
| [08 · Jumps and harmonic functions](08-jumps-and-harmonic-functions/README.md) | How do jumps and boundary averages describe different kinds of change? |
| [09 · Mixed review](09-mixed-review/README.md) | What changes when you ask for a waiting time instead of a probability? |

## Follow one idea across topics

- **Best approximation** — [perpendicular error](02-linear-algebra/README.md) → [frequencies as directions](03-fourier-analysis/README.md) → [forecasting from information](05-martingales/README.md).
- **Limits** — [a sequence inside an error band](00-proofs-and-limits/README.md) → [a shrinking spike with constant area](01-measure-and-integration/README.md) → [paths observed on finer grids](07-brownian-motion/README.md).
- **First visits** — [one-step transitions](06-markov-chains/README.md) → [hitting a barrier](07-brownian-motion/README.md) → [harmonic averages](08-jumps-and-harmonic-functions/README.md) → [one walk, two questions](09-mixed-review/README.md).

## Why the diagrams come in pairs

The first drawing asks you to notice a relationship. The next asks you to use it. In [conditional probability](04-probability/README.md), the same outcomes are highlighted twice, first by bag and then by color. In [mixed review](09-mixed-review/README.md), the same walk gives two different equations because a step costs time.

![The same 15 outcomes are grouped two ways. Four out of five in one conditional sample become four out of eight in the other.](04-probability/conditioning.svg)

The drawings use [TikZ and PGFPlots](source/README.md). All equations, curves and labels are editable in the TeX sources. The earlier course illustrations are available through [the figure credits](CREDITS.md).

## Reference shelf

Each folder links to the relevant PDF pages and tells you what to look for. The main texts are [Hammack on proof](https://richardhammack.github.io/BookOfProof/), [Lebl on analysis](https://www.jirka.org/ra/), [Strang on calculus](https://ocw.mit.edu/courses/res-18-001-calculus-fall-2023/resources/mitres_18_001_f17_full_book_pdf/), [Axler on measure and integration](https://measure.axler.net/) and [Axler on linear algebra](https://linear.axler.net/). The later folders use selected MIT OpenCourseWare lectures, interactive examples and probability references.

[All 19 PDF readings, additional resources and figure credits](CREDITS.md) · Page numbers refer to the PDF viewer. If a browser ignores the page link, use the indicated section or figure number.
