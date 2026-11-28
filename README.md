# Itô Calculus and Stochastic Integration

Presentation materials by **Junjie Xiong** for Math 199, introducing stochastic integration and its connection to mathematical finance.

## Materials

| Resource | Description |
| --- | --- |
| [Slides](slide.pdf) | Main presentation: quadratic variation, Itô's lemma, stochastic integrals, and geometric Brownian motion |
| [Handout](handout.pdf) | A compact reference for key formulas and results |
| [Full lecture notes](full_lecture_stochastic_calculus.pdf) | Detailed derivations and proofs |
| [Interactive notebook](demo.ipynb) | Python demonstrations with adjustable parameters |

## Topics

- Quadratic variation and the identity `(dB)² = dt`
- Itô's lemma and two approaches to key stochastic-integral derivations
- Itô versus Stratonovich integration
- Geometric Brownian motion and the Itô correction
- Itô isometry

## Notebook demonstrations

1. **Quadratic variation:** compare the sum of squared Brownian increments with the time horizon as the partition changes
2. **Random-walk scaling:** visualize the connection between scaled random walks and Brownian motion
3. **Geometric Brownian motion:** toggle the Itô correction and compare the resulting paths
4. **Stock-data example:** download recent price data and visualize prices and log returns

The first three demos use simulated data. The stock-data example uses `yfinance` and requires an internet connection.

## Run the notebook

Use Python 3 with JupyterLab, NumPy, Matplotlib, and ipywidgets:

```bash
python3 -m pip install jupyterlab numpy matplotlib ipywidgets
python3 -m jupyterlab demo.ipynb
```

Install the optional stock-data dependency before running the final demo:

```bash
python3 -m pip install yfinance
```

Run the setup cell first, then the demonstration cells in order. If you skip `yfinance`, also skip the stock-data section.

## Key identities

For standard Brownian motion starting at zero:

- **Quadratic variation:** the sum of squared increments converges to the elapsed time
- **Itô's lemma:** `df(B_t) = f′(B_t) dB_t + ½ f″(B_t) dt`
- **Brownian integral:** `∫₀ᵗ B_s dB_s = ½(B_t² - t)`
- **Geometric Brownian motion:** `S_t = S_0 exp((μ - σ²/2)t + σB_t)`
