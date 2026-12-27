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

Apart from the paper's own numbers, all data are **simulated**. Here we make the world ourselves. We know the truth, so we can check whether a method finds it.

{% details Setup: imports %}

```python
import warnings
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
from scipy.linalg import eigh
from statsmodels.tsa.stattools import adfuller
from statsmodels.tsa.vector_ar.vecm import coint_johansen

warnings.simplefilter("ignore", FutureWarning)   # adfuller, harmless here
```

Tested with Python 3.11, matplotlib 3.11 and statsmodels 0.15.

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

**DF or ADF?** For real prices, ADF. When a price bounces, the spread bounces too, and plain DF takes that for a pull. The paper uses ADF here, and so does `coint` by default. Our examples use plain DF, because it is simpler and the simulated walks have no bounce.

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

<figure id="figure-9">
  <img src="/assets/img/pairs-trading/estar-pull.png" width="1304" height="1400" loading="lazy" alt="Two panels against the gap S from minus 30 to 30, with the band from minus 10 to 10 shaded. Top: the switch G. Linear (DF) is 1 everywhere. The band switch is 0 inside the band and 1 outside. ESTAR rises smoothly from 0 at the centre to 1 far away. Bottom: the pull, the expected next move. The linear pull is a straight line through 0. The band model is flat at 0 inside the band and follows the line outside. ESTAR is nearly flat near 0, like a cubic, and joins the line far away.">
  <figcaption><strong>Figure 9.</strong> The three switches, with γ₁ = −0.1, band c = 10 and θ = 0.01. (a) The switch G. (b) The pull γ₁GS, which is panel (a) times the straight blue line. For large gaps all three agree. Near the level they differ: DF pulls a little, the band model does not pull at all, and ESTAR pulls almost nothing.</figcaption>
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

Near 0 this pull grows like $$S^3$$, so it is almost nothing. Far away it becomes the linear pull (green line in [Figure 9](#figure-9), panel b):

$$
\mathbb{E}[\Delta S_t \mid S_{t-1}] = \gamma_1 G(S_{t-1})\,S_{t-1} \approx
\begin{cases}
\gamma_1\theta\,S_{t-1}^3, & \theta S_{t-1}^2 \ll 1 \\
\gamma_1\,S_{t-1}, & \theta S_{t-1}^2 \gg 1
\end{cases} \qquad (26)
$$

For the physicists: the pull is a force. The linear pull $$\gamma_1 S$$ of (5) is a spring, so its potential is a parabola, $$V \propto S^2$$. The ESTAR pull near 0 is $$\gamma_1\theta S^3$$, so its potential is $$V \propto S^4$$, a bowl with a much flatter bottom. (Panel (b) of [Figure 9](#figure-9) plots the force, not the potential.)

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

<figure id="figure-10">
  <img src="/assets/img/pairs-trading/rank-two-coins.png" width="1303" height="858" loading="lazy" alt="Six panels in three columns, for r = 0, 1 and 2. The top row shows two prices over 600 steps, both starting at 100. The bottom row shows their spread P1 minus P2. With r = 0 the prices wander apart, to about 113 and 70, and the spread wanders to about 43. With r = 1 the prices wander together down to about 82, and the spread stays around 0. With r = 2 both prices stay around 100, and the spread stays around 0.">
  <figcaption><strong>Figure 10.</strong> Simulated, two coins. Top: the two prices. Bottom: their spread P¹ − P². Blue: a pull brings the spread back to 0. Orange: no pull, so it wanders. We want the middle column: the prices wander, but their spread comes back.</figcaption>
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

With two coins we *can* try every recipe $$(1, -h)$$ and draw its score $$\nu(h)$$, here for the prices in the middle column of [Figure 10](#figure-10). The true recipe is $$(1, -1)$$:

<figure id="figure-11">
  <img src="/assets/img/pairs-trading/scores-and-fits.png" width="1305" height="757" loading="lazy" alt="Two panels with the score of every recipe against h. Left, for h from minus 4 to 5: the curve is flat and low on the left, rises to one sharp top of 0.037 near h equal to 1, and falls again. A dotted line marks the lowest score, 0.003. Right, the top from close up, for h from 0.4 to 1.6: Johansen sits on the top at h equal to 0.93. The fit of P1 on P2 lies to the left at 0.77, the fit of P2 on P1 to the right at 1.15. The true value is 1.">
  <figcaption><strong>Figure 11.</strong> Scores for the prices in the middle column of Figure 10, with true recipe h = 1. (a) One sharp top. With two coins, ν̂₁ is the highest point of the curve and ν̂₂ the lowest. (b) The top from close up. Least squares gives another h for each choice of y. Johansen needs no such choice and sits on the top.</figcaption>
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

pair = worlds[1]                                     # Figure 10, r = 1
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
      r"score $\nu(h)$", "Prices of Figure 10, middle column")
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

We take two coins, with the numbers of the middle column of [Figure 10](#figure-10). Prices and moves are measured from their averages. (If the model has past moves, they are taken out first.) Three matrices hold everything we need:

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

The curve is also flat at its lowest point. That is the second eigenvalue, 0.003 in [Figure 11](#figure-11) (a).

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
assert abs(h_best - h_top) < 0.005                   # same as Figure 11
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

Let's try it with the same prices: $$n = 2$$ coins, $$T = 600$$ steps and the scores of [Figure 11](#figure-11), $$\hat\nu = (0.0371,\ 0.0035)$$. The 5% lines (for a model with the constants $$\Pi_0$$) are 15.5 for $$r = 0$$ and 3.8 for $$r \le 1$$:

- Divider before $$\hat\nu_1$$ ($$r = 0$$): we add up both scores. $$LR = -600\,[\ln 0.9629 + \ln 0.9965] \approx 24.8$$. Above 15.5, so a real spread is hiding. Move the divider down.
- Divider after $$\hat\nu_1$$ ($$r \le 1$$): only the second score is left. $$LR = -600\,\ln 0.9965 \approx 2.1$$. Below 3.8, so only noise is left. Stop.
- Result: $$r = 1$$. One spread, with the weights of the eigenvector of $$\hat\nu_1$$. That is the spread we would trade.

And the other two columns of [Figure 10](#figure-10)? The test finds the right $$r$$ in all three. Three points for Johansen:

{% details Code: the trace test for the three columns of Figure 10 %}

```python
def trace_LR(scores, T, r):
    """(39): the scores after the first r, added up and scaled by T."""
    return -T * np.log(1 - np.asarray(scores)[r:]).sum()

line = coint_johansen(pair, det_order=0, k_ar_diff=1).cvt[:, 1]     # 5%
print("Figure 10        LR(0)   LR(1)   found")
for column, P in zip(("left", "middle", "right"), worlds):
    scores = eigh(*johansen_matrices(P))[0][::-1]    # highest first
    LR = [trace_LR(scores, len(P) - 1, r) for r in (0, 1)]
    found = next((r for r in (0, 1) if LR[r] < line[r]), 2)
    print(f"{column + ' column':13s}{LR[0]:9.1f}{LR[1]:8.1f}   r = {found}")
print(f"{'5% line':13s}{line[0]:9.1f}{line[1]:8.1f}")
```

{% enddetails %}

```text
Figure 10        LR(0)   LR(1)   found
left column        8.2     1.1   r = 0
middle column     24.8     2.1   r = 1
right column      34.9    11.4   r = 2
5% line           15.5     3.8
```

**The trick in short.** Random walks only get small scores ($$R^2$$), so the sum of their scores is small too. If the sum for our prices is much larger (above the 5% line), at least one recipe has a score that is too high for luck. The scores are ranked, so we move the divider down one step and test again. That way we not only reject the random walk, we also learn the number of independent recipes. Johansen uses the pile of $$LR$$. A real spread pushes $$LR$$ far to the right, so we reject the boring case *above* the line.

**Which 5% line?** The 5% lines come from simulated random walks. For the published lines, 15.5 and 3.8, these walks have a drift (a steady trend, as in a rising market). Without a drift, the lines are higher, about 18 and 8.2. This matters most for the last test, with one walk: 30% of the walks without a drift get above 3.8, but only 5% get above 8.2. So if your prices have no clear trend, use 18 and 8.2. (Added here, it is not in the paper.)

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

## How fast does it come back? The half-life {#how-fast-does-it-come-back-the-half-life}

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

<figure id="figure-12">
  <img src="/assets/img/pairs-trading/gap-halves.png" width="1298" height="796" loading="lazy" alt="Twelve single simulated spreads that start at 10 and scatter widely between minus 11 and 12, and the average of 5,000 spreads, which decays smoothly. Orange dots mark the average after each half-life of 23 steps: 10, 5, 2.5 and 1.25. The dotted formula 41 lies on the average.">
  <figcaption><strong>Figure 12.</strong> Simulated, with 1 + b = 0.97. A single spread is noisy. The average follows (41): 10, 5, 2.5, 1.25. Each halving takes the same 23 steps.</figcaption>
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

**How many half-lives does the test need?** The DF test can only notice a pull by watching the spread come back, again and again. What counts is how many half-lives fit in the sample, $$n/k_{1/2}$$ for $$n$$ steps. With only a few of them, the spread comes back a handful of times, and a random walk also does that by luck. This is the secret behind [Figure 5](#figure-5).

**Why count half-lives, if we have $$\tau$$?** After the fit, $$\tau$$ already tells us if the pull is real. The count helps in three cases:

- **Before the fit:** there is no $$\tau$$ yet, and we have to choose how long the formation window should be.
- **After a failed test:** $$\tau = -2.1$$ can mean "no pull", or a real pull that is too slow for this window.
- **Before the trade:** is the trading week long enough? With a half-life of 23 h, about 7 half-lives fit in, so the gap has time to come back. With a half-life of one week, only 1 fits in.

The plan: calculate the typical $$\tau$$ for a given number of half-lives, then turn it around. We know the $$\tau$$ that we need, the 1% line of −2.58, so we can solve for the number of half-lives. From the DF section we have

$$
\tau = \frac{\hat b}{SE},\qquad SE = \frac{\sigma}{\sqrt{\sum_t S_{t-1}^2}} \qquad (43)
$$

We want to calculate $$\tau$$ from the pull $$b$$ and the number of steps $$n$$ alone. The missing piece in (43) is the sum $$\sum_t S_{t-1}^2$$. For a spread with mean 0, the average of $$S_{t-1}^2$$ is about the variance $$V$$ of the spread, so the sum is about $$nV$$. That takes three small steps: find $$V$$, simplify it for a weak pull, and go from $$V$$ to the sum.

**First, the variance of a stationary spread.** Measure the spread from its level, so its mean is 0, and take the variance of both sides of $$S_t = \phi_1 S_{t-1} + \varepsilon_t$$:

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

Here is the formula against the simulation of [Figure 5](#figure-5) ($$n = 500$$):

**Table 12.** Formula (48) against the simulation: half-lives in the sample, typical $$\tau$$ and the share below the 1% line.
{: .table-caption #table-12}

| $$\phi_1$$ | Half-life $$k_{1/2}$$ | Half-lives in 500 steps | $$\tau$$ by formula | Median $$\tau$$, simulated | Share with $$\tau < -2.58$$ |
|---|---|---|---|---|---|
| 1 (random walk) | ∞ | 0 | 0 | −0.5 | 1% |
| 0.99 | 69 | 7 | −1.6 | −1.7 | 8% |
| 0.97 | 23 | 22 | −2.8 | −2.8 | 67% |
| 0.95 | 13.5 | 37 | −3.6 | −3.6 | 99% |

**Now turn it around.** The typical $$\tau$$ should reach the 1% line, −2.58. So $$0.59\sqrt{\text{half-lives}} = 2.58$$, which gives $$(2.58/0.59)^2 \approx 19$$ half-lives. There we catch about half of the real spreads, because the typical $$\tau$$ is the median. So a pair needs **about 20 half-lives** in the formation window to have a fair chance, and more to be caught almost always.

That was for a given spread. A pair that we fit ourselves has to beat the stricter Engle-Granger line, −3.90 at 1%, and $$0.59\sqrt{\text{half-lives}} = 3.90$$ gives about 44 half-lives.

Is the paper's window long enough? It is 3 months, about 2160 h. A 23 h half-life fits in about 94 times and is easy to detect. A one-week half-life fits in about 13 times and is often missed.

**Let's put the formula to the test.** Take samples of 250, 1,000 and 4,000 steps, with pulls chosen so that 4 to 70 half-lives fit in. Test each spread as it is (blue). Then hide it inside a pair, fit $$\beta$$, and test again (orange):

<figure id="figure-13">
  <img src="/assets/img/pairs-trading/half-lives.png" width="1241" height="811" loading="lazy" alt="Two panels against the number of half-lives in the sample, from 4 to 70. Left: the median tau falls from minus 1.4 to minus 5 along formula 48, and the markers for 250, 1,000 and 4,000 steps lie on top of each other. It crosses the dashed 1 percent line, minus 2.58, at 18 half-lives. Right: the share of spreads that pass the test, with tau below minus 2.58 for a given spread and below minus 3.90 for a fitted pair. A given spread reaches 50 percent at 18 half-lives, a fitted pair at 36.">
  <figcaption><strong>Figure 13.</strong> Simulated. (a) Each marker is the median τ of 1,500 spreads that really come back. At 18 half-lives it is on the 1% line, so half of the spreads are below the line and half are above. (b) The share of spreads below the line. They pass the test. At 18 half-lives it is 50%. A fitted pair needs 36, because its line is stricter. The three sample lengths lie on top of each other, so only the number of half-lives counts.</figcaption>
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
left.axhline(-2.58, color=GREY, lw=1.2, ls="--")
write(left, 73, -2.58, "1% line, −2.58", dx=0, dy=8, ha="right", color=GREY)
typical = power.groupby("halves")["tau"].mean()
half = np.interp(2.58, -typical, typical.index)      # tau on the line
left.plot(half, -2.58, "o", color=INK, ms=7, **RING)
write(left, half, -2.58, f"{half:.0f}", 6, 10, fontsize=11)
right.axhline(0.5, color=GREY, lw=1.2, ls="--")
for case, color, dx, dy in [("given", BLUE, -20, 8),
                            ("fitted", ORANGE, 7, -8)]:
    right.plot(caught[case], color=color, lw=1.6)
    half = np.interp(0.5, caught[case], caught.index)
    right.plot(half, 0.5, "o", color=INK, ms=7, **RING)
    write(right, half, 0.5, f"{half:.0f}", dx, dy, fontsize=11)
write(right, 3, 0.92, "given spread,\n" r"$\tau < -2.58$", dx=0)
write(right, 48, 0.66, "fitted pair,\n" r"$\tau < -3.90$", dx=0)

left.legend(loc="upper right")
right.set_yticks([0, 0.25, 0.5, 0.75, 1])
right.yaxis.set_major_formatter("{x:.0%}")
dress(left, r"(a) Typical $\tau$ (median)", "half-lives in the sample",
      note="Simulated: 1,500 spreads for each marker")
dress(right, "(b) Share of spreads that pass", "half-lives in the sample")
plt.show()
```

{% enddetails %}

In practice: three months are 2,160 hours. If 36 half-lives must fit in, the half-life is at most 60 hours. Slower pairs are missed more often than not, even when their pull is real.

### The continuous-time version (OU)

**Why do we need OU (short for Ornstein-Uhlenbeck)?** It gives us two things the strategy uses:

1. **A speed that does not depend on the bar size.** The slope $$b$$ is a pull per bar, so the same spread gives a different $$b$$ on 1-minute bars than on 1-hour bars. The OU speed $$\theta$$ is a pull per unit of time, so half-lives can be compared in hours, whatever the bars. (It is not the $$\theta$$ of the ESTAR switch (24). Greek letters must be expensive, because everybody reuses them.)
2. **The width of the spread**, $$\sigma/\sqrt{2\theta}$$: how far the spread typically strays from its level. The z-score in the trading strategy measures the spread in units of this width.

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

Read it as a rule for one short bar $$\Delta t$$:

$$
\begin{gathered}
\Delta S = \underbrace{\theta\,(\mu - S)\,\Delta t}_{\text{pull toward }\mu} \\
+ \underbrace{\text{kick of size } \sigma\sqrt{\Delta t}}_{\text{noise}} \qquad (50)
\end{gathered}
$$

**The pull part** is our regression (40) in a nicer suit: $$\theta\mu\,\Delta t - \theta\Delta t\,S = a + b\,S$$ gives $$b = -\theta\,\Delta t$$ and $$a = \theta\mu\,\Delta t$$. The two models are the same. OU only writes the per-bar numbers as a rate times $$\Delta t$$.

**The kick part: the Wiener process.** How does $$dW_t$$ in (49) become $$\sqrt{\Delta t}$$ in (50)? The Wiener process $$W_t$$ is the running sum of many small, independent, random kicks, and $$dW_t$$ is its change during $$dt$$. Over one bar, the change is $$\Delta W = W_{t+\Delta t} - W_t$$. The old kicks are in both terms and cancel, so $$\Delta W$$ is the sum of the new kicks in this bar.

**The math.** Say the bar has two independent kicks of size $$s$$, so $$\Delta W = k_1 + k_2$$. Square it: $$(k_1 + k_2)^2 = k_1^2 + k_2^2 + 2k_1k_2$$. Now take the average. The first two terms give $$s^2$$ each. The last one gives 0, because $$k_2$$ goes up or down whatever $$k_1$$ did. So the variance of the sum is $$2s^2$$, and its size is the square root of that, $$\sqrt2\,s$$, not $$2s$$. The variances add, not the sizes.

The same happens with time. Twice the time means twice as many kicks, so twice the variance, and $$W$$ is defined such that $$\operatorname{Var}(\Delta W) = \Delta t$$. Its size is again the square root, $$\sqrt{\Delta t}$$. So the kick $$\sigma\,\Delta W$$ has size $$\sigma\sqrt{\Delta t}$$, as in (50).

What goes wrong with another power of $$\Delta t$$? Suppose one kick over a step $$\Delta t$$ has size $$\Delta t^{\,q}$$. Over a time $$T$$ there are $$T/\Delta t$$ independent kicks, and their variances add:

$$
\operatorname{Var}\Big(\sum_{k=1}^{T/\Delta t}\Delta W_k\Big) = \frac{T}{\Delta t}\,\Delta t^{\,2q} = T\,\Delta t^{\,2q-1}
\;\xrightarrow{\ \Delta t\to 0\ }\;
\begin{cases}
0, & q > \tfrac12 \\
T, & q = \tfrac12 \\
\infty, & q < \tfrac12
\end{cases} \qquad (51)
$$

Only $$q = 1/2$$ keeps a finite, non-zero randomness as the bars shrink. Physicists know the Wiener process as Brownian motion, with the diffusion law $$\langle x^2\rangle \propto t$$. It starts at $$W_0 = 0$$, its increments over separate intervals are independent, and $$W_t - W_s \sim \mathcal N(0,\ t - s)$$. And $$\sigma$$ is the kick size per $$\sqrt{\text{unit time}}$$.

**Why does (49) say $$dW_t$$, and not $$dW_t/dt$$?** Because $$W$$ has no slope. Over a small step its slope is $$\Delta W/\Delta t \sim \Delta t^{-1/2}$$, which blows up as $$\Delta t \to 0$$. So $$W_t$$ has no derivative, and (49) is shorthand for an integral equation:

$$
S_T = S_s + \int_s^T \theta(\mu - S_u)\,du + \sigma\int_s^T dW_u \qquad (52)
$$

What is an integral against $$dW$$, then? It is called an **Itô integral**, the limit of sums $$\sum_k f(t_k)\,(W_{t_{k+1}} - W_{t_k})$$. There is one strict rule: the function $$f$$ is taken at the *start* of each step. In trading, $$f$$ is our position. If we choose it after the move, we earn money from pure noise. What a strategy! Sadly it has a name, **look-ahead bias**, and it is a classic way to fool yourself in a backtest.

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

**Now for real: solving (49).** Multiply by $$e^{\theta t}$$ again. But careful, with noise we must first check the product rule. In discrete steps, the change of a product is exact: $$\Delta(XY) = X\,\Delta Y + Y\,\Delta X + \Delta X\,\Delta Y$$. Itô's product rule keeps the last term: $$d(XY) = X\,dY + Y\,dX + dX\,dY$$. The term $$dX\,dY$$ survives only when both factors carry a $$dW$$, because $$(dW)^2 = dt$$.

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

<figure id="figure-14">
  <img src="/assets/img/pairs-trading/two-ways.png" width="1279" height="781" loading="lazy" alt="A simulated spread over 150 hours that starts at 25, far above its level of 10. A blue line is computed bar by bar. Orange dots, computed in one jump every 6 hours, all lie on the line. A dashed curve shows the smooth decay toward 10 without kicks.">
  <figcaption><strong>Figure 14.</strong> Simulated. The dots land on the line. So the spread is the path without kicks, plus every kick faded by its age. A kick from 23 hours ago counts half. A kick from last week is almost forgotten.</figcaption>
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

The width is the square root of this variance, so it is the **standard deviation** of the spread around its level. It is not $$\sigma$$, which is the size of the kicks.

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

The variance starts at 0 (at time $$s$$ we know where the spread is), grows, and settles at $$\sigma^2/(2\theta)$$. The width is the typical distance of the spread from home, $$\mu$$. A stronger pull (larger $$\theta$$) makes it narrower, and bigger kicks (larger $$\sigma$$) make it wider. In physics, it is a particle diffusing in a harmonic trap. $$Z^{score}_t$$ in (72) measures everything in units of this width.

A small warning, because they are easy to mix up: the half-life is a *time*, and the width is a *price*.

Let's fill the bucket bar by bar with (62), and compare it with (66) and with 20,000 simulated spreads:

<figure id="figure-15">
  <img src="/assets/img/pairs-trading/leaky-bucket.png" width="1323" height="781" loading="lazy" alt="Two panels over 150 hours. Left: 25 simulated spreads that start at 0, with two blue curves that open up to plus and minus one width, 4.1. Right: the variance. The simulated spreads, the bucket and the exact formula lie on top of each other, rise quickly and level off at 16.7. The variance of a random walk goes straight up and leaves the plot.">
  <figcaption><strong>Figure 15.</strong> Simulated. (a) 25 spreads that start at the level, with one width on each side. (b) The 20,000 spreads, the bucket and the exact formula agree. A random walk has no leak, so its variance never stops growing.</figcaption>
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

**What we really compute.** After all this math, everything comes from one fit of (40). Its slope is $$b = -\theta\,\Delta t$$ and its constant is $$a = \theta\mu\,\Delta t$$. The kick in one bar has size $$\sigma\sqrt{\Delta t}$$, and the regression measures it as the residual size $$\hat\sigma_\varepsilon$$:

$$
\begin{gathered}
\hat\theta = -\frac{\hat b}{\Delta t},\quad \hat\mu = -\frac{\hat a}{\hat b}, \\
\hat\sigma = \frac{\hat\sigma_\varepsilon}{\sqrt{\Delta t}},\quad \hat t_{1/2} = \frac{\ln 2}{\hat\theta} \qquad (67)
\end{gathered}
$$

### How much can we trust the half-life?

Take one-minute bars, $$\Delta t = 1$$ min (the paper does not state the unit), and a fitted slope $$\hat b = -5\times 10^{-4}$$:

$$
\begin{gathered}
\hat\theta = 5\times10^{-4}\ \text{min}^{-1} = 0.03\ \text{h}^{-1}, \\
\hat t_{1/2} = \frac{0.693}{5\times10^{-4}} = 1386\ \text{min} \approx 23.1\ \text{h} \qquad (68)
\end{gathered}
$$

How sure are we about these 23 hours? Not very, and the error is lopsided. If $$\hat b = -(5 \pm 2)\times 10^{-4}$$, then $$\lvert b\rvert = 7\times10^{-4}$$ gives 16.5 h (6.6 h shorter), and $$\lvert b\rvert = 3\times10^{-4}$$ gives 38.5 h (15.4 h longer). Because $$t_{1/2} \propto 1/\lvert b\rvert$$, an error in $$b$$ stretches the half-life more on the slow side. A spread may be much slower than it looks.

How wrong can one fit be? Simulate 4,000 spreads. All have the same true half-life, 23.1 hours, and only the kicks differ. Fit (40) to three weeks of hourly bars of each one. Every fit gives one slope $$\hat b$$, and from it one half-life, $$\ln 2/\lvert\hat b\rvert$$. That is one **estimate**. The first five are 24.1, 17.9, 12.6, 13.7 and 19.7 hours. Then do the same with three months:

<figure id="figure-16">
  <img src="/assets/img/pairs-trading/half-life-error.png" width="1212" height="734" loading="lazy" alt="Two overlapping histograms of 4,000 estimated half-lives, with a dashed line at the true value of 23.1 hours. With 3 weeks of data the pile is wide, peaks near 18 hours and has a long tail to the right. With 3 months it is narrower and peaks near 22 hours. 70 percent of the 3-week estimates and 57 percent of the 3-month estimates are too short.">
  <figcaption><strong>Figure 16.</strong> Simulated. Each pile holds 4,000 estimates, and the true half-life is always 23.1 hours. With three weeks of data, 7 out of 10 estimates are below it.</figcaption>
</figure>

{% details Code: 4,000 estimates of the same half-life %}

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

In the paper, $$\hat t_{1/2}$$ has two jobs, and a wrong estimate hurts both:

- **It picks the pair.** The shortest estimate wins. Look at the first three estimates above: 24.1, 17.9 and 12.6 hours. If these were three pairs, the strategy would pick the third one. But it is not faster than the others, because all three have the same true half-life, 23.1 hours. Its estimate is only the most wrong. So expect the chosen pair to be slower than it looks.
- **It sets the window** $$N$$ of the z-score, (74). An estimate that is too short gives a window that is too short.

**So what should we do?**

1. **Use a long formation window.** Three months give a smaller error than three weeks.
2. **Treat close estimates as equal.** A pair is not better because its estimate is a few hours shorter.
3. **Make $$N$$ longer than the estimate says.** If the window is too short, the average runs after the spread, and a real gap looks small.

## When to bet? The trading strategy {#when-to-bet-the-trading-strategy}

Now we have our tools: a test that says whether a spread comes back, and a half-life that says how fast. Time to place a bet. Each week, the strategy picks one spread and watches how far it strays from its recent average. When it strays far, we bet on its return. When it comes back, we close the bet. First, let's meet the market.

### Market, data and costs

**Table 14.** Market, sample and schedule of the paper.
{: .table-caption #table-14}

| Item | Value |
|---|---|
| Exchange | BitMEX. It traded only derivatives at the time, so selling short was as easy as buying. |
| Contracts | Perpetuals XBT/USD (label USD) and ETH/USD (labels ETHp, ETH(P)). Quarterly futures on ETH (labels ETH, ETH(F)), EOS, LTC, XRP, BCH, TRX and ADA. |
| Sample | 27 Sep 2018 to 2 Oct 2019, one-minute bars. |
| Schedule | Formation 3 months, trading 1 week, then roll forward 1 week. 39 trading weeks, the first one from 26 Dec 2018. |
| Unit of account | XBT (bitcoin). About 1 XBT of capital per week. |

The paper plays the game in three ways:

**Table 15.** The three scenarios of the paper.
{: .table-caption #table-15}

| Scenario | What is traded | Test |
|---|---|---|
| 1 | One pair per week, the passing pair with the shortest half-life | Engle-Granger (ADF) or KSS, at 1% |
| 2 | One basket per week, of up to 9 contracts | Johansen, at 10% |
| 3 | Each of the 28 pairs on its own, all year | None. It assumes the best pair is known in advance (hindsight). |

**Fees.** There are two ways to trade, and the difference will decide the whole story. A *maker* places a limit order that waits in the order book, and BitMEX even *paid* makers a small rebate. A *taker* is impatient: the market order fills at once, and it pays a fee:

$$
f_{\text{maker}} = -0.025\%,\qquad f_{\text{taker}} = +0.075\% \qquad (69)
$$

A pair trade has two legs, and each leg is opened and closed, so a round trip is 4 fills. The very same trade *earns* 0.10% of the money in each leg as a maker. As a taker, it *pays* 0.30%, plus the bid-ask spread (the gap between the buy price and the sell price).

In the paper, most trades are limit orders, and an order fills only if the quoted size is large enough. Real life is a bit meaner. Others may be ahead of you in the queue, and limit orders tend to fill just when the price moves against you.

### The weekly loop

Every week runs the same steps. The formation window picks and measures the spread, and the trading week trades it:

```
for each week w = 1, …, 39:
  formation window: previous 3 months of 1-minute bars
    1. weights      (1)   S_t = P¹_t − β P²_t − α   → β̂, α̂ by OLS
    2. stationary?  (5)–(17) ADF or (28) KSS at 1%, (34) Johansen at 10%
    3. speed        (67)  θ̂ = −b̂/Δt,  t½ = ln2/θ̂
    4. select       the passing spread with the smallest t½
  trading window: next week, β̂ and α̂ frozen
    5. window       (74)  N = 2/θ̂ − 1
    6. signal       (72)  Z_t = (S_t − S̄_t) / σ̂(S_t)
    7. trade        open at |Z| = 2, close at |Z| = 1
```

Scenario 3 skips the test and the choice, and its window is always one day. We did steps 1–4 in the last two sections. Steps 5–7 follow, after a short note on the weights.

### Spreads and weights

**The idea:** nobody sells you 0.48 of a contract. Contracts trade in whole units, so the weights of the spread must be whole numbers. When $$\lvert\hat\beta\rvert < 1$$, the paper divides the spread (1) by $$\lvert\hat\beta\rvert$$, and then rounds:

$$
S^{modified}_t = w_1P^1_t + w_2P^2_t + c,\qquad w_i \in \mathbb{Z} \qquad (70)
$$

With numbers: $$\hat\beta = 0.48$$ and $$\hat\alpha = 3$$ give $$S/0.48 = 2.08\,P^1 - P^2 - 6.25$$, so $$w_1 = 2$$, $$w_2 = -1$$ and $$c = -6.25$$. We trade 2 contracts of coin 1 against 1 of coin 2.

And for a basket of up to 9 contracts (Scenario 2):

$$
S_t = w_1P^1_t + w_2P^2_t + \cdots + w_9P^9_t,\qquad w_i \in \mathbb{Z},\quad \min_i\lvert w_i\rvert = 1 \qquad (71)
$$

These weights come from the Johansen test, scaled so that the smallest $$\lvert w_i\rvert$$ is 1, then rounded. A basket stays in the game if $$p < 10\%$$ and its unit value is below about 3 XBT. The one with the smallest $$t_{1/2}$$ is traded.

### Z-score: how far is far?

**The idea:** a gap of 10 dollars can be huge for one pair and nothing for another. It is better to measure the distance from the recent average in units of the spread's typical width. That is the z-score.

$$
\begin{gathered}
Z^{score}_t = \frac{S_t - \overline{S_t}}{\hat\sigma(S_t)},\quad \overline{S_t} = \frac1N\sum_{i=t-N+1}^{t}S_i, \\
\hat\sigma(S_t) = \sqrt{\frac{1}{N-1}\sum_{i=t-N+1}^{t}\big(S_i - \overline{S_t}\big)^2} \qquad (72)
\end{gathered}
$$

Both the average and the width are taken over the last $$N$$ bars. For example, with $$\overline{S_t} = 0$$ and $$\hat\sigma = 5$$, a spread at $$S_t = -10$$ has $$Z = -2$$: two widths below its average. (The paper prints $$S_i$$ in the numerator, but $$S_t$$ is meant.)

### The window $$N$$ from $$\hat\theta$$

**The idea:** how many bars should the average remember? Too few, and it runs after the spread, so a real gap looks small. Too many, and it is old news. The window $$N$$ must match the speed of the spread, so the paper gets it from the half-life.

**Step 1: an exponential average (EMA) with the half-life of the spread.** Each new bar gets weight $$\lambda$$, and the old average keeps the rest:

$$
\text{EMA}_t = \lambda S_t + (1 - \lambda)\,\text{EMA}_{t-1},\qquad 0 < \lambda < 1 \qquad (73)
$$

So an old bar loses a share $$\lambda$$ of its weight at every step, just as the gap of the spread loses a share $$\hat\theta$$ (per bar). With $$\lambda = \hat\theta$$, both have the same half-life.

**Step 2: a simple average with the same mean age.** The z-score (72) uses a simple average over $$N$$ bars. The mean age of these bars is $$(N-1)/2$$. In the EMA it is $$(1-\lambda)/\lambda$$. Set the two equal and solve for $$N$$:

$$
N = \frac{2}{\lambda} - 1 = \frac{2}{\hat\theta} - 1 \approx 2.9\,t_{1/2} \qquad (74)
$$

So the window is about three half-lives. A half-life of 23 h gives about 4,000 one-minute bars, close to 3 days. It is an elegant rule, but it is only a rule of thumb. It does not prove that this window earns the most.

### Trading rules

**The idea:** place the bet when the spread is 2 widths from its average, and close it when it is back within 1 width.

**Table 16.** The trading rules, with $$Z = Z^{score}$$.
{: .table-caption #table-16}

| Signal | Rule | In words |
|---|---|---|
| Enter long | $$Z_{t-2} > -2,\ Z_{t-1} < -2$$ | $$Z$$ falls through −2: buy coin 1, sell $$\hat\beta$$ of coin 2 |
| Exit long | $$Z_{t-2} < -1,\ Z_{t-1} > -1$$ | $$Z$$ rises through −1: close |
| Enter short | $$Z_{t-2} < +2,\ Z_{t-1} > +2$$ | $$Z$$ rises through +2: sell coin 1, buy $$\hat\beta$$ of coin 2 |
| Exit short | $$Z_{t-2} > +1,\ Z_{t-1} < +1$$ | $$Z$$ falls through +1: close |

The signal uses only $$Z_{t-1}$$ and $$Z_{t-2}$$, and the order is placed at $$t$$. No peeking. There is no stop-loss, an emergency exit for a spread that does not come back. (The paper prints $$t-1$$ and $$t-2$$ the other way round. That does not match its own text, so they were most likely interchanged in print.)

<figure id="figure-17">
  <img src="/assets/img/pairs-trading/paper-fig4.png" width="657" height="467" loading="lazy" alt="Three panels from the paper, one per trading week 33 to 35 in August 2019, for the pair XRP/XBT and ADA/XBT. Each shows the spread value, the open and close thresholds for long and short trades as drifting lines, and dots for open-long, open-short and close signals.">
  <figcaption><strong>Figure 17.</strong> Reproduced unchanged from Figure 4 of <a href="https://arxiv.org/abs/2109.10662">Tadi and Kortchemski (2021), arXiv:2109.10662</a>, under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a>. Paper's caption: "Pairs trading strategy backtesting during some trading weeks". The spread (blue) with the entry bands (solid) and exit bands (dashed). The bands move with the rolling mean.</figcaption>
</figure>

[Figure 17](#figure-17) shows the whole machine at work, in weeks 33–35 for XRP/XBT against ADA/XBT. The spread is of order $$10^{-6}$$ XBT per unit, and the $$\pm 2$$ and $$\pm 1$$ bands drift with the rolling mean. At first sight it is just a bunch of wiggly lines. Now we know what every one of them does.

## Is there any money in it? The results {#is-there-any-money-in-it-the-results}

(In the paper: §7–8.)

The moment of truth. Did the strategy make money? Is the result real? And where did the money come from?

The short answer: yes, it made money within the sample, and the result is well above noise. But much of the profit is maker rebates, small gifts from the exchange, and not trading. With taker fees instead, every version loses money.

**The Sharpe ratio** is how traders compare strategies. It measures return per unit of risk: the yearly return divided by the yearly swing of the returns (the risk-free rate is taken as 0):

$$
SR = \frac{R_{\text{ann}}}{\sigma_{\text{ann}}} \qquad (75)
$$

$$SR = 7$$ means that the yearly return is 7 times its yearly swing. Real strategies rarely sustain more than about 2. The 7 to 8 in [Table 17](#table-17) is extraordinary, and when something looks that good, it is worth checking twice.

**Table 17.** Reported results of Scenarios 1 and 2.
{: .table-caption #table-17}

| | Scenario 1 (ADF) | Scenario 1 (KSS) | Scenario 2 (Johansen) |
|---|---|---|---|
| Mean monthly return | 17.3% | 13.9% | Not reported |
| Months with a profit | About 90% | About 90% | Not reported |
| Share of profit from rebates | 35% | 26% | 56% (0.81 of 1.44 XBT) |
| $$\sigma_{\text{ann}}$$ | 30.0% | 25.8% | 24.7% |
| $$SR$$ | 6.96 | 6.57 | 7.94 |

The worst fall from a peak in Scenario 1 (the maximum drawdown) was about 0.15 XBT.

And here is Scenario 3, for five of the 28 pairs:

**Table 18.** Reported results of Scenario 3, for five of the 28 pairs.
{: .table-caption #table-18}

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
\frac{10.17}{34.72} = 0.29,\quad \frac{362.18}{17.77} = 20.38 \qquad (76)
\end{gathered}
$$

They fit. **Check two: could it be luck?** A Sharpe ratio measured over a short sample is itself noisy. Its standard error is about $$1/\sqrt{\text{years}}$$ (Lo, 2002, with $$T$$ in years and a small per-period Sharpe ratio $$SR_p$$). The sample is 39 weeks, about 0.75 years:

$$
\begin{gathered}
SE(SR) \approx \sqrt{\frac{1 + SR_p^2/2}{T}} \approx \frac{1}{\sqrt T} \\
= \frac{1}{\sqrt{0.75}} \approx 1.2 \\
\Rightarrow\ SR \approx 7.0 \pm 1.2 \qquad (77)
\end{gathered}
$$

Within the sample, the result is about 6 standard errors from zero. That is not luck. The open question is whether it can be repeated, and that depends on where the profit came from.

Let's hire some traders. Some have no skill, and some have a true Sharpe ratio of 7. We measure each of them over 39 weeks. Then we take the best of 28 traders with no skill, just as Scenario 3 takes the best of 28 pairs.

<figure id="figure-18">
  <img src="/assets/img/pairs-trading/sharpe-luck.png" width="1204" height="750" loading="lazy" alt="Three histograms of the measured Sharpe ratio. No skill: centred at 0, between about minus 3 and 3. The best of 28 with no skill: centred at 2.3, between about 1 and 4. True Sharpe ratio 7: centred at 7, between about 4 and 10.">
  <figcaption><strong>Figure 18.</strong> Simulated. The measurement is off by about ±1.2, as (77) says. A Sharpe ratio of 7 is far outside what luck gives. Choosing the best of 28 worthless pairs shows 2 to 3 from nothing.</figcaption>
</figure>

{% details Code: traders with and without skill %}

```python
rng = np.random.default_rng(41)

def measured_sharpe(true, shape):
    """Sharpe ratios (75), measured on 39 weeks of daily returns."""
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
1.44\ \text{XBT} = 0.81\ \text{(rebates)} + 0.63\ \text{(spread trades)} \qquad (78)
$$

More than half of it is rebates. That deserves a closer look.

### Where the profit comes from

<figure id="figure-19">
  <img src="/assets/img/pairs-trading/paper-fig5.png" width="667" height="600" loading="lazy" alt="Line chart from the paper, December 2018 to September 2019. Two solid lines show realised profit without commission profits for Scenario 1 with the ADF test (blue, ending near 1.0 XBT) and the KSS test (red, ending near 0.9 XBT). Two dotted lines show the commission profits (rebates), rising almost straight to about 0.55 XBT (ADF) and 0.33 XBT (KSS).">
  <figcaption><strong>Figure 19.</strong> Reproduced unchanged from Figure 5 of <a href="https://arxiv.org/abs/2109.10662">Tadi and Kortchemski (2021), arXiv:2109.10662</a>, under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a>. Paper's caption: "Pairs trading strategy P&amp;L in the first scenario". Solid lines: profit from the spread trades. Dotted lines: rebates, which rise almost in a straight line.</figcaption>
</figure>

[Figure 19](#figure-19) is from the paper. It draws Scenario 1's realised PnL without rebates and the rebates as separate lines. Read off at the end of the sample (±0.02 XBT), it gives:

**Table 19.** Scenario 1 profit split into spread PnL and rebates, read from [Figure 19](#figure-19).
{: .table-caption #table-19}

| Scenario 1 | Spread PnL (XBT) | Rebates (XBT) | Total (XBT) | Total / 9 months | Rebate share |
|---|---|---|---|---|---|
| ADF | ≈ 1.00 | ≈ 0.55 | ≈ 1.55 | 17.2% (reported 17.3%) | 35% (reported 35%) |
| KSS | ≈ 0.92 | ≈ 0.33 | ≈ 1.25 | 13.9% (reported 13.9%) | 26% (reported 26%) |

<figure id="figure-20">
  <img src="/assets/img/pairs-trading/paper-fig6.png" width="667" height="591" loading="lazy" alt="Bar chart from the paper of monthly returns from January to September 2019 for Scenario 1 with ADF (blue), Scenario 1 with KSS (yellow) and Scenario 2 with Johansen (magenta). Most months are positive, between about 4% and 24%. April 2019 is negative for all three, and Scenario 2 has one month near 46% in March.">
  <figcaption><strong>Figure 20.</strong> Reproduced unchanged from Figure 6 of <a href="https://arxiv.org/abs/2109.10662">Tadi and Kortchemski (2021), arXiv:2109.10662</a>, under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a>. Paper's caption: "Monthly return in the first and second scenarios". Each month has three bars: Scenario 1 with ADF, Scenario 1 with KSS, and Scenario 2.</figcaption>
</figure>

The totals match the reported monthly returns, so those returns include the rebates. (Read by eye, the nine monthly bars of [Figure 20](#figure-20) average about 10.5% (ADF) and 9.4% (KSS), closer to the spread PnL alone.) The rebate line is almost straight. It adds return but little volatility, which is candy for a Sharpe ratio. At the same $$\sigma_{\text{ann}}$$, without rebates:

$$
\begin{gathered}
SR_{\text{ADF}} \approx \frac{12\times(1.00/9)}{30.0\%} \approx 4.4, \\
SR_{\text{KSS}} \approx \frac{12\times(0.92/9)}{25.8\%} \approx 4.8 \qquad (79)
\end{gathered}
$$

Still good, but this pretends that trading is free. **What if the trades had paid taker fees?** The rebates tell us how much was traded. Step by step, for Scenario 1 with ADF:

1. The rebates are 0.55 XBT, at 0.025% per maker fill. So the maker trading volume $$N_{\text{maker}}$$ was at least 0.55 / 0.025% = 2,200 XBT.
2. Paying the taker fee of 0.075% on that volume instead costs at least 1.65 XBT.
3. But the spread trades earned only 1.00 XBT. So the result turns into a loss of at least 0.65 XBT.
4. The strategy breaks even only if the fee per fill is below 1.00 / 2,200 = 0.045%.

Now the same in formulas. It is "at least" because the few market orders paid fees, which reduce the net rebate:

$$
N_{\text{maker}} \ge \frac{\text{rebates}}{0.025\%} \qquad (80)
$$

Pay the taker fee on that volume instead, with $$f^*$$ the break-even fee per fill:

$$
\begin{gathered}
\text{PnL}_{\text{taker}} \le \text{PnL}_{\text{spread}} - 0.075\%\,N_{\text{maker}}, \\
f^* \le \frac{\text{PnL}_{\text{spread}}}{N_{\text{maker}}} \qquad (81)
\end{gathered}
$$

With (80) and (81) we can draw the profit of all three versions at any fee:

<figure id="figure-21">
  <img src="/assets/img/pairs-trading/any-fee.png" width="1516" height="812" loading="lazy" alt="Three falling lines: the profit over 39 weeks in XBT against the fee per fill, from the maker rebate of minus 0.025 percent to 0.08 percent. At the maker rebate all three are between 1.2 and 1.6. Scenario 2 crosses zero at 0.019 percent, Scenario 1 with ADF at 0.045 percent and Scenario 1 with KSS at 0.070 percent, all before the taker fee of 0.075 percent.">
  <figcaption><strong>Figure 21.</strong> The paper's profit at any fee, from (80) and (81). At the maker rebate on the left, all three versions earn. All three lines cross zero before the taker fee on the right. The basket (Scenario 2) has the best Sharpe ratio in the paper and is the most fragile: it breaks even at 0.019% per fill.</figcaption>
</figure>

{% details Code: the profit at any fee %}

```python
TAKER = 0.00075                                      # (69)
paper = {"Scenario 1, ADF": (1.00, 0.55),            # spread PnL, rebates
         "Scenario 1, KSS": (0.92, 0.33), "Scenario 2": (0.63, 0.81)}
for pnl, rebates in paper.values():                  # rows of Table 20
    volume = rebates / 0.00025                       # (80)
    fees = TAKER * volume
    print(round(volume), round(fees, 2), round(pnl - fees, 2),
          f"{pnl / volume:.3%}")                     # (81)

# --- plot
fee = np.array([-0.00025, 0.0008])                   # from rebate to taker
fig, ax = plt.subplots(figsize=(7.4, 3.9))
ax.axhline(0, color=GREY, lw=1)
for name, color in zip(paper, (BLUE, AQUA, ORANGE)):
    pnl, rebates = paper[name]
    volume = rebates / 0.00025
    profit = pnl - fee * volume                      # (81) at any fee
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

**Table 20.** Upper bounds on the profit if every trade paid taker fees.
{: .table-caption #table-20}

| (XBT) | $$\text{PnL}_{\text{spread}}$$ | Rebates | $$N_{\text{maker}}$$ | Taker fees | $$\text{PnL}_{\text{taker}}$$ | $$f^*$$ |
|---|---|---|---|---|---|---|
| Scenario 1, ADF | 1.00 | 0.55 | ≥ 2,200 | ≥ 1.65 | ≤ −0.65 | ≤ 0.045% |
| Scenario 1, KSS | 0.92 | 0.33 | ≥ 1,320 | ≥ 0.99 | ≤ −0.07 | ≤ 0.070% |
| Scenario 2 | 0.63 | 0.81 | ≥ 3,240 | ≥ 2.43 | ≤ −1.80 | ≤ 0.019% |

About 2,200 XBT of maker volume on about 1 XBT of capital is roughly 56 XBT traded per week. The same money goes round and round, so no wonder the fee decides everything. With taker fees, all three versions lose money, even before counting the bid-ask spread that market orders pay. The edge exists only with maker fills and rebates.

<figure id="figure-22">
  <img src="/assets/img/pairs-trading/paper-fig7.png" width="667" height="590" loading="lazy" alt="Line chart from the paper of Scenario 2 profit by contract, December 2018 to September 2019. TRX ends highest near 0.41 XBT, ADA near 0.37 and XRP near 0.29. ETH, ETHp, BCH and LTC end lower, and USD and EOS end slightly below zero.">
  <figcaption><strong>Figure 22.</strong> Reproduced unchanged from Figure 7 of <a href="https://arxiv.org/abs/2109.10662">Tadi and Kortchemski (2021), arXiv:2109.10662</a>, under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a>. Paper's caption: "P&amp;L of the second scenario separately for each coin". Three contracts, TRX, ADA and XRP, carry most of the basket's profit.</figcaption>
</figure>

Which coins did the work? Scenario 2's profit by contract, read from the end of [Figure 22](#figure-22) (±0.01 XBT): TRX 0.41, ADA 0.37, XRP 0.29, ETH future 0.19, ETH perpetual 0.11, BCH 0.08, LTC 0.04, XBT perpetual −0.02, EOS −0.04. The sum is 1.43 (reported 1.44). TRX, ADA and XRP give 1.07 XBT, about 74% of the total.

## So, are we rich now? {#so-are-we-rich-now}

Not yet :) But here is what to take home:

- **The idea works on paper.** The method finds real mean reversion in crypto spreads.
- **The fees decide.** The paper's profit depends on maker rebates and on optimistic limit-order fills.
- **It is very easy to fool yourself.** Fit first and test with the wrong table. Pick the best of 28. Peek at the next kick. Each of these finds something that is not there.

A fair test needs taker costs, realistic fills and out-of-sample data (prices that the fit has not seen). That is the next step: a walk-forward backtest. Wish us luck. Or better, wish us a result that does not need any.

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
