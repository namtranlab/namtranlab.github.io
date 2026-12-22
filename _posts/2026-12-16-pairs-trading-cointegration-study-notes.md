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
---

> Masood Tadi and Irina Kortchemski, *Evaluation of Dynamic Cointegration-Based Pairs Trading Strategy in the Cryptocurrency Market*, Studies in Economics and Finance (2021). [arXiv:2109.10662](https://arxiv.org/abs/2109.10662)

## Notation {#notation}

### Symbols table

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

## The big picture {#the-big-picture}


First we need to understand what is spread: A spread is a fixed combination of prices. For example, for a pair of coins we have spread:

$$
S_t = P^1_t - \beta P^2_t - \alpha \qquad (1)
$$

| Term | Meaning |
|---|---|
| $$P^1_t,\ P^2_t$$ | Prices of coin 1 and coin 2 at time $$t$$ |
| $$\beta$$ | Hedge ratio: units of coin 2 held against one unit of coin 1 |
| $$\alpha$$ | Constant that centres the spread around 0 |

$$\beta$$ and $$\alpha$$ are fitted by OLS on the formation window and then frozen for the trading week (Engle-Granger, in the cointegration section).

To be tradeable, the spread needs to be **stationary** (it moves around a fixed level and keeps coming back to it). Coin prices are not stationary (they wander with no fixed level), but if two coins are tied together, their spread may be stationary (the two prices are then **cointegrated**). The strategy is to find coin pairs, or baskets of coins, whose spread is stationary. The rule is buy the spread when it is unusually low, sell it when it is unusually high, and close when it is back near its mean.

<figure>
  <img src="/assets/img/pairs-trading/trading-the-spread.png" alt="Simulated example in two panels. Top: the price of coin 1 and twice the price of coin 2 plus 5 wander upward together, and the small vertical gap between the two lines is the spread. Bottom: the spread moves around zero between dashed lines at plus and minus 4 (Z equals plus or minus 2) and dotted lines at plus and minus 2 (Z equals plus or minus 1). It is sold when it rises through plus 4, bought when it falls through minus 4, and each trade is closed when it crosses back through plus or minus 2.">
  <figcaption>Simulated example (β = 2, α = 5). Top: each price wanders, but the two move together. Bottom: sell the spread when it rises through Z = +2, buy it when it falls through Z = −2, and close when it comes back through Z = ±1. </figcaption>
</figure>

One unit of the spread is 1 unit of coin 1 against $$\beta$$ units of coin 2, with opposite signs:

| Position | Coin 1 | Coin 2 | Profits when |
|---|---|---|---|
| Long (buy) the spread, $$q = +1$$ | Buy 1 | Sell $$\beta$$ | $$S_t$$ rises |
| Short (sell) the spread, $$q = -1$$ | Sell 1 | Buy $$\beta$$ | $$S_t$$ falls |

Opening at $$t_o$$ and closing at $$t_c$$ gives

$$
\text{PnL} = q\Big[\big(P^1_{t_c} - P^1_{t_o}\big) - \beta\big(P^2_{t_c} - P^2_{t_o}\big)\Big] = q\,\big(S_{t_c} - S_{t_o}\big) \qquad (2)
$$

### What the method needs

Four ingredients, each one part of the paper:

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

<figure>
  <img src="/assets/img/pairs-trading/pull-is-the-slope.png" alt="Two scatter plots of the next move of a series against where the series was, each with a fitted line through the origin. Left, a stationary series with phi equal to 0.8: the cloud tilts down, with fitted slope minus 0.19 and t-value minus 6.5. Right, a random walk: the cloud is flat, with slope minus 0.001 and t-value minus 0.2, and it spreads over a much wider range of positions.">
  <figcaption>Simulated example. Each point is one step: where the series was (horizontal) and how it moved next (vertical). (a) Stationary: high values tend to fall and low values to rise, so the cloud tilts down. The slope is 6.5 standard errors below 0. (b) Random walk: the next move does not depend on where the walk was, so the cloud is flat. The random walk also wanders much further from 0 (note the wider horizontal axis).</figcaption>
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

It is worth noting that $$\tau$$ is itself random. With the same $$x_t$$, a new set of kicks $$\varepsilon_t$$ gives a new series $$y_t$$, and so a new $$\tau$$. Repeat this many times with no real pull ($$\gamma_1 = 0$$) and the $$\tau$$ values form a distribution. In the usual t-test, with $$x_t$$ fixed, it is the normal bell curve (a weighted sum of independent normal kicks is normal, and with few points it is a Student-t). The next part shows why our case is different.

### The null distribution and critical values

**Idea:** even a pure random walk shows some pull by luck. Simulate many random walks, see how large $$\tau$$ gets by chance, and only believe a pull that is larger than that (the critical value).

<figure>
  <img src="/assets/img/pairs-trading/null-distribution.png" alt="Histogram of the t-value tau from 10,000 simulated random walks. The histogram peaks near minus 0.5 and sits to the left of a dashed normal bell curve centred at 0. A solid vertical line at minus 1.95 marks the Dickey-Fuller critical value. The bars to its left, 5.1 percent of the walks, are dark. A dotted line at minus 1.645 marks the normal-table cut, which 10.1 percent of the walks would pass.">
  <figcaption>Simulated: 10,000 random walks of 500 steps. The pile of τ leans left of the normal bell curve: even with no pull, the measured slope tends to come out slightly negative. Cutting the pile at −1.95 lets 5% of random walks through by luck. The normal-table cut at −1.645 would let through about 10%.</figcaption>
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

| True $$\phi_1$$ | Median $$\tau$$ | DF says stationary ($$\alpha = 10\%$$) | DF says stationary ($$\alpha = 5\%$$) | DF says stationary ($$\alpha = 1\%$$) |
|---|---|---|---|---|
| 1 ($$H_0$$) | −0.5 | 10% | 5% | 1% |
| 0.99 | −1.7 | 53% | 32% | 8% |
| 0.97 | −2.8 | 100% | 97% | 69% |
| 0.95 | −3.6 | 100% | 100% | 99% |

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

The test is the same four steps with the same lines: $$\tau$$ is the t-statistic of the $$S_{t-1}$$ coefficient, and the extra terms do not change the table. In practice $$p$$ is chosen automatically (statsmodels' `adfuller` uses AIC by default). With a constant in the regression, $$\tau_{10\%}, \tau_{5\%}, \tau_{1\%} \approx -2.57, -2.86, -3.43$$.

### Engle-Granger: fit, then test

**Idea:** the DF test checks a spread we already have. For a pair we do not have it yet: the spread depends on the hedge ratio $$\beta$$ (and $$\alpha$$), and with the wrong $$\beta$$ even two truly tied coins give a wandering spread. Engle-Granger works in two steps: choose $$\beta$$ and $$\alpha$$ by regression (the tidiest spread in the formation window, and the hedge ratio we will trade), then run the DF test on that spread. The paper does this every week for every pair of coins and keeps the pairs that pass at 1%. The catch: the fit makes the spread look tidy even for unrelated coins, so the test needs a stricter bar, −3.34 instead of −1.95 at 95% (with $$\beta$$ fixed in advance, such as $$\beta = 1$$, the plain DF lines apply).

<figure>
  <img src="/assets/img/pairs-trading/eg-fit-then-test.png" alt="Two panels. Top: one unrelated random walk, shown minus its mean, drifts and crosses zero once, while the spread built from it and a second unrelated walk with a fitted hedge ratio crosses zero 31 times. Bottom: two overlapping histograms of the t-value. The Engle-Granger one, where the hedge ratio is fitted first, sits about 1.5 to the left of the Dickey-Fuller one. The Engle-Granger 5 percent line is at minus 3.34, while the Dickey-Fuller line at minus 1.95 would pass 56 percent of unrelated pairs.">
  <figcaption>Simulated. (a) Two unrelated random walks: one of them alone crosses its mean once, but the spread built with the fitted hedge ratio crosses zero 31 times and gets τ = −2.69, enough to pass the DF 99% line (−2.58). (b) Over 10,000 runs, fitting β moves the pile of τ left: the Engle-Granger 5% line is −3.34, while the DF line −1.95 would pass 56% of unrelated pairs.</figcaption>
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

Each row of the next table is a **null procedure**: the steps simulated under the boring case $$H_0$$ (no pull, or no link), repeated $$M = 10^4$$ times on series of $$n = 500$$ steps. The columns describe the resulting pile of $$\tau$$: its median and its cut lines.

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

In-sample versus out-of-sample: $$\hat\beta, \hat\alpha$$ minimise $$\sum_t \hat S_t^2$$ in the formation window only. In the trading week nothing forces $$\hat S_t$$ toward 0.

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

<figure>
  <img src="/assets/img/pairs-trading/estar-pull.png" alt="Two panels against the gap S from minus 30 to 30, with the band from minus 10 to 10 shaded. Top: the switch G. Linear (DF) is 1 everywhere. The band switch is 0 inside the band and 1 outside. ESTAR rises smoothly from 0 at the centre to 1 far away. Bottom: the pull, the expected next move. The linear pull is a straight line through 0. The band model is flat at 0 inside the band and follows the line outside. ESTAR is nearly flat near 0, like a cubic, and joins the line far away.">
  <figcaption>The three switches, with γ₁ = −0.1, band c = 10 and θ = 0.01. (a) The switch G. (b) The pull γ₁GS, which is panel (a) times the straight blue line. For large gaps all three agree. Near the level they differ: DF pulls a little, the band model does not pull at all, and ESTAR pulls almost nothing.</figcaption>
</figure>

With $$c = 0$$:

$$
\Delta S_t = \gamma_1\big(1 - e^{-\theta S_{t-1}^2}\big)\,S_{t-1} + \varepsilon_t \qquad (24)
$$

The pull of ESTAR grows like $$S^3$$ near 0 and becomes the linear pull far away (green line in panel b):

$$
\mathbb{E}[\Delta S_t \mid S_{t-1}] = \gamma_1 G(S_{t-1})\,S_{t-1} \approx
\begin{cases}
\gamma_1\theta\,S_{t-1}^3, & \theta S_{t-1}^2 \ll 1 \\
\gamma_1\,S_{t-1}, & \theta S_{t-1}^2 \gg 1
\end{cases} \qquad (25)
$$

In physics terms, the pull is a force. The linear pull $$\gamma_1 S$$ of (5) is a spring force, so its potential is a parabola, $$V \propto S^2$$. The ESTAR pull near 0 is $$\gamma_1\theta S^3$$, so its potential is $$V \propto S^4$$: a bowl with a much flatter bottom. Panel (b) plots the force, not the potential.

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

The same t-statistic, with $$x_t = S_{t-1}^3$$:

$$
\begin{gathered}
\hat\delta = \frac{\sum_t S_{t-1}^3\,\Delta S_t}{\sum_t S_{t-1}^6}, \\
\tau = \frac{\hat\delta}{SE(\hat\delta)} \qquad (29)
\end{gathered}
$$

Each point enters the fit with weight $$x_t^2 = S_{t-1}^6$$. This weight grows very fast with distance, so KSS listens mostly to the large gaps.

The test follows the same four steps. Only step 1 changes: it runs the simulated random walks through the $$S_{t-1}^3$$ regression.

The Engle-Granger lesson applies again: the simulation must copy the procedure we actually run. If the spread is given, the lines are close to the published KSS (2003) table (first row). The paper applies KSS to the fitted spread $$\hat S_t$$, and that needs the stricter lines of the second row:

| Null procedure ($$n = 500$$, $$M = 10^4$$) | Median $$\tau$$ | $$\tau_{10\%}$$ | $$\tau_{5\%}$$ | $$\tau_{1\%}$$ |
|---|---|---|---|---|
| KSS: one random walk used as $$S_t$$ | −0.98 | −1.92 | −2.19 | −2.79 |
| KSS: two independent walks, fit (1), test $$\hat S_t$$ | −2.07 | −3.01 | −3.30 | −3.86 |

If the fitted spread is judged by the first-row line at 1% (−2.79), about 18% of unrelated pairs pass, not 1%. The paper does not say which lines it used.

Power, simulated ($$n = 500$$, $$\alpha = 5\%$$):

| True model | ADF | KSS |
|---|---|---|
| Linear, $$\phi_1 = 0.97$$ | 97% | 76% |
| ESTAR (24), $$\gamma_1 = -1$$, $$\theta = 0.0003$$ | 68% | 86% |

Each test wins on its own kind of pull. ADF catches the linear pull more often, and KSS catches the ESTAR pull more often. Neither test is better overall.

In the paper, Scenario 1 is run twice at the 1% level, once with ADF and once with KSS. The Sharpe ratios are close, 6.96 and 6.57, as the power table suggests.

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

| $$r = \operatorname{rank}(\Pi)$$ | $$\Pi$$ | Meaning |
|---|---|---|
| 0 | $$\Pi = 0$$ | No pull on the levels: every combination wanders, no cointegration |
| $$0 < r < n$$ | $$\Pi = \mathbf{a}\,\mathbf{w}^\top$$, with $$\mathbf{a}$$ and $$\mathbf{w}$$ of size $$n\times r$$ | $$r$$ independent recipes (the columns of $$\mathbf{w}$$), each giving a stationary spread |
| $$n$$ | Full rank | $$\mathbf{P}_t$$ itself stationary |

"Independent" means that no recipe can be built from the others. Take three coins A, B and C, where A − B and B − C both come back to their level. A − C comes back too, but it is only the sum of the first two, so it is not counted: $$r = 2$$.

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

**How $$r$$ is found.** The rank cannot be read off the estimate $$\hat\Pi$$. Noise makes its rows never exactly proportional, so $$\hat\Pi$$ always has full rank. The question is whether the extra directions are real or noise.

Johansen scores every recipe $$\mathbf{w}$$. The score $$\hat\nu$$ is the $$R^2$$ of a prediction: the share of the next price moves that you can guess from that recipe's spread.

1. **Pick a recipe, build its spread.** Compute $$S_{t-1} = \mathbf{w}^\top\mathbf{P}_{t-1}$$ at every step. That gives one number per step, as in DF.
2. **Ask whether this spread tells us the next moves.** Regress the next moves $$\Delta\mathbf{P}_t$$ on $$S_{t-1}$$. The share of the moves it explains is the score. (With several coins, it is the share for the mix of their moves that this spread predicts best.)
   - $$\hat\nu = 0$$: knowing $$S$$ tells nothing about the next move. It is all random kicks.
   - $$\hat\nu = 0.2$$: knowing $$S$$ explains 20% of the next moves. The other 80% are kicks.
   - $$\hat\nu = 1$$: knowing $$S$$ gives the next move exactly. That never happens with real data, so $$\hat\nu < 1$$.
3. **Compare two recipes.** Take two coins whose true spread is $$P^1 - P^2$$:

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

Each test is the same four steps as before. The boring case of the first test, $$r = 0$$, is $$n$$ independent random walks, the Engle-Granger null for $$n$$ coins. Step 1 simulates it, runs the whole recipe search and records $$LR$$, and the 95% quantile is the line. The logic is the same as ADF, only the number differs. ADF uses the distribution of the t-value $$\tau$$ under the boring case: a real pull pushes $$\tau$$ far to the left, so we reject when it falls below the line. Johansen uses the distribution of $$LR$$: a real spread pushes $$LR$$ far to the right, so we reject when it rises above the line.

One detail (added here): the published lines 29.8 and 15.5 are for walks **with a drift**, like prices in a rising market. For walks without a drift, a simulation gives about 32 and 18. Judged by the published lines, about 8% and 12% of those walks pass, not 5%.

**A caution.** With $$n$$ fitted weights, chance alone more easily produces a spread that looks stationary. This is the Engle-Granger lesson again: with 3 coins instead of 2, the EG 5% line moves from −3.34 to −3.74. Johansen's lines already allow for fitting $$\mathbf{w}$$. They do not allow for the search on top: the paper tries many baskets every week and keeps the best one.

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

| Steps $$k$$ | 0 | 1 | 10 | 23 | 46 |
|---|---|---|---|---|---|
| Expected gap | 10 | 9.7 | 7.4 | **5.0** | 2.5 |

The gap halves after about 23 steps, and halves again after 23 more. Setting $$(1 + b)^k = 1/2$$ gives the half-life in steps:

$$
k_{1/2} = \frac{-\ln 2}{\ln(1 + b)} \approx \frac{\ln 2}{\lvert b\rvert} \qquad (39)
$$

The shortcut $$\ln 2/\lvert b\rvert$$ is accurate when the pull per step is small, which is always the case on minute data:

| $$1 + b$$ | 0.5 | 0.9 | 0.99 | 0.999 |
|---|---|---|---|---|
| Exact $$-\ln 2/\ln(1+b)$$ | 1.00 | 6.58 | 68.97 | 692.8 |
| Shortcut $$\ln 2/\lvert b\rvert$$ | 1.39 | 6.93 | 69.31 | 693.1 |

**Half-life and the DF power table.** The test sees a pull only by watching the spread come back, again and again. So what matters is how many half-lives fit in the sample. A spread with few half-lives comes back only a handful of times, as a random walk also does by luck.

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

**How to read the table.** The catch rate comes from comparing the typical $$\tau$$ with the DF 1% line, $$-2.58$$ (99% confidence, from the DF table). Each sample's $$\tau$$ scatters around the typical value, because the kicks are random. When the typical $$\tau$$ sits at the line, about half the samples cross it. The further past the line, the closer the catch rate is to 100%. The further short of it, the closer to 0%.

The formula against the simulated power table ($$n = 500$$):

| $$\phi_1$$ | Half-life $$k_{1/2}$$ | Half-lives in 500 steps | $$\tau$$ by formula | Median $$\tau$$, simulated | DF says stationary (1% level) |
|---|---|---|---|---|---|
| 1 (random walk) | ∞ | 0 | 0 | −0.5 | 1% |
| 0.99 | 69 | 7 | −1.6 | −1.7 | 8% |
| 0.97 | 23 | 22 | −2.7 | −2.8 | 69% |
| 0.95 | 13.5 | 37 | −3.6 | −3.6 | 99% |

So the formula's real use is for cases nobody simulated: other pairs, windows and bar sizes. Count the half-lives, get the typical $$\tau$$, and compare it with the line. The typical $$\tau$$ reaches the 1% line (−2.58) when $$0.59\sqrt{\text{half-lives}} = 2.58$$, at about 19 half-lives, where about half the real spreads are caught. So a pair needs **about 20 half-lives** in the formation window to be detected reliably, and more to be caught almost always.

This is for a given spread. A fitted pair spread is judged by the stricter Engle-Granger line, −3.90 at 1%, and $$0.59\sqrt{\text{half-lives}} = 3.90$$ gives about 44 half-lives. Fitting also makes a real spread look a little tidier, which helps, so the true number is somewhat lower. Roughly, a fitted pair needs about twice as many half-lives, around 40. The paper's window is 3 months, about 2160 h. A 23 h half-life fits about 94 times and is easy to detect. A one-week half-life fits about 13 times and is often missed. Shorter bars do not help: what counts is the number of half-lives, not the number of bars.

### The continuous-time version (OU)

**Why OU, after the last part?** The last part already gives the half-life, from the DF slope $$b$$ and (39). Nothing new is needed to compute it. The OU model adds three things the strategy uses:

1. **A speed that does not depend on the bar size.** The slope $$b$$ is a pull per bar, so the same spread gives a different $$b$$ on 1-minute bars than on 1-hour bars. The OU speed $$\theta$$ is a pull per unit of time, so half-lives can be compared in hours, whatever the bars.
2. **The width of the spread**, $$\sigma/\sqrt{2\theta}$$: how far the spread typically strays from its level. The z-score in the trading strategy measures the spread in units of this width.
3. **The paper's language.** The paper states the model as an OU process and sets the z-score window from $$\theta$$, (76)–(77).

Start with the first point. Take a spread whose gap closes 3% per hour:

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

**Why (46) is written with $$dW_t$$, not $$dW_t/dt$$.** The slope of $$W$$ over a step is $$\Delta W/\Delta t \sim \Delta t^{-1/2}$$, which blows up as $$\Delta t \to 0$$. So $$W_t$$ has no derivative, and (46) is shorthand for an integral equation:

$$
S_T = S_s + \int_s^T \theta(\mu - S_u)\,du + \sigma\int_s^T dW_u \qquad (49)
$$

An integral against $$dW$$ (an Itô integral) is the limit of sums $$\sum_k f(t_k)\,(W_{t_{k+1}} - W_{t_k})$$. The function $$f$$ is taken at the start of each step: it may use the past, never the kick that comes next.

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

### Example

One-minute bars, $$\Delta t = 1$$ min, and $$\hat b = -5\times 10^{-4}$$:

$$
\begin{gathered}
\hat\theta = 5\times10^{-4}\ \text{min}^{-1} = 0.03\ \text{h}^{-1}, \\
\hat t_{1/2} = \frac{0.693}{5\times10^{-4}} = 1386\ \text{min} \approx 23.1\ \text{h} \qquad (66)
\end{gathered}
$$

The half-life is uncertain, and the uncertainty is lopsided. If $$\hat b = -(5 \pm 2)\times 10^{-4}$$, then $$\lvert b\rvert = 7\times10^{-4}$$ gives 16.5 h (6.6 h shorter), and $$\lvert b\rvert = 3\times10^{-4}$$ gives 38.5 h (15.4 h longer). Because $$t_{1/2} \propto 1/\lvert b\rvert$$, an error in $$b$$ stretches the half-life more on the slow side. A spread may be much slower than it looks.

The paper uses $$\hat t_{1/2}$$ twice: to select the spread (smallest $$t_{1/2}$$) and to set the z-score window, (76)–(77). It does not state the unit of $$\Delta t$$.

## The trading strategy {#the-trading-strategy}

Paper §3–4 and §6.

The last two sections built the tools: a test that says whether a spread comes back, and a half-life that says how fast. This section turns them into a strategy. Each week, the strategy picks one spread, watches how far it strays from its recent average, bets on its return when it strays far, and closes the bet when it comes back. First, the market it trades in.

### Market, data and costs

| Item | Value |
|---|---|
| Exchange | BitMEX. It traded only derivatives at the time, so selling short was as easy as buying. |
| Sample | 27 Sep 2018 to 2 Oct 2019. One-minute bars of close, volume, best bid and best ask. |
| Schedule | Formation 3 months, trading 1 week, then roll forward 1 week. The trading weeks start from 26 Dec 2018 to 18 Sep 2019, 39 weeks in all. |
| Unit of account | XBT (bitcoin). About 1 XBT of capital per week. |
| Software | Python (statsmodels, arch). R for the nonlinear tests. |

| Contract | Type | Quoted in | Label in results |
|---|---|---|---|
| XBT/USD | Inverse perpetual | USD, settled in XBT | USD |
| ETH/USD | Quanto perpetual | USD, settled in XBT | ETHp, ETH(P) |
| ETH, EOS, LTC, XRP, BCH, TRX, ADA | Quarterly futures (Z18, H19, M19, U19) | XBT | ETH, ETH(F), EOS, … |

The paper runs three scenarios:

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

When $$\lvert\hat\beta\rvert < 1$$, rounding $$\hat\beta$$ itself would give 0 or 1, which loses the hedge. So the paper first divides (1) by $$\lvert\hat\beta\rvert$$, then rounds. One reading: $$w_1 = \operatorname{round}(1/\lvert\hat\beta\rvert)$$, $$w_2 = -\operatorname{sign}(\hat\beta)$$, $$c = -\hat\alpha/\lvert\hat\beta\rvert$$. For example, $$\hat\beta = 0.48$$ and $$\hat\alpha = 3$$ give $$S/0.48 = 2.08\,P^1 - P^2 - 6.25$$, so $$w_1 = 2$$, $$w_2 = -1$$ and $$c = -6.25$$: trade 2 contracts of coin 1 against 1 of coin 2.

For a basket of up to 9 contracts (Scenario 2):

$$
S_t = w_1P^1_t + w_2P^2_t + \cdots + w_9P^9_t,\qquad w_i \in \mathbb{Z},\quad \min_i\lvert w_i\rvert = 1 \qquad (70)
$$

The weights come from the Johansen eigenvector, scaled so that the smallest $$\lvert w_i\rvert$$ is 1, then rounded. A basket is kept if $$p < 10\%$$ and its unit value is below about 3 XBT. The one with the smallest $$t_{1/2}$$ is traded. Week 1:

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

| $$\lambda$$ | Mean age $$(1-\lambda)/\lambda$$ | $$N = 2/\lambda - 1$$ |
|---|---|---|
| 0.5 | 1 | 3 |
| 0.2 | 4 | 9 |
| $$5\times10^{-4}$$ | 1999 | 3999 (about 2.8 days of minutes) |

The last row is the 1-minute example of the last section: a half-life of 23 h gives a window of about 4000 minutes, close to 3 days.

Matching the half-lives is a rule of thumb, not a proof that this window earns the most. "Profit per trade and costs" below shows its price.

### Trading rules

**Idea:** open a trade when the spread is 2 widths from its average, and close it when it is back within 1 width. When $$Z \le -2$$ the spread is unusually low, so buy it: buy coin 1 and sell $$\hat\beta$$ of coin 2. When $$Z \ge +2$$ it is unusually high, so sell it.

The signal uses $$Z_{t-1}$$ and $$Z_{t-2}$$ (with $$Z = Z^{score}$$), and the order is placed at $$t$$, so there is no look-ahead.

| Signal | As printed in the paper | With $$t-1 \leftrightarrow t-2$$ swapped | Meaning of the swapped rule |
|---|---|---|---|
| Enter long | $$Z_{t-1} > -2,\ Z_{t-2} < -2$$ | $$Z_{t-2} > -2,\ Z_{t-1} < -2$$ | $$Z$$ falls through −2 |
| Exit long | $$Z_{t-1} < -1,\ Z_{t-2} > -1$$ | $$Z_{t-2} < -1,\ Z_{t-1} > -1$$ | $$Z$$ rises through −1 |
| Enter short | $$Z_{t-1} < +2,\ Z_{t-2} > +2$$ | $$Z_{t-2} < +2,\ Z_{t-1} > +2$$ | $$Z$$ rises through +2 |
| Exit short | $$Z_{t-1} > +1,\ Z_{t-2} < +1$$ | $$Z_{t-2} > +1,\ Z_{t-1} < +1$$ | $$Z$$ falls through +1 |

The text says a position opens when $$Z$$ moves beyond 2 widths and closes when it comes back within 1. The swapped column matches the text in all four rows, so the printed time indices are most likely interchanged. Read literally, the printed rules fire when $$Z$$ crosses back inside $$\pm 2$$, after the turn. That is a different strategy, and a variant worth testing.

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

**What the rolling average takes away.** Equation (82) assumes that the average and the width stand still during the trade. With the paper's window of about 3 half-lives they do not. A simulation (added here) shows the price. Take a long spread that truly comes back, with the half-life of the 1-minute example (1386 bars), and trade it with the rules above. The profit per trade, in true widths $$\sigma/\sqrt{2\theta}$$:

| | Average and width fixed | Rolling, as in the paper |
|---|---|---|
| From $$Z$$ returning | 1.04 | 0.42 |
| From the average moving | 0 | −0.18 |
| **Profit per trade** | **1.04** | **0.24** |

Two things eat the profit:

1. **The rolling width is too small.** In 3 half-lives the spread does not show its full range. When a trade opens, the measured $$\hat\sigma$$ is only about half of the true width. So $$Z = -2$$ is really one true width away, not two.
2. **The average walks toward the spread** while the trade is open. Part of the gap closes without earning anything.

So a trade earns only about a quarter of the true width (about a third on hourly bars). The cost condition is then much harder to meet. With taker fees, the true width must be at least about 1.2% of the position size, not 0.3%. A longer window earns more per trade but trades less often. So $$N$$ is a setting to test on past data, not a law.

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

The paper uses no stop-loss. Three simple candidates:

$$
\lvert Z_t\rvert > z_{\text{stop}},\qquad t - t_o > k\,t_{1/2},\qquad q\,(S_t - S_{t_o}) < -L \qquad (86)
$$

They close the trade when $$Z$$ goes too far (for example beyond 4), when the trade lasts much longer than the half-life (it should have closed by now), or when the loss passes a fixed limit $$L$$.

## Results and assessment {#results-and-assessment}

Paper §7–8.

Three questions: did the strategy make money, is the result real, and where did the money come from? The short answer: yes, it made money within the sample, and the result is well above noise. But much of the profit is maker rebates, not trading. With taker fees instead, every version loses money.

**The Sharpe ratio** measures return per unit of risk. It is the yearly return divided by the yearly swing of the returns (the risk-free rate is taken as 0):

$$
SR = \frac{R_{\text{ann}}}{\sigma_{\text{ann}}} \qquad (87)
$$

For example, $$SR = 7$$ means the yearly return is 7 times its yearly swing. Real strategies rarely sustain more than about 2, so the 7 to 8 below is extraordinary. That is why the checks further down matter.

| | Scenario 1 (ADF) | Scenario 1 (KSS) | Scenario 2 (Johansen) |
|---|---|---|---|
| Mean monthly return | 17.3% | 13.9% | Not reported |
| Months with a profit | About 90% | About 90% | Not reported |
| Share of profit from rebates | 35% | 26% | 56% (0.81 of 1.44 XBT) |
| $$\sigma_{\text{ann}}$$ | 30.0% | 25.8% | 24.7% |
| $$SR$$ | 6.96 | 6.57 | 7.94 |

Scenario 1 had a maximum drawdown of about 0.15 XBT.

Scenario 3, a selection from the 28 pairs:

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

Scenario 2's profit splits as

$$
1.44\ \text{XBT} = 0.81\ \text{(rebates)} + 0.63\ \text{(spread trades)} \qquad (90)
$$

### Where the profit comes from

<figure>
  <img src="/assets/img/pairs-trading/paper-fig5.png" alt="Line chart from the paper, December 2018 to September 2019. Two solid lines show realised profit without commission profits for Scenario 1 with the ADF test (blue, ending near 1.0 XBT) and the KSS test (red, ending near 0.9 XBT). Two dotted lines show the commission profits (rebates), rising almost straight to about 0.55 XBT (ADF) and 0.33 XBT (KSS).">
  <figcaption>Figure 5 of <a href="https://arxiv.org/abs/2109.10662">Tadi and Kortchemski (2021), arXiv:2109.10662</a>, reproduced unchanged under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a>. Paper's caption: "Pairs trading strategy P&amp;L in the first scenario". Solid lines: profit from the spread trades. Dotted lines: rebates, which rise almost in a straight line.</figcaption>
</figure>

Figure 5 plots Scenario 1's realised PnL without rebates and the rebates as separate lines. Read at the end of the sample (±0.02 XBT):

| Scenario 1 | Spread PnL (XBT) | Rebates (XBT) | Total (XBT) | Total / 9 months | Rebate share |
|---|---|---|---|---|---|
| ADF | ≈ 1.00 | ≈ 0.55 | ≈ 1.55 | 17.2% (reported 17.3%) | 35% (reported 35%) |
| KSS | ≈ 0.92 | ≈ 0.33 | ≈ 1.25 | 13.9% (reported 13.9%) | 26% (reported 26%) |

<figure>
  <img src="/assets/img/pairs-trading/paper-fig6.png" alt="Bar chart from the paper of monthly returns from January to September 2019 for Scenario 1 with ADF (blue), Scenario 1 with KSS (yellow) and Scenario 2 with Johansen (magenta). Most months are positive, between about 4% and 24%. April 2019 is negative for all three, and Scenario 2 has one month near 46% in March.">
  <figcaption>Figure 6 of <a href="https://arxiv.org/abs/2109.10662">Tadi and Kortchemski (2021), arXiv:2109.10662</a>, reproduced unchanged under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a>. Paper's caption: "Monthly return in the first and second scenarios". Each month has three bars: Scenario 1 with ADF, Scenario 1 with KSS, and Scenario 2.</figcaption>
</figure>

So the reported mean monthly returns include the rebates. The nine monthly bars of Figure 6 average about 10.5% (ADF) and 9.4% (KSS) by my reading, closer to the spread PnL alone. The rebate line is almost straight: it adds return but little volatility. At the same $$\sigma_{\text{ann}}$$, without rebates:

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

| (XBT) | $$\text{PnL}_{\text{spread}}$$ | Rebates | $$N_{\text{maker}}$$ | Taker fees | $$\text{PnL}_{\text{taker}}$$ | $$f^*$$ |
|---|---|---|---|---|---|---|
| Scenario 1, ADF | 1.00 | 0.55 | ≥ 2,200 | ≥ 1.65 | ≤ −0.65 | ≤ 0.045% |
| Scenario 1, KSS | 0.92 | 0.33 | ≥ 1,320 | ≥ 0.99 | ≤ −0.07 | ≤ 0.070% |
| Scenario 2 | 0.63 | 0.81 | ≥ 3,240 | ≥ 2.43 | ≤ −1.80 | ≤ 0.019% |

About 2,200 XBT of maker volume on about 1 XBT of capital is roughly 56 XBT traded per week. With taker fees, all three versions lose money, even before counting the bid-ask spread that market orders pay. The edge exists only with maker fills and rebates.

<figure>
  <img src="/assets/img/pairs-trading/paper-fig7.png" alt="Line chart from the paper of Scenario 2 profit by contract, December 2018 to September 2019. TRX ends highest near 0.41 XBT, ADA near 0.37 and XRP near 0.29. ETH, ETHp, BCH and LTC end lower, and USD and EOS end slightly below zero.">
  <figcaption>Figure 7 of <a href="https://arxiv.org/abs/2109.10662">Tadi and Kortchemski (2021), arXiv:2109.10662</a>, reproduced unchanged under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a>. Paper's caption: "P&amp;L of the second scenario separately for each coin". Three contracts, TRX, ADA and XRP, carry most of the basket's profit.</figcaption>
</figure>

Figure 7 gives Scenario 2's profit by contract, read at the end of the sample (±0.01 XBT): TRX 0.41, ADA 0.37, XRP 0.29, ETH future 0.19, ETH perpetual 0.11, BCH 0.08, LTC 0.04, XBT perpetual −0.02, EOS −0.04. The sum is 1.43 (reported 1.44). TRX, ADA and XRP give 1.07 XBT, about 74% of the total.

<figure>
  <img src="/assets/img/pairs-trading/paper-fig4.png" alt="Three panels from the paper, one per trading week 33 to 35 in August 2019, for the pair XRP/XBT and ADA/XBT. Each shows the spread value, the open and close thresholds for long and short trades as drifting lines, and dots for open-long, open-short and close signals.">
  <figcaption>Figure 4 of <a href="https://arxiv.org/abs/2109.10662">Tadi and Kortchemski (2021), arXiv:2109.10662</a>, reproduced unchanged under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a>. Paper's caption: "Pairs trading strategy backtesting during some trading weeks". The spread (blue) with the entry bands (solid) and exit bands (dashed). The bands move with the rolling mean.</figcaption>
</figure>

Figure 4 shows weeks 33–35 for XRP/XBT against ADA/XBT: the spread is of order $$10^{-6}$$ XBT per unit, and the $$\pm 2$$ and $$\pm 1$$ bands drift with the rolling mean.

**In short.** The method finds real mean reversion in crypto spreads. But the paper's profit depends on maker rebates and on optimistic limit-order fills. A fair test needs taker costs, realistic fills and out-of-sample data. That is the next step: a walk-forward backtest.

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
