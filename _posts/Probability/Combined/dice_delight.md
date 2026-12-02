# Tuning a Die

## Question

A six-sided die has faces 1 through 6 with probabilities $\frac16$, $\frac15-x$, $\frac1{10}+2x$, $\frac15-x$, $\frac16$ and $\frac16$. Find the value of $x$ that maximizes the probability of a total of 7 when the die is rolled twice.

Assume the rolls are independent and all probabilities are non-negative, so $-\frac1{20}\le x\le\frac15$.

Asked at: Optiver.
Difficulty: Medium.

## Hint

1. Check that the probabilities add up to 1 for every $x$.
2. A total of 7 comes from the pairs $(1,6)$, $(2,5)$, $(3,4)$ and their reverses. Write $P(7)$ in terms of $x$.
3. $P(7)$ is a quadratic in $x$. Find its vertex and check that it lies in the allowed range.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

Write $p_1,\ldots,p_6$ for the face probabilities.

### 1. Check the probabilities

$$
\frac16+\left(\frac15-x\right)+\left(\frac1{10}+2x\right)+\left(\frac15-x\right)+\frac16+\frac16=\frac12+\frac12=1.
$$

### 2. Write the probability of a 7

$$
P(7)=2\left(p_1p_6+p_2p_5+p_3p_4\right)=2\left[\frac1{36}+\frac16\left(\frac15-x\right)+\left(\frac1{10}+2x\right)\left(\frac15-x\right)\right].
$$

### 3. Differentiate

$$
\frac{d}{dx}P(7)=2\left[-\frac16+2\left(\frac15-x\right)-\left(\frac1{10}+2x\right)\right]=2\left[\frac2{15}-4x\right].
$$

The second derivative is $-8<0$, so the quadratic has a maximum where the derivative is zero:

$$
x=\boxed{\frac1{30}}.
$$

This lies inside $\left[-\frac1{20},\frac15\right]$.

### 4. Compute the maximum

At $x=\frac1{30}$ the faces have probabilities $\frac16,\frac16,\frac16,\frac16,\frac16,\frac16$, a fair die, and

$$
P(7)=\frac16\approx16.67\%,
$$

compared with $\frac{73}{450}\approx16.22\%$ at $x=0$.

### 5. Interpret the result

The optimum makes the die fair. For a total of 7, each pair $(k,7-k)$ contributes $p_kp_{7-k}$, and with faces 2, 3 and 4 tied together by $x$, the products are balanced best when the probabilities are equal.

</details>
