[All topics](../README.md) · [Previous](../02-linear-algebra/README.md) · [Next](../04-probability/README.md)

# 03 · Fourier series and transforms

**Which frequencies survive averaging?**

*What you need* — Projection from 02 and elementary integration from 00.

![The same window contains a positive half-cycle for the first tone and balanced positive and negative areas for the second.](cancellation.svg)

### Predict the output before integrating

Center an interval of width $\pi$ at time $t$ and average $f(t)=\cos t+\cos(2t)$ over it. At $t=0$ the slower tone contributes a positive lobe. The faster tone completes a full period.

For any nonzero frequency $k$, integrating $\cos(ks)$ gives $\sin(ks)/k$. Subtract the endpoint values and use the sine difference identity.

$$
\frac{1}{\pi}\int_{t-\pi/2}^{t+\pi/2}\cos(ks)\,ds
=\frac{2\sin(k\pi/2)}{k\pi}\cos(kt).
$$

At $k=1$ the multiplier is $2/\pi$. At $k=2$ it vanishes for every window position. A constant passes through unchanged.

### Why a window turns a tone into several lobes

![A rectangular window has a sinc spectrum. Multiplication by cosine of three t produces two copies shifted by three, each with half the amplitude.](spectrum.svg)

Let $r(t)=\mathbf 1_{[-\pi,\pi]}(t)$. With the unitary Fourier transform, $\widehat r(\lambda)=\sqrt{2/\pi}\sin(\pi\lambda)/\lambda$. At zero take the limit. The two plots use the same vertical scale for signed amplitude.

Writing the cosine as two complex exponentials shifts two half-strength copies of that pulse transform to frequencies $-3$ and $3$. Each shift follows directly from inserting the exponential into the integral.

$$
\widehat{r(t)\cos(3t)}(\lambda)
=\tfrac12\widehat r(\lambda-3)+\tfrac12\widehat r(\lambda+3).
$$

A wider window makes each central lobe narrower. For a pulse on $[-T,T]$, its first positive zero is $\pi/T$ before shifting.

**Try it.** What happens to $\cos(3t)$ under the same moving average?

<details>
<summary>Check the sign</summary>

The multiplier is $-2/(3\pi)$. The signal gets smaller and reverses sign. A negative multiplier is different from removing a frequency.

</details>

## Read alongside the figures

- [MIT ES.1803 · Complex Fourier series, PDF pp. 1–3](https://ocw.mit.edu/courses/es-1803-differential-equations-spring-2024/mites_1803_s24_fourier_complex.pdf#page=1) · Compare the complex coefficient formula with orthogonal projection.
- [MIT 18.303 · Heat flow, PDF pp. 5–6](https://ocw.mit.edu/courses/18-303-linear-partial-differential-equations-fall-2006/ffeff4a86a9d709cc6c394e99124c9bf_fourtran.pdf#page=5) · Compare the successive profiles as the initial peak spreads.
- [MIT 18.303 · Convolution, PDF pp. 9–10](https://ocw.mit.edu/courses/18-303-linear-partial-differential-equations-fall-2006/ffeff4a86a9d709cc6c394e99124c9bf_fourtran.pdf#page=9) · The handout uses a positive exponent and a different prefactor for its forward transform. Compare conventions first.
- [3Blue1Brown, Fourier transforms](https://www.3blue1brown.com/lessons/fourier-transforms/) · Follow how winding a signal around a circle reveals its frequencies.

[Figure source](../source/03.tex) · [Figure credits](../CREDITS.md) · [All topics](../README.md) · [Previous](../02-linear-algebra/README.md) · [Next](../04-probability/README.md)
