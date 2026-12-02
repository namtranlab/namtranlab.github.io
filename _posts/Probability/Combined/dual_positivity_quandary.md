# Dual Positivity Quandary

## Question

Answer each of the following:

1. $X$ and $Y$ are independent standard normals. Find $P(X>0\text{ and }X+Y>0)$. (Goldman Sachs, Squarepoint Capital)
2. $X$ and $Y$ are independent standard normals. Find $P(Y>4X)$. (Five Rings, Hudson River Trading, Squarepoint Capital)
3. $X$, $Y$, $Z$ are independent with distribution $N(12,12)$. Find $P(X-Y>Z)$. (Five Rings)
4. $X$ is normal with mean 50 and variance 4. Find $P(X>54)$. (DRW)

Assume $N(\mu,\sigma^2)$ has mean $\mu$ and variance $\sigma^2$.

Difficulty: Medium (part 1 medium, part 2 easy, part 3 medium, part 4 easy).

## Hint

1. **Rotational symmetry:** The pair $(X,Y)$ of independent standard normals is rotation invariant, so the probability of a wedge through the origin is its angle divided by $360^\circ$.
2. **Half-planes:** A condition like $Y>4X$ is a half-plane through the origin.
3. **Linear combinations:** $X-Y-Z$ is normal. Find its mean and variance, then standardize.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. $X>0$ and $X+Y>0$ | $\frac38$ |
| 2. $Y>4X$ | $\frac12$ |
| 3. $X-Y>Z$ | $\approx2.28\%$ |
| 4. $X>54$ | $\approx2.28\%$ |

### 1. Wedges for a symmetric pair

The density of $(X,Y)$ depends only on the distance from the origin, so any wedge with its tip at the origin has probability equal to its angle over $360^\circ$.

### 2. Part 1

$X>0$ is the right half-plane, and $X+Y>0$ is the half-plane above the line $Y=-X$. Their intersection is a wedge from angle $-45^\circ$ to $90^\circ$, which is $135^\circ$:

$$
P=\frac{135}{360}=\boxed{\frac38}.
$$

A simulation gives about 0.374.

### 3. Part 2

$Y>4X$ is a half-plane through the origin, so $P=\boxed{\frac12}$, whatever the slope.

### 4. Parts 3 and 4

$X-Y-Z$ is normal with mean $12-12-12=-12$ and variance $3\times12=36$, so

$$
P(X-Y-Z>0)=P\left(Z_0>\frac{12}6\right)=P(Z_0>2)\approx\boxed{2.28\%},
$$

where $Z_0$ is standard normal. In part 4, $54$ is $\frac{54-50}2=2$ standard deviations above the mean, giving the same $\boxed{2.28\%}$.

</details>
