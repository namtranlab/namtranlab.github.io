# Expected Absolute Difference

## Question

Find $\mathbb E|X-Y|$ in each case, where $X$ and $Y$ are independent:

1. $X$ and $Y$ are rolls of a fair six-sided die. (Jane Street)
2. $X$ and $Y$ are rolls of a fair 30-sided die numbered 1 to 30. (Jane Street, DRW)
3. $X\sim N(0,1)$ and $Y\sim N(0,4)$. (Citadel)
4. $X$ and $Y$ are uniform on $(3,4)$. (Citadel, DRW, Worldquant)

Assume $N(\mu,\sigma^2)$ has mean $\mu$ and variance $\sigma^2$.

Difficulty: Medium (part 1 easy, part 2 medium, part 3 medium, part 4 medium).

## Hint

1. **Dice:** For $d\ge1$, count the ordered pairs with $|X-Y|=d$, then sum $d\,P(|X-Y|=d)$ for a general $n$-sided die.
2. **Normals:** $Y-X$ is normal. Find its variance, then compute $\mathbb E|Z|$ for a centered normal.
3. **Uniforms:** Shift both variables to $(0,1)$. Use the unit square to find $P(|X-Y|>d)$, then the tail formula.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Six-sided dice | $\frac{35}{18}\approx1.94$ |
| 2. 30-sided dice | $\frac{899}{90}\approx9.99$ |
| 3. $N(0,1)$ and $N(0,4)$ | $\sqrt{\frac{10}\pi}\approx1.784$ |
| 4. Uniforms on $(3,4)$ | $\frac13$ |

### 1. Dice: the distribution of the gap

For an $n$-sided die and $d\ge1$, there are $n-d$ pairs with $Y=X+d$ and $n-d$ with $X=Y+d$:

$$
P(|X-Y|=d)=\frac{2(n-d)}{n^2}.
$$

### 2. Dice: the general formula

$$
\mathbb E|X-Y|=\frac2{n^2}\sum_{d=1}^{n-1}d(n-d)=\boxed{\frac{n^2-1}{3n}}.
$$

For $n=6$ this gives $\frac{35}{18}$, and for $n=30$ it gives $\frac{899}{90}$.

### 3. Normals: the difference

$Y-X$ is normal with mean 0 and variance $4+1=5$, since variances of independent variables add.

### 4. Normals: the mean absolute value

For $Z\sim N(0,\sigma^2)$, $\mathbb E|Z|=\sigma\sqrt{2/\pi}$, by integrating over the positive half and doubling. With $\sigma=\sqrt5$,

$$
\mathbb E|Y-X|=\sqrt5\sqrt{\frac2\pi}=\boxed{\sqrt{\frac{10}\pi}}.
$$

### 5. Uniforms

After shifting to $(0,1)$, the event $|X-Y|>d$ is two corner triangles of the unit square with total area $(1-d)^2$. By the tail formula,

$$
\mathbb E|X-Y|=\int_0^1(1-d)^2\,dd=\boxed{\frac13}.
$$

### 6. Interpret the result

The dice formula tends to $\frac n3$ as $n$ grows, which matches the continuous answer: two independent uniform points on an interval of length $L$ are on average $\frac L3$ apart. For normals, the mean gap is about 0.8 standard deviations of the difference.

</details>
