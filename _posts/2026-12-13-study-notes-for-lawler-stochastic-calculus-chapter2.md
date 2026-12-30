---
layout: distill
title: "Stochastic Calculus (Lawler) — Chapter 2"
description: Study notes for Lawler Stochastic Calculus (Chapter 2 — Brownian motion).
tags: Stochastic Calculus
giscus_comments: true
date: 2026-12-13
featured: true
thumbnail: https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSLESAMarsEUfC8oMNAeaTivl7TIgU_vZsNb80Fun0-Y3X9L4HfFZw8Th7p&s=10

authors:
  - name: Nam Tran
    url: "/"
    affiliations:
      name: MSE, NTU

toc:
  - name: Section 2.1 — Limits of Sums of Independent Variables
  - name: Section 2.2 — Multivariate Normal Distribution
  - name: Sections 2.3–2.4 — Limits of Random Walks and Brownian Motion
  - name: Section 2.5 — Construction of Brownian Motion
  - name: Section 2.6 — Understanding Brownian Motion
  - name: Section 2.7 — Computations for Brownian Motion
  - name: Sections 2.8–2.9 — Quadratic Variation and Multidimensional Brownian Motion
  - name: Section 2.10 — Heat Equation and Generator

_styles: >
  /* ── Collapsible chapter blocks ── */
  .chapter-block { margin-bottom: 1.5rem; border: 0.5px solid #e0e0e0; border-radius: 10px; overflow: hidden; }
  .chapter-toggle { width: 100%; background: #f0f4ff; border: none; cursor: pointer; padding: 1rem 1.25rem; display: flex; align-items: center; justify-content: space-between; gap: 1rem; text-align: left; border-radius: 0; }
  .chapter-toggle:hover { background: #e4eaff; }
  .chapter-toggle-left { display: flex; align-items: center; gap: 0.75rem; }
  .chapter-badge { font-size: 0.7rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.07em; background: #5b7de8; color: #fff; padding: 2px 9px; border-radius: 20px; flex-shrink: 0; }
  .chapter-title { font-size: 1rem; font-weight: 600; color: #1a1a2e; }
  .chapter-subtitle { font-size: 0.78rem; color: #666; margin-top: 1px; }
  .chapter-arrow { font-size: 1rem; color: #5b7de8; flex-shrink: 0; transition: transform 0.25s ease; display: inline-block; }
  .chapter-arrow.open { transform: rotate(180deg); }
  .chapter-body { display: none; padding: 1.25rem 1.5rem 1.5rem; border-top: 0.5px solid #e0e0e0; }
  .chapter-body.open { display: block; }
  .chapter-subtitle { line-height: 1.45; }
  /* ── Fluid page grid for this post: the text column grows with the window (up to 960px)
        instead of jumping between the theme's fixed 472 / 580 / 864px steps ── */
  d-title, d-byline, d-article, d-appendix, distill-appendix, d-footnote-list, d-citation-list {
    grid-template-columns: [screen-start] minmax(16px, 1fr) [page-start kicker-start middle-start text-start] minmax(0, 960px) [text-end middle-end page-end kicker-end gutter-start gutter-end] minmax(16px, 1fr) [screen-end] !important;
    grid-column-gap: 0 !important;
  }
  @media (max-width: 1279px) {
    d-article d-contents { display: block; grid-column: text; grid-row: auto; width: auto; justify-self: stretch; padding: 0.5em 2em; margin-bottom: 1em; border: 1px solid var(--global-divider-color); }
    d-article d-contents nav { grid-column: none; }
  }
  @media (max-width: 767px) {
    .chapter-body table { display: block; overflow-x: auto; }
  }
  @media (min-width: 1280px) {
    d-title, d-byline, d-article, d-appendix, distill-appendix, d-footnote-list, d-citation-list {
      grid-template-columns: [screen-start] minmax(16px, 1fr) [page-start kicker-start middle-start] 210px [kicker-end text-start] minmax(0, 960px) [text-end middle-end page-end gutter-start gutter-end] minmax(16px, 1fr) [screen-end] !important;
      grid-column-gap: 24px !important;
    }
    d-article d-contents { grid-column: 2 / 3; grid-row: 1 / span 16; display: block; width: auto; justify-self: stretch; padding: 0 1em 0 0; }
  }
  /* ── Long display equations scroll sideways instead of being clipped ── */
  .chapter-body mjx-container[display="true"] { max-width: 100%; min-width: 0 !important; overflow-x: auto; overflow-y: hidden; padding: 2px 0; }
  /* ── Shared content styles ── */
  .note-abstract { background: #f0f4ff; border-left: 4px solid #5b7de8; padding: 0.9rem 1.1rem; margin: 1rem 0 1.5rem 0; border-radius: 0 6px 6px 0; font-style: italic; color: #333; }
  .example-block { background: #f8f8f8; border: 1px solid #e0e0e0; border-radius: 6px; padding: 0.85rem 1.1rem; margin: 0.75rem 0; }
  .example-block .ex-title { font-weight: 600; font-size: 0.9rem; margin-bottom: 0.4rem; color: #1a1a2e; }
  .example-block .ex-pill { display: inline-block; font-size: 0.72rem; font-weight: 600; padding: 1px 8px; border-radius: 20px; margin-left: 6px; vertical-align: middle; }
  .pill-live { background: #d4edda; color: #155724; }
  .pill-warn { background: #fce8e6; color: #7f1d1d; }
  .pill-num  { background: #ede8fc; color: #3c2a8a; }
  .pill-code { background: #e2f0fb; color: #0c4a7c; }
  .pill-tip  { background: #fff3cd; color: #856404; }
  .pill-puzzle { background: #fff3cd; color: #856404; }
  .pill-defn { background: #dbeafe; color: #1e3a8a; }
  .pill-thm  { background: #d1fae5; color: #064e3b; }
  .pill-prop { background: #ede8fc; color: #3c2a8a; }
  .pill-ex   { background: #fef3c7; color: #78350f; }
  .example-block .ex-lesson { margin-top: 0.5rem; font-size: 0.85rem; color: #555; border-top: 1px solid #ddd; padding-top: 0.4rem; }
  .key-idea { padding: 0.3rem 0; border-bottom: 1px dotted #ddd; margin-bottom: 0.4rem; }
  .key-idea:last-child { border-bottom: none; }
  .glossary-entry { border-bottom: 1px solid #eee; padding: 0.7rem 0; }
  .glossary-entry:last-child { border-bottom: none; }
  .glossary-entry .gterm { font-weight: 600; font-size: 0.95rem; margin-bottom: 0.25rem; }
  .glossary-entry .gcat { display: inline-block; font-size: 0.7rem; font-weight: 600; padding: 1px 7px; border-radius: 20px; margin-left: 6px; vertical-align: middle; }
  .cat-data     { background: #dbeafe; color: #1e3a8a; }
  .cat-risk     { background: #fce8e6; color: #7f1d1d; }
  .cat-perf     { background: #fef3c7; color: #78350f; }
  .cat-capital  { background: #d1fae5; color: #064e3b; }
  .cat-inst     { background: #ede8fc; color: #3c2a8a; }
  .cat-bias     { background: #dcfce7; color: #14532d; }
  .cat-cost     { background: #fce7f3; color: #831843; }
  .cat-system   { background: #d1fae5; color: #064e3b; }
  .cat-market   { background: #dbeafe; color: #1e3a8a; }
  .cat-method   { background: #ede8fc; color: #3c2a8a; }
  .cat-platform { background: #d1fae5; color: #064e3b; }
  .cat-kelly    { background: #d1fae5; color: #064e3b; }
  .cat-psych    { background: #ede8fc; color: #3c2a8a; }
  .cat-strategy { background: #d1fae5; color: #064e3b; }
  .cat-stats    { background: #dbeafe; color: #1e3a8a; }
  .cat-model    { background: #fef3c7; color: #78350f; }
  .cat-exit     { background: #fce7f3; color: #831843; }
  .cat-seasonal { background: #ede8fc; color: #3c2a8a; }
  .cat-hft      { background: #dcfce7; color: #14532d; }
  .cat-defn     { background: #dbeafe; color: #1e3a8a; }
  .cat-prop     { background: #ede8fc; color: #3c2a8a; }
  .cat-thm      { background: #d1fae5; color: #064e3b; }
  .cat-notn     { background: #fef3c7; color: #78350f; }
  .cat-meas     { background: #fce7f3; color: #831843; }
  .quote-block { background: #f9fafb; border-radius: 6px; padding: 0.75rem 1rem; margin-top: 1rem; font-style: italic; color: #444; font-size: 0.9rem; }
  .result-box { background: #f0fff4; border: 1px solid #9ae6b4; border-radius: 6px; padding: 0.6rem 1rem; margin: 0.5rem 0; font-size: 0.88rem; }
  .result-box strong { color: #276749; }
  .warning-box { background: #fff8e1; border: 1px solid #ffe082; border-radius: 6px; padding: 0.75rem 1rem; margin: 0.75rem 0; font-size: 0.88rem; color: #5d4037; }
  .warning-box strong { color: #e65100; }
  .ref-tags { margin-top: 1rem; }
  .ref-tag { display: inline-block; font-size: 0.72rem; padding: 2px 8px; border-radius: 20px; border: 1px solid #ccc; color: #666; margin: 2px 3px 2px 0; }
  .checklist { list-style: none; padding: 0; margin: 0.5rem 0; }
  .checklist li { padding: 0.3rem 0; font-size: 0.9rem; color: #333; border-bottom: 1px dotted #eee; display: flex; align-items: flex-start; gap: 0.5rem; }
  .checklist li:last-child { border-bottom: none; }
  .checklist li::before { content: "→"; color: #5b7de8; flex-shrink: 0; }
  /* ── Misconception block ── */
  .misconception-block { background: #fff1f2; border: 1.5px solid #fda4af; border-radius: 8px; padding: 0.85rem 1.1rem; margin: 0.75rem 0; }
  .misconception-block .mc-header { display: flex; align-items: center; gap: 0.5rem; margin-bottom: 0.5rem; }
  .misconception-block .mc-icon { font-size: 1rem; }
  .misconception-block .mc-label { font-size: 0.72rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.08em; color: #be123c; }
  .misconception-block .mc-wrong { font-size: 0.88rem; color: #9f1239; margin-bottom: 0.4rem; }
  .misconception-block .mc-wrong strong { color: #be123c; }
  .misconception-block .mc-correct { font-size: 0.88rem; color: #166534; background: #f0fdf4; border-radius: 4px; padding: 0.4rem 0.7rem; border-left: 3px solid #4ade80; }
  .misconception-block .mc-correct strong { color: #15803d; }
  table { width: 100%; border-collapse: collapse; margin: 1rem 0; font-size: 0.88rem; }
  th { background: #f0f4ff; text-align: left; padding: 7px 10px; border: 1px solid #ddd; }
  td { padding: 7px 10px; border: 1px solid #ddd; vertical-align: top; }

---

<script>
function toggleChapter(id) {
  var body = document.getElementById(id + '-body');
  var arrow = document.getElementById(id + '-arrow');
  var isOpen = body.classList.contains('open');
  body.classList.toggle('open', !isOpen);
  arrow.classList.toggle('open', !isOpen);
}
</script>



## Section 2.1 — Limits of Sums of Independent Variables
{: #section-2-1-limits-of-sums-of-independent-variables}

<div class="chapter-block">
  <button class="chapter-toggle" onclick="toggleChapter('s21')">
    <div class="chapter-toggle-left">
      <span class="chapter-badge">§ 2.1</span>
      <div>
        <div class="chapter-title">Section 2.1 — Limits of Sums of Independent Variables</div>
        <div class="chapter-subtitle">The central limit theorem and the Poisson limit — two ways a sum of many independent pieces can behave, and the two kinds of continuous-time process they lead to</div>
      </div>
    </div>
    <span class="chapter-arrow" id="s21-arrow">▼</span>
  </button>
  <div class="chapter-body" id="s21-body" markdown="1">

### Notation at a Glance

| Symbol | Meaning |
|---|---|
| $$X_1, X_2, \ldots$$ | Independent, identically distributed (i.i.d.) random variables |
| $$\mu,\ \sigma^2$$ | Mean and variance of each $$X_j$$ |
| $$Z_n = \dfrac{(X_1 + \cdots + X_n) - n\mu}{\sigma\sqrt{n}}$$ | The standardised sum: shifted to mean 0 and rescaled to variance 1 |
| $$\Phi(b) = \displaystyle\int_{-\infty}^{b} \tfrac{1}{\sqrt{2\pi}} e^{-x^2/2}\,dx$$ | Standard normal distribution function: $$P\{Z \le b\}$$ for $$Z \sim N(0,1)$$ |
| $$\phi(t) = E[e^{itX}]$$ | Characteristic function of $$X$$ — the Fourier transform of its distribution |
| $$o(t^2)$$ | "Little-o": any term that is negligible compared with $$t^2$$, i.e. $$o(t^2)/t^2 \to 0$$ as $$t \to 0$$ |
| $$Y \sim \mathrm{Poisson}(\lambda)$$ | $$P\{Y = k\} = e^{-\lambda}\lambda^k/k!$$ for $$k = 0, 1, 2, \ldots$$ |
| $$\binom{n}{k} = \dfrac{n!}{k!\,(n-k)!}$$ | Binomial coefficient: number of ways to choose $$k$$ items from $$n$$ |
| $$N_t$$ | Poisson process: number of events that have occurred by time $$t$$ |

---

### Part 1 — The Core Intuition

<div class="note-abstract" markdown="1">
Brownian motion is what a random walk looks like when it takes a huge number of tiny steps. Before building it, this section recalls the two classical theorems that describe a sum of many independent random pieces. If every piece is small compared with the total, the sum is approximately **normal** (central limit theorem). If almost every piece is zero and a rare few carry everything, the sum is approximately **Poisson**. The first regime leads to processes with continuous paths (Brownian motion, this chapter); the second leads to processes that jump (Poisson processes, Chapter 6).
</div>

<b>CORE IDEAS</b>

<strong>The normal distribution is universal.</strong> The limit in the central limit theorem does not depend on the distribution of the individual $$X_j$$, only on their mean and variance. Physics calls this *universality*; mathematics calls it an *invariance principle*. It is the reason that Brownian motion, not some model-dependent process, is the limit of every finite-variance random walk.

<strong>The correct scaling is $$\sqrt{n}$$, not $$n$$.</strong> A sum of $$n$$ independent mean-zero terms has standard deviation $$\sigma\sqrt{n}$$. Dividing by $$n$$ gives the law of large numbers (the limit is a constant); dividing by $$\sqrt{n}$$ keeps the fluctuations alive. This square-root scaling becomes $$\Delta x = \sqrt{\Delta t}$$ in §2.3 and $$(dB_t)^2 = dt$$ in Chapter 3.

<strong>Many small contributions give continuity; rare large ones give jumps.</strong> This single distinction separates the two families of processes studied in the book.

---

### Part 2 — The Central Limit Theorem

<div class="example-block" markdown="1">
<div class="ex-title">Theorem 2.1.1 — Central Limit Theorem <span class="ex-pill pill-thm">Theorem</span></div>

Suppose $$X_1, X_2, \ldots$$ are i.i.d. with mean $$\mu$$ and variance $$\sigma^2 < \infty$$, and let

$$Z_n = \frac{(X_1 + \cdots + X_n) - n\mu}{\sigma\sqrt{n}}.$$

As $$n \to \infty$$, the distribution of $$Z_n$$ approaches a standard normal distribution: for all $$a < b$$,

$$\lim_{n\to\infty} P\{a \le Z_n \le b\} = \Phi(b) - \Phi(a).$$
</div>

**Why $$Z_n$$ is defined this way.** The sum $$X_1 + \cdots + X_n$$ has mean $$n\mu$$ (means add) and variance $$n\sigma^2$$ (variances of independent variables add), hence standard deviation $$\sigma\sqrt{n}$$. Subtracting the mean and dividing by the standard deviation produces a variable with mean 0 and variance 1 for every $$n$$:

$$E[Z_n] = \frac{n\mu - n\mu}{\sigma\sqrt{n}} = 0, \qquad \mathrm{Var}[Z_n] = \frac{n\sigma^2}{(\sigma\sqrt{n})^2} = 1.$$

The theorem says that not only the mean and variance but the *entire shape* of the distribution settles down, and that the shape is always the bell curve.

**What "the distribution approaches" means.** It is a statement about probabilities of intervals, $$P\{a \le Z_n \le b\}$$, not about the individual values of $$Z_n$$. The sequence of random numbers $$Z_1, Z_2, \ldots$$ does not converge to anything; it keeps fluctuating. Only its histogram stabilises.

#### Sketch of why the normal distribution appears

The book's argument uses the **characteristic function** $$\phi(t) = E[e^{itX}]$$. For a variable with density $$f$$ this is $$\int e^{itx} f(x)\,dx$$, the Fourier transform of the density, so it determines the distribution completely. Two facts make it the right tool for sums:

- If $$X$$ and $$Y$$ are independent, $$E[e^{it(X+Y)}] = E[e^{itX}]\,E[e^{itY}]$$. Characteristic functions of independent variables **multiply** (the Fourier transform turns a convolution into a product).
- For $$Z \sim N(0,1)$$, $$E[e^{itZ}] = e^{-t^2/2}$$ (the Fourier transform of a Gaussian is a Gaussian).

**Step 1 — reduce to mean 0, variance 1.** Replace $$X_j$$ by $$Y_j = (X_j - \mu)/\sigma$$. This does not change $$Z_n$$, so assume from now on $$\mu = 0$$ and $$\sigma^2 = 1$$.

**Step 2 — expand $$\phi$$ near $$t = 0$$.** Expand the exponential, $$e^{itX} = 1 + itX + \tfrac{(itX)^2}{2} + \cdots$$, and take expectations term by term:

$$
\begin{aligned}
\phi(t) &= 1 + i\,E[X_j]\,t + \frac{i^2}{2}\,E[X_j^2]\,t^2 + o(t^2) \\
&= 1 + i\cdot 0 \cdot t - \frac{1}{2}\cdot 1 \cdot t^2 + o(t^2) && (E[X_j] = 0,\ E[X_j^2] = 1,\ i^2 = -1)\\
&= 1 - \frac{t^2}{2} + o(t^2).
\end{aligned}
$$

**Step 3 — the characteristic function of $$Z_n$$.** With $$\mu = 0$$, $$\sigma = 1$$ we have $$Z_n = (X_1 + \cdots + X_n)/\sqrt{n}$$, so $$e^{itZ_n}$$ is a product of $$n$$ independent factors $$e^{i(t/\sqrt{n})X_j}$$, each with expectation $$\phi(t/\sqrt{n})$$:

$$\phi_{Z_n}(t) = \Bigl[\phi\bigl(t/\sqrt{n}\bigr)\Bigr]^n = \left[1 - \frac{t^2}{2n} + o\!\left(\frac{t^2}{n}\right)\right]^n \;\longrightarrow\; e^{-t^2/2}.$$

The limit is the calculus fact $$\bigl(1 + \tfrac{x}{n}\bigr)^n \to e^{x}$$ with $$x = -t^2/2$$; the $$o(t^2/n)$$ correction is too small to change it.

**Step 4 — conclude.** The limit $$e^{-t^2/2}$$ is the characteristic function of $$N(0,1)$$. Since characteristic functions determine distributions, $$Z_n$$ is approximately standard normal.

<div class="result-box" markdown="1">
**Where universality comes from:** only the first two terms of the expansion of $$\phi$$ survive the limit, and they involve only the mean and the variance. All other details of the distribution of $$X_j$$ are in the $$o(t^2)$$ term, which is washed out. This is the same mechanism as a renormalisation-group fixed point: irrelevant details disappear under rescaling.
</div>

<div class="example-block" markdown="1">
<div class="ex-title">Supplementary example — the CLT for 100 coin tosses <span class="ex-pill pill-num">Numerical</span></div>

**Setup:** $$X_j = \pm 1$$ with probability $$\tfrac12$$ each, so $$\mu = 0$$ and $$\sigma^2 = E[X_j^2] = 1$$. Let $$S_{100} = X_1 + \cdots + X_{100}$$. Estimate $$P\{S_{100} \ge 10\}$$.

**Step 1 — standardise.** $$S_{100}$$ has mean $$0$$ and standard deviation $$\sigma\sqrt{n} = \sqrt{100} = 10$$, so $$Z_{100} = S_{100}/10$$.

**Step 2 — rewrite the event.** $$\{S_{100} \ge 10\} = \{Z_{100} \ge 1\}$$.

**Step 3 — apply the CLT.** $$P\{Z_{100} \ge 1\} \approx 1 - \Phi(1) \approx 0.159$$.

**Check:** the exact binomial answer is $$0.184$$. The gap is a discreteness effect: $$S_{100}$$ only takes even values, so "$$\ge 10$$" is the same event as "$$> 8$$", and placing the cut at the midpoint 9 gives $$1 - \Phi(0.9) \approx 0.184$$. This "continuity correction" disappears as $$n \to \infty$$.

<div class="ex-lesson"><strong>Core idea:</strong> To use the CLT, convert the event about the sum into an event about the standardised variable, then read off a normal probability. A fluctuation of size \(\sqrt{n}\) (here 10 out of 100 steps) is an ordinary, order-one event, not a rare one.</div>
</div>

---

### Part 3 — The Poisson Limit

The CLT fails when a few terms carry the bulk of the sum. The model case: $$n$$ independent trials, each a success with the small probability $$\lambda/n$$.

For each $$n$$ let $$X_1^{(n)}, \ldots, X_n^{(n)}$$ be independent with

$$P\{X_j^{(n)} = 1\} = \frac{\lambda}{n}, \qquad P\{X_j^{(n)} = 0\} = 1 - \frac{\lambda}{n},$$

and let $$Y_n = X_1^{(n)} + \cdots + X_n^{(n)}$$ be the number of successes. The superscript $$(n)$$ is a reminder that the success probability itself changes with $$n$$. The expected number of successes is $$E[Y_n] = n \cdot \tfrac{\lambda}{n} = \lambda$$ for every $$n$$: more and more trials, each less and less likely to succeed, with the average held fixed.

<div class="example-block" markdown="1">
<div class="ex-title">Theorem 2.1.2 — Convergence to the Poisson Distribution <span class="ex-pill pill-thm">Theorem</span></div>

As $$n \to \infty$$, the distribution of $$Y_n$$ approaches a Poisson distribution with mean $$\lambda$$: for every integer $$k \ge 0$$,

$$\lim_{n\to\infty} P\{Y_n = k\} = e^{-\lambda}\,\frac{\lambda^k}{k!}.$$

**Proof, step by step.** $$Y_n$$ counts successes in $$n$$ independent trials with success probability $$p = \lambda/n$$, so it is binomial:

$$P\{Y_n = k\} = \binom{n}{k}\left(\frac{\lambda}{n}\right)^k\left(1 - \frac{\lambda}{n}\right)^{n-k}.$$

Write out the binomial coefficient, $$\binom{n}{k} = \frac{n(n-1)\cdots(n-k+1)}{k!}$$, and split the last factor as $$(1 - \tfrac{\lambda}{n})^{n-k} = (1 - \tfrac{\lambda}{n})^{n}\,(1 - \tfrac{\lambda}{n})^{-k}$$. Grouping the pieces:

$$P\{Y_n = k\} = \frac{\lambda^k}{k!}\;\cdot\;\underbrace{\frac{n(n-1)\cdots(n-k+1)}{n^k}}_{\to\, 1}\;\cdot\;\underbrace{\left(1 - \frac{\lambda}{n}\right)^{-k}}_{\to\, 1}\;\cdot\;\underbrace{\left(1 - \frac{\lambda}{n}\right)^{n}}_{\to\, e^{-\lambda}}.$$

- **First limit:** the fraction is a product of $$k$$ factors $$\tfrac{n}{n}\cdot\tfrac{n-1}{n}\cdots\tfrac{n-k+1}{n}$$. Here $$k$$ is fixed and $$n \to \infty$$, so each factor tends to 1.
- **Second limit:** $$1 - \lambda/n \to 1$$ and the exponent $$-k$$ is fixed.
- **Third limit:** $$(1 + x/n)^n \to e^x$$ with $$x = -\lambda$$.

Multiplying the limits gives $$e^{-\lambda}\lambda^k/k!$$. ∎
</div>

<div class="example-block" markdown="1">
<div class="ex-title">Supplementary example — how fast the Poisson limit sets in <span class="ex-pill pill-num">Numerical</span></div>

**Setup:** $$n = 1000$$ trials with success probability $$\lambda/n = 0.002$$, so $$\lambda = 2$$. Compare $$P\{Y_n = 0\}$$ with its Poisson limit.

**Exact:** $$P\{Y_{1000} = 0\} = (1 - 0.002)^{1000} = e^{1000 \ln(0.998)} \approx e^{-2.002} \approx 0.1351$$.

**Poisson limit:** $$e^{-\lambda} = e^{-2} \approx 0.1353$$.

<div class="ex-lesson"><strong>Core idea:</strong> The limit is not normal because the sum is dominated by a handful of rare events: typically only about two of the 1000 terms are nonzero. No amount of rescaling turns an integer count of order one into a bell curve.</div>
</div>

---

### Part 4 — Two Regimes, Two Kinds of Process

| | Central limit regime | Poisson regime |
|---|---|---|
| **Individual terms** | All small compared with the sum | Almost all zero; a few of size 1 |
| **Limit distribution** | Normal | Poisson |
| **Limit process (time step $$\to 0$$)** | Brownian motion $$B_t$$ | Poisson process $$N_t$$ |
| **Paths** | Continuous | Piecewise constant with jumps of size $$+1$$ |
| **Where studied** | Chapters 2–5 | Chapter 6 |

The **Poisson process with intensity $$\lambda$$** counts occurrences of an event: $$N_t$$ is the number of occurrences by time $$t$$. It is characterised by two properties.

- For $$s < t$$, the increment $$N_t - N_s$$ has a Poisson distribution with mean $$\lambda(t-s)$$.
- For $$s < t$$, the increment $$N_t - N_s$$ is independent of the past $$\{N_r : 0 \le r \le s\}$$.

Compare these with the definition of Brownian motion in §2.4: the structure (increments with a prescribed distribution, independent of the past) is identical. Only the distribution of the increment — Poisson instead of normal — and therefore the nature of the paths differ.

<div class="misconception-block">
  <div class="mc-header"><span class="mc-icon">⚠️</span><span class="mc-label"><b>Common Misconception</b></span></div>
  <div class="mc-wrong"><strong>Wrong:</strong> "Any sum of many independent random variables is approximately normal."</div>
  <div class="mc-correct"><strong>Correct:</strong> The CLT needs every term to be small compared with the whole sum (and finite variance). When a few terms dominate, as in the Poisson setting where nearly all terms are zero, the limit is not normal. Heavy-tailed variables with infinite variance fail for the same reason and lead to the stable processes of Chapter 6.</div>
</div>

---

### Term Glossary

<div class="glossary-entry">
<div class="gterm">Central limit theorem (CLT) <span class="gcat cat-thm">Theorem</span></div>
For i.i.d. variables with mean \(\mu\) and finite variance \(\sigma^2\), the standardised sum \(Z_n = (X_1 + \cdots + X_n - n\mu)/(\sigma\sqrt{n})\) converges in distribution to \(N(0,1)\). The limit depends on the summands only through \(\mu\) and \(\sigma^2\).
</div>

<div class="glossary-entry">
<div class="gterm">Standard normal distribution function \(\Phi\) <span class="gcat cat-notn">Notation</span></div>
\(\Phi(b) = P\{Z \le b\}\) for \(Z \sim N(0,1)\). It has no closed form but is tabulated. Useful symmetries: \(\Phi(-b) = 1 - \Phi(b)\) and \(P\{Z \ge b\} = 1 - \Phi(b)\).
</div>

<div class="glossary-entry">
<div class="gterm">Characteristic function <span class="gcat cat-defn">Definition</span></div>
\(\phi(t) = E[e^{itX}]\), the Fourier transform of the distribution of \(X\). It determines the distribution, and the characteristic function of a sum of independent variables is the product of the individual ones. For \(N(0,1)\) it equals \(e^{-t^2/2}\).
</div>

<div class="glossary-entry">
<div class="gterm">Universality / invariance principle <span class="gcat cat-prop">Property</span></div>
The fact that the limiting distribution of a rescaled sum does not depend on the details of the summands. It is why Brownian motion is the common limit of all finite-variance random walks.
</div>

<div class="glossary-entry">
<div class="gterm">Poisson distribution <span class="gcat cat-defn">Definition</span></div>
\(P\{Y = k\} = e^{-\lambda}\lambda^k/k!\), \(k = 0, 1, 2, \ldots\) Mean and variance both equal \(\lambda\). It is the limit of the Binomial\((n, \lambda/n)\) distribution as \(n \to \infty\): the law of the number of rare events.
</div>

<div class="glossary-entry">
<div class="gterm">Poisson process <span class="gcat cat-defn">Definition</span></div>
A counting process \(N_t\) whose increments \(N_t - N_s\) are Poisson with mean \(\lambda(t-s)\) and independent of the past. Its paths are step functions that jump by \(+1\). It is the prototype of a jump process, as Brownian motion is the prototype of a continuous one.
</div>

  </div>
</div>


## Section 2.2 — Multivariate Normal Distribution
{: #section-2-2-multivariate-normal-distribution}

<div class="chapter-block">
  <button class="chapter-toggle" onclick="toggleChapter('s22')">
    <div class="chapter-toggle-left">
      <span class="chapter-badge">§ 2.2</span>
      <div>
        <div class="chapter-title">Section 2.2 — Multivariate Normal Distribution</div>
        <div class="chapter-subtitle">Joint normal vectors as linear combinations of independent standard normals, the covariance matrix, and why uncorrelated joint normals are independent</div>
      </div>
    </div>
    <span class="chapter-arrow" id="s22-arrow">▼</span>
  </button>
  <div class="chapter-body" id="s22-body" markdown="1">

### Notation at a Glance

| Symbol | Meaning |
|---|---|
| $$Z_1, \ldots, Z_m$$ | Independent standard normal random variables, each $$N(0,1)$$ |
| $$X = (X_1, \ldots, X_n)$$ | A random vector |
| $$A = (a_{jk})$$ | An $$n \times m$$ matrix of constants |
| $$X = AZ$$ | Matrix form of $$X_j = \sum_{k=1}^m a_{jk} Z_k$$ |
| $$A^T$$ | Transpose of $$A$$: rows and columns swapped |
| $$\mathrm{Cov}(X_j, X_k)$$ | Covariance $$E[(X_j - E X_j)(X_k - E X_k)]$$; equals $$E[X_j X_k]$$ when the means are zero |
| $$\Gamma = AA^T$$ | Covariance matrix, with entries $$\Gamma_{jk} = E[X_j X_k]$$ |
| $$b \cdot \Gamma b$$ | The number $$\sum_{j}\sum_{k} \Gamma_{jk}\, b_j b_k$$ (a quadratic form) |
| $$\det \Gamma,\ \Gamma^{-1}$$ | Determinant and inverse of $$\Gamma$$ |
| $$\delta_{lp}$$ | Kronecker delta: 1 if $$l = p$$, 0 otherwise |

---

### Part 1 — The Core Intuition

<div class="note-abstract" markdown="1">
Brownian motion observed at several times, $$(B_{t_1}, \ldots, B_{t_n})$$, is a *vector* of normal random variables that are correlated with one another. The multivariate normal distribution is the language for such vectors. Its great convenience is that everything — every probability, every conditional expectation — is determined by a list of means and a matrix of covariances, and that the delicate notion of independence reduces to the simple algebraic condition of zero covariance.
</div>

<b>CORE IDEAS</b>

<strong>A joint normal vector is a linear image of independent standard normals.</strong> This is the definition used in the book. It is constructive: it says how to manufacture any joint normal vector from independent $$N(0,1)$$ building blocks.

<strong>The covariance matrix $$\Gamma$$ tells the whole story.</strong> For a mean-zero joint normal vector, the distribution is completely determined by $$\Gamma$$. Two different recipes $$A$$ with the same $$AA^T$$ give the same distribution.

<strong>For joint normals, uncorrelated means independent.</strong> In general, zero covariance is much weaker than independence. For jointly normal variables the two are equivalent. This is the property that makes the construction of Brownian motion in §2.5 work.

---

### Part 2 — The Definition

<div class="example-block" markdown="1">
<div class="ex-title">Definition — Joint (Multivariate) Normal Distribution <span class="ex-pill pill-defn">Definition</span></div>

A finite sequence of random variables $$(X_1, \ldots, X_n)$$ has a **joint normal** (or multivariate normal, or Gaussian) distribution if the $$X_j$$ are linear combinations of independent standard normal random variables: there exist independent $$Z_1, \ldots, Z_m$$, each $$N(0,1)$$, and constants $$m_j$$, $$a_{jk}$$ such that for $$j = 1, \ldots, n$$,

$$X_j = m_j + a_{j1} Z_1 + a_{j2} Z_2 + \cdots + a_{jm} Z_m.$$
</div>

Since $$E[Z_k] = 0$$, taking expectations gives $$E[X_j] = m_j$$. From here on consider the **mean-zero** (centred) case $$m_j = 0$$, which in matrix form reads

$$X = AZ, \qquad X = \begin{bmatrix} X_1 \\ \vdots \\ X_n \end{bmatrix}, \quad Z = \begin{bmatrix} Z_1 \\ \vdots \\ Z_m \end{bmatrix}, \quad A = \begin{bmatrix} a_{11} & \cdots & a_{1m} \\ \vdots & & \vdots \\ a_{n1} & \cdots & a_{nm} \end{bmatrix}.$$

#### Computing the covariances

The only input needed is how the building blocks multiply on average: since the $$Z$$'s are independent with mean 0 and variance 1,

$$E[Z_l Z_p] = \delta_{lp} = \begin{cases} 1 & l = p \\ 0 & l \ne p \end{cases}$$

Then, writing each $$X$$ as its sum and multiplying out:

$$
\begin{aligned}
E[X_j X_k]
&= E\Bigl[\Bigl(\sum_{l=1}^m a_{jl} Z_l\Bigr)\Bigl(\sum_{p=1}^m a_{kp} Z_p\Bigr)\Bigr] \\
&= \sum_{l=1}^m \sum_{p=1}^m a_{jl}\,a_{kp}\,E[Z_l Z_p] && \text{(linearity of expectation)} \\
&= \sum_{l=1}^m \sum_{p=1}^m a_{jl}\,a_{kp}\,\delta_{lp} \\
&= \sum_{l=1}^m a_{jl}\,a_{kl} && \text{(only the terms with } p = l \text{ survive)}
\end{aligned}
$$

The last sum is exactly the $$(j,k)$$ entry of the matrix product $$AA^T$$ (row $$j$$ of $$A$$ times column $$k$$ of $$A^T$$, and column $$k$$ of $$A^T$$ is row $$k$$ of $$A$$). Therefore

<div class="result-box" markdown="1">
**Covariance matrix:** $$\Gamma = AA^T$$, with entries $$\Gamma_{jk} = E[X_j X_k] = \mathrm{Cov}(X_j, X_k)$$. In particular the diagonal entries are the variances, $$\Gamma_{jj} = E[X_j^2] = a_{j1}^2 + \cdots + a_{jm}^2$$.
</div>

---

### Part 3 — Properties

Assume $$(X_1, \ldots, X_n)$$ is joint normal with mean zero and covariance matrix $$\Gamma$$.

**Property 1 — Every linear combination is normal.** For constants $$b_1, \ldots, b_n$$, the variable $$b_1 X_1 + \cdots + b_n X_n$$ is normal. Substituting $$X_j = \sum_k a_{jk} Z_k$$ shows that it is itself a linear combination of the independent normals $$Z_1, \ldots, Z_m$$, and a sum of independent normals is normal. In particular each single $$X_j$$ is normal.

**Property 2 — $$\Gamma$$ is symmetric and positive semidefinite.** Symmetry, $$\Gamma_{jk} = \Gamma_{kj}$$, is clear since $$E[X_j X_k] = E[X_k X_j]$$. Positive semidefinite means that for every vector $$b = (b_1, \ldots, b_n)$$,

$$b \cdot \Gamma b = \sum_{j=1}^n \sum_{k=1}^n \Gamma_{jk}\, b_j b_k \ge 0. \tag{2.1}$$

*Why:* insert $$\Gamma_{jk} = E[X_j X_k]$$ and recognise the square of a sum:

$$\sum_{j}\sum_{k} b_j b_k\, E[X_j X_k] = E\Bigl[\Bigl(\sum_j b_j X_j\Bigr)\Bigl(\sum_k b_k X_k\Bigr)\Bigr] = E\bigl[(b_1 X_1 + \cdots + b_n X_n)^2\bigr] \ge 0.$$

So $$b \cdot \Gamma b$$ is the variance of the combination $$\sum_j b_j X_j$$, and a variance cannot be negative. (If the inequality is strict for every $$b \neq 0$$, $$\Gamma$$ is called *positive definite*.)

**Property 3 — Every such matrix is a covariance matrix.** If $$\Gamma$$ is any symmetric positive semidefinite matrix, linear algebra provides a matrix $$A$$ with $$AA^T = \Gamma$$ (for example the Cholesky factor, or $$\Gamma^{1/2}$$ obtained by diagonalising). Then $$X = AZ$$ is joint normal with covariance $$\Gamma$$. The matrix $$A$$ is not unique.

**Property 4 — $$\Gamma$$ determines the distribution.** Two mean-zero joint normal vectors with the same covariance matrix have the same distribution, even if they were built from different matrices $$A$$.

*Why (sketch):* compute the characteristic function $$\phi(\theta) = E[\exp\{i(\theta_1 X_1 + \cdots + \theta_n X_n)\}]$$. By Property 1 the exponent is $$i$$ times a single mean-zero normal variable $$Y = \sum_j \theta_j X_j$$, whose variance is $$\theta \cdot \Gamma\theta$$ by the computation in Property 2. For a normal variable $$Y \sim N(0, v)$$, $$E[e^{iY}] = e^{-v/2}$$. Hence

$$\phi(\theta) = \exp\Bigl\{-\tfrac12\, \theta \cdot \Gamma \theta\Bigr\}.$$

The answer contains only $$\Gamma$$, not $$A$$, and the characteristic function determines the distribution.

**Property 5 — The density.** If $$\Gamma$$ is invertible, then $$(X_1, \ldots, X_n)$$ with mean vector $$m$$ has the density

$$f(x) = \frac{1}{(2\pi)^{n/2}\sqrt{\det \Gamma}}\,\exp\Bigl\{-\frac{(x - m)\cdot \Gamma^{-1}(x - m)}{2}\Bigr\}.$$

For $$n = 1$$, $$\Gamma = [\sigma^2]$$, this is the familiar $$\frac{1}{\sqrt{2\pi\sigma^2}} e^{-(x-m)^2/(2\sigma^2)}$$. (If $$\Gamma$$ is not invertible, the vector lives on a lower-dimensional subspace and has no density in $$\mathbb{R}^n$$.)

**Property 6 — Uncorrelated joint normals are independent.** If $$(X_1, X_2)$$ is mean-zero joint normal and $$E[X_1 X_2] = 0$$, then $$X_1$$ and $$X_2$$ are independent.

*Why:* let $$\sigma_j^2 = E[X_j^2]$$. The covariance matrix is diagonal, $$\Gamma = \begin{bmatrix} \sigma_1^2 & 0 \\ 0 & \sigma_2^2 \end{bmatrix}$$. Now build a second pair $$Y_1 = \sigma_1 Z_1$$, $$Y_2 = \sigma_2 Z_2$$ from independent standard normals. This pair is joint normal, obviously independent, and has the same covariance matrix. By Property 4 the two pairs have the same distribution, so $$X_1, X_2$$ are independent too.

<div class="misconception-block">
  <div class="mc-header"><span class="mc-icon">⚠️</span><span class="mc-label"><b>Common Misconception</b></span></div>
  <div class="mc-wrong"><strong>Wrong:</strong> "If \(X\) and \(Y\) are each normal and \(E[XY] = 0\), then they are independent."</div>
  <div class="mc-correct"><strong>Correct:</strong> Property 6 needs the pair to be <em>jointly</em> normal, which is more than each one being normal. Counterexample: let \(X \sim N(0,1)\) and \(Y = \xi X\), where \(\xi = \pm 1\) is an independent fair coin. Then \(Y\) is also \(N(0,1)\) and \(E[XY] = E[\xi]\,E[X^2] = 0\), yet \(\lvert Y \rvert = \lvert X \rvert\) always, so they are far from independent. The pair is not joint normal: \(X + Y\) equals 0 with probability \(\tfrac12\), which no normal variable does.</div>
</div>

---

### Part 4 — The Rotation Lemma

<div class="example-block" markdown="1">
<div class="ex-title">Proposition 2.2.1 — Sum and difference of independent normals <span class="ex-pill pill-prop">Proposition</span></div>

Suppose $$X, Y$$ are independent $$N(0,1)$$ random variables and

$$Z = \frac{X + Y}{\sqrt{2}}, \qquad W = \frac{X - Y}{\sqrt{2}}.$$

Then $$Z$$ and $$W$$ are independent $$N(0,1)$$ random variables.

**Proof.** $$(Z, W)$$ is a linear image of the independent standard normals $$(X, Y)$$, so it is joint normal by definition, with mean zero. Compute its covariance matrix using $$E[X^2] = E[Y^2] = 1$$ and $$E[XY] = E[X]E[Y] = 0$$:

$$
\begin{aligned}
E[Z^2] &= \tfrac12\,E[(X+Y)^2] = \tfrac12\bigl(E[X^2] + 2E[XY] + E[Y^2]\bigr) = \tfrac12(1 + 0 + 1) = 1, \\
E[W^2] &= \tfrac12\,E[(X-Y)^2] = \tfrac12\bigl(E[X^2] - 2E[XY] + E[Y^2]\bigr) = \tfrac12(1 - 0 + 1) = 1, \\
E[ZW] &= \tfrac12\,E[(X+Y)(X-Y)] = \tfrac12\bigl(E[X^2] - E[Y^2]\bigr) = \tfrac12(1 - 1) = 0.
\end{aligned}
$$

The covariance matrix is the identity. That is also the covariance matrix of a pair of independent $$N(0,1)$$ variables, and the covariance matrix determines the distribution (Property 4). ∎

<div class="ex-lesson"><strong>Core idea:</strong> The map \((X,Y) \mapsto (Z,W)\) is a rotation of the plane by 45° (followed by a reflection). The joint density of two independent standard normals, \(\tfrac{1}{2\pi}e^{-(x^2+y^2)/2}\), depends only on the distance from the origin, so it looks the same in rotated axes. This lemma is the engine of the construction of Brownian motion in §2.5: one normal increment is split into two <em>independent</em> half-increments.</div>
</div>

---

### Part 5 — Worked Example

<div class="example-block" markdown="1">
<div class="ex-title">Supplementary example — covariance matrix from a recipe <span class="ex-pill pill-ex">Example</span></div>

**Setup:** Let $$Z_1, Z_2$$ be independent $$N(0,1)$$ and

$$X_1 = Z_1 + 2Z_2, \qquad X_2 = 3Z_1 - Z_2.$$

Find the covariance matrix, the distribution of $$X_1 + X_2$$, and decide whether $$X_1, X_2$$ are independent.

**Step 1 — read off $$A$$.** The coefficients give $$A = \begin{bmatrix} 1 & 2 \\ 3 & -1 \end{bmatrix}$$.

**Step 2 — compute $$\Gamma = AA^T$$ entry by entry** ($$\Gamma_{jk}$$ = row $$j$$ of $$A$$ dotted with row $$k$$ of $$A$$):

$$\Gamma_{11} = 1^2 + 2^2 = 5, \qquad \Gamma_{22} = 3^2 + (-1)^2 = 10, \qquad \Gamma_{12} = \Gamma_{21} = (1)(3) + (2)(-1) = 1.$$

$$\Gamma = \begin{bmatrix} 5 & 1 \\ 1 & 10 \end{bmatrix}$$

**Step 3 — the sum.** By Property 1, $$X_1 + X_2$$ is normal with mean 0 and variance

$$\mathrm{Var}[X_1 + X_2] = \Gamma_{11} + \Gamma_{22} + 2\Gamma_{12} = 5 + 10 + 2 = 17.$$

*Check directly:* $$X_1 + X_2 = 4Z_1 + Z_2$$, whose variance is $$4^2 + 1^2 = 17$$. ✓

**Step 4 — independence.** $$\mathrm{Cov}(X_1, X_2) = \Gamma_{12} = 1 \ne 0$$, so $$X_1$$ and $$X_2$$ are not independent.

**Result:** $$\Gamma = \begin{bmatrix} 5 & 1 \\ 1 & 10 \end{bmatrix}$$, $$X_1 + X_2 \sim N(0, 17)$$, and the pair is dependent.

<div class="ex-lesson"><strong>Core idea:</strong> For joint normals every question reduces to linear algebra on \(\Gamma\): variances of combinations are quadratic forms \(b \cdot \Gamma b\), and independence is read off from zero entries.</div>
</div>

---

### Term Glossary

<div class="glossary-entry">
<div class="gterm">Joint (multivariate) normal distribution <span class="gcat cat-defn">Definition</span></div>
The distribution of a vector \(X = m + AZ\), where \(Z\) is a vector of independent \(N(0,1)\) variables, \(A\) a constant matrix and \(m\) a constant vector. Completely specified by the mean vector \(m\) and the covariance matrix \(\Gamma = AA^T\).
</div>

<div class="glossary-entry">
<div class="gterm">Covariance matrix \(\Gamma\) <span class="gcat cat-defn">Definition</span></div>
The \(n \times n\) matrix with entries \(\Gamma_{jk} = \mathrm{Cov}(X_j, X_k)\). Always symmetric and positive semidefinite. The diagonal holds the variances. For a joint normal vector built as \(X = AZ\), \(\Gamma = AA^T\).
</div>

<div class="glossary-entry">
<div class="gterm">Positive semidefinite matrix <span class="gcat cat-defn">Definition</span></div>
A symmetric matrix \(\Gamma\) with \(b \cdot \Gamma b \ge 0\) for every vector \(b\). For a covariance matrix this number is the variance of \(\sum_j b_j X_j\). Positive definite means the inequality is strict for all \(b \ne 0\); then \(\Gamma\) is invertible and the joint normal vector has a density.
</div>

<div class="glossary-entry">
<div class="gterm">Orthogonal implies independent (for joint normals) <span class="gcat cat-prop">Property</span></div>
If \((X_1, X_2)\) is jointly normal with \(\mathrm{Cov}(X_1, X_2) = 0\), then \(X_1\) and \(X_2\) are independent. False without joint normality.
</div>

<div class="glossary-entry">
<div class="gterm">Rotation lemma (Proposition 2.2.1) <span class="gcat cat-thm">Theorem</span></div>
If \(X, Y\) are independent \(N(0,1)\), then \((X+Y)/\sqrt2\) and \((X-Y)/\sqrt2\) are again independent \(N(0,1)\). Reflects the rotation invariance of the standard Gaussian density and powers the midpoint construction of Brownian motion.
</div>

  </div>
</div>


## Sections 2.3–2.4 — Limits of Random Walks and Brownian Motion
{: #sections-2-3-2-4-limits-of-random-walks-and-brownian-motion}

<div class="chapter-block">
  <button class="chapter-toggle" onclick="toggleChapter('s234')">
    <div class="chapter-toggle-left">
      <span class="chapter-badge">§ 2.3–2.4</span>
      <div>
        <div class="chapter-title">Sections 2.3–2.4 — Limits of Random Walks and Brownian Motion</div>
        <div class="chapter-subtitle">The diffusive scaling \(\Delta x = \sqrt{\Delta t}\), the three assumptions behind "random continuous motion", and the formal definition of Brownian motion</div>
      </div>
    </div>
    <span class="chapter-arrow" id="s234-arrow">▼</span>
  </button>
  <div class="chapter-body" id="s234-body" markdown="1">

### Notation at a Glance

| Symbol | Meaning |
|---|---|
| $$S_n = X_1 + \cdots + X_n$$ | Simple random walk, $$P\{X_j = \pm 1\} = \tfrac12$$ |
| $$\Delta t,\ \Delta x$$ | Time increment and space increment of the rescaled walk |
| $$N$$ | Number of steps per unit of time, $$\Delta t = 1/N$$ |
| $$W^{(N)}_1 = \Delta x\,(X_1 + \cdots + X_N)$$ | Position of the rescaled walk at time 1 |
| $$B_t$$ or $$B(t)$$ | Value of the Brownian motion at time $$t$$ |
| $$t \mapsto B_t$$ | "The function that sends $$t$$ to $$B_t$$": the whole path, viewed as a function of time |
| $$B_t - B_s$$ | Increment of the process over the time interval $$[s, t]$$ |
| $$m,\ \sigma^2$$ | Drift and variance parameter |
| $$N(m(t-s),\ \sigma^2(t-s))$$ | Normal distribution with mean $$m(t-s)$$ and variance $$\sigma^2(t-s)$$ |
| $$\{k/2^n\}$$ | Dyadic rationals: fractions whose denominator is a power of 2 |

---

### Part 1 — The Core Intuition

<div class="note-abstract" markdown="1">
Brownian motion (the Wiener process) is the mathematical model of *random continuous motion*. It can be reached from two directions. From below, it is the limit of a random walk whose steps are made smaller and faster, provided space and time are shrunk in the right proportion: $$\Delta x = \sqrt{\Delta t}$$. From above, it is the essentially unique process with stationary increments, independent increments, and continuous paths. Both routes lead to the same definition: increments are normal, with variance equal to the elapsed time.
</div>

<b>CORE IDEAS</b>

<strong>Space scales like the square root of time.</strong> Halving the spatial step requires quartering the time step. This is the diffusive scaling $$\langle x^2 \rangle \propto t$$ familiar from physics, and it is forced by the fact that variances, not standard deviations, add over independent steps.

<strong>A stochastic process can be viewed in two ways.</strong> For each fixed $$t$$, $$B_t$$ is a random variable, and the values at different times are correlated. Alternatively, the whole path $$t \mapsto B_t$$ is a single random object: a random function.

<strong>Three physical assumptions pin the model down.</strong> Stationary increments, independent increments, and continuous paths leave only two free parameters, the drift $$m$$ and the variance parameter $$\sigma^2$$. Normality of the increments is not an extra assumption; it is a consequence.

<strong>Continuous time needs care.</strong> There are uncountably many times $$t$$, and probability theory only knows how to add up countably many events. The construction therefore works on a countable dense set of times first and then extends by continuity.

---

### Part 2 — Choosing the Scaling

Start with the simple random walk $$S_n = X_1 + \cdots + X_n$$, which takes one step of size $$\Delta x = 1$$ per time unit $$\Delta t = 1$$. Now speed it up: take $$N$$ steps per unit time, so $$\Delta t = 1/N$$, and let each step have size $$\pm\Delta x$$, still to be chosen. After $$N$$ steps the clock reads $$N \Delta t = 1$$ and the position is

$$W^{(N)}_1 = \Delta x\,(X_1 + \cdots + X_N).$$

**Requirement:** the position at time 1 should have a variance that neither blows up nor collapses as $$N \to \infty$$. Ask for $$\mathrm{Var}[W^{(N)}_1] = 1$$ and compute:

$$
\begin{aligned}
\mathrm{Var}\bigl[\Delta x\,(X_1 + \cdots + X_N)\bigr]
&= (\Delta x)^2\,\mathrm{Var}[X_1 + \cdots + X_N] && \text{(constant comes out squared)} \\
&= (\Delta x)^2\,\bigl[\mathrm{Var}(X_1) + \cdots + \mathrm{Var}(X_N)\bigr] && \text{(variances add)} \\
&= (\Delta x)^2\,N && (\mathrm{Var}(X_j) = E[X_j^2] = 1)
\end{aligned}
$$

Setting this equal to 1:

<div class="result-box" markdown="1">
**Diffusive scaling:** $$\Delta x = \sqrt{1/N} = \sqrt{\Delta t}.$$
</div>

With this choice $$W^{(N)}_1 = (X_1 + \cdots + X_N)/\sqrt{N}$$, which is exactly the standardised sum of §2.1. By the central limit theorem it is approximately $$N(0,1)$$ for large $$N$$. Applying the same reasoning to the position at any time $$t$$ (after $$tN$$ steps) gives variance $$(\Delta x)^2 \cdot tN = t$$: the limit process should satisfy $$B_t \sim N(0, t)$$.

| Choice of $$\Delta x$$ | $$\mathrm{Var}[W^{(N)}_1] = (\Delta x)^2 N$$ | What the limit looks like |
|---|---|---|
| $$\Delta x = \Delta t = 1/N$$ (too small) | $$1/N \to 0$$ | The walk freezes at the origin |
| $$\Delta x = \sqrt{\Delta t} = 1/\sqrt{N}$$ | $$1$$ | A genuinely random continuous path |
| $$\Delta x = 1$$ (too large) | $$N \to \infty$$ | The walk explodes |

<figure>
  <img src="/assets/img/lawler-stochastic-calculus/chapter-2-random-walk-scaling.png" alt="Three simulated random walks on the time interval from 0 to 1 with 10, 100 and 10000 steps. As the number of steps grows the zig-zag path turns into a rough continuous curve of the same overall size." style="display: block; width: 100%; max-width: 760px; height: auto; margin: 0 auto;">
  <figcaption>Random walks with \(\Delta t = 1/N\) and \(\Delta x = 1/\sqrt{N}\). The overall size of the path stays of order one while the individual steps disappear; the limit is a Brownian path. Original figure (simulation).</figcaption>
</figure>

Brownian motion could be defined as this limit, but making "limit of random paths" precise is subtle. The book instead defines it directly by its properties and keeps the random walk as intuition.

---

### Part 3 — The Three Assumptions

Let $$B_t$$ denote the position at time $$t$$. The phrase "random continuous motion" is turned into three assumptions.

| Assumption | Statement | Meaning |
|---|---|---|
| **Stationary increments** | For $$s < t$$, the distribution of $$B_t - B_s$$ is the same as that of $$B_{t-s} - B_0$$ | The statistical rules of the motion do not change with time: the displacement over an interval depends only on the length of the interval. |
| **Independent increments** | For $$s < t$$, $$B_t - B_s$$ is independent of the values $$B_r$$, $$r \le s$$ | The past gives no help in predicting the next displacement. |
| **Continuous paths** | The function $$t \mapsto B_t$$ is continuous | The particle does not teleport. |

It is a theorem (Theorem 6.8.4 of the book) that a process with these three properties must have **normally distributed** increments. The intuition is the CLT: by the first two assumptions, $$B_t - B_s$$ can be cut into as many i.i.d. pieces as desired, and by continuity all the pieces are small.

#### Why the mean and variance must be linear in time

Suppose such a process exists with $$B_0 = 0$$, and let $$m = E[B_1]$$ and $$\sigma^2 = \mathrm{Var}[B_1]$$. For $$s < t$$ split $$B_t = B_s + (B_t - B_s)$$:

$$
\begin{aligned}
E[B_t] &= E[B_s] + E[B_t - B_s] = E[B_s] + E[B_{t-s}] && \text{(stationary increments)} \\
\mathrm{Var}[B_t] &= \mathrm{Var}[B_s] + \mathrm{Var}[B_t - B_s] = \mathrm{Var}[B_s] + \mathrm{Var}[B_{t-s}] && \text{(independent, then stationary)}
\end{aligned}
$$

Write $$f(t) = E[B_t]$$. The first line says $$f(t) = f(s) + f(t - s)$$, that is, $$f(a + b) = f(a) + f(b)$$ for all $$a, b \ge 0$$. A reasonable function with this additivity property must be linear, $$f(t) = t\,f(1)$$. (For example $$f(2) = f(1) + f(1)$$, $$f(1) = f(\tfrac12) + f(\tfrac12)$$, and so on for all fractions.) The same argument applies to the variance. Therefore

$$E[B_t] = m\,t, \qquad \mathrm{Var}[B_t] = \sigma^2\,t.$$

<div class="result-box" markdown="1">
**Consequence:** the standard deviation of the displacement grows like $$\sqrt{t}$$, not like $$t$$. Ballistic motion ($$x \propto t$$) has displacement proportional to time; diffusive motion has *squared* displacement proportional to time.
</div>

---

### Part 4 — The Definition

Since the increments have to be normal anyway, the normal distribution is put into the definition.

<div class="example-block" markdown="1">
<div class="ex-title">Definition — Brownian Motion <span class="ex-pill pill-defn">Definition</span></div>

A stochastic process $$B_t$$ is called a (one-dimensional) **Brownian motion with drift $$m$$ and variance (parameter) $$\sigma^2$$ starting at the origin** if it satisfies the following.

1. $$B_0 = 0$$.
2. For $$s < t$$, the distribution of $$B_t - B_s$$ is normal with mean $$m(t-s)$$ and variance $$\sigma^2(t-s)$$.
3. If $$s < t$$, the random variable $$B_t - B_s$$ is independent of the values $$B_r$$ for $$r \le s$$.
4. With probability one, the function $$t \mapsto B_t$$ is a continuous function of $$t$$.

If $$m = 0$$ and $$\sigma^2 = 1$$, then $$B_t$$ is called a **standard Brownian motion**.
</div>

**Unpacking the four conditions.**

- *Condition 2* combines stationarity (the distribution depends only on $$t - s$$) with the normal law. Note that it is the **variance**, not the standard deviation, that is proportional to elapsed time.
- *Condition 3* is the independent-increments assumption. A useful consequence: increments over non-overlapping time intervals are independent of each other.
- *Condition 4* is about each individual path. "With probability one" allows a set of exceptional outcomes of total probability zero.

**Every Brownian motion is a rescaled standard one.** Recall that if $$Z \sim N(0,1)$$ then $$\sigma Z + m \sim N(m, \sigma^2)$$. In the same way:

<div class="result-box" markdown="1">
If $$B_t$$ is a standard Brownian motion and $$Y_t = \sigma B_t + m t$$, then $$Y_t$$ is a Brownian motion with drift $$m$$ and variance $$\sigma^2$$.
</div>

*Check of condition 2:* $$Y_t - Y_s = \sigma(B_t - B_s) + m(t - s)$$. Since $$B_t - B_s \sim N(0, t-s)$$, multiplying by $$\sigma$$ multiplies the variance by $$\sigma^2$$ and adding the constant $$m(t-s)$$ shifts the mean: $$Y_t - Y_s \sim N(m(t-s), \sigma^2(t-s))$$. Conditions 1, 3 and 4 are inherited directly from $$B$$. So it is enough to construct, and to study, the standard case.

<div class="example-block" markdown="1">
<div class="ex-title">Supplementary example — probabilities from the definition <span class="ex-pill pill-num">Numerical</span></div>

**(a) Standard Brownian motion.** Find $$P\{B_4 - B_1 > 3\}$$.

- By condition 2, $$B_4 - B_1 \sim N(0, 4 - 1) = N(0, 3)$$: standard deviation $$\sqrt3$$.
- Standardise: $$B_4 - B_1 = \sqrt3\,Z$$ with $$Z \sim N(0,1)$$, so the event is $$\{Z > 3/\sqrt3\} = \{Z > \sqrt3\} \approx \{Z > 1.732\}$$.
- $$P\{Z > 1.732\} = 1 - \Phi(1.732) \approx 0.042$$.

**(b) With drift.** Let $$Y_t = 2B_t + 0.5\,t$$ (drift $$m = 0.5$$, variance parameter $$\sigma^2 = 4$$). Find $$P\{Y_4 > 0\}$$.

- $$Y_4 \sim N(m\cdot 4,\ \sigma^2 \cdot 4) = N(2, 16)$$: mean 2, standard deviation 4.
- Standardise: $$Y_4 = 2 + 4Z$$, so $$\{Y_4 > 0\} = \{Z > -0.5\}$$.
- $$P\{Z > -0.5\} = \Phi(0.5) \approx 0.691$$.

<div class="ex-lesson"><strong>Core idea:</strong> Any question about a single increment is a one-line normal computation: identify the mean \(m(t-s)\) and the variance \(\sigma^2(t-s)\), standardise, and use \(\Phi\). The variance is proportional to the <em>length of the time interval</em>, wherever that interval sits.</div>
</div>

<div class="misconception-block">
  <div class="mc-header"><span class="mc-icon">⚠️</span><span class="mc-label"><b>Common Misconception</b></span></div>
  <div class="mc-wrong"><strong>Wrong:</strong> "Brownian motion in this book is the physical motion of a pollen grain in water."</div>
  <div class="mc-correct"><strong>Correct:</strong> Here "Brownian motion" and "Wiener process" both mean the mathematical model defined above. Physical Brownian motion is a real phenomenon for which this is one possible model (the overdamped, long-time limit; at very short times a real particle has a finite velocity, unlike the model). In physics notation the model is often written \(\dot{x}(t) = \xi(t)\) with white noise \(\langle \xi(t)\xi(t') \rangle = \delta(t - t')\); the Brownian motion \(B_t\) is the integral of \(\xi\). The notation \(W_t\) is also common, especially in finance.</div>
</div>

---

### Part 5 — The Difficulty with Continuous Time

The basic rule of probability is **countable additivity**: if $$A_1, A_2, \ldots$$ is a sequence of disjoint events, then

$$P\Bigl[\bigcup_{n=1}^{\infty} A_n\Bigr] = \sum_{n=1}^{\infty} P[A_n].$$

"Countable" means the events can be listed as a first, a second, a third, and so on. The rule does **not** extend to uncountable families, and the real numbers are uncountable. A familiar example: if $$Z \sim N(0,1)$$, then $$P\{Z = x\} = 0$$ for every single real number $$x$$, and yet

$$1 = P\{Z \in \mathbb{R}\} = P\Bigl[\bigcup_{x \in \mathbb{R}} \{Z = x\}\Bigr] \;\ne\; \sum_{x \in \mathbb{R}} P\{Z = x\} = 0.$$

Uncountably many events of probability zero can add up to something of positive probability. A process indexed by continuous time involves uncountably many random variables $$B_t$$, so statements about "all $$t$$ at once" (such as continuity of the path) cannot be handled one time point at a time.

**The way out** uses a fact about continuous functions: if $$g : [0, \infty) \to \mathbb{R}$$ is continuous and its values are known on a countable **dense** set (a set that comes arbitrarily close to every point), then its values are known everywhere, because $$g(t) = \lim_{t_n \to t} g(t_n)$$. The dyadic rationals

$$\Bigl\{\frac{k}{2^n} : k = 0, 1, 2, \ldots;\ n = 0, 1, 2, \ldots\Bigr\}$$

are such a set. The strategy for constructing Brownian motion is therefore:

1. Define $$B_t$$ when $$t$$ is a dyadic rational (countably many times).
2. Prove that, with probability one, $$t \mapsto B_t$$ is continuous on the dyadics. This is the hard step.
3. Extend $$B_t$$ to all other $$t$$ by continuity.

Section 2.5 carries this out. It can be skipped on a first reading, taking on faith that Brownian motion exists.

---

### Term Glossary

<div class="glossary-entry">
<div class="gterm">Stochastic process <span class="gcat cat-defn">Definition</span></div>
A collection of random variables indexed by time, \(\{B_t\}\). Equivalently a random function \(t \mapsto B_t\): each outcome \(\omega\) produces one entire path.
</div>

<div class="glossary-entry">
<div class="gterm">Diffusive scaling <span class="gcat cat-prop">Property</span></div>
The relation \(\Delta x = \sqrt{\Delta t}\) between the space and time steps of a random walk that is needed for a nontrivial limit. Equivalent to the statement that the variance of the displacement is proportional to time.
</div>

<div class="glossary-entry">
<div class="gterm">Stationary increments <span class="gcat cat-prop">Property</span></div>
The distribution of \(B_t - B_s\) depends only on the length \(t - s\) of the time interval, not on where the interval is located.
</div>

<div class="glossary-entry">
<div class="gterm">Independent increments <span class="gcat cat-prop">Property</span></div>
For \(s < t\), the increment \(B_t - B_s\) is independent of everything the process did up to time \(s\). In particular, increments over disjoint time intervals are independent.
</div>

<div class="glossary-entry">
<div class="gterm">Brownian motion with drift \(m\) and variance \(\sigma^2\) <span class="gcat cat-defn">Definition</span></div>
A process with \(B_0 = 0\), increments \(B_t - B_s \sim N(m(t-s), \sigma^2(t-s))\) independent of the past, and continuous paths. Equal to \(\sigma B_t + mt\) for a standard Brownian motion \(B_t\).
</div>

<div class="glossary-entry">
<div class="gterm">Standard Brownian motion <span class="gcat cat-defn">Definition</span></div>
Brownian motion with \(m = 0\) and \(\sigma^2 = 1\): \(B_t - B_s \sim N(0, t - s)\). Also called the Wiener process.
</div>

<div class="glossary-entry">
<div class="gterm">Dyadic rationals <span class="gcat cat-defn">Definition</span></div>
Numbers of the form \(k/2^n\). They are countable and dense in the real line, so a continuous function is determined by its values on them.
</div>

<div class="glossary-entry">
<div class="gterm">Countable additivity <span class="gcat cat-prop">Property</span></div>
\(P[\bigcup_n A_n] = \sum_n P[A_n]\) for a <em>sequence</em> of disjoint events. Fails for uncountable unions, which is the source of all technical care in continuous-time probability.
</div>

  </div>
</div>


## Section 2.5 — Construction of Brownian Motion
{: #section-2-5-construction-of-brownian-motion}

<div class="chapter-block">
  <button class="chapter-toggle" onclick="toggleChapter('s25')">
    <div class="chapter-toggle-left">
      <span class="chapter-badge">§ 2.5</span>
      <div>
        <div class="chapter-title">Section 2.5 — Construction of Brownian Motion</div>
        <div class="chapter-subtitle">Advanced and optional: the midpoint construction on dyadic times, and the estimate that makes the paths continuous</div>
      </div>
    </div>
    <span class="chapter-arrow" id="s25-arrow">▼</span>
  </button>
  <div class="chapter-body" id="s25-body" markdown="1">

<div class="warning-box" markdown="1">
**Reading guide:** in the book this section is set in the small font reserved for advanced material, and the reader is invited to skip it and simply accept that Brownian motion exists. Part 2 below (the midpoint recipe) is worth reading because it is also a practical simulation algorithm. Part 3 (the continuity proof) can be skimmed for its conclusion.
</div>

### Notation at a Glance

| Symbol | Meaning |
|---|---|
| $$D_n = \{k/2^n : k = 0, 1, \ldots, 2^n\}$$ | Dyadic rationals in $$[0,1]$$ with denominator $$2^n$$ |
| $$D = \bigcup_n D_n$$ | All dyadic rationals in $$[0,1]$$ |
| $$D_{n+1} \setminus D_n$$ | The points that are new at level $$n+1$$: the midpoints $$(2k+1)/2^{n+1}$$ |
| $$\{Z_q : q \in D\}$$ | Independent $$N(0,1)$$ variables, one for each dyadic time $$q$$ |
| $$K_n$$ | $$\sup\{\lvert B_s - B_t \rvert : s, t \in D,\ \lvert s - t \rvert \le 2^{-n}\}$$: largest change over time gaps up to $$2^{-n}$$ |
| $$J_n$$ | Largest excursion of the path within any one of the $$2^n$$ intervals of level $$n$$ |
| $$Y$$ | $$\sup\{\lvert B_q \rvert : q \in D\}$$: largest absolute value on $$[0,1]$$ |
| $$\alpha$$ | Hölder exponent, $$0 < \alpha < \tfrac12$$ |
| $$\log$$ | Natural logarithm |

---

### Part 1 — The Core Intuition

<div class="note-abstract" markdown="1">
The construction builds a Brownian path on $$[0,1]$$ by successive refinement. First choose the endpoint $$B_1$$. Then choose the midpoint value $$B_{1/2}$$: the average of the two neighbours plus an independent normal kick. Then the quarter points, and so on forever. The rotation lemma (Proposition 2.2.1) guarantees that at every stage the increments are independent normals with the correct variances. The remaining work is to show that the infinitely many kicks, which get smaller and smaller, produce a continuous function.
</div>

<b>CORE IDEAS</b>

<strong>Midpoint = average of neighbours + independent noise.</strong> Given the values at the two ends of an interval, the value in the middle is centred at their average, with a variance equal to one quarter of the interval length.

<strong>The paths are continuous because Gaussian tails are extremely thin.</strong> Over an interval of length $$2^{-n}$$ a typical change is of size $$2^{-n/2}$$. There are $$2^n$$ such intervals, but the probability of an increment many standard deviations large decays like $$e^{-a^2/2}$$, which beats the factor $$2^n$$.

<strong>The proof gives more than continuity.</strong> It shows that increments over time $$h$$ are no larger than about $$h^{\alpha}$$ for every $$\alpha < \tfrac12$$: the paths are Hölder continuous of every order below one half (see §2.6).

---

### Part 2 — The Midpoint Construction

Work on a probability space that carries a countable family of independent standard normals $$\{Z_q : q \in D\}$$, one for each dyadic time.

**Level 0.** Set $$B_0 = 0$$ and $$B_1 = Z_1$$. Then $$B_1 \sim N(0,1)$$, as required.

**Level 1 — the midpoint $$\tfrac12$$.** Define

$$B_{1/2} = \frac{B_1}{2} + \frac{Z_{1/2}}{2}, \qquad\text{so that}\qquad B_1 - B_{1/2} = \frac{B_1}{2} - \frac{Z_{1/2}}{2}.$$

The first term $$B_1/2$$ is the average of the neighbouring values $$B_0 = 0$$ and $$B_1$$; it equals $$E[B_{1/2} \mid B_1]$$. The second term is fresh, independent randomness.

*Check with the rotation lemma.* Put $$X = B_1 = Z_1$$ and $$Y = Z_{1/2}$$, independent $$N(0,1)$$. The two half-increments are

$$B_{1/2} - B_0 = \frac{X + Y}{2} = \frac{1}{\sqrt2}\cdot\frac{X + Y}{\sqrt2}, \qquad B_1 - B_{1/2} = \frac{X - Y}{2} = \frac{1}{\sqrt2}\cdot\frac{X - Y}{\sqrt2}.$$

By Proposition 2.2.1, $$(X+Y)/\sqrt2$$ and $$(X-Y)/\sqrt2$$ are independent $$N(0,1)$$. Multiplying by $$1/\sqrt2$$ gives variance $$\tfrac12$$. So the two half-increments are **independent, each $$N(0, \tfrac12)$$**, exactly what Brownian motion demands for intervals of length $$\tfrac12$$.

**Level $$n+1$$ — the general midpoint.** Suppose the values on $$D_n$$ have been defined. A new point has the form $$q = (2k+1)/2^{n+1}$$, the midpoint of the level-$$n$$ interval from $$k2^{-n}$$ to $$(k+1)2^{-n}$$. Define

$$B_q = B_{k2^{-n}} + \frac{B_{(k+1)2^{-n}} - B_{k2^{-n}}}{2} + \frac{Z_q}{2^{(n+2)/2}}.$$

The first two terms are the average of the two neighbours, $$\tfrac12\bigl(B_{k2^{-n}} + B_{(k+1)2^{-n}}\bigr)$$, which is the conditional expectation of $$B_q$$ given the neighbours. The last term is independent noise.

*Why the noise has standard deviation $$2^{-(n+2)/2}$$.* Let $$h = 2^{-n}$$ be the length of the interval and $$I$$ the increment across it, so $$I \sim N(0, h)$$. The construction splits $$I$$ into a left half $$I/2 + \varepsilon$$ and a right half $$I/2 - \varepsilon$$, where $$\varepsilon$$ is the noise term. Each half must have variance $$h/2$$:

$$\mathrm{Var}\Bigl[\frac{I}{2} + \varepsilon\Bigr] = \frac{h}{4} + \mathrm{Var}[\varepsilon] = \frac{h}{2} \quad\Longrightarrow\quad \mathrm{Var}[\varepsilon] = \frac{h}{4} = 2^{-n-2},$$

so the standard deviation is $$2^{-(n+2)/2}$$. With this choice the two halves are also uncorrelated, $$\mathrm{Cov}(\tfrac{I}{2} + \varepsilon, \tfrac{I}{2} - \varepsilon) = \tfrac{h}{4} - \tfrac{h}{4} = 0$$, hence independent because they are jointly normal (§2.2, Property 6).

<figure>
  <img src="/assets/img/lawler-stochastic-calculus/chapter-2-dyadic-construction.png" alt="Four panels showing a path defined on 2, 3, 9 and 257 dyadic points. Each refinement keeps the earlier points fixed and adds a midpoint displaced from the straight line between its neighbours." style="display: block; width: 100%; max-width: 820px; height: auto; margin: 0 auto;">
  <figcaption>The midpoint construction. Each level keeps the values already chosen (dashed line: an earlier level) and inserts midpoints equal to the average of the two neighbours plus an independent normal displacement whose size shrinks by \(1/\sqrt2\) per level. Original figure (simulation).</figcaption>
</figure>

<div class="result-box" markdown="1">
**After level $$n$$:** the $$2^n$$ increments $$B_{k2^{-n}} - B_{(k-1)2^{-n}}$$, $$k = 1, \ldots, 2^n$$, are independent, each $$N(0, 2^{-n})$$. Consequently $$\{B_q : q \in D\}$$ satisfies conditions 1–3 of the definition of Brownian motion (for dyadic times).
</div>

---

### Part 3 — Continuity on the Dyadics

What remains is condition 4. Define

$$K_n = \sup\bigl\{\lvert B_s - B_t \rvert : s, t \in D,\ \lvert s - t \rvert \le 2^{-n}\bigr\},$$

the largest change of the path over any time gap of at most $$2^{-n}$$. Saying that the path is *uniformly continuous* on $$D$$ is the same as saying $$K_n \to 0$$ as $$n \to \infty$$: small time gaps force small changes. A uniformly continuous function on the dense set $$D$$ extends uniquely to a continuous function on $$[0,1]$$.

<div class="example-block" markdown="1">
<div class="ex-title">Proposition 2.5.1 — Modulus of continuity <span class="ex-pill pill-prop">Proposition</span></div>

With probability one, for all $$\alpha < \tfrac12$$,

$$\lim_{n\to\infty} 2^{\alpha n} K_n = 0. \tag{2.2}$$

In particular $$K_n \to 0$$.
</div>

**Reading (2.2).** It says $$K_n$$ is much smaller than $$2^{-\alpha n} = (2^{-n})^{\alpha}$$: over a time gap $$h = 2^{-n}$$ the path moves by less than $$h^{\alpha}$$, for any $$\alpha$$ below $$\tfrac12$$. This matches the heuristic $$\lvert \Delta B \rvert \approx \sqrt{h}$$.

#### Outline of the proof

**Step 1 — reduce to excursions within single intervals.** Let

$$J_n = \max_{j = 1, \ldots, 2^n} Y(j,n), \qquad Y(j,n) = \sup\bigl\{\lvert B_q - B_{(j-1)2^{-n}} \rvert : q \in D,\ (j-1)2^{-n} \le q \le j2^{-n}\bigr\}.$$

$$Y(j,n)$$ measures how far the path strays from its starting value inside the $$j$$-th interval of level $$n$$. Two times within $$2^{-n}$$ of each other lie in the same or in adjacent intervals, so the triangle inequality gives $$K_n \le 3J_n$$. It is enough to control $$J_n$$.

**Step 2 — union bound.** $$J_n \ge \epsilon$$ means that at least one of the $$2^n$$ quantities $$Y(j,n)$$ is $$\ge \epsilon$$. The probability of a union is at most the sum of the probabilities, and all $$Y(j,n)$$ have the same distribution (stationary increments):

$$P\{J_n \ge \epsilon\} \le \sum_{j=1}^{2^n} P\{Y(j,n) \ge \epsilon\} = 2^n\,P\{Y(1,n) \ge \epsilon\}.$$

**Step 3 — scaling.** $$Y(1,n)$$ is the largest absolute value of the path on $$[0, 2^{-n}]$$. Shrinking time by the factor $$2^{-n}$$ shrinks space by $$2^{-n/2}$$, so $$Y(1,n)$$ has the same distribution as $$2^{-n/2}\,Y$$, where $$Y = \sup\{\lvert B_q \rvert : q \in D\}$$ is the largest absolute value on $$[0,1]$$. Choosing $$\epsilon = C\sqrt{n}\,2^{-n/2}$$:

$$P\bigl\{J_n \ge C\sqrt{n}\,2^{-n/2}\bigr\} \le 2^n\,P\{Y \ge C\sqrt{n}\}.$$

**Step 4 — a Gaussian tail bound for the maximum.**

<div class="example-block" markdown="1">
<div class="ex-title">Lemma 2.5.2 <span class="ex-pill pill-prop">Lemma</span></div>

For every $$a \ge 4$$,

$$P\{Y > a\} \le 4\,P\{B_1 \ge a\} \le e^{-a^2/2}.$$

**Idea of the first inequality (a reflection argument).** Suppose the path exceeds $$a$$ in absolute value at some dyadic time $$q$$, for the first time. After that moment the remaining increment $$B_1 - B_q$$ is independent of the past and symmetric, so with probability $$\tfrac12$$ it has the same sign as $$B_q$$, and then $$\lvert B_1 \rvert \ge \lvert B_q \rvert > a$$. So at least half of the paths that ever exceed $$a$$ are still beyond $$a$$ at time 1:

$$P\{\lvert B_1 \rvert > a\} \ge \tfrac12\,P\{Y > a\} \quad\Longrightarrow\quad P\{Y > a\} \le 2\,P\{\lvert B_1 \rvert > a\} = 4\,P\{B_1 > a\}.$$

The last equality is the symmetry of the normal distribution, $$P\{\lvert B_1 \rvert > a\} = 2P\{B_1 > a\}$$.

**The second inequality (estimating a Gaussian tail).** For $$x \ge a$$ we have $$x^2 \ge ax$$, hence $$e^{-x^2/2} \le e^{-ax/2}$$, and the larger integrand can be integrated exactly:

$$4\,P\{B_1 > a\} = \frac{4}{\sqrt{2\pi}}\int_a^{\infty} e^{-x^2/2}\,dx \le 2\int_a^{\infty} e^{-ax/2}\,dx = 2\cdot\frac{2}{a}\,e^{-a^2/2} = \frac{4}{a}\,e^{-a^2/2} \le e^{-a^2/2}.$$

The steps use $$4/\sqrt{2\pi} \approx 1.6 \le 2$$, then $$\int_a^\infty e^{-ax/2}dx = \tfrac{2}{a}e^{-a\cdot a/2}$$, and finally $$4/a \le 1$$ because $$a \ge 4$$.
</div>

**Step 5 — sum over $$n$$ and apply Borel–Cantelli.** Put $$a = C\sqrt{n}$$ in the lemma: $$P\{Y \ge C\sqrt{n}\} \le e^{-C^2 n/2}$$. Then

$$\sum_{n=1}^{\infty} 2^n\,P\{Y \ge C\sqrt{n}\} \le \sum_{n=1}^{\infty} 2^n e^{-C^2 n/2} = \sum_{n=1}^{\infty} \bigl(2\,e^{-C^2/2}\bigr)^n. \tag{2.3}$$

This is a geometric series. It converges when the ratio $$2e^{-C^2/2}$$ is less than 1, that is, when $$C^2/2 > \log 2$$, or $$C > \sqrt{2\log 2}$$.

The **Borel–Cantelli lemma** states: if $$\sum_n P(A_n) < \infty$$, then with probability one only finitely many of the events $$A_n$$ occur. (Reason: the expected number of events that occur is $$\sum_n P(A_n)$$; a finite expectation forces a finite count.) Applied to $$A_n = \{J_n \ge C\sqrt{n}\,2^{-n/2}\}$$: with probability one, for all large $$n$$,

$$J_n < C\sqrt{n}\,2^{-n/2}.$$

**Step 6 — conclude.** For $$\alpha < \tfrac12$$,

$$2^{\alpha n} K_n \le 3\cdot 2^{\alpha n} J_n \le 3C\,\sqrt{n}\;2^{-(1/2 - \alpha)n} \longrightarrow 0,$$

because the exponential decay $$2^{-(1/2-\alpha)n}$$ beats the slow growth of $$\sqrt{n}$$. This is (2.2). ∎

**Finishing the construction.** With probability one the function $$q \mapsto B_q$$ is uniformly continuous on $$D$$. Define, for every $$t \in [0,1]$$,

$$B_t = \lim_{t_n \to t} B_{t_n}, \qquad t_n \in D.$$

One then checks that the extended process still satisfies conditions 1–3; this is straightforward and omitted in the book. Brownian motion on $$[0, \infty)$$ is obtained by gluing independent copies end to end.

<div class="misconception-block">
  <div class="mc-header"><span class="mc-icon">⚠️</span><span class="mc-label"><b>Common Misconception</b></span></div>
  <div class="mc-wrong"><strong>Wrong:</strong> "Specifying that increments are independent \(N(0, t-s)\) variables already defines Brownian motion; continuity of the paths is automatic."</div>
  <div class="mc-correct"><strong>Correct:</strong> Conditions 1–3 only describe the joint distributions at finitely many times. Continuity is a statement about uncountably many times at once and does not follow from them (one can alter a process at a random time without changing any finite-dimensional distribution). It has to be proved for a specific construction, and that proof is the content of Proposition 2.5.1.</div>
</div>

---

### Term Glossary

<div class="glossary-entry">
<div class="gterm">Midpoint (Lévy) construction <span class="gcat cat-defn">Definition</span></div>
Recursive definition of Brownian motion on the dyadic rationals: the value at the midpoint of a level-\(n\) interval is the average of the endpoint values plus an independent \(N(0, 2^{-(n+2)})\) variable. The name "Lévy construction" is the standard one in the literature; the book does not use it.
</div>

<div class="glossary-entry">
<div class="gterm">Uniform continuity <span class="gcat cat-defn">Definition</span></div>
For every \(\epsilon > 0\) there is a \(\delta > 0\) such that \(\lvert s - t \rvert \le \delta\) implies \(\lvert B_s - B_t \rvert < \epsilon\), with the same \(\delta\) working everywhere. Equivalent to \(K_n \to 0\). It is what allows a function defined on a dense set to be extended continuously.
</div>

<div class="glossary-entry">
<div class="gterm">Union bound <span class="gcat cat-prop">Property</span></div>
\(P[A_1 \cup \cdots \cup A_N] \le P[A_1] + \cdots + P[A_N]\), with no independence or disjointness needed. Used to pass from one interval to all \(2^n\) intervals.
</div>

<div class="glossary-entry">
<div class="gterm">Borel–Cantelli lemma <span class="gcat cat-thm">Theorem</span></div>
If \(\sum_n P(A_n) < \infty\), then with probability one only finitely many of the events \(A_n\) occur. The standard tool for turning a summable sequence of probability estimates into an "almost sure, for all large \(n\)" statement.
</div>

<div class="glossary-entry">
<div class="gterm">Gaussian tail bound <span class="gcat cat-prop">Property</span></div>
For \(Z \sim N(0,1)\) the probability \(P\{Z > a\}\) decays like \(e^{-a^2/2}\). This super-exponential decay is what makes the maximum of \(2^n\) increments only \(\sqrt{n}\) standard deviations large.
</div>

  </div>
</div>


## Section 2.6 — Understanding Brownian Motion
{: #section-2-6-understanding-brownian-motion}

<div class="chapter-block">
  <button class="chapter-toggle" onclick="toggleChapter('s26')">
    <div class="chapter-toggle-left">
      <span class="chapter-badge">§ 2.6</span>
      <div>
        <div class="chapter-title">Section 2.6 — Understanding Brownian Motion</div>
        <div class="chapter-subtitle">Rough paths with \(\lvert \Delta B \rvert \approx \sqrt{\Delta t}\), and four complementary descriptions: continuous martingale, Markov process, Gaussian process, self-similar process</div>
      </div>
    </div>
    <span class="chapter-arrow" id="s26-arrow">▼</span>
  </button>
  <div class="chapter-body" id="s26-body" markdown="1">

### Notation at a Glance

| Symbol | Meaning |
|---|---|
| $$\Delta t$$ | A small time step |
| $$\Delta B_t = B_{t + \Delta t} - B_t$$ | Increment of the Brownian motion over the step |
| $$N_0, N_1, N_2, \ldots$$ | Independent $$N(0,1)$$ random numbers (as produced by a computer) |
| $$\lvert f(s) - f(t) \rvert \le C\lvert s - t \rvert^{\alpha}$$ | Hölder continuity of order $$\alpha$$ |
| $$\{\mathcal{F}_t\}$$ | Continuous-time filtration: $$\mathcal{F}_t$$ is the information available at time $$t$$ |
| $$E[M_t \mid \mathcal{F}_s] = M_s$$ | Martingale property in continuous time ($$s < t$$) |
| $$\hat{B}_s = B_{t+s} - B_t$$ | The process restarted at time $$t$$ |
| $$\mathrm{Cov}(B_s, B_t) = \min\{s, t\}$$ | Covariance function of standard Brownian motion |
| $$Y_t = B_{at}/\sqrt{a}$$ | Rescaled Brownian motion ($$a > 0$$) |
| $$s \wedge t$$ | $$\min\{s, t\}$$ |

---

### Part 1 — The Core Intuition

<div class="note-abstract" markdown="1">
A Brownian path is continuous but extremely rough: over a short time $$\Delta t$$ it moves by about $$\sqrt{\Delta t}$$, which is enormously larger than $$\Delta t$$. As a result the path has no velocity at any instant. This one scaling relation, $$\lvert \Delta B \rvert \approx \sqrt{\Delta t}$$, is the reason ordinary calculus fails for Brownian motion and a new calculus (Chapter 3) is needed. The section then looks at Brownian motion through four lenses, each of which generalises in a different direction.
</div>

<b>CORE IDEAS</b>

<strong>$$\lvert \Delta B_t \rvert \approx \sqrt{\Delta t}$$ is the fundamental relation.</strong> It gives continuity ($$\sqrt{\Delta t} \to 0$$) and non-differentiability ($$\sqrt{\Delta t}/\Delta t \to \infty$$) at the same time.

<strong>Brownian motion is a martingale.</strong> The best prediction of a future value is the present value. It is the continuous-time, continuous-path version of the fair game of Chapter 1.

<strong>Brownian motion is Markov.</strong> The future depends on the past only through the present position. Restarting the clock at any time gives a fresh Brownian motion.

<strong>Brownian motion is Gaussian.</strong> Its values at any finite set of times are joint normal, with covariance $$\min\{s,t\}$$.

<strong>Brownian motion is self-similar.</strong> Zooming in on a path, with space stretched by the square root of the time stretch, produces a statistically identical path. There is no characteristic scale.

---

### Part 2 — Simulation and the Square-Root Rule

To simulate a standard Brownian motion, choose a small $$\Delta t$$ and sample the path at the times $$0, \Delta t, 2\Delta t, \ldots$$ By the definition, each increment $$B_{(k+1)\Delta t} - B_{k\Delta t}$$ is $$N(0, \Delta t)$$, independent of the earlier ones. A $$N(0,\Delta t)$$ variable is $$\sqrt{\Delta t}$$ times a $$N(0,1)$$ variable, so with independent standard normals $$N_0, N_1, \ldots$$:

$$B_{(k+1)\Delta t} = B_{k\Delta t} + \sqrt{\Delta t}\;N_k, \qquad\text{i.e.}\qquad \Delta B_{k\Delta t} = \sqrt{\Delta t}\;N_k.$$

Since $$N_k$$ is typically of size 1,

<div class="result-box" markdown="1">
**Fundamental relation:** $$\lvert \Delta B_t \rvert = \lvert B_{t+\Delta t} - B_t \rvert \approx \sqrt{\Delta t}.$$
</div>

**Consequence 1 — continuity.** As $$\Delta t \to 0$$, $$\sqrt{\Delta t} \to 0$$: nearby times have nearby values.

**Consequence 2 — no derivative.** The derivative at time $$t$$ would be

$$\lim_{\Delta t \to 0}\frac{B_{t+\Delta t} - B_t}{\Delta t}.$$

The numerator is of order $$\sqrt{\Delta t}$$, so the ratio is of order $$\sqrt{\Delta t}/\Delta t = 1/\sqrt{\Delta t}$$, which blows up. For $$\Delta t = 10^{-6}$$ the displacement is about $$10^{-3}$$, a thousand times larger than a smooth function with slope 1 would move.

<div class="example-block" markdown="1">
<div class="ex-title">Theorem 2.6.1 — Nowhere differentiability <span class="ex-pill pill-thm">Theorem</span></div>

With probability one, the function $$t \mapsto B_t$$ is nowhere differentiable.
</div>

**A second reason, from independence.** If the path had a derivative at time $$t$$, that slope could be computed from the past values $$B_s$$, $$s \le t$$ (as a limit of difference quotients from the left). The slope would then predict the sign of the next increment $$B_{t+\Delta t} - B_t$$. But the next increment is independent of the past. A process whose future increments are unpredictable cannot have a velocity.

#### The order of the quantifiers matters

Theorem 2.6.1 says: *with probability one, for every $$t$$*, there is no derivative at $$t$$. This is stronger than: *for every $$t$$, with probability one*, there is no derivative at $$t$$. The difference is whether the exceptional set of outcomes is allowed to depend on $$t$$. A simpler pair of statements shows that the two can differ:

| Statement | True? | Reason |
|---|---|---|
| For every $$t$$, with probability one, $$B_t \ne 1$$. | **True** | For a fixed $$t$$, $$B_t \sim N(0,t)$$ is a continuous random variable, so $$P\{B_t = 1\} = 0$$. |
| With probability one, for every $$t$$, $$B_t \ne 1$$. | **False** | $$P\{B_1 > 1\} > 0$$, and a continuous path that starts at 0 and ends above 1 must cross the level 1 at some time in between (intermediate value theorem). |

In symbols, $$P\{B_t = 1\} = 0$$ for each $$t$$, and yet $$P\bigl[\bigcup_{t \in [0,1]} \{B_t = 1\}\bigr] > 0$$. This is the uncountable-union phenomenon of §2.4, Part 5: the time at which the path hits 1 is random, so no fixed $$t$$ captures it.

#### Hölder continuity: making "$$\approx \sqrt{\Delta t}$$" precise

A function $$f : [0,1] \to \mathbb{R}$$ is **Hölder continuous of order $$\alpha > 0$$** if there is a constant $$C < \infty$$ such that for all $$0 \le s, t \le 1$$,

$$\lvert f(s) - f(t) \rvert \le C\,\lvert s - t \rvert^{\alpha}.$$

For small time gaps, $$\lvert s-t \rvert^{\alpha}$$ is *larger* when $$\alpha$$ is smaller, so the condition is easier to satisfy for small $$\alpha$$. A differentiable function with bounded derivative is Hölder of order 1, since $$\lvert f(s) - f(t) \rvert \approx \lvert f'(t) \rvert\,\lvert s - t \rvert$$.

<div class="example-block" markdown="1">
<div class="ex-title">Theorem 2.6.2 — Hölder exponent of Brownian paths <span class="ex-pill pill-thm">Theorem</span></div>

With probability one, for all $$\alpha < \tfrac12$$, $$B_t$$ is Hölder continuous of order $$\alpha$$, but it is not Hölder continuous of order $$\tfrac12$$.
</div>

This is a restatement of (2.2) in §2.5. Brownian paths sit exactly at the borderline exponent $$\tfrac12$$: increments behave like $$(\Delta t)^{1/2}$$ up to a slowly growing (logarithmic) factor. All the Brownian-based models of asset prices in the book have this same Hölder exponent $$\tfrac12$$.

<div class="example-block" markdown="1">
<div class="ex-title">Advanced — why Theorem 2.6.1 holds (sketch for \(0 \le t \le 1\)) <span class="ex-pill pill-tip">Proof idea</span></div>

**Step 1 — what differentiability would imply.** If the path were differentiable at some time $$t$$ with derivative $$r$$, then near $$t$$ we would have $$\lvert B_t - B_s \rvert \le 2\lvert r \rvert\,\lvert t - s \rvert$$. On a grid of mesh $$1/n$$, the three consecutive increments just after $$t$$ would then all be at most $$M/n$$ in absolute value, for some integer $$M$$ and all large $$n$$.

**Step 2 — such a triple is very unlikely.** A single increment over a time $$1/n$$ has the distribution of $$n^{-1/2}B_1$$, so

$$P\bigl\{\lvert B_{1/n} \rvert \le M/n\bigr\} = P\bigl\{\lvert B_1 \rvert \le M/\sqrt{n}\bigr\} = \int_{\lvert y \rvert \le M/\sqrt{n}} \frac{1}{\sqrt{2\pi}}e^{-y^2/2}\,dy \le \frac{2M}{\sqrt{n}}\cdot\frac{1}{\sqrt{2\pi}} \le \frac{M}{\sqrt{n}}.$$

(The integrand is at most $$1/\sqrt{2\pi}$$ and the interval has length $$2M/\sqrt{n}$$.) The three increments are independent, so the probability that all three are that small is at most $$(M/\sqrt{n})^3 = M^3/n^{3/2}$$.

**Step 3 — union bound over the grid.** There are $$n$$ possible positions $$k$$ for the triple, so

$$P\{\text{some triple of consecutive increments is } \le M/n\} \le n\cdot\frac{M^3}{n^{3/2}} = \frac{M^3}{\sqrt{n}} \longrightarrow 0.$$

**Step 4 — conclude.** For each $$M$$, the event "for all large $$n$$ there is such a triple" has probability 0. The event "differentiable somewhere" is contained in the union of these events over $$M = 1, 2, 3, \ldots$$, a countable union of probability-zero events, hence of probability 0.

<div class="ex-lesson"><strong>Core idea:</strong> Why <em>three</em> increments? With one, the union bound gives \(n \cdot M/\sqrt{n} = M\sqrt{n}\), which does not tend to 0. With two it gives \(n \cdot M^2/n = M^2\), still not small. Three is the first number for which the probability \(n^{-3/2}\) beats the \(n\) grid positions.</div>
</div>

---

### Part 3 — Brownian Motion as a Continuous Martingale

The definitions of Chapter 1 carry over with $$n$$ replaced by a continuous time $$t$$.

- A **filtration** $$\{\mathcal{F}_t\}$$ is an increasing family of information: $$\mathcal{F}_s \subseteq \mathcal{F}_t$$ for $$s < t$$.
- $$M_t$$ is **adapted** if each $$M_t$$ is $$\mathcal{F}_t$$-measurable (known at time $$t$$).
- An adapted, integrable process $$M_t$$ is a **martingale** if for all $$s < t$$,

$$E[M_t \mid \mathcal{F}_s] = M_s.$$

If no filtration is mentioned, $$\mathcal{F}_t$$ is the information in $$\{M_s : s \le t\}$$.

**Standard Brownian motion is a martingale.** For $$s < t$$, split into "known" plus "independent future", exactly as in Example 1.1.1 of Chapter 1:

$$
\begin{aligned}
E[B_t \mid \mathcal{F}_s]
&= E[B_s \mid \mathcal{F}_s] + E[B_t - B_s \mid \mathcal{F}_s] && \text{(linearity)} \\
&= B_s + E[B_t - B_s] && \text{(known; independent)} \\
&= B_s + 0 = B_s. && \text{(mean zero)}
\end{aligned}
\tag{2.4}
$$

Line by line: first write $$B_t = B_s + (B_t - B_s)$$ and use linearity; then $$B_s$$ is known at time $$s$$ while the increment $$B_t - B_s$$ is independent of $$\mathcal{F}_s$$, so its conditional expectation is its ordinary expectation; finally the increment is $$N(0, t-s)$$ and has mean zero.

#### Brownian motion with respect to a larger filtration

Often more is known at time $$t$$ than the Brownian path itself (other assets, other noise sources). $$B_t$$ is called a **Brownian motion with respect to the filtration $$\{\mathcal{F}_t\}$$** if each $$B_t$$ is $$\mathcal{F}_t$$-measurable and the definition of §2.4 holds with condition 3 strengthened to:

- If $$s < t$$, the random variable $$B_t - B_s$$ is independent of $$\mathcal{F}_s$$.

In words: the extra information may be there, but none of it helps to predict future increments. Computation (2.4) uses only this independence, so $$B_t$$ is a martingale with respect to $$\{\mathcal{F}_t\}$$.

#### Martingales from a terminal value

If $$Y$$ is an integrable random variable that is $$\mathcal{F}_t$$-measurable, then

$$M_s = E[Y \mid \mathcal{F}_s], \qquad 0 \le s \le t,$$

is a martingale. Indeed for $$r < s$$ the tower property gives

$$E[M_s \mid \mathcal{F}_r] = E\bigl[E[Y \mid \mathcal{F}_s] \mid \mathcal{F}_r\bigr] = E[Y \mid \mathcal{F}_r] = M_r.$$

Conversely every martingale on $$[0,t]$$ has this form with $$Y = M_t$$. This is how prices are built in finance: today's price is the conditional expectation of a future payoff.

#### Continuous martingales versus martingales in continuous time

A martingale $$M_t$$ is a **continuous martingale** if, with probability one, $$t \mapsto M_t$$ is a continuous function. "Continuous" refers to the paths, not just to the time parameter. A martingale in continuous time that is *not* a continuous martingale: let $$N_t$$ be a Poisson process with rate $$\lambda$$ and $$M_t = N_t - \lambda t$$. Then for $$s < t$$,

$$
\begin{aligned}
E[M_t \mid \mathcal{F}_s]
&= E[M_s \mid \mathcal{F}_s] + E[N_t - N_s \mid \mathcal{F}_s] - \lambda(t - s) \\
&= M_s + E[N_t - N_s] - \lambda(t-s) \\
&= M_s + \lambda(t-s) - \lambda(t-s) = M_s.
\end{aligned}
$$

The first line uses $$M_t = M_s + (N_t - N_s) - \lambda(t-s)$$; the second uses independent increments; the third uses that a Poisson variable with parameter $$\lambda(t-s)$$ has mean $$\lambda(t-s)$$.

So $$M_t$$ is a martingale, but its paths jump by $$+1$$ at each event.

Brownian motion with zero drift is a continuous martingale with one parameter, $$\sigma$$. A central theme of the following chapters is that essentially *all* continuous martingales are Brownian motions in which $$\sigma$$ is allowed to vary with time and chance; $$\sigma$$ plays the role of the "bet" in the discrete stochastic integral of Chapter 1.

<div class="example-block" markdown="1">
<div class="ex-title">Two more Brownian martingales (based on Exercises 2.4 and 2.6) <span class="ex-pill pill-ex">Example</span></div>

**(a) $$B_t^2 - t$$ is a martingale.** For $$s < t$$ write $$B_t = B_s + (B_t - B_s)$$ and expand the square:

$$
\begin{aligned}
E[B_t^2 \mid \mathcal{F}_s]
&= E[B_s^2 \mid \mathcal{F}_s] + 2\,E[B_s(B_t - B_s) \mid \mathcal{F}_s] \\
&\qquad + E[(B_t - B_s)^2 \mid \mathcal{F}_s] \\
&= B_s^2 + 2B_s\,E[B_t - B_s] + E[(B_t - B_s)^2] \\
&= B_s^2 + 2B_s \cdot 0 + (t - s).
\end{aligned}
$$

(Second equality: $$B_s$$ is known and factors out, and the increment is independent of $$\mathcal{F}_s$$. Third: the increment has mean 0 and variance $$t-s$$.) Subtracting $$t$$ from both sides: $$E[B_t^2 - t \mid \mathcal{F}_s] = B_s^2 - s$$. This is the continuous version of the martingale $$S_n^2 - n$$.

**(b) $$M_t = e^{\sigma B_t - \sigma^2 t/2}$$ is a martingale.** The needed fact is the moment generating function of a normal variable: if $$X \sim N(0, v)$$ then $$E[e^{\sigma X}] = e^{\sigma^2 v/2}$$. Factor out what is known at time $$s$$:

$$
\begin{aligned}
E\bigl[e^{\sigma B_t} \mid \mathcal{F}_s\bigr]
&= E\bigl[e^{\sigma B_s}\,e^{\sigma(B_t - B_s)} \mid \mathcal{F}_s\bigr] && (e^{a+b} = e^a e^b) \\
&= e^{\sigma B_s}\,E\bigl[e^{\sigma(B_t - B_s)}\bigr] && \text{(known factor out; independence)} \\
&= e^{\sigma B_s}\,e^{\sigma^2(t-s)/2}. && (B_t - B_s \sim N(0, t-s))
\end{aligned}
$$

Multiply both sides by $$e^{-\sigma^2 t/2}$$: $$E[M_t \mid \mathcal{F}_s] = e^{\sigma B_s}\,e^{-\sigma^2 s/2} = M_s$$.

<div class="ex-lesson"><strong>Core idea:</strong> Every conditional expectation of a function of \(B_t\) is computed with the same move: write \(B_t = B_s + (B_t - B_s)\), treat \(B_s\) as a constant, and average over the independent increment, which is \(N(0, t-s)\). The exponential martingale in (b) is the basis of geometric Brownian motion and of the Girsanov theorem in Chapter 5.</div>
</div>

<div class="example-block" markdown="1">
<div class="ex-title">Advanced — technical assumptions on filtrations <span class="ex-pill pill-tip">Fine print</span></div>

The book records two standing assumptions that are convenient in continuous time. They can be ignored on a first reading.

- **Right continuity:** $$\mathcal{F}_t = \mathcal{F}_{t+}$$, where $$\mathcal{F}_{t+} = \bigcap_{s > t}\mathcal{F}_s$$ is the information available "an instant after $$t$$". There is no sudden gain of information immediately after any time.
- **Completeness:** each $$\mathcal{F}_t$$ contains all null sets (subsets of events of probability zero). This allows an event to be declared of probability zero by showing it is contained in one.

For the filtration generated by Brownian motion, $$\mathcal{F}_t$$ and $$\mathcal{F}_{t+}$$ differ only by null sets. This is the Blumenthal 0–1 law: an event that is decided by the behaviour of the path in an arbitrarily short time after 0 has probability 0 or 1.
</div>

---

### Part 4 — Brownian Motion as a Markov Process

A continuous-time process $$X_t$$ is **Markov** if, for every $$t$$, the conditional distribution of the future $$\{X_s : s \ge t\}$$ given the whole past $$\{X_r : r \le t\}$$ is the same as the conditional distribution given only the present value $$X_t$$. In short: given the present, the future is independent of the past.

**Brownian motion is Markov.** Fix a time $$t$$ and restart the clock there:

$$\hat{B}_s = B_{t+s} - B_t, \qquad s \ge 0.$$

Then $$\hat{B}_s$$ is a Brownian motion (with the same $$m, \sigma^2$$) that is **independent of $$\mathcal{F}_t$$**. To see this, check the definition: $$\hat{B}_0 = 0$$; an increment $$\hat{B}_{s_2} - \hat{B}_{s_1} = B_{t+s_2} - B_{t+s_1}$$ is an increment of $$B$$ over a time interval of length $$s_2 - s_1$$ lying after time $$t$$, so it has the right normal distribution and is independent of everything up to time $$t + s_1$$; the path is continuous. Consequently

$$B_{t+s} = B_t + \hat{B}_s,$$

"present position + an independent fresh Brownian motion". The future $$\{B_{t+s}\}$$ depends on the past only through the starting point $$B_t$$.

<div class="misconception-block">
  <div class="mc-header"><span class="mc-icon">⚠️</span><span class="mc-label"><b>Common Misconception</b></span></div>
  <div class="mc-wrong"><strong>Wrong:</strong> "Markov and martingale are two names for the same 'no memory' idea."</div>
  <div class="mc-correct"><strong>Correct:</strong> They are different properties. <em>Markov</em> is about the whole conditional distribution of the future: it depends only on the present state. <em>Martingale</em> is about one number, the conditional mean: it equals the present value. Brownian motion with drift \(m \neq 0\) is Markov but not a martingale. Conversely, a martingale whose volatility depends on its own past history is not Markov. Standard Brownian motion happens to be both.</div>
</div>

---

### Part 5 — Brownian Motion as a Gaussian Process

A process $$\{X_t\}$$ is a **Gaussian process** if every finite collection $$(X_{t_1}, \ldots, X_{t_n})$$ has a joint normal distribution. By §2.2 a joint normal distribution is determined by its means and covariances, so the finite-dimensional distributions of a Gaussian process are determined by the two functions

$$m_t = E[X_t], \qquad \Gamma_{st} = \mathrm{Cov}(X_s, X_t).$$

**Standard Brownian motion is a Gaussian process.** Take times $$t_1 < t_2 < \cdots < t_n$$ and set $$t_0 = 0$$. The normalised increments

$$Z_j = \frac{B_{t_j} - B_{t_{j-1}}}{\sqrt{t_j - t_{j-1}}}, \qquad j = 1, \ldots, n,$$

are independent $$N(0,1)$$ (each increment is $$N(0, t_j - t_{j-1})$$, and dividing by the standard deviation standardises it). Each $$B_{t_k}$$ is a linear combination of them, $$B_{t_k} = \sum_{j \le k}\sqrt{t_j - t_{j-1}}\;Z_j$$. That is the definition of joint normal.

**The covariance function.** Clearly $$E[B_t] = 0$$. For $$s < t$$:

$$
\begin{aligned}
E[B_s B_t]
&= E\bigl[B_s\,(B_s + B_t - B_s)\bigr] && \text{(add and subtract } B_s\text{)} \\
&= E[B_s^2] + E\bigl[B_s\,(B_t - B_s)\bigr] \\
&= s + E[B_s]\,E[B_t - B_s] && \text{(}\mathrm{Var}[B_s] = s\text{; independent increments factor)} \\
&= s + 0 \cdot 0 = s.
\end{aligned}
$$

The answer is the *smaller* of the two times. In general:

<div class="result-box" markdown="1">
**Covariance of standard Brownian motion:** $$\mathrm{Cov}(B_s, B_t) = \min\{s, t\}.$$ The two values share the path up to the earlier time and are driven by independent noise after it.
</div>

**A limitation.** The Gaussian description fixes only the finite-dimensional distributions. Whether the paths are continuous cannot be read off from them; that is an additional part of the definition of Brownian motion (compare the misconception at the end of §2.5).

<div class="example-block" markdown="1">
<div class="ex-title">Supplementary example — the pair \((B_1, B_3)\) <span class="ex-pill pill-num">Numerical</span></div>

**Covariance matrix.** $$\mathrm{Var}[B_1] = 1$$, $$\mathrm{Var}[B_3] = 3$$, $$\mathrm{Cov}(B_1, B_3) = \min\{1, 3\} = 1$$:

$$\Gamma = \begin{bmatrix} 1 & 1 \\ 1 & 3 \end{bmatrix}, \qquad \text{correlation} = \frac{1}{\sqrt{1\cdot 3}} \approx 0.577.$$

**Variance of a combination.** $$\mathrm{Var}[B_1 + B_3] = 1 + 3 + 2\cdot 1 = 6$$. *Check:* $$B_1 + B_3 = 2B_1 + (B_3 - B_1)$$, a sum of independent terms with variance $$4\cdot 1 + 2 = 6$$. ✓

**Predicting forwards.** $$E[B_3 \mid B_1] = B_1$$ (martingale property).

**Predicting backwards.** What is $$E[B_1 \mid B_3]$$? Look for a multiple $$c\,B_3$$ such that the remainder $$B_1 - c\,B_3$$ is uncorrelated with $$B_3$$:

$$E[(B_1 - cB_3)\,B_3] = \mathrm{Cov}(B_1,B_3) - c\,\mathrm{Var}[B_3] = 1 - 3c = 0 \quad\Longrightarrow\quad c = \tfrac13.$$

The pair $$(B_1 - \tfrac13 B_3,\ B_3)$$ is joint normal and uncorrelated, hence independent (§2.2, Property 6). Therefore

$$E[B_1 \mid B_3] = E\bigl[\tfrac13 B_3 + (B_1 - \tfrac13 B_3) \mid B_3\bigr] = \tfrac13 B_3 + E\bigl[B_1 - \tfrac13 B_3\bigr] = \tfrac13 B_3.$$

**Result:** knowing where the path is at time 3, the best guess for where it was at time 1 is one third of the way along the straight line from the origin.

<div class="ex-lesson"><strong>Core idea:</strong> For Gaussian processes, conditional expectations are linear and are found by a decorrelation trick: subtract the multiple that makes the remainder uncorrelated (hence independent). The backward formula \(E[B_s \mid B_t] = (s/t)B_t\) is linear interpolation, the same principle as the midpoint rule in the construction of §2.5.</div>
</div>

---

### Part 6 — Brownian Motion as a Self-Similar Process

<div class="example-block" markdown="1">
<div class="ex-title">Theorem 2.6.3 — Brownian scaling <span class="ex-pill pill-thm">Theorem</span></div>

Suppose $$B_t$$ is a standard Brownian motion and $$a > 0$$. Let

$$Y_t = \frac{B_{at}}{\sqrt{a}}.$$

Then $$Y_t$$ is a standard Brownian motion.

**Proof (Exercise 2.12): check the four conditions.**

1. $$Y_0 = B_0/\sqrt{a} = 0$$.
2. For $$s < t$$: $$Y_t - Y_s = (B_{at} - B_{as})/\sqrt{a}$$. The numerator is $$N(0, at - as)$$; dividing by $$\sqrt{a}$$ divides the variance by $$a$$, giving $$N(0, t - s)$$.
3. $$Y_t - Y_s$$ is a function of the increment of $$B$$ over $$[as, at]$$, which is independent of $$\{B_r : r \le as\}$$, that is, of $$\{Y_u : u \le s\}$$.
4. $$t \mapsto B_{at}/\sqrt{a}$$ is continuous because $$t \mapsto B_t$$ is. ∎
</div>

**Reading the theorem.** If time is stretched by a factor $$a$$, space must be stretched by $$\sqrt{a}$$ to see the same statistics. The one-line check of the scaling is

$$\mathrm{Var}[Y_t] = \mathrm{Var}\bigl[B_{at}/\sqrt{a}\bigr] = a^{-1}\,\mathrm{Var}[B_{at}] = a^{-1}(at) = t.$$

A convenient shorthand, used constantly in computations: **$$B_t$$ has the same distribution as $$\sqrt{t}\,B_1$$.** Self-similarity is why a Brownian path looks equally rough at every magnification, and why it has no well-defined slope: zooming in never makes it look straight.

<div class="example-block" markdown="1">
<div class="ex-title">Supplementary example — time inversion (based on Exercise 2.7) <span class="ex-pill pill-ex">Example</span></div>

**Claim:** $$Y(t) = t\,B(1/t)$$ (with $$Y(0) = 0$$) has the covariance function of a standard Brownian motion.

**Step 1 — Gaussian.** Any finite collection $$Y(t_1), \ldots, Y(t_n)$$ consists of constant multiples of the joint normal variables $$B(1/t_1), \ldots, B(1/t_n)$$, so it is joint normal with mean zero.

**Step 2 — covariance.** For $$s < t$$ we have $$1/t < 1/s$$, so $$\min\{1/s, 1/t\} = 1/t$$ and

$$\mathrm{Cov}\bigl(Y(s), Y(t)\bigr) = s\,t\;\mathrm{Cov}\bigl(B(1/s), B(1/t)\bigr) = s\,t\cdot\frac{1}{t} = s = \min\{s,t\}.$$

**Result:** $$Y$$ is a mean-zero Gaussian process with covariance $$\min\{s,t\}$$, so it has the same finite-dimensional distributions as standard Brownian motion. (Its paths are continuous for $$t > 0$$; continuity at $$t = 0$$ also holds but needs a separate argument.)

<div class="ex-lesson"><strong>Core idea:</strong> To recognise a Brownian motion in disguise, show that the process is Gaussian with mean zero and compute its covariance. If the covariance is \(\min\{s,t\}\), the finite-dimensional distributions are those of Brownian motion.</div>
</div>

---

### Part 7 — Four Views Side by Side

| View | Defining statement | What it generalises to |
|---|---|---|
| **Continuous martingale** | $$E[B_t \mid \mathcal{F}_s] = B_s$$, continuous paths | Stochastic integrals (Chapter 3), local martingales (Chapter 4) |
| **Markov process** | $$B_{t+s} - B_t$$ is independent of $$\mathcal{F}_t$$ | Diffusions and their PDEs (§2.10, Chapters 3–4) |
| **Gaussian process** | Finite-dimensional distributions joint normal, $$\mathrm{Cov} = \min\{s,t\}$$ | Fractional Brownian motion (Chapter 7) |
| **Self-similar process** | $$B_{at}/\sqrt{a}$$ is again a Brownian motion | Stable processes (Chapter 6) |

---

### Term Glossary

<div class="glossary-entry">
<div class="gterm">Square-root rule \(\lvert \Delta B \rvert \approx \sqrt{\Delta t}\) <span class="gcat cat-prop">Property</span></div>
An increment of Brownian motion over a time \(\Delta t\) is \(\sqrt{\Delta t}\) times a standard normal. The source of both the continuity and the non-differentiability of the paths, and of the rule \((dB_t)^2 = dt\) in stochastic calculus.
</div>

<div class="glossary-entry">
<div class="gterm">Nowhere differentiable <span class="gcat cat-prop">Property</span></div>
With probability one, there is no time \(t\) at which the Brownian path has a derivative. The exceptional set of outcomes does not depend on \(t\).
</div>

<div class="glossary-entry">
<div class="gterm">Hölder continuity of order \(\alpha\) <span class="gcat cat-defn">Definition</span></div>
\(\lvert f(s) - f(t) \rvert \le C\lvert s - t \rvert^{\alpha}\). A quantitative measure of roughness: \(\alpha = 1\) for smooth functions; Brownian paths satisfy it for every \(\alpha < \tfrac12\) and fail for \(\alpha = \tfrac12\).
</div>

<div class="glossary-entry">
<div class="gterm">Continuous-time martingale <span class="gcat cat-defn">Definition</span></div>
An adapted, integrable process with \(E[M_t \mid \mathcal{F}_s] = M_s\) for all \(s < t\). A <em>continuous martingale</em> additionally has continuous paths; \(N_t - \lambda t\) is a martingale that is not continuous.
</div>

<div class="glossary-entry">
<div class="gterm">Brownian motion with respect to \(\{\mathcal{F}_t\}\) <span class="gcat cat-defn">Definition</span></div>
A Brownian motion that is adapted to the filtration and whose future increments \(B_t - B_s\) are independent of all of \(\mathcal{F}_s\), which may contain more than the past of \(B\).
</div>

<div class="glossary-entry">
<div class="gterm">Markov property <span class="gcat cat-prop">Property</span></div>
Given the present value, the future of the process is independent of its past. For Brownian motion: \(\hat{B}_s = B_{t+s} - B_t\) is a Brownian motion independent of \(\mathcal{F}_t\).
</div>

<div class="glossary-entry">
<div class="gterm">Gaussian process <span class="gcat cat-defn">Definition</span></div>
A process all of whose finite-dimensional distributions are joint normal. Determined (up to path properties) by its mean function and covariance function. For standard Brownian motion: mean 0, covariance \(\min\{s,t\}\).
</div>

<div class="glossary-entry">
<div class="gterm">Self-similarity (Brownian scaling) <span class="gcat cat-prop">Property</span></div>
\(B_{at}/\sqrt{a}\) is a standard Brownian motion for every \(a > 0\). Equivalently, \(B_t\) has the distribution of \(\sqrt{t}\,B_1\).
</div>

  </div>
</div>


## Section 2.7 — Computations for Brownian Motion
{: #section-2-7-computations-for-brownian-motion}

<div class="chapter-block">
  <button class="chapter-toggle" onclick="toggleChapter('s27')">
    <div class="chapter-toggle-left">
      <span class="chapter-badge">§ 2.7</span>
      <div>
        <div class="chapter-title">Section 2.7 — Computations for Brownian Motion</div>
        <div class="chapter-subtitle">Scaling to the standard normal, conditioning with the Markov property, stopping times, the strong Markov property, and the reflection principle</div>
      </div>
    </div>
    <span class="chapter-arrow" id="s27-arrow">▼</span>
  </button>
  <div class="chapter-body" id="s27-body" markdown="1">

### Notation at a Glance

| Symbol | Meaning |
|---|---|
| $$B_t$$ | Standard Brownian motion with $$B_0 = 0$$, with respect to a filtration $$\{\mathcal{F}_t\}$$ |
| $$\Phi$$ | Standard normal distribution function; $$\Phi'(x) = \tfrac{1}{\sqrt{2\pi}}e^{-x^2/2}$$ |
| $$P\{A \mid B_1 = x\}$$ | Conditional probability of $$A$$ given that the path is at $$x$$ at time 1 |
| $$dP\{B_1 = x\}$$ | Shorthand for the density of $$B_1$$ times $$dx$$: $$\tfrac{1}{\sqrt{2\pi}}e^{-x^2/2}\,dx$$ |
| $$T$$ | A stopping time: a random time with $$\{T \le t\} \in \mathcal{F}_t$$ for every $$t$$ |
| $$S \wedge T,\ S \vee T$$ | $$\min\{S,T\}$$ and $$\max\{S,T\}$$ |
| $$T_a = \min\{s : B_s = a\}$$ | Passage time: the first time the path reaches the level $$a$$ |
| $$\max_{0 \le s \le t} B_s$$ | Running maximum of the path up to time $$t$$ |
| $$q(r,t)$$ | Probability that the path has a zero in the time interval $$[r,t]$$ |

---

### Part 1 — The Core Intuition

<div class="note-abstract" markdown="1">
Three tools, in increasing order of power, compute probabilities for Brownian motion. For a question about one time, scale to a standard normal. For a question about a few fixed times, condition on the value at the earlier time and use the Markov property. For a question about the *whole path* (did it ever reach a level?) use the strong Markov property at a random time. Its most famous consequence is the reflection principle: the probability that the maximum up to time $$t$$ exceeds $$a$$ is exactly twice the probability that the endpoint does.
</div>

<b>CORE IDEAS</b>

<strong>One time: scale.</strong> $$B_t$$ has the distribution of $$\sqrt{t}\,B_1$$, so every one-time probability is a value of $$\Phi$$.

<strong>Several times: condition on the earlier one.</strong> Given $$B_1 = x$$, the later evolution is a fresh Brownian motion started at $$x$$.

<strong>Random times: the strong Markov property.</strong> A Brownian motion restarted at a stopping time is again a Brownian motion, independent of what came before.

<strong>Path events: reflect.</strong> After the first visit to level $$a$$, the path is equally likely to end above or below $$a$$. This symmetry converts a statement about the maximum into a statement about the endpoint.

---

### Part 2 — Computations at One Time

**Expected absolute value.** Since $$B_t$$ has the distribution of $$t^{1/2}B_1$$:

$$
\begin{aligned}
E[\lvert B_t \rvert]
&= E\bigl[t^{1/2}\lvert B_1 \rvert\bigr] = \frac{t^{1/2}}{\sqrt{2\pi}}\int_{-\infty}^{\infty}\lvert x \rvert\,e^{-x^2/2}\,dx && \text{(scaling; density of } N(0,1)\text{)} \\
&= \frac{2\,t^{1/2}}{\sqrt{2\pi}}\int_{0}^{\infty} x\,e^{-x^2/2}\,dx && \text{(the integrand is even: twice the half-line)} \\
&= \sqrt{\frac{2t}{\pi}}\;\Bigl[-e^{-x^2/2}\Bigr]_0^{\infty} && \bigl(\tfrac{2}{\sqrt{2\pi}} = \sqrt{\tfrac{2}{\pi}};\ \tfrac{d}{dx}e^{-x^2/2} = -x\,e^{-x^2/2}\bigr) \\
&= \sqrt{\frac{2t}{\pi}}.
\end{aligned}
$$

The typical distance from the origin grows like $$\sqrt{t}$$, with the explicit constant $$\sqrt{2/\pi} \approx 0.80$$.

**Tail probability.**

$$P\{B_t \ge r\} = P\{\sqrt{t}\,B_1 \ge r\} = P\{B_1 \ge r/\sqrt{t}\} = 1 - \Phi\bigl(r/\sqrt{t}\bigr) = \int_{r/\sqrt{t}}^{\infty}\frac{1}{\sqrt{2\pi}}e^{-x^2/2}\,dx.$$

---

### Part 3 — Two Times: Using the Markov Property

<div class="example-block" markdown="1">
<div class="ex-title">Worked computation — \(P\{B_1 > 0,\ B_2 > 0\} = 3/8\) <span class="ex-pill pill-ex">Example</span></div>

The events $$\{B_1 > 0\}$$ and $$\{B_2 > 0\}$$ are not independent: if the path is positive at time 1 it is more likely to be positive at time 2. So the answer is not $$\tfrac12\cdot\tfrac12$$.

**Step 1 — condition on the position at time 1.** Sum over all possible values $$x > 0$$ of $$B_1$$ (law of total probability):

$$P\{B_1 > 0, B_2 > 0\} = \int_0^{\infty} P\{B_2 > 0 \mid B_1 = x\}\;\frac{1}{\sqrt{2\pi}}e^{-x^2/2}\,dx.$$

**Step 2 — use independent increments.** Given $$B_1 = x$$, write $$B_2 = x + (B_2 - B_1)$$. The increment $$Y = B_2 - B_1$$ is $$N(0,1)$$ and independent of $$B_1$$, so

$$P\{B_2 > 0 \mid B_1 = x\} = P\{x + Y > 0\} = P\{Y > -x\} = \int_{-x}^{\infty}\frac{1}{\sqrt{2\pi}}e^{-y^2/2}\,dy.$$

**Step 3 — combine into a double integral.**

$$P\{B_1 > 0, B_2 > 0\} = \int_0^{\infty}\int_{-x}^{\infty}\frac{1}{2\pi}\,e^{-(x^2+y^2)/2}\,dy\,dx.$$

This is the probability that the point $$(X, Y) = (B_1,\ B_2 - B_1)$$, a pair of independent standard normals, lies in the region $$\{x > 0,\ y > -x\}$$.

**Step 4 — polar coordinates.** Set $$x = r\cos\theta$$, $$y = r\sin\theta$$, $$dx\,dy = r\,dr\,d\theta$$, and $$x^2 + y^2 = r^2$$. The region is a wedge: $$x > 0$$ means $$-\tfrac{\pi}{2} < \theta < \tfrac{\pi}{2}$$, and $$y > -x$$ means the point is above the line through the origin at angle $$-\tfrac{\pi}{4}$$. Together: $$-\tfrac{\pi}{4} < \theta < \tfrac{\pi}{2}$$, a wedge of opening angle $$\tfrac{\pi}{2} + \tfrac{\pi}{4} = \tfrac{3\pi}{4}$$.

$$\int_0^{\infty}\!\!\int_{-\pi/4}^{\pi/2}\frac{e^{-r^2/2}}{2\pi}\,d\theta\;r\,dr = \frac{3\pi/4}{2\pi}\int_0^{\infty} r\,e^{-r^2/2}\,dr = \frac{3}{8}\cdot 1 = \frac38.$$

**Result:** $$P\{B_1 > 0, B_2 > 0\} = \tfrac38$$, and therefore

$$P\{B_2 > 0 \mid B_1 > 0\} = \frac{P\{B_1 > 0, B_2 > 0\}}{P\{B_1 > 0\}} = \frac{3/8}{1/2} = \frac34.$$

<div class="ex-lesson"><strong>Core idea:</strong> Replace the correlated pair \((B_1, B_2)\) by the independent pair \((B_1, B_2 - B_1)\). The joint density of two independent standard normals is rotationally symmetric, so the probability of a wedge is simply its angle divided by \(2\pi\): here \((3\pi/4)/(2\pi) = 3/8\). No integral actually has to be computed.</div>
</div>

---

### Part 4 — Stopping Times and the Strong Markov Property

<div class="example-block" markdown="1">
<div class="ex-title">Definition — Stopping time (continuous time) <span class="ex-pill pill-defn">Definition</span></div>

A random variable $$T$$ taking values in $$[0, \infty]$$ is a **stopping time** with respect to the filtration $$\{\mathcal{F}_t\}$$ if for each $$t$$ the event $$\{T \le t\}$$ is $$\mathcal{F}_t$$-measurable.

**What this means:** whether the alarm has already rung by time $$t$$ can be decided from the information available at time $$t$$. The decision to stop cannot use the future of the path. This is the same idea as in §1.3 of Chapter 1, with $$\{T = n\}$$ replaced by $$\{T \le t\}$$ because in continuous time a single instant usually has probability zero.

**Examples.**

- The first time the path reaches a level, $$T = \min\{t : B_t = x\}$$, is a stopping time.
- Constants are stopping times.
- If $$S$$ and $$T$$ are stopping times, so are $$S \wedge T = \min\{S,T\}$$ and $$S \vee T = \max\{S,T\}$$.

A non-example: the *last* time before 1 at which the path is at zero. To know that a zero is the last one requires looking into the future.
</div>

The Markov property of §2.6 restarts the process at a fixed time $$t$$. The strong Markov property allows the restart to happen at a *random* time, provided it is a stopping time.

<div class="example-block" markdown="1">
<div class="ex-title">Theorem 2.7.1 — Strong Markov Property <span class="ex-pill pill-thm">Theorem</span></div>

If $$T$$ is a stopping time with $$P\{T < \infty\} = 1$$ and

$$Y_t = B_{T+t} - B_T,$$

then $$Y_t$$ is a standard Brownian motion. Moreover, $$Y$$ is independent of $$\{B_t : 0 \le t \le T\}$$.
</div>

**Reading the theorem.** Run the path until the random time $$T$$, then reset the clock and the origin. What follows is a brand-new Brownian motion that knows nothing about how the path got there. This fails for random times that are not stopping times: after the *last* zero before time 1 the path is certainly not a free Brownian motion, since it is forbidden to return to zero.

*Idea of the proof (advanced).* If $$T$$ takes only the values $$k2^{-n}$$, split according to which value occurs and apply the ordinary Markov property on each piece. A general $$T$$ is approximated **from above** by such discrete stopping times $$T_n$$ (rounding up, so that the rounded time is still a stopping time), and the continuity of the paths gives $$Y_t = \lim_n [B_{T_n + t} - B_{T_n}]$$.

---

### Part 5 — The Reflection Principle

<div class="example-block" markdown="1">
<div class="ex-title">Proposition 2.7.2 — Reflection Principle <span class="ex-pill pill-thm">Proposition</span></div>

If $$B_t$$ is a standard Brownian motion with $$B_0 = 0$$, then for every $$a > 0$$,

$$P\Bigl\{\max_{0 \le s \le t} B_s \ge a\Bigr\} = 2\,P\{B_t > a\} = 2\bigl[1 - \Phi(a/\sqrt{t})\bigr].$$
</div>

<figure>
  <img src="/assets/img/lawler-stochastic-calculus/chapter-2-reflection-principle.png" alt="A Brownian path that first reaches the level a at time T_a. After that time the original path is shown in blue ending below a, and its mirror image about the level a is shown in red ending above a." style="display: block; width: 100%; max-width: 640px; height: auto; margin: 0 auto;">
  <figcaption>The reflection principle. After the first passage time \(T_a\), the path (blue) and its mirror image about the level \(a\) (red) are equally likely. So among the paths that reach \(a\) before time \(t\), exactly half finish above \(a\). Original figure (simulation).</figcaption>
</figure>

**Derivation.**

**Step 1 — express the event with a stopping time.** Let

$$T_a = \min\{s : B_s \ge a\} = \min\{s : B_s = a\}.$$

The two descriptions agree because the path is continuous and starts below $$a$$: it cannot get above $$a$$ without first being equal to $$a$$. The maximum up to time $$t$$ is at least $$a$$ exactly when the level has been reached by time $$t$$:

$$P\Bigl\{\max_{0 \le s \le t} B_s \ge a\Bigr\} = P\{T_a \le t\} = P\{T_a < t\}.$$

The last equality holds because $$\{T_a = t\}$$ is contained in $$\{B_t = a\}$$, which has probability zero.

**Step 2 — a path that ends above $$a$$ must have crossed $$a$$.** If $$B_t > a$$ then, by continuity, $$T_a < t$$. So the event $$\{B_t > a\}$$ is the same as $$\{T_a < t,\ B_t > a\}$$. Also $$B_{T_a} = a$$, so "$$B_t > a$$" can be written "$$B_t - B_{T_a} > 0$$":

$$P\{B_t > a\} = P\{T_a < t,\ B_t > a\} = P\{T_a < t\}\;P\{B_t - B_{T_a} > 0 \mid T_a < t\}.$$

The second equality is the definition of conditional probability, $$P(A \cap B) = P(A)\,P(B \mid A)$$.

**Step 3 — the strong Markov property.** After time $$T_a$$ the path restarts as a fresh Brownian motion independent of the past. Its displacement over the remaining time $$t - T_a$$ is symmetric about zero, so it is positive with probability one half:

$$P\{B_t - B_{T_a} > 0 \mid T_a < t\} = \tfrac12.$$

**Step 4 — solve.** Steps 2 and 3 give $$P\{B_t > a\} = \tfrac12\,P\{T_a < t\}$$, hence

$$P\Bigl\{\max_{0 \le s \le t} B_s \ge a\Bigr\} = P\{T_a < t\} = 2\,P\{B_t > a\}.$$

Finally $$P\{B_t > a\} = P\{B_1 > a/\sqrt{t}\} = 1 - \Phi(a/\sqrt{t})$$ by scaling. ∎

<div class="result-box" markdown="1">
**Equivalent statement:** the running maximum $$\max_{0 \le s \le t} B_s$$ has the same distribution as $$\lvert B_t \rvert$$, since $$2P\{B_t > a\} = P\{\lvert B_t \rvert > a\}$$.
</div>

<div class="example-block" markdown="1">
<div class="ex-title">Supplementary example — using the reflection principle <span class="ex-pill pill-num">Numerical</span></div>

**(a)** Find the probability that a standard Brownian motion reaches the level 2 by time 4.

$$P\Bigl\{\max_{0 \le s \le 4} B_s \ge 2\Bigr\} = 2\bigl[1 - \Phi(2/\sqrt4)\bigr] = 2\,[1 - \Phi(1)] \approx 2(0.1587) = 0.317.$$

**(b)** Find the probability that the path stays below the level 3 during the whole time interval $$[0, 9]$$.

"Stays below 3" is the complement of "the maximum reaches 3":

$$1 - 2\bigl[1 - \Phi(3/\sqrt9)\bigr] = 1 - 2\,[1 - \Phi(1)] \approx 1 - 0.317 = 0.683.$$

<div class="ex-lesson"><strong>Core idea:</strong> The two answers involve the same number because only the ratio \(a/\sqrt{t}\) matters (Brownian scaling): level 2 at time 4 and level 3 at time 9 are both "one standard deviation". Note that the chance of <em>touching</em> a level is twice the chance of <em>ending</em> beyond it.</div>
</div>

---

### Part 6 — Two Applications from the Book

<div class="example-block" markdown="1">
<div class="ex-title">Example 2.7.1 — Density of the passage time \(T_a\) <span class="ex-pill pill-ex">Example</span></div>

Let $$a > 0$$ and $$T_a = \inf\{t : B_t = a\}$$.

**Step 1 — distribution function.** By the reflection principle,

$$F(t) = P\{T_a \le t\} = P\Bigl\{\max_{0 \le s \le t} B_s \ge a\Bigr\} = 2\bigl[1 - \Phi\bigl(a\,t^{-1/2}\bigr)\bigr].$$

**Step 2 — differentiate with the chain rule.** The inner function is $$u(t) = a\,t^{-1/2}$$ with $$u'(t) = -\tfrac{a}{2}\,t^{-3/2}$$, and $$\Phi'(u) = \tfrac{1}{\sqrt{2\pi}}e^{-u^2/2}$$:

$$f(t) = F'(t) = -2\,\Phi'\bigl(a\,t^{-1/2}\bigr)\cdot\Bigl(-\frac{a}{2\,t^{3/2}}\Bigr) = \frac{a}{t^{3/2}}\cdot\frac{1}{\sqrt{2\pi}}\,e^{-a^2/(2t)}.$$

**Result:**

$$f(t) = \frac{a}{t^{3/2}\sqrt{2\pi}}\;e^{-\frac{a^2}{2t}}, \qquad 0 < t < \infty.$$

**Two things to notice.**

- $$F(t) \to 2[1 - \Phi(0)] = 2\cdot\tfrac12 = 1$$ as $$t \to \infty$$: the path reaches every level with probability one.
- For large $$t$$ the density decays only like $$t^{-3/2}$$, so $$E[T_a] = \int_0^\infty t\,f(t)\,dt$$ behaves like $$\int^\infty t^{-1/2}\,dt = \infty$$. The level is reached for sure, but the expected waiting time is infinite. This is the continuous counterpart of Example 1.3.3 in Chapter 1 (the random walk reaches 1 with probability one, with $$E[T] = \infty$$).

<div class="ex-lesson"><strong>Core idea:</strong> A statement about a random <em>time</em> ("\(T_a \le t\)") is translated into a statement about the <em>path</em> ("the maximum up to \(t\) is at least \(a\)"), which the reflection principle evaluates. Differentiating the distribution function then gives the density.</div>
</div>

<div class="example-block" markdown="1">
<div class="ex-title">Example 2.7.2 — Probability of a zero in a time interval <span class="ex-pill pill-ex">Example</span></div>

Compute $$q(r,t) = P\{B_s = 0 \text{ for some } r \le s \le t\}$$.

**Step 1 — reduce by scaling.** Brownian scaling (Theorem 2.6.3) with time unit $$r$$ maps the interval $$[r, t]$$ to $$[1, t/r]$$ and does not change whether the path has a zero, so $$q(r,t) = q(1, t/r)$$. It suffices to compute $$q(t) := q(1, 1+t)$$, the probability of a zero in $$[1, 1+t]$$. Call this event $$A$$.

**Step 2 — condition on the position at time 1.**

$$q(t) = \int_{-\infty}^{\infty} P[A \mid B_1 = r]\;\frac{1}{\sqrt{2\pi}}e^{-r^2/2}\,dr.$$

**Step 3 — evaluate the conditional probability.** Suppose $$B_1 = r > 0$$. After time 1 the path is a fresh Brownian motion started at height $$r$$; it has a zero in the next $$t$$ time units exactly when it comes down by $$r$$. By symmetry, coming down by $$r$$ is as likely as going up by $$r$$, and the reflection principle gives

$$P[A \mid B_1 = r] = P\Bigl\{\max_{0 \le s \le t} B_s \ge r\Bigr\} = 2\,P\{B_t \ge r\} = 2\bigl[1 - \Phi(r/\sqrt{t})\bigr].$$

For $$r < 0$$ the same holds with $$\lvert r \rvert$$.

**Step 4 — recognise the integral as an angle.** Note that $$2P\{B_t \ge \lvert r \rvert\} = P\{\lvert B_t \rvert \ge \lvert r \rvert\}$$, and $$B_t$$ has the distribution of $$\sqrt{t}\,Z_2$$ for a standard normal $$Z_2$$. Writing $$Z_1 = B_1$$, the integral in Step 2 is therefore the probability

$$q(t) = P\bigl\{\sqrt{t}\,\lvert Z_2 \rvert \ge \lvert Z_1 \rvert\bigr\}, \qquad Z_1, Z_2 \text{ independent } N(0,1).$$

The pair $$(Z_2, Z_1)$$ has a rotationally symmetric density, so its angle $$\theta$$ (with $$Z_2 = R\cos\theta$$, $$Z_1 = R\sin\theta$$) is uniform. The condition reads $$\lvert \tan\theta \rvert \le \sqrt{t}$$. In the first quadrant this is $$0 \le \theta \le \arctan\sqrt{t}$$, a fraction $$\arctan(\sqrt{t})/(\pi/2)$$ of the quadrant, and the other quadrants are identical by symmetry:

$$q(t) = \frac{2}{\pi}\arctan\sqrt{t} = 1 - \frac{2}{\pi}\arctan\frac{1}{\sqrt{t}}.$$

(The second form, which is the one printed in the book, uses $$\arctan x + \arctan(1/x) = \pi/2$$ for $$x > 0$$.)

**Result:**

$$q(1, 1+t) = 1 - \frac{2}{\pi}\arctan\frac{1}{\sqrt{t}}, \qquad\text{and in general}\qquad q(r,t) = 1 - \frac{2}{\pi}\arctan\sqrt{\frac{r}{t-r}}.$$

**Sanity checks.** As $$t \to \infty$$, $$q(1, 1+t) \to 1$$: the path returns to zero eventually. As $$t \to 0$$, $$\arctan(1/\sqrt{t}) \to \pi/2$$ and $$q \to 0$$: at time 1 the path is away from zero and needs time to come back. For the interval $$[1, 2]$$: $$q = 1 - \tfrac{2}{\pi}\cdot\tfrac{\pi}{4} = \tfrac12$$.

<div class="ex-lesson"><strong>Core idea:</strong> Scaling removes one parameter, the Markov property splits the problem at the start of the interval, and the reflection principle handles "does the path reach a level". The same wedge-angle trick as in Part 3 evaluates the final Gaussian integral.</div>
</div>

<div class="misconception-block">
  <div class="mc-header"><span class="mc-icon">⚠️</span><span class="mc-label"><b>Common Misconception</b></span></div>
  <div class="mc-wrong"><strong>Wrong:</strong> "The probability that the path reaches level \(a\) by time \(t\) is the same as the probability that \(B_t \ge a\)."</div>
  <div class="mc-correct"><strong>Correct:</strong> Reaching \(a\) at <em>some</em> time before \(t\) is twice as likely as being above \(a\) <em>at</em> time \(t\). Half of the paths that touch \(a\) fall back below it by time \(t\). Confusing the two underestimates barrier-crossing probabilities by a factor of two.</div>
</div>

---

### Term Glossary

<div class="glossary-entry">
<div class="gterm">Stopping time (continuous time) <span class="gcat cat-defn">Definition</span></div>
A random time \(T\) such that \(\{T \le t\} \in \mathcal{F}_t\) for all \(t\): whether \(T\) has occurred by time \(t\) is known at time \(t\). First hitting times of levels are stopping times; last exit times are not.
</div>

<div class="glossary-entry">
<div class="gterm">Strong Markov property <span class="gcat cat-thm">Theorem</span></div>
For a stopping time \(T\) that is finite with probability one, \(Y_t = B_{T+t} - B_T\) is a standard Brownian motion independent of the path up to time \(T\). The Markov property extended from fixed times to stopping times.
</div>

<div class="glossary-entry">
<div class="gterm">Reflection principle <span class="gcat cat-thm">Theorem</span></div>
\(P\{\max_{0 \le s \le t} B_s \ge a\} = 2P\{B_t > a\}\) for \(a > 0\). Equivalently the running maximum has the distribution of \(\lvert B_t \rvert\).
</div>

<div class="glossary-entry">
<div class="gterm">Passage time \(T_a\) <span class="gcat cat-defn">Definition</span></div>
The first time the path reaches the level \(a\). Finite with probability one, with density \(a\,t^{-3/2}(2\pi)^{-1/2}e^{-a^2/(2t)}\) and infinite expectation.
</div>

<div class="glossary-entry">
<div class="gterm">Running maximum <span class="gcat cat-notn">Notation</span></div>
\(\max_{0 \le s \le t} B_s\): the highest value attained by the path up to time \(t\). The event that it is at least \(a\) equals the event \(\{T_a \le t\}\).
</div>

  </div>
</div>


## Sections 2.8–2.9 — Quadratic Variation and Multidimensional Brownian Motion
{: #sections-2-8-2-9-quadratic-variation-and-multidimensional-brownian-motion}

<div class="chapter-block">
  <button class="chapter-toggle" onclick="toggleChapter('s289')">
    <div class="chapter-toggle-left">
      <span class="chapter-badge">§ 2.8–2.9</span>
      <div>
        <div class="chapter-title">Sections 2.8–2.9 — Quadratic Variation and Multidimensional Brownian Motion</div>
        <div class="chapter-subtitle">Why the sum of squared increments of a Brownian path is not random, \(\langle B \rangle_t = t\), and the extension to several correlated Brownian motions and their covariation</div>
      </div>
    </div>
    <span class="chapter-arrow" id="s289-arrow">▼</span>
  </button>
  <div class="chapter-body" id="s289-body" markdown="1">

### Notation at a Glance

| Symbol | Meaning |
|---|---|
| $$Q_n = \sum_{j=1}^{n}\bigl[B(\tfrac{j}{n}) - B(\tfrac{j-1}{n})\bigr]^2$$ | Sum of squared increments of the path over $$[0,1]$$ on a grid of mesh $$1/n$$ |
| $$Q_n(t)$$ | The same sum restricted to grid points $$j/n \le t$$ |
| $$\langle X \rangle_t$$ | Quadratic variation of the process $$X$$ up to time $$t$$ |
| $$\langle X, Y \rangle_t$$ | Covariation of the processes $$X$$ and $$Y$$ up to time $$t$$ |
| $$\Pi = \{0 = t_0 < t_1 < \cdots < t_n = t\}$$ | A partition of $$[0,t]$$ |
| $$\lVert \Pi \rVert = \max_j (t_j - t_{j-1})$$ | Mesh of the partition: length of its longest subinterval |
| $$Q(t;\Pi)$$ | Sum of squared increments along the partition $$\Pi$$ |
| $$B_t = (B_t^1, \ldots, B_t^d)$$ | $$d$$-dimensional Brownian motion; the superscript is an index, not a power |
| $$m \in \mathbb{R}^d,\ \Gamma$$ | Drift vector and $$d \times d$$ covariance matrix |
| $$I$$ | Identity matrix |

---

### Part 1 — The Core Intuition

<div class="note-abstract" markdown="1">
Chop the time interval $$[0,t]$$ into many small pieces and add up the *squares* of the increments of a function over the pieces. For any smooth function the total tends to zero as the pieces shrink. For a Brownian path it tends to $$t$$, and it does so with certainty, for (almost) every path. This limit is the quadratic variation $$\langle B \rangle_t = t$$. It is the precise form of the slogan $$(dB_t)^2 = dt$$ and the reason an extra second-order term appears in Itô's formula in Chapter 3.
</div>

<b>CORE IDEAS</b>

<strong>Each squared increment is random, but their sum is not.</strong> A single $$(\Delta B)^2$$ has mean $$\Delta t$$ and fluctuations of the same order. Adding $$n$$ independent ones is a law-of-large-numbers average: the mean is $$t$$ and the variance is of order $$1/n$$.

<strong>Quadratic variation sees the noise and ignores the drift.</strong> For Brownian motion with drift $$m$$ and variance $$\sigma^2$$, $$\langle W \rangle_t = \sigma^2 t$$, with no trace of $$m$$.

<strong>Smooth functions have zero quadratic variation.</strong> A nonzero quadratic variation is the fingerprint of the roughness $$\lvert \Delta B \rvert \approx \sqrt{\Delta t}$$.

<strong>Several Brownian motions are described by a covariance matrix.</strong> The covariation $$\langle B^i, B^k \rangle_t = \Gamma_{ik}\,t$$ records how two components move together; independent components have zero covariation.

---

### Part 2 — The Computation on the Unit Interval

Let $$B_t$$ be a standard Brownian motion and

$$Q_n = \sum_{j=1}^{n}\Bigl[B\Bigl(\frac{j}{n}\Bigr) - B\Bigl(\frac{j-1}{n}\Bigr)\Bigr]^2.$$

**Step 1 — standardise each increment.** The increment over $$[\tfrac{j-1}{n}, \tfrac{j}{n}]$$ is $$N(0, \tfrac1n)$$, with standard deviation $$1/\sqrt{n}$$. Divide by the standard deviation and define

$$Y_j = \left[\frac{B(\frac{j}{n}) - B(\frac{j-1}{n})}{1/\sqrt{n}}\right]^2 \qquad\Longrightarrow\qquad Q_n = \frac{1}{n}\sum_{j=1}^{n} Y_j.$$

(The factor $$\tfrac1n$$ appears because the square of $$1/\sqrt{n}$$ was pulled out of each term.) The $$Y_j$$ are independent, because the increments are, and each has the distribution of $$Z^2$$ with $$Z \sim N(0,1)$$. So $$Q_n$$ is an **average of $$n$$ i.i.d. random variables**.

**Step 2 — moments of $$Z^2$$.**

$$E[Y_j] = E[Z^2] = 1, \qquad E[Y_j^2] = E[Z^4] = 3, \qquad \mathrm{Var}[Y_j] = E[Y_j^2] - (E[Y_j])^2 = 3 - 1 = 2.$$

*Why $$E[Z^4] = 3$$:* integrate by parts with $$u = z^3$$ and $$dv = z\,\varphi(z)\,dz$$, where $$\varphi(z) = \tfrac{1}{\sqrt{2\pi}}e^{-z^2/2}$$ satisfies $$\varphi'(z) = -z\,\varphi(z)$$, so $$v = -\varphi(z)$$:

$$E[Z^4] = \int_{-\infty}^{\infty} z^3\cdot z\,\varphi(z)\,dz = \Bigl[-z^3\varphi(z)\Bigr]_{-\infty}^{\infty} + 3\int_{-\infty}^{\infty} z^2\,\varphi(z)\,dz = 0 + 3\,E[Z^2] = 3.$$

**Step 3 — mean and variance of $$Q_n$$.**

$$E[Q_n] = \frac1n\sum_{j=1}^{n} E[Y_j] = \frac1n\cdot n = 1, \qquad \mathrm{Var}[Q_n] = \frac{1}{n^2}\sum_{j=1}^{n}\mathrm{Var}[Y_j] = \frac{1}{n^2}\cdot 2n = \frac{2}{n}.$$

(For the variance: a constant factor $$\tfrac1n$$ comes out squared, and variances of independent variables add.)

**Step 4 — conclusion.** As $$n \to \infty$$ the mean stays at 1 and the variance tends to 0, so $$Q_n$$ approaches the constant 1. Repeating the argument with the grid points up to time $$t$$,

$$Q_n(t) = \sum_{j \le tn}\Bigl[B\Bigl(\frac{j}{n}\Bigr) - B\Bigl(\frac{j-1}{n}\Bigr)\Bigr]^2,$$

there are about $$tn$$ terms, so the mean is $$\approx t$$ and the variance is $$\approx 2t/n \to 0$$: $$Q_n(t)$$ approaches the constant $$t$$.

<figure>
  <img src="/assets/img/lawler-stochastic-calculus/chapter-2-quadratic-variation.png" alt="Left: one simulated Brownian path on the interval from 0 to 1. Right: the running sum of squared increments of that path for grids of 16, 128 and 2048 points; the curves approach the straight line Q equals t as the grid is refined." style="display: block; width: 100%; max-width: 780px; height: auto; margin: 0 auto;">
  <figcaption>Left: one Brownian path. Right: the running sum of squared increments \(Q_n(t)\) of that same path on finer and finer grids. The path is random, but its accumulated squared increments converge to the deterministic line \(t\). Original figure (simulation).</figcaption>
</figure>

---

### Part 3 — Quadratic Variation

<div class="example-block" markdown="1">
<div class="ex-title">Definition — Quadratic Variation <span class="ex-pill pill-defn">Definition</span></div>

If $$X_t$$ is a process, the **quadratic variation** is defined by

$$\langle X \rangle_t = \lim_{n \to \infty}\sum_{j \le tn}\Bigl[X\Bigl(\frac{j}{n}\Bigr) - X\Bigl(\frac{j-1}{n}\Bigr)\Bigr]^2,$$

where the sum is over all $$j$$ with $$j/n \le t$$.
</div>

The computation of Part 2 says: **for a standard Brownian motion, $$\langle B \rangle_t = t$$.** The quadratic variation is itself a process (a function of $$t$$), and for Brownian motion it is the deterministic function $$t$$.

**Informal shorthand.** Each term of the sum is $$(\Delta B)^2$$ over a step $$\Delta t = 1/n$$, and the total over $$[0,t]$$ is $$t = \sum \Delta t$$. On the level of sums, squared increments can be replaced by time increments. This is written symbolically as

$$(dB_t)^2 = dt.$$

**Contrast with smooth functions (supplementary).** If $$f$$ is continuously differentiable, then $$f(\tfrac{j}{n}) - f(\tfrac{j-1}{n}) \approx f'\cdot\tfrac1n$$, so each squared increment is of order $$1/n^2$$ and the sum of about $$tn$$ of them is of order $$1/n \to 0$$. Hence $$\langle f \rangle_t = 0$$. In ordinary calculus $$(dt)^2$$ is negligible; for Brownian motion the increments are of size $$\sqrt{\Delta t}$$, their squares are of size $$\Delta t$$, and they add up to something finite.

| | Size of one increment | Size of one squared increment | Sum of $$\approx tn$$ squared increments |
|---|---|---|---|
| **Smooth function** | $$\approx 1/n$$ | $$\approx 1/n^2$$ | $$\approx t/n \to 0$$ |
| **Brownian path** | $$\approx 1/\sqrt{n}$$ | $$\approx 1/n$$ | $$\approx t$$ |

<div class="example-block" markdown="1">
<div class="ex-title">Theorem 2.8.1 — Quadratic variation with drift and variance <span class="ex-pill pill-thm">Theorem</span></div>

If $$W_t$$ is a Brownian motion with drift $$m$$ and variance $$\sigma^2$$, then $$\langle W \rangle_t = \sigma^2 t$$.

**Derivation.** Write $$W_t = \sigma B_t + mt$$ with $$B_t$$ standard. One increment over a step of length $$\tfrac1n$$ is

$$W\Bigl(\frac{j}{n}\Bigr) - W\Bigl(\frac{j-1}{n}\Bigr) = \sigma\,\Delta_j B + \frac{m}{n}, \qquad \Delta_j B = B\Bigl(\frac{j}{n}\Bigr) - B\Bigl(\frac{j-1}{n}\Bigr).$$

Square it with $$(a + b)^2 = a^2 + 2ab + b^2$$ and sum over $$j \le tn$$:

$$\sum_{j \le tn}\Bigl[\sigma\,\Delta_j B + \frac{m}{n}\Bigr]^2 = \underbrace{\sigma^2\sum_{j \le tn}(\Delta_j B)^2}_{\text{(I)}} + \underbrace{\frac{2\sigma m}{n}\sum_{j \le tn}\Delta_j B}_{\text{(II)}} + \underbrace{\sum_{j \le tn}\frac{m^2}{n^2}}_{\text{(III)}}.$$

- **(I)** $$\to \sigma^2\langle B \rangle_t = \sigma^2 t$$, by Part 2.
- **(II)** The increments telescope: $$\sum_{j \le tn}\Delta_j B \approx B_t$$. So (II) $$\approx \tfrac{2\sigma m}{n}B_t \to 0$$, because a fixed random number is being divided by $$n$$.
- **(III)** There are about $$tn$$ identical terms: (III) $$\approx tn\cdot\tfrac{m^2}{n^2} = \tfrac{t m^2}{n} \to 0$$.

Only (I) survives. ∎

<div class="ex-lesson"><strong>Core idea:</strong> In terms of orders of magnitude, noise squared is \((\sqrt{\Delta t})^2 = \Delta t\) and survives; noise times drift is \(\sqrt{\Delta t}\cdot\Delta t\) and drift squared is \((\Delta t)^2\), and both vanish after summing \(1/\Delta t\) terms. This is the multiplication table \((dB)^2 = dt\), \(dB\,dt = 0\), \((dt)^2 = 0\) of Chapter 3.</div>
</div>

The important facts are that the quadratic variation is **not random** and that it depends on the **variance but not on the mean**. Giving a name to the trivial-looking function $$\sigma^2 t$$ pays off in Chapter 3, where processes appear whose quadratic variation is a genuinely random, nonlinear function of time.

<div class="misconception-block">
  <div class="mc-header"><span class="mc-icon">⚠️</span><span class="mc-label"><b>Common Misconception</b></span></div>
  <div class="mc-wrong"><strong>Wrong:</strong> "\(\langle B \rangle_t = t\) is just another way of writing \(\mathrm{Var}[B_t] = t\)."</div>
  <div class="mc-correct"><strong>Correct:</strong> The variance is an average over <em>many paths</em> at one fixed time: \(E[B_t^2] = t\), while \(B_t^2\) itself is random. The quadratic variation is computed along <em>one single path</em>, by summing squared increments over many small time steps, and the result is \(t\) for (almost) every path, with no averaging over outcomes. The time average along a single path replaces the ensemble average, much as in an ergodic theorem.</div>
</div>

---

### Part 4 — General Partitions (Advanced)

The grid $$\{j/n\}$$ is not special. A **partition** $$\Pi$$ of $$[0,t]$$ is a choice of times $$0 = t_0 < t_1 < \cdots < t_n = t$$; its **mesh** $$\lVert \Pi \rVert = \max_j (t_j - t_{j-1})$$ is the length of its longest piece. Let

$$Q(t;\Pi) = \sum_{j=1}^{n}\bigl[B(t_j) - B(t_{j-1})\bigr]^2.$$

**Mean and variance.** The $$j$$-th increment is $$N(0, h_j)$$ with $$h_j = t_j - t_{j-1}$$, that is, $$\sqrt{h_j}\,Z$$. Its square has mean $$h_j\,E[Z^2] = h_j$$ and variance $$h_j^2\,\mathrm{Var}[Z^2] = 2h_j^2$$. Summing the independent terms:

$$
\begin{aligned}
E[Q(t;\Pi)] &= \sum_{j=1}^{n}(t_j - t_{j-1}) = t && \text{(the lengths of the pieces add up to } t\text{)} \\
\mathrm{Var}[Q(t;\Pi)] &= 2\sum_{j=1}^{n}(t_j - t_{j-1})^2 \\
&\le 2\,\lVert \Pi \rVert\sum_{j=1}^{n}(t_j - t_{j-1}) = 2\,\lVert \Pi \rVert\,t. && \text{(bound one factor of each square by the mesh)}
\end{aligned}
$$

<div class="example-block" markdown="1">
<div class="ex-title">Theorem 2.8.2 — Convergence along partitions <span class="ex-pill pill-thm">Theorem</span></div>

Suppose $$B$$ is a standard Brownian motion, $$t > 0$$, and $$\Pi_n$$ is a sequence of partitions of $$[0,t]$$ with $$\lVert \Pi_n \rVert \to 0$$. Then $$Q(t;\Pi_n) \to t$$ in probability. Moreover, if

$$\sum_{n=1}^{\infty}\lVert \Pi_n \rVert < \infty, \tag{2.5}$$

then with probability one $$Q(t;\Pi_n) \to t$$.

**Proof.** Chebyshev's inequality, $$P\{\lvert X - E[X] \rvert > \epsilon\} \le \mathrm{Var}[X]/\epsilon^2$$, applied with $$\epsilon = 1/k$$ for a fixed integer $$k$$:

$$P\Bigl\{\lvert Q(t;\Pi_n) - t \rvert > \frac1k\Bigr\} \le \frac{\mathrm{Var}[Q(t;\Pi_n)]}{(1/k)^2} \le 2k^2\,\lVert \Pi_n \rVert\,t \longrightarrow 0.$$

That is convergence in probability: for any tolerance, the chance of missing $$t$$ by more than the tolerance tends to zero. If (2.5) holds, the right-hand sides are summable over $$n$$, so by the Borel–Cantelli lemma (§2.5) with probability one $$\lvert Q(t;\Pi_n) - t \rvert \le 1/k$$ for all large $$n$$. Since this holds for every $$k$$, $$Q(t;\Pi_n) \to t$$. ∎
</div>

**Two modes of convergence.** "In probability" allows occasional bad values of $$n$$ along a given path as long as they become rare. "With probability one" means that for almost every path, the sequence of numbers $$Q(t;\Pi_n)$$ really converges. The second is stronger and needs the meshes to shrink fast enough, e.g. the dyadic partitions with $$\lVert \Pi_n \rVert = 2^{-n}$$.

<div class="warning-box" markdown="1">
**The partitions must not depend on the path.** The theorem is about a fixed sequence of partitions chosen in advance. It is *false* that, with probability one, the sums converge to $$t$$ for *all* sequences of partitions simultaneously (there are uncountably many sequences, and each has its own exceptional set of probability zero). If the subdivision points are chosen by looking at the path, refining an interval only when doing so increases the sum of squares, the limit can be made larger than $$t$$. This is the quantifier-order issue of §2.6 once more.
</div>

---

### Part 5 — Multidimensional Brownian Motion

Finance (many assets) and physics (motion in space) both need several Brownian motions at once, possibly correlated.

<div class="example-block" markdown="1">
<div class="ex-title">Definition — \(d\)-dimensional Brownian Motion <span class="ex-pill pill-defn">Definition</span></div>

The $$d$$-dimensional process $$B_t = (B_t^1, \ldots, B_t^d)$$ is called a **$$d$$-dimensional Brownian motion starting at the origin with drift $$m = (m_1, \ldots, m_d) \in \mathbb{R}^d$$ and $$d \times d$$ covariance matrix $$\Gamma$$** with respect to the filtration $$\{\mathcal{F}_t\}$$ if each $$B_t$$ is $$\mathcal{F}_t$$-measurable and the following holds.

1. $$B_0 = 0$$.
2. If $$s < t$$, the distribution of $$B_t - B_s$$ is joint normal with mean $$(t-s)\,m$$ and covariance matrix $$(t-s)\,\Gamma$$.
3. If $$s < t$$, the random vector $$B_t - B_s$$ is independent of $$\mathcal{F}_s$$.
4. With probability one, the function $$t \mapsto B_t$$ is continuous.

If $$m = 0$$ and $$\Gamma = I$$, then $$B_t^1, \ldots, B_t^d$$ are independent standard Brownian motions and $$B_t$$ is called a **standard $$d$$-dimensional Brownian motion**.
</div>

This is the one-dimensional definition with "normal" replaced by "joint normal" (§2.2). Each component $$B_t^k$$ on its own is a one-dimensional Brownian motion with drift $$m_k$$ and variance $$\Gamma_{kk}$$. The off-diagonal entries of $$\Gamma$$ describe how the components move together: for drift zero,

$$E\bigl[(B_t^i - B_s^i)(B_t^k - B_s^k)\bigr] = (t - s)\,\Gamma_{ik}.$$

<div class="example-block" markdown="1">
<div class="ex-title">Definition — Covariation <span class="ex-pill pill-defn">Definition</span></div>

If $$X_t, Y_t$$ are processes defined on the same probability space, the **covariation** (process) is defined by

$$\langle X, Y \rangle_t = \lim_{n\to\infty}\sum_{j \le tn}\Bigl[X\Bigl(\frac{j}{n}\Bigr) - X\Bigl(\frac{j-1}{n}\Bigr)\Bigr]\Bigl[Y\Bigl(\frac{j}{n}\Bigr) - Y\Bigl(\frac{j-1}{n}\Bigr)\Bigr],$$

where the sum is over all $$j$$ with $$j/n \le t$$. If $$X = Y$$ this is the quadratic variation: $$\langle X, X \rangle_t = \langle X \rangle_t$$.
</div>

The covariation is to the quadratic variation what the covariance is to the variance: products of increments of two different processes replace squares of increments of one.

<div class="example-block" markdown="1">
<div class="ex-title">Theorem 2.9.1 — Covariation of Brownian components <span class="ex-pill pill-thm">Theorem</span></div>

If $$B_t$$ is a $$d$$-dimensional Brownian motion with drift $$m$$ and covariance matrix $$\Gamma$$, then

$$\langle B^i, B^k \rangle_t = \Gamma_{ik}\,t.$$

In particular, if $$B_t$$ is a standard Brownian motion in $$\mathbb{R}^d$$, the components are independent and $$\langle B^i, B^k \rangle_t = 0$$ for $$i \ne k$$.

**Why (same argument as Part 2).** Each product of increments over a step $$\tfrac1n$$ has mean $$\Gamma_{ik}/n$$, so the sum of about $$tn$$ of them has mean $$\Gamma_{ik}\,t$$. The products over different steps are independent and each has variance of order $$1/n^2$$, so the variance of the sum is of order $$1/n \to 0$$. As for the quadratic variation, the drift contributes nothing.
</div>

<div class="example-block" markdown="1">
<div class="ex-title">Supplementary example — building correlated Brownian motions <span class="ex-pill pill-ex">Example</span></div>

**Setup:** Let $$B^1, B^2$$ be independent standard Brownian motions and $$-1 \le \rho \le 1$$. Define

$$W_t^1 = B_t^1, \qquad W_t^2 = \rho\,B_t^1 + \sqrt{1 - \rho^2}\;B_t^2.$$

**Step 1 — each component is a standard Brownian motion.** For $$W^2$$: an increment over a time $$h$$ is $$\rho\,\Delta B^1 + \sqrt{1-\rho^2}\,\Delta B^2$$, a combination of independent $$N(0,h)$$ variables, hence normal with mean 0 and variance $$\rho^2 h + (1 - \rho^2)h = h$$.

**Step 2 — covariance of the increments.**

$$
\begin{aligned}
E[\Delta W^1\,\Delta W^2] &= E\bigl[\Delta B^1\,(\rho\,\Delta B^1 + \sqrt{1-\rho^2}\,\Delta B^2)\bigr] \\
&= \rho\,E[(\Delta B^1)^2] + \sqrt{1-\rho^2}\;E[\Delta B^1]\,E[\Delta B^2] = \rho\,h + 0 = \rho\,h.
\end{aligned}
$$

**Result:** $$(W^1, W^2)$$ is a two-dimensional Brownian motion with covariance matrix $$\Gamma = \begin{bmatrix} 1 & \rho \\ \rho & 1 \end{bmatrix}$$, so by Theorem 2.9.1

$$\langle W^1 \rangle_t = \langle W^2 \rangle_t = t, \qquad \langle W^1, W^2 \rangle_t = \rho\,t.$$

<div class="ex-lesson"><strong>Core idea:</strong> This is the recipe \(X = AZ\) of §2.2 applied to whole processes, with \(A = \begin{bmatrix} 1 & 0 \\ \rho & \sqrt{1-\rho^2} \end{bmatrix}\) and \(AA^T = \Gamma\). It is how correlated asset prices are simulated: generate independent noises and mix them linearly.</div>
</div>

---

### Term Glossary

<div class="glossary-entry">
<div class="gterm">Quadratic variation \(\langle X \rangle_t\) <span class="gcat cat-defn">Definition</span></div>
The limit of sums of squared increments of \(X\) over finer and finer grids on \([0,t]\). For Brownian motion with drift \(m\) and variance \(\sigma^2\) it equals \(\sigma^2 t\): deterministic, and independent of the drift. For differentiable functions it is 0.
</div>

<div class="glossary-entry">
<div class="gterm">\((dB_t)^2 = dt\) <span class="gcat cat-notn">Notation</span></div>
Symbolic shorthand for \(\langle B \rangle_t = t\): in sums over small time steps, squared Brownian increments may be replaced by the time increments.
</div>

<div class="glossary-entry">
<div class="gterm">Partition and mesh <span class="gcat cat-defn">Definition</span></div>
A partition \(\Pi\) of \([0,t]\) is a finite set of times \(0 = t_0 < \cdots < t_n = t\). Its mesh \(\lVert \Pi \rVert\) is the largest gap \(t_j - t_{j-1}\). "Refining the partition" means \(\lVert \Pi \rVert \to 0\).
</div>

<div class="glossary-entry">
<div class="gterm">Convergence in probability <span class="gcat cat-defn">Definition</span></div>
\(X_n \to X\) in probability if \(P\{\lvert X_n - X \rvert > \epsilon\} \to 0\) for every \(\epsilon > 0\). Weaker than convergence with probability one. Usually proved with Chebyshev's inequality by showing that the variance tends to zero.
</div>

<div class="glossary-entry">
<div class="gterm">\(d\)-dimensional Brownian motion <span class="gcat cat-defn">Definition</span></div>
A vector process with continuous paths whose increments \(B_t - B_s\) are joint normal with mean \((t-s)m\) and covariance matrix \((t-s)\Gamma\), independent of the past. Standard if \(m = 0\), \(\Gamma = I\): the components are then independent standard Brownian motions.
</div>

<div class="glossary-entry">
<div class="gterm">Covariation \(\langle X, Y \rangle_t\) <span class="gcat cat-defn">Definition</span></div>
The limit of sums of products of increments of \(X\) and \(Y\). For Brownian components, \(\langle B^i, B^k \rangle_t = \Gamma_{ik}t\); zero for independent components. Symbolically \(dB^i\,dB^k = \Gamma_{ik}\,dt\).
</div>

  </div>
</div>


## Section 2.10 — Heat Equation and Generator
{: #section-2-10-heat-equation-and-generator}

<div class="chapter-block">
  <button class="chapter-toggle" onclick="toggleChapter('s210')">
    <div class="chapter-toggle-left">
      <span class="chapter-badge">§ 2.10</span>
      <div>
        <div class="chapter-title">Section 2.10 — Heat Equation and Generator</div>
        <div class="chapter-subtitle">From random paths to deterministic PDEs: the density of Brownian motion solves the heat equation, expected values solve the backward equation, and both are governed by the generator \(L\)</div>
      </div>
    </div>
    <span class="chapter-arrow" id="s210-arrow">▼</span>
  </button>
  <div class="chapter-body" id="s210-body" markdown="1">

### Notation at a Glance

| Symbol | Meaning |
|---|---|
| $$p_t(x)$$ | Probability density of $$B_t$$ at the point $$x$$, for a Brownian motion started at the origin |
| $$p_t(x,y)$$ | Transition density: density of $$B_t$$ at $$y$$ given $$B_0 = x$$; so $$p_t(x) = p_t(0,x)$$ |
| $$\partial_t,\ \partial_x,\ \partial_{xx}$$ | Partial derivatives $$\tfrac{\partial}{\partial t}$$, $$\tfrac{\partial}{\partial x}$$, $$\tfrac{\partial^2}{\partial x^2}$$ |
| $$\partial_j,\ \partial_{jk}$$ | $$\tfrac{\partial}{\partial x_j}$$ and $$\tfrac{\partial^2}{\partial x_j \partial x_k}$$ in several dimensions |
| $$\nabla f$$ | Gradient $$(\partial_1 f, \ldots, \partial_d f)$$ |
| $$\delta(\cdot),\ \delta_x(\cdot)$$ | Dirac delta function at 0, at $$x$$: a unit point mass |
| $$C^2$$ | Twice differentiable with continuous derivatives |
| $$Lf = m f' + \tfrac{\sigma^2}{2}f''$$ | The generator of Brownian motion with drift $$m$$ and variance $$\sigma^2$$ |
| $$L^*f = -m f' + \tfrac{\sigma^2}{2}f''$$ | The adjoint operator of $$L$$ |
| $$L_x,\ L^*_y$$ | The operator acting on the variable $$x$$, respectively $$y$$, of a function of several variables |
| $$E^x[\,\cdot\,]$$ | Expectation for the process started at $$B_0 = x$$ |
| $$\phi(t,x) = E^x[f(B_t)]$$ | Expected value of $$f(B_t)$$ given the starting point $$x$$ |
| $$P_t f(x) = E^x[f(B_t)]$$ | The same quantity viewed as an operator $$P_t$$ acting on the function $$f$$ |
| $$(x - S)^+$$ | Positive part: $$x - S$$ if $$x \ge S$$, and 0 otherwise |

---

### Part 1 — The Core Intuition

<div class="note-abstract" markdown="1">
A single Brownian path is random, but the *probability density* of where the particle is evolves deterministically, and it obeys the heat (diffusion) equation. Picture a cloud of independent "heat particles", each performing Brownian motion: the temperature at a point is the density of particles there. This section derives that equation, adds drift, and then turns the question around: instead of asking how the density evolves forward in time, ask how the expected value of a future quantity depends on the starting point. Both questions are answered by one differential operator, the generator $$L$$, and its adjoint $$L^*$$.
</div>

<b>CORE IDEAS</b>

<strong>The density of Brownian motion solves the heat equation.</strong> $$\partial_t p = \tfrac12\partial_{xx}p$$ for standard Brownian motion. One time derivative is balanced by two space derivatives, the PDE counterpart of $$\Delta x = \sqrt{\Delta t}$$.

<strong>Variance gives a second-derivative term, drift a first-derivative term.</strong> With drift $$m$$ and variance $$\sigma^2$$: $$\partial_t p = -m\,\partial_x p + \tfrac{\sigma^2}{2}\partial_{xx}p$$.

<strong>There are two equations: forward and backward.</strong> The forward (Fokker–Planck) equation uses $$L^*$$ and acts on the *final* position; it describes densities. The backward equation uses $$L$$ and acts on the *initial* position; it describes expected values. The two operators differ only in the sign of the drift.

<strong>The generator is the time derivative of expectations.</strong> $$Lf(x) = \tfrac{d}{dt}E^x[f(B_t)]\big\vert_{t=0}$$. It encodes the infinitesimal behaviour of the process and is the bridge between stochastic processes and PDEs used throughout the rest of the book.

---

### Part 2 — The Density and the Chapman–Kolmogorov Equation

Let $$B_t$$ be a standard Brownian motion starting at the origin. Since $$B_t \sim N(0,t)$$, its density is

$$p_t(x) = \frac{1}{\sqrt{2\pi t}}\,e^{-\frac{x^2}{2t}}. \tag{2.6}$$

Regard this as a function of the two variables $$t$$ and $$x$$: a bell curve whose width $$\sqrt{t}$$ grows with time while its height $$1/\sqrt{2\pi t}$$ drops, the total area staying equal to 1.

**The Chapman–Kolmogorov equation.** To be at $$x$$ at time $$s + t$$, the particle must be at *some* intermediate point $$y$$ at time $$s$$ and then travel the remaining displacement $$x - y$$ during a further time $$t$$. Summing over all intermediate points:

$$p_{s+t}(x) = \int_{-\infty}^{\infty} p_s(y)\,p_t(x - y)\,dy. \tag{2.7}$$

The second factor is $$p_t(x - y)$$, with no memory of how the particle reached $$y$$: this is where the Markov property is used. (In physics language (2.7) is the composition law of propagators; in probability language it says that the sum of independent $$N(0,s)$$ and $$N(0,t)$$ variables is $$N(0, s+t)$$.)

---

### Part 3 — Deriving the Heat Equation

The derivation is heuristic and uses the **binomial approximation**: during a short time $$\Delta t$$ the particle moves up or down by $$\Delta x = \sqrt{\Delta t}$$, each with probability one half,

$$P\{B_{t+\Delta t} = B_t + \Delta x\} = P\{B_{t+\Delta t} = B_t - \Delta x\} = \tfrac12.$$

**Step 1 — a balance equation.** To be at $$x$$ at time $$t + \Delta t$$, the particle must have been at $$x - \Delta x$$ (and stepped up) or at $$x + \Delta x$$ (and stepped down):

$$p_{t+\Delta t}(x) \approx \tfrac12\,p_t(x - \Delta x) + \tfrac12\,p_t(x + \Delta x).$$

**Step 2 — form difference quotients.** Subtract $$p_t(x)$$ from both sides and divide by $$\Delta t$$. On the right-hand side use $$\Delta t = (\Delta x)^2$$:

$$\frac{p_{t+\Delta t}(x) - p_t(x)}{\Delta t} = \frac{p_t(x + \Delta x) + p_t(x - \Delta x) - 2\,p_t(x)}{2\,(\Delta x)^2}. \tag{2.8}$$

**Step 3 — the left side.** As $$\Delta t \to 0$$ the left side is, by definition, the partial derivative $$\partial_t p_t(x)$$.

**Step 4 — the right side by Taylor expansion.** Write $$f(x) = p_t(x)$$ for fixed $$t$$ and expand to second order in a small displacement $$\epsilon$$:

$$
\begin{aligned}
f(x + \epsilon) &= f(x) + f'(x)\,\epsilon + \tfrac12 f''(x)\,\epsilon^2 + o(\epsilon^2), \\
f(x - \epsilon) &= f(x) - f'(x)\,\epsilon + \tfrac12 f''(x)\,\epsilon^2 + o(\epsilon^2).
\end{aligned}
$$

Add the two lines and subtract $$2f(x)$$. The constant terms cancel against $$-2f(x)$$, and the first-derivative terms cancel each other because the walk is symmetric:

$$f(x + \epsilon) + f(x - \epsilon) - 2f(x) = f''(x)\,\epsilon^2 + o(\epsilon^2).$$

With $$\epsilon = \Delta x$$, dividing by $$2(\Delta x)^2$$ and letting $$\Delta x \to 0$$, the right side of (2.8) tends to $$\tfrac12 f''(x) = \tfrac12\partial_{xx}p_t(x)$$.

<div class="result-box" markdown="1">
**Heat equation (standard Brownian motion):** $$\partial_t\,p_t(x) = \tfrac12\,\partial_{xx}\,p_t(x).$$
</div>

**Why a second derivative?** The expression $$f(x+\epsilon) + f(x-\epsilon) - 2f(x)$$ compares the value at $$x$$ with the average of its two neighbours. Density flows into $$x$$ when the neighbours are on average higher (the profile is curved upward, $$f'' > 0$$) and out when they are lower. Diffusion smooths out curvature.

<div class="example-block" markdown="1">
<div class="ex-title">Check — the Gaussian density (2.6) solves the heat equation <span class="ex-pill pill-ex">Verification</span></div>

Write $$p = p_t(x) = (2\pi t)^{-1/2}e^{-x^2/(2t)}$$. It is easiest to differentiate $$\ln p = -\tfrac12\ln(2\pi t) - \tfrac{x^2}{2t}$$ and use $$\partial p = p\,\partial(\ln p)$$.

**Time derivative.**

$$\partial_t \ln p = -\frac{1}{2t} + \frac{x^2}{2t^2} \quad\Longrightarrow\quad \partial_t p = p\Bigl(-\frac{1}{2t} + \frac{x^2}{2t^2}\Bigr).$$

**Space derivatives.**

$$\partial_x p = p\cdot\Bigl(-\frac{x}{t}\Bigr), \qquad \partial_{xx}p = \partial_x\Bigl(-\frac{x}{t}\,p\Bigr) = -\frac{1}{t}\,p - \frac{x}{t}\,\partial_x p = p\Bigl(-\frac{1}{t} + \frac{x^2}{t^2}\Bigr).$$

**Compare.** $$\tfrac12\partial_{xx}p = p\bigl(-\tfrac{1}{2t} + \tfrac{x^2}{2t^2}\bigr) = \partial_t p$$. ✓

<div class="ex-lesson"><strong>Core idea:</strong> The heuristic derivation is confirmed by direct differentiation. The Gaussian (2.6) is the solution that starts from all the probability concentrated at the origin, \(p_0 = \delta\): it is the fundamental solution (heat kernel, or propagator) of the heat equation.</div>
</div>

**The delta function.** The solution (2.6) corresponds to $$B_0 = 0$$: the "initial density" is a unit point mass at 0, written $$\delta$$. It is not a genuine function; informally $$\delta(x) = 0$$ for $$x \ne 0$$, $$\delta(0) = \infty$$, and $$\int\delta(x)\,dx = 1$$.

#### Adding a variance parameter

If the Brownian motion has variance $$\sigma^2$$, the steps are $$\pm\sigma\,\Delta x$$ with $$\Delta x = \sqrt{\Delta t}$$, so that the variance of one step is $$\sigma^2\Delta t$$. Repeating the derivation with $$\epsilon = \sigma\,\Delta x$$ gives an extra factor $$\sigma^2$$:

$$\partial_t\,p_t(x) = \frac{\sigma^2}{2}\,\partial_{xx}\,p_t(x), \qquad p_t(x) = \frac{1}{\sqrt{2\pi\sigma^2 t}}\exp\Bigl\{-\frac{x^2}{2\sigma^2 t}\Bigr\}.$$

In physics this is written $$\partial_t p = D\,\partial_{xx}p$$ with diffusion constant $$D = \sigma^2/2$$, and $$\langle x^2 \rangle = 2Dt = \sigma^2 t$$. (The book calls $$\sigma^2$$ the diffusion coefficient and notes that some texts use $$\sigma^2/2$$.)

#### Adding drift

First consider pure deterministic motion at velocity $$m$$ with no noise. Particles at $$x$$ at time $$t + \Delta t$$ were at $$x - m\,\Delta t$$ at time $$t$$, so $$p_{t+\Delta t}(x) = p_t(x - m\,\Delta t)$$ and

$$\frac{p_{t+\Delta t}(x) - p_t(x)}{\Delta t} = \frac{p_t(x - m\,\Delta t) - p_t(x)}{\Delta t} = -m\cdot\frac{p_t(x) - p_t(x - m\,\Delta t)}{m\,\Delta t}.$$

The last fraction is a difference quotient with step $$m\,\Delta t$$; as $$\Delta t \to 0$$ it tends to $$\partial_x p_t(x)$$. This gives the transport (advection) equation

$$\partial_t\,p_t(x) = -m\,\partial_x\,p_t(x).$$

The minus sign: if the profile increases to the right ($$\partial_x p > 0$$) and moves to the right ($$m > 0$$), then the smaller values from the left arrive at $$x$$, and the density at $$x$$ decreases.

**Drift and noise together (filling in the "similar argument").** One step is now $$m\,\Delta t \pm \sigma\,\Delta x$$. The balance equation becomes

$$p_{t+\Delta t}(x) \approx \tfrac12\,p_t\bigl(x - m\Delta t - \sigma\Delta x\bigr) + \tfrac12\,p_t\bigl(x - m\Delta t + \sigma\Delta x\bigr).$$

Taylor-expand each term with displacement $$\epsilon_\pm = -m\Delta t \pm \sigma\Delta x$$. The average of the first-order terms is $$f'(x)\cdot(-m\,\Delta t)$$ (the $$\pm\sigma\Delta x$$ parts cancel). The average of the second-order terms is $$\tfrac12 f''(x)\cdot\sigma^2(\Delta x)^2 = \tfrac12 f''(x)\,\sigma^2\Delta t$$, up to terms of higher order in $$\Delta t$$. Dividing by $$\Delta t$$ and letting $$\Delta t \to 0$$:

<div class="result-box" markdown="1">
**Heat equation with drift (forward equation):**

$$\partial_t\,p_t(x) = -m\,\partial_x\,p_t(x) + \frac{\sigma^2}{2}\,\partial_{xx}\,p_t(x),$$

solved by the $$N(mt, \sigma^2 t)$$ density

$$p_t(x) = \frac{1}{\sqrt{2\pi\sigma^2 t}}\exp\Bigl\{-\frac{(x - mt)^2}{2\sigma^2 t}\Bigr\}.$$
</div>

---

### Part 4 — The Operators L and L*

Change notation slightly: let $$p_t(x,y)$$ be the density of $$B_t$$ at $$y$$ given $$B_0 = x$$ ("the probability of going from $$x$$ to $$y$$ in time $$t$$"). The earlier $$p_t(x)$$ is $$p_t(0,x)$$.

A **(linear) operator** is a rule that turns a function into another function and respects linear combinations, $$L(af + bg) = aL(f) + bL(g)$$. Differentiation is the basic example. For given $$m$$ and $$\sigma^2$$ define two operators on $$C^2$$ functions:

$$Lf(x) = m\,f'(x) + \frac{\sigma^2}{2}\,f''(x), \qquad L^*f(x) = -m\,f'(x) + \frac{\sigma^2}{2}\,f''(x).$$

A subscript shows which variable is differentiated when the function has several: $$L^*_y\,p_t(x,y) = -m\,\partial_y p_t(x,y) + \tfrac{\sigma^2}{2}\partial_{yy}p_t(x,y)$$.

<div class="example-block" markdown="1">
<div class="ex-title">Theorems 2.10.1 and 2.10.2 — Forward and backward equations for the transition density <span class="ex-pill pill-thm">Theorem</span></div>

Suppose $$B_t$$ is a Brownian motion with drift $$m$$ and variance $$\sigma^2$$. Then the transition density $$p_t(x,y)$$ satisfies

$$\partial_t\,p_t(x,y) = L^*_y\,p_t(x,y) \qquad \text{(forward equation, in the final point } y\text{)}$$

with initial condition $$p_0(x,\cdot) = \delta_x(\cdot)$$, and also

$$\partial_t\,p_t(x,y) = L_x\,p_t(x,y) \qquad \text{(backward equation, in the starting point } x\text{)}$$

with initial condition $$p_0(\cdot,y) = \delta_y(\cdot)$$.
</div>

The first statement is the result of Part 3 with the final position renamed $$y$$. For the second, two explanations:

**Explanation 1 — time reversal.** For driftless Brownian motion, going from $$x$$ to $$y$$ is as likely as going from $$y$$ to $$x$$, so the same equation holds in either variable. With drift, a film of the motion run backwards shows a Brownian motion with drift $$-m$$. Exchanging the roles of start and end therefore flips the sign of the first-derivative term.

**Explanation 2 — direct calculation.** The transition density depends on $$x$$ and $$y$$ only through the displacement $$y - x$$:

$$p_t(x,y) = g_t(y - x), \qquad g_t(u) = \frac{1}{\sqrt{2\pi\sigma^2 t}}\exp\Bigl\{-\frac{(u - mt)^2}{2\sigma^2 t}\Bigr\}.$$

By the chain rule, differentiating with respect to $$x$$ brings a factor $$-1$$ compared with differentiating with respect to $$y$$: $$\partial_x p = -\partial_y p$$ and $$\partial_{xx}p = \partial_{yy}p$$. Hence

$$L^*_y\,p = -m\,\partial_y p + \frac{\sigma^2}{2}\partial_{yy}p = +m\,\partial_x p + \frac{\sigma^2}{2}\partial_{xx}p = L_x\,p.$$

The operator $$L$$ will be the more important of the two, which is why it gets the simpler notation.

<div class="example-block" markdown="1">
<div class="ex-title">Advanced — why \(L^*\) is called the adjoint of \(L\) <span class="ex-pill pill-tip">Fine print</span></div>

On the Hilbert space $$L^2(\mathbb{R})$$ with inner product $$(f,g) = \int_{-\infty}^{\infty} f(x)\,g(x)\,dx$$, the adjoint of an operator $$L$$ is the operator $$L^*$$ satisfying $$(L^*f, g) = (f, Lg)$$. For functions that decay rapidly at infinity, integration by parts (the boundary terms vanish) gives

$$\int_{-\infty}^{\infty} f\,g'\,dx = -\int_{-\infty}^{\infty} f'\,g\,dx, \qquad \int_{-\infty}^{\infty} f\,g''\,dx = \int_{-\infty}^{\infty} f''\,g\,dx.$$

Each derivative moved from $$g$$ to $$f$$ costs one minus sign: one sign for the first-derivative term, two (hence none) for the second-derivative term. Therefore

$$(f, Lg) = \int f\,\Bigl(m\,g' + \frac{\sigma^2}{2}g''\Bigr)dx = \int\Bigl(-m\,f' + \frac{\sigma^2}{2}f''\Bigr)g\,dx = (L^*f, g).$$

If $$B_0$$ has an initial density $$f$$, the density of $$B_t$$ is $$f_t(y) = \int f(x)\,p_t(x,y)\,dx$$, and it solves $$\partial_t f_t = L^*_y f_t$$ with $$f_0 = f$$.

**Supplementary remark for physicists.** This is the Schrödinger-picture / Heisenberg-picture duality. Densities (states) evolve forward with $$L^*$$; observables $$f$$, through their expectations $$E^x[f(B_t)]$$, evolve with $$L$$ (Part 5). Formally $$P_t = e^{tL}$$, and for $$m = 0$$ the heat equation is the free Schrödinger equation in imaginary time, with $$p_t(x,y)$$ as its propagator.
</div>

---

### Part 5 — Expected Values at a Future Time

Let $$f$$ be a function on $$\mathbb{R}$$ and consider the expected value of $$f(B_t)$$ for a Brownian motion (drift $$m$$, variance $$\sigma^2$$) started at $$x$$:

$$\phi(t,x) = E^x[f(B_t)] = E[f(B_t) \mid B_0 = x] = \int_{-\infty}^{\infty} f(y)\,p_t(x,y)\,dy.$$

The integral is "value at $$y$$ times probability density of arriving at $$y$$", summed over $$y$$. A financial example: if $$B_t$$ models a stock price and $$f(x) = (x - S)^+$$ is the payoff of a call option with strike price $$S$$, then $$\phi(t,x)$$ is the expected payoff at time $$t$$ given today's price $$x$$.

**The PDE for $$\phi$$.** Differentiate under the integral sign and use the backward equation of Part 4:

$$
\begin{aligned}
\partial_t\,\phi(t,x)
&= \partial_t\int_{-\infty}^{\infty} f(y)\,p_t(x,y)\,dy \\
&= \int_{-\infty}^{\infty} f(y)\,\partial_t\,p_t(x,y)\,dy && \text{(only } p_t \text{ depends on } t\text{)} \\
&= \int_{-\infty}^{\infty} f(y)\,L_x\,p_t(x,y)\,dy && \text{(backward equation)} \\
&= L_x\int_{-\infty}^{\infty} f(y)\,p_t(x,y)\,dy && (L_x \text{ acts on } x\text{, and } f(y) \text{ does not depend on } x\text{)} \\
&= L_x\,\phi(t,x).
\end{aligned}
$$

<div class="result-box" markdown="1">
**Backward equation for expectations:** $$\phi(t,x) = E^x[f(B_t)]$$ satisfies

$$\partial_t\phi = L_x\phi = m\,\partial_x\phi + \frac{\sigma^2}{2}\partial_{xx}\phi \qquad (t > 0),$$

with initial condition $$\phi(0,x) = f(x)$$.
</div>

(Exchanging differentiation and integration is justified when $$f$$ does not grow too fast, e.g. more slowly than $$e^{\alpha x^2}$$ for every $$\alpha > 0$$.)

<div class="example-block" markdown="1">
<div class="ex-title">Supplementary example — checking the backward equation for \(f(x) = x^2\) <span class="ex-pill pill-ex">Example</span></div>

**Setup:** Brownian motion with drift $$m$$ and variance $$\sigma^2$$ started at $$x$$, so $$B_t = x + mt + \sigma W_t$$ with $$W$$ a standard Brownian motion. Take $$f(y) = y^2$$.

**Step 1 — compute $$\phi$$ directly.** Expand the square and use $$E[W_t] = 0$$, $$E[W_t^2] = t$$:

$$
\begin{aligned}
\phi(t,x) = E\bigl[(x + mt + \sigma W_t)^2\bigr] &= (x + mt)^2 + 2(x + mt)\,\sigma\,E[W_t] + \sigma^2E[W_t^2] \\
&= (x + mt)^2 + \sigma^2 t.
\end{aligned}
$$

**Step 2 — left side of the PDE.** $$\partial_t\phi = 2m(x + mt) + \sigma^2$$.

**Step 3 — right side.** $$\partial_x\phi = 2(x + mt)$$ and $$\partial_{xx}\phi = 2$$, so

$$L_x\phi = m\cdot 2(x + mt) + \frac{\sigma^2}{2}\cdot 2 = 2m(x + mt) + \sigma^2.$$

**Result:** $$\partial_t\phi = L_x\phi$$ ✓, and $$\phi(0,x) = x^2 = f(x)$$ ✓.

<div class="ex-lesson"><strong>Core idea:</strong> Note the sign: the equation for expectations has \(+m\,\partial_x\), the operator \(L\), while the equation for the density has \(-m\,\partial_y\), the operator \(L^*\). An expected value is a function of where the process <em>starts</em>; a density is a function of where it <em>ends</em>.</div>
</div>

---

### Part 6 — The Generator

The same result can be obtained without knowing the transition density, directly from the behaviour of the process over a very short time. This is the route that generalises.

<div class="example-block" markdown="1">
<div class="ex-title">Definition — (Infinitesimal) Generator <span class="ex-pill pill-defn">Definition</span></div>

The **generator** of a Markov process $$X_t$$ is the operator $$L$$ on functions defined by

$$Lf(x) = \lim_{t \to 0}\frac{P_t f(x) - f(x)}{t}, \qquad\text{where}\qquad P_t f(x) = E^x[f(X_t)].$$
</div>

**Reading the definition.** $$P_t f(x)$$ is the expected value of $$f$$ after running the process for time $$t$$ from $$x$$; at $$t = 0$$ it equals $$f(x)$$. So $$Lf(x)$$ is the initial rate of change of that expected value: $$Lf(x) = \tfrac{d}{dt}E^x[f(X_t)]\big\vert_{t=0}$$.

<div class="example-block" markdown="1">
<div class="ex-title">Theorem 2.10.3 — Generator of \(d\)-dimensional Brownian motion <span class="ex-pill pill-thm">Theorem</span></div>

If $$B_t$$ is a $$d$$-dimensional Brownian motion with drift $$m = (m_1, \ldots, m_d)$$ and covariance matrix $$\Gamma$$, then the generator is

$$Lf(x) = m\cdot\nabla f(x) + \frac12\sum_{j=1}^{d}\sum_{k=1}^{d}\Gamma_{jk}\,\partial_{jk}f(x).$$

In particular, if $$f$$ is a function and $$\phi(t,x) = P_tf(x) = E^x[f(B_t)]$$, then $$\phi$$ satisfies

$$\partial_t\phi(t,x) = L_x\phi(t,x), \quad t > 0, \qquad \phi(0,x) = f(x).$$
</div>

In one dimension ($$d = 1$$, $$\Gamma = [\sigma^2]$$) this is $$Lf = m f' + \tfrac{\sigma^2}{2}f''$$, the operator of Part 4. For standard $$d$$-dimensional Brownian motion ($$m = 0$$, $$\Gamma = I$$) it is $$Lf = \tfrac12\Delta f$$, half the Laplacian.

**Derivation in one dimension.** Start the process at $$x$$ and let $$\Delta B = B_t - x$$ be the displacement after a short time $$t$$. It is $$N(mt, \sigma^2 t)$$, so

$$E[\Delta B] = m\,t, \qquad E[(\Delta B)^2] = \mathrm{Var}[\Delta B] + (E[\Delta B])^2 = \sigma^2 t + m^2t^2.$$

Taylor-expand $$f$$ around $$x$$ to second order and take expectations:

$$
\begin{aligned}
f(B_t) &= f(x) + f'(x)\,\Delta B + \tfrac12 f''(x)\,(\Delta B)^2 + o\bigl((\Delta B)^2\bigr), \\
E^x[f(B_t)] - f(x) &= f'(x)\,m\,t + \tfrac12 f''(x)\bigl(\sigma^2 t + m^2t^2\bigr) + o(t).
\end{aligned}
$$

Divide by $$t$$ and let $$t \to 0$$. The term $$m^2t^2/t = m^2 t$$ vanishes and

$$Lf(x) = m\,f'(x) + \frac{\sigma^2}{2}\,f''(x).$$

<div class="result-box" markdown="1">
**The key point:** in ordinary calculus a first-order Taylor expansion is enough to compute a derivative. Here the second-order term must be kept, because $$E[(\Delta B)^2] \approx \sigma^2 t$$ is of the *same order* as $$t$$. This is $$(dB)^2 = dt$$ again, and it is precisely the computation behind Itô's formula in Chapter 3.
</div>

**In $$d$$ dimensions** the same argument uses the multivariable Taylor expansion $$f(x + \epsilon) = f(x) + \sum_j \partial_j f\,\epsilon_j + \tfrac12\sum_{j,k}\partial_{jk}f\,\epsilon_j\epsilon_k + o(\lvert \epsilon \rvert^2)$$ together with $$E[\Delta B^j] = m_j t$$ and $$E[\Delta B^j\,\Delta B^k] = \Gamma_{jk}\,t$$ to first order in $$t$$.

---

### Part 7 — The Backward Equation with a Terminal Condition

An option specifies a payoff at a fixed *future* time $$T$$, not a starting profile at time 0. Let $$B_t$$ be a one-dimensional Brownian motion with parameters $$m, \sigma^2$$, and for $$t < T$$ let

$$F(t,x) = E[f(B_T) \mid B_t = x]$$

be the expected payoff given that the process is at $$x$$ at the earlier time $$t$$.

**Step 1 — reduce to $$\phi$$.** By the Markov property and stationarity, starting at $$x$$ at time $$t$$ and running until $$T$$ is the same as starting at $$x$$ at time 0 and running for the remaining time $$T - t$$:

$$F(t,x) = E^x[f(B_{T-t})] = \phi(T - t, x).$$

**Step 2 — differentiate with the chain rule.** The time variable enters through $$T - t$$, whose derivative with respect to $$t$$ is $$-1$$:

$$\partial_t F(t,x) = -(\partial_t\phi)(T - t, x) = -L_x\phi(T - t, x) = -L_x F(t,x).$$

<div class="result-box" markdown="1">
**Backward heat equation:** $$F(t,x) = E[f(B_T) \mid B_t = x]$$ satisfies, for $$t < T$$,

$$\partial_t F(t,x) = -L_xF(t,x),$$

with **terminal condition** $$F(T,x) = f(x)$$.
</div>

The minus sign reflects that the equation is solved backwards from the known values at time $$T$$: as $$t$$ increases towards $$T$$, the remaining time decreases.

<div class="example-block" markdown="1">
<div class="ex-title">Worked example — \(F(t,x) = E[B_T^2 \mid B_t = x]\) (based on Exercise 2.9) <span class="ex-pill pill-ex">Example</span></div>

**Setup:** standard Brownian motion ($$m = 0$$, $$\sigma^2 = 1$$, so $$L = \tfrac12\partial_{xx}$$), payoff $$f(x) = x^2$$.

**Step 1 — compute $$F$$ directly.** Given $$B_t = x$$, write $$B_T = x + (B_T - B_t)$$ with an independent $$N(0, T-t)$$ increment:

$$F(t,x) = E\bigl[(x + (B_T - B_t))^2\bigr] = x^2 + 2x\cdot 0 + (T - t) = x^2 + T - t.$$

**Step 2 — check the PDE.** $$\partial_t F = -1$$, and $$-L_xF = -\tfrac12\partial_{xx}(x^2 + T - t) = -\tfrac12\cdot 2 = -1$$. ✓

**Step 3 — check the terminal condition.** $$F(T,x) = x^2 = f(x)$$. ✓

**Result:** $$F(t,x) = x^2 + (T - t)$$ solves $$\partial_tF = -\tfrac12\partial_{xx}F$$ with $$F(T,x) = x^2$$.

<div class="ex-lesson"><strong>Core idea:</strong> Evaluated along the path, \(F(t, B_t) = B_t^2 + T - t = (B_t^2 - t) + T\) is a martingale (compare §2.6). This is no accident: \(F(t,B_t) = E[f(B_T) \mid \mathcal{F}_t]\) is always a martingale by the tower property, and the backward equation is exactly the condition that makes it one. Chapter 3 makes this precise with Itô's formula.</div>
</div>

---

### Part 8 — Kolmogorov Forward and Backward Equations

In $$d$$ dimensions the transition density satisfies both

$$\partial_t\,p_t(x,y) = L_x\,p_t(x,y) \ \ \text{(backward)}, \qquad \partial_t\,p_t(x,y) = L^*_y\,p_t(x,y) \ \ \text{(forward)},$$

where $$L^*f(y) = -m\cdot\nabla f(y) + \tfrac12\sum_{j,k}\Gamma_{jk}\,\partial_{jk}f(y)$$: running the process backwards keeps the covariance matrix and reverses the drift. The names come from the two ways of splitting a time interval in the Chapman–Kolmogorov equation:

$$
\begin{aligned}
p_{t+\Delta t}(x,y) &= \int p_{\Delta t}(x,z)\,p_t(z,y)\,dz && \text{(short step first: backward)}, \\
p_{t+\Delta t}(x,y) &= \int p_t(x,z)\,p_{\Delta t}(z,y)\,dz && \text{(short step last: forward)}.
\end{aligned}
$$

| | Backward equation | Forward equation |
|---|---|---|
| **Other names** | Kolmogorov backward equation | Kolmogorov forward equation, Fokker–Planck equation |
| **Operator** | $$L = m\cdot\nabla + \tfrac12\sum\Gamma_{jk}\partial_{jk}$$ | $$L^* = -m\cdot\nabla + \tfrac12\sum\Gamma_{jk}\partial_{jk}$$ |
| **Acts on** | The starting point $$x$$ | The end point $$y$$ |
| **Natural unknown** | Expected values $$\phi(t,x) = E^x[f(B_t)]$$ | Densities $$f_t(y)$$ of the position at time $$t$$ |
| **Short time step taken** | At the beginning | At the end |
| **Used in this book** | Most of the time | Occasionally |

<div class="misconception-block">
  <div class="mc-header"><span class="mc-icon">⚠️</span><span class="mc-label"><b>Common Misconception</b></span></div>
  <div class="mc-wrong"><strong>Wrong:</strong> "The backward equation describes the process running backwards in time."</div>
  <div class="mc-correct"><strong>Correct:</strong> Both equations describe the same forward-running process. "Backward" refers to the variable being differentiated: the <em>initial</em> position \(x\) (how does the answer change if the start is moved?), as opposed to the <em>final</em> position \(y\). The separate statement \(\partial_t F = -L_x F\) with a terminal condition is solved backwards from time \(T\), but it too concerns the ordinary process.</div>
</div>

---

### Part 9 — How Chapter 2 Feeds Chapter 3

| Fact from this chapter | Where it is used next |
|---|---|
| $$\lvert \Delta B \rvert \approx \sqrt{\Delta t}$$; paths are nowhere differentiable (§2.6) | $$\int f\,dB$$ cannot be defined path by path as an ordinary integral; a new integral is needed |
| $$B_t$$ and $$B_t^2 - t$$ are martingales (§2.6) | The stochastic integral is constructed to be a martingale, as in §1.6 of Chapter 1 |
| $$\langle B \rangle_t = t$$, i.e. $$(dB_t)^2 = dt$$ (§2.8) | The second-order correction term in Itô's formula |
| $$\langle B^i, B^k \rangle_t = \Gamma_{ik}t$$ (§2.9) | The multidimensional Itô formula and the product rule |
| Generator $$L = m\,\partial_x + \tfrac{\sigma^2}{2}\partial_{xx}$$ (§2.10) | Itô's formula reads $$df(B_t) = Lf(B_t)\,dt + (\text{martingale part})$$; diffusions have generators with variable coefficients |
| Strong Markov property and reflection principle (§2.7) | Hitting-time and barrier computations |

---

### Term Glossary

<div class="glossary-entry">
<div class="gterm">Transition density \(p_t(x,y)\) <span class="gcat cat-defn">Definition</span></div>
The probability density of \(B_t\) at \(y\) given \(B_0 = x\). For Brownian motion with drift \(m\) and variance \(\sigma^2\) it is the \(N(x + mt, \sigma^2 t)\) density evaluated at \(y\). Also called the heat kernel or propagator.
</div>

<div class="glossary-entry">
<div class="gterm">Chapman–Kolmogorov equation <span class="gcat cat-thm">Theorem</span></div>
\(p_{s+t}(x,y) = \int p_s(x,z)\,p_t(z,y)\,dz\): to go from \(x\) to \(y\) in time \(s+t\), pass through some intermediate point \(z\) at time \(s\). A direct expression of the Markov property.
</div>

<div class="glossary-entry">
<div class="gterm">Heat equation <span class="gcat cat-defn">Definition</span></div>
\(\partial_t p = \tfrac{\sigma^2}{2}\partial_{xx}p\), satisfied by the density of driftless Brownian motion with variance \(\sigma^2\). With drift, a first-order term \(-m\,\partial_x p\) is added.
</div>

<div class="glossary-entry">
<div class="gterm">Binomial approximation <span class="gcat cat-defn">Definition</span></div>
Replacing Brownian motion over a short time \(\Delta t\) by a step of \(\pm\sqrt{\Delta t}\) with probability one half each (times \(\sigma\), plus \(m\,\Delta t\), in general). A heuristic device for deriving PDEs.
</div>

<div class="glossary-entry">
<div class="gterm">Delta function \(\delta_x\) <span class="gcat cat-notn">Notation</span></div>
The "density" of a unit point mass at \(x\): zero away from \(x\), integral equal to one. The initial condition for a process started exactly at \(x\).
</div>

<div class="glossary-entry">
<div class="gterm">Generator \(L\) <span class="gcat cat-defn">Definition</span></div>
\(Lf(x) = \lim_{t\to0}\,(E^x[f(X_t)] - f(x))/t\), the initial rate of change of expected values. For Brownian motion: \(Lf = m\cdot\nabla f + \tfrac12\sum_{j,k}\Gamma_{jk}\partial_{jk}f\); for standard Brownian motion, half the Laplacian.
</div>

<div class="glossary-entry">
<div class="gterm">Adjoint operator \(L^*\) <span class="gcat cat-defn">Definition</span></div>
The operator with \((L^*f, g) = (f, Lg)\) in \(L^2(\mathbb{R})\). For Brownian motion it has the same second-order part as \(L\) and the opposite sign of drift. It governs the forward evolution of densities.
</div>

<div class="glossary-entry">
<div class="gterm">Kolmogorov backward equation <span class="gcat cat-thm">Theorem</span></div>
\(\partial_t\phi = L_x\phi\) for \(\phi(t,x) = E^x[f(B_t)]\), with \(\phi(0,x) = f(x)\). In terminal-value form: \(F(t,x) = E[f(B_T) \mid B_t = x]\) satisfies \(\partial_t F = -L_x F\) with \(F(T,x) = f(x)\).
</div>

<div class="glossary-entry">
<div class="gterm">Kolmogorov forward (Fokker–Planck) equation <span class="gcat cat-thm">Theorem</span></div>
\(\partial_t p_t(x,y) = L^*_y\,p_t(x,y)\): the evolution of the density in the end-point variable \(y\).
</div>

<div class="ref-tags">
<span class="ref-tag">Lawler, Stochastic Calculus: An Introduction with Applications, Chapter 2 (§2.1–§2.10)</span>
<span class="ref-tag">Figures: original simulations</span>
<span class="ref-tag">Blocks marked "Supplementary" are additions not taken from the book</span>
</div>

  </div>
</div>
