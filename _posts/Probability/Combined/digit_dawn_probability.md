# Digit Dawn Probability

## Question

Answer each of the following:

1. Among the powers $2^n$, what fraction have leading digit 1? (Akuna Capital)
2. How many digits does $99^{99}$ have? (Five Rings, Worldquant)

Assume in part 1 that “probability” means the long-run fraction of $n=1,2,3,\ldots$

Difficulty: Medium (part 1 medium, part 2 easy).

## Hint

1. **Number of digits:** A positive integer $x$ has $\lfloor\log_{10}x\rfloor+1$ digits. Compute $99\log_{10}99$.
2. **Leading digit:** $2^n$ starts with 1 exactly when the fractional part of $n\log_{10}2$ lies in $[0,\log_{10}2)$.
3. **Equidistribution:** Since $\log_{10}2$ is irrational, the fractional parts of $n\log_{10}2$ spread evenly over $[0,1)$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Leading digit 1 | $\log_{10}2\approx30.1\%$ |
| 2. Digits of $99^{99}$ | $198$ |

### 1. Logarithms count digits

$x$ has $\lfloor\log_{10}x\rfloor+1$ digits, and its leading digit is determined by the fractional part of $\log_{10}x$: the leading digit is 1 exactly when that fractional part is below $\log_{10}2$.

### 2. Digits of 99 to the 99

$\log_{10}99=2+\log_{10}0.99\approx2-0.00436=1.99564$, so $99\log_{10}99\approx197.57$ and $99^{99}$ has $\boxed{198}$ digits.

### 3. Leading digit of powers of 2

$\log_{10}2^n=n\log_{10}2$. Because $\log_{10}2$ is irrational, the fractional parts of $n\log_{10}2$ are equidistributed in $[0,1)$, so the fraction of $n$ with leading digit 1 is

$$
\boxed{\log_{10}2\approx0.301}.
$$

### 4. Interpret the result

This is Benford’s law: in many growing quantities, the leading digit $d$ appears with frequency $\log_{10}\left(1+\frac1d\right)$, so 1 leads about 30% of the time and 9 only about 5%.

</details>
