---
layout: distill
title: "Pairs Trading with Cointegration: Study Notes on a Crypto Paper"
description: Taking a crypto paper apart, with some math and some Python.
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
  - name: "About the code"
  - name: "The general idea of spread trading"
  - name: "Does it really come back? Unit roots and cointegration"
  - name: "How fast does it come back? The half-life"
  - name: "When to bet? The trading strategy"
  - name: "Is there any money in it? The results"
  - name: "So, are we rich now?"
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
  d-article details summary {
    cursor: pointer;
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
    d-article details div.highlighter-rouge pre {
      padding-left: 6px;
      padding-right: 6px;
    }
  }
---

This is a walkthrough of the paper by [Tadi and Kortchemski (2021)](https://arxiv.org/abs/2109.10662) on pairs trading with cointegration in the cryptocurrency market.

The idea sounds almost too easy. Find two coins that move together. Wait until they drift apart. Bet that they come back. You don't even need to know where Bitcoin goes tomorrow.

## About the code {#about-the-code}

The code is not from the paper. I added it, with a lot of help from Claude :) It is folded away, so click on a title to open it. Each block computes the equations just above it, and numbers in the comments, such as (8), point to them. The code of a figure sits right below the figure, and everything after the line `# --- plot` only draws it. The blocks build on each other, so run them from top to bottom. Only the four figures from the paper have no code.

There are two kinds of data:

- **Simulated.** Here we make the world ourselves. We know the truth, so we can check whether a method finds it.
- **Real.** Hourly closing prices of BTC, ETH and SOL for 2024, from [Binance public data](https://data.binance.vision/). Here nobody knows the truth. Welcome to finance :)

{% details Setup: imports and prices %}

```python
import glob, warnings
from itertools import permutations
import numpy as np, pandas as pd
import matplotlib.pyplot as plt, matplotlib.dates as mdates
from scipy.linalg import eigh
from scipy.signal import lfilter
from statsmodels.tsa.stattools import adfuller, coint
from statsmodels.tsa.vector_ar.vecm import coint_johansen

warnings.simplefilter("ignore", FutureWarning)   # adfuller, harmless here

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

The monthly files, such as `BTCUSDT-1h-2024-01.csv`, go into the folder `data/csv`. Tested with Python 3.11, matplotlib 3.11 and statsmodels 0.15.

{% enddetails %}

{% details Setup: how the figures look %}

```python
BLUE, ORANGE, AQUA, YELLOW = "#257de0", "#f47230", "#00b894", "#f2a600"
INK, GREY, LIGHT = "#191919", "#666666", "#c2c2c2"
RING = dict(mec="white", mew=1.5, zorder=5)      # a white ring for markers

plt.rcParams.update({
    "figure.figsize": (7.4, 3.5), "font.size": 11,
    "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
    "axes.grid": True, "grid.color": "#e7e7e7", "grid.linewidth": 0.6,
    "axes.axisbelow": True, "axes.edgecolor": LIGHT,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlelocation": "left", "axes.titlesize": 11,
    "axes.titlecolor": INK, "axes.labelcolor": GREY,
    "xtick.color": GREY, "ytick.color": GREY, "legend.frameon": False,
    "legend.fontsize": 9.5, "legend.labelcolor": INK,
    "lines.dashed_pattern": (5, 3), "lines.dotted_pattern": (1.5, 2.5)})

def dress(ax, title="", x="", y="", note=""):
    """Title, axis names, and a small grey note above the title."""
    ax.set_title(title)
    ax.set_xlabel(x)
    ax.set_ylabel(y)
    ax.annotate(note, (0, 1), (0, 23), "axes fraction", "offset points",
                color=GREY, fontsize=9.5)
    if y is None:                                # a pile needs no y axis
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)

def write(ax, x, y, text, dx=5, dy=0, **style):
    """A small text next to the point (x, y)."""
    style = {"color": INK, "fontsize": 9.5, "va": "center"} | style
    ax.annotate(text, (x, y), (dx, dy), textcoords="offset points", **style)
```

{% enddetails %}

## The general idea of spread trading {#the-general-idea-of-spread-trading}

First things first: what is a spread? It is a fixed recipe of prices. For a pair of coins it looks like this:

$$
S_t = P^1_t - \beta P^2_t - \alpha \qquad (1)
$$

**Table 1.** The terms of the spread (1).
{: .table-caption #table-1}

| Term | Meaning |
|---|---|
| $$P^1_t,\ P^2_t$$ | Prices of coin 1 and coin 2 at time $$t$$ |
| $$\beta$$ | Hedge ratio: units of coin 2 held against one unit of coin 1 |
| $$\alpha$$ | Constant that centres the spread around 0 |

Read it as: take the price of coin 1, subtract $$\beta$$ times the price of coin 2, and shift the result so that it sits around 0. What is left, $$S_t$$, is the gap between the two coins.

We find $$\beta$$ and $$\alpha$$ by fitting a straight line (OLS, ordinary least squares) to three months of past prices, the **formation window**. Then we freeze them for the trading week.

A spread is only worth trading if it is **stationary**: it moves around a fixed level and keeps coming back to it. A coin price is not like that. It wanders off and never promises to return. But if two coins are tied together, their spread may be stationary, even though neither price is. The two prices are then called **cointegrated**, a long word for "tied together".

The game is simple. Find a pair, or a basket of coins, whose spread is stationary. Buy the spread when it is unusually low. Sell it when it is unusually high. Close the bet when it is back near its average.

Let's build such a pair ourselves. Coin 2 is a random walk. Coin 1 is 2 times coin 2, plus 5, plus a gap that keeps closing:

<figure id="figure-1">
  <img src="/assets/img/pairs-trading/trading-the-spread.png" width="1491" height="1248" alt="Simulated example in two panels. Top: the price of coin 1 and twice the price of coin 2 plus 5 wander upward together, and the small vertical gap between the two lines is the spread. Bottom: the spread moves around zero between dashed lines at plus and minus 4 (Z equals plus or minus 2) and dotted lines at plus and minus 2 (Z equals plus or minus 1). It is sold when it rises through plus 4, bought when it falls through minus 4, and each trade is closed when it crosses back through plus or minus 2.">
  <figcaption><strong>Figure 1.</strong> Simulated example (β = 2, α = 5). Top: each price wanders, but the two move together. Bottom: the gap between them. Z counts how many typical widths it is away from its average. Sell the spread when it rises through Z = +2, buy it when it falls through Z = −2, and close when it comes back through Z = ±1. </figcaption>
</figure>

{% details Code: build a pair that is tied together %}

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

trades, q = [], 0                                   # q: +1 buy, -1 sell
for t in range(n):                                  # the width is 2, so:
    if q == 0 and abs(S[t]) >= 4:                   # Z beyond 2: open
        q, start = -np.sign(S[t]), t
    elif q != 0 and q * S[t] >= -2:                 # Z back at 1: close
        trades.append((q, start, t))
        q = 0

# --- plot
fig, (top, low) = plt.subplots(2, 1, figsize=(7.2, 6.4), sharex=True,
                               gridspec_kw={"hspace": 0.14})
top.plot(P1, color=BLUE, label=r"$P^1_t$  (coin 1)")
top.plot(beta * P2 + alpha, color=ORANGE,
         label=r"$2P^2_t + 5$  (coin 2, hedged)")
t = trades[0][1]                                    # one gap, as an arrow
arrow = dict(arrowstyle="<->", color=INK, shrinkA=0, shrinkB=0)
top.annotate("", (t, P1[t]), (t, P1[t] - S[t]), arrowprops=arrow)
top.annotate(r"the gap is the spread $S_t$", (t - 1, P1[t] - S[t] / 2),
             (22, 117), arrowprops=dict(arrowstyle="-", color=GREY))
top.legend(loc="upper left")
dress(top, "(a) Each price wanders, but the two move together", y="price",
      note=r"Simulated: $\beta$ = 2, $\alpha$ = 5, width of the spread 2")

low.axhline(0, color=LIGHT, lw=1)
low.plot(S, color=INK, lw=1.3)
for z, text in [(2, "Z = +2  open short"), (1, "Z = +1  close"),
                (0, "average"), (-1, "Z = −1  close"),
                (-2, "Z = −2  open long")]:
    write(low, n - 1, 2 * z, text, dx=7, color=GREY, fontsize=9)
    if z != 0:
        dash = "--" if abs(z) == 2 else ":"
        low.axhline(2 * z, color=GREY, lw=0.9, ls=dash)
for side, marker, color, text in [(-1, "v", AQUA, "sell the spread"),
                                  (1, "^", YELLOW, "buy the spread")]:
    opens = [start for q, start, stop in trades if q == side]
    low.plot(opens, S[opens], marker, color=color, ms=9, label=text, **RING)
    for q, start, stop in trades:
        if q == side:
            low.axvspan(start, stop, color=color, alpha=0.18, lw=0)
closes = [stop for q, start, stop in trades]
low.plot(closes, S[closes], "o", color=INK, ms=7, label="close", **RING)
low.legend(loc="upper left", bbox_to_anchor=(0, -0.17), ncol=3)
low.set_xlim(0, n - 1)
low.set_ylim(-7.4, 7.4)
low.set_yticks(range(-6, 7, 2))
dress(low, "(b) The spread comes back: sell it high, buy it low, close near"
      " the average", "time (minutes)",
      r"spread $S_t = P^1_t - 2P^2_t - 5$")
plt.show()
```

{% enddetails %}

```text
crossings:  coin 1 7   spread 31
```

Coin 1 crosses its own average only 7 times. The spread does it 31 times. That is the whole difference: a price wanders, and a good spread keeps coming back.

But how do you buy a distance? You take two positions at once. One unit of the spread is 1 unit of coin 1 against $$\beta$$ units of coin 2, in opposite directions:

**Table 2.** The two positions in the spread, and when each one profits.
{: .table-caption #table-2}

| Position | Coin 1 | Coin 2 | Profits when |
|---|---|---|---|
| Long (buy) the spread, $$q = +1$$ | Buy 1 | Sell $$\beta$$ | $$S_t$$ rises |
| Short (sell) the spread, $$q = -1$$ | Sell 1 | Buy $$\beta$$ | $$S_t$$ falls |

If we open at time $$t_o$$ and close at time $$t_c$$, the profit and loss (PnL) is

$$
\text{PnL} = q\Big[\big(P^1_{t_c} - P^1_{t_o}\big) - \beta\big(P^2_{t_c} - P^2_{t_o}\big)\Big] = q\,\big(S_{t_c} - S_{t_o}\big) \qquad (2)
$$

**In code:** take the last trade in [Figure 1](#figure-1). It buys the spread at step 251 and closes at step 270.

{% details Code: one trade, leg by leg %}

```python
q, t_open, t_close = +1, 251, 270               # the last trade in Figure 1
coin1 = q * (P1[t_close] - P1[t_open])          # bought 1, sold it later
coin2 = -q * beta * (P2[t_close] - P2[t_open])  # sold 2, bought them back
change = q * (S[t_close] - S[t_open])           # the right side of (2)
print(f"coin 1 {coin1:+.2f}   coin 2 {coin2:+.2f}"
      f"   sum {coin1 + coin2:+.2f}   change of the spread {change:+.2f}")
```

{% enddetails %}

```text
coin 1 -5.40   coin 2 +8.10   sum +2.70   change of the spread +2.70
```

Coin 1 lost 5.40, and the trade still won 2.70. One of the two coins may go the wrong way, and we can still smile. Only the sum of the two legs counts, and that sum is the change of the spread.

## Does it really come back? Unit roots and cointegration {#does-it-really-come-back-unit-roots-and-cointegration}

Before we bet that a spread comes back, we want to know that it really does. Two coins can move together for months by pure luck, like two strangers walking down the same street. If their spread is really a random walk, there is no level to return to, and a losing trade can just keep losing.

This section is a set of tests with one question: does the spread come back, or is it a random walk? They all play the same trick. Assume the boring case first, a random walk (statisticians say **unit root**). Measure how strongly the spread is pulled back. Only if the pull is too strong to be luck do we throw the boring case away.

We start easy and go up one step at a time: one spread with a simple pull (Dickey-Fuller), a spread that we had to fit first (Engle-Granger), a pull that is weak near the level (KSS), and a whole basket of coins (Johansen).

### A walk with a pull: AR(1) and Dickey-Fuller

**The idea:** build the simplest series that can either wander or come back. At each step it keeps a part $$\phi_1$$ of its last value and gets a random kick $$\varepsilon_t$$. That is all of (3). It is called an AR(1) model, "autoregressive of order 1", because it looks at its own value one step back.

The kicks are **i.i.d.** (independent and identically distributed): each one is a fresh roll of the dice, with mean 0 and always the same size $$\sigma_\varepsilon$$. For physicists, this $$\varepsilon_t$$ is easy to misread. When we fit a line, we write down the function and its parameters, so $$\varepsilon_t$$ looks like one more number to fit. It is not. It is the noise that is always there.

Now everything depends on $$\phi_1$$. With $$\lvert\phi_1\rvert < 1$$, old kicks fade and the series stays near its level. Its mean and variance do not change with time, and that is what *stationary* means. With $$\phi_1 = 1$$, nothing is ever forgotten. The kicks pile up, the variance grows like $$t\,\sigma_\varepsilon^2$$, and we have a random walk (a unit root).

$$
\begin{gathered}
S_t = \phi_1 S_{t-1} + \varepsilon_t \qquad (3) \\
\varepsilon_t\ \text{i.i.d.},\quad \mathbb{E}[\varepsilon_t] = 0, \\
\operatorname{Var}(\varepsilon_t) = \sigma_\varepsilon^2
\end{gathered}
$$

Put the equation into itself again and again, and all the old kicks show up:

$$
\begin{gathered}
S_t = \phi_1^{\,t} S_0 + \sum_{k=0}^{t-1}\phi_1^{\,k}\,\varepsilon_{t-k} \\
\Rightarrow\ \operatorname{Var}(S_t \mid S_0) = \sigma_\varepsilon^2\sum_{k=0}^{t-1}\phi_1^{\,2k} \\
= \begin{cases} \sigma_\varepsilon^2\,\dfrac{1-\phi_1^{2t}}{1-\phi_1^{2}} \;\to\; \dfrac{\sigma_\varepsilon^2}{1-\phi_1^{2}}, & \lvert\phi_1\rvert < 1\ \text{(stationary)} \\[2ex] t\,\sigma_\varepsilon^2, & \phi_1 = 1\ \text{(random walk)} \end{cases} \qquad (4)
\end{gathered}
$$

Let's watch four series that get exactly the same kicks. Only $$\phi_1$$ is different:

<figure id="figure-2">
  <img src="/assets/img/pairs-trading/same-kicks.png" width="1423" height="781" loading="lazy" alt="Two panels. Left: four simulated series that share the same 400 kicks. With phi equal to 0.5 and 0.9 they stay near 0, with 0.99 the series drifts up to 19, and with phi equal to 1 it drifts up to 33. Right: the variance over 5,000 series on a log scale. It settles near 1.3, 5.3 and 50 for phi equal to 0.5, 0.9 and 0.99, and keeps growing to 400 for phi equal to 1. A dotted line, formula 4, lies on top of each curve.">
  <figcaption><strong>Figure 2.</strong> Simulated. (a) The same 400 kicks with four values of φ₁. With 0.5 and 0.9 the series stays near 0. With φ₁ = 1 nothing holds it back. (b) The variance over 5,000 such series, on a log scale. For φ₁ &lt; 1 old kicks fade, so it settles. For the random walk it grows forever.</figcaption>
</figure>

{% details Code: four series with the same kicks %}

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

# --- plot
fig, (left, right) = plt.subplots(1, 2, figsize=(7.4, 3.7),
                                  gridspec_kw={"wspace": 0.27})
t = np.arange(1, 401)
for phi, color in [(0.5, YELLOW), (0.9, AQUA), (0.99, BLUE), (1, ORANGE)]:
    variance = ar1(phi, many_sets).var(axis=0)[1:]
    formula = t if phi == 1 else (1 - phi**(2 * t)) / (1 - phi**2)     # (4)
    left.plot(ar1(phi, one_set), color=color, lw=1.4,
              label=rf"$\phi_1$ = {phi}")
    right.plot(t, variance, color=color, lw=2)
    right.plot(t, formula, color=INK, lw=1.1, ls=":",
               label="formula (4)" if phi == 1 else None)
    write(right, 400, variance[-1], rf"$\phi_1$ = {phi}")

left.legend(loc="upper left", ncol=2, columnspacing=1.2)
left.set_xlim(0, 400)
left.set_ylim(-12, 55)
right.legend(loc="upper left")
right.set_xlim(0, 400)
right.set_yscale("log")
right.set_ylim(0.8, 1500)
right.set_yticks([1, 10, 100], ["1", "10", "100"])
right.minorticks_off()
dress(left, r"(a) Same kicks, different $\phi_1$", "step", r"$S_t$",
      "Simulated: kicks with standard deviation 1")
dress(right, "(b) Variance over 5,000 series", "step")
plt.show()
```

{% enddetails %}

Now a small trick that the whole section lives on. Subtract $$S_{t-1}$$ from both sides:

$$
\begin{gathered}
\Delta S_t = S_t - S_{t-1} = \gamma_1 S_{t-1} + \varepsilon_t, \\
\gamma_1 = \phi_1 - 1 \qquad (5)
\end{gathered}
$$

"Random walk or not?" is now a question about one single number, $$\gamma_1$$. $$H_0$$ is the boring case, and $$H_1$$ is the one we hope for:

$$
H_0:\ \gamma_1 = 0\ \ (\phi_1 = 1,\ \text{unit root})\qquad\text{vs}\qquad H_1:\ \gamma_1 < 0 \qquad (6)
$$

On average, the next move is $$\mathbb{E}[\Delta S_t \mid S_{t-1}] = \gamma_1 S_{t-1}$$. A negative $$\gamma_1$$ is what we are looking for: a pull back toward 0, and the farther away, the stronger the pull.

### Measuring the pull $$\gamma_1$$, and how sure we are

**The idea:** measure the pull by fitting a straight line, then ask how much we can trust it. The answer is one number, the t-value $$\tau$$: the measured pull divided by its typical error.

The paper only shows regression (5) and then reports p-values from software. Let's look inside the box. The steps below are not in the paper. They are what `adfuller` in statsmodels computes.

Call $$x_t = S_{t-1}$$ and $$y_t = \Delta S_t$$, for $$t = 1,\dots,n$$. Each step then gives one point $$(x_t, y_t)$$: where the spread was, and what it did next. The pull $$\gamma_1$$ is simply the slope of the line through these points.

The least-squares fit of $$y_t = \gamma_1 x_t + \varepsilon_t$$ gives our estimate of the slope, $$\hat\gamma_1$$ (a hat always means "estimated from data"):

$$
\hat\gamma_1 = \frac{\sum_t x_t y_t}{\sum_t x_t^2} \qquad (7)
$$

The line never hits all the points. What it misses are the residuals $$e_t$$. Each one is the real kick plus a bit of fitting error, $$e_t = \varepsilon_t - (\hat\gamma_1 - \gamma_1)\,x_t$$, so it is a good stand-in for the kick. From them we get the t-value (with $$n - 1$$, because one parameter, $$\hat\gamma_1$$, was fitted):

$$
\begin{gathered}
e_t = y_t - \hat\gamma_1 x_t,\quad \hat\sigma_\varepsilon^2 = \frac{\sum_t e_t^2}{n-1}, \\
SE(\hat\gamma_1) = \frac{\hat\sigma_\varepsilon}{\sqrt{\sum_t x_t^2}}, \\
\tau = \frac{\hat\gamma_1 - 0}{SE(\hat\gamma_1)} \qquad (8)
\end{gathered}
$$

In plain words: $$\tau$$ counts how many error bars the measured pull lies below 0. Physicists would say how many sigma. $$\gamma_1 = 0$$ means no pull (a random walk), and $$\gamma_1 < 0$$ means a pull. So $$\tau$$ tells us how strong the measured pull is compared with its error.

If you know the t-statistic of a mean, this is the same animal. There, $$\operatorname{Var}(\bar x) = \sigma^2/n \Rightarrow t = \bar x/(s/\sqrt n)$$. Here, $$\sum_t x_t^2$$ plays the role of $$n$$.

Let's try (7) and (8) on two series, one with a pull and one without:

<figure id="figure-3">
  <img src="/assets/img/pairs-trading/pull-is-the-slope.png" width="1280" height="812" loading="lazy" alt="Two scatter plots of the next move of a series against where the series was, each with a fitted line through the origin. Left, a stationary series with phi equal to 0.8: the cloud tilts down, with fitted slope minus 0.193 and t-value minus 6.5. Right, a random walk: the cloud is flat, with slope minus 0.001 and t-value minus 0.3, and it spreads over a much wider range of positions.">
  <figcaption><strong>Figure 3.</strong> Simulated example. Each point is one step: where the series was (horizontal) and how it moved next (vertical). (a) Stationary: high values tend to fall and low values to rise, so the cloud tilts down. The slope is 6.5 standard errors below 0. (b) Random walk: the next move does not depend on where the walk was, so the cloud is flat. The random walk also wanders much further from 0 (note the wider horizontal axis).</figcaption>
</figure>

{% details Code: the slope and the t-value by hand %}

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

pull = ar1(0.8, np.random.default_rng(6).normal(0, 1, 400))
walk = ar1(1, np.random.default_rng(1006).normal(0, 1, 400))
for S in (pull, walk):
    software = adfuller(S, regression="n", maxlag=0, autolag=None)[0]
    assert np.isclose(df_tau(S)[1], software)   # stops if the two differ

# --- plot
fig, (left, right) = plt.subplots(1, 2, figsize=(7.4, 3.9), sharey=True,
                                  gridspec_kw={"wspace": 0.08})
for ax, S in [(left, pull), (right, walk)]:
    slope, tau = df_tau(S)
    x, y = S[:-1], np.diff(S)                            # a point per step
    ends = np.array([x.min(), x.max()])
    ax.axhline(0, color=LIGHT, lw=0.9)
    ax.axvline(0, color=LIGHT, lw=0.9)
    ax.scatter(x, y, s=12, color=BLUE, alpha=0.45, lw=0)
    ax.plot(ends, slope * ends, color=INK, lw=1.8)
    ax.text(0.97, 0.95, rf"slope $\hat\gamma_1 = {slope:.3f}$" "\n"
            rf"$\tau = {tau:.1f}$", ha="right", va="top",
            transform=ax.transAxes)
dress(left, r"(a) Stationary ($\phi_1$ = 0.8): tilts down",
      r"where the spread was, $S_{t-1}$", r"next move, $\Delta S_t$",
      "Simulated: 400 steps, kicks with standard deviation 1")
dress(right, r"(b) Random walk ($\phi_1$ = 1): flat",
      r"where the spread was, $S_{t-1}$")
plt.show()
```

{% enddetails %}

The code also asks `adfuller` for its $$\tau$$, and the two agree. No magic in the box.

Now a twist: $$\tau$$ itself is random. Keep the same $$x_t$$, roll new kicks $$\varepsilon_t$$, and you get a new $$y_t$$, and so a new $$\tau$$. Do this many times with no real pull ($$\gamma_1 = 0$$), and the $$\tau$$ values form a pile. In the usual t-test, where $$x_t$$ is fixed, the pile is the friendly normal bell curve. (A weighted sum of independent normal kicks is normal. With few points it is a Student-t.) Our pile is less friendly, as the next part shows.

### How much pull is just luck? The null distribution

**The idea:** even a pure random walk shows some pull, just by luck. We simulate a crowd of random walks, see how large $$\tau$$ gets by chance, and only believe a pull that beats the crowd. The line it has to beat is called the **critical value**.

Why can't we use the normal table here? Look at $$x$$ and $$y$$ when there is no pull. With $$\gamma_1 = 0$$ in (5), the next move is just a fresh kick. And $$x_t$$, where the walk was, is the sum of all the kicks before it (starting at 0):

$$
\begin{gathered}
y_t = \Delta S_t = \varepsilon_t, \\
x_t = S_{t-1} = \varepsilon_1 + \varepsilon_2 + \dots + \varepsilon_{t-1} \\
= y_1 + y_2 + \dots + y_{t-1} \qquad (9)
\end{gathered}
$$

So $$x$$ is made of the old $$y$$'s. In the usual t-test, $$x$$ knows nothing about $$y$$. This one difference **shifts the pile of $$\tau$$ to the left**: most walks come back a little by pure luck, and that looks exactly like a pull. The normal table does not work any more. We make our own, by simulating the boring case $$M$$ times (a Monte Carlo):

$$
\begin{gathered}
\text{for } m = 1,\dots,M:\qquad \varepsilon^{(m)}_t \sim \mathcal N(0,1), \\
S^{(m)}_t = \sum_{k\le t}\varepsilon^{(m)}_k,\quad \tau^{(m)} = \tau\big(S^{(m)}\big) \qquad (10)
\end{gathered}
$$

Let's compare two crowds of 10,000 series, with no pull in either. Both have the same $$y$$, fresh kicks, and in both $$x$$ is a random walk. The only difference is whose kicks $$x$$ adds up: its own $$y$$'s (the boring case) or other kicks (the usual t-test).

<figure id="figure-4">
  <img src="/assets/img/pairs-trading/null-distribution.png" width="1195" height="907" loading="lazy" alt="Two overlapping histograms of the t-value tau, from 10,000 simulated series each, with no pull in either. The usual t-test gives a symmetric bell curve centred at 0. The boring case, random walks, peaks near minus 0.7 and leans to the left. A solid line at minus 1.95 cuts off 5 percent of the random walks. A dashed line at minus 1.645 cuts off 5 percent of the usual t-values, but about 10 percent of the random walks.">
  <figcaption><strong>Figure 4.</strong> Simulated, with no pull in either pile. The usual t-test (orange) gives the normal bell curve around 0. The boring case (blue) leans left: even with no pull, the measured slope tends to come out slightly negative. The solid line at −1.95 lets 5% of the random walks through by luck. The dashed line at −1.645, from the normal table, would let through about 10%.</figcaption>
</figure>

{% details Code: the two piles of Figure 4 %}

```python
M, n = 10_000, 500
rng = np.random.default_rng(2)

walks = np.cumsum(rng.normal(0, 1, (M, n)), axis=1)   # the S of (10)
others = np.cumsum(rng.normal(0, 1, (M, n)), axis=1)  # from other kicks

y = np.diff(walks)                         # (9): the next move, a kick
# the same y in both cases, but x adds up different kicks:
slope, pile = slope_tau(walks[:, :-1], y)  # its own y's (boring case)
usual = slope_tau(others[:, :-1], y)[1]    # other kicks (usual t-test)

# --- plot
bins = np.arange(-4.5, 4.01, 0.125)
fig, ax = plt.subplots(figsize=(7.4, 3.8))
ax.hist(pile, bins, density=True, color=BLUE, alpha=0.4,
        label="boring case: x adds up its own y's")
ax.hist(usual, bins, density=True, color=ORANGE, lw=1.7, histtype="step",
        label="usual t-test: x adds up other kicks")
ax.axvline(-1.95, color=BLUE, lw=1.7,
           label="cuts off 5% of the boring case, −1.95")
ax.axvline(-1.645, color=ORANGE, lw=1.7, ls="--",
           label="cuts off 5% of the usual t-test, −1.645")
ax.legend(loc="upper left", bbox_to_anchor=(0, -0.17), ncol=2)
ax.set_xlim(-4.5, 4)
dress(ax, "No pull in either, but the boring case leans left", r"$\tau$",
      y=None, note="Simulated: 10,000 series of 500 steps in each pile")
plt.show()
```

{% enddetails %}

Do we need a new simulation for every coin? Luckily not. A real spread whose kicks have size $$\sigma_\varepsilon$$ is just $$\sigma_\varepsilon$$ times a walk with kicks of size 1. And $$\tau$$ does not care about scale: the same spread in dollars or in cents gives the same $$\tau$$. Somebody runs the simulation once, writes down one table, and it works for every spread on the planet.

From the pile we read off the line $$\tau_\alpha$$ and the p-value:

$$
\tau_\alpha:\ \frac1M\sum_m \mathbf{1}\{\tau^{(m)} < \tau_\alpha\} = \alpha \qquad (11)
$$

$$
\begin{gathered}
p(\tau_{\text{obs}}) = \frac1M\sum_m \mathbf{1}\{\tau^{(m)} \le \tau_{\text{obs}}\}, \\
\tau_{\text{obs}} < \tau_\alpha \iff p < \alpha \qquad (12)
\end{gathered}
$$

$$\mathbf{1}\{\cdot\}$$ is 1 when the condition is true and 0 otherwise, so each sum just counts walks. $$\alpha$$ is the **significance level**: the share of random walks that we let pass by luck. (Same letter as the constant $$\alpha$$ of the spread (1), different job.) It is tempting to think that $$\alpha$$ goes into the simulation. It does not. The simulation comes first, and $$\alpha$$ only chooses where we draw the line.

**In code:** equations (11) and (12), read off the blue pile in [Figure 4](#figure-4).

{% details Code: read the lines and the p-value off the pile %}

```python
lines = np.quantile(pile, [0.10, 0.05, 0.01]).round(2)           # (11)
print("lines at 10%, 5% and 1%:", *lines)
print(f"p-value of tau = -2.43:  {np.mean(pile <= -2.43):.1%}")  # (12)
print(f"below the normal line:   {np.mean(pile < -1.645):.0%}")
print(f"slopes below zero:       {np.mean(slope < 0):.0%}")
change = abs(df_tau(100 * walks)[1] - pile).max()
print(f"with kicks 100 times larger, tau changes by {change:.0e}")
```

{% enddetails %}

```text
lines at 10%, 5% and 1%: -1.63 -1.95 -2.58
p-value of tau = -2.43:  1.5%
below the normal line:   10%
slopes below zero:       69%
with kicks 100 times larger, tau changes by 2e-15
```

The famous p-value is just a share of the pile. And the size of the kicks really does not matter: with kicks 100 times larger, $$\tau$$ is the same up to rounding.

**Table 3.** Critical values of the DF test: our simulation, the published table and the bell curve.
{: .table-caption #table-3}

| $$\alpha$$ | Confidence $$1-\alpha$$ | Our simulation ($$n = 500$$, $$M = 10^4$$) | Published DF table | Bell curve $$\mathcal N(0,1)$$ (usual t-test) |
|---|---|---|---|---|
| 10% | 90% | −1.63 | −1.62 | −1.28 |
| 5% | 95% | −1.95 | −1.95 | −1.645 |
| 1% | 99% | −2.58 | −2.58 | −2.33 |

Each column says where to cut: the value with a share $$\alpha$$ of the pile below it (its quantile).

So far we only worried about false passes, random walks that get through by luck (with probability $$\alpha$$). What about the opposite mistake, a real pull that we miss? The chance to catch a real one is called the **power** of the test. Let's measure it ($$n = 500$$):

<figure id="figure-5">
  <img src="/assets/img/pairs-trading/sliding-piles.png" width="1187" height="1011" loading="lazy" alt="Four stacked histograms of tau with one fixed vertical line at minus 2.58. For a random walk, 1 percent of the pile is left of the line. For phi equal to 0.99, 0.97 and 0.95 the pile slides to the left, and 8, 67 and 99 percent are left of the line.">
  <figcaption><strong>Figure 5.</strong> Simulated. Each row is a pile of 10,000 values of τ for one φ₁, with the 1% line. The line never moves. In the first row the truth is a random walk, so the orange 1% are false passes. In the second row the spread does come back, by 1% per step, but DF misses 92% of these cases. In the last row it catches 99%.</figcaption>
</figure>

{% details Code: the piles of Figure 5 %}

```python
rng = np.random.default_rng(1)
piles = {}
for phi in (1, 0.99, 0.97, 0.95):                     # the rows of Figure 5
    S = ar1(phi, rng.normal(0, 1, (M, 500)))
    piles[phi] = df_tau(S)[1]                         # 10,000 values of tau

# --- plot
line = -2.58                                          # the DF line at 1%
bins = line + 0.12 * np.arange(-32, 47)
fig, axs = plt.subplots(4, 1, figsize=(7.4, 5.2), sharex=True,
                        gridspec_kw={"hspace": 0.16})
for ax, (phi, tau) in zip(axs, piles.items()):
    ax.hist(tau, bins, color="#d4d4d4")
    ax.hist(tau[tau < line], bins, color=ORANGE)
    ax.axvline(line, color=GREY, lw=1.4, ls="--")
    truth = "random walk" if phi == 1 else "comes back"
    ax.text(1, 0.78, rf"$\phi_1$ = {phi}, {truth}", ha="right",
            transform=ax.transAxes)
    ax.text(1, 0.54, f"{np.mean(tau < line):.0%} left of the line",
            ha="right", color=GREY, fontsize=10, transform=ax.transAxes)
    dress(ax, y=None)
write(axs[0], line, 540, "1% line, −2.58", dx=-4, ha="right", color=GREY)
dress(axs[0], "The line stays. The pile slides left as the pull gets"
      " stronger", y=None,
      note="Simulated: 10,000 series of 500 steps in each row")
dress(axs[3], x=r"$\tau$", y=None)
axs[3].set_xlim(-6.4, 3)
plt.show()
```

{% enddetails %}

Two traps. First, $$p$$ is not the chance that the spread is a random walk, $$P(H_0 \mid \text{data})$$. Second, failing the test does not prove that there is no pull. A slow pull ($$\phi_1$$ close to 1) is hard to see, and on minute data every pull is slow.

### The DF test in four steps

If you remember only one part of this section, take this one:

1. **Simulate the boring case.** Make thousands of random walks ($$\gamma_1 = 0$$), send each one through the same regression, and write down its $$\tau$$. This is the pile you get when there is no pull. It is done once for everyone, because neither the kick size nor the coin matters.
2. **Draw the line.** The significance level $$\alpha$$ (confidence $$1-\alpha$$) cuts the pile where only a share $$\alpha$$ of the random walks falls below. That cut is the critical value $$\tau_\alpha$$, for example −1.95 at 95%.
3. **Compute $$\tau$$ for the real spread.** Same regression, real data. We compare t-values, not the spreads themselves.
4. **Decide.** If $$\tau < \tau_\alpha$$ (the same as $$p < \alpha$$), the pull is too strong to be luck. We throw out the random walk and call the spread stationary. If not, hands off. Two things can still go wrong: a true random walk passes with probability $$\alpha$$, and a slow pull is often missed.

The good news: every test below follows the same four steps. Only two things change, the regression and what step 1 simulates. For Engle-Granger, step 1 simulates two random walks and fits $$\beta$$ first, which gives a stricter line.

### Augmented Dickey-Fuller: the same test for messy data

**The idea:** real prices have little habits. A jump up is often followed by a small fall, and the test could mistake that for a real pull. We add the last few moves to the regression. They soak up the habits, and the test sees only the real pull. Start from a series that remembers its last $$p$$ values:

$$
S_t = \phi_1 S_{t-1} + \phi_2 S_{t-2} + \cdots + \phi_p S_{t-p} + \varepsilon_t \qquad (13)
$$

Take $$p = 2$$ first, to see the trick. Add and subtract $$\phi_2 S_{t-1}$$:

$$
S_t = (\phi_1 + \phi_2)\,S_{t-1} - \phi_2\,\Delta S_{t-1} + \varepsilon_t \qquad (14)
$$

For any $$p$$ it goes the same way:

$$
\begin{gathered}
S_t = \Big(\sum_{i=1}^{p}\phi_i\Big)S_{t-1} + \sum_{j=1}^{p-1}\gamma_j\,\Delta S_{t-j} + \varepsilon_t, \\
\gamma_j = -\sum_{i=j+1}^{p}\phi_i \qquad (15)
\end{gathered}
$$

Here the $$\gamma_j$$ carry the short-term habits. They are not the pull $$\gamma_1$$ of (5). The paper uses the same letter for both, so watch out.

And now our favourite trick again. Subtract $$S_{t-1}$$:

$$
\Delta S_t = \Big(\sum_{i=1}^{p}\phi_i - 1\Big)S_{t-1} + \sum_{j=1}^{p-1}\gamma_j\,\Delta S_{t-j} + \varepsilon_t \qquad (16)
$$

Look what happened: the whole pull now sits in one number, $$\sum_i\phi_i - 1$$, in front of $$S_{t-1}$$. The extra $$\Delta S_{t-j}$$ terms only carry the habits. With $$p = 1$$ we are back at the simple regression (5).

By the way, this is where the strange name **unit root** comes from. Switch off the kicks and try $$S_t = m^t$$ in (13). That gives the characteristic equation $$m^p - \phi_1 m^{p-1} - \cdots - \phi_p = 0$$. A root with $$\lvert m\rvert < 1$$ is a gap that fades. The unit root $$m = 1$$ is a gap that never fades. Put it in, and you get $$\sum_i\phi_i = 1$$, our old "no pull", $$\gamma_1 = 0$$ in (5):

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

The two forms are the same model, and the whole pull is one number, −0.05. The largest root, 0.963, says that in the long run a gap keeps 96.3% of itself at each step. Change $$\phi_2$$ to 0.40, and the pull is 0 and this root is exactly 1.

{% enddetails %}

The rest is the same four steps with the same lines. $$\tau$$ is the t-statistic of the number in front of $$S_{t-1}$$, and the extra terms do not change the table. In practice the software chooses $$p$$ (`adfuller` in statsmodels uses AIC by default, a score that punishes extra terms). What does move the lines is a constant in the regression: $$\tau_{10\%}, \tau_{5\%}, \tau_{1\%} \approx -2.57, -2.86, -3.43$$.

**Can a bouncing price fool the test?** Real trades jump between the buy price and the sell price. Say the true price stands still at 100, and the trades happen at 99 or 101, by chance. After a 101, the next trade can only be the same or lower. After a 99, it can only be the same or higher. To plain DF this looks like a strong pull back to 100. But the true price never moved.

Now let's do the same with a random walk. There is still no pull anywhere, only a bounce on top:

<figure id="figure-6">
  <img src="/assets/img/pairs-trading/bounce.png" width="1241" height="750" loading="lazy" alt="Two panels. Left: a true price, which is a random walk, and a traded price that jumps above and below it at every step. Right: the share of 1,500 such walks that pass the test at the 5 percent level, against the number of past moves in the regression. Plain DF passes 32 percent. With 1, 2 and 3 past moves the share falls to 11, 7 and 5 percent, and it stays near the promised 5 percent after that.">
  <figcaption><strong>Figure 6.</strong> Simulated. (a) The true price is a random walk. The traded price bounces around it. (b) At the 5% level, 5% of random walks should pass. Plain DF passes 32%. With 3 past moves in the regression, the mistake is gone.</figcaption>
</figure>

{% details Code: a bouncing price, and ADF %}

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

# --- plot
fig, (left, right) = plt.subplots(1, 2, gridspec_kw={"wspace": 0.24})
left.plot(true_walk[0, :60], color=GREY, lw=1.8, label="true price")
left.plot(traded[0, :60], "o-", color=ORANGE, lw=0.8, ms=3.6,
          label="traded price")
left.legend(loc="upper left", ncol=2, columnspacing=1.2)
left.set_ylim(-7.1, 6.6)

right.axhline(0.05, color=GREY, lw=1.4, ls="--")
right.plot(lags, passes, "o-", color=BLUE, lw=2, ms=7, **RING)
write(right, 0, passes[0], f"plain DF: {passes[0]:.0%}", dx=8)
write(right, 10.3, 0.05, "5%, what the test promises", dx=0, dy=9,
      ha="right", color=GREY)
right.set_xticks(range(0, 11, 2))
right.set_xlim(-0.5, 10.5)
right.set_ylim(0, 0.37)
right.set_yticks([0, 0.1, 0.2, 0.3], ["0%", "10%", "20%", "30%"])
dress(left, "(a) The traded price bounces", "step",
      note="Simulated: random walks, so there is no pull")
dress(right, "(b) Walks that pass by mistake",
      "past moves in the regression")
plt.show()
```

{% enddetails %}

```text
correlation of one move with the next: -0.33
```

Each bounce is undone by the next trade. That is the −0.33: after a move up, the next move tends to go down.

In panel (b) we test the same 1,500 walks again and again, each time with more past moves in the regression (16). None of them has a pull, so every pass is a mistake. Plain DF, with 0 past moves, takes the bounce for a pull. Once the regression sees the last few moves, it can tell the two apart.

**On real prices:** a coin does not live around 0. It has a level, for example 100. What does the level do to the test? Let's take a tiny walk, 0, 1, 3, 2, and the same walk 100 higher. The moves $$y_t$$ are the same, so the pull should be the same too. But (7) uses the raw $$x_t$$, and the level is still in it:

**Table 4.** The test without a constant: the same walk at two levels.
{: .table-caption #table-4}

| | Level 0 | Level 100 |
|---|---|---|
| $$x_t$$ | 0, 1, 3 | 100, 101, 103 |
| $$y_t$$ | 1, 2, −1 | 1, 2, −1 |
| Slope (7) | −1 / 10 = −0.100 | 199 / 30,810 = +0.00646 |
| $$\tau$$ (8) | −0.100 / 0.543 = −0.18 | +0.00646 / 0.00875 = +0.74 |

Only the level has changed, and still we get another slope and another $$\tau$$. To avoid that, we give the level its own place in the regression, a constant $$a$$:

$$
\begin{gathered}
\Delta S_t = a + \gamma_1 S_{t-1} + \varepsilon_t, \\
\hat\gamma_1 = \frac{\sum_t (x_t - \bar x)\,y_t}{\sum_t (x_t - \bar x)^2} \qquad (18)
\end{gathered}
$$

Now the slope only sees how far $$x_t$$ is from its own average $$\bar x$$. When the price is 100 higher, the average is 100 higher too, and the 100 cancels. (In (8), $$n - 1$$ becomes $$n - 2$$, because we now fit two numbers.)

**Table 5.** The same walk, without and with the constant $$a$$.
{: .table-caption #table-5}

| | Without $$a$$ | With $$a$$ |
|---|---|---|
| Level 0 | slope −0.10, $$\tau$$ = −0.18 | slope −0.79, $$\tau$$ = −1.27 |
| Level 100 | slope +0.006, $$\tau$$ = +0.74 | slope −0.79, $$\tau$$ = −1.27 |

We can read this table in two directions:

- **Down a column,** only the level changes. With $$a$$, the slope and $$\tau$$ stay the same. So one line works for every coin.
- **Across a row,** the level stays and we add $$a$$. Now the slope and $$\tau$$ do change. The same happens to all the random walks behind [Figure 4](#figure-4), and most of them get a lower $$\tau$$. The whole pile moves to the left, and its 5% line moves with it, from −1.95 to −2.86.

### Engle-Granger: fit, then test

**The idea:** the DF test needs a spread, and for a pair of coins we don't have one yet. It depends on the hedge ratio $$\beta$$ (and on $$\alpha$$). With the wrong $$\beta$$, even two coins that are truly tied together give a wandering spread. Engle-Granger takes two steps:

1. Choose $$\beta$$ and $$\alpha$$ by regression. That gives the tidiest spread in the formation window, and also the hedge ratio that we will trade.
2. Run the DF or ADF test on that spread.

The paper does this every week for every pair of coins, and keeps the pairs that pass at 1%.

But there is a catch. The fit makes the spread look tidy even when the two coins have nothing to do with each other. So the test needs a stricter line, −3.34 instead of −1.95 at 95%. (If $$\beta$$ is fixed in advance, such as $$\beta = 1$$, the plain DF lines are fine.)

**Step 1: fit.** Ordinary least squares on (1):

$$
\begin{gathered}
(\hat\alpha,\hat\beta) = \arg\min_{\alpha,\beta}\sum_t\big(P^1_t - \beta P^2_t - \alpha\big)^2 \\
\Rightarrow\ \hat\beta = \frac{\sum_t (P^2_t - \bar P^2)(P^1_t - \bar P^1)}{\sum_t (P^2_t - \bar P^2)^2}, \\
\hat\alpha = \bar P^1 - \hat\beta\,\bar P^2 \qquad (19)
\end{gathered}
$$

The spread is simply what the fit leaves over, the residual. It is not one more number to fit:

$$
\begin{gathered}
\hat S_t = P^1_t - \hat\beta P^2_t - \hat\alpha,\quad \sum_t \hat S_t = 0, \\
\sum_t P^2_t\,\hat S_t = 0\quad\text{(normal equations)} \qquad (20)
\end{gathered}
$$

The 2 in $$P^2_t$$ is the number of the coin, not a square. Coin 2 is the $$x$$ of this fit and $$\hat S_t$$ is the residual, so the second sum is the usual $$\sum x \cdot \text{residual} = 0$$.

The two sums that are zero are called the normal equations, and every least-squares fit obeys them. In the sample, they make the spread average to exactly zero and stay uncorrelated with $$P^2$$.

Let's be nasty and fit two random walks that have no link at all:

<figure id="figure-7">
  <img src="/assets/img/pairs-trading/fit-looks-tidy.png" width="1258" height="719" loading="lazy" alt="Two lines over 500 steps. One unrelated random walk, shown minus its average, drifts from 40 down to minus 20 and crosses zero once. The spread built from it and a second unrelated walk, with a fitted hedge ratio, moves around zero and crosses it 31 times.">
  <figcaption><strong>Figure 7.</strong> Simulated: two unrelated random walks. One of them alone (grey) crosses its average once. The spread built with the fitted hedge ratio (blue) crosses zero 31 times and gets τ = −2.69, enough to pass the DF 1% line (−2.58).</figcaption>
</figure>

{% details Code: fit two unrelated walks %}

```python
def fit_pair(y, x):
    """Fit y = beta * x + alpha (19). Return alpha, beta, spread (20)."""
    y, x = np.asarray(y, float), np.asarray(x, float)
    ym, xm = y.mean(-1, keepdims=True), x.mean(-1, keepdims=True)
    beta = ((x - xm) * (y - ym)).sum(-1) / ((x - xm)**2).sum(-1)
    alpha = ym[..., 0] - beta * xm[..., 0]
    return alpha, beta, y - beta[..., None] * x - alpha[..., None]

rng = np.random.default_rng(10)
walk1 = np.cumsum(rng.normal(0, 1, 500))
walk2 = np.cumsum(rng.normal(0, 1, 500))       # no link with walk 1
S = fit_pair(walk1, walk2)[2]
tau = df_tau(S)[1]

# --- plot
fig, ax = plt.subplots(figsize=(7.4, 3.3))
ax.axhline(0, color=LIGHT, lw=1)
ax.plot(walk1 - walk1.mean(), color=GREY, lw=1.4,
        label=f"walk 1 minus its average: {crossings(walk1)} crossing")
ax.plot(S, color=BLUE,
        label=f"fitted spread: {crossings(S)} crossings,"
              rf" $\tau = {tau:.2f}$")
ax.legend(loc="upper right")
ax.set_xlim(0, 499)
dress(ax, "After the fit, the spread looks tidy", "step",
      note="Simulated: two unrelated random walks of 500 steps")
plt.show()
```

{% enddetails %}

The fit made a tidy spread out of nothing. That should worry us.

**Step 2: test.** Run the DF/ADF test, (5)–(17), on that single series $$\hat S_t$$, without the constant $$a$$. The fit has already taken the level out with $$\hat\alpha$$:

- regress $$\Delta\hat S_t$$ on $$\hat S_{t-1}$$ (plus a few past changes, for the ADF)
- compute $$\tau$$, the measured pull divided by its error
- compare it with the line (the stricter Engle-Granger line, below)

**DF or ADF?** For real prices, ADF. When a price bounces, the spread bounces too, and plain DF takes that for a pull. The paper uses ADF here, and so does `coint` by default. Our examples use plain DF, because it is simpler and the simulated walks have no bounce. For the real pairs below, the past moves do not change any verdict.

**Why does the line have to move?** Because we cheated a little. We chose $$\hat\alpha$$ and $$\hat\beta$$ to make $$\sum_t \hat S_t^2$$ as small as possible, on the same data that we test afterwards, and the normal equations force $$\hat S_t$$ to average to zero. So it must cross 0, whether the coins are related or not. To be fair, the random walks in our simulation must be allowed to cheat in the same way:

$$
\begin{gathered}
H_0:\ P^1, P^2\ \text{independent random walks} \\
\longrightarrow\;\text{fit (1)}\;\longrightarrow\;\hat S_t\;\longrightarrow\;\tau \qquad (21)
\end{gathered}
$$

The four steps again, and only step 1 is new: simulate two independent random walks, fit (1), then test $$\hat S_t$$. Why two walks now, when one was enough before? Here are the two simulations side by side:

- **DF simulation:** we make $$S_t$$ directly, as one random walk. It truly is a random walk, and the test sees it as it is.
- **Engle-Granger simulation:** we make two prices, $$P^1$$ and $$P^2$$, as random walks with no link. No hedge ratio in the world can make a truly stationary spread from them. The fit only finds the $$\hat\beta$$ that makes this one sample look tidiest. So $$\hat S_t$$ only *looks* stationary, because we fit and test on the same data.

The two differ by a single step, the fit. That step moves the whole pile to the left:

<figure id="figure-8">
  <img src="/assets/img/pairs-trading/fitting-moves-the-pile.png" width="1213" height="862" loading="lazy" alt="Two overlapping histograms of the t-value. The Engle-Granger one, where the hedge ratio is fitted first, sits about 1.5 to the left of the Dickey-Fuller one. The Engle-Granger 5 percent line is at minus 3.34. The Dickey-Fuller line at minus 1.95 would pass 56 percent of unrelated pairs.">
  <figcaption><strong>Figure 8.</strong> Simulated: 10,000 runs of each procedure. Fitting β moves the pile of τ to the left. The Engle-Granger 5% line is −3.34, while the DF line, −1.95, would pass 56% of unrelated pairs.</figcaption>
</figure>

{% details Code: the DF pile and the Engle-Granger pile %}

```python
rng = np.random.default_rng(2)
one = np.cumsum(rng.normal(0, 1, (M, n)), axis=1)      # DF: one walk
two = np.cumsum(rng.normal(0, 1, (M, 2, n)), axis=2)   # EG: two, no link
fitted = fit_pair(two[:, 0], two[:, 1])[2]             # (21): first fit,
pile_DF, pile_EG = df_tau(one)[1], df_tau(fitted)[1]   #       then test

for pile in (pile_DF, pile_EG):  # rows of Table 6: median, 10%, 5%, 1%
    print(*np.quantile(pile, [0.50, 0.10, 0.05, 0.01]).round(2))
print([f"{np.mean(pile_EG < line):.0%}" for line in (-1.95, -2.58)])  # (22)

# --- plot
bins = np.arange(-6, 3.01, 0.125)
wrong = np.mean(pile_EG < -1.95)
fig, ax = plt.subplots()
for pile, color, text in [
        (pile_DF, BLUE, "DF: one random walk, tested directly"),
        (pile_EG, AQUA, "EG: two walks, fitted, then tested")]:
    ax.hist(pile, bins, density=True, color=color, alpha=0.3, label=text)
    ax.hist(pile, bins, density=True, color=color, histtype="step")
ax.axvline(-1.95, color=BLUE, lw=1.7,
           label=f"DF 5% line, −1.95: {wrong:.0%} of EG would pass")
ax.axvline(-3.34, color=AQUA, lw=1.7, label="EG 5% line, −3.34")
ax.legend(loc="upper left", bbox_to_anchor=(0, -0.19), ncol=2)
ax.set_xlim(-6, 3)
dress(ax, "Fitting moves the pile left, so the line must move left too",
      r"$\tau$ when there is no link", y=None,
      note="Simulated: 10,000 runs of each procedure, 500 steps each")
plt.show()
```

{% enddetails %}

[Table 6](#table-6) has the numbers. Each row is a **null procedure**, a recipe for simulating the boring case $$H_0$$ (no pull, or no link), repeated $$M = 10^4$$ times on series of $$n = 500$$ steps. The columns describe the pile of $$\tau$$ that comes out: its median and its cut lines.

**Table 6.** Median and critical values of $$\tau$$ under the DF and Engle-Granger null procedures.
{: .table-caption #table-6}

| Null procedure ($$n = 500$$, $$M = 10^4$$) | Median $$\tau$$ | $$\tau_{10\%}$$ | $$\tau_{5\%}$$ | $$\tau_{1\%}$$ |
|---|---|---|---|---|
| DF: one random walk used as $$S_t$$ | −0.51 | −1.63 | −1.95 | −2.58 |
| EG: two independent walks, fit (1), test $$\hat S_t$$ | −2.06 | −3.03 | −3.34 | −3.91 |
| EG, published (MacKinnon, 2 variables) | | −3.04 | −3.34 | −3.90 |

And what if we forget all this and judge a fitted spread by the old DF lines?

$$
\begin{gathered}
P(\tau < -1.95) \approx 56\%, \\
P(\tau < -2.58) \approx 25\% \qquad (22)
\end{gathered}
$$

More than half of the unrelated pairs would get a stamp of approval. Ouch. Software can walk into the same trap. The function `adfuller` only sees the finished spread. It does not know that a fit made it, so by default it uses −2.86, and it passes about 15% of unrelated pairs when it promises 5%. The function `coint` gets the two prices and does the fit itself, so it uses the right line, −3.34.

With 3 coins the line is even stricter. The spread is then $$P^1_t - \beta_2 P^2_t - \beta_3 P^3_t - \alpha$$, so the fit has two hedge ratios to play with instead of one. It can make unrelated coins look even tidier, and the 5% line moves to −3.74.

One more warning from the same simulation: two unrelated walks often *look* related. The $$R^2$$ of $$P^1$$ on $$P^2$$ had a median of 0.17, and $$P(R^2 > 0.5) \approx 16\%$$. This is called a **spurious regression**. A pretty $$R^2$$ between two prices proves nothing.

**And the paper?** It uses raw prices and runs the ADF on $$\hat S_t$$ without a constant, at the 1% level. No constant is fine, because the fit has already taken $$\hat\alpha$$ out.

But the line is a problem. The paper seems to take it from the DF table. Its Table IV lists $$\tau$$ and the p-value of the 39 chosen pairs. LTC-ADA in week 5, for example, has $$\tau = -2.58$$ and a p-value of 0.95%. The DF table says 0.96%, the Engle-Granger table 24.5%. All 39 p-values fit the DF table. With the Engle-Granger 1% line, −3.90, only 12 of the 39 pairs would pass.

Engle-Granger itself has a weak spot too: $$P^1$$ on $$P^2$$ does not give the same spread as $$P^2$$ on $$P^1$$. Johansen, further down, avoids this choice.

**On real pairs:** now BTC, ETH and SOL. We judge each spread twice, once with the DF table (wrong here) and once with the EG table.

{% details Code: test the real pairs %}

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

{% enddetails %}

```text
      pair    tau  p, DF table  p, EG table
ETH on BTC -1.786        0.070        0.637
SOL on BTC -3.224        0.001        0.066
SOL on ETH -1.669        0.090        0.691
BTC on ETH -0.236        0.601        0.979
```

With the wrong table, SOL on BTC looks like a clear winner. With the right one, no pair passes at 5% over 2024. No winner today, sorry. The last row is the first pair fitted the other way round, and it gives a different answer.

One more trap, **in-sample versus out-of-sample**. $$\hat\beta$$ and $$\hat\alpha$$ make $$\sum_t \hat S_t^2$$ small in the formation window only. In the trading week nothing forces $$\hat S_t$$ toward 0. The spread is on its own.

**On real prices:** fit ETH on BTC from January to March 2024, freeze $$\hat\beta$$ and $$\hat\alpha$$, and watch what the spread does in the next three months.

<figure id="figure-9">
  <img src="/assets/img/pairs-trading/frozen-hedge.png" width="1282" height="711" loading="lazy" alt="The ETH-BTC spread from January to June 2024, in widths. Until the end of March, where beta and alpha are fitted, it moves between minus 2.3 and plus 2.3 around 0. After that, with beta and alpha frozen, it falls to minus 4.3 in mid May and jumps back up on 20 May, when ETH rose 19 percent in a day and BTC only 8 percent.">
  <figcaption><strong>Figure 9.</strong> Real prices. Inside the window the average is exactly 0, because the fit forces it. After the window nothing forces it, and the spread moves away. This is why the paper fits again every week, and why only the frozen part is a fair test.</figcaption>
</figure>

{% details Code: freeze the hedge ratio %}

```python
window = prices.loc["2024-01":"2024-03"]
later = prices.loc["2024-04":"2024-06"]
alpha, beta, S_in = fit_pair(window["ETH"], window["BTC"])
S_out = later["ETH"] - beta * later["BTC"] - alpha    # alpha, beta frozen
width = S_in.std()

# --- plot
fig, ax = plt.subplots()
ax.axhline(0, color=LIGHT, lw=0.9)
ax.axvline(later.index[0], color=GREY, lw=1.1, ls="--")
ax.plot(window.index, S_in / width, color=BLUE, lw=1.2)
ax.plot(later.index, S_out / width, color=ORANGE, lw=1.2)
for day, text in [("2024-02-15", "fitted here"), ("2024-05-16", "frozen")]:
    ax.text(pd.Timestamp(day), 4.4, rf"$\hat\beta$ and $\hat\alpha$ {text}",
            ha="center")
write(ax, pd.Timestamp("2024-05-23"), -3.3,
      "20 May:\nETH +19% in a day,\nBTC only +8%", color=GREY)
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
ax.set_xlim(window.index[0], later.index[-1])
ax.set_ylim(-4.9, 5.4)
dress(ax, "The spread is tidy only where it was fitted",
      y="spread, in widths",
      note="Binance hourly closing prices, ETH against BTC, 2024")
plt.show()
```

{% enddetails %}

### A pull with a dimmer switch: ESTAR and the KSS test

**The idea:** nobody bothers to trade a tiny gap, because the fees eat the profit. A large gap is another story. So the pull may be weak near 0 and strong far away. ESTAR is a model of such a pull, and KSS is the test for it.

Take the linear pull of (5) and put a **switch** $$G$$ in front of it. The switch is a number between 0 (pull off) and 1 (pull fully on), and it depends on the gap:

$$
\Delta S_t = \gamma_1\,G(S_{t-1})\,S_{t-1} + \varepsilon_t \qquad (23)
$$

DF is the case $$G = 1$$: the pull is always fully on. The simplest nonlinear switch is a **band**: off inside $$\lvert S\rvert \le c$$, on outside. Inside the band nothing pulls, and the spread is a random walk. Outside, it feels the linear pull. (In the literature this is a threshold model, TAR.)

**ESTAR** (exponential smooth transition) is the smooth version. If the band is a light switch, ESTAR is a dimmer. It turns up gradually around a centre $$c$$, and $$\theta > 0$$ sets how fast:

$$
G(S_{t-1};\theta,c) = 1 - e^{-\theta(S_{t-1}-c)^2} \qquad (24)
$$

<figure id="figure-10">
  <img src="/assets/img/pairs-trading/estar-pull.png" width="1304" height="1400" loading="lazy" alt="Two panels against the gap S from minus 30 to 30, with the band from minus 10 to 10 shaded. Top: the switch G. Linear (DF) is 1 everywhere. The band switch is 0 inside the band and 1 outside. ESTAR rises smoothly from 0 at the centre to 1 far away. Bottom: the pull, the expected next move. The linear pull is a straight line through 0. The band model is flat at 0 inside the band and follows the line outside. ESTAR is nearly flat near 0, like a cubic, and joins the line far away.">
  <figcaption><strong>Figure 10.</strong> The three switches, with γ₁ = −0.1, band c = 10 and θ = 0.01. (a) The switch G. (b) The pull γ₁GS, which is panel (a) times the straight blue line. For large gaps all three agree. Near the level they differ: DF pulls a little, the band model does not pull at all, and ESTAR pulls almost nothing.</figcaption>
</figure>

{% details Code: the three switches %}

```python
gamma1, theta, c = -0.1, 0.01, 10
gap = np.linspace(-30, 30, 1201)
always = np.ones(1201)                                # DF
band = np.where(abs(gap) > c, 1, 0)                   # off inside the band
estar = 1 - np.exp(-theta * gap**2)                   # (24), centre 0

# --- plot
fig, (top, low) = plt.subplots(2, 1, figsize=(7.4, 8.0),
                               gridspec_kw={"hspace": 0.4})
for G, color, switch, pull in [
        (always, BLUE, r"Linear (DF): $G = 1$, always on",
         r"Linear (DF): $\gamma_1 S$"),
        (band, ORANGE, r"Band: hard switch, off for $|S| \leq c$",
         r"Band: $\gamma_1 S$ outside the band, 0 inside"),
        (estar, AQUA, r"ESTAR: smooth switch $1 - e^{-\theta S^2}$",
         r"ESTAR: $\gamma_1 G S \approx \gamma_1\theta S^3$ near 0")]:
    top.plot(gap, G, color=color, lw=2, label=switch)
    low.plot(gap, gamma1 * G * gap, color=color, lw=2, label=pull)   # (23)

low.axhline(0, color=LIGHT, lw=0.9, zorder=0)
for ax in (top, low):
    ax.axvspan(-c, c, color="#f4f4f4", lw=0, zorder=0)
    ax.set_xlim(-30, 30)
top.legend(loc="upper center")
top.set_ylim(-0.05, 1.8)
top.set_yticks([0, 0.5, 1])
low.legend(loc="upper right")
write(low, 0, -2.6, "band: no pull", dx=0, ha="center", color=GREY)
dress(top, r"(a) The switch $G$: how much of the linear pull is on",
      y=r"switch $G$")
dress(low, r"(b) The pull $\gamma_1 G S$ (expected next move)",
      r"gap $S_{t-1}$ (distance from the level)",
      r"expected next move $\mathbb{E}[\Delta S_t \mid S_{t-1}]$")
plt.show()
```

{% enddetails %}

Put the centre at $$c = 0$$, and the whole model is

$$
\Delta S_t = \gamma_1\big(1 - e^{-\theta S_{t-1}^2}\big)\,S_{t-1} + \varepsilon_t \qquad (25)
$$

Near 0 this pull grows like $$S^3$$, so it is almost nothing. Far away it becomes the linear pull (green line in [Figure 10](#figure-10), panel b):

$$
\mathbb{E}[\Delta S_t \mid S_{t-1}] = \gamma_1 G(S_{t-1})\,S_{t-1} \approx
\begin{cases}
\gamma_1\theta\,S_{t-1}^3, & \theta S_{t-1}^2 \ll 1 \\
\gamma_1\,S_{t-1}, & \theta S_{t-1}^2 \gg 1
\end{cases} \qquad (26)
$$

For the physicists: the pull is a force. The linear pull $$\gamma_1 S$$ of (5) is a spring, so its potential is a parabola, $$V \propto S^2$$. The ESTAR pull near 0 is $$\gamma_1\theta S^3$$, so its potential is $$V \propto S^4$$, a bowl with a much flatter bottom. (Panel (b) of [Figure 10](#figure-10) plots the force, not the potential.)

**The problem: two unknowns, and one of them hides.** ESTAR has two unknowns: $$\gamma_1$$, how strong the pull is, and $$\theta$$, how fast the switch turns on. The boring case is $$\theta = 0$$: the switch never turns on, and the model is a random walk. To draw the line, we need the $$\tau$$ of many such walks. So the fit must also work for a random walk.

**Two unknowns (the ESTAR model).** At $$\theta = 0$$, a weak pull $$\gamma_1 = -0.1$$ and a monster pull $$\gamma_1 = -5$$ both predict a next move of 0. No data in the world can choose between them, so $$\gamma_1$$ cannot be estimated, and neither can its t-value.

**One unknown (the KSS test).** Here comes a trick that every physicist loves, the Taylor expansion. For small $$\theta$$ it melts the two unknowns into one, $$\delta = \gamma_1\theta$$:

$$
\begin{gathered}
e^{-\theta S_{t-1}^2} = 1 - \theta S_{t-1}^2 + O(\theta^2) \\
\Rightarrow\ G(S_{t-1};\theta) \approx \theta S_{t-1}^2 \qquad (27)
\end{gathered}
$$

$$
\begin{gathered}
\Delta S_t = \gamma_1\theta\,S_{t-1}^2\,S_{t-1} + \varepsilon^*_t \\
= \delta\,S_{t-1}^3 + \varepsilon^*_t, \\
\delta = \gamma_1\theta \qquad (28)
\end{gathered}
$$

($$\varepsilon^*_t$$ is the kick plus the Taylor terms that we dropped.) Now every value of $$\delta$$ leaves a mark in the data: $$\delta = 0$$ predicts 0, while $$\delta = -0.0001$$ predicts $$-0.0001\,S_{t-1}^3$$. So the fit always finds one best $$\delta$$, also for a random walk.

**We no longer ask for $$\gamma_1$$ itself.** $$\delta = 0$$ could come from $$\theta = 0$$ or from $$\gamma_1 = 0$$, and we do not care which. Both mean "no pull".

The Taylor step is exact under $$H_0$$, and accurate near it, where a pull is hardest to detect. The test then looks like DF, with one coefficient:

$$
H_0:\ \delta = 0\qquad\text{vs}\qquad H_1:\ \delta < 0 \qquad (29)
$$

**In code:** ask a random walk which value it likes best. A smaller misfit is better.

{% details Code: ESTAR against KSS %}

```python
walk = np.cumsum(np.random.default_rng(9).normal(0, 1, 501))
x, y = walk[:-1], np.diff(walk)                       # the boring case

def error_estar(gamma1, theta):                       # misfit of (25)
    return np.sum((y - gamma1 * (1 - np.exp(-theta * x**2)) * x)**2)

def error_kss(delta):                                 # misfit of (28)
    return np.sum((y - delta * x**3)**2)

print("ESTAR, theta = 0, gamma1 = -0.1, -1, -5:   ",
      *[f"{error_estar(g, 0):.1f}" for g in (-0.1, -1, -5)])
print("KSS, delta = 0, -0.0001, -0.0002:          ",
      *[f"{error_kss(d):.1f}" for d in (0, -0.0001, -0.0002)])
```

{% enddetails %}

```text
ESTAR, theta = 0, gamma1 = -0.1, -1, -5:    518.5 518.5 518.5
KSS, delta = 0, -0.0001, -0.0002:           518.5 514.5 512.2
```

ESTAR only gets a shrug: the misfit is the same for every $$\gamma_1$$, so the data cannot choose. With KSS every $$\delta$$ gives a different misfit, so the data have an opinion.

The t-statistic is the old one, now with $$x_t = S_{t-1}^3$$:

$$
\begin{gathered}
\hat\delta = \frac{\sum_t S_{t-1}^3\,\Delta S_t}{\sum_t S_{t-1}^6}, \\
\tau = \frac{\hat\delta}{SE(\hat\delta)} \qquad (30)
\end{gathered}
$$

Each point enters the fit with the weight $$x_t^2 = S_{t-1}^6$$. The sixth power! It grows very fast with distance, so KSS listens mostly to the large gaps.

And again the same four steps. Only step 1 changes: the simulated random walks now go through the $$S_{t-1}^3$$ regression.

For bouncing prices, KSS needs the past moves too, just like ADF: $$\Delta S_t = \delta S_{t-1}^3 + \sum_j \gamma_j\,\Delta S_{t-j} + \varepsilon_t$$. Only $$S_{t-1}$$ gets the cube, and the lines stay the same.

The Engle-Granger lesson is back too: if we cheat by fitting first, the simulation must cheat in the same way. For a given spread, the lines are close to the published KSS (2003) table (first row of [Table 7](#table-7)). But the paper applies KSS to the fitted spread $$\hat S_t$$, and that needs the stricter lines of the second row:

**Table 7.** Median and critical values of $$\tau$$ for the KSS test, with a given spread and with a fitted one.
{: .table-caption #table-7}

| Null procedure ($$n = 500$$, $$M = 10^4$$) | Median $$\tau$$ | $$\tau_{10\%}$$ | $$\tau_{5\%}$$ | $$\tau_{1\%}$$ |
|---|---|---|---|---|
| KSS: one random walk used as $$S_t$$ | −0.99 | −1.92 | −2.21 | −2.80 |
| KSS: two independent walks, fit (1), test $$\hat S_t$$ | −2.07 | −3.03 | −3.31 | −3.81 |

{% details Code for Table 7 %}

```python
def kss_tau(S):
    """KSS (30): like DF, but x is the cube of where the spread was."""
    return slope_tau(S[..., :-1]**3, np.diff(S))

for series in (one, fitted):    # rows of Table 7: median, 10%, 5%, 1%
    pile = kss_tau(series)[1]
    print(*np.quantile(pile, [0.50, 0.10, 0.05, 0.01]).round(2))
print(f"{np.mean(pile < -2.80):.0%}")                 # the wrong line
```

{% enddetails %}

If we judge a fitted spread by the easy line, the one in the first row of [Table 7](#table-7) at 1% (−2.80), about 17% of unrelated pairs pass, not 1%. The KSS p-values in the paper's Table IV fit an even easier line, −2.58 from the usual t-test. About 24% of unrelated pairs pass that one.

Which test is better, ADF or KSS? Let them compete ($$n = 500$$, $$\alpha = 5\%$$):

**Table 8.** Power of ADF and KSS on a linear pull and on an ESTAR pull (simulated, $$n = 500$$, $$\alpha = 5\%$$).
{: .table-caption #table-8}

| True model | ADF | KSS |
|---|---|---|
| Linear, $$\phi_1 = 0.97$$ | 97% | 75% |
| ESTAR (25), $$\gamma_1 = -1$$, $$\theta = 0.0003$$ | 67% | 85% |

{% details Code for Table 8 %}

```python
kicks = np.random.default_rng(6).normal(0, 1, (5000, 500))
linear = ar1(0.97, kicks)                             # a linear pull
estar = np.zeros((5000, 501))                         # (25), gamma1 = -1
for t in range(500):
    G = 1 - np.exp(-0.0003 * estar[:, t]**2)          # theta = 0.0003
    estar[:, t+1] = estar[:, t] - G * estar[:, t] + kicks[:, t]

for S in (linear, estar):                             # rows of Table 8
    ADF, KSS = df_tau(S)[1] < -1.95, kss_tau(S)[1] < -2.21
    print(f"{ADF.mean():.0%} {KSS.mean():.0%}")
```

{% enddetails %}

It is a draw. Each test wins its home game: ADF catches the linear pull more often, and KSS catches the ESTAR pull more often.

The paper sees something similar. It runs Scenario 1 (one pair per week) twice at the 1% level, once with ADF and once with KSS. The Sharpe ratios, which measure return per unit of risk, are close, 6.96 and 6.57, as [Table 8](#table-8) suggests.

**Good practice for a pair:** fit first, then test the residual with ADF or KSS, with past moves, against the line for a fitted pair. Choose ADF or KSS before you look at the result. If we keep whichever passes, about 8% of unrelated pairs get through, not 5%.

Which one? Compare the typical gap with the trading fees, the money that the exchange takes for each order. For two different coins the fees are much smaller, so take ADF. If they are as large as the gap, take KSS.

### Johansen: all prices at once

**The idea:** for a basket of coins, one regression is not enough. It finds only one spread, and we have to choose which coin is y. Johansen looks at all prices together and tells us two things: how many stationary spreads there are, and what each one is made of (its weights).

Fair warning: this is the part with the matrices, and it is easy to get lost here. We go slowly.

Put all prices into one vector, $$\mathbf{P}_t = (P^1_t,\dots,P^n_t)^\top$$. Each coin's next move may depend on where all the coins were. This is a VAR($$p$$) model, the big brother of (13):

$$
\mathbf{P}_t = \Pi_0 + \Pi_1\mathbf{P}_{t-1} + \cdots + \Pi_p\mathbf{P}_{t-p} + \boldsymbol{\varepsilon}_t \qquad (31)
$$

It looks wild, but with two coins and one lag it is just two regressions, one per coin:

$$
\begin{aligned}
P^1_t &= c_1 + m_{11}\,P^1_{t-1} + m_{12}\,P^2_{t-1} + \varepsilon^1_t \\
P^2_t &= c_2 + m_{21}\,P^1_{t-1} + m_{22}\,P^2_{t-1} + \varepsilon^2_t \qquad (32)
\end{aligned}
$$

In the first line, y is the price of coin 1 now, the two x are both prices one step ago, and the residual is $$\varepsilon^1_t$$. So $$\Pi_0 = (c_1, c_2)^\top$$ is a vector, and $$\Pi_1$$ is the 2×2 matrix of the four $$m$$.

Now we repeat what we did for ADF. For $$p = 2$$, subtract $$\mathbf{P}_{t-1}$$, then add and subtract $$\Pi_2\mathbf{P}_{t-1}$$:

$$
\Delta\mathbf{P}_t = \Pi_0 + (\Pi_1 + \Pi_2 - I)\,\mathbf{P}_{t-1} - \Pi_2\,\Delta\mathbf{P}_{t-1} + \boldsymbol{\varepsilon}_t \qquad (33)
$$

Here is the general form (its name is VECM, vector error correction model). The matrix $$\Pi$$, without an index, does the job of $$\sum_i\phi_i - 1$$ in ADF. It holds the whole pull:

$$
\begin{gathered}
\Delta\mathbf{P}_t = \Pi_0 + \Pi\,\mathbf{P}_{t-1} - \sum_{i=1}^{p-1}\Gamma_i\,\Delta\mathbf{P}_{t-i} + \boldsymbol{\varepsilon}_t, \\
\Pi = \sum_{i=1}^{p}\Pi_i - I,\quad \Gamma_i = \Pi_{i+1} + \cdots + \Pi_p \qquad (34)
\end{gathered}
$$

Now split that matrix, $$\Pi = \mathbf{a}\,\mathbf{w}^\top$$. The pull then works in two steps, $$\Pi\mathbf{P}_{t-1} = \mathbf{a}\,(\mathbf{w}^\top\mathbf{P}_{t-1}) = \mathbf{a}\,S_{t-1}$$:

- First the **recipe** $$\mathbf{w}$$ mixes the prices into one number, the spread $$S_{t-1}$$.
- Then the **reaction** $$\mathbf{a}$$ turns that number into a push on each coin: coin $$i$$ moves by $$a_i S_{t-1}$$ on average.

So $$\Pi$$ sees the prices only through the spreads, and its rank $$r$$, the number of linearly independent rows, counts them:

**Table 9.** What the rank $$r$$ of $$\Pi$$ says about the prices.
{: .table-caption #table-9}

| $$r = \operatorname{rank}(\Pi)$$ | $$\Pi$$ | Meaning |
|---|---|---|
| 0 | $$\Pi = 0$$ | No pull: every spread wanders, no cointegration |
| $$0 < r < n$$ | $$\Pi = \mathbf{a}\,\mathbf{w}^\top$$, with $$\mathbf{a}$$ and $$\mathbf{w}$$ of size $$n\times r$$ | $$r$$ independent recipes (the columns of $$\mathbf{w}$$), each giving a stationary spread |
| $$n$$ | Full rank | Every price comes back by itself, so we need no spread |

Here is an example with two coins, the recipe $$\mathbf{w} = (1, -1)$$ and the reaction $$\mathbf{a} = (-0.05, 0.02)$$:

$$
\Pi = \mathbf{a}\,\mathbf{w}^\top = \begin{pmatrix} -0.05 & 0.05 \\ 0.02 & -0.02 \end{pmatrix} \qquad (35)
$$

The second row is −0.4 times the first, so only one row is independent. We see the same in the next moves, here without the random kicks:

$$
\begin{aligned}
\Delta P^1_t &= -0.05\,(P^1_{t-1} - P^2_{t-1}) \\
\Delta P^2_t &= 0.02\,(P^1_{t-1} - P^2_{t-1}) \qquad (36)
\end{aligned}
$$

Both lines use the same spread, $$P^1 - P^2$$. The second line tells us nothing new, so $$r = 1$$.

What does $$r$$ look like? We simulate two prices with three different $$\Pi$$, always with the same random kicks:

- $$r = 0$$: $$\Pi = 0$$, so nothing pulls.
- $$r = 1$$: $$\Pi$$ from (35). Both rows are the same recipe.
- $$r = 2$$: the rows are $$(-0.05, 0)$$ and $$(0, -0.05)$$, so they are independent. Each coin has its own pull, back to its own level.

<figure id="figure-11">
  <img src="/assets/img/pairs-trading/rank-two-coins.png" width="1303" height="858" loading="lazy" alt="Six panels in three columns, for r = 0, 1 and 2. The top row shows two prices over 600 steps, both starting at 100. The bottom row shows their spread P1 minus P2. With r = 0 the prices wander apart, to about 113 and 70, and the spread wanders to about 43. With r = 1 the prices wander together down to about 82, and the spread stays around 0. With r = 2 both prices stay around 100, and the spread stays around 0.">
  <figcaption><strong>Figure 11.</strong> Simulated, two coins. Top: the two prices. Bottom: their spread P¹ − P². Blue: a pull brings the spread back to 0. Orange: no pull, so it wanders. We want the middle column: the prices wander, but their spread comes back.</figcaption>
</figure>

{% details Code: two prices and their spread, for r = 0, 1 and 2 %}

```python
def simulate_coins(Pi, steps, rng):
    """(34) with one lag. The constants keep both levels at 100."""
    P = np.full((steps + 1, len(Pi)), 100.0)
    for t in range(steps):
        P[t+1] = P[t] + Pi @ (P[t] - 100) + rng.normal(0, 1, len(Pi))
    return P

a, w = np.array([[-0.05], [0.02]]), np.array([[1], [-1]])
matrices = (np.zeros((2, 2)),                        # r = 0
            a @ w.T,                                 # r = 1, as in (35)
            -0.05 * np.eye(2))                       # r = 2: own pulls
ranks = [np.linalg.matrix_rank(Pi) for Pi in matrices]
worlds = [simulate_coins(Pi, 600, np.random.default_rng(39713))
          for Pi in matrices]

# --- plot
titles = "no pull", "what we want", "full rank"
prices_do = "wander apart", "wander together", "come back to 100"
fig, axs = plt.subplots(2, 3, figsize=(7.4, 4.2), sharex=True,
                        sharey="row", gridspec_kw={"wspace": 0.08,
                        "hspace": 0.12, "height_ratios": [1.4, 1]})
for r, P, (top, below) in zip(ranks, worlds, axs.T):
    top.axhline(100, color=GREY, lw=1)
    for i, color in enumerate((INK, "#9a9a9a")):
        top.plot(P[:, i], color=color, lw=1.2)
        if r == 0:
            write(top, 600, P[-1, i], f"$P^{i+1}$", dx=4)
    if r > 0:
        write(top, 600, P[-40:].mean(), "$P^1$\n$P^2$", dx=4)
    write(top, 15, 135, prices_do[r], dx=0)
    dress(top, f"$r$ = {r}: {titles[r]}", "", "" if r else "price",
          "" if r else "Simulated: the same random kicks in all columns")
    below.axhline(0, color=GREY, lw=1)
    below.plot(P[:, 0] - P[:, 1], color=BLUE if r else ORANGE, lw=1.2)
    write(below, 15, 45, "comes back to 0" if r else "wanders", dx=0)
    dress(below, "", "step", "" if r else "$P^1 - P^2$")
axs[0, 0].set_xlim(0, 700)
axs[0, 0].set_xticks([0, 300, 600])
axs[0, 0].set_ylim(60, 145)
axs[1, 0].set_ylim(-30, 56)
fig.align_ylabels(axs[:, 0])
plt.show()
```

{% enddetails %}

Blue does not mean that the spread is small right now. An orange spread can also cross 0, as in the left column, but only by luck, because nothing pulls it back.

With three coins, two spreads can come back, for example $$P^1 - P^2$$ and $$P^2 - P^3$$. Then $$r = 2$$. The third one, $$P^1 - P^3$$, comes back too, but it is just the sum of the two, so it does not count. So $$r$$ is the number of independent spreads that we can trade.

**Why not $$r = n$$?** Take two coins, and say that two different spreads both come back, $$P^1 - 0.8\,P^2$$ and $$P^1 - 1.1\,P^2$$. Then their difference has to come back too. But the difference is $$0.3\,P^2$$, so $$P^2$$ would come back by itself, as in the right column, and coin prices don't do that. That is why we look for $$0 < r < n$$.

**We trade the spread, so why all this about the prices?** Because the spread is made of prices, and it can only close when a price moves. Take the pair of (35). When the spread is 10, coin 1 falls by 0.5 and coin 2 rises by 0.2 on average, so the spread shrinks by 0.7. That is a pull of −0.07, our old $$\gamma_1$$ from the DF test:

$$
\Delta S_t = \mathbf{w}^\top\Delta\mathbf{P}_t = (\mathbf{w}^\top\mathbf{a})\,S_{t-1} + \cdots, \quad \gamma_1 = \mathbf{w}^\top\mathbf{a} \qquad (37)
$$

**How do we find $$r$$?** Sadly, we can't just compute the rank of the estimate $$\hat\Pi$$. With noise, no row is an exact combination of the others, so $$\hat\Pi$$ always has full rank. The real question is which recipes are real and which are only noise.

Johansen gives every recipe $$\mathbf{w}$$ a score $$\nu(\mathbf{w})$$, and then tests which scores are too high to be noise. In ADF we asked: does the spread $$S_{t-1}$$ tell us anything about its own next move, $$\Delta S_t$$? Here the question changes: does it tell us anything about the next moves of the prices, $$\Delta\mathbf{P}_t$$? The two belong together, because the move of the spread is made of these moves, see (37). The score measures how much of them comes from the spread. It is exactly an $$R^2$$, for all coins at once. For two coins we get it in three steps:

1. **Build the spread.** Compute $$S_{t-1} = \mathbf{w}^\top\mathbf{P}_{t-1}$$ at every step. That gives one number per step, as in DF.
2. **Predict the next moves with it.** One regression per coin: the y is the next move, the x is the spread, the slope is the reaction, and the residual is the random kick. So $$\Delta P^1_t = c_1 + a_1 S_{t-1} + \varepsilon^1_t$$ and $$\Delta P^2_t = c_2 + a_2 S_{t-1} + \varepsilon^2_t$$. This is (34) with a single recipe and no past moves.
3. **Compare the kicks with the moves.** For one coin, that is the usual $$R^2 = 1 - \operatorname{var}(\varepsilon_t)/\operatorname{var}(\Delta P_t)$$. For two coins, the determinant of the 2×2 covariance matrix takes the place of the variance: $$\nu(\mathbf{w}) = R^2 = 1 - \det\operatorname{cov}(\boldsymbol{\varepsilon}_t)/\det\operatorname{cov}(\Delta\mathbf{P}_t)$$.

How to read the score:

- $$\nu = 0$$: nothing comes from the spread, so nothing pulls it home. The next moves are all random kicks.
- $$\nu = 0.2$$: 20% of the next moves (in variance) comes from the spread. The other 80% are random kicks.
- $$\nu = 1$$: everything comes from the spread, no kicks. That never happens with real data, so $$\nu < 1$$. (If it ever happens to you, tell nobody :))

With two coins we *can* try every recipe $$(1, -h)$$ and draw its score $$\nu(h)$$, here for the prices in the middle column of [Figure 11](#figure-11). The true recipe is $$(1, -1)$$:

<figure id="figure-12">
  <img src="/assets/img/pairs-trading/scores-and-fits.png" width="1305" height="757" loading="lazy" alt="Two panels with the score of every recipe against h. Left, for h from minus 4 to 5: the curve is flat and low on the left, rises to one sharp top of 0.037 near h equal to 1, and falls again. A dotted line marks the lowest score, 0.003. Right, the top from close up, for h from 0.4 to 1.6: Johansen sits on the top at h equal to 0.93. The fit of P1 on P2 lies to the left at 0.77, the fit of P2 on P1 to the right at 1.15. The true value is 1.">
  <figcaption><strong>Figure 12.</strong> Scores for the prices in the middle column of Figure 11, with true recipe h = 1. (a) One sharp top. With two coins, ν̂₁ is the highest point of the curve and ν̂₂ the lowest. (b) The top from close up. Least squares gives another h for each choice of y. Johansen needs no such choice and sits on the top.</figcaption>
</figure>

{% details Code: the score of every recipe %}

```python
def score(recipe, P):
    """How much of the next moves comes from the spread of a recipe?"""
    S = P[:-1] @ recipe                              # step 1: the spread
    moves = np.diff(P, axis=0)                       # one column per coin
    x = np.column_stack([np.ones(len(S)), S])
    fit = np.linalg.lstsq(x, moves, rcond=None)[0]   # step 2: c and a
    kicks = moves - x @ fit                          # the residuals
    det = np.linalg.det
    return 1 - det(np.cov(kicks.T)) / det(np.cov(moves.T))      # step 3

pair = worlds[1]                                     # Figure 11, r = 1
h = np.linspace(-4, 5, 1801)                         # 1,801 recipes
curve = np.array([score((1, -x), pair) for x in h])
h_top, top, low = h[curve.argmax()], curve.max(), curve.min()
h_y1 = fit_pair(pair[:, 0], pair[:, 1])[1]           # least squares, y = P1
h_y2 = 1 / fit_pair(pair[:, 1], pair[:, 0])[1]       # least squares, y = P2

# --- plot
fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.5), width_ratios=[1, 1.1],
                        gridspec_kw={"wspace": 0.24})
for ax in axs:
    ax.axvline(1, color=GREY, lw=1.2, ls="--")
    ax.plot(h, curve, color=BLUE, lw=2)
    ax.plot(h_top, top, "o", color=ORANGE, ms=8, **RING)
left, right = axs
left.axhline(low, color=GREY, lw=1.1, ls=":")
left.set_xlim(-4, 5)
left.set_ylim(0, 0.042)
write(left, h_top, top, rf"$\hat\nu_1$ = {top:.3f}", dx=9)
write(left, 5, low, rf"$\hat\nu_2$ = {low:.3f}", dx=-2, dy=8, ha="right")
fits = (h_y1, "$P^1$ on $P^2$", -1), (h_y2, "$P^2$ on $P^1$", 1)
for x, name, side in fits:
    y = score((1, -x), pair)
    right.plot(x, y, "s", color=INK, ms=7, **RING)
    write(right, x, y, f"{name}\n$h$ = {x:.2f}", dx=9 * side,
          ha="left" if side > 0 else "right")
write(right, h_top, top, f"Johansen\n$h$ = {h_top:.2f}", dx=-6, dy=17,
      ha="right")
write(right, 1, 0.0157, "the truth", dx=4, color=GREY)
right.set_xlim(0.4, 1.6)
right.set_ylim(0.015, 0.042)
dress(left, "(a) every recipe", "$h$, for the spread $P^1 - h P^2$",
      r"score $\nu(h)$", "Prices of Figure 11, middle column")
dress(right, "(b) the top from close up", "$h$")
plt.show()
```

{% enddetails %}

And now the beautiful part: one calculation jumps straight to the top, just as least squares finds the best slope without trying every slope. It also works for many coins, where we can't draw a curve. With matrices, the score is a ratio, $$\mathbf{w}^\top A\,\mathbf{w}$$ over $$\mathbf{w}^\top B\,\mathbf{w}$$. The denominator is the variance of the spread, with $$B = \operatorname{cov}(\mathbf{P}_{t-1})$$, the covariance matrix of the prices. The numerator is the part of this variance that is linked to the next moves, with $$A = C\,\operatorname{cov}(\Delta\mathbf{P}_t)^{-1}\,C^\top$$ and $$C = \operatorname{cov}(\mathbf{P}_{t-1}, \Delta\mathbf{P}_t)$$. Maximize the ratio over $$\mathbf{w}$$, and out comes an old friend of every physicist, an eigenvalue problem:

$$
\nu(\mathbf{w}) = \frac{\mathbf{w}^\top A\,\mathbf{w}}{\mathbf{w}^\top B\,\mathbf{w}}
\quad\Rightarrow\quad
A\,\mathbf{w} = \nu\,B\,\mathbf{w} \qquad (38)
$$

{% details Math: where (38) comes from, step by step %}

We take two coins, with the numbers of the middle column of [Figure 11](#figure-11). Prices and moves are measured from their averages. (If the model has past moves, they are taken out first.) Three matrices hold everything we need:

- **Prices with prices:**<br>
  $$\displaystyle B = \begin{pmatrix} \operatorname{var}(P^1) & \operatorname{cov}(P^1,P^2) \\ \operatorname{cov}(P^1,P^2) & \operatorname{var}(P^2) \end{pmatrix} = \begin{pmatrix} 46.35 & 40.14 \\ 40.14 & 52.30 \end{pmatrix}$$
- **Prices with the next moves:**<br>
  $$\displaystyle C = \begin{pmatrix} \operatorname{cov}(P^1,\Delta P^1) & \operatorname{cov}(P^1,\Delta P^2) \\ \operatorname{cov}(P^2,\Delta P^1) & \operatorname{cov}(P^2,\Delta P^2) \end{pmatrix} = \begin{pmatrix} -0.499 & -0.256 \\ 0.296 & -0.496 \end{pmatrix}$$
- **Next moves with next moves:**<br>
  $$\displaystyle M = \begin{pmatrix} \operatorname{var}(\Delta P^1) & \operatorname{cov}(\Delta P^1,\Delta P^2) \\ \operatorname{cov}(\Delta P^1,\Delta P^2) & \operatorname{var}(\Delta P^2) \end{pmatrix} = \begin{pmatrix} 1.006 & -0.037 \\ -0.037 & 0.991 \end{pmatrix}$$

**Part 1: the score is a ratio.** We follow the recipe $$\mathbf{w} = (1, -1)$$ through the three steps.

1. **The variance of the spread.** The spread is $$S = w_1P^1 + w_2P^2$$. Multiply out the square:<br>
   $$\operatorname{var}(S) = w_1^2\operatorname{var}(P^1) + 2w_1w_2\operatorname{cov}(P^1,P^2) + w_2^2\operatorname{var}(P^2)$$<br>
   With matrices, this is $$\operatorname{var}(S) = \mathbf{w}^\top B\,\mathbf{w}$$.<br>
   *Numbers:* $$46.35 - 2\cdot 40.14 + 52.30 = 18.37$$
2. **The slopes.** We predict the move of coin 1 from the spread. The slope is a covariance over a variance:<br>
   $$a_1 = \operatorname{cov}(S,\Delta P^1)/\operatorname{var}(S)$$<br>
   The spread is a mix of the prices, so its covariance is the same mix:<br>
   $$\operatorname{cov}(S,\Delta P^1) = w_1\operatorname{cov}(P^1,\Delta P^1) + w_2\operatorname{cov}(P^2,\Delta P^1)$$<br>
   For both coins at once, this is $$\mathbf{a} = C^\top\mathbf{w}\,/\operatorname{var}(S)$$.<br>
   *Numbers:* $$a_1 = (-0.499 - 0.296)/18.37 = -0.043$$ and $$a_2 = (-0.256 + 0.496)/18.37 = 0.013$$
3. **One coin at a time.** The pull on coin 1 is $$a_1S$$, and its variance is $$a_1^2\operatorname{var}(S)$$. Divide it by the variance of the whole move, and you have the usual $$R^2$$ of coin 1:<br>
   $$R_1^2 = a_1^2\operatorname{var}(S)/\operatorname{var}(\Delta P^1)$$<br>
   Coin 2 works the same way.<br>
   *Numbers:* $$R_1^2 = 0.034$$ and $$R_2^2 = 0.003$$
4. **Both coins together.** If the moves of the two coins are independent (covariance 0), the score is just the sum:<br>
   $$\displaystyle \nu = R_1^2 + R_2^2 = \operatorname{var}(S)\left(\frac{a_1^2}{\operatorname{var}(\Delta P^1)} + \frac{a_2^2}{\operatorname{var}(\Delta P^2)}\right)$$<br>
   If they move together, the inverse of $$M$$ takes that into account:<br>
   $$\nu = \operatorname{var}(S)\;\mathbf{a}^\top M^{-1}\,\mathbf{a}$$<br>
   This is exactly the score with the determinants, because of the rule $$\det(M - \mathbf{u}\,\mathbf{u}^\top) = \det M\,(1 - \mathbf{u}^\top M^{-1}\mathbf{u})$$ with $$\mathbf{u} = \mathbf{a}\sqrt{\operatorname{var}(S)}$$.<br>
   *Numbers:* both formulas give 0.037, because our two coins move almost independently.
5. **The ratio.** Put the slopes $$\mathbf{a} = C^\top\mathbf{w}\,/\operatorname{var}(S)$$ into step 4. One $$\operatorname{var}(S)$$ stays in the denominator:<br>
   $$\displaystyle \nu(\mathbf{w}) = \frac{\mathbf{w}^\top C\,M^{-1}C^\top\mathbf{w}}{\operatorname{var}(S)} = \frac{\mathbf{w}^\top A\,\mathbf{w}}{\mathbf{w}^\top B\,\mathbf{w}}, \quad A = C\,M^{-1}C^\top$$<br>
   So $$\mathbf{w}^\top B\,\mathbf{w}$$ is the whole variance of the spread, and $$\mathbf{w}^\top A\,\mathbf{w}$$ is the part of it that the next moves explain, in a regression with $$S$$ as the y.<br>
   *Numbers:* $$0.674/18.37 = 0.037$$

**Part 2: the highest score is an eigenvalue.**

6. **At the top, the curve is flat.** A small change of $$\mathbf{w}$$ does not change the score, so the derivative is zero. The derivative of $$\mathbf{w}^\top A\,\mathbf{w}$$ is $$2A\,\mathbf{w}$$, and the derivative of $$\mathbf{w}^\top B\,\mathbf{w}$$ is $$2B\,\mathbf{w}$$. The quotient rule gives:<br>
   $$A\,\mathbf{w}\,(\mathbf{w}^\top B\,\mathbf{w}) - (\mathbf{w}^\top A\,\mathbf{w})\,B\,\mathbf{w} = 0$$
7. **The eigenvalue is the score.** Divide by $$\mathbf{w}^\top B\,\mathbf{w}$$:<br>
   $$\displaystyle A\,\mathbf{w} = \frac{\mathbf{w}^\top A\,\mathbf{w}}{\mathbf{w}^\top B\,\mathbf{w}}\,B\,\mathbf{w} = \nu\,B\,\mathbf{w}$$<br>
   So at the top, $$A\,\mathbf{w}$$ and $$B\,\mathbf{w}$$ point in the same direction, and their ratio is the score.<br>
   *Numbers for the best recipe,* $$(1, -0.93)$$: $$A\,\mathbf{w} = (0.335, -0.315)$$ and $$B\,\mathbf{w} = (9.02, -8.50)$$. The ratio is 0.037 for both coins.<br>
   *Numbers for* $$(1, -1)$$: the ratios are 0.054 and 0.028. They differ, so this recipe is not at the top.
{: start="6"}

The curve is also flat at its lowest point. That is the second eigenvalue, 0.003 in [Figure 12](#figure-12) (a).

{% enddetails %}

{% details Code: the eigenvalue problem (38) %}

```python
def johansen_matrices(P):
    """A and B of (38), from the prices and their next moves."""
    n = P.shape[1]
    cov = np.cov(P[:-1].T, np.diff(P, axis=0).T)     # both together
    B, C, M = cov[:n, :n], cov[:n, n:], cov[n:, n:]  # M: of the moves
    return C @ np.linalg.solve(M, C.T), B

nu, recipes = eigh(*johansen_matrices(pair))         # lowest score first
h_best = -recipes[1, -1] / recipes[0, -1]            # recipe as (1, -h)
assert abs(h_best - h_top) < 0.005                   # same as Figure 12
assert np.allclose(nu, [low, top], atol=1e-6)
```

{% enddetails %}

The eigenvectors are recipes, $$\mathbf{w}_1, \dots, \mathbf{w}_n$$, independent of each other by construction. The eigenvalues are their scores, $$1 > \hat\nu_1 \ge \cdots \ge \hat\nu_n \ge 0$$, and $$\hat\nu_1$$ is the highest of all, the top of the curve. It is the variational principle from quantum mechanics: the ground state minimizes the energy, the first excited state minimizes it among the states orthogonal to the ground state, and both come from $$H\psi = E\psi$$. Only here we maximize.

**Where is the ADF test?** In Engle-Granger we fit the recipe and then test its spread with ADF. Here the score takes the place of $$\tau$$. Both ask how well $$S_{t-1}$$ predicts the next move, and in one regression $$T R^2 \approx \tau^2$$ ($$T$$ is the number of steps). So the top score, 0.037, is not the verdict yet. The trace test turns the scores into one number, the likelihood ratio $$LR$$, and compares it with a 5% line, as ADF does with $$\tau$$.

**The trace test: how many scores are real?** Rank the scores, best first, and put a divider after the first $$r$$. The spreads above the divider are accepted as real. The test asks whether a real one is still hiding below it. It adds up the scores below the divider and multiplies the sum by $$T$$, the number of steps. (Each score enters as $$-\ln(1-\hat\nu) \approx \hat\nu$$.) A small sum means that only noise is left, so we stop at $$r$$. A large sum means that a real spread is still there, so we move the divider down one step and test again.

$$
\begin{gathered}
LR_{\text{trace}}(r) = -T\sum_{i=r+1}^{n}\ln\big(1 - \hat\nu_i\big), \\
H_0:\ \operatorname{rank}(\Pi) \le r,\quad r = 0, 1, \dots \qquad (39)
\end{gathered}
$$

**What does $$LR$$ mean?** It is short for likelihood ratio. The likelihood of a model is how probable it makes the price moves that we saw. We compare the model with only $$r$$ spreads (likelihood $$L_r$$) with the full model (likelihood $$L_n$$). For normal kicks, $$LR = -2\ln(L_r/L_n)$$ is exactly (39). A large $$LR$$ means that $$r$$ spreads are not enough.

Why multiply by $$T$$? Because it separates the two cases. A noise score shrinks like $$1/T$$, so $$T\hat\nu$$ stays at a few units. A real score does not shrink, so $$T\hat\nu$$ grows with the data.

Let's try it with the same prices: $$n = 2$$ coins, $$T = 600$$ steps and the scores of [Figure 12](#figure-12), $$\hat\nu = (0.0371,\ 0.0035)$$. The 5% lines (for a model with the constants $$\Pi_0$$) are 15.5 for $$r = 0$$ and 3.8 for $$r \le 1$$:

- Divider before $$\hat\nu_1$$ ($$r = 0$$): we add up both scores. $$LR = -600\,[\ln 0.9629 + \ln 0.9965] \approx 24.8$$. Above 15.5, so a real spread is hiding. Move the divider down.
- Divider after $$\hat\nu_1$$ ($$r \le 1$$): only the second score is left. $$LR = -600\,\ln 0.9965 \approx 2.1$$. Below 3.8, so only noise is left. Stop.
- Result: $$r = 1$$. One spread, with the weights of the eigenvector of $$\hat\nu_1$$. That is the spread we would trade.

**One check before trading.** The score has no sign, so a spread that runs away from home scores high too. So make sure that the pull $$\gamma_1 = \mathbf{w}^\top\mathbf{a}$$ from (37) is negative. Here it is −0.06, so the spread comes home.

And the other two columns of [Figure 11](#figure-11)? The test finds the right $$r$$ in all three. Three points for Johansen:

{% details Code: the trace test for the three columns of Figure 11 %}

```python
def trace_LR(scores, T, r):
    """(39): the scores after the first r, added up and scaled by T."""
    return -T * np.log(1 - np.asarray(scores)[r:]).sum()

line = coint_johansen(pair, det_order=0, k_ar_diff=1).cvt[:, 1]     # 5%
print("Figure 11        LR(0)   LR(1)   found")
for column, P in zip(("left", "middle", "right"), worlds):
    scores = eigh(*johansen_matrices(P))[0][::-1]    # highest first
    LR = [trace_LR(scores, len(P) - 1, r) for r in (0, 1)]
    found = next((r for r in (0, 1) if LR[r] < line[r]), 2)
    print(f"{column + ' column':13s}{LR[0]:9.1f}{LR[1]:8.1f}   r = {found}")
print(f"{'5% line':13s}{line[0]:9.1f}{line[1]:8.1f}")
```

{% enddetails %}

```text
Figure 11        LR(0)   LR(1)   found
left column        8.2     1.1   r = 0
middle column     24.8     2.1   r = 1
right column      34.9    11.4   r = 2
5% line           15.5     3.8
```

And where did the boring case go? It is still there. For the first test it is $$r = 0$$: $$n$$ random walks without a recipe, as in the left column of [Figure 11](#figure-11). As in the DF test, we simulate them many times, run the whole recipe search each time and write down $$LR$$. The 95% quantile of this pile is the 5% line. Only the side is different:

- **ADF** uses the pile of the t-value $$\tau$$. A real pull pushes $$\tau$$ far to the left, so we reject the boring case *below* the line.
- **Johansen** uses the pile of $$LR$$. A real spread pushes $$LR$$ far to the right, so we reject the boring case *above* the line.

**The trick in short.** Random walks only get small scores ($$R^2$$), so the sum of their scores is small too. If the sum for our prices is much larger (above the 5% line), at least one recipe has a score that is too high for luck. The scores are ranked, so we move the divider down one step and test again. That way we not only reject the random walk, we also learn the number of independent recipes.

Some small print (added here, it is not in the paper): the published lines, 3.8, 15.5 and 29.8 for one, two and three scores below the divider, are for walks **with a drift**, like prices in a rising market. For walks without a drift, a simulation gives about 8.2, 18 and 32. Judged by the published lines, about 30%, 11% and 8% of those walks pass, not 5%. So 3.8 is much too easy: with new random kicks, the middle column of [Figure 11](#figure-11) would get $$r = 2$$ in about 30% of the runs too. Without a clear drift, take 8.2. It is the square of −2.86, the DF line with the constant $$a$$.

{% details Code: our own lines, with and without a drift %}

```python
rng = np.random.default_rng(7)
for coins_n, line in [(1, 3.8), (2, 15.5), (3, 29.8)]:
    for drift in (1, 0):
        LR = np.empty(5000)
        for i in range(5000):                         # the four steps again
            P = np.cumsum(rng.normal(drift, 1, (500, coins_n)), axis=0)
            LR[i] = trace_LR(eigh(*johansen_matrices(P))[0], 499, 0)
        print(f"walks {coins_n}, drift {drift}:"
              f"  our 5% line {np.quantile(LR, 0.95):4.1f},"
              f"  above {line}: {np.mean(LR > line):.0%}")
```

```text
walks 1, drift 1:  our 5% line  4.0,  above 3.8: 6%
walks 1, drift 0:  our 5% line  8.2,  above 3.8: 30%
walks 2, drift 1:  our 5% line 15.5,  above 15.5: 5%
walks 2, drift 0:  our 5% line 17.9,  above 15.5: 11%
walks 3, drift 1:  our 5% line 29.4,  above 29.8: 4%
walks 3, drift 0:  our 5% line 31.6,  above 29.8: 8%
```

{% enddetails %}

**A word of caution.** The more weights we fit, the easier it is for pure luck to make a spread look stationary. It is the Engle-Granger lesson again: with 3 coins instead of 2, the EG 5% line moves from −3.34 to −3.74. Johansen's lines already allow for fitting $$\mathbf{w}$$. But they do not allow for the search on top: the paper tries many baskets every week and keeps the best one.

**On the real coins:** BTC, ETH and SOL together, all 8,784 hours of 2024. We allow for one past move, as in ADF. The software first takes it out of the spread and of the next moves, and then the score is the same $$R^2$$.

{% details Code: Johansen on the real coins %}

```python
real = coint_johansen(prices.values, det_order=0, k_ar_diff=1)
print("scores:    ", *[f"{score:.5f}" for score in real.eig])
print("LR:        ", *real.lr1.round(1))
print("5% lines:  ", *real.cvt[:, 1].round(1))
```

{% enddetails %}

```text
scores:     0.00129 0.00060 0.00002
LR:         16.8 5.5 0.2
5% lines:   29.8 15.5 3.8
```

The first $$LR$$ is already below its line, so $$r = 0$$: no stationary spread among the three coins in 2024. That is not what a trader hopes for, but at least it agrees with Engle-Granger.

## How fast does it come back? The half-life {#how-fast-does-it-come-back-the-half-life}

(In the paper: §5.2.)

Say a spread has passed the tests, so we trust that it comes back. But how fast? A spread that needs a year is no use to someone who trades it for one week. The answer is one number, the **half-life**: the time a gap needs to shrink by half. The paper uses it twice, to pick the spread that comes back fastest and to set the window of the z-score.

### Half-life from the DF regression

**The idea:** we have it already! The slope that DF tests is also the speed of the return. At each step the spread keeps the same fraction of its gap, so the gap decays exponentially, like a radioactive sample.

Run the DF regression again, this time with a constant:

$$
\Delta S_t = a + b\,S_{t-1} + \varepsilon_t \qquad (40)
$$

The slope $$b$$ is our old pull $$\gamma_1$$ of (5), and it is negative for a spread that comes back. The constant $$a$$ allows the spread's level to be somewhere other than 0. That level is $$\mu = -a/b$$, where $$\Delta S_t = 0$$ on average. Think of it as home, and of the gap $$S_t - \mu$$ as the distance from home. Then (40) reads $$\mathbb{E}[S_t - \mu] = (1 + b)(S_{t-1} - \mu)$$: each step keeps a fraction $$1 + b$$ of the gap. After $$k$$ steps:

$$
\mathbb{E}[S_{t+k} - \mu] = (1 + b)^k\,(S_t - \mu) \qquad (41)
$$

Let's try $$1 + b = 0.97$$ and a gap of 10:

**Table 10.** How a gap of 10 closes when $$1 + b = 0.97$$.
{: .table-caption #table-10}

| Steps $$k$$ | 0 | 1 | 10 | 23 | 46 |
|---|---|---|---|---|---|
| Expected gap | 10 | 9.7 | 7.4 | **5.0** | 2.5 |

The gap halves after about 23 steps, and halves again after 23 more. To get this number for any $$b$$, set $$(1 + b)^k = 1/2$$ and solve for $$k$$. That is the half-life in steps:

$$
k_{1/2} = \frac{-\ln 2}{\ln(1 + b)} \approx \frac{\ln 2}{\lvert b\rvert} \qquad (42)
$$

The shortcut $$\ln 2/\lvert b\rvert$$ is fine when the pull per step is small, and on minute data it always is:

**Table 11.** Half-life in steps: the exact formula and the shortcut in (42).
{: .table-caption #table-11}

| $$1 + b$$ | 0.5 | 0.9 | 0.99 | 0.999 |
|---|---|---|---|---|
| Exact $$-\ln 2/\ln(1+b)$$ | 1.00 | 6.58 | 68.97 | 692.8 |
| Shortcut $$\ln 2/\lvert b\rvert$$ | 1.39 | 6.93 | 69.31 | 693.1 |

Let's put 5,000 spreads at 10, let them go, and follow their average:

<figure id="figure-13">
  <img src="/assets/img/pairs-trading/gap-halves.png" width="1298" height="796" loading="lazy" alt="Twelve single simulated spreads that start at 10 and scatter widely between minus 11 and 12, and the average of 5,000 spreads, which decays smoothly. Orange dots mark the average after each half-life of 23 steps: 10, 5, 2.5 and 1.25. The dotted formula 41 lies on the average.">
  <figcaption><strong>Figure 13.</strong> Simulated, with 1 + b = 0.97. A single spread is noisy. The average follows (41): 10, 5, 2.5, 1.25. Each halving takes the same 23 steps.</figcaption>
</figure>

{% details Code: watch a gap close %}

```python
b = -0.03
kicks = np.random.default_rng(10).normal(0, 1, (5000, 150))
paths = ar1(1 + b, kicks, S0=10)                     # all start at 10
average = paths.mean(axis=0)

# --- plot
k = np.arange(151)
marks = np.array([0, 23, 46, 69])                    # one half-life is 23
fig, ax = plt.subplots(figsize=(7.4, 3.8))
ax.axhline(0, color=LIGHT, lw=0.9)
ax.plot(paths[:12].T, color="#cfcfcf", lw=0.7)
ax.plot([], [], color="#cfcfcf", label="12 single spreads")
ax.plot(k, average, color=BLUE, lw=3, label="average of 5,000")
ax.plot(k, 10 * (1 + b)**k, color=INK, lw=1.3, ls=":", label="formula (41)")
ax.plot(marks, average[marks], "o", color=ORANGE, ms=8,
        label="each half-life", **RING)
for x, text in zip(marks, ("10", "5", "2.5", "1.25")):
    write(ax, x, average[x], text, dy=11, fontsize=11)
ax.legend(loc="upper right", ncol=2, columnspacing=1.4)
ax.set_xticks(range(0, 151, 23))
ax.set_xlim(0, 150)
ax.set_ylim(-11, 19)
dress(ax, "Every half-life, the average gap halves", "steps",
      "gap from the level",
      "Simulated: 1 + b = 0.97, kicks with standard deviation 1")
plt.show()
```

{% enddetails %}

**How many half-lives does the test need?** The DF test can only notice a pull by watching the spread come back, again and again. What counts is how many half-lives fit in the sample. With only a few of them, the spread comes back a handful of times, and a random walk also does that by luck. This is the secret behind [Figure 5](#figure-5).

The size of the t-value shows it. From the DF section we have

$$
\tau = \frac{\hat b}{SE},\qquad SE = \frac{\sigma}{\sqrt{\sum_t S_{t-1}^2}} \qquad (43)
$$

$$\tau$$ is large when the spread spends a lot of time away from 0. We need the size of $$\sum_t S_{t-1}^2$$, and that takes three small steps.

**First, the variance of a stationary spread.** Measure the spread from its level, so its mean is 0, and take the variance of both sides of $$S_t = \phi_1 S_{t-1} + \varepsilon_t$$. The kick $$\varepsilon_t$$ is brand new, so it knows nothing about $$S_{t-1}$$, and independent variances simply add:

$$
\operatorname{Var}(S_t) = \phi_1^2\,\operatorname{Var}(S_{t-1}) + \sigma^2 \qquad (44)
$$

Picture a leaky bucket. The leak is the pull: only a fraction $$\phi_1^2$$ of the old variance survives each step. The tap is the kick: it adds $$+\sigma^2$$ at each step. After a while the leak and the tap cancel, and the water level stays put. That is a stationary spread, and its variance $$V$$ is the same at $$t$$ and $$t - 1$$:

$$
V = \phi_1^2\,V + \sigma^2
\quad\Rightarrow\quad
V = \frac{\sigma^2}{1 - \phi_1^2} \qquad (45)
$$

**Second, make it simple for a weak pull.** Factor $$1 - \phi_1^2 = (1 - \phi_1)(1 + \phi_1)$$. Here $$1 - \phi_1 = \lvert b\rvert$$, and $$1 + \phi_1 \approx 2$$ when $$\phi_1$$ is close to 1:

$$
V \approx \frac{\sigma^2}{2\lvert b\rvert} \qquad (46)
$$

The weaker the pull, the farther the spread wanders. As $$b \to 0$$, $$V \to \infty$$: no pull, and the walk goes wherever it wants.

**Third, from the variance to the sum.** The law of large numbers says: average many draws of a random quantity, and you come close to its expected value. Here each $$S_{t-1}^2$$ has expected value $$V$$, so the average $$\frac1n\sum_t S_{t-1}^2$$ comes close to $$V$$, and the sum comes close to $$nV$$. There is one small catch. Neighbouring values of $$S$$ are not independent, because today's spread is mostly yesterday's. The average still settles at $$V$$, just more slowly. It needs many half-lives, not just many steps.

$$
\sum_t S_{t-1}^2 \approx n\,V \approx \frac{n\,\sigma^2}{2\lvert b\rvert} \qquad (47)
$$

**Put it together,** and the kick size $$\sigma$$ politely cancels:

$$
\begin{gathered}
\tau \approx b\,\sqrt{\frac{n}{2\lvert b\rvert}} = -\sqrt{\frac{n\,\lvert b\rvert}{2}} \\
\approx -\sqrt{\frac{\ln 2}{2}\cdot\frac{n}{k_{1/2}}}
\approx -0.59\,\sqrt{\text{half-lives in the sample}} \qquad (48)
\end{gathered}
$$

**In code:** how fast does the average of $$S^2$$ settle at $$V$$, and what $$\tau$$ does $$nV$$ give?

{% details Code: how fast the average settles %}

```python
phi, n = 0.97, 500
V = 1 / (1 - phi**2)                                 # (45), kicks of size 1
S = ar1(phi, np.random.default_rng(13).normal(0, 1, 300_000))
print(f"V = {V:.1f}, average of S^2 over the first")
for steps in (100, 1000, 10_000, 300_000):
    print(f"{steps:7,} steps:  {np.mean(S[:steps]**2):.1f}")
SE = 1 / np.sqrt(n * V)                              # (43) with (47)
print(f"tau = b / SE = {(phi - 1) / SE:.2f}")
```

{% enddetails %}

```text
V = 16.9, average of S^2 over the first
    100 steps:  19.0
  1,000 steps:  11.8
 10,000 steps:  16.8
300,000 steps:  17.0
tau = b / SE = -2.76
```

Slowly indeed. In this run the average is still 30% too low after 1,000 steps, which is 44 half-lives. But the formula does its job: with $$nV$$ in place of the sum, $$\tau = -2.76$$, and the simulated median in [Table 12](#table-12) is −2.8.

**How to read [Table 12](#table-12).** This one may need a second look. The catch rate comes from comparing the typical $$\tau$$ with the DF 1% line, $$-2.58$$ (99% confidence, from [Table 3](#table-3)). Each sample's $$\tau$$ scatters around the typical value, because the kicks are random. When the typical $$\tau$$ sits right on the line, about half the samples cross it. The further past the line, the closer the catch rate is to 100%. The further short of it, the closer to 0%.

Here is the formula against the simulation of [Figure 5](#figure-5) ($$n = 500$$):

**Table 12.** Formula (48) against the simulation: half-lives in the sample, typical $$\tau$$ and catch rate.
{: .table-caption #table-12}

| $$\phi_1$$ | Half-life $$k_{1/2}$$ | Half-lives in 500 steps | $$\tau$$ by formula | Median $$\tau$$, simulated | DF says stationary (1% level) |
|---|---|---|---|---|---|
| 1 (random walk) | ∞ | 0 | 0 | −0.5 | 1% |
| 0.99 | 69 | 7 | −1.6 | −1.7 | 8% |
| 0.97 | 23 | 22 | −2.7 | −2.8 | 67% |
| 0.95 | 13.5 | 37 | −3.6 | −3.6 | 99% |

Why bother with a formula when we can simulate? Because it also works for cases that nobody simulated: other pairs, windows and bar sizes. Count the half-lives, get the typical $$\tau$$, and compare it with the line. The typical $$\tau$$ reaches the 1% line (−2.58) when $$0.59\sqrt{\text{half-lives}} = 2.58$$, at about 19 half-lives, where we catch about half of the real spreads. So a pair needs **about 20 half-lives** in the formation window to have a fair chance, and more to be caught almost always.

That was for a given spread. A pair that we fit ourselves has to beat the stricter Engle-Granger line, −3.90 at 1%, and $$0.59\sqrt{\text{half-lives}} = 3.90$$ gives about 44 half-lives. Fitting also makes a real spread look a little tidier, which helps, so the true number is somewhat lower. Roughly, a fitted pair needs about twice as many half-lives, around 40.

Is the paper's window long enough? It is 3 months, about 2160 h. A 23 h half-life fits in about 94 times and is easy to detect. A one-week half-life fits in about 13 times and is often missed. And no, shorter bars do not help. What counts is the number of half-lives, not the number of bars.

**Let's put the formula to the test.** Take samples of 250, 1,000 and 4,000 steps, with pulls chosen so that 4 to 70 half-lives fit in. Test each spread as it is. Then hide it inside a pair, fit $$\beta$$, and test again:

<figure id="figure-14">
  <img src="/assets/img/pairs-trading/half-lives.png" width="1241" height="811" loading="lazy" alt="Two panels against the number of half-lives in the sample, from 4 to 70. Left: the median tau falls from minus 1.4 to minus 5 along formula 48, and the markers for 250, 1,000 and 4,000 steps lie on top of each other. Right: the share of real spreads that pass at the 1 percent level. A given spread reaches 50 percent at 18 half-lives, a fitted pair at 36.">
  <figcaption><strong>Figure 14.</strong> Simulated. Each marker shape is a different sample length, and the three shapes lie on top of each other. Only the number of half-lives counts. (a) The median τ follows (48). (b) A given spread is caught half the time at 18 half-lives. A fitted pair needs 36, because its line is stricter.</figcaption>
</figure>

{% details Code: test the formula on many samples %}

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

# --- plot
fig, (left, right) = plt.subplots(1, 2, figsize=(7.4, 3.9),
                                  gridspec_kw={"wspace": 0.22})
for n, marker, ms in [(250, "o", 9.5), (1000, "s", 6.2), (4000, "^", 3.8)]:
    r = power[power["n"] == n].set_index("halves")
    hollow = dict(marker=marker, ms=ms, mfc="none", mew=1.2, ls="")
    left.plot(r["tau"], color=BLUE, label=f"{n:,} steps", **hollow)
    right.plot(r["given"], color=BLUE, **hollow)
    right.plot(r["fitted"], color=ORANGE, **hollow)

x = np.linspace(2, 73, 300)
left.plot(x, -0.59 * np.sqrt(x), color=INK, lw=1.3, label="formula (48)")
right.axhline(0.5, color=GREY, lw=1.2, ls="--")
for case, color, text, dx, dy in [("given", BLUE, "spread given", -20, 8),
                                  ("fitted", ORANGE, "pair fitted", 7, -8)]:
    right.plot(caught[case], color=color, lw=1.6, label=text)
    half = np.interp(0.5, caught[case], caught.index)
    right.plot(half, 0.5, "o", color=INK, ms=7, **RING)
    write(right, half, 0.5, f"{half:.0f}", dx, dy, fontsize=11)

left.legend(loc="upper right")
right.legend(loc="lower right")
right.set_yticks([0, 0.25, 0.5, 0.75, 1])
right.yaxis.set_major_formatter("{x:.0%}")
dress(left, r"(a) Median $\tau$", "half-lives in the sample",
      note="Simulated: 1,500 spreads for each marker")
dress(right, "(b) Real spreads that pass at 1%", "half-lives in the sample")
plt.show()
```

{% enddetails %}

In practice: three months are 2,160 hours. If 36 half-lives must fit in, the half-life is at most 60 hours. Slower pairs are missed more often than not, even when their pull is real.

### The continuous-time version (OU)

**Wait, don't we have the half-life already?** Yes, from the DF slope $$b$$ and (42). Then why does the paper bring in one more model, with a fancy name (Ornstein-Uhlenbeck, OU for short) and a stochastic differential equation? Because OU gives us three things the strategy uses:

1. **A speed that does not depend on the bar size.** The slope $$b$$ is a pull per bar, so the same spread gives a different $$b$$ on 1-minute bars than on 1-hour bars. The OU speed $$\theta$$ is a pull per unit of time, so half-lives can be compared in hours, whatever the bars. (It is not the $$\theta$$ of the ESTAR switch (24). Greek letters must be expensive, because everybody reuses them.)
2. **The width of the spread**, $$\sigma/\sqrt{2\theta}$$: how far the spread typically strays from its level. The z-score in the trading strategy measures the spread in units of this width.
3. **The paper's language.** The paper states the model as an OU process and sets the z-score window from $$\theta$$, (79)–(80).

There is also a selfish reason: it is a nice way to learn some stochastic calculus. So we do the full derivation, step by step. If you only want to remember two results, take the half-life (60) and the width (64).

The first point first. Take a spread whose gap closes 3% per hour:

**Table 13.** The same spread on hourly and on 1-minute bars.
{: .table-caption #table-13}

| Bar size | Pull per bar $$b$$ | Half-life in bars | Half-life in time |
|---|---|---|---|
| 1 hour | −0.03 | 23 | 23 h |
| 1 minute | −0.0005 | 1386 | 23 h |

Per bar, the two rows look very different. Per unit of time, the pull is the same, $$\theta = -b/\Delta t = 0.03\ \text{h}^{-1}$$. The paper writes the model with this $$\theta$$, as an OU process:

$$
dS_t = \theta(\mu - S_t)\,dt + \sigma\,dW_t,\qquad \theta > 0 \qquad (49)
$$

Don't panic. Read it as a rule for one short bar $$\Delta t$$:

$$
\begin{gathered}
\Delta S = \underbrace{\theta\,(\mu - S)\,\Delta t}_{\text{pull toward }\mu} \\
+ \underbrace{\text{kick of size } \sigma\sqrt{\Delta t}}_{\text{noise}} \qquad (50)
\end{gathered}
$$

**The pull part** is our regression (40) in a nicer suit: $$\theta\mu\,\Delta t - \theta\Delta t\,S = a + b\,S$$ gives $$b = -\theta\,\Delta t$$ and $$a = \theta\mu\,\Delta t$$. The two models are the same. OU only writes the per-bar numbers as a rate times $$\Delta t$$.

**In code:** one spread, simulated minute by minute for a year with $$\theta = 0.03$$ per hour, then fitted on four bar sizes.

{% details Code: one spread on four bar sizes %}

```python
theta, dt = 0.03, 1 / 60                             # per hour, one minute
kicks = np.sqrt(dt) * np.random.default_rng(3).normal(0, 1, 365 * 24 * 60)
S = ar1(1 - theta * dt, kicks)                       # (50) for one year

for minutes in (1, 10, 60, 240):
    bars, hours = S[::minutes], minutes / 60
    b = np.polyfit(bars[:-1], np.diff(bars), 1)[0]   # the slope of (40)
    print(f"{minutes:3} min bars:  b = {b:8.5f}   theta = {-b / hours:.3f}"
          f"   half-life {np.log(2) / -b * hours:.1f} h")
```

{% enddetails %}

```text
  1 min bars:  b = -0.00052   theta = 0.031   half-life 22.1 h
 10 min bars:  b = -0.00518   theta = 0.031   half-life 22.3 h
 60 min bars:  b = -0.03064   theta = 0.031   half-life 22.6 h
240 min bars:  b = -0.11207   theta = 0.028   half-life 24.7 h
```

$$b$$ changes with the bars. $$\theta$$ and the half-life in hours hardly do. The step at 240 minutes comes from the shortcut $$\theta \approx -b/\Delta t$$, which gets worse for long bars. The exact link is in (67).

**The kick part: the Wiener process.** Why $$\sqrt{\Delta t}$$ and not $$\Delta t$$? Because independent kicks add their variances, not their sizes. Slice one hour into 60 one-minute kicks of size $$s$$. The hourly variance is $$60\,s^2$$, so the hourly size is $$\sqrt{60}\,s$$. Try it yourself: take 60 random steps, and you typically end up only about 8 steps from where you started.

But is the square root really the only choice? Suppose one kick over a step $$\Delta t$$ has size $$\Delta t^{\,q}$$. Over a time $$T$$ there are $$T/\Delta t$$ independent kicks, and their variances add:

$$
\operatorname{Var}\Big(\sum_{k=1}^{T/\Delta t}\Delta W_k\Big) = \frac{T}{\Delta t}\,\Delta t^{\,2q} = T\,\Delta t^{\,2q-1}
\;\xrightarrow{\ \Delta t\to 0\ }\;
\begin{cases}
0, & q > \tfrac12 \\
T, & q = \tfrac12 \\
\infty, & q < \tfrac12
\end{cases} \qquad (51)
$$

Only $$q = 1/2$$ keeps a finite, non-zero randomness as the bars shrink. The running sum of such kicks is the **Wiener process** $$W_t$$. Physicists know it as Brownian motion, with the diffusion law $$\langle x^2\rangle \propto t$$. It starts at $$W_0 = 0$$, its increments over separate intervals are independent, and $$W_t - W_s \sim \mathcal N(0,\ t - s)$$. And $$\sigma$$ is the kick size per $$\sqrt{\text{unit time}}$$.

**In code:** cut one hour into 10, 100 and 1,000 bars, add up the kicks, and measure the variance of the sum.

{% details Code: three ways to scale the kicks %}

```python
rng = np.random.default_rng(16)
print("bars    ", *[f"{bars:7}" for bars in (10, 100, 1000)])
for q in (1, 0.5, 0.25):
    var = []
    for bars in (10, 100, 1000):
        kicks = (1 / bars)**q * rng.normal(0, 1, (4000, bars))
        var.append(kicks.sum(axis=1).var())          # (51) with T = 1
    print(f"q = {q:<4}", *[f"{v:7.3f}" for v in var])
```

{% enddetails %}

```text
bars          10     100    1000
q = 1      0.095   0.010   0.001
q = 0.5    0.972   0.987   1.013
q = 0.25   3.161   9.685  32.052
```

With $$q = 1$$ the randomness dies out. With $$q = 1/4$$ it explodes. With $$q = 1/2$$ it stays at 1. Goldilocks would take the last one.

**Why does (49) say $$dW_t$$, and not $$dW_t/dt$$?** Because $$W$$ has no slope. Over a small step its slope is $$\Delta W/\Delta t \sim \Delta t^{-1/2}$$, which blows up as $$\Delta t \to 0$$. So $$W_t$$ has no derivative, and (49) is shorthand for an integral equation:

$$
S_T = S_s + \int_s^T \theta(\mu - S_u)\,du + \sigma\int_s^T dW_u \qquad (52)
$$

Zoom into a smooth curve, and it becomes a straight line. Zoom into $$W$$, and it stays just as jagged, like a coastline:

<figure id="figure-15">
  <img src="/assets/img/pairs-trading/zoom.png" width="1228" height="678" loading="lazy" alt="Six panels. Top row: a smooth curve, which becomes a straight line when zoomed in 30 and 1,000 times. Bottom row: a Wiener process, which looks equally jagged at every zoom.">
  <figcaption><strong>Figure 15.</strong> Simulated. Zoomed in, the smooth curve is a straight line, and that line is its slope. W looks just as jagged at every zoom, so it has no slope anywhere.</figcaption>
</figure>

{% details Code: zoom into W %}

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

# --- plot
fig, axs = plt.subplots(2, 3, figsize=(7.4, 3.6),
                        gridspec_kw={"wspace": 0.08, "hspace": 0.12})
for i, zoom in enumerate((1, 30, 1000)):
    size = steps // zoom
    part = slice(0, size, size // 1000)              # about 1,000 points
    axs[0, i].plot(time[part], smooth[part], color=ORANGE, lw=1.8)
    axs[1, i].plot(time[part], W[part], color=BLUE, lw=0.9)
for ax in axs.flat:
    ax.set_xticks([])
    ax.set_yticks([])
dress(axs[0, 0], "the whole interval", y="smooth curve",
      note="Simulated: 1,000,000 kicks in one unit of time")
dress(axs[0, 1], "zoomed in 30 times")
dress(axs[0, 2], "zoomed in 1,000 times")
dress(axs[1, 0], y=r"Wiener process $W$")
plt.show()
```

{% enddetails %}

```text
typical slope over a step of 0.1, 0.001 and 0.00001
smooth curve     3.3     3.0     3.0
W                3.0    24.7   250.9
```

Make the steps 100 times shorter, and the typical slope of $$W$$ gets about 10 times larger. There is our $$\Delta t^{-1/2}$$.

What is an integral against $$dW$$, then? It is called an **Itô integral**, the limit of sums $$\sum_k f(t_k)\,(W_{t_{k+1}} - W_{t_k})$$. There is one strict rule: the function $$f$$ is taken at the *start* of each step. It may use the past, but it may never peek at the kick that comes next.

**In code:** and what if we do peek? Take $$f = W$$ itself, once just before each kick and once just after it.

{% details Code: choose before the kick, or after it %}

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

{% enddetails %}

```text
average over 20,000 hours
f before the kick:  -0.01
f after the kick:   +0.99
sum of (dW)^2:      +1.00 (+- 0.05)
```

The two answers differ by $$\sum(\Delta W)^2 = 1$$, the length of the hour. Now read it as trading: $$f$$ is our position and $$\Delta W$$ is the price move. If we choose the position before the move, we earn 0 on average. If we choose it after the move, we earn money from pure noise. What a strategy! Sadly it has a name, **look-ahead bias**, and it is a classic way to fool yourself in a backtest.

**First a warm-up, without noise.** This is only a worked example, to remind us how the method (the integrating factor) goes on an easier equation. Drop the kick from (49). What remains is an ordinary differential equation, like an RC circuit discharging toward a voltage $$\mu$$:

$$
\frac{dS}{dt} = \theta(\mu - S) \qquad (53)
$$

Multiply by $$e^{\theta t}$$. The left side then folds into one derivative, and the $$S$$ terms cancel:

$$
\frac{d}{dt}\big(e^{\theta t}S\big) = e^{\theta t}\frac{dS}{dt} + \theta e^{\theta t}S = \theta\mu\,e^{\theta t} \qquad (54)
$$

Integrate, and we are done:

$$
S_t = \mu + (S_0 - \mu)\,e^{-\theta t} \qquad (55)
$$

The gap decays exponentially. Nice and quiet. Now the same method on the real equation, with the kicks switched back on.

**Now for real: solving (49).** Multiply by $$e^{\theta t}$$ again. But careful, with noise we must first check the product rule. In discrete steps, the change of a product is exact: $$\Delta(XY) = X\,\Delta Y + Y\,\Delta X + \Delta X\,\Delta Y$$. In school we throw away the last term, because it is a product of two tiny things. With noise, that can go wrong. $$(dW)^2 = dt$$, so a product of two kicks is as large as a $$dt$$ term, while $$dt\,dW$$ and $$(dt)^2$$ are negligible. Itô's product rule keeps it: $$d(XY) = X\,dY + Y\,dX + dX\,dY$$, and $$dX\,dY$$ survives only when both factors carry a $$dW$$.

**In code:** add up both kinds of products over one hour. Here $$X = e^{\theta t}$$ is smooth.

{% details Code: products of small changes %}

```python
rng = np.random.default_rng(28)
for bars in (10, 1000, 100_000):
    dW = rng.normal(0, 1, bars) / np.sqrt(bars)      # one hour of kicks
    dX = np.diff(np.exp(0.03 * np.linspace(0, 1, bars + 1)))  # smooth
    print(f"{bars:7,} bars:  sum of dX dW {abs(np.sum(dX * dW)):.4f}"
          f"   sum of dW dW {np.sum(dW * dW):.4f}")
```

{% enddetails %}

```text
     10 bars:  sum of dX dW 0.0018   sum of dW dW 0.4523
  1,000 bars:  sum of dX dW 0.0000   sum of dW dW 0.9850
100,000 bars:  sum of dX dW 0.0000   sum of dW dW 0.9898
```

With a smooth factor the extra term vanishes. With two random factors it stays near 1 and refuses to go away. That is $$(dW)^2 = dt$$.

In our case, $$X = e^{\theta t}$$ and $$Y = S_t$$, with

$$
dX = \theta e^{\theta t}\,dt,\qquad dY = \theta(\mu - S_t)\,dt + \sigma\,dW_t \qquad (56)
$$

$$X$$ has no $$dW$$, so $$dX\,dY$$ contains only $$dt\,dt$$ and $$dt\,dW$$, and it is 0 after all. The other two terms give

$$
\begin{gathered}
d\big(e^{\theta t}S_t\big) = e^{\theta t}\,dS_t + \theta e^{\theta t}S_t\,dt \\
= \theta\mu\,e^{\theta t}\,dt + \sigma e^{\theta t}\,dW_t \qquad (57)
\end{gathered}
$$

It is the warm-up plus one kick term. The $$S_t$$ terms cancel, which is the whole point of the factor. Integrate from $$s$$ to $$T$$ and divide by $$e^{\theta T}$$:

$$
\begin{gathered}
S_T = e^{-\theta(T-s)}S_s + \mu\big(1 - e^{-\theta(T-s)}\big) \\
+ \sigma\int_s^T e^{-\theta(T-u)}\,dW_u \qquad (58)
\end{gathered}
$$

In plain words: the first two terms are the old gap on its way home to $$\mu$$. The last term is the sum of all kicks since $$s$$, each one faded by $$e^{-\theta(T-u)}$$. A spread has a short memory, so old kicks are mostly forgotten.

Let's use the same kicks in two ways, bar by bar with (50), and in one jump with (58):

<figure id="figure-16">
  <img src="/assets/img/pairs-trading/two-ways.png" width="1279" height="781" loading="lazy" alt="A simulated spread over 150 hours that starts at 25, far above its level of 10. A blue line is computed bar by bar. Orange dots, computed in one jump every 6 hours, all lie on the line. A dashed curve shows the smooth decay toward 10 without kicks.">
  <figcaption><strong>Figure 16.</strong> Simulated. The dots land on the line. So the spread is the path without kicks, plus every kick faded by its age. A kick from 23 hours ago counts half. A kick from last week is almost forgotten.</figcaption>
</figure>

{% details Code: bar by bar, and in one jump %}

```python
theta, mu, S0, dt = 0.03, 10.0, 25.0, 1 / 60
t = np.arange(150 * 60 + 1) * dt                     # 150 hours of minutes
kicks = np.sqrt(dt) * np.random.default_rng(19).normal(0, 1, len(t) - 1)

S = np.empty(len(t))                                 # way 1: bar by bar
S[0] = S0
for i in range(len(kicks)):
    S[i+1] = S[i] + theta * (mu - S[i]) * dt + kicks[i]            # (50)

def jump_to(T):                                      # way 2: one jump
    past = t[1:] <= T + 1e-9
    fade = np.exp(-theta * (T - t[1:][past]))        # old kicks count less
    old = np.exp(-theta * T)
    return old * S0 + mu * (1 - old) + np.sum(fade * kicks[past])  # (58)

hours = np.arange(0, 151, 6)
jumps = [jump_to(T) for T in hours]

# --- plot
fig, ax = plt.subplots(figsize=(7.4, 3.7))
ax.axhline(mu, color=LIGHT, lw=1.1)
ax.plot(t, S, color=BLUE, lw=1.1, label="bar by bar, (50)")
ax.plot(t, mu + (S0 - mu) * np.exp(-theta * t), color=INK, lw=1.4, ls="--",
        label="without kicks, (55)")
ax.plot(hours, jumps, "o", color=ORANGE, ms=6.5, label="one jump, (58)",
        **RING)
ax.legend(loc="upper right")
write(ax, 150, mu, r"level $\mu$", dx=0, dy=8, ha="right", color=GREY)
ax.set_xlim(0, 151)
dress(ax, "The same spread, computed in two ways", "hours", r"$S_t$",
      r"Simulated: $\theta$ = 0.03 per hour, $\mu$ = 10, $\sigma$ = 1,"
      " one-minute bars")
plt.show()
```

{% enddetails %}

**Result one: the half-life.** Each kick has mean 0, and its weight is known before it happens, so the $$dW$$ integral has mean 0. With $$s = 0$$ and $$T = t$$:

$$
\mathbb{E}[S_t - \mu] = (S_0 - \mu)\,e^{-\theta t} \qquad (59)
$$

The bars of (41) say the same thing. The gap keeps a fraction $$1 + b = 1 - \theta\Delta t$$ per bar, there are $$t/\Delta t$$ bars in a time $$t$$, and $$(1 - \theta\Delta t)^{t/\Delta t} \to e^{-\theta t}$$ as $$\Delta t \to 0$$. (It is the limit of compound interest, only that here we lose.) Now set $$e^{-\theta t} = \tfrac12$$:

$$
t_{1/2} = \frac{\ln 2}{\theta} \qquad (60)
$$

This is the half-life of (42), in time instead of bars: $$t_{1/2} = k_{1/2}\,\Delta t$$.

**Result two: the width.** The kicks push the spread apart, and the pull squeezes it back. They balance at a steady width. To find it, follow the variance through one bar. Measure the spread from its level ($$\mu = 0$$). By (50), the pull shrinks the old gap, and a new kick is added:

$$
S_{\text{new}} = (1 - \theta\Delta t)\,S_{\text{old}} + \text{kick},\qquad \operatorname{Var}(\text{kick}) = \sigma^2\Delta t \qquad (61)
$$

The kick is new, so it knows nothing about $$S_{\text{old}}$$, and the variances add. And a number times a random variable scales its variance by that number squared:

$$
\operatorname{Var}(S_{\text{new}}) = (1 - \theta\Delta t)^2\,\operatorname{Var}(S_{\text{old}}) + \sigma^2\Delta t \qquad (62)
$$

Expand $$(1 - \theta\Delta t)^2 = 1 - 2\theta\Delta t + \theta^2\Delta t^2$$ and drop the last term, which is tiny for a short bar:

$$
\begin{gathered}
\operatorname{Var}(S_{\text{new}}) \approx \operatorname{Var}(S_{\text{old}}) \\
\underbrace{-\;2\theta\Delta t\,\operatorname{Var}(S_{\text{old}})}_{\text{pull removes}} \;\underbrace{+\;\sigma^2\Delta t}_{\text{kick adds}} \qquad (63)
\end{gathered}
$$

Our leaky bucket is back! The kicks pour in a fixed amount each bar, and the pull lets out a fixed share of what is inside. The level rises until the leak equals the inflow, and then the variance stops changing:

$$
\begin{gathered}
\sigma^2\,\Delta t = 2\theta\,\Delta t\,\operatorname{Var} \\
\Rightarrow\ \operatorname{Var} = \frac{\sigma^2}{2\theta}, \\
\text{width} = \frac{\sigma}{\sqrt{2\theta}} \qquad (64)
\end{gathered}
$$

The exact solution gives the same width, and it also shows how the width builds up. The kicks are independent, so their variances add. A kick over $$du$$ has variance $$du$$ and enters with weight $$f(u)$$ (this is called the Itô isometry):

$$
\operatorname{Var}\Big(\int_s^T f(u)\,dW_u\Big) = \int_s^T f(u)^2\,du \qquad (65)
$$

Put in $$f(u) = \sigma e^{-\theta(T-u)}$$:

$$
\begin{gathered}
\operatorname{Var}(S_T \mid S_s) = \sigma^2\int_s^T e^{-2\theta(T-u)}\,du \\
= \frac{\sigma^2}{2\theta}\big(1 - e^{-2\theta(T-s)}\big)\;\xrightarrow{\ T\to\infty\ }\;\frac{\sigma^2}{2\theta} \qquad (66)
\end{gathered}
$$

The variance starts at 0 (at time $$s$$ we know where the spread is), grows, and settles at $$\sigma^2/(2\theta)$$. The width is the typical distance of the spread from home, $$\mu$$. A stronger pull (larger $$\theta$$) makes it narrower, and bigger kicks (larger $$\sigma$$) make it wider. In physics, it is a particle diffusing in a harmonic trap. $$Z^{score}_t$$ in (74) measures everything in units of this width.

A small warning, because they are easy to mix up: the half-life is a *time*, and the width is a *price*.

Let's fill the bucket bar by bar with (62), and compare it with (66) and with 20,000 simulated spreads:

<figure id="figure-17">
  <img src="/assets/img/pairs-trading/leaky-bucket.png" width="1323" height="781" loading="lazy" alt="Two panels over 150 hours. Left: 25 simulated spreads that start at 0, with two blue curves that open up to plus and minus one width, 4.1. Right: the variance. The simulated spreads, the bucket and the exact formula lie on top of each other, rise quickly and level off at 16.7. The variance of a random walk goes straight up and leaves the plot.">
  <figcaption><strong>Figure 17.</strong> Simulated. (a) 25 spreads that start at the level, with one width on each side. (b) The 20,000 spreads, the bucket and the exact formula agree. A random walk has no leak, so its variance never stops growing.</figcaption>
</figure>

{% details Code: fill the leaky bucket %}

```python
theta, dt = 0.03, 0.25                               # quarter-hour bars
t = np.arange(601) * dt
bucket = np.zeros(601)
for i in range(600):                                 # (62): leak, then pour
    bucket[i+1] = (1 - theta * dt)**2 * bucket[i] + dt
exact = (1 - np.exp(-2 * theta * t)) / (2 * theta)   # (66)
width = 1 / np.sqrt(2 * theta)                       # (64)

rng = np.random.default_rng(20)
paths = ar1(1 - theta * dt, np.sqrt(dt) * rng.normal(0, 1, (20_000, 600)))

# --- plot
fig, (left, right) = plt.subplots(1, 2, figsize=(7.4, 3.7),
                                  gridspec_kw={"wspace": 0.22})
left.plot(t, paths[:25].T, color="#cfcfcf", lw=0.6)
box = dict(fc="white", ec="none", alpha=0.85, pad=1)
for sign, text in [(1, "+1 width"), (-1, "−1 width")]:
    left.plot(t, sign * np.sqrt(exact), color=BLUE, lw=2)
    write(left, 148, sign * width, text, dx=0, dy=9 * sign, ha="right",
          bbox=box)
left.set_xlim(0, 150)
left.set_ylim(-14, 14)

right.plot(t, t, color=ORANGE, lw=1.8)               # no leak: t * sigma^2
right.plot(t, paths.var(axis=0), color=BLUE, lw=4, alpha=0.45,
           label="20,000 spreads")
right.plot(t, bucket, color=INK, lw=1.4, ls="--", label="bucket, (62)")
right.plot(t, exact, color=INK, lw=1.4, ls=":", label="exact, (66)")
write(right, 28, 24.6, "random walk,\nno leak", dx=0)
right.legend(loc="lower right")
right.set_xlim(0, 150)
right.set_ylim(0, 27)
dress(left, "(a) 25 spreads", "hours", r"$S_t$",
      r"Simulated: $\theta$ = 0.03 per hour, $\sigma$ = 1, start at the"
      " level")
dress(right, "(b) The variance fills up", "hours")
plt.show()
```

{% enddetails %}

**Back to bars.** Real data come in bars, so take one bar, $$T - s = \Delta t$$, in the exact solution:

$$
\begin{gathered}
S_t = e^{-\theta\Delta t}S_{t-1} + \mu\big(1 - e^{-\theta\Delta t}\big) + \eta_t, \\
\eta_t \sim \mathcal N\Big(0,\ \frac{\sigma^2}{2\theta}\big(1 - e^{-2\theta\Delta t}\big)\Big) \qquad (67)
\end{gathered}
$$

Look who is here: this is exactly the regression (40), with $$1 + b = e^{-\theta\Delta t}$$ and $$a = -\mu b$$. So $$\theta = -\ln(1 + b)/\Delta t$$ exactly, and $$-b/\Delta t$$ is its first-order approximation. Then $$\ln 2/\theta = \Delta t \cdot \big(-\ln 2/\ln(1+b)\big)$$. In other words, the exact half-life in (42) is the exact OU half-life, counted in bars.

**What we really compute.** After all this math, everything comes from one fit of (40), with the first-order forms. The kick in one bar has size $$\sigma\sqrt{\Delta t}$$, and the regression measures it as the residual size $$\hat\sigma_\varepsilon$$:

$$
\begin{gathered}
\hat\theta = -\frac{\hat b}{\Delta t},\quad \hat\mu = -\frac{\hat a}{\hat b}, \\
\hat\sigma = \frac{\hat\sigma_\varepsilon}{\sqrt{\Delta t}},\quad \hat t_{1/2} = \frac{\ln 2}{\hat\theta} \qquad (68)
\end{gathered}
$$

**On real pairs:** one fit gives the half-life, which is a time, and the width, which is a price.

{% details Code: half-life and width of the real pairs %}

```python
def ou_fit(S, dt=1.0):
    """One fit of (40). Return theta, half-life and width, as in (68)."""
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

{% enddetails %}

```text
ETH on BTC:  half-life  931 h,  width 397.0 USDT
SOL on BTC:  half-life  265 h,  width  14.9 USDT
SOL on ETH:  half-life 1091 h,  width  29.8 USDT
```

**A trap: everything has a half-life.** The fit always returns a number, even when there is no pull at all. To see it, fit 500 pairs of unrelated random walks, each 8,784 hours long:

{% details Code: half-lives of unrelated walks %}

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

{% enddetails %}

```text
fake half-lives: middle 809 h, 90% between 311 and 3922 h
```

Two of our real half-lives, 931 and 1,091 hours, sit right in the middle of the fakes. Only SOL on BTC is faster than nearly all of them, and it is the pair that came closest to passing the test. So a half-life means something only after the spread has passed. Test first, then measure.

### An example with numbers

Take one-minute bars, $$\Delta t = 1$$ min, and a fitted slope $$\hat b = -5\times 10^{-4}$$:

$$
\begin{gathered}
\hat\theta = 5\times10^{-4}\ \text{min}^{-1} = 0.03\ \text{h}^{-1}, \\
\hat t_{1/2} = \frac{0.693}{5\times10^{-4}} = 1386\ \text{min} \approx 23.1\ \text{h} \qquad (69)
\end{gathered}
$$

How sure are we about these 23 hours? Not very, and the error is lopsided. If $$\hat b = -(5 \pm 2)\times 10^{-4}$$, then $$\lvert b\rvert = 7\times10^{-4}$$ gives 16.5 h (6.6 h shorter), and $$\lvert b\rvert = 3\times10^{-4}$$ gives 38.5 h (15.4 h longer). Because $$t_{1/2} \propto 1/\lvert b\rvert$$, an error in $$b$$ stretches the half-life more on the slow side. A spread may be much slower than it looks.

Take a spread whose true half-life is 23.1 hours. Measure it 4,000 times on three weeks of hourly bars, and 4,000 times on three months:

<figure id="figure-18">
  <img src="/assets/img/pairs-trading/half-life-error.png" width="1212" height="734" loading="lazy" alt="Two overlapping histograms of 4,000 estimated half-lives, with a dashed line at the true value of 23.1 hours. With 3 weeks of data the pile is wide, peaks near 18 hours and has a long tail to the right. With 3 months it is narrower and peaks near 22 hours. 70 percent of the 3-week estimates and 57 percent of the 3-month estimates are too short.">
  <figcaption><strong>Figure 18.</strong> Simulated. The estimate is rough, and more often too short than too long. With three weeks of data, 7 out of 10 estimates are too short.</figcaption>
</figure>

{% details Code: measure one half-life 4,000 times %}

```python
phi = 0.5 ** (1 / 23.1)                              # the true half-life
rng = np.random.default_rng(24)
estimates = {}
for name, hours in [("3 weeks", 504), ("3 months", 2160)]:
    start = rng.normal(0, 1, 4000) / np.sqrt(1 - phi**2)
    S = ar1(phi, rng.normal(0, 1, (4000, hours)), S0=start)
    b = fit_pair(np.diff(S), S[:, :-1])[1]           # the slope of (40)
    estimates[name] = np.log(2) / -b

# --- plot
bins = np.arange(61)
fig, ax = plt.subplots(figsize=(7.4, 3.4))
for (name, x), color in zip(estimates.items(), (ORANGE, BLUE)):
    short = np.mean(x < 23.1)
    ax.hist(x, bins, density=True, color=color, alpha=0.28,
            label=f"{name} of hourly bars: {short:.0%} too short")
    ax.hist(x, bins, density=True, color=color, histtype="step")
ax.axvline(23.1, color=INK, lw=1.4, ls="--")
write(ax, 23.1, 0.115, "true half-life, 23.1 h")
ax.legend(loc="center right")
ax.set_xlim(0, 60)
ax.set_ylim(0, 0.119)
dress(ax, "Short samples make a spread look faster than it is",
      "estimated half-life (hours)", y=None,
      note="Simulated: 4,000 estimates for each length of data")
plt.show()
```

{% enddetails %}

And then the strategy picks the pair with the **shortest** estimate, which makes it worse, because the luckiest error wins. Expect the chosen spread to be slower than it looked.

In the paper, $$\hat t_{1/2}$$ has two jobs. It selects the spread (the smallest $$t_{1/2}$$ wins), and it sets the z-score window, (79)–(80). The paper does not state the unit of $$\Delta t$$.

## When to bet? The trading strategy {#when-to-bet-the-trading-strategy}

(In the paper: §3–4 and §6.)

Now we have our tools: a test that says whether a spread comes back, and a half-life that says how fast. Time to place a bet. Each week, the strategy picks one spread and watches how far it strays from its recent average. When it strays far, we bet on its return. When it comes back, we close the bet. First, let's meet the market.

### Market, data and costs

**Table 14.** Market, sample and schedule of the paper.
{: .table-caption #table-14}

| Item | Value |
|---|---|
| Exchange | BitMEX. It traded only derivatives at the time, so selling short was as easy as buying. |
| Sample | 27 Sep 2018 to 2 Oct 2019. One-minute bars of close, volume, best bid and best ask. |
| Schedule | Formation 3 months, trading 1 week, then roll forward 1 week. The trading weeks start from 26 Dec 2018 to 18 Sep 2019, 39 weeks in all. |
| Unit of account | XBT (bitcoin). About 1 XBT of capital per week. |
| Software | Python (statsmodels, arch). R for the nonlinear tests. |

**Table 15.** Contracts traded in the paper.
{: .table-caption #table-15}

| Contract | Type | Quoted in | Label in results |
|---|---|---|---|
| XBT/USD | Inverse perpetual | USD, settled in XBT | USD |
| ETH/USD | Quanto perpetual | USD, settled in XBT | ETHp, ETH(P) |
| ETH, EOS, LTC, XRP, BCH, TRX, ADA | Quarterly futures (Z18, H19, M19, U19) | XBT | ETH, ETH(F), EOS, … |

The paper plays the game in three ways:

**Table 16.** The three scenarios of the paper.
{: .table-caption #table-16}

| Scenario | What is traded | Test |
|---|---|---|
| 1 | One pair per week, the passing pair with the shortest half-life | Engle-Granger (ADF) or KSS, at 1% |
| 2 | One basket per week, of up to 9 contracts | Johansen, at 10% |
| 3 | Each of the 28 pairs on its own, all year | None. It assumes the best pair is known in advance (hindsight). |

Scenario 2 is not really *pairs* trading any more, since a basket can hold up to nine contracts. The idea is the same, there are just more coins.

**Fees.** There are two ways to trade, and the difference will decide the whole story. A *maker* places a limit order that waits in the order book. That adds liquidity, and BitMEX even *paid* makers a small rebate. A *taker* is impatient: the market order fills at once against the book, removes liquidity, and pays a fee. Perpetual contracts also pay or receive *funding* every 8 hours, which keeps their price close to the index:

$$
\begin{gathered}
f_{\text{maker}} = -0.025\%,\quad f_{\text{taker}} = +0.075\%, \\
\text{funding} = \pm 0.01\%\ \text{per 8 h (perpetuals)} \qquad (70)
\end{gathered}
$$

**What does one round trip cost?** A pair trade has two legs, and each leg is opened and closed, so a round trip is 4 fills. Put the money $$V$$ into each of the two coins (traders call it the notional per leg). Each fill pays the fee $$f$$. A taker fill also crosses half of the bid-ask spread $$s$$, the gap between the buy price and the sell price, relative to the price. (Yes, one more "spread". This one is a cost, and it is not our $$S_t$$.)

$$
\begin{gathered}
C_{\text{rt}} \approx 4V\Big(f + \frac{s}{2}\Big) \\
\Rightarrow\ \frac{C_{\text{rt}}}{V} \approx \begin{cases} -0.10\%, & \text{all maker (no spread crossed)} \\ +0.30\% + 2s, & \text{all taker} \end{cases} \qquad (71)
\end{gathered}
$$

The very same trade *earns* 0.10% of $$V$$ as a maker and *pays* at least 0.30% as a taker. This gap of 0.40% per round trip, before the bid-ask spread, decides much of the results.

**In code:** put 1,000 in each leg. The last case, $$s = 0.45\%$$, is one price step of TRX/BTC on Binance in 2024.

{% details Code: the cost of a round trip %}

```python
def round_trip_cost(V, f, s=0.0):
    """(71): four fills. Only a taker pays the bid-ask spread s."""
    return 4 * V * (f + s / 2)

MAKER, TAKER = -0.00025, 0.00075                     # (70)
print("cost with 1,000 in each leg")
for name, f, s in [("maker", MAKER, 0), ("taker, s = 0", TAKER, 0),
                   ("taker, s = 0.05%", TAKER, 0.0005),
                   ("taker, s = 0.45%", TAKER, 0.0045)]:
    print(f"{name:17} {round_trip_cost(1000, f, s):5.1f}")
```

{% enddetails %}

```text
cost with 1,000 in each leg
maker              -1.0
taker, s = 0        3.0
taker, s = 0.05%    4.0
taker, s = 0.45%   12.0
```

With such a coarse price step, the hidden cost (the bid-ask spread) is three times the visible one (the fee).

**How the paper fills orders.**

- The signal uses bars $$t-1$$ and $$t-2$$, and the order is placed from bar $$t$$. That gives at least one bar of delay, and no peeking into the future.
- A limit order fills only if the quoted size at that price covers it.
- Otherwise, a market order is used. In Scenario 3, that happened 51 to 479 times per pair, out of 1,850 to 3,262 trades.

Real life is a bit meaner than this, in two ways. The first is **queue priority**: when a trade prints at your price, it is not necessarily your order that filled, since others may be ahead of you in the queue. The second is **adverse selection**: limit orders tend to fill just when the price moves against you. The trades you get are worse on average than the trades you wanted.

### The weekly loop

Every week runs the same steps. The formation window picks and measures the spread, and the trading week trades it:

```
for each week w = 1, …, 39:
  formation window: previous 3 months of 1-minute bars
    1. weights      (1)   S_t = P¹_t − β P²_t − α          → β̂, α̂ by OLS
    2. stationary?  (5)–(17) ADF or (28) KSS at 1%   |  basket: (34) Johansen at 10%
    3. speed        (68)  ΔS_t = a + b S_{t−1} + ε_t    → θ̂ = −b̂/Δt,  t½ = ln2/θ̂
    4. select       the passing spread with the smallest t½
  trading window: next week, β̂ and α̂ frozen
    5. window       (79)–(80)  λ = θ̂,  N = 2/λ − 1
    6. signal       (74)  Z_t = (S_t − S̄_t) / σ̂(S_t)
    7. trade        open at |Z| = 2, close at |Z| = 1
```

We did steps 1–4 in the last two sections. Steps 5–7 follow, after a short note on the weights.

**A real week, steps 1 to 4.** Let's play through the week of 25 November 2024, with the three months before it as the formation window. The paper asks for a pass at 1%. With these three coins almost no week passes at 1%, so the code uses 5%. And a confession: this week was chosen because it has several trades. It is a demonstration, not evidence that the strategy works.

{% details Code: steps 1 to 4 for a real week %}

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

{% enddetails %}

```text
  y   x  alpha   beta     p  half-life  width
ETH BTC 1005.3 0.0238 0.067       85.0   94.6
SOL BTC  -35.7 0.0029 0.020       58.0    6.2
SOL ETH -122.9 0.1092 0.247      123.0   12.0
chosen: SOL on BTC,  1 / beta = 341
```

Only SOL on BTC passes. Its half-life is 58 hours. This is our pair for the week.

**Should we get excited about one pass?** Run the same test in every week from April to December, in both directions.

{% details Code: the same test for every week %}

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

{% enddetails %}

```text
234 tests
passes at  1%:  1,  expected by luck:  2
passes at  5%:  7,  expected by luck: 12
passes at 10%: 16,  expected by luck: 23
```

No, we should not. There are *fewer* passes than luck alone would give. So these three coins show no sign of cointegration in 2024, and one pass among hundreds of tests means little.

### Spreads and weights

**The idea:** nobody sells you 0.48 of a contract. Contracts trade in whole units, so the weights of the spread must be whole numbers.

This is the spread from the formation window:

$$
S_t = P^1_t - \beta P^2_t - \alpha \qquad (1)
$$

$$\hat\beta$$ and $$\hat\alpha$$ stay frozen for the whole trading week. The spread that we really trade uses integer weights:

$$
S^{modified}_t = w_1P^1_t + w_2P^2_t + c,\qquad w_i \in \mathbb{Z} \qquad (72)
$$

When $$\lvert\hat\beta\rvert < 1$$, rounding $$\hat\beta$$ itself would give 0 or 1, and the hedge is gone. So the paper first divides (1) by $$\lvert\hat\beta\rvert$$, then rounds. One way to read it: $$w_1 = \operatorname{round}(1/\lvert\hat\beta\rvert)$$, $$w_2 = -\operatorname{sign}(\hat\beta)$$, $$c = -\hat\alpha/\lvert\hat\beta\rvert$$.

With numbers: $$\hat\beta = 0.48$$ and $$\hat\alpha = 3$$ give $$S/0.48 = 2.08\,P^1 - P^2 - 6.25$$, so $$w_1 = 2$$, $$w_2 = -1$$ and $$c = -6.25$$. We trade 2 contracts of coin 1 against 1 of coin 2. In our real week, $$1/\hat\beta = 341$$, so the trade is 341 SOL against 1 BTC.

And for a basket of up to 9 contracts (Scenario 2):

$$
S_t = w_1P^1_t + w_2P^2_t + \cdots + w_9P^9_t,\qquad w_i \in \mathbb{Z},\quad \min_i\lvert w_i\rvert = 1 \qquad (73)
$$

The weights come from the Johansen eigenvector, scaled so that the smallest $$\lvert w_i\rvert$$ is 1, then rounded. A basket stays in the game if $$p < 10\%$$ and its unit value is below about 3 XBT. The one with the smallest $$t_{1/2}$$ is traded. This was the winner of week 1:

**Table 17.** Basket weights of Scenario 2 in week 1, in number of contracts.
{: .table-caption #table-17}

| | USD | ETHp | ETH | EOS | LTC | XRP | BCH | TRX | ADA |
|---|---|---|---|---|---|---|---|---|---|
| $$w_i$$ | −801 | −1668 | 3 | −54 | 35 | −5 | 1 | 8392 | 957 |

8392 TRX against 1 BCH? It looks crazy, but the weights count contracts, not money. TRX traded at a few millionths of an XBT and BCH at a few hundredths, so the two positions have a similar value. What matters is weight × price.

### Z-score: how far is far?

**The idea:** a gap of 10 dollars can be huge for one pair and nothing for another. It is better to measure the distance from the recent average in units of the spread's typical width. That is the z-score.

$$
\begin{gathered}
Z^{score}_t = \frac{S_t - \overline{S_t}}{\hat\sigma(S_t)},\quad \overline{S_t} = \frac1N\sum_{i=t-N+1}^{t}S_i, \\
\hat\sigma(S_t) = \sqrt{\frac{1}{N-1}\sum_{i=t-N+1}^{t}\big(S_i - \overline{S_t}\big)^2} \qquad (74)
\end{gathered}
$$

Both the average and the width are taken over the last $$N$$ bars. For example, with $$\overline{S_t} = 0$$ and $$\hat\sigma = 5$$, a spread at $$S_t = -10$$ has $$Z = -2$$: two widths below its average. $$\hat\sigma$$ estimates the OU width $$\sigma/\sqrt{2\theta}$$ from the last section. But with a window of only 3 half-lives it usually comes out too small, at about 60% of that width, because the spread has not shown its full range yet. This will bite us later.

Two small notes. The paper prints $$S_i$$ in the numerator, but $$S_t$$ is meant. And the average is rolling: the "home" of the spread follows slow drift during the week, while $$\hat\beta$$ and $$\hat\alpha$$ stay frozen.

### The window $$N$$ from $$\hat\theta$$

**The idea:** how many bars should the average remember? Too few, and it runs after the spread, so a real gap looks small. Too many, and it is old news. The window $$N$$ must match the speed of the spread. The paper gets it from the half-life in three steps: take an exponential average, give it the same half-life as the spread, and find the simple average with the same mean age.

**Step 1: the exponential average (EMA).** This is not the usual moving average. Each new bar gets weight $$\lambda$$, and the old average keeps the rest:

$$
\begin{gathered}
\text{EMA}_t = \lambda S_t + (1 - \lambda)\,\text{EMA}_{t-1},\quad \text{EMA}_1 = S_1, \\
0 < \lambda < 1 \qquad (75)
\end{gathered}
$$

Unroll it, and a bar $$k$$ steps old has weight $$\lambda(1-\lambda)^k$$. The weights add up to 1:

$$
\begin{gathered}
\text{EMA}_t = \lambda\sum_{k\ge0}(1-\lambda)^k S_{t-k}, \\
\sum_{k\ge0}\lambda(1-\lambda)^k = \frac{\lambda}{1-(1-\lambda)} = 1 \qquad (76)
\end{gathered}
$$

The average forgets exponentially, just as the gap of a spread closes. The total weight on bars that are at least $$k$$ steps old is

$$
\sum_{j\ge k}\lambda(1-\lambda)^j = (1-\lambda)^k \qquad (77)
$$

so the memory of the average has a half-life too:

$$
\begin{gathered}
(1-\lambda)^{t_{1/2}} = \frac12 \\
\Rightarrow\ t_{1/2} = \frac{\ln 0.5}{\ln(1-\lambda)}\ \ (78) \\
\approx\ \frac{\ln 2}{\lambda}\ \ (79)
\end{gathered}
$$

**Step 2: match the half-lives.** Give the average the same half-life as the spread, (60): $$\ln 2/\lambda = \ln 2/\hat\theta$$. So $$\lambda = \hat\theta$$, with $$\hat\theta$$ per bar. It can't get simpler than that. The average now forgets at the same speed as the spread returns.

**Step 3: a simple average with the same mean age.** The z-score (74) uses a simple average over $$N$$ bars, not an EMA. The paper picks the $$N$$ for which the weights of both averages have the same mean age (for physicists, the same centre of mass in time):

$$
\begin{gathered}
\lambda_{EMA} = \frac{2}{N_{SMA} + 1} \\
\Leftrightarrow\ N_{SMA} = \frac{2}{\lambda_{EMA}} - 1 \qquad (80)
\end{gathered}
$$

Where does that come from? The derivation below is not in the paper. For the EMA, write $$r = 1 - \lambda$$ and use the geometric series $$\sum_{k\ge0} r^k = 1/(1-r)$$:

$$
\begin{gathered}
\sum_{k\ge0}k\,r^k = r\,\frac{d}{dr}\frac{1}{1-r} = \frac{r}{(1-r)^2} \\
\Rightarrow\ \text{EMA mean age} = \lambda\,\frac{r}{(1-r)^2} = \frac{1-\lambda}{\lambda} \qquad (81)
\end{gathered}
$$

For the simple average, the $$N$$ bars have ages $$0, 1, \dots, N-1$$ with equal weight. Set the two mean ages equal:

$$
\begin{gathered}
\text{SMA mean age} = \frac1N\sum_{k=0}^{N-1}k = \frac{N-1}{2} \\
\Rightarrow\ \frac{N-1}{2} = \frac{1-\lambda}{\lambda} \\
\Leftrightarrow\ N = \frac{2}{\lambda} - 1 \qquad (82)
\end{gathered}
$$

**The result.** With $$\lambda = \hat\theta$$, the window is about three half-lives. That is the one thing to remember here:

$$
N = \frac{2}{\hat\theta} - 1 = \frac{2}{\ln 2}\,t_{1/2} - 1 \approx 2.9\,t_{1/2} \qquad (83)
$$

**Table 18.** Smoothing factor $$\lambda$$, mean age and equivalent window $$N$$.
{: .table-caption #table-18}

| $$\lambda$$ | Mean age $$(1-\lambda)/\lambda$$ | $$N = 2/\lambda - 1$$ |
|---|---|---|
| 0.5 | 1 | 3 |
| 0.2 | 4 | 9 |
| $$5\times10^{-4}$$ | 1999 | 3999 (about 2.8 days of minutes) |

The last row of [Table 18](#table-18) is our 1-minute example from the last section: a half-life of 23 h gives a window of about 4000 minutes, close to 3 days.

It is an elegant rule, but it is only a rule of thumb. It does not prove that this window earns the most. "Profit per trade and costs" below shows its price.

{% details Code: check (76) to (82) with numbers %}

```python
lam = 0.03                                           # theta per bar
N = 2 / lam - 1                                      # (80)
age = np.arange(20_000)
weight = lam * (1 - lam)**age                        # (76)
half_age = np.sum(np.cumsum(weight) < 0.5) + 1
print(f"half of the weight is on the last {half_age} bars,"
      f" ln2/lambda = {np.log(2) / lam:.1f}")        # (79)
print(f"mean age of the EMA:  {np.sum(age * weight):.1f} bars")    # (81)
print(f"mean age for N = {N:.0f}:  {(N - 1) / 2:.1f} bars")        # (82)
```

```text
half of the weight is on the last 23 bars, ln2/lambda = 23.1
mean age of the EMA:  32.3 bars
mean age for N = 66:  32.3 bars
```

{% enddetails %}

One spread, three windows. How much of the true width does each window see?

<figure id="figure-19">
  <img src="/assets/img/pairs-trading/three-windows.png" width="1297" height="1195" loading="lazy" alt="Three stacked panels of the same simulated spread with a rolling average and a band of 2 rolling widths on each side. With a window of 10 bars the average follows every move and the band is narrow. With 66 bars the average moves slowly and lags behind. With 600 bars the average is almost flat and the band is wide.">
  <figcaption><strong>Figure 19.</strong> Simulated. The band is 2 rolling widths on each side, and we trade when the spread leaves it. (a) The average chases the spread, so even a big gap looks normal. (b) The paper's choice. (c) The average hardly moves. The true level here is 0 all the time, which favours the long window. On real spreads the level can shift, and then a long window is slow to notice.</figcaption>
</figure>

{% details Code: one spread, three windows %}

```python
S = ar1(0.97, np.random.default_rng(31).normal(0, 1, 100_000))
S = pd.Series(S)
true_width = 1 / np.sqrt(1 - 0.97**2)                # half-life 23 bars
for N in (10, 66, 600):
    share = S.rolling(N).std().mean() / true_width
    print(f"N = {N:3}:  rolling width {share:.0%} of the true one")

# --- plot
fig, axs = plt.subplots(3, 1, figsize=(7.4, 6.0), sharex=True, sharey=True,
                        gridspec_kw={"hspace": 0.3})
for ax, N in zip(axs, (10, 66, 600)):
    mean, std = S.rolling(N).mean(), S.rolling(N).std()
    ax.plot(S[700:1200], color=GREY, lw=0.9, label="spread")
    ax.plot(mean[700:1200], color=BLUE, lw=2, label="rolling average")
    ax.fill_between(S.index[700:1200], (mean - 2 * std)[700:1200],
                    (mean + 2 * std)[700:1200], color=BLUE, alpha=0.13,
                    lw=0, label="2 rolling widths on each side")
axs[2].legend(loc="upper left", bbox_to_anchor=(0, -0.34), ncol=3)
axs[2].set_xlim(700, 1199)
dress(axs[0], "(a) N = 10: the average chases the spread", y=r"$S_t$",
      note="Simulated: half-life 23 bars, true level 0")
dress(axs[1], "(b) N = 66: about 3 half-lives, as in the paper", y=r"$S_t$")
dress(axs[2], "(c) N = 600: the average hardly moves", "bar", r"$S_t$")
plt.show()
```

{% enddetails %}

```text
N =  10:  rolling width 30% of the true one
N =  66:  rolling width 63% of the true one
N = 600:  rolling width 94% of the true one
```

### Trading rules

**The idea:** place the bet when the spread is 2 widths from its average, and close it when it is back within 1 width. When $$Z \le -2$$ the spread is unusually low, so buy it: buy coin 1 and sell $$\hat\beta$$ of coin 2. When $$Z \ge +2$$ it is unusually high, so sell it.

The signal uses $$Z_{t-1}$$ and $$Z_{t-2}$$ (with $$Z = Z^{score}$$), and the order is placed at $$t$$. Again, no peeking.

**Table 19.** Trading rules: as printed in the paper, and with the two time indices swapped.
{: .table-caption #table-19}

| Signal | As printed in the paper | With $$t-1 \leftrightarrow t-2$$ swapped | Meaning of the swapped rule |
|---|---|---|---|
| Enter long | $$Z_{t-1} > -2,\ Z_{t-2} < -2$$ | $$Z_{t-2} > -2,\ Z_{t-1} < -2$$ | $$Z$$ falls through −2 |
| Exit long | $$Z_{t-1} < -1,\ Z_{t-2} > -1$$ | $$Z_{t-2} < -1,\ Z_{t-1} > -1$$ | $$Z$$ rises through −1 |
| Enter short | $$Z_{t-1} < +2,\ Z_{t-2} > +2$$ | $$Z_{t-2} < +2,\ Z_{t-1} > +2$$ | $$Z$$ rises through +2 |
| Exit short | $$Z_{t-1} > +1,\ Z_{t-2} < +1$$ | $$Z_{t-2} > +1,\ Z_{t-1} < +1$$ | $$Z$$ falls through +1 |

Here we have to play detective. The text of the paper says that a position opens when $$Z$$ moves beyond 2 widths and closes when it comes back within 1. The printed rules say something else. Swap the two time indices, and all four rows of [Table 19](#table-19) match the text, so they were most likely interchanged in print. Read literally, the printed rules fire when $$Z$$ crosses back inside $$\pm 2$$, after the turn. That is a different strategy, and a variant worth testing.

The position $$q_t \in \{-1, 0, +1\}$$ (short, flat, long) just follows the signals:

$$
q_t =
\begin{cases}
+1, & q_{t-1} = 0\ \text{and enter long} \\
-1, & q_{t-1} = 0\ \text{and enter short} \\
0, & (q_{t-1} = +1\ \text{and exit long})\ \text{or}\ (q_{t-1} = -1\ \text{and exit short}) \\
q_{t-1}, & \text{otherwise}
\end{cases} \qquad (84)
$$

**In code:** the swapped rule, and a short example that you can follow with your finger.

{% details Code: the trading rule %}

```python
def positions(Z, enter=2, leave=1):
    """(84): +1 long, -1 short, 0 flat. Uses only Z[t-2] and Z[t-1]."""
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

{% enddetails %}

```text
t    0    1    2    3    4    5    6    7    8    9   10   11
Z  0.0 -1.2 -2.4 -2.6 -1.7 -0.6  0.3  1.1  2.2  1.8  0.7  0.1
q    0    0    0    1    1    1    0    0    0   -1   -1    0
```

$$Z$$ falls through −2 at bar 2, and the position starts at bar 3. $$Z$$ rises through −1 at bar 5, and the position ends at bar 6. We are always one bar late, because we can only act after we have seen the signal.

**The real week, steps 5 to 7.** Back to SOL on BTC, with $$\hat\beta$$ and $$\hat\alpha$$ frozen. Drum roll, please.

<figure id="figure-20">
  <img src="/assets/img/pairs-trading/one-week.png" width="1307" height="1104" loading="lazy" alt="Two panels for the week of 25 November 2024. Top: the SOL-BTC spread in USDT falls from 0 to minus 12, below a rolling average that falls from 3 to minus 6. Bottom: the z-score with dashed lines at plus and minus 2 and dotted lines at plus and minus 1. Three shaded periods mark long trades, each opened after Z falls below minus 2. Two close near or above minus 1, and the last is still open at the end of the week.">
  <figcaption><strong>Figure 20.</strong> Real prices. The order goes in one bar after the signal, so Z at the entry is not exactly −2. The last trade was still open at the end of the week and is closed there. One good week proves nothing.</figcaption>
</figure>

{% details Helpers: the bookkeeping and the picture of a week %}

```python
def trade_table(q, S, mean, std):
    """One row per trade, with the two parts of the profit in (88)."""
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

def plot_week(S, mean, Z, trades, title, note):
    """The spread and its z-score in one week, with the trades."""
    fig, (top, low) = plt.subplots(2, 1, figsize=(7.4, 5.6), sharex=True,
                                   gridspec_kw={"hspace": 0.2})
    top.plot(S, color=INK, lw=1.3, label="spread")
    top.plot(mean, color=BLUE, lw=1.8, ls="--", label="rolling average")
    low.plot(Z, color=INK, lw=1.3)
    low.axhline(0, color=LIGHT, lw=0.9)
    for z in (-2, -1, 1, 2):
        low.axhline(z, color=GREY, lw=1, ls="--" if abs(z) == 2 else ":")
    for ax, line in [(top, S), (low, Z)]:
        for side, marker, color, text in [(1, "^", YELLOW, "buy"),
                                          (-1, "v", AQUA, "sell")]:
            T = trades[trades["side"] == side]
            for start, stop in zip(T["open"], T["close"]):
                ax.axvspan(S.index[start], S.index[stop], color=color,
                           alpha=0.18, lw=0)
            if len(T):
                ax.plot(line.iloc[T["open"]], marker, color=color, ms=9,
                        label=text, clip_on=False, **RING)
        ax.plot(line.iloc[trades["close"]], "o", color=INK, ms=7,
                label="close", clip_on=False, **RING)
    low.legend(*top.get_legend_handles_labels(), loc="upper left",
               bbox_to_anchor=(0, -0.15), ncol=5, columnspacing=1.3)
    low.xaxis.set_major_locator(mdates.DayLocator())
    low.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
    low.set_xlim(S.index[0], S.index[-1])
    low.set_yticks([-2, -1, 0, 1, 2], ["−2", "−1", "0", "+1", "+2"])
    dress(top, title, y="USDT", note=note)
    dress(low, "(b) The z-score and the rules", y=r"$Z$")
    return top
```

{% enddetails %}

{% details Code: steps 5 to 7 for the real week %}

```python
def trade_week(y, x, alpha, beta, half_life, week):
    """Steps 5 to 7 for one week, with alpha and beta frozen."""
    span = prices.loc[week - 91 * DAY : week + 7 * DAY - HOUR]
    S = span[y] - beta * span[x] - alpha
    N = round(2 / (np.log(2) / half_life) - 1)       # step 5: (83)
    mean, std = S.rolling(N).mean(), S.rolling(N).std()
    S, mean, std = S[week:], mean[week:], std[week:]
    Z = (S - mean) / std                             # step 6: (74)
    return N, S, mean, std, Z, positions(Z)          # step 7: (84)

N, S, mean, std, Z, q = trade_week(y, x, alpha, beta, half_life, week)
trades = trade_table(q, S, mean, std)
money = prices[y][week] + beta * prices[x][week]     # both legs, in USDT
trades["fees"] = 2 * TAKER * money                   # taker, in and out
trades["net"] = trades["profit"] - trades["fees"]
print(trades[["Z open", "Z close", "S open", "S close", "profit",
              "fees", "net"]].round(2).to_string(index=False))
print(f"window N = {N} h,  both legs {money:.0f} USDT,"
      f"  net {trades['net'].sum():.2f} USDT")

# --- plot
plot_week(S, mean, Z, trades,
          r"(a) The spread, with $\hat\beta$ and $\hat\alpha$ frozen",
          f"Binance hourly closing prices, {y} on {x}, window N = {N} h")
plt.show()
```

{% enddetails %}

```text
 Z open  Z close  S open  S close  profit  fees   net
  -1.80    -0.09   -8.02    -0.31    7.71  0.81  6.90
  -1.59    -0.99   -7.79    -5.82    1.96  0.81  1.16
  -1.93    -1.90  -10.91   -12.23   -1.32  0.81 -2.13
window N = 165 h,  both legs 537 USDT,  net 5.93 USDT
```

Three trades, two winners, and 5.93 USDT in the pocket after fees. Don't quit your day job yet :)

### Profit per trade and costs

**The idea:** how much does one good trade earn? The change of the spread between open and close. In units of the width, that is the distance $$Z$$ travels, from −2 to −1.

The z-score says $$S_t = \overline{S_t} + Z_t\,\hat\sigma(S_t)$$. If $$\overline{S}$$ and $$\hat\sigma$$ stand still during the trade:

$$
\begin{gathered}
\text{PnL}_{\text{long}} = S_{t_c} - S_{t_o} = \hat\sigma\,(Z_{t_c} - Z_{t_o}) \\
= \hat\sigma\,\big(-1 - (-2)\big) = \hat\sigma\qquad\text{(exit at 0 instead: } 2\hat\sigma) \qquad (85)
\end{gathered}
$$

So each completed trade earns about one width, $$\hat\sigma$$. Sounds good! But that is with a fixed average. With the paper's rolling average it earns much less, as we will see in a moment.

Let's do one by hand. Take a pair with $$\beta = 2$$ and $$\alpha = 5$$, so $$S_t = P^1_t - 2P^2_t - 5$$, with $$\overline{S} = 0$$ and $$\hat\sigma(S) = 2$$. At $$t = 4$$, $$P^1 = 117$$ and $$P^2 = 54$$, so $$S = +4$$ and $$Z = +2$$. That is too high, so we sell the spread. At $$t = 5$$, $$P^1 = 119$$ and $$P^2 = 57$$, so $$S = 0$$, and we close.

**Table 20.** Worked example: profit of a short spread trade, leg by leg.
{: .table-caption #table-20}

| Leg | Open at $$t = 4$$ | Close at $$t = 5$$ | Profit |
|---|---|---|---|
| Coin 1: sell 1, then buy back | 117 | 119 | −2 |
| Coin 2: buy 2, then sell | 2 × 54 = 108 | 2 × 57 = 114 | +6 |
| **Total** | | | **+4** |

$$
q\,(S_{t_c} - S_{t_o}) = -1\times(0 - 4) = +4 = 2\hat\sigma \qquad (86)
$$

Both coins went up between $$t = 4$$ and $$t = 5$$, and we made money by *selling* the spread, because coin 1 rose by less than twice coin 2. That is the charm of this game. We bet on the gap between the coins, not on their direction. In the mirror case, $$S = -4$$ ($$Z = -2$$), we buy 1 of coin 1, sell 2 of coin 2, and earn as $$S$$ rises back to 0.

**Now the bill.** In this best case, a trade earns about $$\hat\sigma$$ and pays the round-trip cost from "Market, data and costs". It is worth taking only if

$$
\begin{gathered}
\hat\sigma(S) > C_{\text{rt}} \approx 4V\Big(f + \frac{s}{2}\Big) \\
\Rightarrow\ \frac{\hat\sigma(S)}{V} > 0.30\%\ \ \text{(taker, } s \to 0) \qquad (87)
\end{gathered}
$$

With taker fees, the width of the spread must be at least 0.3% of the position size, or the exchange eats the whole profit. With maker rebates, every trade earns 0.1% on top, whatever the spread does.

**What the rolling average takes away.** Equation (85) was a bit too nice. It assumes that the average and the width stand still during the trade. With the paper's window of about 3 half-lives they do not. A simulation (added here) shows how much that costs. Take a long spread that truly comes back, with a half-life of 23.1 hours. Trade it with the rules above, once on 1-minute bars (1386 bars per half-life) and once on hourly bars. The profit per trade comes out in true widths $$\sigma/\sqrt{2\theta}$$:

{% details Code: trade a long simulated spread %}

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
    rolling = run(half_life, bars, N=round(2.885 * half_life - 1))  # (83)
    for trades in (fixed, rolling):                  # columns of Table 21
        print(*trades[["from Z", "from average", "profit", "width"]]
              .mean().round(2))
```

{% enddetails %}

**Table 21.** Profit per trade in true widths, with a fixed and with a rolling average (simulated).
{: .table-caption #table-21}

| | Fixed, 1-minute | Rolling, 1-minute | Fixed, hourly | Rolling, hourly |
|---|---|---|---|---|
| From $$Z$$ returning | 1.04 | 0.42 | 1.24 | 0.60 |
| From the average moving | 0 | −0.18 | 0 | −0.26 |
| **Profit per trade** | **1.04** | **0.24** | **1.24** | **0.34** |
| Width used when the trade opens | 1 | 0.49 | 1 | 0.51 |

About three quarters of the profit is gone! Two things ate it:

1. **The rolling width is too small.** In 3 half-lives the spread does not show its full range. When a trade opens, the measured $$\hat\sigma$$ is only about half of the true width. So $$Z = -2$$ looks like two widths away, but it is really only one.
2. **The average walks toward the spread** while the trade is open. Part of the gap closes because the average moved, not because the spread came back. That part earns nothing.

In the end, a trade earns only about a quarter of the true width (about a third on hourly bars), and the cost condition is much harder to meet. With taker fees, the true width must be at least about 1.2% of the position size, not 0.3%. A longer window earns more per trade but trades less often. $$N$$ is a knob to test on past data, not a law of nature.

Let's turn that knob and try many windows on the hourly spread. A round trip costs 0.15 widths here. In the real week above it was 0.81 / 6.2 = 0.13.

<figure id="figure-21">
  <img src="/assets/img/pairs-trading/window-scan.png" width="1287" height="764" loading="lazy" alt="Two panels against the window length in half-lives, from 0.5 to 50 on a log scale. Left: the profit per trade rises from 0.06 to 1.1 true widths, and it is 0.34 at the paper's window of 2.9. Right: the profit per 1,000 bars. Before costs it peaks near 6 half-lives. After costs it is negative for windows of 1 half-life or less, 4.0 at the paper's window, and flat at almost 6 from about 6 to 30 half-lives.">
  <figcaption><strong>Figure 21.</strong> Simulated. (a) A longer window earns more per trade. (b) It also trades less often. After costs, the best windows here are 6 to 30 half-lives long, not 2.9. But this level never moves, which favours long windows. Real levels shift.</figcaption>
</figure>

{% details Code: try many windows %}

```python
cost, bars = 0.15, 1_000_000                         # cost in true widths
rows = []
for k in (0.5, 1, 1.5, 2, 2.9, 4, 6, 9, 14, 20, 30, 50):
    trades = run(23.1, bars, N=max(5, round(k * 23.1)))  # k half-lives
    each, how_many = trades["profit"].mean(), 1000 * len(trades) / bars
    rows.append({"window": k, "each": each, "before": how_many * each,
                 "after": how_many * (each - cost)})
scan = pd.DataFrame(rows).set_index("window")

# --- plot
fig, (left, right) = plt.subplots(1, 2, figsize=(7.4, 3.6),
                                  gridspec_kw={"wspace": 0.2})
left.axhline(1, color=GREY, lw=1.2, ls="--")
left.plot(scan["each"], "o-", color=BLUE, lw=2, ms=7, **RING)
right.axhline(0, color=LIGHT, lw=0.9)
right.plot(scan["before"], "o-", color="#b4b4b4", lw=2, ms=7, **RING)
right.plot(scan["after"], "o-", color=BLUE, lw=2, ms=7, **RING)
for ax in (left, right):
    ax.axvline(2.9, color=ORANGE, lw=1.5, ls="--")
    ax.set_xscale("log")
    ax.set_xticks([0.5, 1, 3, 10, 30], ["0.5", "1", "3", "10", "30"])
    ax.minorticks_off()
    ax.set_xlim(0.42, 60)
left.set_ylim(0, 1.25)
write(left, 0.42, 1.06, "one width, (85)", color=GREY)
write(left, 2.9, 0.12, "the paper's\nwindow")
right.set_ylim(-5, 9)
write(right, 7, 8.3, "before costs", dx=0)
write(right, 7, 4.5, f"after costs of {cost}\nwidths per trade", dx=0)
dress(left, "(a) Profit per trade", "window N, in half-lives",
      "true widths",
      "Simulated: hourly bars, half-life 23 bars, true level fixed")
dress(right, "(b) Profit per 1,000 bars", "window N, in half-lives")
plt.show()
```

{% enddetails %}

### When Z comes back but the money does not

**The idea:** $$Z$$ is measured against a moving average, and a moving average moves. If it drifts, $$Z$$ can come back to −1 while the spread has fallen further. The trade then closes "on signal", as planned, and at a loss.

This time, let $$\overline{S}$$ and $$\hat\sigma$$ move:

$$
\begin{gathered}
\text{PnL}_{\text{long}} = \big(\overline{S_{t_c}} - \overline{S_{t_o}}\big) + \big(Z_{t_c}\hat\sigma_{t_c} - Z_{t_o}\hat\sigma_{t_o}\big) \\
\overset{\hat\sigma\ \text{const}}{=}\; \Delta\overline{S} + \hat\sigma \\
\Rightarrow\ \text{PnL}_{\text{long}} < 0 \iff \Delta\overline{S} < -\hat\sigma \qquad (88)
\end{gathered}
$$

A long trade loses when the average falls by more than one width during the trade.

With numbers: we enter at $$S = -10$$, with $$\overline{S} = 0$$, $$\hat\sigma = 5$$ and $$Z = -2$$. We exit at $$S = -25$$, with $$\overline{S} = -20$$, $$\hat\sigma = 5$$ and $$Z = -1$$. Then $$\text{PnL} = -20 + 5 = -15$$. $$Z$$ came back, but the spread did not. It ran away, and the average ran after it.

**On real prices:** this really happens. Take the week of 3 June 2024, BTC on ETH. The trade is a short, so it needs the spread to fall.

<figure id="figure-22">
  <img src="/assets/img/pairs-trading/losing-week.png" width="1331" height="1104" loading="lazy" alt="Two panels for the week of 3 June 2024. Top: the BTC-ETH spread is sold near 0 on 3 June, rises to almost 1,900 USDT, and is closed at 530 on 7 June for a loss of 520 USDT. The rolling average climbs from minus 1,300 to minus 300 during the trade. Bottom: the z-score rises to 3.7, then sinks through plus 1, which closes the trade.">
  <figcaption><strong>Figure 22.</strong> Real prices. The signal says success: Z came back from +2.35 to +0.67. The account says loss: −520 USDT. The spread did not come down to its average. The average went up to the spread.</figcaption>
</figure>

{% details Code: a week when the trade loses %}

```python
week = pd.Timestamp("2024-06-03", tz="UTC")
past = prices.loc[week - 91 * DAY : week - HOUR]
alpha, beta, S = fit_pair(past["BTC"], past["ETH"])
half_life = ou_fit(S)[1]
N, S, mean, std, Z, q = trade_week("BTC", "ETH", alpha, beta,
                                   half_life, week)
trades = trade_table(q, S, mean, std)
trade = trades.iloc[0]                               # q = -1, a short
print(f"profit {trade['profit']:+.0f} = {trade['from Z']:+.0f} from Z,"
      f" {trade['from average']:+.0f} from the average")

# --- plot
top = plot_week(S, mean, Z, trades[:1],
                "(a) The spread runs away, and the average follows it",
                "Binance hourly closing prices, BTC on ETH,"
                f" window N = {N} h")
write(top, S.index[int(trade["close"])], trade["S close"],
      f"closed here, −{abs(trade['profit']):.0f} USDT", dx=4, dy=-14)
plt.show()
```

{% enddetails %}

```text
profit -520 = +511 from Z, -1031 from the average
```

The paper uses no stop-loss, an emergency exit for days like this. Three simple candidates:

$$
\lvert Z_t\rvert > z_{\text{stop}},\qquad t - t_o > k\,t_{1/2},\qquad q\,(S_t - S_{t_o}) < -L \qquad (89)
$$

The first one closes the trade when $$Z$$ goes too far (for example beyond 4). The second one closes it when it lasts much longer than the half-life (the spread should be back by now). The third one closes it when the loss passes a fixed limit $$L$$.

**In code:** would an emergency exit have saved this trade? Apply all three, hour by hour.

{% details Code: three stops for this trade %}

```python
o, c = int(trade["open"]), int(trade["close"])
profit = S.iloc[o] - S.values[o : c + 1]             # hour by hour, short
stops = {"Z beyond 4": abs(Z.values[o : c + 1]) > 4,
         "longer than 1 half-life": np.arange(len(profit)) > half_life,
         "loss beyond 1 width": profit < -trade["width"]}            # (89)
print(f"no stop:  {profit[-1]:.0f} USDT after {len(profit) - 1} h")
for name, hit in stops.items():
    hour = np.argmax(hit)
    print(f"{name}: ", f"{profit[hour]:.0f} USDT after {hour} h"
          if hit.any() else "never reached")
```

{% enddetails %}

```text
no stop:  -520 USDT after 101 h
Z beyond 4:  never reached
longer than 1 half-life:  -1329 USDT after 74 h
loss beyond 1 width:  -752 USDT after 26 h
```

Not this time. One stop never fired. The other two threw us out at a bigger loss, before the spread came part of the way back. How annoying. But a stop is not there to make a trade better. It limits the damage on the day the spread never comes back. Whether that pays over many trades is a question for a backtest.

## Is there any money in it? The results {#is-there-any-money-in-it-the-results}

(In the paper: §7–8.)

The moment of truth. Did the strategy make money? Is the result real? And where did the money come from?

The short answer: yes, it made money within the sample, and the result is well above noise. But much of the profit is maker rebates, small gifts from the exchange, and not trading. With taker fees instead, every version loses money.

**The Sharpe ratio** is how traders compare strategies. It measures return per unit of risk: the yearly return divided by the yearly swing of the returns (the risk-free rate is taken as 0):

$$
SR = \frac{R_{\text{ann}}}{\sigma_{\text{ann}}} \qquad (90)
$$

$$SR = 7$$ means that the yearly return is 7 times its yearly swing. Real strategies rarely sustain more than about 2. The 7 to 8 in [Table 22](#table-22) is extraordinary, and when something looks that good, it is worth checking twice.

**Table 22.** Reported results of Scenarios 1 and 2.
{: .table-caption #table-22}

| | Scenario 1 (ADF) | Scenario 1 (KSS) | Scenario 2 (Johansen) |
|---|---|---|---|
| Mean monthly return | 17.3% | 13.9% | Not reported |
| Months with a profit | About 90% | About 90% | Not reported |
| Share of profit from rebates | 35% | 26% | 56% (0.81 of 1.44 XBT) |
| $$\sigma_{\text{ann}}$$ | 30.0% | 25.8% | 24.7% |
| $$SR$$ | 6.96 | 6.57 | 7.94 |

The worst fall from a peak in Scenario 1 (the maximum drawdown) was about 0.15 XBT.

And here is Scenario 3, for five of the 28 pairs:

**Table 23.** Reported results of Scenario 3, for five of the 28 pairs.
{: .table-caption #table-23}

| Pair | Profitable days | Trades | PnL (XBT) | Max drawdown | $$R_{\text{ann}}$$ | $$\sigma_{\text{ann}}$$ | $$SR$$ |
|---|---|---|---|---|---|---|---|
| ETH(P)–ETH(F) | 64% | 3262 | 0.10 | −40% | 10% | 35% | 0.29 |
| ETH(P)–XRP | 63% | 1994 | 0.37 | −45% | 37% | 33% | 1.10 |
| EOS–LTC | 72% | 2223 | 1.63 | −11% | 163% | 22% | 7.39 |
| BCH–ADA | 79% | 2390 | 2.84 | −21% | 283% | 28% | 10.21 |
| TRX–ADA | 82% | 3122 | 3.63 | −24% | 362% | 18% | 20.38 |

From 0.29 to 20.38! The choice of pair matters a lot. But Scenario 3 has a time machine: it assumes that the best pair is known in advance. Each pair is judged on the whole year, and if you may choose from 28 pairs, the best Sharpe ratio is inflated by the choice. So 20.38 is an upper bound, not a forecast.

### Too good to be true?

**Check one: do the numbers fit together?** A monthly return times 12 gives the yearly return, and dividing by the yearly swing should give the Sharpe ratio (reported values in parentheses):

$$
\begin{gathered}
\frac{12\times 17.3\%}{30.0\%} = 6.92\ (6.96), \\
\frac{12\times 13.9\%}{25.8\%} = 6.47\ (6.57), \\
\frac{10.17}{34.72} = 0.29,\quad \frac{362.18}{17.77} = 20.38 \qquad (91)
\end{gathered}
$$

They fit. **Check two: could it be luck?** A Sharpe ratio measured over a short sample is itself noisy. Its standard error is about $$1/\sqrt{\text{years}}$$ (Lo, 2002, with $$T$$ in years and a small per-period Sharpe ratio $$SR_p$$). The sample is 39 weeks, about 0.75 years:

$$
\begin{gathered}
SE(SR) \approx \sqrt{\frac{1 + SR_p^2/2}{T}} \approx \frac{1}{\sqrt T} \\
= \frac{1}{\sqrt{0.75}} \approx 1.2 \\
\Rightarrow\ SR \approx 7.0 \pm 1.2 \qquad (92)
\end{gathered}
$$

Within the sample, the result is about 6 standard errors from zero. That is not luck. The open question is whether it can be repeated, and that depends on where the profit came from.

Let's hire some traders. Some have no skill, and some have a true Sharpe ratio of 7. We measure each of them over 39 weeks. Then we take the best of 28 traders with no skill, just as Scenario 3 takes the best of 28 pairs.

<figure id="figure-23">
  <img src="/assets/img/pairs-trading/sharpe-luck.png" width="1204" height="750" loading="lazy" alt="Three histograms of the measured Sharpe ratio. No skill: centred at 0, between about minus 3 and 3. The best of 28 with no skill: centred at 2.3, between about 1 and 4. True Sharpe ratio 7: centred at 7, between about 4 and 10.">
  <figcaption><strong>Figure 23.</strong> Simulated. The measurement is off by about ±1.2, as (92) says. A Sharpe ratio of 7 is far outside what luck gives. Choosing the best of 28 worthless pairs shows 2 to 3 from nothing.</figcaption>
</figure>

{% details Code: traders with and without skill %}

```python
rng = np.random.default_rng(41)

def measured_sharpe(true, shape):
    """Sharpe ratios (90), measured on 39 weeks of daily returns."""
    daily = rng.normal(true / np.sqrt(365), 1, (*shape, 39 * 7))
    return daily.mean(-1) / daily.std(-1, ddof=1) * np.sqrt(365)

no_skill = measured_sharpe(0, (10_000,))
skill = measured_sharpe(7, (10_000,))
best = measured_sharpe(0, (10_000, 28)).max(axis=1)  # best of 28, no skill

# --- plot
bins = np.arange(-5, 12.01, 0.25)
fig, ax = plt.subplots()
for x, color in [(no_skill, "#b4b4b4"), (best, ORANGE), (skill, BLUE)]:
    ax.hist(x, bins, density=True, color=color, alpha=0.3)
    ax.hist(x, bins, density=True, color=color, histtype="step")
write(ax, -0.9, 0.37, "no skill", dx=0, ha="right", fontsize=10)
write(ax, 3.55, 0.64, "the best of 28\nwith no skill", dx=0, fontsize=10)
write(ax, 8.2, 0.34, "true Sharpe ratio 7", dx=0, fontsize=10)
ax.set_xlim(-5, 12)
ax.set_ylim(0, 0.83)
dress(ax, "How much luck fits into 39 weeks", "measured Sharpe ratio",
      y=None, note="Simulated: 39 weeks of daily returns, 10,000 repeats"
      " of each case")
plt.show()
```

{% enddetails %}

The best of 28 traders with no skill looks like a star, with a Sharpe ratio of 2 or 3, made from nothing. But not with 20.38. Selection alone does not explain the best pair of Scenario 3.

**Check three: what is the profit made of?** For Scenario 2 it splits as

$$
1.44\ \text{XBT} = 0.81\ \text{(rebates)} + 0.63\ \text{(spread trades)} \qquad (93)
$$

More than half of it is rebates. That deserves a closer look.

### Where the profit comes from

<figure id="figure-24">
  <img src="/assets/img/pairs-trading/paper-fig5.png" width="667" height="600" loading="lazy" alt="Line chart from the paper, December 2018 to September 2019. Two solid lines show realised profit without commission profits for Scenario 1 with the ADF test (blue, ending near 1.0 XBT) and the KSS test (red, ending near 0.9 XBT). Two dotted lines show the commission profits (rebates), rising almost straight to about 0.55 XBT (ADF) and 0.33 XBT (KSS).">
  <figcaption><strong>Figure 24.</strong> Reproduced unchanged from Figure 5 of <a href="https://arxiv.org/abs/2109.10662">Tadi and Kortchemski (2021), arXiv:2109.10662</a>, under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a>. Paper's caption: "Pairs trading strategy P&amp;L in the first scenario". Solid lines: profit from the spread trades. Dotted lines: rebates, which rise almost in a straight line.</figcaption>
</figure>

[Figure 24](#figure-24) is from the paper. It draws Scenario 1's realised PnL without rebates and the rebates as separate lines. Read off at the end of the sample (±0.02 XBT), it gives:

**Table 24.** Scenario 1 profit split into spread PnL and rebates, read from [Figure 24](#figure-24).
{: .table-caption #table-24}

| Scenario 1 | Spread PnL (XBT) | Rebates (XBT) | Total (XBT) | Total / 9 months | Rebate share |
|---|---|---|---|---|---|
| ADF | ≈ 1.00 | ≈ 0.55 | ≈ 1.55 | 17.2% (reported 17.3%) | 35% (reported 35%) |
| KSS | ≈ 0.92 | ≈ 0.33 | ≈ 1.25 | 13.9% (reported 13.9%) | 26% (reported 26%) |

<figure id="figure-25">
  <img src="/assets/img/pairs-trading/paper-fig6.png" width="667" height="591" loading="lazy" alt="Bar chart from the paper of monthly returns from January to September 2019 for Scenario 1 with ADF (blue), Scenario 1 with KSS (yellow) and Scenario 2 with Johansen (magenta). Most months are positive, between about 4% and 24%. April 2019 is negative for all three, and Scenario 2 has one month near 46% in March.">
  <figcaption><strong>Figure 25.</strong> Reproduced unchanged from Figure 6 of <a href="https://arxiv.org/abs/2109.10662">Tadi and Kortchemski (2021), arXiv:2109.10662</a>, under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a>. Paper's caption: "Monthly return in the first and second scenarios". Each month has three bars: Scenario 1 with ADF, Scenario 1 with KSS, and Scenario 2.</figcaption>
</figure>

The totals match the reported monthly returns, so those returns include the rebates. (Read by eye, the nine monthly bars of [Figure 25](#figure-25) average about 10.5% (ADF) and 9.4% (KSS), closer to the spread PnL alone.) The rebate line is almost straight. It adds return but little volatility, which is candy for a Sharpe ratio. At the same $$\sigma_{\text{ann}}$$, without rebates:

$$
\begin{gathered}
SR_{\text{ADF}} \approx \frac{12\times(1.00/9)}{30.0\%} \approx 4.4, \\
SR_{\text{KSS}} \approx \frac{12\times(0.92/9)}{25.8\%} \approx 4.8 \qquad (94)
\end{gathered}
$$

Still good, but this pretends that trading is free. **What if the trades had paid taker fees?** The rebates tell us how much was traded. Step by step, for Scenario 1 with ADF:

1. The rebates are 0.55 XBT, at 0.025% per maker fill. So the maker trading volume $$N_{\text{maker}}$$ was at least 0.55 / 0.025% = 2,200 XBT.
2. Paying the taker fee of 0.075% on that volume instead costs at least 1.65 XBT.
3. But the spread trades earned only 1.00 XBT. So the result turns into a loss of at least 0.65 XBT.
4. The strategy breaks even only if the fee per fill is below 1.00 / 2,200 = 0.045%.

Now the same in formulas. It is "at least" because the few market orders paid fees, which reduce the net rebate:

$$
N_{\text{maker}} \ge \frac{\text{rebates}}{0.025\%} \qquad (95)
$$

Pay the taker fee on that volume instead, with $$f^*$$ the break-even fee per fill:

$$
\begin{gathered}
\text{PnL}_{\text{taker}} \le \text{PnL}_{\text{spread}} - 0.075\%\,N_{\text{maker}}, \\
f^* \le \frac{\text{PnL}_{\text{spread}}}{N_{\text{maker}}} \qquad (96)
\end{gathered}
$$

With (95) and (96) we can draw the profit of all three versions at any fee:

<figure id="figure-26">
  <img src="/assets/img/pairs-trading/any-fee.png" width="1516" height="812" loading="lazy" alt="Three falling lines: the profit over 39 weeks in XBT against the fee per fill, from the maker rebate of minus 0.025 percent to 0.08 percent. At the maker rebate all three are between 1.2 and 1.6. Scenario 2 crosses zero at 0.019 percent, Scenario 1 with ADF at 0.045 percent and Scenario 1 with KSS at 0.070 percent, all before the taker fee of 0.075 percent.">
  <figcaption><strong>Figure 26.</strong> The paper's profit at any fee, from (95) and (96). At the maker rebate on the left, all three versions earn. All three lines cross zero before the taker fee on the right. The basket (Scenario 2) has the best Sharpe ratio in the paper and is the most fragile: it breaks even at 0.019% per fill.</figcaption>
</figure>

{% details Code: the profit at any fee %}

```python
paper = {"Scenario 1, ADF": (1.00, 0.55),            # spread PnL, rebates
         "Scenario 1, KSS": (0.92, 0.33), "Scenario 2": (0.63, 0.81)}
for pnl, rebates in paper.values():                  # rows of Table 25
    volume = rebates / 0.00025                       # (95)
    fees = TAKER * volume
    print(round(volume), round(fees, 2), round(pnl - fees, 2),
          f"{pnl / volume:.3%}")                     # (96)

# --- plot
fee = np.array([-0.00025, 0.0008])                   # from rebate to taker
fig, ax = plt.subplots(figsize=(7.4, 3.9))
ax.axhline(0, color=GREY, lw=1)
for name, color in zip(paper, (BLUE, AQUA, ORANGE)):
    pnl, rebates = paper[name]
    volume = rebates / 0.00025
    profit = pnl - fee * volume                      # (96) at any fee
    ax.plot(fee, profit, color=color, lw=2)
    ax.plot(pnl / volume, 0, "o", color=color, ms=8, **RING)
    write(ax, fee[1], profit[1], name)
for x, text in [(-0.00025, "maker rebate"), (0, "no fee"),
                (0.00075, "taker fee")]:
    ax.axvline(x, color=GREY, lw=1, ls=":")
    ax.text(x, 1.93, text, ha="center", color=GREY, fontsize=9.5)
ax.set_xticks([-0.00025, 0, 0.00025, 0.0005, 0.00075],
              ["−0.025%", "0%", "0.025%", "0.050%", "0.075%"])
ax.set_xlim(-0.0003, 0.0008)
ax.set_ylim(-2.1, 1.85)
dress(ax, x="fee per fill", y="profit over 39 weeks (XBT)")
ax.set_title("The paper's profit at any fee (dots: break-even)", pad=22)
plt.show()
```

{% enddetails %}

**Table 25.** Upper bounds on the profit if every trade paid taker fees.
{: .table-caption #table-25}

| (XBT) | $$\text{PnL}_{\text{spread}}$$ | Rebates | $$N_{\text{maker}}$$ | Taker fees | $$\text{PnL}_{\text{taker}}$$ | $$f^*$$ |
|---|---|---|---|---|---|---|
| Scenario 1, ADF | 1.00 | 0.55 | ≥ 2,200 | ≥ 1.65 | ≤ −0.65 | ≤ 0.045% |
| Scenario 1, KSS | 0.92 | 0.33 | ≥ 1,320 | ≥ 0.99 | ≤ −0.07 | ≤ 0.070% |
| Scenario 2 | 0.63 | 0.81 | ≥ 3,240 | ≥ 2.43 | ≤ −1.80 | ≤ 0.019% |

About 2,200 XBT of maker volume on about 1 XBT of capital is roughly 56 XBT traded per week. The same money goes round and round, so no wonder the fee decides everything. With taker fees, all three versions lose money, even before counting the bid-ask spread that market orders pay. The edge exists only with maker fills and rebates.

<figure id="figure-27">
  <img src="/assets/img/pairs-trading/paper-fig7.png" width="667" height="590" loading="lazy" alt="Line chart from the paper of Scenario 2 profit by contract, December 2018 to September 2019. TRX ends highest near 0.41 XBT, ADA near 0.37 and XRP near 0.29. ETH, ETHp, BCH and LTC end lower, and USD and EOS end slightly below zero.">
  <figcaption><strong>Figure 27.</strong> Reproduced unchanged from Figure 7 of <a href="https://arxiv.org/abs/2109.10662">Tadi and Kortchemski (2021), arXiv:2109.10662</a>, under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a>. Paper's caption: "P&amp;L of the second scenario separately for each coin". Three contracts, TRX, ADA and XRP, carry most of the basket's profit.</figcaption>
</figure>

Which coins did the work? Scenario 2's profit by contract, read from the end of [Figure 27](#figure-27) (±0.01 XBT): TRX 0.41, ADA 0.37, XRP 0.29, ETH future 0.19, ETH perpetual 0.11, BCH 0.08, LTC 0.04, XBT perpetual −0.02, EOS −0.04. The sum is 1.43 (reported 1.44). TRX, ADA and XRP give 1.07 XBT, about 74% of the total.

<figure id="figure-28">
  <img src="/assets/img/pairs-trading/paper-fig4.png" width="657" height="467" loading="lazy" alt="Three panels from the paper, one per trading week 33 to 35 in August 2019, for the pair XRP/XBT and ADA/XBT. Each shows the spread value, the open and close thresholds for long and short trades as drifting lines, and dots for open-long, open-short and close signals.">
  <figcaption><strong>Figure 28.</strong> Reproduced unchanged from Figure 4 of <a href="https://arxiv.org/abs/2109.10662">Tadi and Kortchemski (2021), arXiv:2109.10662</a>, under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a>. Paper's caption: "Pairs trading strategy backtesting during some trading weeks". The spread (blue) with the entry bands (solid) and exit bands (dashed). The bands move with the rolling mean.</figcaption>
</figure>

[Figure 28](#figure-28) shows the whole machine at work, in weeks 33–35 for XRP/XBT against ADA/XBT. The spread is of order $$10^{-6}$$ XBT per unit, and the $$\pm 2$$ and $$\pm 1$$ bands drift with the rolling mean. At first sight it is just a bunch of wiggly lines. Now we know what every one of them does.

## So, are we rich now? {#so-are-we-rich-now}

Not yet :) But here is what to take home:

- **The idea works on paper.** The method finds real mean reversion in crypto spreads.
- **It does not work everywhere.** On hourly BTC, ETH and SOL prices of 2024, the same tests find none.
- **The fees decide.** The paper's profit depends on maker rebates and on optimistic limit-order fills.
- **It is very easy to fool yourself.** Fit first and test with the wrong table. Pick the best of 28. Peek at the next kick. Each of these finds something that is not there.

A fair test needs taker costs, realistic fills and out-of-sample data. That is the next step: a walk-forward backtest. Wish us luck. Or better, wish us a result that does not need any.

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
