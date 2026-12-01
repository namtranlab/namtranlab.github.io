# Logarithmic Wonderland

## Question

Suppose $\ln X\sim N(0,1)$. Determine $\ln(\mathbb E X)$.

Assume $N(0,1)$ is the standard normal distribution, so $X$ is lognormal.

Asked at: Citadel.
Difficulty: Medium.

## Hint

1. Write $X=e^Z$ with $Z\sim N(0,1)$. What is $\mathbb E[e^Z]$?
2. Recall the moment generating function of a normal variable, or complete the square in the integral.
3. Take the logarithm. Why is the answer not $\mathbb E[\ln X]=0$?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Reminder: the normal moment generating function

For $Z\sim N(\mu,\sigma^2)$,

$$
\boxed{\mathbb E[e^{tZ}]=e^{\mu t+\sigma^2t^2/2}}.
$$

It follows from completing the square in the exponent of the normal density.

### 2. Compute the mean of X

With $X=e^Z$, $Z\sim N(0,1)$ and $t=1$,

$$
\mathbb E X=e^{0+1/2}=e^{1/2}.
$$

### 3. Take the logarithm

$$
\ln(\mathbb E X)=\boxed{\frac12}.
$$

### 4. Why the answer is not 0

$\mathbb E[\ln X]=\mathbb E[Z]=0$, but the logarithm of an average is not the average of the logarithm. Since $e^z$ is convex, Jensen’s inequality gives $\mathbb E[e^Z]>e^{\mathbb E Z}$, so $\ln\mathbb E X>0$. The gap is half the variance, $\frac{\sigma^2}2$, the same correction that appears in lognormal asset-price models.

</details>
