# Power Surprise

## Question

Given the function $f(x)=x^x$, find its derivative with respect to $x$.

Assume $x>0$, so that $x^x$ is defined as $e^{x\ln x}$.

Asked at: Jane Street.
Difficulty: Easy.

## Hint

1. Neither the power rule (fixed exponent) nor the exponential rule (fixed base) applies directly, because both the base and the exponent vary.
2. Rewrite $x^x$ as $e^{x\ln x}$, or take logarithms of $y=x^x$ before differentiating.
3. Differentiate $x\ln x$ with the product rule, then apply the chain rule.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Rewrite with the exponential function

For $x>0$,

$$
x^x=e^{x\ln x}.
$$

### 2. Differentiate the exponent

By the product rule,

$$
\frac d{dx}(x\ln x)=1\cdot\ln x+x\cdot\frac1x=\ln x+1.
$$

### 3. Apply the chain rule

$$
f'(x)=e^{x\ln x}\cdot(\ln x+1)=\boxed{x^x(\ln x+1)}.
$$

### 4. Check with logarithmic differentiation

Let $y=x^x$. Then $\ln y=x\ln x$. Differentiating both sides,

$$
\frac{y'}y=\ln x+1\quad\Longrightarrow\quad y'=x^x(\ln x+1).
$$

### 5. Why the usual rules each give half the answer

Treating the exponent as fixed gives the power rule result $x\cdot x^{x-1}=x^x$. Treating the base as fixed gives the exponential rule result $x^x\ln x$. Each is wrong alone, but their **sum** is the correct derivative:

$$
x^x+x^x\ln x=x^x(\ln x+1).
$$

This is the multivariable chain rule at work: $x$ appears in two places, and the derivative adds the contribution from each.

### 6. Interpret the result

The derivative is zero when $\ln x=-1$, that is, at $x=\frac1e$. This is where $x^x$ reaches its minimum value, $e^{-1/e}\approx0.692$.

</details>
