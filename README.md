# Math 199 Presentation: Ito Calculus

**Author:** Junjie Xiong

A presentation on Ito calculus and stochastic integration, covering the key concepts needed for mathematical finance.

## Contents

### [Slides (PDF)](slides.pdf)
The main presentation slides covering:
- Quadratic variation and why (dB)^2 = dt
- Ito's Lemma
- Key integral derivations (two methods)
- Ito vs Stratonovich integrals
- Geometric Brownian Motion
- Ito isometry

### [Handout (PDF)](handout.pdf)
A condensed reference sheet with key formulas and results.

### [Full Lecture Notes (PDF)](full_lecture_stochastic_calculus.pdf)
Comprehensive lecture notes with detailed derivations and proofs.

### [Interactive Demo (Jupyter Notebook)](demo.ipynb)
Python notebook with interactive visualizations:
- Quadratic variation convergence demo
- Random walk to Brownian motion scaling
- Geometric Brownian motion with/without Ito correction
- Real stock data analysis

## Key Results

1. **Quadratic Variation:** sum of (Delta B)^2 converges to T as partition refines
2. **Ito's Lemma:** df = f' dB + (1/2) f'' dt
3. **Key Integral:** integral of B dB = (1/2)B^2 - t/2
4. **GBM Solution:** S_t = S_0 exp[(mu - sigma^2/2)t + sigma B_t]

## Requirements

For the Jupyter notebook:
- Python 3
- numpy
- matplotlib
- ipywidgets
- yfinance (optional, for real stock data)
