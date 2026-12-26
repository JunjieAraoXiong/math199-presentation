[All topics](../README.md) · [Previous](../02-linear-algebra/README.md) · [Next](../04-probability/README.md)

# 03 · Fourier series and transforms

**Which frequencies survive averaging?**

*What you need* — Projection from 02 and elementary integration from 00.

![A moving window covers a positive half-wave of cosine and a full period of the twice-frequency cosine.](filter.svg)

### Predict the output before integrating

Center an interval of width $\pi$ at time $t$ and average $f(t)=\cos t+\cos(2t)$ over it. At $t=0$ the slower tone contributes a positive lobe. The faster tone completes a full period.

For any nonzero frequency $k$, integrating $\cos(ks)$ gives $\sin(ks)/k$. Subtract the endpoint values and use the sine difference identity.

$$
\frac{1}{\pi}\int_{t-\pi/2}^{t+\pi/2}\cos(ks)\,ds
=\frac{2\sin(k\pi/2)}{k\pi}\cos(kt).
$$

At $k=1$ the multiplier is $2/\pi$. At $k=2$ it vanishes for every window position. A constant passes through unchanged.

### Recognize the same ideas in the course drawings

![A unit vector turns while its horizontal and vertical coordinates trace cosine and sine.](unit-circle.svg)

A full rotation advances the phase by $2\pi$. Doubling the angular speed halves the period.

![Two Fourier sums near a jump, with overshoot getting narrower as more frequencies enter.](gibbs.svg)

At the jump the symmetric partial sums shown here meet the midpoint. Their nearby overshoot becomes narrower as more harmonics are included. This is the Gibbs phenomenon.

![The rectangular pulse between minus pi and pi and a signed sinc profile with zeros at nonzero integers.](pulse.svg)

With the unitary transform, the pulse has transform $\sqrt{2/\pi}\sin(\pi\lambda)/\lambda$. At zero take the limit. A wider pulse places the first zero closer to zero.

![Transform of the same pulse multiplied by cosine of three t, showing two shifted lobes near minus three and three.](windowed-cosine.svg)

Writing the cosine as two complex exponentials shifts two half-strength copies of that pulse transform to frequencies $-3$ and $3$.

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

[Figure credits](../CREDITS.md) · [All topics](../README.md) · [Previous](../02-linear-algebra/README.md) · [Next](../04-probability/README.md)
