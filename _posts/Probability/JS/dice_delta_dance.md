# Dice Delta Dance

## Question

Answer each of the following:

1. You roll two fair six-sided dice. What is the expected absolute difference between the two results?
2. $X$ and $Y$ are the results of two independent rolls of a fair 30-sided die numbered 1 through 30. Determine $\mathbb E|X-Y|$.

Assume the two rolls are independent in both parts.

## Hint

1. **Six-sided dice:** Let $D=|X-Y|$. For each value $d$, how many of the 36 ordered outcomes have $|X-Y|=d$?
2. **General $n$-sided dice:** For $d\ge1$, count the pairs with $Y=X+d$, then double for $X=Y+d$.
3. **Sum the series:** Compute $\sum d\,P(D=d)$ using the formulas for $\sum d$ and $\sum d^2$, then substitute $n=6$ and $n=30$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

For an $n$-sided die,

$$
\boxed{\mathbb E|X-Y|=\frac{n^2-1}{3n}}.
$$

| Part | $n$ | Answer |
|---|---:|---:|
| 1 | 6 | $\frac{35}{18}\approx1.94$ |
| 2 | 30 | $\frac{899}{90}\approx9.99$ |

### 1. Tabulate the six-sided case

| $d$ | Outcomes with $\lvert X-Y\rvert=d$ | $d\times$ count |
|---:|---:|---:|
| 0 | 6 | 0 |
| 1 | 10 | 10 |
| 2 | 8 | 16 |
| 3 | 6 | 18 |
| 4 | 4 | 16 |
| 5 | 2 | 10 |
| Total | 36 | 70 |

Therefore,

$$
\mathbb E|X-Y|=\frac{70}{36}=\boxed{\frac{35}{18}\approx1.94}.
$$

### 2. Count the pairs for an n-sided die

For $d\ge1$, the pairs with $Y=X+d$ are $X=1,\ldots,n-d$, so there are $n-d$ of them. The pairs with $X=Y+d$ give another $n-d$. Hence

$$
P(|X-Y|=d)=\frac{2(n-d)}{n^2},\qquad d=1,\ldots,n-1.
$$

For $n=6$ this gives counts $10,8,6,4,2$, matching the table.

### 3. Sum the series

$$
\begin{aligned}
\mathbb E|X-Y|
&=\frac2{n^2}\sum_{d=1}^{n-1}d(n-d)
=\frac2{n^2}\left[n\cdot\frac{(n-1)n}2-\frac{(n-1)n(2n-1)}6\right]\\[4pt]
&=\frac{2(n-1)}n\cdot\frac{3n-(2n-1)}6
=\frac{(n-1)(n+1)}{3n}
=\frac{n^2-1}{3n}.
\end{aligned}
$$

### 4. Apply the formula to both parts

For $n=6$:

$$
\frac{36-1}{18}=\frac{35}{18}\approx1.94,
$$

which agrees with the table. For $n=30$:

$$
\mathbb E|X-Y|=\frac{900-1}{90}=\boxed{\frac{899}{90}\approx9.99}.
$$

### 5. Interpret the result

For large $n$, the answer is close to $\frac n3$. This matches the continuous version: for two independent uniform points on an interval of length $L$, the expected distance between them is $\frac L3$.

</details>
