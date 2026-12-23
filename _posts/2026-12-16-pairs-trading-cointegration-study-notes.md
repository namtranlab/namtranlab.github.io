---
layout: distill
title: "Pairs Trading with Cointegration: Study Notes on a Crypto Paper"
description: The big picture of Tadi and Kortchemski (2021) in the paper's own notation, from unit-root tests and the OU half-life to the trading rules.
tags: Quantitative Trading
giscus_comments: true
date: 2026-12-16
featured: false
hidden: false
thumbnail: /assets/img/pairs-trading/trading-the-spread.png

authors:
  - name: Nam Tran
    url: "/"
    affiliations:
      name: MSE, NTU

toc:
  - name: "Notation"
  - name: "The big picture"
  - name: "Unit roots and cointegration"
  - name: "Mean reversion and half-life"
  - name: "The trading strategy"
  - name: "Results and assessment"
  - name: "References"

_styles: >
  d-article p.table-caption {
    font-size: 13px;
    line-height: 1.5em;
    margin-bottom: 0.5rem;
  }
  d-article p.table-caption, d-article figure[id] {
    scroll-margin-top: 70px;
  }
  d-article figure img {
    height: auto;
  }
  d-article div.highlighter-rouge {
    margin-bottom: 1rem;
  }
  d-article div.highlighter-rouge pre, d-article div.highlighter-rouge pre code {
    font-size: 13px;
    line-height: 1.5;
  }
  d-article div.highlighter-rouge pre {
    margin-bottom: 0;
    padding: 10px 12px;
  }
  d-article div.language-text pre {
    background: none;
    border-left: 3px solid var(--global-divider-color);
    border-radius: 0;
    padding: 2px 12px;
  }
  d-article div.language-text pre code {
    color: var(--global-text-color);
  }
  d-article div.language-python .token.comment, d-article div.language-python .token.triple-quoted-string {
    opacity: 0.6;
  }
  d-article details {
    margin-bottom: 1.5rem;
  }
  d-article figcaption {
    color: var(--global-text-color);
    opacity: 0.8;
  }
  @media (min-width: 768px) and (max-width: 1179px) {
    d-article > figure, d-article > details, d-article > div.highlighter-rouge {
      grid-column: text-start / page-end;
    }
  }
  @media (min-width: 768px) and (max-width: 999px) {
    d-article div.highlighter-rouge pre, d-article div.highlighter-rouge pre code {
      font-size: 12px;
    }
  }
---

> Masood Tadi and Irina Kortchemski, *Evaluation of Dynamic Cointegration-Based Pairs Trading Strategy in the Cryptocurrency Market*, Studies in Economics and Finance (2021). [arXiv:2109.10662](https://arxiv.org/abs/2109.10662)

## Notation {#notation}

### Symbols table

**Table 1.** Symbols used in these notes.
{: .table-caption #table-1}

| Symbol | Meaning |
|---|---|
| $$P^i_t$$ | Price of contract $$i$$ at minute $$t$$ |
| $$\mathbf{P}_t$$ | Price vector $$(P^1_t,\dots,P^n_t)^\top$$ |
| $$S_t$$ | Spread of the pair or basket: what we trade. In price units. Not the bid-ask spread $$s$$ |
| $$\beta,\ \alpha$$ | Hedge ratio and intercept, by OLS |
| $$w_i,\ c$$ | Integer weights and constant of the spread |
| $$q$$ | Position in the spread: $$-1$$, $$0$$ or $$+1$$ |
| $$\phi_i,\ p$$ | AR coefficients, lag order |
| $$\gamma_1 = \phi_1 - 1$$ | Dickey-Fuller coefficient (the pull) |
| $$\gamma_j$$ | Coefficients of the lagged differences in the ADF (there, $$\gamma_1$$ is one of these, not the pull) |
| $$\varepsilon_t$$ | Shock (random kick) |
| $$\sigma_\varepsilon$$ | Standard deviation of the shock |
| $$\hat\gamma_1,\ \hat\beta,\ \dots$$ | A hat marks an estimate from data. Without the hat, it is the true unknown value |
| $$\tau$$ | DF t-statistic, $$\hat\gamma_1/SE(\hat\gamma_1)$$ |
| $$\alpha$$ | Significance level (same letter as the intercept, but the context tells them apart) |
| $$\tau_\alpha$$ | Critical value of $$\tau$$ at level $$\alpha$$ |
| $$G(\,\cdot\,;\theta,c)$$ | Switch of the nonlinear models: the fraction of the linear pull that is on, from 0 (off) to 1 (fully on). For ESTAR, $$\theta$$ is its speed and $$c$$ its centre (not the OU speed or the spread constant) |
| $$\delta = \gamma_1\theta$$ | KSS coefficient |
| $$\Pi_0,\ \Pi_i,\ \Pi,\ \Gamma_i,\ r$$ | VAR/VECM matrices, cointegration rank |
| $$\mathbf{a}$$ | Adjustment speeds, $$\Pi = \mathbf{a}\,\mathbf{w}^\top$$ |
| $$\hat\nu_i$$ | Johansen eigenvalues: how strongly each candidate spread predicts the next price moves, from 0 to 1 |
| $$\theta,\ \mu,\ \sigma,\ W_t$$ | OU speed (pull per unit time), level, kick size, sum of the kicks |
| $$a,\ b$$ | Constant and slope of the half-life regression (37). The slope $$b$$ is the DF pull |
| $$t_{1/2},\ k_{1/2},\ \Delta t$$ | Half-life in time, half-life in steps, time step |
| $$\sigma/\sqrt{2\theta}$$ | Width: how far the spread typically strays from its level. In price units, not a time |
| $$Z^{score}_t,\ \overline{S_t},\ \hat\sigma(S_t),\ N$$ | Z-score, rolling mean, rolling standard deviation, window |
| $$\lambda,\ \text{EMA}_t,\ N_{SMA}$$ | EMA smoothing factor, the EMA itself, equivalent simple window |
| $$f$$ | Exchange fee per fill, as a share of the money traded. Negative for a maker rebate |
| $$s$$ | Bid-ask spread of one coin, relative to its price: a trading cost. Not the pair spread $$S_t$$ |
| $$V$$ | Notional per leg: the money in each of the two coins |
| $$C_{\text{rt}}$$ | Cost of one round trip (4 fills): fees plus bid-ask cost |

### About the code

The code in these notes is added here. It is not from the paper. Each block computes the equations above it, and numbers in the comments, such as (8), point to them. The blocks build on each other, so run them from top to bottom. The commands that draw the figures are left out.

There are two kinds of data:

- **Simulated.** We choose the truth, so we can check whether a method finds it.
- **Real.** Hourly closing prices of BTC, ETH and SOL for 2024, from [Binance public data](https://data.binance.vision/). Here nobody knows the truth.

{% details Setup: imports and prices %}

```python
import glob
from itertools import permutations
import numpy as np, pandas as pd
from scipy.linalg import eigh
from scipy.signal import lfilter
from statsmodels.tsa.stattools import adfuller, coint
from statsmodels.tsa.vector_ar.vecm import coint_johansen

def load(coin):
    """Hourly closing prices of one coin in USDT, 2024."""
    files = sorted(glob.glob(f"data/csv/{coin}USDT-1h-2024-*.csv"))
    parts = [pd.read_csv(f, header=None, usecols=[0, 4],
                         names=["time", "close"]) for f in files]
    table = pd.concat(parts)
    table.index = pd.to_datetime(table["time"], unit="ms", utc=True)
    return table["close"]

prices = pd.DataFrame({coin: load(coin) for coin in ["BTC", "ETH", "SOL"]})
print(f"{len(prices):,} hourly prices per coin")
```

```text
8,784 hourly prices per coin
```

The monthly files, such as `BTCUSDT-1h-2024-01.csv`, are in the folder `data/csv`. Tested with Python 3.11 and statsmodels 0.15.

{% enddetails %}

## The big picture {#the-big-picture}


First we need to understand what is spread: A spread is a fixed combination of prices. For example, for a pair of coins we have spread:

$$
S_t = P^1_t - \beta P^2_t - \alpha \qquad (1)
$$

**Table 2.** The terms of the spread (1).
{: .table-caption #table-2}

| Term | Meaning |
|---|---|
| $$P^1_t,\ P^2_t$$ | Prices of coin 1 and coin 2 at time $$t$$ |
| $$\beta$$ | Hedge ratio: units of coin 2 held against one unit of coin 1 |
| $$\alpha$$ | Constant that centres the spread around 0 |

$$\beta$$ and $$\alpha$$ are fitted by OLS on the formation window and then frozen for the trading week (Engle-Granger, in the cointegration section).

To be tradeable, the spread needs to be **stationary** (it moves around a fixed level and keeps coming back to it). Coin prices are not stationary (they wander with no fixed level), but if two coins are tied together, their spread may be stationary (the two prices are then **cointegrated**). The strategy is to find coin pairs, or baskets of coins, whose spread is stationary. The rule is buy the spread when it is unusually low, sell it when it is unusually high, and close when it is back near its mean.

**In code:** build such a pair. Coin 2 is a random walk. Coin 1 is 2 times coin 2, plus 5, plus a gap that keeps closing:

```python
rng = np.random.default_rng(95)
n, beta, alpha, keep = 300, 2, 5, 0.93

kicks = rng.normal(0, 2 * np.sqrt(1 - keep**2), n)  # sized for a width of 2
gap = np.zeros(n)
gap[0] = rng.normal(0, 1)
for t in range(1, n):
    gap[t] = keep * gap[t-1] + kicks[t]             # keep 93%, add a kick

P2 = 50 + np.cumsum(rng.normal(0.03, 0.45, n))      # coin 2: a random walk
P1 = beta * P2 + alpha + gap                        # coin 1: tied to coin 2
S = P1 - beta * P2 - alpha                          # (1)

def crossings(x):
    """How often a series crosses its own average."""
    return int(np.sum(np.diff(np.sign(x - x.mean())) != 0))

print("crossings:  coin 1", crossings(P1), "  spread", crossings(S))
```

```text
crossings:  coin 1 7   spread 31
```

Coin 1 crosses its own average 7 times, the spread 31 times. A price wanders. A good spread keeps coming back, as [Figure 1](#figure-1) shows:

<figure id="figure-1">
  <img src="/assets/img/pairs-trading/trading-the-spread.png" width="1486" height="1270" alt="Simulated example in two panels. Top: the price of coin 1 and twice the price of coin 2 plus 5 wander upward together, and the small vertical gap between the two lines is the spread. Bottom: the spread moves around zero between dashed lines at plus and minus 4 (Z equals plus or minus 2) and dotted lines at plus and minus 2 (Z equals plus or minus 1). It is sold when it rises through plus 4, bought when it falls through minus 4, and each trade is closed when it crosses back through plus or minus 2.">
  <figcaption><strong>Figure 1.</strong> Simulated example (β = 2, α = 5). Top: each price wanders, but the two move together. Bottom: sell the spread when it rises through Z = +2, buy it when it falls through Z = −2, and close when it comes back through Z = ±1. </figcaption>
</figure>

One unit of the spread is 1 unit of coin 1 against $$\beta$$ units of coin 2, with opposite signs:

**Table 3.** The two positions in the spread, and when each one profits.
{: .table-caption #table-3}

| Position | Coin 1 | Coin 2 | Profits when |
|---|---|---|---|
| Long (buy) the spread, $$q = +1$$ | Buy 1 | Sell $$\beta$$ | $$S_t$$ rises |
| Short (sell) the spread, $$q = -1$$ | Sell 1 | Buy $$\beta$$ | $$S_t$$ falls |

Opening at $$t_o$$ and closing at $$t_c$$ gives

$$
\text{PnL} = q\Big[\big(P^1_{t_c} - P^1_{t_o}\big) - \beta\big(P^2_{t_c} - P^2_{t_o}\big)\Big] = q\,\big(S_{t_c} - S_{t_o}\big) \qquad (2)
$$

**In code:** the last trade in [Figure 1](#figure-1) buys the spread at step 251 and closes at step 270.

```python
q, t_open, t_close = +1, 251, 270               # the last trade in Figure 1
coin1 = q * (P1[t_close] - P1[t_open])          # bought 1, sold it later
coin2 = -q * beta * (P2[t_close] - P2[t_open])  # sold 2, bought them back
change = q * (S[t_close] - S[t_open])           # the right side of (2)
print(f"coin 1 {coin1:+.2f}   coin 2 {coin2:+.2f}"
      f"   sum {coin1 + coin2:+.2f}   change of the spread {change:+.2f}")
```

```text
coin 1 -5.40   coin 2 +8.10   sum +2.70   change of the spread +2.70
```

Coin 1 lost 5.40, and the trade still won 2.70. Only the sum of the two legs counts, and the sum is the change of the spread.

### What the method needs

Four ingredients, each one part of the paper:

**Table 4.** What the method needs, and the tool the paper uses for each part.
{: .table-caption #table-4}

| Need | Tool in the paper | Equations |
|---|---|---|
| Weights $$w_i$$ | OLS for a pair, Johansen eigenvector for a basket | (1), (30)–(32), (70) |
| $$S_t$$ mean-reverting | ADF or KSS for a pair, Johansen rank for a basket | (3)–(32) |
| Speed of reversion | OU model, $$t_{1/2} = \ln 2/\theta$$ | (37)–(65) |
| When to trade | $$Z^{score}_t$$ over a window $$N = 2/\hat\theta - 1$$, with thresholds $$\pm 2$$, $$\pm 1$$ | (71)–(77) |

## Unit roots and cointegration {#unit-roots-and-cointegration}

Paper §5.1.

Before trading a spread, we must check that it really comes back to its level (stationary) and does not just wander like a price. Two coins can move together for months by luck. If their spread is actually a random walk, there is no level to return to, and a losing trade can keep losing.

This section is a set of tests that answer one question: does the spread come back, or is it a random walk? They all share one idea. Assume the boring case first (a random walk, called a **unit root**), measure how strongly the spread is pulled back, and reject the boring case only if the pull is too strong to be luck.

The parts build up step by step: one spread with a simple pull (Dickey-Fuller), a fitted pair spread (Engle-Granger), a pull that is weak near the level (KSS), and a basket of coins (Johansen).

### AR(1) and the Dickey-Fuller regression

**Idea:** take a series that, each step, keeps a part $$\phi_1$$ of its previous value and gets a random kick $$\varepsilon_t$$, as in (3). This is an AR(1) model (autoregressive of order 1: the series is predicted from its own value one step back). The kicks are i.i.d. (independent and identically distributed: each kick is a fresh random draw, unrelated to the others, with mean 0 and the same size $$\sigma_\varepsilon$$). The series is stationary when its mean and variance do not change with time. In (3) this depends only on $$\phi_1$$. With $$\lvert\phi_1\rvert < 1$$, old kicks fade and the variance settles to a constant: stationary. With $$\phi_1 = 1$$, the kicks pile up and the variance grows like $$t\,\sigma_\varepsilon^2$$: a random walk (a unit root).

$$
\begin{gathered}
S_t = \phi_1 S_{t-1} + \varepsilon_t \qquad (3) \\
\varepsilon_t\ \text{i.i.d.},\quad \mathbb{E}[\varepsilon_t] = 0, \\
\operatorname{Var}(\varepsilon_t) = \sigma_\varepsilon^2
\end{gathered}
$$

Iterate:

$$
\begin{gathered}
S_t = \phi_1^{\,t} S_0 + \sum_{k=0}^{t-1}\phi_1^{\,k}\,\varepsilon_{t-k} \\
\Rightarrow\ \operatorname{Var}(S_t \mid S_0) = \sigma_\varepsilon^2\sum_{k=0}^{t-1}\phi_1^{\,2k} \\
= \begin{cases} \sigma_\varepsilon^2\,\dfrac{1-\phi_1^{2t}}{1-\phi_1^{2}} \;\to\; \dfrac{\sigma_\varepsilon^2}{1-\phi_1^{2}}, & \lvert\phi_1\rvert < 1\ \text{(stationary)} \\[2ex] t\,\sigma_\varepsilon^2, & \phi_1 = 1\ \text{(random walk)} \end{cases} \qquad (4)
\end{gathered}
$$

**In code:** four series get exactly the same kicks. Only $$\phi_1$$ differs.

```python
def ar1(phi, kicks, S0=0.0):
    """(3): S_t = phi * S_{t-1} + kick. One series, or one per row."""
    kicks = np.asarray(kicks)
    S = np.empty(kicks.shape[:-1] + (kicks.shape[-1] + 1,))
    S[..., 0] = S0
    for t in range(kicks.shape[-1]):
        S[..., t+1] = phi * S[..., t] + kicks[..., t]
    return S

rng = np.random.default_rng(4)
one_set = rng.normal(0, 1, 400)            # the same kicks for every phi
many_sets = rng.normal(0, 1, (5000, 400))  # 5,000 series, for the variance

for phi in (0.5, 0.9, 0.99, 1):
    last = ar1(phi, many_sets)[:, -1]
    formula = 400 if phi == 1 else (1 - phi**800) / (1 - phi**2)  # (4)
    print(f"phi = {phi:<4}  variance after 400 steps {last.var():5.1f}"
          f"   formula (4) {formula:5.1f}")
```

```text
phi = 0.5   variance after 400 steps   1.3   formula (4)   1.3
phi = 0.9   variance after 400 steps   5.2   formula (4)   5.3
phi = 0.99  variance after 400 steps  49.7   formula (4)  50.2
phi = 1     variance after 400 steps 401.1   formula (4) 400.0
```

<figure id="figure-2">
  <img src="/assets/img/pairs-trading/same-kicks.png" width="1423" height="776" loading="lazy" alt="Two panels. Left: four simulated series that share the same 400 kicks. With phi equal to 0.5 and 0.9 they stay near 0, with 0.99 the series drifts up to 19, and with phi equal to 1 it drifts up to 33. Right: the variance over 5,000 series on a log scale. It settles near 1.3, 5.3 and 50 for phi equal to 0.5, 0.9 and 0.99, and keeps growing to 400 for phi equal to 1. A dotted line, formula 4, lies on top of each curve.">
  <figcaption><strong>Figure 2.</strong> Simulated. (a) The same 400 kicks with four values of φ₁. With 0.5 and 0.9 the series stays near 0. With φ₁ = 1 nothing holds it back. (b) The variance over 5,000 such series, on a log scale. For φ₁ &lt; 1 old kicks fade, so it settles. For the random walk it grows forever.</figcaption>
</figure>

Subtract $$S_{t-1}$$:

$$
\begin{gathered}
\Delta S_t = S_t - S_{t-1} = \gamma_1 S_{t-1} + \varepsilon_t, \\
\gamma_1 = \phi_1 - 1 \qquad (5)
\end{gathered}
$$

$$
H_0:\ \gamma_1 = 0\ \ (\phi_1 = 1,\ \text{unit root})\qquad\text{vs}\qquad H_1:\ \gamma_1 < 0 \qquad (6)
$$

Since $$\mathbb{E}[\Delta S_t \mid S_{t-1}] = \gamma_1 S_{t-1}$$, $$\gamma_1 < 0$$ is a pull back toward 0, proportional to the distance.

### Estimating $$\gamma_1$$ and the test statistic

**Idea:** measure the pull from data by fitting a straight line (least squares), then ask how sure we are of it. The answer is a t-value $$\tau$$ (the measured pull divided by its typical error).

The paper gives only regression (5) and reports p-values from software. The derivation below is added here. It is what `adfuller` in statsmodels computes.

Write $$x_t = S_{t-1}$$ and $$y_t = \Delta S_t$$, for $$t = 1,\dots,n$$. Each step gives one point $$(x_t, y_t)$$: where the spread was, and how it moved next. $$\gamma_1$$ is the slope of the line through these points.

<figure id="figure-3">
  <img src="/assets/img/pairs-trading/pull-is-the-slope.png" width="1280" height="797" loading="lazy" alt="Two scatter plots of the next move of a series against where the series was, each with a fitted line through the origin. Left, a stationary series with phi equal to 0.8: the cloud tilts down, with fitted slope minus 0.19 and t-value minus 6.5. Right, a random walk: the cloud is flat, with slope minus 0.001 and t-value minus 0.3, and it spreads over a much wider range of positions.">
  <figcaption><strong>Figure 3.</strong> Simulated example. Each point is one step: where the series was (horizontal) and how it moved next (vertical). (a) Stationary: high values tend to fall and low values to rise, so the cloud tilts down. The slope is 6.5 standard errors below 0. (b) Random walk: the next move does not depend on where the walk was, so the cloud is flat. The random walk also wanders much further from 0 (note the wider horizontal axis).</figcaption>
</figure>

$$\hat\gamma_1$$ is the least-squares fit of the points to $$y_t = \gamma_1 x_t + \varepsilon_t$$:

$$
\hat\gamma_1 = \frac{\sum_t x_t y_t}{\sum_t x_t^2} \qquad (7)
$$

The residuals $$e_t$$ (what the fitted line misses) then give the t-value. Each residual mixes the real kick and the fitting error, $$e_t = \varepsilon_t - (\hat\gamma_1 - \gamma_1)\,x_t$$, so it estimates the kick. Divide by $$n - 1$$ because one parameter, $$\hat\gamma_1$$, was fitted:

$$
\begin{gathered}
e_t = y_t - \hat\gamma_1 x_t,\quad \hat\sigma_\varepsilon^2 = \frac{\sum_t e_t^2}{n-1}, \\
SE(\hat\gamma_1) = \frac{\hat\sigma_\varepsilon}{\sqrt{\sum_t x_t^2}}, \\
\tau = \frac{\hat\gamma_1 - 0}{SE(\hat\gamma_1)} \qquad (8)
\end{gathered}
$$

$$\tau$$ counts how many standard errors the measured pull lies below 0 (in physics terms, how many sigma). $$\gamma_1 = 0$$ means no pull (a random walk) and $$\gamma_1 < 0$$ means a pull, so $$\tau$$ measures how strong the measured pull is relative to its error.

This is the same structure as the t-statistic of a mean, $$\operatorname{Var}(\bar x) = \sigma^2/n \Rightarrow t = \bar x/(s/\sqrt n)$$, with $$\sum_t x_t^2$$ in the role of $$n$$.

**In code:** the slope (7) and the t-value (8) take a few lines. The two series are the ones in [Figure 3](#figure-3).

```python
def slope_tau(x, y):
    """Fit y = slope * x. Return the slope (7) and its t-value (8)."""
    sxx = (x * x).sum(-1)
    slope = (x * y).sum(-1) / sxx                        # (7)
    e = y - slope[..., None] * x                         # the residuals
    size = np.sqrt((e * e).sum(-1) / (y.shape[-1] - 1))  # size of a kick
    return slope, slope / (size / np.sqrt(sxx))          # (8)

def df_tau(S):
    """Dickey-Fuller (5): how it moved next, against where it was."""
    return slope_tau(S[..., :-1], np.diff(S))

for phi, seed in [(0.8, 6), (1, 1006)]:                  # the two panels
    S = ar1(phi, np.random.default_rng(seed).normal(0, 1, 400))
    slope, tau = df_tau(S)
    software = adfuller(S, regression="n", maxlag=0, autolag=None)[0]
    print(f"phi = {phi:<3}  slope {slope:6.3f}   tau {tau:5.2f}"
          f"   statsmodels {software:5.2f}")
```

```text
phi = 0.8  slope -0.193   tau -6.51   statsmodels -6.51
phi = 1    slope -0.001   tau -0.29   statsmodels -0.29
```

By hand and by software, $$\tau$$ is the same.

It is worth noting that $$\tau$$ is itself random. With the same $$x_t$$, a new set of kicks $$\varepsilon_t$$ gives a new series $$y_t$$, and so a new $$\tau$$. Repeat this many times with no real pull ($$\gamma_1 = 0$$) and the $$\tau$$ values form a distribution. In the usual t-test, with $$x_t$$ fixed, it is the normal bell curve (a weighted sum of independent normal kicks is normal, and with few points it is a Student-t). The next part shows why our case is different.

### The null distribution and critical values

**Idea:** even a pure random walk shows some pull by luck. Simulate many random walks, see how large $$\tau$$ gets by chance, and only believe a pull that is larger than that (the critical value).

<figure id="figure-4">
  <img src="/assets/img/pairs-trading/null-distribution.png" width="1296" height="1045" loading="lazy" alt="Histogram of the t-value tau from 10,000 simulated random walks. The histogram peaks near minus 0.5 and sits to the left of a dashed normal bell curve centred at 0. A solid vertical line at minus 1.95 marks the Dickey-Fuller critical value. The bars to its left, 5.1 percent of the walks, are dark. A dotted line at minus 1.645 marks the normal-table cut, which 9.7 percent of the walks would pass.">
  <figcaption><strong>Figure 4.</strong> Simulated: 10,000 random walks of 500 steps. The pile of τ leans left of the normal bell curve: even with no pull, the measured slope tends to come out slightly negative. Cutting the pile at −1.95 lets 5% of random walks through by luck. The normal-table cut at −1.645 would let through about 10%.</figcaption>
</figure>

Under $$H_0$$, $$x_t$$ is built from the past shocks and grows:

$$
\begin{gathered}
x_t = S_{t-1} = S_0 + \sum_{k=1}^{t-1}\varepsilon_k, \\
\operatorname{Var}(x_t) = (t-1)\,\sigma_\varepsilon^2 \qquad (9)
\end{gathered}
$$

In the usual t-test, $$x_t$$ has nothing to do with the noise. Here $$x_t = S_{t-1}$$ carries the history of all earlier kicks, and **that history shifts the distribution of $$\tau$$ to the left**, so the normal table does not apply. The distribution comes from a Monte Carlo of $$H_0$$:

$$
\begin{gathered}
\text{for } m = 1,\dots,M:\qquad \varepsilon^{(m)}_t \sim \mathcal N(0,1), \\
S^{(m)}_t = \sum_{k\le t}\varepsilon^{(m)}_k,\quad \tau^{(m)} = \tau\big(S^{(m)}\big) \qquad (10)
\end{gathered}
$$

Kicks of size 1 are enough. A real spread whose kicks have size $$\sigma_\varepsilon$$ is just $$\sigma_\varepsilon$$ times a walk with kicks of size 1. Scaling doesn't change $$\tau$$ (the same spread in dollars or in cents gives the same $$\tau$$), so the simulation with size-1 kicks, and its one table of critical values, covers every spread.

$$
\begin{gathered}
\tau_\alpha:\ \frac1M\sum_m \mathbf{1}\{\tau^{(m)} < \tau_\alpha\} = \alpha, \\
p(\tau_{\text{obs}}) = \frac1M\sum_m \mathbf{1}\{\tau^{(m)} \le \tau_{\text{obs}}\}, \\
\tau_{\text{obs}} < \tau_\alpha \iff p < \alpha \qquad (11)
\end{gathered}
$$

Here $$\mathbf{1}\{\cdot\}$$ is 1 when the condition holds and 0 otherwise, so each sum counts simulated walks. The simulation does not use $$\alpha$$, which only chooses where to cut.

**In code:** equations (10) to (12), with 10,000 random walks.

```python
M, n = 10_000, 500
rng = np.random.default_rng(2)
walks = np.cumsum(rng.normal(0, 1, (M, n)), axis=1)              # (10)
slope, pile = df_tau(walks)

lines = np.quantile(pile, [0.10, 0.05, 0.01]).round(2)           # (11)
print("lines at 10%, 5% and 1%:", *lines)
print(f"p-value of tau = -2.43:  {np.mean(pile <= -2.43):.1%}")
print(f"below the normal line:   {np.mean(pile < -1.645):.0%}")  # (12)
print(f"slopes below zero:       {np.mean(slope < 0):.0%}")
change = abs(df_tau(100 * walks)[1] - pile).max()
print(f"with kicks 100 times larger, tau changes by {change:.0e}")
```

```text
lines at 10%, 5% and 1%: -1.63 -1.95 -2.58
p-value of tau = -2.43:  1.5%
below the normal line:   10%
slopes below zero:       69%
with kicks 100 times larger, tau changes by 2e-15
```

So a p-value is just a share of the pile. And the size of the kicks does not matter: with kicks 100 times larger, $$\tau$$ is the same up to rounding.

**Table 5.** Critical values of the DF test: our simulation, the published table and the bell curve.
{: .table-caption #table-5}

| $$\alpha$$ | Confidence $$1-\alpha$$ | Our simulation ($$n = 500$$, $$M = 10^4$$) | Published DF table | Bell curve $$\mathcal N(0,1)$$ (usual t-test) |
|---|---|---|---|---|
| 10% | 90% | −1.63 | −1.62 | −1.28 |
| 5% | 95% | −1.95 | −1.95 | −1.645 |
| 1% | 99% | −2.58 | −2.58 | −2.33 |

Each column gives the quantile at level $$\alpha$$: the value with a share $$\alpha$$ of the distribution below it. The published DF table is the same simulation done once, with many more runs. It is what software such as statsmodels uses.

$$
P(\tau < -1.645 \mid H_0) \approx 10\% \qquad (12)
$$

so the normal table would double the false passes at a nominal 5%. For example, a spread with $$\tau = -2.43$$ has $$p \approx 1.5\%$$: reject $$H_0$$ at $$\alpha = 5\%$$, not at $$\alpha = 1\%$$.

A random walk passes by mistake with probability $$\alpha$$ (a false pass). The chance of catching a real reversion is the test's **power**, simulated here ($$n = 500$$):

```python
rng = np.random.default_rng(1)
piles = {}
for phi in (1, 0.99, 0.97, 0.95):
    S = ar1(phi, rng.normal(0, 1, (M, 500)))
    piles[phi] = tau = df_tau(S)[1]
    left = [f"{np.mean(tau < line):.0%}" for line in (-1.62, -1.95, -2.58)]
    print(phi, round(np.median(tau), 1), *left)       # the rows of Table 6
```

**Table 6.** Power of the DF test: how often it says "stationary", for different true $$\phi_1$$ (simulated, $$n = 500$$).
{: .table-caption #table-6}

| True $$\phi_1$$ | Median $$\tau$$ | DF says stationary ($$\alpha = 10\%$$) | DF says stationary ($$\alpha = 5\%$$) | DF says stationary ($$\alpha = 1\%$$) |
|---|---|---|---|---|
| 1 ($$H_0$$) | −0.5 | 10% | 5% | 1% |
| 0.99 | −1.7 | 54% | 32% | 8% |
| 0.97 | −2.8 | 100% | 97% | 67% |
| 0.95 | −3.6 | 100% | 100% | 99% |

<figure id="figure-5">
  <img src="/assets/img/pairs-trading/sliding-piles.png" width="1187" height="1006" loading="lazy" alt="Four stacked histograms of tau with one fixed vertical line at minus 2.58. For a random walk, 1 percent of the pile is left of the line. For phi equal to 0.99, 0.97 and 0.95 the pile slides to the left, and 8, 67 and 99 percent are left of the line.">
  <figcaption><strong>Figure 5.</strong> Simulated. The piles of τ behind <a href="#table-6">Table 6</a>, with the 1% line. The line never moves. In the first row the truth is a random walk, so the orange 1% are false passes. In the second row the spread does come back, by 1% per step, but DF misses 92% of these cases. In the last row it catches 99%.</figcaption>
</figure>

$$p$$ is not $$P(H_0 \mid \text{data})$$. Not rejecting does not prove a unit root: power is low when $$\phi_1$$ is close to 1, which is always the case on minute data.

### The DF test in four steps

1. **Simulate the boring case.** Generate thousands of random walks ($$\gamma_1 = 0$$), run each through the same regression, and record its $$\tau$$. This gives the distribution of $$\tau$$ when there is no pull. This is done once for everyone: neither the kick size nor the asset matters.
2. **Draw the line.** The significance level $$\alpha$$ (confidence $$1-\alpha$$) cuts this distribution where only $$\alpha$$ of the random walks fall below. That cut (the $$\alpha$$-quantile) is the critical value $$\tau_\alpha$$, for example −1.95 at 95%.
3. **Compute $$\tau$$ for the real spread.** Run the same regression on the real spread. We compare t-values, not the spread itself.
4. **Decide.** If $$\tau < \tau_\alpha$$ (equivalently, $$p < \alpha$$), the pull is too strong to be luck: reject the random walk and treat the spread as stationary. Otherwise, do not trade it. Two limits: a true random walk still passes with probability $$\alpha$$, and a slow pull is often missed.

The simulation is done once and stored in tables, so software looks up $$\tau_\alpha$$. The tests below follow the same four steps. Only the regression changes, and what step 1 simulates: for Engle-Granger, two random walks with $$\beta$$ fitted, which gives a stricter line.

### Augmented Dickey-Fuller

**Idea:** real data have short-term patterns (a jump up is often followed by a small fall). Adding past changes to the regression absorbs them, so the test only sees the pull.

$$
S_t = \phi_1 S_{t-1} + \phi_2 S_{t-2} + \cdots + \phi_p S_{t-p} + \varepsilon_t \qquad (13)
$$

For $$p = 2$$, add and subtract $$\phi_2 S_{t-1}$$:

$$
S_t = (\phi_1 + \phi_2)\,S_{t-1} - \phi_2\,\Delta S_{t-1} + \varepsilon_t \qquad (14)
$$

For general $$p$$:

$$
\begin{gathered}
S_t = \Big(\sum_{i=1}^{p}\phi_i\Big)S_{t-1} + \sum_{j=1}^{p-1}\gamma_j\,\Delta S_{t-j} + \varepsilon_t, \\
\gamma_j = -\sum_{i=j+1}^{p}\phi_i \qquad (15)
\end{gathered}
$$

Here the $$\gamma_j$$ carry the short-term patterns. They are not the DF pull $$\gamma_1$$ of (5) (the paper reuses the symbol).

Subtract $$S_{t-1}$$:

$$
\Delta S_t = \Big(\sum_{i=1}^{p}\phi_i - 1\Big)S_{t-1} + \sum_{j=1}^{p-1}\gamma_j\,\Delta S_{t-j} + \varepsilon_t \qquad (16)
$$

The rewrite gathers the whole pull into one coefficient, $$\sum_i\phi_i - 1$$, on $$S_{t-1}$$. The extra $$\Delta S_{t-j}$$ terms only carry the short-term patterns. With $$p = 1$$ it is exactly the DF regression (5).

Trying $$S_t = m^t$$ in (13) without kicks gives the characteristic equation $$m^p - \phi_1 m^{p-1} - \cdots - \phi_p = 0$$. A root with $$\lvert m\rvert < 1$$ is a gap that fades. A **unit root** $$m = 1$$ is a gap that never fades. Setting $$m = 1$$ gives $$\sum_i\phi_i = 1$$, the same "no pull" as $$\gamma_1 = 0$$ in (5):

$$
H_0:\ \sum_{i=1}^{p}\phi_i = 1\qquad\text{vs}\qquad H_1:\ \sum_{i=1}^{p}\phi_i < 1 \qquad (17)
$$

{% details Code: check (14) with numbers, and find the root %}

```python
phi1, phi2 = 0.6, 0.35
kicks = np.random.default_rng(8).normal(0, 1, 500)
S = np.zeros(502)
for t in range(2, 502):
    S[t] = phi1 * S[t-1] + phi2 * S[t-2] + kicks[t-2]      # (13), p = 2

form13 = phi1 * S[1:-1] + phi2 * S[:-2]
form14 = (phi1 + phi2) * S[1:-1] - phi2 * np.diff(S)[:-1]  # (14)
print(f"largest difference:  {abs(form13 - form14).max():.0e}")
print(f"the whole pull:      {phi1 + phi2 - 1:+.2f}")
print("the roots m:        ", *np.roots([1, -phi1, -phi2]).round(3))
```

```text
largest difference:  9e-16
the whole pull:      -0.05
the roots m:         0.963 -0.363
```

The two forms are the same model, and the whole pull is one number, −0.05. The largest root, 0.963, says that in the long run a gap keeps 96.3% of itself each step. With $$\phi_2 = 0.40$$ the pull is 0, and this root is exactly 1.

{% enddetails %}

The test is the same four steps with the same lines: $$\tau$$ is the t-statistic of the $$S_{t-1}$$ coefficient, and the extra terms do not change the table. In practice $$p$$ is chosen automatically (statsmodels' `adfuller` uses AIC by default). With a constant in the regression, $$\tau_{10\%}, \tau_{5\%}, \tau_{1\%} \approx -2.57, -2.86, -3.43$$.

**In code: why the past moves matter.** Take a pure random walk, and let the traded price bounce around it, as it does between the buy price and the sell price. There is no pull. But an up-tick is often followed by a down-tick, and plain DF takes that for a pull.

```python
def adf_tau(S, lags):
    """(16): regress the move on S_{t-1} and on the last few moves."""
    dS = np.diff(S)
    past = [dS[lags-j:-j] for j in range(1, lags + 1)]
    X, y = np.column_stack([S[lags:-1]] + past), dS[lags:]
    coef = np.linalg.lstsq(X, y, rcond=None)[0]
    e = y - X @ coef
    var = e @ e / (len(y) - X.shape[1]) * np.linalg.inv(X.T @ X)
    return coef[0] / np.sqrt(var[0, 0])

rng = np.random.default_rng(3)
true_walk = np.cumsum(rng.normal(0, 1, (1500, 501)), axis=1)   # no pull
traded = true_walk + rng.normal(0, 1, true_walk.shape)         # it bounces

lags = [0, 1, 2, 3, 5, 10]                                     # 0: plain DF
passes = [np.mean([adf_tau(S, k) < -1.95 for S in traded]) for k in lags]

moves = np.diff(traded)
link = np.mean(moves[:, 1:] * moves[:, :-1]) / np.mean(moves**2)
print(f"correlation of one move with the next: {link:.2f}")
```

```text
correlation of one move with the next: -0.33
```

<figure id="figure-6">
  <img src="/assets/img/pairs-trading/bounce.png" width="1241" height="745" loading="lazy" alt="Two panels. Left: a true price, which is a random walk, and a traded price that jumps above and below it at every step. Right: the share of 1,500 such walks that pass the test at the 5 percent level, against the number of past moves in the regression. Plain DF passes 32 percent. With 1, 2 and 3 past moves the share falls to 11, 7 and 5 percent, and it stays near the promised 5 percent after that.">
  <figcaption><strong>Figure 6.</strong> Simulated. (a) The true price is a random walk. The traded price bounces around it. (b) At the 5% level, 5% of random walks should pass. Plain DF passes 32%. With 3 past moves in the regression, the mistake is gone.</figcaption>
</figure>

**On real prices:** they do not live around 0, so the regression gets a constant, and the 5% line is −2.86.

```python
for coin in prices:
    price, moves = prices[coin], prices[coin].diff().dropna()
    print(f"{coin}   tau of the price {adfuller(price)[0]:6.2f}"
          f"   tau of the hourly moves {adfuller(moves)[0]:7.2f}")
```

```text
BTC   tau of the price  -1.00   tau of the hourly moves  -20.23
ETH   tau of the price  -2.18   tau of the hourly moves  -18.66
SOL   tau of the price  -1.75   tau of the hourly moves  -18.50
```

No price passes, and all the hourly moves pass easily. The prices behave like random walks and their moves do not. Can a mix of two such prices come back?

### Engle-Granger: fit, then test

**Idea:** the DF test checks a spread we already have. For a pair we do not have it yet: the spread depends on the hedge ratio $$\beta$$ (and $$\alpha$$), and with the wrong $$\beta$$ even two truly tied coins give a wandering spread. Engle-Granger works in two steps: choose $$\beta$$ and $$\alpha$$ by regression (the tidiest spread in the formation window, and the hedge ratio we will trade), then run the DF test on that spread. The paper does this every week for every pair of coins and keeps the pairs that pass at 1%. The catch: the fit makes the spread look tidy even for unrelated coins, so the test needs a stricter bar, −3.34 instead of −1.95 at 95% (with $$\beta$$ fixed in advance, such as $$\beta = 1$$, the plain DF lines apply).

<figure id="figure-7">
  <img src="/assets/img/pairs-trading/eg-fit-then-test.png" width="1298" height="1614" loading="lazy" alt="Two panels. Top: one unrelated random walk, shown minus its mean, drifts and crosses zero once, while the spread built from it and a second unrelated walk with a fitted hedge ratio crosses zero 31 times. Bottom: two overlapping histograms of the t-value. The Engle-Granger one, where the hedge ratio is fitted first, sits about 1.5 to the left of the Dickey-Fuller one. The Engle-Granger 5 percent line is at minus 3.34, while the Dickey-Fuller line at minus 1.95 would pass 56 percent of unrelated pairs.">
  <figcaption><strong>Figure 7.</strong> Simulated. (a) Two unrelated random walks: one of them alone crosses its mean once, but the spread built with the fitted hedge ratio crosses zero 31 times and gets τ = −2.69, enough to pass the DF 99% line (−2.58). (b) Over 10,000 runs, fitting β moves the pile of τ left: the Engle-Granger 5% line is −3.34, while the DF line −1.95 would pass 56% of unrelated pairs.</figcaption>
</figure>

Step 1, OLS on (1):

$$
\begin{gathered}
(\hat\alpha,\hat\beta) = \arg\min_{\alpha,\beta}\sum_t\big(P^1_t - \beta P^2_t - \alpha\big)^2 \\
\Rightarrow\ \hat\beta = \frac{\sum_t (P^2_t - \bar P^2)(P^1_t - \bar P^1)}{\sum_t (P^2_t - \bar P^2)^2}, \\
\hat\alpha = \bar P^1 - \hat\beta\,\bar P^2 \qquad (18)
\end{gathered}
$$

The spread is the residual, computed after the fit (it is not a fitted parameter):

$$
\begin{gathered}
\hat S_t = P^1_t - \hat\beta P^2_t - \hat\alpha,\quad \sum_t \hat S_t = 0, \\
\sum_t P^2_t\,\hat S_t = 0\quad\text{(normal equations)} \qquad (19)
\end{gathered}
$$

These two conditions, the normal equations, define the least-squares fit: in the sample, the spread averages to zero and is uncorrelated with $$P^2$$.

**In code:** fit two random walks that have no link at all. This is the pair in [Figure 7a](#figure-7).

```python
def fit_pair(y, x):
    """Fit y = beta * x + alpha (18). Return alpha, beta, spread (19)."""
    y, x = np.asarray(y, float), np.asarray(x, float)
    ym, xm = y.mean(-1, keepdims=True), x.mean(-1, keepdims=True)
    beta = ((x - xm) * (y - ym)).sum(-1) / ((x - xm)**2).sum(-1)
    alpha = ym[..., 0] - beta * xm[..., 0]
    return alpha, beta, y - beta[..., None] * x - alpha[..., None]

rng = np.random.default_rng(10)
walk1 = np.cumsum(rng.normal(0, 1, 500))
walk2 = np.cumsum(rng.normal(0, 1, 500))       # no link with walk 1
S = fit_pair(walk1, walk2)[2]
print("crossings:  walk 1 alone", crossings(walk1),
      "  fitted spread", crossings(S))
print(f"tau of the fitted spread:  {df_tau(S)[1]:.2f}")
```

```text
crossings:  walk 1 alone 1   fitted spread 31
tau of the fitted spread:  -2.69
```

The fit makes a tidy spread out of nothing.

Step 2 runs the DF/ADF test, (5)–(17), on that single series $$\hat S_t$$, exactly as before (without a constant):

- regress $$\Delta\hat S_t$$ on $$\hat S_{t-1}$$ (plus a few past changes, for the ADF)
- compute $$\tau$$, the measured pull divided by its error
- compare it with the line (the stricter Engle-Granger line, below)

**Why the critical values change.** $$(\hat\alpha, \hat\beta)$$ minimise $$\sum_t \hat S_t^2$$ on the same data that is then tested, and the normal equations force $$\hat S_t$$ to have mean zero in the sample. So $$\hat S_t$$ must cross 0, whether the prices are related or not. The null distribution has to copy the whole procedure:

$$
\begin{gathered}
H_0:\ P^1, P^2\ \text{independent random walks} \\
\longrightarrow\;\text{fit (1)}\;\longrightarrow\;\hat S_t\;\longrightarrow\;\tau \qquad (20)
\end{gathered}
$$

This is the four steps again. Only step 1 changes: simulate two independent random walks, fit (1), then test $$\hat S_t$$. The two simulations differ in one way:

- **DF simulation:** the series $$S_t$$ is generated directly as a random walk. It is truly a random walk, and the test sees it as it is.
- **Engle-Granger simulation:** $$P^1$$ and $$P^2$$ are random walks with no link, so no hedge ratio could make a truly stationary spread from them. The fit only finds the $$\hat\beta$$ that makes this particular sample look tidiest. So $$\hat S_t$$ only looks stationary: the look is an artifact of fitting to the same data that is tested.

Each row of [Table 7](#table-7) is a **null procedure**: the steps simulated under the boring case $$H_0$$ (no pull, or no link), repeated $$M = 10^4$$ times on series of $$n = 500$$ steps. The columns describe the resulting pile of $$\tau$$: its median and its cut lines.

**In code:** the two piles differ in one step, the fit.

```python
rng = np.random.default_rng(2)
one = np.cumsum(rng.normal(0, 1, (M, n)), axis=1)      # DF: one walk
two = np.cumsum(rng.normal(0, 1, (M, 2, n)), axis=2)   # EG: two, no link
fitted = fit_pair(two[:, 0], two[:, 1])[2]             # (20): first fit,
pile_DF, pile_EG = df_tau(one)[1], df_tau(fitted)[1]   #       then test

for pile in (pile_DF, pile_EG):                        # rows of Table 7
    print(*np.quantile(pile, [0.50, 0.10, 0.05, 0.01]).round(2))
print([f"{np.mean(pile_EG < line):.0%}" for line in (-1.95, -2.58)])  # (21)
```

**Table 7.** Median and critical values of $$\tau$$ under the DF and Engle-Granger null procedures.
{: .table-caption #table-7}

| Null procedure ($$n = 500$$, $$M = 10^4$$) | Median $$\tau$$ | $$\tau_{10\%}$$ | $$\tau_{5\%}$$ | $$\tau_{1\%}$$ |
|---|---|---|---|---|
| DF: one random walk used as $$S_t$$ | −0.51 | −1.63 | −1.95 | −2.58 |
| EG: two independent walks, fit (1), test $$\hat S_t$$ | −2.06 | −3.03 | −3.34 | −3.91 |
| EG, published (MacKinnon, 2 variables) | | −3.04 | −3.34 | −3.90 |

Under the EG null, using the wrong line:

$$
\begin{gathered}
P(\tau < -1.95) \approx 56\%, \\
P(\tau < -2.58) \approx 25\% \qquad (21)
\end{gathered}
$$

An ADF with a constant on $$\hat S_t$$, judged by its usual line $$-2.86$$ (the default of `adfuller` in statsmodels), passes about 14% of unrelated pairs at a nominal 5%. The statsmodels function `coint` uses the EG lines. With more fitted weights the line gets stricter: for 3 variables, $$\tau_{5\%} \approx -3.74$$.

Spurious regression, from the same simulation: the $$R^2$$ of $$P^1$$ on $$P^2$$ had a median of 0.17, and $$P(R^2 > 0.5) \approx 16\%$$.

The paper uses raw prices and runs the ADF on $$\hat S_t$$ without constant or trend, at the 1% level. It does not state which critical values it used. The regression direction matters ($$P^1$$ on $$P^2$$ is not $$P^2$$ on $$P^1$$). Johansen avoids the choice.

**On real pairs:** judge each spread twice, with the DF table (wrong here) and with the EG table.

```python
pairs = [("ETH", "BTC"), ("SOL", "BTC"), ("SOL", "ETH")]
rows = []
for y, x in pairs + [("BTC", "ETH")]:                 # the last: reversed
    S = fit_pair(prices[y], prices[x])[2]
    wrong = adfuller(S, regression="n", maxlag=0, autolag=None)[1]
    right = coint(prices[y], prices[x], maxlag=0, autolag=None)[1]
    rows.append({"pair": f"{y} on {x}", "tau": df_tau(S)[1],
                 "p, DF table": wrong, "p, EG table": right})
print(pd.DataFrame(rows).round(3).to_string(index=False))
```

```text
      pair    tau  p, DF table  p, EG table
ETH on BTC -1.786        0.070        0.637
SOL on BTC -3.224        0.001        0.066
SOL on ETH -1.669        0.090        0.691
BTC on ETH -0.236        0.601        0.979
```

With the wrong table, SOL on BTC looks like a clear pass. With the right one, no pair passes at 5% over 2024. The last row is the first pair fitted the other way round, and it gives a different answer.

In-sample versus out-of-sample: $$\hat\beta, \hat\alpha$$ minimise $$\sum_t \hat S_t^2$$ in the formation window only. In the trading week nothing forces $$\hat S_t$$ toward 0.

**On real prices:** fit ETH on BTC from January to March 2024, freeze $$\hat\beta$$ and $$\hat\alpha$$, and follow the spread for three more months.

```python
window = prices.loc["2024-01":"2024-03"]
later = prices.loc["2024-04":"2024-06"]
alpha, beta, S_in = fit_pair(window["ETH"], window["BTC"])
S_out = later["ETH"] - beta * later["BTC"] - alpha    # alpha, beta frozen

width = S_in.std()
for name, S in [("fitted window", S_in), ("next 3 months", S_out)]:
    print(f"{name}:  average {abs(S.mean()) / width:.1f} widths from 0,"
          f"  largest distance {abs(S).max() / width:.1f}")
```

```text
fitted window:  average 0.0 widths from 0,  largest distance 2.3
next 3 months:  average 1.2 widths from 0,  largest distance 4.3
```

<figure id="figure-8">
  <img src="/assets/img/pairs-trading/frozen-hedge.png" width="1281" height="706" loading="lazy" alt="The ETH-BTC spread from January to June 2024, in widths. Until the end of March, where beta and alpha are fitted, it moves between minus 2.3 and plus 2.3 around 0. After that, with beta and alpha frozen, it falls to minus 4.3 in mid May and jumps back up on 20 May, when ETH rose 19 percent in a day and BTC only 8 percent.">
  <figcaption><strong>Figure 8.</strong> Real prices. Inside the window the average is exactly 0, because the fit forces it. After the window nothing forces it, and the spread moves away. This is why the paper fits again every week, and why only the frozen part is a fair test.</figcaption>
</figure>

### Nonlinear pull: ESTAR and the KSS test

**Idea:** trading costs make small gaps not worth trading. Only large gaps are. So the pull may be weak near 0 and strong far away. ESTAR is a model of such a pull, and KSS is the test for it.

Write the pull as the linear pull of (5) times a **switch** $$G$$. The switch is a number between 0 (pull off) and 1 (pull fully on) that depends on the gap:

$$
\Delta S_t = \gamma_1\,G(S_{t-1})\,S_{t-1} + \varepsilon_t \qquad (22)
$$

DF is the case $$G = 1$$: the pull is always fully on. The simplest nonlinear switch is a **band**: off inside $$\lvert S\rvert \le c$$, on outside. Inside the band the spread is a random walk. Outside, it feels the linear pull. (In the literature this is a threshold model, TAR.)

**ESTAR** (exponential smooth transition) is the smooth version of the band. Its switch turns on gradually, at a speed set by $$\theta > 0$$, around a centre $$c$$:

$$
G(S_{t-1};\theta,c) = 1 - e^{-\theta(S_{t-1}-c)^2} \qquad (23)
$$

<figure id="figure-9">
  <img src="/assets/img/pairs-trading/estar-pull.png" width="1307" height="1413" loading="lazy" alt="Two panels against the gap S from minus 30 to 30, with the band from minus 10 to 10 shaded. Top: the switch G. Linear (DF) is 1 everywhere. The band switch is 0 inside the band and 1 outside. ESTAR rises smoothly from 0 at the centre to 1 far away. Bottom: the pull, the expected next move. The linear pull is a straight line through 0. The band model is flat at 0 inside the band and follows the line outside. ESTAR is nearly flat near 0, like a cubic, and joins the line far away.">
  <figcaption><strong>Figure 9.</strong> The three switches, with γ₁ = −0.1, band c = 10 and θ = 0.01. (a) The switch G. (b) The pull γ₁GS, which is panel (a) times the straight blue line. For large gaps all three agree. Near the level they differ: DF pulls a little, the band model does not pull at all, and ESTAR pulls almost nothing.</figcaption>
</figure>

With $$c = 0$$:

$$
\Delta S_t = \gamma_1\big(1 - e^{-\theta S_{t-1}^2}\big)\,S_{t-1} + \varepsilon_t \qquad (24)
$$

The pull of ESTAR grows like $$S^3$$ near 0 and becomes the linear pull far away (green line in [Figure 9](#figure-9), panel b):

$$
\mathbb{E}[\Delta S_t \mid S_{t-1}] = \gamma_1 G(S_{t-1})\,S_{t-1} \approx
\begin{cases}
\gamma_1\theta\,S_{t-1}^3, & \theta S_{t-1}^2 \ll 1 \\
\gamma_1\,S_{t-1}, & \theta S_{t-1}^2 \gg 1
\end{cases} \qquad (25)
$$

In physics terms, the pull is a force. The linear pull $$\gamma_1 S$$ of (5) is a spring force, so its potential is a parabola, $$V \propto S^2$$. The ESTAR pull near 0 is $$\gamma_1\theta S^3$$, so its potential is $$V \propto S^4$$: a bowl with a much flatter bottom. Panel (b) of [Figure 9](#figure-9) plots the force, not the potential.

**The testing problem: two unknowns, one hidden.** ESTAR has two unknowns: $$\gamma_1$$, the strength of the pull, and $$\theta$$, how fast the switch turns on. The boring case is $$\theta = 0$$: the switch is never on, and the model is a random walk. A test must work exactly there.

**Two unknowns (ESTAR).** At $$\theta = 0$$, $$\gamma_1 = -0.1$$ and $$\gamma_1 = -5$$ both predict a next move of 0. No data can choose between them, so $$\gamma_1$$ cannot be estimated, and neither can its t-value. (Like measuring a spring's stiffness while it is unhooked.)

**One unknown (KSS).** For small $$\theta$$, a Taylor expansion merges the two unknowns into one, $$\delta = \gamma_1\theta$$:

$$
\begin{gathered}
e^{-\theta S_{t-1}^2} = 1 - \theta S_{t-1}^2 + O(\theta^2) \\
\Rightarrow\ G(S_{t-1};\theta) \approx \theta S_{t-1}^2 \qquad (26)
\end{gathered}
$$

$$
\begin{gathered}
\Delta S_t = \gamma_1\theta\,S_{t-1}^2\,S_{t-1} + \varepsilon^*_t \\
= \delta\,S_{t-1}^3 + \varepsilon^*_t, \\
\delta = \gamma_1\theta \qquad (27)
\end{gathered}
$$

($$\varepsilon^*_t$$ is the kick plus the dropped Taylor terms.) Now every value of $$\delta$$ shows in the data: $$\delta = 0$$ predicts 0, while $$\delta = -0.0001$$ predicts $$-0.0001\,S_{t-1}^3$$. So $$\delta$$ can always be estimated, even when it is 0. We do not need $$\gamma_1$$ itself: $$\delta = 0$$ means no pull, whichever factor is zero. The Taylor step is exact under $$H_0$$, and accurate near it, where a pull is hardest to detect. The test is DF-style, on one coefficient:

$$
H_0:\ \delta = 0\qquad\text{vs}\qquad H_1:\ \delta < 0 \qquad (28)
$$

**In code:** let a random walk choose between different values. A smaller misfit is better.

```python
walk = np.cumsum(np.random.default_rng(9).normal(0, 1, 501))
x, y = walk[:-1], np.diff(walk)                       # the boring case

def error_estar(gamma1, theta):                       # misfit of (24)
    return np.sum((y - gamma1 * (1 - np.exp(-theta * x**2)) * x)**2)

def error_kss(delta):                                 # misfit of (27)
    return np.sum((y - delta * x**3)**2)

print("ESTAR, theta = 0, gamma1 = -0.1, -1, -5:   ",
      *[f"{error_estar(g, 0):.1f}" for g in (-0.1, -1, -5)])
print("KSS, delta = 0, -0.0001, -0.0002:          ",
      *[f"{error_kss(d):.1f}" for d in (0, -0.0001, -0.0002)])
```

```text
ESTAR, theta = 0, gamma1 = -0.1, -1, -5:    518.5 518.5 518.5
KSS, delta = 0, -0.0001, -0.0002:           518.5 514.5 512.2
```

With ESTAR the misfit is the same for every $$\gamma_1$$, so the data cannot choose. With KSS every $$\delta$$ gives a different misfit, so the data can.

The same t-statistic, with $$x_t = S_{t-1}^3$$:

$$
\begin{gathered}
\hat\delta = \frac{\sum_t S_{t-1}^3\,\Delta S_t}{\sum_t S_{t-1}^6}, \\
\tau = \frac{\hat\delta}{SE(\hat\delta)} \qquad (29)
\end{gathered}
$$

Each point enters the fit with weight $$x_t^2 = S_{t-1}^6$$. This weight grows very fast with distance, so KSS listens mostly to the large gaps.

The test follows the same four steps. Only step 1 changes: it runs the simulated random walks through the $$S_{t-1}^3$$ regression.

The Engle-Granger lesson applies again: the simulation must copy the procedure we actually run. If the spread is given, the lines are close to the published KSS (2003) table (first row of [Table 8](#table-8)). The paper applies KSS to the fitted spread $$\hat S_t$$, and that needs the stricter lines of the second row:

```python
def kss_tau(S):
    """KSS (29): like DF, but x is the cube of where the spread was."""
    return slope_tau(S[..., :-1]**3, np.diff(S))

for series in (one, fitted):                          # rows of Table 8
    pile = kss_tau(series)[1]
    print(*np.quantile(pile, [0.50, 0.10, 0.05, 0.01]).round(2))
print(f"{np.mean(pile < -2.80):.0%}")                 # the wrong line
```

**Table 8.** Median and critical values of $$\tau$$ for the KSS test, with a given spread and with a fitted one.
{: .table-caption #table-8}

| Null procedure ($$n = 500$$, $$M = 10^4$$) | Median $$\tau$$ | $$\tau_{10\%}$$ | $$\tau_{5\%}$$ | $$\tau_{1\%}$$ |
|---|---|---|---|---|
| KSS: one random walk used as $$S_t$$ | −0.99 | −1.92 | −2.21 | −2.80 |
| KSS: two independent walks, fit (1), test $$\hat S_t$$ | −2.07 | −3.03 | −3.31 | −3.81 |

If the fitted spread is judged by the first-row line of [Table 8](#table-8) at 1% (−2.80), about 17% of unrelated pairs pass, not 1%. The paper does not say which lines it used.

Power, simulated ($$n = 500$$, $$\alpha = 5\%$$):

**Table 9.** Power of ADF and KSS on a linear pull and on an ESTAR pull (simulated, $$n = 500$$, $$\alpha = 5\%$$).
{: .table-caption #table-9}

| True model | ADF | KSS |
|---|---|---|
| Linear, $$\phi_1 = 0.97$$ | 97% | 75% |
| ESTAR (24), $$\gamma_1 = -1$$, $$\theta = 0.0003$$ | 67% | 85% |

{% details Code for Table 9 %}

```python
kicks = np.random.default_rng(6).normal(0, 1, (5000, 500))
linear = ar1(0.97, kicks)                             # a linear pull
estar = np.zeros((5000, 501))                         # (24), gamma1 = -1
for t in range(500):
    G = 1 - np.exp(-0.0003 * estar[:, t]**2)          # theta = 0.0003
    estar[:, t+1] = estar[:, t] - G * estar[:, t] + kicks[:, t]

for S in (linear, estar):                             # rows of Table 9
    ADF, KSS = df_tau(S)[1] < -1.95, kss_tau(S)[1] < -2.21
    print(f"{ADF.mean():.0%} {KSS.mean():.0%}")
```

{% enddetails %}

Each test wins on its own kind of pull. ADF catches the linear pull more often, and KSS catches the ESTAR pull more often. Neither test is better overall.

In the paper, Scenario 1 is run twice at the 1% level, once with ADF and once with KSS. The Sharpe ratios are close, 6.96 and 6.57, as [Table 9](#table-9) suggests.

### Johansen: all prices at once

**Idea:** for a basket, test all prices together instead of fitting one regression. The test says how many stationary spreads exist and gives their weights.

Price vector $$\mathbf{P}_t = (P^1_t,\dots,P^n_t)^\top$$. Each coin's next move depends on where all prices were, a VAR($$p$$) model:

$$
\mathbf{P}_t = \Pi_0 + \Pi_1\mathbf{P}_{t-1} + \cdots + \Pi_p\mathbf{P}_{t-p} + \boldsymbol{\varepsilon}_t \qquad (30)
$$

This is the same rewrite as for ADF. For $$p = 2$$, subtract $$\mathbf{P}_{t-1}$$, then add and subtract $$\Pi_2\mathbf{P}_{t-1}$$:

$$
\Delta\mathbf{P}_t = \Pi_0 + (\Pi_1 + \Pi_2 - I)\,\mathbf{P}_{t-1} - \Pi_2\,\Delta\mathbf{P}_{t-1} + \boldsymbol{\varepsilon}_t \qquad (31)
$$

In general (VECM, vector error correction model). Like $$\sum_i\phi_i - 1$$ in ADF, the matrix $$\Pi$$ holds the whole pull on the levels:

$$
\begin{gathered}
\Delta\mathbf{P}_t = \Pi_0 + \Pi\,\mathbf{P}_{t-1} - \sum_{i=1}^{p-1}\Gamma_i\,\Delta\mathbf{P}_{t-i} + \boldsymbol{\varepsilon}_t, \\
\Pi = \sum_{i=1}^{p}\Pi_i - I,\quad \Gamma_i = \Pi_{i+1} + \cdots + \Pi_p \qquad (32)
\end{gathered}
$$

Write $$\Pi = \mathbf{a}\,\mathbf{w}^\top$$. The pull then works in two steps, $$\Pi\mathbf{P}_{t-1} = \mathbf{a}\,(\mathbf{w}^\top\mathbf{P}_{t-1}) = \mathbf{a}\,S_{t-1}$$. First the **recipe** $$\mathbf{w}$$ mixes the prices into one number, the spread $$S_{t-1}$$. Then the **reaction** $$\mathbf{a}$$ turns it into a push on each coin: coin $$i$$ moves by $$a_i S_{t-1}$$ on average. $$\Pi$$ sees the prices only through the spreads, so its rank $$r$$ counts them:

**Table 10.** What the rank $$r$$ of $$\Pi$$ says about the prices.
{: .table-caption #table-10}

| $$r = \operatorname{rank}(\Pi)$$ | $$\Pi$$ | Meaning |
|---|---|---|
| 0 | $$\Pi = 0$$ | No pull on the levels: every combination wanders, no cointegration |
| $$0 < r < n$$ | $$\Pi = \mathbf{a}\,\mathbf{w}^\top$$, with $$\mathbf{a}$$ and $$\mathbf{w}$$ of size $$n\times r$$ | $$r$$ independent recipes (the columns of $$\mathbf{w}$$), each giving a stationary spread |
| $$n$$ | Full rank | $$\mathbf{P}_t$$ itself stationary |

"Independent" means that no recipe can be built from the others. Take three coins A, B and C, where A − B and B − C both come back to their level. A − C comes back too, but it is only the sum of the first two, so it is not counted: $$r = 2$$.

**In code:** three coins, first with one tie (A with B), then with two (A with B, and B with C).

```python
def simulate_coins(a, w, steps, rng):
    """(32) with one lag: each move = a (w.P) + kicks."""
    P = np.full((steps + 1, len(a)), 100.0)
    for t in range(steps):
        P[t+1] = P[t] + a @ (w.T @ P[t]) + rng.normal(0, 1, len(a))
    return P

one_tie = np.array([[1], [-1], [0]])               # one recipe:  A - B
two_ties = np.array([[1, 0], [-1, 1], [0, -1]])    # two: A - B and B - C
coins = [simulate_coins(-0.05 * w, w, 600, np.random.default_rng(5))
         for w in (one_tie, two_ties)]
```

<figure id="figure-10">
  <img src="/assets/img/pairs-trading/two-ties.png" width="1296" height="869" loading="lazy" alt="Six panels. Top row, one tie: A minus B comes back to 0, while B minus C and A minus C wander down to about minus 40. Bottom row, two ties: A minus B, B minus C and A minus C all come back to 0.">
  <figcaption><strong>Figure 10.</strong> Simulated. With one tie (top) only A − B comes back. With two ties (bottom) all three come back. But A − C is the sum of the other two, so it is not a new recipe, and r = 2.</figcaption>
</figure>

Two prices, $$r = 1$$, $$\mathbf{w} = (1, -\beta)^\top$$, so $$S_t = \mathbf{w}^\top\mathbf{P}_t = P^1_t - \beta P^2_t$$:

$$
\begin{gathered}
\Delta P^1_t = a_1 S_{t-1} + \cdots,\quad \Delta P^2_t = a_2 S_{t-1} + \cdots \\
\Rightarrow\ \mathbb{E}[\Delta S_t \mid S_{t-1}] = (a_1 - \beta a_2)\,S_{t-1} \qquad (33)
\end{gathered}
$$

The spread reverts if and only if $$a_1 - \beta a_2 < 0$$. Example: $$S_{t-1} = 10$$, $$a_1 = -0.05$$, $$a_2 = +0.02$$, $$\beta = 1$$ give $$\mathbb{E}[\Delta P^1_t] = -0.5$$, $$\mathbb{E}[\Delta P^2_t] = +0.2$$, so $$\mathbb{E}[\Delta S_t] = -0.7$$. The spread closes from both sides.

Note the shift from DF. DF watched only the spread and its pull. Here the pull acts on each **price**, but its size is set by the **spread**. Weighted by $$\mathbf{w}$$, the pushes add up to the DF pull on the spread:

$$
\begin{gathered}
\Delta S_t = \mathbf{w}^\top\Delta\mathbf{P}_t = (\mathbf{w}^\top\mathbf{a})\,S_{t-1} + \cdots, \\
\gamma_1 = \mathbf{w}^\top\mathbf{a} \qquad (34)
\end{gathered}
$$

In the example, $$\gamma_1 = -0.05 - 0.02 = -0.07$$, and $$-0.07 \times 10 = -0.7$$.

**In code:** the same example, with prices 110 and 100.

```python
w = np.array([1.0, -1.0])                 # recipe: coin 1 minus coin 2
a = np.array([-0.05, 0.02])               # reaction: push per unit of S
P = np.array([110.0, 100.0])              # so S = 10
Pi = np.outer(a, w)
print("Pi P in one step:       ", Pi @ P)
print("a (w.P) in two steps:   ", a * (w @ P))
print("both prices 50 higher:  ", Pi @ (P + 50))
print("rank of Pi:", np.linalg.matrix_rank(Pi), "  w.a:", (w @ a).round(2))
```

```text
Pi P in one step:        [-0.5  0.2]
a (w.P) in two steps:    [-0.5  0.2]
both prices 50 higher:   [-0.5  0.2]
rank of Pi: 1   w.a: -0.07
```

One step or two, the push is the same. Raising both prices by 50 changes nothing, because $$\Pi$$ only sees the gap.

**How $$r$$ is found.** The rank cannot be read off the estimate $$\hat\Pi$$. Noise makes its rows never exactly proportional, so $$\hat\Pi$$ always has full rank. The question is whether the extra directions are real or noise.

Johansen scores every recipe $$\mathbf{w}$$. The score $$\hat\nu$$ is the $$R^2$$ of a prediction: the share of the next price moves that you can guess from that recipe's spread.

1. **Pick a recipe, build its spread.** Compute $$S_{t-1} = \mathbf{w}^\top\mathbf{P}_{t-1}$$ at every step. That gives one number per step, as in DF.
2. **Ask whether this spread tells us the next moves.** Regress the next moves $$\Delta\mathbf{P}_t$$ on $$S_{t-1}$$. The share of the moves it explains is the score. (With several coins, it is the share for the mix of their moves that this spread predicts best.)
   - $$\hat\nu = 0$$: knowing $$S$$ tells nothing about the next move. It is all random kicks.
   - $$\hat\nu = 0.2$$: knowing $$S$$ explains 20% of the next moves. The other 80% are kicks.
   - $$\hat\nu = 1$$: knowing $$S$$ gives the next move exactly. That never happens with real data, so $$\hat\nu < 1$$.
3. **Compare two recipes.** Take two coins whose true spread is $$P^1 - P^2$$:

**Table 11.** Two recipes for the same two coins, and their scores.
{: .table-caption #table-11}

| Recipe | Its spread | Does it predict the next move? | Score $$\hat\nu$$ |
|---|---|---|---|
| $$(1, -1)$$ | $$P^1 - P^2$$ | Yes. A wide spread closes: coin 1 tends to fall, coin 2 to rise | about 0.20 |
| $$(1, 1)$$ | $$P^1 + P^2$$, the overall level (both coins up or down together) | No. The level is a random walk, so a high level says nothing about the next move | about 0 (noise) |

Johansen does not try recipes one by one. Among all recipes, $$\hat\nu_1$$ is the highest score. The recipe that earns it, $$\mathbf{w}_1$$, gives the best spread. Among the recipes whose spread moves independently of the first one, $$\hat\nu_2$$ is the highest score, and so on. Scaled versions such as $$(2, -2)$$ are the same recipe, and near-copies such as $$(1, -0.9)$$ only find the first spread again, so they are left out. Each new score must come from a genuinely new spread.

One eigenvalue calculation finds them all at once, as least squares finds the best slope without trying every slope. The score of a recipe is a ratio: the part of the spread's variance that is tied to the next moves, over the spread's whole variance. Maximizing it over $$\mathbf{w}$$ gives an eigenvalue problem:

$$
\text{score}(\mathbf{w}) = \frac{\mathbf{w}^\top A\,\mathbf{w}}{\mathbf{w}^\top B\,\mathbf{w}}
\quad\Rightarrow\quad
A\,\mathbf{w} = \nu\,B\,\mathbf{w} \qquad (35)
$$

The eigenvalues are the scores $$1 > \hat\nu_1 \ge \cdots \ge \hat\nu_n \ge 0$$, and the eigenvectors are the recipes $$\mathbf{w}$$, independent of each other by construction. In physics terms, it is the variational principle: the ground state minimizes the energy, the first excited state minimizes it among states orthogonal to the ground state, and both come from $$H\psi = E\psi$$. Here the score is maximized instead.

**In code:** with two coins we can try every recipe $$(1, -h)$$ and draw its score. One eigenvalue calculation finds the top directly.

```python
def johansen_matrices(P):
    """A and B of (35). A constant and the last move are removed first."""
    dP = np.diff(P, axis=0)
    other = np.column_stack([np.ones(len(dP) - 1), dP[:-1]])
    def clean(Y):
        return Y - other @ np.linalg.lstsq(other, Y, rcond=None)[0]
    Y, X = clean(dP[1:]), clean(P[1:-1])             # next moves, prices
    B = X.T @ X                                      # the whole variance
    A = X.T @ Y @ np.linalg.solve(Y.T @ Y, Y.T @ X)  # the part tied to Y
    return A, B

a, w = np.array([[-0.05], [0.02]]), np.array([[1], [-1]])
pair = simulate_coins(a, w, 1000, np.random.default_rng(11))
A, B = johansen_matrices(pair)
nu, recipes = eigh(A, B)                             # (35), lowest first

software = coint_johansen(pair, det_order=0, k_ar_diff=1)
print("scores by hand:   ", *nu[::-1].round(4))
print("statsmodels:      ", *software.eig.round(4))
h_best = -recipes[1, -1] / recipes[0, -1]            # recipe as (1, -h)
h_ols = fit_pair(pair[:, 0], pair[:, 1])[1]
print(f"hedge ratio h, truth 1:  Johansen {h_best:.2f}, OLS {h_ols:.2f}")
```

```text
scores by hand:    0.0474 0.0032
statsmodels:       0.0474 0.0032
hedge ratio h, truth 1:  Johansen 0.97, OLS 0.85
```

<figure id="figure-11">
  <img src="/assets/img/pairs-trading/score-curve.png" width="1318" height="755" loading="lazy" alt="The score of every recipe against h from minus 4 to 5. The curve is flat and low on the left, rises to one sharp top of 0.047 at h equal to 0.97, close to the true value 1, and falls again. The least-squares value, h equal to 0.85, sits a little to the left of the top. A dotted line marks the lowest score, 0.003.">
  <figcaption><strong>Figure 11.</strong> Simulated, with true recipe h = 1. The curve has one sharp top, and the eigenvector sits on it. With two coins, ν̂₁ is the highest point of the curve and ν̂₂ the lowest. In this sample least squares gives a hedge ratio that is too small.</figcaption>
</figure>

**The trace test.** Rank the scores, best first, and draw a line after the first $$r$$. The spreads above the line are accepted as real. The scores below it are the leftovers, and the test asks whether anything real is still hiding there. It adds up the leftovers and scales the sum by $$T$$, the number of steps. (Each score enters as $$-\ln(1-\hat\nu) \approx \hat\nu$$.) A small sum means only noise is left, so we stop at $$r$$. A large sum means a real spread is still there, so we move the line down one step and test again.

$$
\begin{gathered}
LR_{\text{trace}}(r) = -T\sum_{i=r+1}^{n}\ln\big(1 - \hat\nu_i\big), \\
H_0:\ \operatorname{rank}(\Pi) \le r,\quad r = 0, 1, \dots \qquad (36)
\end{gathered}
$$

The factor $$T$$ separates the two cases. A noise score shrinks like $$1/T$$, so $$T\hat\nu$$ stays a few units. A real score does not shrink, so $$T\hat\nu$$ grows with the data.

Try $$n = 3$$ coins, $$T = 500$$ steps and $$\hat\nu = (0.20,\ 0.01,\ 0.002)$$. The 5% lines (with a constant) are about 29.8 for $$r = 0$$ and 15.5 for $$r \le 1$$:

- Line before $$\hat\nu_1$$ ($$r = 0$$): all three scores are leftovers. $$LR = -500\,[\ln 0.80 + \ln 0.99 + \ln 0.998] \approx 118$$. Far above 29.8, so a real spread is hiding. Move the line down.
- Line after $$\hat\nu_1$$ ($$r \le 1$$): the leftovers are 0.01 and 0.002. $$LR = -500\,[\ln 0.99 + \ln 0.998] \approx 6$$. Below 15.5, so only noise is left. Stop.
- Result: $$r = 1$$. One spread, with the weights of the eigenvector of $$\hat\nu_1$$.

**In code:** the same sums, and then the pair of [Figure 11](#figure-11).

```python
def trace_LR(scores, T, r):
    """(36): the scores after the first r, added up and scaled by T."""
    return -T * np.log(1 - np.asarray(scores)[r:]).sum()

example, T = [0.20, 0.01, 0.002], 500
print(f"example:         LR(0) = {trace_LR(example, T, 0):.1f}"
      f"   LR(1) = {trace_LR(example, T, 1):.1f}")
T = len(pair) - 2                                    # the pair above
print(f"simulated pair:  LR(0) = {trace_LR(nu[::-1], T, 0):.1f}"
      f"   LR(1) = {trace_LR(nu[::-1], T, 1):.1f}")
print("5% lines for 2 coins:", *software.cvt[:, 1].round(1))
```

```text
example:         LR(0) = 117.6   LR(1) = 6.0
simulated pair:  LR(0) = 51.7   LR(1) = 3.2
5% lines for 2 coins: 15.5 3.8
```

For the pair, the first $$LR$$ is far above 15.5 and the second is below 3.8. So $$r = 1$$, which is the truth.

Each test is the same four steps as before. The boring case of the first test, $$r = 0$$, is $$n$$ independent random walks, the Engle-Granger null for $$n$$ coins. Step 1 simulates it, runs the whole recipe search and records $$LR$$, and the 95% quantile is the line. The logic is the same as ADF, only the number differs. ADF uses the distribution of the t-value $$\tau$$ under the boring case: a real pull pushes $$\tau$$ far to the left, so we reject when it falls below the line. Johansen uses the distribution of $$LR$$: a real spread pushes $$LR$$ far to the right, so we reject when it rises above the line.

One detail (added here): the published lines 29.8 and 15.5 are for walks **with a drift**, like prices in a rising market. For walks without a drift, a simulation gives about 32 and 18. Judged by the published lines, about 9% and 11% of those walks pass, not 5%.

{% details Code: our own lines, with and without a drift %}

```python
rng = np.random.default_rng(7)
for coins_n, line in [(3, 29.8), (2, 15.5)]:
    for drift in (1, 0):
        LR = np.empty(5000)
        for i in range(5000):                         # the four steps again
            P = np.cumsum(rng.normal(drift, 1, (500, coins_n)), axis=0)
            LR[i] = coint_johansen(P, det_order=0, k_ar_diff=1).lr1[0]
        print(f"{coins_n} walks, drift {drift}:"
              f"  our 5% line {np.quantile(LR, 0.95):.1f},"
              f"  above {line}: {np.mean(LR > line):.0%}")
```

```text
3 walks, drift 1:  our 5% line 30.1,  above 29.8: 5%
3 walks, drift 0:  our 5% line 32.2,  above 29.8: 9%
2 walks, drift 1:  our 5% line 15.6,  above 15.5: 5%
2 walks, drift 0:  our 5% line 18.0,  above 15.5: 11%
```

{% enddetails %}

**A caution.** With $$n$$ fitted weights, chance alone more easily produces a spread that looks stationary. This is the Engle-Granger lesson again: with 3 coins instead of 2, the EG 5% line moves from −3.34 to −3.74. Johansen's lines already allow for fitting $$\mathbf{w}$$. They do not allow for the search on top: the paper tries many baskets every week and keeps the best one.

**On the real coins:** BTC, ETH and SOL together, all 8,784 hours of 2024.

```python
real = coint_johansen(prices.values, det_order=0, k_ar_diff=1)
print("scores:    ", *[f"{score:.5f}" for score in real.eig])
print("LR:        ", *real.lr1.round(1))
print("5% lines:  ", *real.cvt[:, 1].round(1))
```

```text
scores:     0.00129 0.00060 0.00002
LR:         16.8 5.5 0.2
5% lines:   29.8 15.5 3.8
```

The first $$LR$$ is already below its line, so $$r = 0$$: no spread among the three coins in 2024. That agrees with Engle-Granger.

## Mean reversion and half-life {#mean-reversion-and-half-life}

Paper §5.2.

A spread that passes the tests comes back to its level. This section asks how fast. The answer is one number, the **half-life**: the time for a gap to shrink by half. The paper uses it twice, to pick the spread that returns fastest and to set the z-score window.

### Half-life from the DF regression

**Idea:** the slope that DF tests also measures the speed of the return. Each step, the spread keeps the same fraction of its gap, so the gap decays exponentially, like a radioactive sample.

Run the DF regression with a constant:

$$
\Delta S_t = a + b\,S_{t-1} + \varepsilon_t \qquad (37)
$$

The slope $$b$$ is the DF pull $$\gamma_1$$ of (5), negative for a spread that comes back. The constant $$a$$ allows the spread's level to be somewhere other than 0. It sets the level $$\mu = -a/b$$, where $$\Delta S_t = 0$$ on average. In terms of the gap $$S_t - \mu$$, (37) reads $$\mathbb{E}[S_t - \mu] = (1 + b)(S_{t-1} - \mu)$$: each step keeps a fraction $$1 + b$$ of the gap. After $$k$$ steps:

$$
\mathbb{E}[S_{t+k} - \mu] = (1 + b)^k\,(S_t - \mu) \qquad (38)
$$

Try $$1 + b = 0.97$$ and a gap of 10:

**Table 12.** How a gap of 10 closes when $$1 + b = 0.97$$.
{: .table-caption #table-12}

| Steps $$k$$ | 0 | 1 | 10 | 23 | 46 |
|---|---|---|---|---|---|
| Expected gap | 10 | 9.7 | 7.4 | **5.0** | 2.5 |

The gap halves after about 23 steps, and halves again after 23 more. Setting $$(1 + b)^k = 1/2$$ gives the half-life in steps:

$$
k_{1/2} = \frac{-\ln 2}{\ln(1 + b)} \approx \frac{\ln 2}{\lvert b\rvert} \qquad (39)
$$

The shortcut $$\ln 2/\lvert b\rvert$$ is accurate when the pull per step is small, which is always the case on minute data:

**Table 13.** Half-life in steps: the exact formula and the shortcut in (39).
{: .table-caption #table-13}

| $$1 + b$$ | 0.5 | 0.9 | 0.99 | 0.999 |
|---|---|---|---|---|
| Exact $$-\ln 2/\ln(1+b)$$ | 1.00 | 6.58 | 68.97 | 692.8 |
| Shortcut $$\ln 2/\lvert b\rvert$$ | 1.39 | 6.93 | 69.31 | 693.1 |

**In code:** start 5,000 spreads at 10 and follow their average.

```python
b = -0.03
kicks = np.random.default_rng(10).normal(0, 1, (5000, 150))
paths = ar1(1 + b, kicks, S0=10)                     # all start at 10
average = paths.mean(axis=0)
for k in (0, 23, 46, 69):
    print(f"step {k:2}:  average gap {average[k]:5.2f}"
          f"   formula (38) {10 * (1 + b)**k:5.2f}")
```

```text
step  0:  average gap 10.00   formula (38) 10.00
step 23:  average gap  4.92   formula (38)  4.96
step 46:  average gap  2.46   formula (38)  2.46
step 69:  average gap  1.22   formula (38)  1.22
```

<figure id="figure-12">
  <img src="/assets/img/pairs-trading/gap-halves.png" width="1298" height="790" loading="lazy" alt="Twelve single simulated spreads that start at 10 and scatter widely between minus 11 and 12, and the average of 5,000 spreads, which decays smoothly. Orange dots mark the average after each half-life of 23 steps: 10, 5, 2.5 and 1.25. The dotted formula 38 lies on the average.">
  <figcaption><strong>Figure 12.</strong> Simulated, with 1 + b = 0.97. A single spread is noisy. The average follows (38): 10, 5, 2.5, 1.25. Each halving takes the same 23 steps.</figcaption>
</figure>

**Half-life and the DF power table ([Table 6](#table-6)).** The test sees a pull only by watching the spread come back, again and again. So what matters is how many half-lives fit in the sample. A spread with few half-lives comes back only a handful of times, as a random walk also does by luck.

The size of the t-value shows this. From the DF section,

$$
\tau = \frac{\hat b}{SE},\qquad SE = \frac{\sigma}{\sqrt{\sum_t S_{t-1}^2}} \qquad (40)
$$

$$\tau$$ is large when the spread spends a lot of time away from 0, so we need the size of $$\sum_t S_{t-1}^2$$, in three steps.

**The variance of a stationary spread.** Measure the spread from its level, so its mean is 0, and take the variance of both sides of $$S_t = \phi_1 S_{t-1} + \varepsilon_t$$. The kick $$\varepsilon_t$$ is new, so it is independent of $$S_{t-1}$$, and independent variances add:

$$
\operatorname{Var}(S_t) = \phi_1^2\,\operatorname{Var}(S_{t-1}) + \sigma^2 \qquad (41)
$$

Read it as a balance, like water in a leaky bucket. The pull shrinks the old variance (only a fraction $$\phi_1^2$$ survives each step), and the kick adds new variance ($$+\sigma^2$$ each step). A stationary spread has reached the steady level, where the two cancel and the variance $$V$$ is the same at $$t$$ and $$t - 1$$:

$$
V = \phi_1^2\,V + \sigma^2
\quad\Rightarrow\quad
V = \frac{\sigma^2}{1 - \phi_1^2} \qquad (42)
$$

**For a weak pull.** Factor $$1 - \phi_1^2 = (1 - \phi_1)(1 + \phi_1)$$. Here $$1 - \phi_1 = \lvert b\rvert$$, and $$1 + \phi_1 \approx 2$$ when $$\phi_1$$ is close to 1:

$$
V \approx \frac{\sigma^2}{2\lvert b\rvert} \qquad (43)
$$

The weaker the pull, the farther the spread wanders. As $$b \to 0$$, $$V \to \infty$$: the random walk wanders without limit.

**From the variance to the sum.** The law of large numbers says that the average of many draws of a random quantity comes close to its expected value. Here each $$S_{t-1}^2$$ has expected value $$V$$, so the average $$\frac1n\sum_t S_{t-1}^2$$ comes close to $$V$$, and the sum comes close to $$nV$$. Neighbouring values of $$S$$ are not independent, since today's spread is mostly yesterday's. The average still settles at $$V$$, but more slowly: it needs many half-lives, not just many steps.

$$
\sum_t S_{t-1}^2 \approx n\,V \approx \frac{n\,\sigma^2}{2\lvert b\rvert} \qquad (44)
$$

**Put it together.** The kick size $$\sigma$$ cancels:

$$
\begin{gathered}
\tau \approx b\,\sqrt{\frac{n}{2\lvert b\rvert}} = -\sqrt{\frac{n\,\lvert b\rvert}{2}} \\
\approx -\sqrt{\frac{\ln 2}{2}\cdot\frac{n}{k_{1/2}}}
\approx -0.59\,\sqrt{\text{half-lives in the sample}} \qquad (45)
\end{gathered}
$$

**In code:** how fast does the average of $$S^2$$ settle at $$V$$, and what $$\tau$$ does $$nV$$ give?

```python
phi, n = 0.97, 500
V = 1 / (1 - phi**2)                                 # (42), kicks of size 1
S = ar1(phi, np.random.default_rng(13).normal(0, 1, 300_000))
print(f"V = {V:.1f}, average of S^2 over the first")
for steps in (100, 1000, 10_000, 300_000):
    print(f"{steps:7,} steps:  {np.mean(S[:steps]**2):.1f}")
SE = 1 / np.sqrt(n * V)                              # (40) with (44)
print(f"tau = b / SE = {(phi - 1) / SE:.2f}")
```

```text
V = 16.9, average of S^2 over the first
    100 steps:  19.0
  1,000 steps:  11.8
 10,000 steps:  16.8
300,000 steps:  17.0
tau = b / SE = -2.76
```

In this run the average is still 30% too low after 1,000 steps, which is 44 half-lives. And with $$nV$$ in place of the sum, $$\tau = -2.76$$. The simulated median in [Table 6](#table-6) is −2.8.

**How to read [Table 14](#table-14).** The catch rate comes from comparing the typical $$\tau$$ with the DF 1% line, $$-2.58$$ (99% confidence, from [Table 5](#table-5)). Each sample's $$\tau$$ scatters around the typical value, because the kicks are random. When the typical $$\tau$$ sits at the line, about half the samples cross it. The further past the line, the closer the catch rate is to 100%. The further short of it, the closer to 0%.

The formula against the simulated power of [Table 6](#table-6) ($$n = 500$$):

**Table 14.** Formula (45) against the simulation: half-lives in the sample, typical $$\tau$$ and catch rate.
{: .table-caption #table-14}

| $$\phi_1$$ | Half-life $$k_{1/2}$$ | Half-lives in 500 steps | $$\tau$$ by formula | Median $$\tau$$, simulated | DF says stationary (1% level) |
|---|---|---|---|---|---|
| 1 (random walk) | ∞ | 0 | 0 | −0.5 | 1% |
| 0.99 | 69 | 7 | −1.6 | −1.7 | 8% |
| 0.97 | 23 | 22 | −2.7 | −2.8 | 67% |
| 0.95 | 13.5 | 37 | −3.6 | −3.6 | 99% |

So the formula's real use is for cases nobody simulated: other pairs, windows and bar sizes. Count the half-lives, get the typical $$\tau$$, and compare it with the line. The typical $$\tau$$ reaches the 1% line (−2.58) when $$0.59\sqrt{\text{half-lives}} = 2.58$$, at about 19 half-lives, where about half the real spreads are caught. So a pair needs **about 20 half-lives** in the formation window to be detected reliably, and more to be caught almost always.

This is for a given spread. A fitted pair spread is judged by the stricter Engle-Granger line, −3.90 at 1%, and $$0.59\sqrt{\text{half-lives}} = 3.90$$ gives about 44 half-lives. Fitting also makes a real spread look a little tidier, which helps, so the true number is somewhat lower. Roughly, a fitted pair needs about twice as many half-lives, around 40. The paper's window is 3 months, about 2160 h. A 23 h half-life fits about 94 times and is easy to detect. A one-week half-life fits about 13 times and is often missed. Shorter bars do not help: what counts is the number of half-lives, not the number of bars.

**In code: a test of the formula.** Take samples of 250, 1,000 and 4,000 steps, with pulls chosen so that 4 to 70 half-lives fit in. Test each spread as it is. Then hide it inside a pair, fit $$\beta$$, and test again.

```python
rng = np.random.default_rng(14)
rows = []
for n in (250, 1000, 4000):                          # length of the sample
    for halves in (4, 8, 12, 16, 20, 25, 30, 36, 44, 55, 70):
        phi = 0.5 ** (halves / n)                    # this many half-lives
        start = rng.normal(0, 1, 1500) / np.sqrt(1 - phi**2)
        S = ar1(phi, rng.normal(0, 1, (1500, n)), S0=start)
        coin2 = np.cumsum(rng.normal(0, 1, (1500, n + 1)), axis=1)
        S_fit = fit_pair(2 * coin2 + 5 + S, coin2)[2]  # beta must be fitted
        given, pair_fit = df_tau(S)[1], df_tau(S_fit)[1]
        rows.append({"n": n, "halves": halves, "tau": np.median(given),
                     "given": np.mean(given < -2.58),
                     "fitted": np.mean(pair_fit < -3.90)})
power = pd.DataFrame(rows)

caught = power.groupby("halves")[["given", "fitted"]].mean()
for case in caught:
    half = np.interp(0.5, caught[case], caught.index)
    print(f"spread {case}: caught half the time at {half:.0f} half-lives")
```

```text
spread given: caught half the time at 18 half-lives
spread fitted: caught half the time at 36 half-lives
```

<figure id="figure-13">
  <img src="/assets/img/pairs-trading/half-lives.png" width="1241" height="808" loading="lazy" alt="Two panels against the number of half-lives in the sample, from 4 to 70. Left: the median tau falls from minus 1.4 to minus 5 along formula 45, and the markers for 250, 1,000 and 4,000 steps lie on top of each other. Right: the share of real spreads that pass at the 1 percent level. A given spread reaches 50 percent at 18 half-lives, a fitted pair at 36.">
  <figcaption><strong>Figure 13.</strong> Simulated. Each marker shape is a different sample length, and the three shapes lie on top of each other. Only the number of half-lives counts. (a) The median τ follows (45). (b) A given spread is caught half the time at 18 half-lives. A fitted pair needs 36, because its line is stricter.</figcaption>
</figure>

In practice: three months are 2,160 hours. If 36 half-lives must fit in, the half-life is at most 60 hours. Slower pairs are missed more often than not.

### The continuous-time version (OU)

**Why OU, after the last part?** The last part already gives the half-life, from the DF slope $$b$$ and (39). Nothing new is needed to compute it. The OU model adds three things the strategy uses:

1. **A speed that does not depend on the bar size.** The slope $$b$$ is a pull per bar, so the same spread gives a different $$b$$ on 1-minute bars than on 1-hour bars. The OU speed $$\theta$$ is a pull per unit of time, so half-lives can be compared in hours, whatever the bars.
2. **The width of the spread**, $$\sigma/\sqrt{2\theta}$$: how far the spread typically strays from its level. The z-score in the trading strategy measures the spread in units of this width.
3. **The paper's language.** The paper states the model as an OU process and sets the z-score window from $$\theta$$, (76)–(77).

Start with the first point. Take a spread whose gap closes 3% per hour:

**Table 15.** The same spread on hourly and on 1-minute bars.
{: .table-caption #table-15}

| Bar size | Pull per bar $$b$$ | Half-life in bars | Half-life in time |
|---|---|---|---|
| 1 hour | −0.03 | 23 | 23 h |
| 1 minute | −0.0005 | 1386 | 23 h |

The pull per unit of time is the same in both rows, $$\theta = -b/\Delta t = 0.03\ \text{h}^{-1}$$. The paper writes the model with this $$\theta$$, as an Ornstein-Uhlenbeck (OU) process:

$$
dS_t = \theta(\mu - S_t)\,dt + \sigma\,dW_t,\qquad \theta > 0 \qquad (46)
$$

Read it as the bar rule for a short bar $$\Delta t$$:

$$
\begin{gathered}
\Delta S = \underbrace{\theta\,(\mu - S)\,\Delta t}_{\text{pull toward }\mu} \\
+ \underbrace{\text{kick of size } \sigma\sqrt{\Delta t}}_{\text{noise}} \qquad (47)
\end{gathered}
$$

**The pull part** is (37) in other words: $$\theta\mu\,\Delta t - \theta\Delta t\,S = a + b\,S$$ gives $$b = -\theta\,\Delta t$$ and $$a = \theta\mu\,\Delta t$$. The two models are the same. OU only writes the per-bar numbers as a rate times $$\Delta t$$.

**In code:** one spread, simulated minute by minute for a year with $$\theta = 0.03$$ per hour, then fitted on four bar sizes.

```python
theta, dt = 0.03, 1 / 60                             # per hour, one minute
kicks = np.sqrt(dt) * np.random.default_rng(3).normal(0, 1, 365 * 24 * 60)
S = ar1(1 - theta * dt, kicks)                       # (47) for one year

for minutes in (1, 10, 60, 240):
    bars, hours = S[::minutes], minutes / 60
    b = np.polyfit(bars[:-1], np.diff(bars), 1)[0]   # the slope of (37)
    print(f"{minutes:3} min bars:  b = {b:8.5f}   theta = {-b / hours:.3f}"
          f"   half-life {np.log(2) / -b * hours:.1f} h")
```

```text
  1 min bars:  b = -0.00052   theta = 0.031   half-life 22.1 h
 10 min bars:  b = -0.00518   theta = 0.031   half-life 22.3 h
 60 min bars:  b = -0.03064   theta = 0.031   half-life 22.6 h
240 min bars:  b = -0.11207   theta = 0.028   half-life 24.7 h
```

$$b$$ depends on the bars. $$\theta$$ and the half-life in hours hardly do. The step at 240 minutes comes from the shortcut $$\theta \approx -b/\Delta t$$, which gets worse for long bars. The exact link is in (64).

**The kick part: the Wiener process.** The kicks scale as $$\sqrt{\Delta t}$$, not $$\Delta t$$, because independent kicks add their variances, not their sizes. Slice one hour into 60 one-minute kicks of size $$s$$: the hourly variance is $$60\,s^2$$, so the hourly size is $$\sqrt{60}\,s$$.

More generally, suppose one kick over a step $$\Delta t$$ has size $$\Delta t^{\,q}$$. Over a time $$T$$ there are $$T/\Delta t$$ independent kicks, and their variances add:

$$
\operatorname{Var}\Big(\sum_{k=1}^{T/\Delta t}\Delta W_k\Big) = \frac{T}{\Delta t}\,\Delta t^{\,2q} = T\,\Delta t^{\,2q-1}
\;\xrightarrow{\ \Delta t\to 0\ }\;
\begin{cases}
0, & q > \tfrac12 \\
T, & q = \tfrac12 \\
\infty, & q < \tfrac12
\end{cases} \qquad (48)
$$

Only $$q = 1/2$$ keeps a finite, non-zero randomness as the bars shrink. The running sum of such kicks is the Wiener process $$W_t$$ (Brownian motion, the diffusion law $$\langle x^2\rangle \propto t$$): $$W_0 = 0$$, its increments over separate intervals are independent, and $$W_t - W_s \sim \mathcal N(0,\ t - s)$$. $$\sigma$$ is the kick size per $$\sqrt{\text{unit time}}$$.

**In code:** cut one hour into 10, 100 and 1,000 bars, add up the kicks, and measure the variance of the sum.

```python
rng = np.random.default_rng(16)
print("bars    ", *[f"{bars:7}" for bars in (10, 100, 1000)])
for q in (1, 0.5, 0.25):
    var = []
    for bars in (10, 100, 1000):
        kicks = (1 / bars)**q * rng.normal(0, 1, (4000, bars))
        var.append(kicks.sum(axis=1).var())          # (48) with T = 1
    print(f"q = {q:<4}", *[f"{v:7.3f}" for v in var])
```

```text
bars          10     100    1000
q = 1      0.095   0.010   0.001
q = 0.5    0.972   0.987   1.013
q = 0.25   3.161   9.685  32.052
```

With $$q = 1$$ the randomness dies out. With $$q = 1/4$$ it explodes. With $$q = 1/2$$ it stays at 1.

**Why (46) is written with $$dW_t$$, not $$dW_t/dt$$.** The slope of $$W$$ over a step is $$\Delta W/\Delta t \sim \Delta t^{-1/2}$$, which blows up as $$\Delta t \to 0$$. So $$W_t$$ has no derivative, and (46) is shorthand for an integral equation:

$$
S_T = S_s + \int_s^T \theta(\mu - S_u)\,du + \sigma\int_s^T dW_u \qquad (49)
$$

**In code:** zoom into a smooth curve, and it becomes a straight line. Zoom into $$W$$, and it stays just as jagged.

```python
steps = 1_000_000
time = np.linspace(0, 1, steps)
smooth = np.sin(5 * time)
kicks = np.random.default_rng(17).normal(0, 1, steps) / np.sqrt(steps)
W = np.cumsum(kicks)

print("typical slope over a step of 0.1, 0.001 and 0.00001")
for name, x in [("smooth curve", smooth), ("W", W)]:
    slopes = [np.mean(abs(np.diff(x[::h]))) * steps / h
              for h in (100_000, 1000, 10)]
    print(f"{name:12}", *[f"{s:7.1f}" for s in slopes])
```

```text
typical slope over a step of 0.1, 0.001 and 0.00001
smooth curve     3.3     3.0     3.0
W                3.0    24.7   250.9
```

<figure id="figure-14">
  <img src="/assets/img/pairs-trading/zoom.png" width="1227" height="671" loading="lazy" alt="Six panels. Top row: a smooth curve, which becomes a straight line when zoomed in 30 and 1,000 times. Bottom row: a Wiener process, which looks equally jagged at every zoom.">
  <figcaption><strong>Figure 14.</strong> Simulated. Zoomed in, the smooth curve is a straight line, and that line is its slope. W looks just as jagged at every zoom, so it has no slope anywhere.</figcaption>
</figure>

With steps 100 times shorter, the typical slope of $$W$$ is about 10 times larger. That is the $$\Delta t^{-1/2}$$ above.

An integral against $$dW$$ (an Itô integral) is the limit of sums $$\sum_k f(t_k)\,(W_{t_{k+1}} - W_{t_k})$$. The function $$f$$ is taken at the start of each step: it may use the past, never the kick that comes next.

**In code:** take $$f = W$$ itself, once just before each kick and once just after it.

```python
rng = np.random.default_rng(27)
dW = rng.normal(0, 1, (20_000, 1000)) / np.sqrt(1000)  # one hour each row
W_after = np.cumsum(dW, axis=1)                        # W after each kick
W_before = W_after - dW                                # W before each kick
squares = np.sum(dW**2, axis=1)

print("average over 20,000 hours")
print(f"f before the kick:  {np.sum(W_before * dW, axis=1).mean():+.2f}")
print(f"f after the kick:   {np.sum(W_after * dW, axis=1).mean():+.2f}")
print(f"sum of (dW)^2:      {squares.mean():+.2f} (+- {squares.std():.2f})")
```

```text
average over 20,000 hours
f before the kick:  -0.01
f after the kick:   +0.99
sum of (dW)^2:      +1.00 (+- 0.05)
```

The two answers differ by $$\sum(\Delta W)^2 = 1$$, the length of the hour. Read it as trading: $$f$$ is the position and $$\Delta W$$ is the price move. A position chosen before the move earns 0 on average. A position chosen after the move earns money from pure noise. That is **look-ahead bias**.

**Reminder: how the integrating factor works, without noise.** This is only a worked example of the method, on an easier equation. Drop the kick from (46). What remains is an ordinary ODE, like an RC circuit discharging toward a voltage $$\mu$$:

$$
\frac{dS}{dt} = \theta(\mu - S) \qquad (50)
$$

Multiply by $$e^{\theta t}$$. The left side then becomes one derivative, and the $$S$$ terms cancel:

$$
\frac{d}{dt}\big(e^{\theta t}S\big) = e^{\theta t}\frac{dS}{dt} + \theta e^{\theta t}S = \theta\mu\,e^{\theta t} \qquad (51)
$$

Integrating gives

$$
S_t = \mu + (S_0 - \mu)\,e^{-\theta t} \qquad (52)
$$

The gap decays exponentially. Now the same method on the real equation, with the kick.

**Solving (46): the integrating factor.** Multiply by $$e^{\theta t}$$ again. With noise, we must first check the product rule. In discrete steps, the change of a product is exact: $$\Delta(XY) = X\,\Delta Y + Y\,\Delta X + \Delta X\,\Delta Y$$. Ordinary calculus drops the last term, a product of two small changes. With noise, that can fail: $$(dW)^2 = dt$$, so a product of two kicks is as large as a $$dt$$ term, while $$dt\,dW$$ and $$(dt)^2$$ are negligible. So Itô's product rule is $$d(XY) = X\,dY + Y\,dX + dX\,dY$$, and $$dX\,dY$$ survives only when both factors carry a $$dW$$.

**In code:** add up both kinds of products over one hour. Here $$X = e^{\theta t}$$ is smooth.

```python
rng = np.random.default_rng(28)
for bars in (10, 1000, 100_000):
    dW = rng.normal(0, 1, bars) / np.sqrt(bars)      # one hour of kicks
    dX = np.diff(np.exp(0.03 * np.linspace(0, 1, bars + 1)))  # smooth
    print(f"{bars:7,} bars:  sum of dX dW {abs(np.sum(dX * dW)):.4f}"
          f"   sum of dW dW {np.sum(dW * dW):.4f}")
```

```text
     10 bars:  sum of dX dW 0.0018   sum of dW dW 0.4523
  1,000 bars:  sum of dX dW 0.0000   sum of dW dW 0.9850
100,000 bars:  sum of dX dW 0.0000   sum of dW dW 0.9898
```

With a smooth factor the extra term vanishes. With two random factors it stays near 1. That is $$(dW)^2 = dt$$.

Here $$X = e^{\theta t}$$ and $$Y = S_t$$, with

$$
dX = \theta e^{\theta t}\,dt,\qquad dY = \theta(\mu - S_t)\,dt + \sigma\,dW_t \qquad (53)
$$

$$X$$ has no $$dW$$, so $$dX\,dY$$ contains only $$dt\,dt$$ and $$dt\,dW$$, and it is 0. The other two terms give

$$
\begin{gathered}
d\big(e^{\theta t}S_t\big) = e^{\theta t}\,dS_t + \theta e^{\theta t}S_t\,dt \\
= \theta\mu\,e^{\theta t}\,dt + \sigma e^{\theta t}\,dW_t \qquad (54)
\end{gathered}
$$

It is the same as the example above, plus one kick term. The $$S_t$$ terms cancel, which is the point of the factor. Integrate from $$s$$ to $$T$$ and divide by $$e^{\theta T}$$:

$$
\begin{gathered}
S_T = e^{-\theta(T-s)}S_s + \mu\big(1 - e^{-\theta(T-s)}\big) \\
+ \sigma\int_s^T e^{-\theta(T-u)}\,dW_u \qquad (55)
\end{gathered}
$$

The first two terms are the old gap decaying toward $$\mu$$. The last term is the sum of all kicks since $$s$$, each one faded by $$e^{-\theta(T-u)}$$: old kicks are mostly forgotten.

**In code:** the same kicks, used in two ways. Bar by bar with (47), and in one jump with (55).

```python
theta, mu, S0, dt = 0.03, 10.0, 25.0, 1 / 60
t = np.arange(150 * 60 + 1) * dt                     # 150 hours of minutes
kicks = np.sqrt(dt) * np.random.default_rng(19).normal(0, 1, len(t) - 1)

S = np.empty(len(t))                                 # way 1: bar by bar
S[0] = S0
for i in range(len(kicks)):
    S[i+1] = S[i] + theta * (mu - S[i]) * dt + kicks[i]            # (47)

def jump_to(T):                                      # way 2: one jump
    past = t[1:] <= T + 1e-9
    fade = np.exp(-theta * (T - t[1:][past]))        # old kicks count less
    old = np.exp(-theta * T)
    return old * S0 + mu * (1 - old) + np.sum(fade * kicks[past])  # (55)

hours = np.arange(0, 151, 6)
jumps = np.array([jump_to(T) for T in hours])
print(f"largest difference: {abs(jumps - S[hours * 60]).max():.3f}")
for age in (23, 46, 168):
    print(f"a kick that is {age:3} h old counts {np.exp(-theta * age):.2f}")
```

```text
largest difference: 0.001
a kick that is  23 h old counts 0.50
a kick that is  46 h old counts 0.25
a kick that is 168 h old counts 0.01
```

<figure id="figure-15">
  <img src="/assets/img/pairs-trading/two-ways.png" width="1279" height="777" loading="lazy" alt="A simulated spread over 150 hours that starts at 25, far above its level of 10. A blue line is computed bar by bar. Orange dots, computed in one jump every 6 hours, all lie on the line. A dashed curve shows the smooth decay toward 10 without kicks.">
  <figcaption><strong>Figure 15.</strong> Simulated. The dots land on the line. So the spread is the path without kicks, plus every kick faded by its age. A kick from 23 hours ago counts half. A kick from last week is almost forgotten.</figcaption>
</figure>

**The decay and the half-life.** Each kick has mean 0, and its weight is known before it happens, so the $$dW$$ integral has mean 0. With $$s = 0$$ and $$T = t$$:

$$
\mathbb{E}[S_t - \mu] = (S_0 - \mu)\,e^{-\theta t} \qquad (56)
$$

The same result comes from the bars of (38). The gap keeps a fraction $$1 + b = 1 - \theta\Delta t$$ per bar, there are $$t/\Delta t$$ bars in a time $$t$$, and $$(1 - \theta\Delta t)^{t/\Delta t} \to e^{-\theta t}$$ as $$\Delta t \to 0$$ (the compound-interest limit). Setting $$e^{-\theta t} = \tfrac12$$:

$$
t_{1/2} = \frac{\ln 2}{\theta} \qquad (57)
$$

It is the half-life of (39) in time instead of bars: $$t_{1/2} = k_{1/2}\,\Delta t$$.

**The width.** The kicks spread the spread out, and the pull squeezes it back. They balance at a steady width. To see it, follow the variance through one bar. Measure the spread from its level ($$\mu = 0$$). By (47), the old gap shrinks by the pull, and a new kick is added:

$$
S_{\text{new}} = (1 - \theta\Delta t)\,S_{\text{old}} + \text{kick},\qquad \operatorname{Var}(\text{kick}) = \sigma^2\Delta t \qquad (58)
$$

The kick is new, so it is independent of $$S_{\text{old}}$$, and independent variances add. A number times a random variable scales its variance by that number squared:

$$
\operatorname{Var}(S_{\text{new}}) = (1 - \theta\Delta t)^2\,\operatorname{Var}(S_{\text{old}}) + \sigma^2\Delta t \qquad (59)
$$

Expand $$(1 - \theta\Delta t)^2 = 1 - 2\theta\Delta t + \theta^2\Delta t^2$$ and drop the last term, which is tiny for a short bar:

$$
\begin{gathered}
\operatorname{Var}(S_{\text{new}}) \approx \operatorname{Var}(S_{\text{old}}) \\
\underbrace{-\;2\theta\Delta t\,\operatorname{Var}(S_{\text{old}})}_{\text{pull removes}} \;\underbrace{+\;\sigma^2\Delta t}_{\text{kick adds}} \qquad (60)
\end{gathered}
$$

It works like a bucket with a leak. The kicks pour in a fixed amount each bar, and the pull lets out a fixed share of what is inside. The level rises until the leak equals the inflow, and the variance stops changing. At balance the two are equal:

$$
\begin{gathered}
\sigma^2\,\Delta t = 2\theta\,\Delta t\,\operatorname{Var} \\
\Rightarrow\ \operatorname{Var} = \frac{\sigma^2}{2\theta}, \\
\text{width} = \frac{\sigma}{\sqrt{2\theta}} \qquad (61)
\end{gathered}
$$

The exact solution gives the same width, and also how it builds up. The kicks are independent, so their variances add. A kick over $$du$$ has variance $$du$$ and enters with weight $$f(u)$$ (the Itô isometry):

$$
\operatorname{Var}\Big(\int_s^T f(u)\,dW_u\Big) = \int_s^T f(u)^2\,du \qquad (62)
$$

With $$f(u) = \sigma e^{-\theta(T-u)}$$:

$$
\begin{gathered}
\operatorname{Var}(S_T \mid S_s) = \sigma^2\int_s^T e^{-2\theta(T-u)}\,du \\
= \frac{\sigma^2}{2\theta}\big(1 - e^{-2\theta(T-s)}\big)\;\xrightarrow{\ T\to\infty\ }\;\frac{\sigma^2}{2\theta} \qquad (63)
\end{gathered}
$$

It starts at 0 (the spread is known at time $$s$$), grows, and settles at $$\sigma^2/(2\theta)$$. The width is the typical distance of the spread from $$\mu$$. A stronger pull (larger $$\theta$$) makes the spread narrower, and bigger kicks (larger $$\sigma$$) make it wider. In physics, it is a particle diffusing in a harmonic trap. This is the scale that $$Z^{score}_t$$ measures in (71).

**In code:** fill the bucket bar by bar with (59), and compare it with (63) and with 20,000 simulated spreads.

```python
theta, dt = 0.03, 0.25                               # quarter-hour bars
t = np.arange(601) * dt
bucket = np.zeros(601)
for i in range(600):                                 # (59): leak, then pour
    bucket[i+1] = (1 - theta * dt)**2 * bucket[i] + dt
exact = (1 - np.exp(-2 * theta * t)) / (2 * theta)   # (63)

rng = np.random.default_rng(20)
paths = ar1(1 - theta * dt, np.sqrt(dt) * rng.normal(0, 1, (20_000, 600)))
print(f"width: formula (61) {1 / np.sqrt(2 * theta):.2f},"
      f" simulated {paths[:, -1].std():.2f}")
for k in (0.5, 1, 2):                                # (63) at k half-lives
    print(f"after {k:3} half-lives the variance is at {1 - 0.25**k:.0%}")
```

```text
width: formula (61) 4.08, simulated 4.08
after 0.5 half-lives the variance is at 50%
after   1 half-lives the variance is at 75%
after   2 half-lives the variance is at 94%
```

<figure id="figure-16">
  <img src="/assets/img/pairs-trading/leaky-bucket.png" width="1323" height="777" loading="lazy" alt="Two panels over 150 hours. Left: 25 simulated spreads that start at 0, with two blue curves that open up to plus and minus one width, 4.1. Right: the variance. The simulated spreads, the bucket and the exact formula lie on top of each other, rise quickly and level off at 16.7. The variance of a random walk goes straight up and leaves the plot.">
  <figcaption><strong>Figure 16.</strong> Simulated. (a) 25 spreads that start at the level, with one width on each side. (b) The 20,000 spreads, the bucket and the exact formula agree. A random walk has no leak, so its variance never stops growing.</figcaption>
</figure>

**The exact bar rule.** Take one bar, $$T - s = \Delta t$$, in the exact solution:

$$
\begin{gathered}
S_t = e^{-\theta\Delta t}S_{t-1} + \mu\big(1 - e^{-\theta\Delta t}\big) + \eta_t, \\
\eta_t \sim \mathcal N\Big(0,\ \frac{\sigma^2}{2\theta}\big(1 - e^{-2\theta\Delta t}\big)\Big) \qquad (64)
\end{gathered}
$$

This is exactly the regression (37), with $$1 + b = e^{-\theta\Delta t}$$ and $$a = -\mu b$$. So $$\theta = -\ln(1 + b)/\Delta t$$ exactly, and $$-b/\Delta t$$ is its first-order approximation. Then $$\ln 2/\theta = \Delta t \cdot \big(-\ln 2/\ln(1+b)\big)$$: the exact half-life in (39) is the exact OU half-life, counted in bars.

**The estimates.** In practice, everything comes from one fit of (37), with the first-order forms. The kick in one bar has size $$\sigma\sqrt{\Delta t}$$, and the regression measures it as the residual size $$\hat\sigma_\varepsilon$$:

$$
\begin{gathered}
\hat\theta = -\frac{\hat b}{\Delta t},\quad \hat\mu = -\frac{\hat a}{\hat b}, \\
\hat\sigma = \frac{\hat\sigma_\varepsilon}{\sqrt{\Delta t}},\quad \hat t_{1/2} = \frac{\ln 2}{\hat\theta} \qquad (65)
\end{gathered}
$$

**On real pairs:** one fit gives the half-life, which is a time, and the width, which is a price.

```python
def ou_fit(S, dt=1.0):
    """One fit of (37). Return theta, half-life and width, as in (65)."""
    S = np.asarray(S)
    x, y = S[:-1], np.diff(S)
    b, a = np.polyfit(x, y, 1)
    if b >= 0:                                       # no pull at all
        return 0.0, np.inf, np.inf
    theta = -b / dt
    sigma = np.std(y - a - b * x, ddof=2) / np.sqrt(dt)
    return theta, np.log(2) / theta, sigma / np.sqrt(2 * theta)

for y, x in pairs:
    S = fit_pair(prices[y], prices[x])[2]
    theta, half_life, width = ou_fit(S)
    print(f"{y} on {x}:  half-life {half_life:4.0f} h,"
          f"  width {width:5.1f} USDT")
```

```text
ETH on BTC:  half-life  931 h,  width 397.0 USDT
SOL on BTC:  half-life  265 h,  width  14.9 USDT
SOL on ETH:  half-life 1091 h,  width  29.8 USDT
```

**A trap: every series has a half-life.** The fit always returns a number, even when there is no pull. Fit 500 pairs of unrelated random walks, each 8,784 hours long:

```python
rng = np.random.default_rng(23)
walk1 = np.cumsum(rng.normal(0, 1, (500, len(prices))), axis=1)
walk2 = np.cumsum(rng.normal(0, 1, (500, len(prices))), axis=1)
fakes = fit_pair(walk1, walk2)[2]                    # 500 unrelated pairs
half_life = [ou_fit(S)[1] for S in fakes]
low, middle, high = np.quantile(half_life, [0.05, 0.50, 0.95])
print(f"fake half-lives: middle {middle:.0f} h, 90% between"
      f" {low:.0f} and {high:.0f} h")
```

```text
fake half-lives: middle 809 h, 90% between 311 and 3922 h
```

Two of the real half-lives, 931 and 1,091 hours, sit in the middle of the fakes. Only SOL on BTC is faster than nearly all of them, and it is the pair that came closest to passing the test. So a half-life means something only after the spread has passed. Test first, then measure.

### Example

One-minute bars, $$\Delta t = 1$$ min, and $$\hat b = -5\times 10^{-4}$$:

$$
\begin{gathered}
\hat\theta = 5\times10^{-4}\ \text{min}^{-1} = 0.03\ \text{h}^{-1}, \\
\hat t_{1/2} = \frac{0.693}{5\times10^{-4}} = 1386\ \text{min} \approx 23.1\ \text{h} \qquad (66)
\end{gathered}
$$

The half-life is uncertain, and the uncertainty is lopsided. If $$\hat b = -(5 \pm 2)\times 10^{-4}$$, then $$\lvert b\rvert = 7\times10^{-4}$$ gives 16.5 h (6.6 h shorter), and $$\lvert b\rvert = 3\times10^{-4}$$ gives 38.5 h (15.4 h longer). Because $$t_{1/2} \propto 1/\lvert b\rvert$$, an error in $$b$$ stretches the half-life more on the slow side. A spread may be much slower than it looks.

**In code:** take a spread whose true half-life is 23.1 hours. Measure it 4,000 times on three weeks of hourly bars, and 4,000 times on three months.

```python
phi = 0.5 ** (1 / 23.1)                              # the true half-life
rng = np.random.default_rng(24)
estimates = {}
for name, hours in [("3 weeks", 504), ("3 months", 2160)]:
    start = rng.normal(0, 1, 4000) / np.sqrt(1 - phi**2)
    S = ar1(phi, rng.normal(0, 1, (4000, hours)), S0=start)
    b = fit_pair(np.diff(S), S[:, :-1])[1]           # the slope of (37)
    estimates[name] = half_life = np.log(2) / -b
    low, middle, high = np.quantile(half_life, [0.05, 0.50, 0.95])
    print(f"{name:8}  middle {middle:.1f} h,"
          f"  90% between {low:.1f} and {high:.1f} h,"
          f"  too short {np.mean(half_life < 23.1):.0%}")
```

```text
3 weeks   middle 19.3 h,  90% between 11.3 and 34.5 h,  too short 70%
3 months  middle 22.5 h,  90% between 16.9 and 29.9 h,  too short 57%
```

<figure id="figure-17">
  <img src="/assets/img/pairs-trading/half-life-error.png" width="1212" height="730" loading="lazy" alt="Two overlapping histograms of 4,000 estimated half-lives, with a dashed line at the true value of 23.1 hours. With 3 weeks of data the pile is wide, peaks near 18 hours and has a long tail to the right. With 3 months it is narrower and peaks near 22 hours.">
  <figcaption><strong>Figure 17.</strong> Simulated. The estimate is rough, and more often too short than too long. With three weeks of data, 7 out of 10 estimates are too short.</figcaption>
</figure>

The strategy then picks the pair with the **shortest** estimate, which makes it worse. Expect the chosen spread to be slower than it looked.

The paper uses $$\hat t_{1/2}$$ twice: to select the spread (smallest $$t_{1/2}$$) and to set the z-score window, (76)–(77). It does not state the unit of $$\Delta t$$.

## The trading strategy {#the-trading-strategy}

Paper §3–4 and §6.

The last two sections built the tools: a test that says whether a spread comes back, and a half-life that says how fast. This section turns them into a strategy. Each week, the strategy picks one spread, watches how far it strays from its recent average, bets on its return when it strays far, and closes the bet when it comes back. First, the market it trades in.

### Market, data and costs

**Table 16.** Market, sample and schedule of the paper.
{: .table-caption #table-16}

| Item | Value |
|---|---|
| Exchange | BitMEX. It traded only derivatives at the time, so selling short was as easy as buying. |
| Sample | 27 Sep 2018 to 2 Oct 2019. One-minute bars of close, volume, best bid and best ask. |
| Schedule | Formation 3 months, trading 1 week, then roll forward 1 week. The trading weeks start from 26 Dec 2018 to 18 Sep 2019, 39 weeks in all. |
| Unit of account | XBT (bitcoin). About 1 XBT of capital per week. |
| Software | Python (statsmodels, arch). R for the nonlinear tests. |

**Table 17.** Contracts traded in the paper.
{: .table-caption #table-17}

| Contract | Type | Quoted in | Label in results |
|---|---|---|---|
| XBT/USD | Inverse perpetual | USD, settled in XBT | USD |
| ETH/USD | Quanto perpetual | USD, settled in XBT | ETHp, ETH(P) |
| ETH, EOS, LTC, XRP, BCH, TRX, ADA | Quarterly futures (Z18, H19, M19, U19) | XBT | ETH, ETH(F), EOS, … |

The paper runs three scenarios:

**Table 18.** The three scenarios of the paper.
{: .table-caption #table-18}

| Scenario | What is traded | Test |
|---|---|---|
| 1 | One pair per week, the passing pair with the shortest half-life | Engle-Granger (ADF) or KSS, at 1% |
| 2 | One basket per week, of up to 9 contracts | Johansen, at 10% |
| 3 | Each of the 28 pairs on its own, all year | None. It assumes the best pair is known in advance (hindsight). |

**Fees.** A *maker* places a limit order that waits in the order book. It adds liquidity, and BitMEX paid makers a rebate. A *taker* sends a market order that fills at once against the book. It removes liquidity and pays a fee. Perpetual contracts also pay or receive *funding* every 8 hours, which keeps their price close to the index:

$$
\begin{gathered}
f_{\text{maker}} = -0.025\%,\quad f_{\text{taker}} = +0.075\%, \\
\text{funding} = \pm 0.01\%\ \text{per 8 h (perpetuals)} \qquad (67)
\end{gathered}
$$

**The cost of one round trip.** A pair trade has two legs, and each leg is opened and closed, so a round trip is 4 fills. Take notional $$V$$ per leg and a relative bid-ask spread $$s$$. Each fill pays the fee $$f$$. A taker fill also crosses half the bid-ask spread, $$s/2$$:

$$
\begin{gathered}
C_{\text{rt}} \approx 4V\Big(f + \frac{s}{2}\Big) \\
\Rightarrow\ \frac{C_{\text{rt}}}{V} \approx \begin{cases} -0.10\%, & \text{all maker (no spread crossed)} \\ +0.30\% + 2s, & \text{all taker} \end{cases} \qquad (68)
\end{gathered}
$$

So the same trade earns 0.10% of $$V$$ as a maker and pays at least 0.30% as a taker. The gap of 0.40% per round trip, before the bid-ask spread, decides much of the results.

**In code:** put 1,000 in each leg. The last case, $$s = 0.45\%$$, is one price step of TRX/BTC on Binance in 2024.

```python
def round_trip_cost(V, f, s=0.0):
    """(68): four fills. Only a taker pays the bid-ask spread s."""
    return 4 * V * (f + s / 2)

MAKER, TAKER = -0.00025, 0.00075                     # (67)
print("cost with 1,000 in each leg")
for name, f, s in [("maker", MAKER, 0), ("taker, s = 0", TAKER, 0),
                   ("taker, s = 0.05%", TAKER, 0.0005),
                   ("taker, s = 0.45%", TAKER, 0.0045)]:
    print(f"{name:17} {round_trip_cost(1000, f, s):5.1f}")
```

```text
cost with 1,000 in each leg
maker              -1.0
taker, s = 0        3.0
taker, s = 0.05%    4.0
taker, s = 0.45%   12.0
```

With such a coarse price step, the hidden cost (the bid-ask spread) is three times the visible one (the fee).

**How the paper fills orders.**

- The signal uses bars $$t-1$$ and $$t-2$$, and the order is placed from bar $$t$$. So there is at least one bar of delay, and no look-ahead.
- A limit order fills only if the quoted size at that price covers it.
- Otherwise, a market order is used. In Scenario 3, that happened 51 to 479 times per pair, out of 1,850 to 3,262 trades.

This fill model has two known limits. The first is queue priority: when a trade prints at your price, it is not necessarily your order that filled, since others may be ahead in the queue. The second is adverse selection: limit orders tend to fill when the price moves against you, so filled trades are worse on average than all signals.

### The weekly loop

Each week runs the same steps. The formation window picks and measures the spread, and the trading week trades it:

```
for each week w = 1, …, 39:
  formation window: previous 3 months of 1-minute bars
    1. weights      (1)   S_t = P¹_t − β P²_t − α          → β̂, α̂ by OLS
    2. stationary?  (5)–(17) ADF or (27) KSS at 1%   |  basket: (32) Johansen at 10%
    3. speed        (65)  ΔS_t = a + b S_{t−1} + ε_t    → θ̂ = −b̂/Δt,  t½ = ln2/θ̂
    4. select       the passing spread with the smallest t½
  trading window: next week, β̂ and α̂ frozen
    5. window       (76)–(77)  λ = θ̂,  N = 2/λ − 1
    6. signal       (71)  Z_t = (S_t − S̄_t) / σ̂(S_t)
    7. trade        open at |Z| = 2, close at |Z| = 1
```

Steps 1–4 are covered in the two previous sections. Steps 5–7 follow, after a note on the weights.

**A real week, steps 1 to 4.** The week of 25 November 2024, with the three months before it as the formation window. The paper asks for a pass at 1%. With these three coins almost no week passes at 1%, so the code uses 5%. The week is chosen because it has several trades. It is a demonstration, not evidence that the strategy works.

```python
DAY, HOUR = pd.Timedelta(days=1), pd.Timedelta(hours=1)
week = pd.Timestamp("2024-11-25", tz="UTC")
past = prices.loc[week - 91 * DAY : week - HOUR]     # formation window

rows = []
for y, x in pairs:
    alpha, beta, S = fit_pair(past[y], past[x])                 # step 1
    p = coint(past[y], past[x], maxlag=0, autolag=None)[1]      # step 2
    theta, half_life, width = ou_fit(S)                         # step 3
    rows.append([y, x, alpha, beta, p, half_life, width])
table = pd.DataFrame(rows, columns=["y", "x", "alpha", "beta", "p",
                                    "half-life", "width"])
print(table.round({"alpha": 1, "beta": 4, "p": 3, "half-life": 0,
                   "width": 1}).to_string(index=False))

passing = table[table["p"] < 0.05]                              # step 4
fastest = passing["half-life"].idxmin()
y, x, alpha, beta, p, half_life, width = passing.loc[fastest]
print(f"chosen: {y} on {x},  1 / beta = {1 / beta:.0f}")
```

```text
  y   x  alpha   beta     p  half-life  width
ETH BTC 1005.3 0.0238 0.067       85.0   94.6
SOL BTC  -35.7 0.0029 0.020       58.0    6.2
SOL ETH -122.9 0.1092 0.247      123.0   12.0
chosen: SOL on BTC,  1 / beta = 341
```

Only SOL on BTC passes. Its half-life is 58 hours.

**How special is one pass?** Run the same test in every week from April to December, in both directions.

```python
p_values = []
for start in pd.date_range("2024-04-01", "2024-12-23", freq="7D", tz="UTC"):
    window = prices.loc[start - 91 * DAY : start - HOUR]
    for one_coin, other in permutations(prices.columns, 2):
        p_values.append(coint(window[one_coin], window[other],
                              maxlag=0, autolag=None)[1])

p_values = np.array(p_values)
print(f"{len(p_values)} tests")
for level in (0.01, 0.05, 0.10):
    print(f"passes at {level:3.0%}: {np.sum(p_values < level):2},"
          f"  expected by luck: {level * len(p_values):2.0f}")
```

```text
234 tests
passes at  1%:  1,  expected by luck:  2
passes at  5%:  7,  expected by luck: 12
passes at 10%: 16,  expected by luck: 23
```

There are fewer passes than luck alone would give. So these three coins show no sign of cointegration in 2024, and one pass among hundreds of tests means little.

### Spreads and weights

**Idea:** contracts trade in whole units, so the weights of the spread must be whole numbers.

The spread from the formation window:

$$
S_t = P^1_t - \beta P^2_t - \alpha \qquad (1)
$$

$$\hat\beta$$ and $$\hat\alpha$$ come from the formation window and stay frozen for the trading week. The traded spread uses integer weights:

$$
S^{modified}_t = w_1P^1_t + w_2P^2_t + c,\qquad w_i \in \mathbb{Z} \qquad (69)
$$

When $$\lvert\hat\beta\rvert < 1$$, rounding $$\hat\beta$$ itself would give 0 or 1, which loses the hedge. So the paper first divides (1) by $$\lvert\hat\beta\rvert$$, then rounds. One reading: $$w_1 = \operatorname{round}(1/\lvert\hat\beta\rvert)$$, $$w_2 = -\operatorname{sign}(\hat\beta)$$, $$c = -\hat\alpha/\lvert\hat\beta\rvert$$. For example, $$\hat\beta = 0.48$$ and $$\hat\alpha = 3$$ give $$S/0.48 = 2.08\,P^1 - P^2 - 6.25$$, so $$w_1 = 2$$, $$w_2 = -1$$ and $$c = -6.25$$: trade 2 contracts of coin 1 against 1 of coin 2. In the real week above, $$1/\hat\beta = 341$$, so the trade is 341 SOL against 1 BTC.

For a basket of up to 9 contracts (Scenario 2):

$$
S_t = w_1P^1_t + w_2P^2_t + \cdots + w_9P^9_t,\qquad w_i \in \mathbb{Z},\quad \min_i\lvert w_i\rvert = 1 \qquad (70)
$$

The weights come from the Johansen eigenvector, scaled so that the smallest $$\lvert w_i\rvert$$ is 1, then rounded. A basket is kept if $$p < 10\%$$ and its unit value is below about 3 XBT. The one with the smallest $$t_{1/2}$$ is traded. Week 1:

**Table 19.** Basket weights of Scenario 2 in week 1, in number of contracts.
{: .table-caption #table-19}

| | USD | ETHp | ETH | EOS | LTC | XRP | BCH | TRX | ADA |
|---|---|---|---|---|---|---|---|---|---|
| $$w_i$$ | −801 | −1668 | 3 | −54 | 35 | −5 | 1 | 8392 | 957 |

The weights count contracts, not money. TRX traded at a few millionths of an XBT and BCH at a few hundredths, so 8392 TRX and 1 BCH are positions of similar value. What matters is weight × price.

### Z-score

**Idea:** to decide when a spread is "far", measure its distance from its recent average in units of its typical width. That distance is the z-score.

$$
\begin{gathered}
Z^{score}_t = \frac{S_t - \overline{S_t}}{\hat\sigma(S_t)},\quad \overline{S_t} = \frac1N\sum_{i=t-N+1}^{t}S_i, \\
\hat\sigma(S_t) = \sqrt{\frac{1}{N-1}\sum_{i=t-N+1}^{t}\big(S_i - \overline{S_t}\big)^2} \qquad (71)
\end{gathered}
$$

Both the average and the width are taken over the last $$N$$ bars. For example, with $$\overline{S_t} = 0$$ and $$\hat\sigma = 5$$, a spread at $$S_t = -10$$ has $$Z = -2$$: two widths below its average. $$\hat\sigma$$ estimates the OU width $$\sigma/\sqrt{2\theta}$$ from the last section. With a window of only 3 half-lives it usually comes out too small, at about 60% of that width, because the spread has not shown its full range yet.

Two notes. The paper prints $$S_i$$ in the numerator, but $$S_t$$ is meant. And the average is rolling: the "home" of the spread follows slow drift during the week, while $$\hat\beta$$ and $$\hat\alpha$$ stay frozen.

### The window $$N$$ from $$\hat\theta$$

**Idea:** the window $$N$$ must match the speed of the spread. Too short, and the average chases the spread, so a real gap looks small. Too long, and the average is stale. The paper ties $$N$$ to the half-life in three steps: an exponential average with the same half-life as the spread, then a simple average with the same mean age.

**Step 1: the exponential average (EMA).** Each new bar gets weight $$\lambda$$, and the old average keeps the rest:

$$
\begin{gathered}
\text{EMA}_t = \lambda S_t + (1 - \lambda)\,\text{EMA}_{t-1},\quad \text{EMA}_1 = S_1, \\
0 < \lambda < 1 \qquad (72)
\end{gathered}
$$

Unrolled, a bar $$k$$ steps old has weight $$\lambda(1-\lambda)^k$$, and the weights add up to 1:

$$
\begin{gathered}
\text{EMA}_t = \lambda\sum_{k\ge0}(1-\lambda)^k S_{t-k}, \\
\sum_{k\ge0}\lambda(1-\lambda)^k = \frac{\lambda}{1-(1-\lambda)} = 1 \qquad (73)
\end{gathered}
$$

The weights decay exponentially, like the gap of a spread. The total weight on bars older than $$k$$ is

$$
\sum_{j\ge k}\lambda(1-\lambda)^j = (1-\lambda)^k \qquad (74)
$$

so the weights have a half-life too:

$$
\begin{gathered}
(1-\lambda)^{t_{1/2}} = \frac12 \\
\Rightarrow\ t_{1/2} = \frac{\ln 0.5}{\ln(1-\lambda)}\ \ (75) \\
\approx\ \frac{\ln 2}{\lambda}\ \ (76)
\end{gathered}
$$

**Step 2: match the half-lives.** Set the memory of the average equal to the half-life of the spread, (57): $$\ln 2/\lambda = \ln 2/\hat\theta$$, so $$\lambda = \hat\theta$$, with $$\hat\theta$$ per bar. The average then forgets at the same speed as the spread returns.

**Step 3: a simple average with the same mean age.** The z-score (71) uses a simple average over $$N$$ bars, not an EMA. The paper picks $$N$$ so that both averages have the same mean age of their weights (their centre of mass in time):

$$
\begin{gathered}
\lambda_{EMA} = \frac{2}{N_{SMA} + 1} \\
\Leftrightarrow\ N_{SMA} = \frac{2}{\lambda_{EMA}} - 1 \qquad (77)
\end{gathered}
$$

The derivation (added here). For the EMA, with $$r = 1 - \lambda$$ and $$\sum_{k\ge0} r^k = 1/(1-r)$$:

$$
\begin{gathered}
\sum_{k\ge0}k\,r^k = r\,\frac{d}{dr}\frac{1}{1-r} = \frac{r}{(1-r)^2} \\
\Rightarrow\ \text{EMA mean age} = \lambda\,\frac{r}{(1-r)^2} = \frac{1-\lambda}{\lambda} \qquad (78)
\end{gathered}
$$

For the simple average, the $$N$$ bars have ages $$0, 1, \dots, N-1$$ with equal weight:

$$
\begin{gathered}
\text{SMA mean age} = \frac1N\sum_{k=0}^{N-1}k = \frac{N-1}{2} \\
\Rightarrow\ \frac{N-1}{2} = \frac{1-\lambda}{\lambda} \\
\Leftrightarrow\ N = \frac{2}{\lambda} - 1 \qquad (79)
\end{gathered}
$$

**The result.** With $$\lambda = \hat\theta$$, the window is about three half-lives:

$$
N = \frac{2}{\hat\theta} - 1 = \frac{2}{\ln 2}\,t_{1/2} - 1 \approx 2.9\,t_{1/2} \qquad (80)
$$

**Table 20.** Smoothing factor $$\lambda$$, mean age and equivalent window $$N$$.
{: .table-caption #table-20}

| $$\lambda$$ | Mean age $$(1-\lambda)/\lambda$$ | $$N = 2/\lambda - 1$$ |
|---|---|---|
| 0.5 | 1 | 3 |
| 0.2 | 4 | 9 |
| $$5\times10^{-4}$$ | 1999 | 3999 (about 2.8 days of minutes) |

The last row of [Table 20](#table-20) is the 1-minute example of the last section: a half-life of 23 h gives a window of about 4000 minutes, close to 3 days.

Matching the half-lives is a rule of thumb, not a proof that this window earns the most. "Profit per trade and costs" below shows its price.

{% details Code: check (73) to (79) with numbers %}

```python
lam = 0.03                                           # theta per bar
N = 2 / lam - 1                                      # (77)
age = np.arange(20_000)
weight = lam * (1 - lam)**age                        # (73)
half_age = np.sum(np.cumsum(weight) < 0.5) + 1
print(f"half of the weight is on the last {half_age} bars,"
      f" ln2/lambda = {np.log(2) / lam:.1f}")        # (76)
print(f"mean age of the EMA:  {np.sum(age * weight):.1f} bars")    # (78)
print(f"mean age for N = {N:.0f}:  {(N - 1) / 2:.1f} bars")        # (79)
```

```text
half of the weight is on the last 23 bars, ln2/lambda = 23.1
mean age of the EMA:  32.3 bars
mean age for N = 66:  32.3 bars
```

{% enddetails %}

**In code:** one spread, three windows. How much of the true width does each window see?

```python
S = ar1(0.97, np.random.default_rng(31).normal(0, 1, 100_000))
true_width = 1 / np.sqrt(1 - 0.97**2)                # half-life 23 bars
for N in (10, 66, 600):
    share = pd.Series(S).rolling(N).std().mean() / true_width
    print(f"N = {N:3}:  rolling width {share:.0%} of the true one")
```

```text
N =  10:  rolling width 30% of the true one
N =  66:  rolling width 63% of the true one
N = 600:  rolling width 94% of the true one
```

<figure id="figure-18">
  <img src="/assets/img/pairs-trading/three-windows.png" width="1297" height="1189" loading="lazy" alt="Three stacked panels of the same simulated spread with a rolling average and a band of 2 rolling widths on each side. With a window of 10 bars the average follows every move and the band is narrow. With 66 bars the average moves slowly and lags behind. With 600 bars the average is almost flat and the band is wide.">
  <figcaption><strong>Figure 18.</strong> Simulated. The band is 2 rolling widths on each side, and we trade when the spread leaves it. (a) The average chases the spread, so even a big gap looks normal. (b) The paper's choice. (c) The average hardly moves. The true level here is 0 all the time, which favours the long window. On real spreads the level can shift, and then a long window is slow to notice.</figcaption>
</figure>

### Trading rules

**Idea:** open a trade when the spread is 2 widths from its average, and close it when it is back within 1 width. When $$Z \le -2$$ the spread is unusually low, so buy it: buy coin 1 and sell $$\hat\beta$$ of coin 2. When $$Z \ge +2$$ it is unusually high, so sell it.

The signal uses $$Z_{t-1}$$ and $$Z_{t-2}$$ (with $$Z = Z^{score}$$), and the order is placed at $$t$$, so there is no look-ahead.

**Table 21.** Trading rules: as printed in the paper, and with the two time indices swapped.
{: .table-caption #table-21}

| Signal | As printed in the paper | With $$t-1 \leftrightarrow t-2$$ swapped | Meaning of the swapped rule |
|---|---|---|---|
| Enter long | $$Z_{t-1} > -2,\ Z_{t-2} < -2$$ | $$Z_{t-2} > -2,\ Z_{t-1} < -2$$ | $$Z$$ falls through −2 |
| Exit long | $$Z_{t-1} < -1,\ Z_{t-2} > -1$$ | $$Z_{t-2} < -1,\ Z_{t-1} > -1$$ | $$Z$$ rises through −1 |
| Enter short | $$Z_{t-1} < +2,\ Z_{t-2} > +2$$ | $$Z_{t-2} < +2,\ Z_{t-1} > +2$$ | $$Z$$ rises through +2 |
| Exit short | $$Z_{t-1} > +1,\ Z_{t-2} < +1$$ | $$Z_{t-2} > +1,\ Z_{t-1} < +1$$ | $$Z$$ falls through +1 |

The text says a position opens when $$Z$$ moves beyond 2 widths and closes when it comes back within 1. The swapped column of [Table 21](#table-21) matches the text in all four rows, so the printed time indices are most likely interchanged. Read literally, the printed rules fire when $$Z$$ crosses back inside $$\pm 2$$, after the turn. That is a different strategy, and a variant worth testing.

The position $$q_t \in \{-1, 0, +1\}$$ (short, flat, long) follows the signals:

$$
q_t =
\begin{cases}
+1, & q_{t-1} = 0\ \text{and enter long} \\
-1, & q_{t-1} = 0\ \text{and enter short} \\
0, & (q_{t-1} = +1\ \text{and exit long})\ \text{or}\ (q_{t-1} = -1\ \text{and exit short}) \\
q_{t-1}, & \text{otherwise}
\end{cases} \qquad (81)
$$

**In code:** the swapped rule, and a short example to follow by eye.

```python
def positions(Z, enter=2, leave=1):
    """(81): +1 long, -1 short, 0 flat. Uses only Z[t-2] and Z[t-1]."""
    Z, q = np.asarray(Z).tolist(), [0, 0]
    for before, now in zip(Z[:-2], Z[1:-1]):
        new = q[-1]
        if new == 0 and before > -enter > now:       # falls through -2
            new = 1
        elif new == 0 and before < enter < now:      # rises through +2
            new = -1
        elif new == 1 and before < -leave < now:     # back through -1
            new = 0
        elif new == -1 and before > leave > now:     # back through +1
            new = 0
        q.append(new)
    return np.array(q)

Z = [0.0, -1.2, -2.4, -2.6, -1.7, -0.6, 0.3, 1.1, 2.2, 1.8, 0.7, 0.1]
print("t", *[f"{t:4}" for t in range(len(Z))])
print("Z", *[f"{z:4.1f}" for z in Z])
print("q", *[f"{q:4}" for q in positions(Z)])
```

```text
t    0    1    2    3    4    5    6    7    8    9   10   11
Z  0.0 -1.2 -2.4 -2.6 -1.7 -0.6  0.3  1.1  2.2  1.8  0.7  0.1
q    0    0    0    1    1    1    0    0    0   -1   -1    0
```

$$Z$$ falls through −2 at bar 2, and the position starts at bar 3. $$Z$$ rises through −1 at bar 5, and the position ends at bar 6. Always one bar later, because we can only act after we have seen the signal.

**The real week, steps 5 to 7.** SOL on BTC, with $$\hat\beta$$ and $$\hat\alpha$$ frozen.

{% details Helper: the bookkeeping of the trades %}

```python
def trade_table(q, S, mean, std):
    """One row per trade, with the two parts of the profit in (85)."""
    q, S, mean, std = (np.asarray(v) for v in (q, S, mean, std))
    opens = np.flatnonzero((q[1:] != 0) & (q[:-1] == 0)) + 1
    closes = np.flatnonzero((q[1:] == 0) & (q[:-1] != 0)) + 1
    closes = np.append(closes, len(q) - 1)[:len(opens)]  # close at the end
    side, Z = q[opens], (S - mean) / std
    return pd.DataFrame({
        "open": opens, "close": closes, "side": side,
        "Z open": Z[opens], "Z close": Z[closes],
        "S open": S[opens], "S close": S[closes],
        "profit": side * (S[closes] - S[opens]),
        "from Z": side * (Z[closes] * std[closes] - Z[opens] * std[opens]),
        "from average": side * (mean[closes] - mean[opens]),
        "width": std[opens]})
```

{% enddetails %}

```python
def trade_week(y, x, alpha, beta, half_life, week):
    """Steps 5 to 7 for one week, with alpha and beta frozen."""
    span = prices.loc[week - 91 * DAY : week + 7 * DAY - HOUR]
    S = span[y] - beta * span[x] - alpha
    N = round(2 / (np.log(2) / half_life) - 1)       # step 5: (80)
    mean, std = S.rolling(N).mean(), S.rolling(N).std()
    S, mean, std = S[week:], mean[week:], std[week:]
    Z = (S - mean) / std                             # step 6: (71)
    return N, S, mean, std, Z, positions(Z)          # step 7: (81)

N, S, mean, std, Z, q = trade_week(y, x, alpha, beta, half_life, week)
trades = trade_table(q, S, mean, std)
money = prices[y][week] + beta * prices[x][week]     # both legs, in USDT
trades["fees"] = 2 * TAKER * money                   # taker, in and out
trades["net"] = trades["profit"] - trades["fees"]
print(trades[["Z open", "Z close", "S open", "S close", "profit",
              "fees", "net"]].round(2).to_string(index=False))
print(f"window N = {N} h,  both legs {money:.0f} USDT,"
      f"  net {trades['net'].sum():.2f} USDT")
```

```text
 Z open  Z close  S open  S close  profit  fees   net
  -1.80    -0.09   -8.02    -0.31    7.71  0.81  6.90
  -1.59    -0.99   -7.79    -5.82    1.96  0.81  1.16
  -1.93    -1.90  -10.91   -12.23   -1.32  0.81 -2.13
window N = 165 h,  both legs 537 USDT,  net 5.93 USDT
```

<figure id="figure-19">
  <img src="/assets/img/pairs-trading/one-week.png" width="1307" height="1110" loading="lazy" alt="Two panels for the week of 25 November 2024. Top: the SOL-BTC spread in USDT falls from 0 to minus 12, below a rolling average that falls from 3 to minus 6. Bottom: the z-score with dashed lines at plus and minus 2 and dotted lines at plus and minus 1. Three shaded periods mark long trades, each opened after Z falls below minus 2. Two close near or above minus 1, and the last is still open at the end of the week.">
  <figcaption><strong>Figure 19.</strong> Real prices. The order goes in one bar after the signal, so Z at the entry is not exactly −2. The last trade was still open at the end of the week and is closed there. One good week proves nothing.</figcaption>
</figure>

### Profit per trade and costs

**Idea:** a trade earns the change of the spread between open and close. In units of the width, that is the distance $$Z$$ travels, from −2 to −1.

Since $$S_t = \overline{S_t} + Z_t\,\hat\sigma(S_t)$$, if $$\overline{S}$$ and $$\hat\sigma$$ stay constant over the trade:

$$
\begin{gathered}
\text{PnL}_{\text{long}} = S_{t_c} - S_{t_o} = \hat\sigma\,(Z_{t_c} - Z_{t_o}) \\
= \hat\sigma\,\big(-1 - (-2)\big) = \hat\sigma\qquad\text{(exit at 0 instead: } 2\hat\sigma) \qquad (82)
\end{gathered}
$$

So with a fixed average, each completed trade earns about one width, $$\hat\sigma$$. With the paper's rolling average it earns much less, as shown below.

Example: a pair with $$\beta = 2$$ and $$\alpha = 5$$, so $$S_t = P^1_t - 2P^2_t - 5$$, with $$\overline{S} = 0$$ and $$\hat\sigma(S) = 2$$. At $$t = 4$$, $$P^1 = 117$$ and $$P^2 = 54$$, so $$S = +4$$ and $$Z = +2$$: short the spread. At $$t = 5$$, $$P^1 = 119$$ and $$P^2 = 57$$, so $$S = 0$$: close.

**Table 22.** Worked example: profit of a short spread trade, leg by leg.
{: .table-caption #table-22}

| Leg | Open at $$t = 4$$ | Close at $$t = 5$$ | Profit |
|---|---|---|---|
| Coin 1: sell 1, then buy back | 117 | 119 | −2 |
| Coin 2: buy 2, then sell | 2 × 54 = 108 | 2 × 57 = 114 | +6 |
| **Total** | | | **+4** |

$$
q\,(S_{t_c} - S_{t_o}) = -1\times(0 - 4) = +4 = 2\hat\sigma \qquad (83)
$$

Both coins rose between $$t = 4$$ and $$t = 5$$, yet the short spread made money, because coin 1 rose by less than twice coin 2. The trade bets on the gap between the coins, not on their direction. In the mirror case, $$S = -4$$ ($$Z = -2$$): buy 1 of coin 1, sell 2 of coin 2, and earn as $$S$$ rises back to 0.

**Against the costs.** In this best case, a trade earns about $$\hat\sigma$$ and pays the round-trip cost from "Market, data and costs". It is worth taking only if

$$
\begin{gathered}
\hat\sigma(S) > C_{\text{rt}} \approx 4V\Big(f + \frac{s}{2}\Big) \\
\Rightarrow\ \frac{\hat\sigma(S)}{V} > 0.30\%\ \ \text{(taker, } s \to 0) \qquad (84)
\end{gathered}
$$

With taker fees, the width of the spread must be at least 0.3% of the position size, or the fees eat the whole profit. With maker rebates, every trade earns 0.1% on top, whatever the spread does.

**What the rolling average takes away.** Equation (82) assumes that the average and the width stand still during the trade. With the paper's window of about 3 half-lives they do not. A simulation (added here) shows the price. Take a long spread that truly comes back, with a half-life of 23.1 hours. Trade it with the rules above, once on 1-minute bars (1386 bars per half-life) and once on hourly bars. The profit per trade, in true widths $$\sigma/\sqrt{2\theta}$$:

```python
def run(half_life, bars, N=None):
    """Trade one long simulated spread. All results in true widths."""
    phi = 0.5 ** (1 / half_life)
    kicks = np.random.default_rng(1).normal(0, 1, bars)
    S = lfilter([1], [1, -phi], kicks)               # (3), a fast ar1
    S = pd.Series(S * np.sqrt(1 - phi**2))           # true width is now 1
    if N is None:                                    # true level and width
        mean, std = 0 * S, 0 * S + 1
    else:
        mean, std = S.rolling(N).mean(), S.rolling(N).std()
    return trade_table(positions((S - mean) / std), S, mean, std)

for half_life, bars in [(1386, 20_000_000), (23.1, 1_000_000)]:
    fixed = run(half_life, bars)
    rolling = run(half_life, bars, N=round(2.885 * half_life - 1))  # (80)
    for trades in (fixed, rolling):
        print(*trades[["from Z", "from average", "profit", "width"]]
              .mean().round(2))
```

**Table 23.** Profit per trade in true widths, with a fixed and with a rolling average (simulated).
{: .table-caption #table-23}

| | Fixed, 1-minute | Rolling, 1-minute | Fixed, hourly | Rolling, hourly |
|---|---|---|---|---|
| From $$Z$$ returning | 1.04 | 0.42 | 1.24 | 0.60 |
| From the average moving | 0 | −0.18 | 0 | −0.26 |
| **Profit per trade** | **1.04** | **0.24** | **1.24** | **0.34** |
| Width used when the trade opens | 1 | 0.49 | 1 | 0.51 |

Two things eat the profit:

1. **The rolling width is too small.** In 3 half-lives the spread does not show its full range. When a trade opens, the measured $$\hat\sigma$$ is only about half of the true width. So $$Z = -2$$ is really one true width away, not two.
2. **The average walks toward the spread** while the trade is open. Part of the gap closes without earning anything.

So a trade earns only about a quarter of the true width (about a third on hourly bars). The cost condition is then much harder to meet. With taker fees, the true width must be at least about 1.2% of the position size, not 0.3%. A longer window earns more per trade but trades less often. So $$N$$ is a setting to test on past data, not a law.

**In code:** try many windows on the hourly spread. A round trip costs 0.15 widths here. In the real week above it was 0.81 / 6.2 = 0.13.

```python
cost, bars = 0.15, 1_000_000                         # cost in true widths
rows = []
for k in (0.5, 1, 1.5, 2, 2.9, 4, 6, 9, 14, 20, 30, 50):
    trades = run(23.1, bars, N=max(5, round(k * 23.1)))  # k half-lives
    each, how_many = trades["profit"].mean(), 1000 * len(trades) / bars
    rows.append({"window": k, "each": each, "before": how_many * each,
                 "after": how_many * (each - cost)})
scan = pd.DataFrame(rows).set_index("window")
print(f"after costs:  {scan['after'][2.9]:.1f} at 2.9 half-lives,"
      f"  {scan['after'][9]:.1f} at 9")
```

```text
after costs:  4.0 at 2.9 half-lives,  5.9 at 9
```

<figure id="figure-20">
  <img src="/assets/img/pairs-trading/window-scan.png" width="1287" height="760" loading="lazy" alt="Two panels against the window length in half-lives, from 0.5 to 50 on a log scale. Left: the profit per trade rises from 0.06 to 1.1 true widths, and it is 0.34 at the paper's window of 2.9. Right: the profit per 1,000 bars. Before costs it peaks near 6 half-lives. After costs it is negative for windows of 1 half-life or less, 4.0 at the paper's window, and flat at almost 6 from about 6 to 30 half-lives.">
  <figcaption><strong>Figure 20.</strong> Simulated. (a) A longer window earns more per trade. (b) It also trades less often. After costs, the best windows here are 6 to 30 half-lives long, not 2.9. But this level never moves, which favours long windows. Real levels shift.</figcaption>
</figure>

### When Z returns but the trade loses

**Idea:** $$Z$$ is measured against a moving average. If the average itself drifts, $$Z$$ can come back to −1 while the spread has fallen further. The trade then closes "on signal" at a loss.

Without assuming constant $$\overline{S}$$ and $$\hat\sigma$$:

$$
\begin{gathered}
\text{PnL}_{\text{long}} = \big(\overline{S_{t_c}} - \overline{S_{t_o}}\big) + \big(Z_{t_c}\hat\sigma_{t_c} - Z_{t_o}\hat\sigma_{t_o}\big) \\
\overset{\hat\sigma\ \text{const}}{=}\; \Delta\overline{S} + \hat\sigma \\
\Rightarrow\ \text{PnL}_{\text{long}} < 0 \iff \Delta\overline{S} < -\hat\sigma \qquad (85)
\end{gathered}
$$

A long trade loses when the average falls by more than one width during the trade.

Example: entry at $$S = -10$$, with $$\overline{S} = 0$$, $$\hat\sigma = 5$$ and $$Z = -2$$. Exit at $$S = -25$$, with $$\overline{S} = -20$$, $$\hat\sigma = 5$$ and $$Z = -1$$. Then $$\text{PnL} = -20 + 5 = -15$$. $$Z$$ came back, but the spread did not: it broke away, and the average followed it down.

**On real prices:** the week of 3 June 2024, BTC on ETH. This trade is a short, so it needs the spread to fall.

```python
week = pd.Timestamp("2024-06-03", tz="UTC")
past = prices.loc[week - 91 * DAY : week - HOUR]
alpha, beta, S = fit_pair(past["BTC"], past["ETH"])
half_life = ou_fit(S)[1]
N, S, mean, std, Z, q = trade_week("BTC", "ETH", alpha, beta,
                                   half_life, week)
trade = trade_table(q, S, mean, std).iloc[0]         # q = -1, a short

print(f"Z  from {trade['Z open']:+.2f} to {trade['Z close']:+.2f}")
print(f"S  from {trade['S open']:+.0f} to {trade['S close']:+.0f} USDT")
print(f"profit {trade['profit']:+.0f} = {trade['from Z']:+.0f} from Z,"
      f" {trade['from average']:+.0f} from the average")
```

```text
Z  from +2.35 to +0.67
S  from +11 to +530 USDT
profit -520 = +511 from Z, -1031 from the average
```

<figure id="figure-21">
  <img src="/assets/img/pairs-trading/losing-week.png" width="1331" height="1097" loading="lazy" alt="Two panels for the week of 3 June 2024. Top: the BTC-ETH spread is sold near 0 on 3 June, rises to almost 1,900 USDT, and is closed at 530 on 7 June for a loss of 520 USDT. The rolling average climbs from minus 1,300 to minus 300 during the trade. Bottom: the z-score rises to 3.7, then sinks through plus 1, which closes the trade.">
  <figcaption><strong>Figure 21.</strong> Real prices. The signal says success: Z came back from +2.35 to +0.67. The account says loss: −520 USDT. The spread did not come down to its average. The average went up to the spread.</figcaption>
</figure>

The paper uses no stop-loss. Three simple candidates:

$$
\lvert Z_t\rvert > z_{\text{stop}},\qquad t - t_o > k\,t_{1/2},\qquad q\,(S_t - S_{t_o}) < -L \qquad (86)
$$

They close the trade when $$Z$$ goes too far (for example beyond 4), when the trade lasts much longer than the half-life (it should have closed by now), or when the loss passes a fixed limit $$L$$.

**In code:** would a stop have helped this trade? Apply all three, hour by hour.

```python
o, c = int(trade["open"]), int(trade["close"])
profit = S.iloc[o] - S.values[o : c + 1]             # hour by hour, short
stops = {"Z beyond 4": abs(Z.values[o : c + 1]) > 4,
         "longer than 1 half-life": np.arange(len(profit)) > half_life,
         "loss beyond 1 width": profit < -trade["width"]}            # (86)
print(f"no stop:  {profit[-1]:.0f} USDT after {len(profit) - 1} h")
for name, hit in stops.items():
    hour = np.argmax(hit)
    print(f"{name}: ", f"{profit[hour]:.0f} USDT after {hour} h"
          if hit.any() else "never reached")
```

```text
no stop:  -520 USDT after 101 h
Z beyond 4:  never reached
longer than 1 half-life:  -1329 USDT after 74 h
loss beyond 1 width:  -752 USDT after 26 h
```

Not this time. One stop never fired. The other two closed at a bigger loss, before the spread came part of the way back. A stop does not make a trade better. It limits the damage on the day the spread never comes back. Whether that pays over many trades is a question for a backtest.

## Results and assessment {#results-and-assessment}

Paper §7–8.

Three questions: did the strategy make money, is the result real, and where did the money come from? The short answer: yes, it made money within the sample, and the result is well above noise. But much of the profit is maker rebates, not trading. With taker fees instead, every version loses money.

**The Sharpe ratio** measures return per unit of risk. It is the yearly return divided by the yearly swing of the returns (the risk-free rate is taken as 0):

$$
SR = \frac{R_{\text{ann}}}{\sigma_{\text{ann}}} \qquad (87)
$$

For example, $$SR = 7$$ means the yearly return is 7 times its yearly swing. Real strategies rarely sustain more than about 2, so the 7 to 8 in [Table 24](#table-24) is extraordinary. That is why the checks further down matter.

**Table 24.** Reported results of Scenarios 1 and 2.
{: .table-caption #table-24}

| | Scenario 1 (ADF) | Scenario 1 (KSS) | Scenario 2 (Johansen) |
|---|---|---|---|
| Mean monthly return | 17.3% | 13.9% | Not reported |
| Months with a profit | About 90% | About 90% | Not reported |
| Share of profit from rebates | 35% | 26% | 56% (0.81 of 1.44 XBT) |
| $$\sigma_{\text{ann}}$$ | 30.0% | 25.8% | 24.7% |
| $$SR$$ | 6.96 | 6.57 | 7.94 |

Scenario 1 had a maximum drawdown of about 0.15 XBT.

Scenario 3, a selection from the 28 pairs:

**Table 25.** Reported results of Scenario 3, for five of the 28 pairs.
{: .table-caption #table-25}

| Pair | Profitable days | Trades | PnL (XBT) | Max drawdown | $$R_{\text{ann}}$$ | $$\sigma_{\text{ann}}$$ | $$SR$$ |
|---|---|---|---|---|---|---|---|
| ETH(P)–ETH(F) | 64% | 3262 | 0.10 | −40% | 10% | 35% | 0.29 |
| ETH(P)–XRP | 63% | 1994 | 0.37 | −45% | 37% | 33% | 1.10 |
| EOS–LTC | 72% | 2223 | 1.63 | −11% | 163% | 22% | 7.39 |
| BCH–ADA | 79% | 2390 | 2.84 | −21% | 283% | 28% | 10.21 |
| TRX–ADA | 82% | 3122 | 3.63 | −24% | 362% | 18% | 20.38 |

The range, from 0.29 to 20.38, shows that the choice of pair matters a lot. But Scenario 3 assumes the best pair is known in advance. Each pair is judged on the whole year, and with 28 pairs the best Sharpe ratio is inflated by selection. So 20.38 is an upper bound, not a forecast.

### Checks

The reported ratios match their own inputs. A monthly return times 12 gives the yearly return, and dividing by the yearly swing gives the Sharpe ratio (reported values in parentheses):

$$
\begin{gathered}
\frac{12\times 17.3\%}{30.0\%} = 6.92\ (6.96), \\
\frac{12\times 13.9\%}{25.8\%} = 6.47\ (6.57), \\
\frac{10.17}{34.72} = 0.29,\quad \frac{362.18}{17.77} = 20.38 \qquad (88)
\end{gathered}
$$

A Sharpe ratio measured over a short sample is itself noisy. Its standard error is about $$1/\sqrt{\text{years}}$$ (Lo, 2002, with $$T$$ in years and a small per-period Sharpe ratio $$SR_p$$). The sample is 39 weeks, about 0.75 years:

$$
\begin{gathered}
SE(SR) \approx \sqrt{\frac{1 + SR_p^2/2}{T}} \approx \frac{1}{\sqrt T} \\
= \frac{1}{\sqrt{0.75}} \approx 1.2 \\
\Rightarrow\ SR \approx 7.0 \pm 1.2 \qquad (89)
\end{gathered}
$$

So within the sample the result is about 6 standard errors from zero: not luck. The open question is whether it can be repeated, and that depends on where the profit came from.

**In code:** simulate traders with no skill, and traders with a true Sharpe ratio of 7, each measured over 39 weeks. Then take the best of 28 traders with no skill, as Scenario 3 takes the best of 28 pairs.

```python
rng = np.random.default_rng(41)

def measured_sharpe(true, shape):
    """Sharpe ratios (87), measured on 39 weeks of daily returns."""
    daily = rng.normal(true / np.sqrt(365), 1, (*shape, 39 * 7))
    return daily.mean(-1) / daily.std(-1, ddof=1) * np.sqrt(365)

no_skill = measured_sharpe(0, (10_000,))
skill = measured_sharpe(7, (10_000,))
best = measured_sharpe(0, (10_000, 28)).max(axis=1)  # best of 28, no skill
print(f"error: {no_skill.std():.2f} (no skill), {skill.std():.2f} (true 7)")
print(f"no skill, but measured above 2: {np.mean(no_skill > 2):.0%}")
print(f"best of 28 with no skill: typically {np.median(best):.1f},"
      f" above {np.quantile(best, 0.95):.1f} in 1 case out of 20")
```

```text
error: 1.17 (no skill), 1.19 (true 7)
no skill, but measured above 2: 4%
best of 28 with no skill: typically 2.3, above 3.4 in 1 case out of 20
```

<figure id="figure-22">
  <img src="/assets/img/pairs-trading/sharpe-luck.png" width="1204" height="745" loading="lazy" alt="Three histograms of the measured Sharpe ratio. No skill: centred at 0, between about minus 3 and 3. The best of 28 with no skill: centred at 2.3, between about 1 and 4. True Sharpe ratio 7: centred at 7, between about 4 and 10.">
  <figcaption><strong>Figure 22.</strong> Simulated. The measurement is off by about ±1.2, as (89) says. A Sharpe ratio of 7 is far outside what luck gives. Choosing the best of 28 worthless pairs shows 2 to 3 from nothing.</figcaption>
</figure>

Selection alone gives 2 or 3, not 20.38. So it does not explain the best pair of Scenario 3.

Scenario 2's profit splits as

$$
1.44\ \text{XBT} = 0.81\ \text{(rebates)} + 0.63\ \text{(spread trades)} \qquad (90)
$$

### Where the profit comes from

<figure id="figure-23">
  <img src="/assets/img/pairs-trading/paper-fig5.png" width="667" height="600" loading="lazy" alt="Line chart from the paper, December 2018 to September 2019. Two solid lines show realised profit without commission profits for Scenario 1 with the ADF test (blue, ending near 1.0 XBT) and the KSS test (red, ending near 0.9 XBT). Two dotted lines show the commission profits (rebates), rising almost straight to about 0.55 XBT (ADF) and 0.33 XBT (KSS).">
  <figcaption><strong>Figure 23.</strong> Reproduced unchanged from Figure 5 of <a href="https://arxiv.org/abs/2109.10662">Tadi and Kortchemski (2021), arXiv:2109.10662</a>, under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a>. Paper's caption: "Pairs trading strategy P&amp;L in the first scenario". Solid lines: profit from the spread trades. Dotted lines: rebates, which rise almost in a straight line.</figcaption>
</figure>

[Figure 23](#figure-23) plots Scenario 1's realised PnL without rebates and the rebates as separate lines. Read at the end of the sample (±0.02 XBT):

**Table 26.** Scenario 1 profit split into spread PnL and rebates, read from [Figure 23](#figure-23).
{: .table-caption #table-26}

| Scenario 1 | Spread PnL (XBT) | Rebates (XBT) | Total (XBT) | Total / 9 months | Rebate share |
|---|---|---|---|---|---|
| ADF | ≈ 1.00 | ≈ 0.55 | ≈ 1.55 | 17.2% (reported 17.3%) | 35% (reported 35%) |
| KSS | ≈ 0.92 | ≈ 0.33 | ≈ 1.25 | 13.9% (reported 13.9%) | 26% (reported 26%) |

<figure id="figure-24">
  <img src="/assets/img/pairs-trading/paper-fig6.png" width="667" height="591" loading="lazy" alt="Bar chart from the paper of monthly returns from January to September 2019 for Scenario 1 with ADF (blue), Scenario 1 with KSS (yellow) and Scenario 2 with Johansen (magenta). Most months are positive, between about 4% and 24%. April 2019 is negative for all three, and Scenario 2 has one month near 46% in March.">
  <figcaption><strong>Figure 24.</strong> Reproduced unchanged from Figure 6 of <a href="https://arxiv.org/abs/2109.10662">Tadi and Kortchemski (2021), arXiv:2109.10662</a>, under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a>. Paper's caption: "Monthly return in the first and second scenarios". Each month has three bars: Scenario 1 with ADF, Scenario 1 with KSS, and Scenario 2.</figcaption>
</figure>

So the reported mean monthly returns include the rebates. The nine monthly bars of [Figure 24](#figure-24) average about 10.5% (ADF) and 9.4% (KSS) by my reading, closer to the spread PnL alone. The rebate line is almost straight: it adds return but little volatility. At the same $$\sigma_{\text{ann}}$$, without rebates:

$$
\begin{gathered}
SR_{\text{ADF}} \approx \frac{12\times(1.00/9)}{30.0\%} \approx 4.4, \\
SR_{\text{KSS}} \approx \frac{12\times(0.92/9)}{25.8\%} \approx 4.8 \qquad (91)
\end{gathered}
$$

**What if the trades paid taker fees?** The rebates tell us how much was traded. Step by step, for Scenario 1 with ADF:

1. The rebates are 0.55 XBT, at 0.025% per maker fill. So the maker trading volume $$N_{\text{maker}}$$ was at least 0.55 / 0.025% = 2,200 XBT.
2. Paying the taker fee of 0.075% on that volume instead costs at least 1.65 XBT.
3. That is more than the 1.00 XBT earned by the spread trades, so the result turns into a loss of at least 0.65 XBT.
4. The strategy breaks even only if the fee per fill is below 1.00 / 2,200 = 0.045%.

In formulas, the volume is "at least" because the few market orders paid fees, which reduce the net rebate:

$$
N_{\text{maker}} \ge \frac{\text{rebates}}{0.025\%} \qquad (92)
$$

Paying the taker fee on that volume instead, with $$f^*$$ the break-even fee per fill:

$$
\begin{gathered}
\text{PnL}_{\text{taker}} \le \text{PnL}_{\text{spread}} - 0.075\%\,N_{\text{maker}}, \\
f^* \le \frac{\text{PnL}_{\text{spread}}}{N_{\text{maker}}} \qquad (93)
\end{gathered}
$$

**In code:** (92) and (93) for all three versions.

```python
paper = {"Scenario 1, ADF": (1.00, 0.55),            # spread PnL, rebates
         "Scenario 1, KSS": (0.92, 0.33), "Scenario 2": (0.63, 0.81)}
for pnl, rebates in paper.values():                  # rows of Table 27
    volume = rebates / 0.00025                       # (92)
    fees = TAKER * volume
    print(round(volume), round(fees, 2), round(pnl - fees, 2),
          f"{pnl / volume:.3%}")                     # (93)
```

**Table 27.** Upper bounds on the profit if every trade paid taker fees.
{: .table-caption #table-27}

| (XBT) | $$\text{PnL}_{\text{spread}}$$ | Rebates | $$N_{\text{maker}}$$ | Taker fees | $$\text{PnL}_{\text{taker}}$$ | $$f^*$$ |
|---|---|---|---|---|---|---|
| Scenario 1, ADF | 1.00 | 0.55 | ≥ 2,200 | ≥ 1.65 | ≤ −0.65 | ≤ 0.045% |
| Scenario 1, KSS | 0.92 | 0.33 | ≥ 1,320 | ≥ 0.99 | ≤ −0.07 | ≤ 0.070% |
| Scenario 2 | 0.63 | 0.81 | ≥ 3,240 | ≥ 2.43 | ≤ −1.80 | ≤ 0.019% |

About 2,200 XBT of maker volume on about 1 XBT of capital is roughly 56 XBT traded per week. With taker fees, all three versions lose money, even before counting the bid-ask spread that market orders pay. The edge exists only with maker fills and rebates.

<figure id="figure-25">
  <img src="/assets/img/pairs-trading/any-fee.png" width="1519" height="852" loading="lazy" alt="Three falling lines: the profit over 39 weeks in XBT against the fee per fill, from the maker rebate of minus 0.025 percent to 0.08 percent. At the maker rebate all three are between 1.2 and 1.6. Scenario 2 crosses zero at 0.019 percent, Scenario 1 with ADF at 0.045 percent and Scenario 1 with KSS at 0.070 percent, all before the taker fee of 0.075 percent.">
  <figcaption><strong>Figure 25.</strong> The paper's profit at any fee, from (92) and (93). At the maker rebate on the left, all three versions earn. All three lines cross zero before the taker fee on the right. The basket (Scenario 2) has the best Sharpe ratio in the paper and is the most fragile: it breaks even at 0.019% per fill.</figcaption>
</figure>

<figure id="figure-26">
  <img src="/assets/img/pairs-trading/paper-fig7.png" width="667" height="590" loading="lazy" alt="Line chart from the paper of Scenario 2 profit by contract, December 2018 to September 2019. TRX ends highest near 0.41 XBT, ADA near 0.37 and XRP near 0.29. ETH, ETHp, BCH and LTC end lower, and USD and EOS end slightly below zero.">
  <figcaption><strong>Figure 26.</strong> Reproduced unchanged from Figure 7 of <a href="https://arxiv.org/abs/2109.10662">Tadi and Kortchemski (2021), arXiv:2109.10662</a>, under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a>. Paper's caption: "P&amp;L of the second scenario separately for each coin". Three contracts, TRX, ADA and XRP, carry most of the basket's profit.</figcaption>
</figure>

[Figure 26](#figure-26) gives Scenario 2's profit by contract, read at the end of the sample (±0.01 XBT): TRX 0.41, ADA 0.37, XRP 0.29, ETH future 0.19, ETH perpetual 0.11, BCH 0.08, LTC 0.04, XBT perpetual −0.02, EOS −0.04. The sum is 1.43 (reported 1.44). TRX, ADA and XRP give 1.07 XBT, about 74% of the total.

<figure id="figure-27">
  <img src="/assets/img/pairs-trading/paper-fig4.png" width="657" height="467" loading="lazy" alt="Three panels from the paper, one per trading week 33 to 35 in August 2019, for the pair XRP/XBT and ADA/XBT. Each shows the spread value, the open and close thresholds for long and short trades as drifting lines, and dots for open-long, open-short and close signals.">
  <figcaption><strong>Figure 27.</strong> Reproduced unchanged from Figure 4 of <a href="https://arxiv.org/abs/2109.10662">Tadi and Kortchemski (2021), arXiv:2109.10662</a>, under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a>. Paper's caption: "Pairs trading strategy backtesting during some trading weeks". The spread (blue) with the entry bands (solid) and exit bands (dashed). The bands move with the rolling mean.</figcaption>
</figure>

[Figure 27](#figure-27) shows weeks 33–35 for XRP/XBT against ADA/XBT: the spread is of order $$10^{-6}$$ XBT per unit, and the $$\pm 2$$ and $$\pm 1$$ bands drift with the rolling mean.

**In short.** The method finds real mean reversion in crypto spreads. On hourly BTC, ETH and SOL prices of 2024, the same tests find none. And the paper's profit depends on maker rebates and on optimistic limit-order fills. A fair test needs taker costs, realistic fills and out-of-sample data. That is the next step: a walk-forward backtest.

## References {#references}

- M. Tadi and I. Kortchemski (2021). Evaluation of dynamic cointegration-based pairs trading strategy in the cryptocurrency market. *Studies in Economics and Finance*. doi:10.1108/SEF-12-2020-0497. [arXiv:2109.10662](https://arxiv.org/abs/2109.10662)
- D. A. Dickey and W. A. Fuller (1979). Distribution of the estimators for autoregressive time series with a unit root. *Journal of the American Statistical Association*, 74(366), 427–431.
- R. F. Engle and C. W. J. Granger (1987). Co-integration and error correction: representation, estimation, and testing. *Econometrica*, 55(2), 251–276.
- S. Johansen (1991). Estimation and hypothesis testing of cointegration vectors in Gaussian vector autoregressive models. *Econometrica*, 59(6), 1551–1580.
- J. G. MacKinnon (2010). Critical values for cointegration tests. Queen's Economics Department Working Paper No. 1227.
- G. Kapetanios, Y. Shin and A. Snell (2003). Testing for a unit root in the nonlinear STAR framework. *Journal of Econometrics*, 112(2), 359–379.
- G. E. Uhlenbeck and L. S. Ornstein (1930). On the theory of the Brownian motion. *Physical Review*, 36, 823–841.
- A. W. Lo (2002). The statistics of Sharpe ratios. *Financial Analysts Journal*, 58(4), 36–52.
- E. P. Chan (2013). *Algorithmic Trading: Winning Strategies and Their Rationale*. Wiley. Chapters 2 and 3.
- G. Vidyamurthy (2004). *Pairs Trading: Quantitative Methods and Analysis*. Wiley.
