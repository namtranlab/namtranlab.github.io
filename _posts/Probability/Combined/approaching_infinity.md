# Limits and Approximations

## Question

Answer each of the following:

1. What is the limit of $\left(1+\frac1n\right)^n$ as $n\to\infty$? (Squarepoint Capital)
2. An investment of 100 earns 1% interest compounded daily. To the nearest dollar, what is it worth after 15 days, and after 100 days? (Five Rings)
3. How can you quickly approximate $\sqrt{110}$ by hand? (Belvedere Trading)
4. Can an irrational number raised to an irrational power be rational? (Squarepoint Capital)

Assume in part 2 that the investment is multiplied by 1.01 each day.

Difficulty: Medium (part 1 easy, part 2 easy, part 3 easy, part 4 medium).

## Hint

1. **Limit:** This is one of the standard definitions of a famous constant.
2. **Compounding:** Use $(1.01)^n\approx e^{n\ln1.01}$, with $\ln1.01\approx0.00995$.
3. **Square root:** Start from $\sqrt{100}=10$ and use the tangent line, or one step of Newton’s method.
4. **Irrational powers:** Consider $\sqrt2^{\sqrt2}$. Whether it is rational or not, you can finish the argument.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---|
| 1. Limit | $e\approx2.718$ |
| 2. Compounding | $116$ after 15 days, $270$ after 100 days |
| 3. $\sqrt{110}$ | $\approx10.5$, refined to $10.488$ |
| 4. Irrational power | yes |

### 1. The limit

$\left(1+\frac1n\right)^n\to\boxed{e}$; taking logarithms, $n\ln\left(1+\frac1n\right)\to1$.

### 2. Compounding

$100\times1.01^{15}\approx100e^{0.149}\approx\boxed{116}$ and $100\times1.01^{100}\approx100e^{0.995}\approx\boxed{270}$.

### 3. The square root

The tangent line at 100 gives $\sqrt{110}\approx10+\frac{10}{2\cdot10}=10.5$. One Newton step improves it: $\frac12\left(10.5+\frac{110}{10.5}\right)\approx\boxed{10.488}$, against the true $10.4881$.

### 4. Irrational to an irrational power

Let $a=\sqrt2^{\sqrt2}$. If $a$ is rational, we are done. If not, then $a^{\sqrt2}=\sqrt2^{\sqrt2\cdot\sqrt2}=\sqrt2^2=2$ is rational, with irrational base $a$ and exponent $\sqrt2$. Either way, $\boxed{\text{yes}}$. (In fact $\sqrt2^{\sqrt2}$ is irrational, but the proof does not need that.)

</details>
