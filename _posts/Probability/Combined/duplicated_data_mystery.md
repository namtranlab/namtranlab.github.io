# Duplicated Data Mystery

## Question

Answer each of the following about ordinary least squares with an intercept:

1. A regression has $R^2=0.56$. If every data point is duplicated and the regression is rerun, what is the new $R^2$? Answer $-1$ if it cannot be determined. (Squarepoint Capital, Two Sigma)
2. A regression has $R^2=0.48$. If every value in every data point is doubled, for example $(2,5)$ becomes $(4,10)$, what is the new $R^2$? (Squarepoint Capital)
3. Regressing $y$ on $x_1$ alone gives $R^2=0.05$, and on $x_2$ alone also $0.05$. What is the smallest upper bound on $R^2$ for regressing $y$ on both $x_1$ and $x_2$? (Squarepoint Capital)
4. In the same setting, what is the greatest lower bound on $R^2$ for the regression on both? (Squarepoint Capital, Two Sigma)

Assume all variables have non-zero variance.

Difficulty: Hard (part 1 medium, part 2 easy, part 3 hard, part 4 medium).

## Hint

1. **Duplicating and scaling:** $R^2$ is a ratio of sums of squares. What happens to every sum of squares when each point appears twice, or when every value is doubled?
2. **Adding a predictor:** Can the fit get worse when you add a predictor? What if $x_2$ is just a copy of $x_1$?
3. **Upper bound:** Try $x_1=y+w$ and $x_2=y-w$ for a noise variable $w$ independent of $y$. What is $x_1+x_2$?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Duplicated data | $0.56$ |
| 2. Doubled values | $0.48$ |
| 3. Upper bound with two predictors | $1$ |
| 4. Lower bound with two predictors | $0.05$ |

### 1. Duplicating the data

Duplicating every point doubles every sum of squares, and the fitted line stays the same. $R^2=1-\frac{SSE}{SST}$ is a ratio, so it is unchanged: $\boxed{0.56}$.

### 2. Doubling every value

Doubling $x$ and $y$ scales the fit but not its quality: residuals and total deviations both double, so their squares grow by the same factor 4. $R^2$ is unchanged: $\boxed{0.48}$.

### 3. The lower bound

Adding a predictor can never increase the residual sum of squares, so $R^2\ge0.05$. It can stay at 0.05, for example when $x_2=x_1$. The greatest lower bound is $\boxed{0.05}$.

### 4. The upper bound

Let $y$ and $w$ be independent with $\operatorname{Var}(w)=19\operatorname{Var}(y)$, and set $x_1=y+w$, $x_2=y-w$. Each alone has squared correlation with $y$ equal to $\frac{\operatorname{Var}y}{\operatorname{Var}y+\operatorname{Var}w}=0.05$. But $x_1+x_2=2y$, so together they predict $y$ perfectly. The bound is $\boxed{1}$.

### 5. Interpret the result

Two weak predictors can be very strong together when their errors cancel. This is why individual $R^2$ values say little about a combined model.

</details>
