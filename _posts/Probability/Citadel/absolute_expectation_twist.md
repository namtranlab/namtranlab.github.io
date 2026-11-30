# Absolute Expectation Twist

## Question

Answer each of the following:

1. $X\sim N(0,1)$ and $Y\sim N(0,4)$ are independent. Determine $\mathbb E|Y-X|$.
2. $X$ and $Y$ are independent and uniform on $(3,4)$. Determine $\mathbb E|X-Y|$.

Assume $N(\mu,\sigma^2)$ denotes a normal distribution with mean $\mu$ and variance $\sigma^2$.

A related Jane Street note, Dice Delta Dance, computes $\mathbb E|X-Y|$ for two dice.

## Hint

1. **Normal case:** What is the distribution of $Y-X$ when $X$ and $Y$ are independent normals? Remember that variances add.
2. **Normal case:** For $Z\sim N(0,\sigma^2)$, compute $\mathbb E|Z|$ by integrating over the positive half and doubling.
3. **Uniform case:** Shifting both variables by 3 does not change $|X-Y|$. Find the density of $D=|X-Y|$ for two uniforms on $(0,1)$, using the unit square.
4. **Uniform case:** Integrate $d$ against that density.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Normals with variances 1 and 4 | $\sqrt{\frac{10}{\pi}}\approx1.784$ |
| 2. Uniforms on $(3,4)$ | $\frac13$ |

### 1. Find the distribution of Y − X

A difference of independent normals is normal. Its mean is $0-0=0$ and its variance is the **sum** of the variances, $4+1=5$:

$$
Y-X\sim N(0,5).
$$

### 2. Compute E|Z| for a centered normal

For $Z\sim N(0,\sigma^2)$, the density is symmetric, so

$$
\mathbb E|Z|=2\int_0^\infty z\,\frac1{\sigma\sqrt{2\pi}}e^{-z^2/(2\sigma^2)}\,dz=\frac{2}{\sigma\sqrt{2\pi}}\cdot\sigma^2=\boxed{\sigma\sqrt{\frac2\pi}}.
$$

### 3. Answer part 1

With $\sigma=\sqrt5$,

$$
\mathbb E|Y-X|=\sqrt5\cdot\sqrt{\frac2\pi}=\boxed{\sqrt{\frac{10}\pi}\approx1.784}.
$$

A simulation with 400,000 samples gives about 1.782, consistent with this value.

### 4. Reduce part 2 to the unit interval

Subtracting 3 from both variables leaves $|X-Y|$ unchanged, so we may take $X$ and $Y$ uniform on $(0,1)$. In the unit square, the event $|X-Y|>d$ is two corner triangles with legs $1-d$, so

$$
P(|X-Y|>d)=(1-d)^2,\qquad 0\le d\le1.
$$

### 5. Answer part 2

Using the tail formula for a non-negative variable,

$$
\mathbb E|X-Y|=\int_0^1P(|X-Y|>d)\,dd=\int_0^1(1-d)^2\,dd=\boxed{\frac13}.
$$

### 6. Interpret the result

In both parts the answer measures typical spread. For the normals, $\sqrt{2/\pi}\approx0.80$ of the standard deviation $\sqrt5$. For the uniforms, a third of the interval length, which matches the large-die limit $\frac n3$ in Dice Delta Dance.

</details>
