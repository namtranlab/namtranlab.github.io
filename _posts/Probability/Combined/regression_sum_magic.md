# Regression Sum Magic

## Question

Random variables $X$ and $Y$ have $\mathbb E[X]=6$, $\operatorname{Var}(X)=2$, $\mathbb E[Y]=8$, $\operatorname{Var}(Y)=10$ and $\operatorname{Cov}(X,Y)=0$. Fit the simple linear regression $Y=aX+b$ by least squares. Find $a+b$.

Assume the population (theoretical) least-squares line, which minimizes $\mathbb E[(Y-aX-b)^2]$.

**Variant (Squarepoint Capital):** Fit $y=\beta_0+\beta_1x$ by least squares to $(-2,0),(-1,0),(0,1),(1,1),(2,3)$. What is $\beta_0+\beta_1$, and what is the usual unbiased estimate of the error variance $\sigma^2$? (Two Squarepoint questions ask for these.)

**Variant (Belvedere Trading):** Find the least-squares line through $(0,4)$, $(2,4)$ and $(2,6)$.

Asked at: Optiver, Squarepoint Capital, Belvedere Trading.
Difficulty: Medium (main question easy, new-firm variants medium).

## Hint

1. Recall the formulas for the least-squares slope and intercept in terms of means, variance and covariance.
2. What is the slope when the covariance is zero?
3. The fitted line always passes through the point of means. Use this to find $b$.
4. **Variants:** Use $\beta_1=\frac{\sum(x-\bar x)(y-\bar y)}{\sum(x-\bar x)^2}$ and $\beta_0=\bar y-\beta_1\bar x$. The unbiased error variance divides the residual sum of squares by $n-2$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Reminder: the least-squares line

Minimizing $\mathbb E[(Y-aX-b)^2]$ gives

$$
\boxed{a=\frac{\operatorname{Cov}(X,Y)}{\operatorname{Var}(X)},\qquad b=\mathbb E[Y]-a\,\mathbb E[X]}.
$$

### 2. Compute the slope

$$
a=\frac02=0.
$$

### 3. Compute the intercept

$$
b=8-0\times6=8.
$$

### 4. State the answer

$$
a+b=\boxed{8}.
$$

### 5. Interpret the result

With zero covariance, $X$ carries no linear information about $Y$, so the best linear prediction of $Y$ is just its mean, 8. The variances of $X$ and $Y$ do not enter the answer at all; they are there to distract.

### 6. Variants: fitting lines to data

**Five points.** $\bar x=0$, $\bar y=1$, $\sum x(y-\bar y)=7$ and $\sum x^2=10$, so $\beta_1=0.7$ and $\beta_0=1$: $\beta_0+\beta_1=\boxed{1.7}$. The residuals $0.4,-0.3,0,-0.7,0.6$ have squares adding to 1.1, so $\hat\sigma^2=\frac{1.1}{5-2}=\boxed{\frac{11}{30}}\approx0.37$.

**Three points.** $\bar x=\frac43$, $\bar y=\frac{14}3$, slope $\frac{4/3}{8/3}=\frac12$, intercept $\frac{14}3-\frac12\cdot\frac43=4$: $\boxed{y=4+\frac x2}$. The line passes through $(0,4)$ and the midpoint $(2,5)$ of the two points at $x=2$, as it must.

</details>
