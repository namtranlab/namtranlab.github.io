# High Rollers Expectation

## Question

$X$ and $Y$ are identically distributed normal random variables. What is the expected value of $X$ given that $X$ is larger than $Y$?

Assume $X$ and $Y$ are independent, each $N(\mu,\sigma^2)$ with $\sigma>0$.

Asked at: Citadel.
Difficulty: Hard.

## Hint

1. Write $X$ as $\frac{X+Y}2+\frac{X-Y}2$.
2. For independent normals with equal variance, are $X+Y$ and $X-Y$ independent? Check their covariance.
3. Conditioning on $X>Y$ only involves $X-Y$. Find $\mathbb E[X-Y\mid X-Y>0]$ using the mean absolute value of a centered normal.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

Let $S=X+Y$ and $D=X-Y$, so $X=\frac S2+\frac D2$.

### 1. Show that S and D are independent

$S$ and $D$ are jointly normal, and

$$
\operatorname{Cov}(S,D)=\operatorname{Var}(X)-\operatorname{Var}(Y)=0.
$$

Uncorrelated jointly normal variables are independent. So conditioning on $D>0$ does not change $S$: $\mathbb E[S\mid D>0]=2\mu$.

### 2. Find the conditional mean of D

$D\sim N(0,2\sigma^2)$ is symmetric, so

$$
\mathbb E[D\mid D>0]=\mathbb E|D|=\sqrt2\sigma\sqrt{\frac2\pi}=\frac{2\sigma}{\sqrt\pi}.
$$

### 3. Combine

$$
\mathbb E[X\mid X>Y]=\frac{2\mu}2+\frac12\cdot\frac{2\sigma}{\sqrt\pi}=\boxed{\mu+\frac\sigma{\sqrt\pi}\approx\mu+0.564\,\sigma}.
$$

A simulation with standard normals gives about 0.562, against $\frac1{\sqrt\pi}\approx0.564$.

### 4. Interpret the result

$\mathbb E[X\mid X>Y]$ is the expected value of the larger of two independent draws, $\mathbb E[\max(X,Y)]$, because $X$ is the larger when $X>Y$ and the two cases are symmetric. Knowing that $X$ won the comparison lifts its expectation by about 0.56 standard deviations.

</details>
