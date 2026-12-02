# Covariance Conundrum

## Question

Answer each of the following:

1. Random variables $X$ and $Y$ have standard deviations $\sigma_X=4$, $\sigma_Y=7$ and $\sigma_{X+Y}=11$. Determine the correlation $\rho(X,Y)$.
2. A pizza restaurant has 25 workers who make pizzas independently. The number of pizzas each worker makes in a day has standard deviation 60. What is the standard deviation of the restaurant’s total daily output?

Assume all variances are finite. In part 2, the workers’ outputs are independent.

**Variant (Five Rings, Transmarket Group):** $X$ and $Y$ have correlation 1 and $\sigma_Y<\sigma_X$. Find the correlation between $X+Y$ and $X-Y$.

**Variant (Transmarket Group):** $\operatorname{Var}(X)=9$, $\operatorname{Var}(Y)=16$ and $\rho(X,Y)=-\frac38$. Find the standard deviation of $X+Y$.

**Variant (Akuna Capital):** $\operatorname{Var}(X_1)=24$ and $\operatorname{Var}(X_2)=6$ (the means are $-3$ and 7). What is the largest possible $\operatorname{Cov}(X_1,X_2)$?

**Variant (Five Rings):** $X$ and $Y$ have standard deviations 1 and 3, and $X+Y$ has standard deviation 4. Find their correlation.

**Variant (Transmarket Group):** $X$ and $Y$ both have variance 16. Find $\operatorname{Corr}(X+Y,X-Y)$.

**Variant (Squarepoint Capital):** A fair die is rolled $n$ times. Let $X$ count the 1s and $Y$ the 5s. Find $\operatorname{Corr}(X,Y)$.

Asked at: Citadel, Five Rings, Transmarket Group, Akuna Capital, Squarepoint Capital.
Difficulty: Medium (part 1 easy, part 2 easy, new-firm variants medium).

## Hint

1. **Variance of a sum:** Write $\operatorname{Var}(X+Y)$ in terms of $\operatorname{Var}(X)$, $\operatorname{Var}(Y)$ and the covariance. Express the covariance using $\rho$.
2. **Correlation:** Substitute the given values and solve for $\rho$. What does the answer say about how $X$ and $Y$ are related?
3. **Pizza:** For independent variables, which quantities add: standard deviations or variances?
4. **Variants:** Use $\operatorname{Cov}(X+Y,X-Y)=\operatorname{Var}X-\operatorname{Var}Y$, the variance-of-a-sum formula, and $|\operatorname{Cov}|\le\sigma_X\sigma_Y$. For the dice counts, write each count as a sum of per-roll indicators.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Correlation | $\rho=1$ |
| 2. Standard deviation of total output | $300$ |

### 1. Reminder: the variance of a sum

For any two random variables with finite variances,

$$
\boxed{\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)+2\rho\,\sigma_X\sigma_Y},
$$

since $\operatorname{Cov}(X,Y)=\rho\,\sigma_X\sigma_Y$.

### 2. Solve for the correlation

Substituting the values,

$$
11^2=4^2+7^2+2\rho\times4\times7\quad\Longrightarrow\quad121=65+56\rho\quad\Longrightarrow\quad\rho=\boxed{1}.
$$

### 3. Interpret part 1

$\sigma_{X+Y}=11=4+7=\sigma_X+\sigma_Y$. Standard deviations add exactly only when the variables are perfectly positively correlated, so $Y$ is an increasing linear function of $X$ (plus a constant), namely $Y=\frac74X+c$.

### 4. Solve part 2

The 25 outputs are independent, so their covariances are zero and the variances add:

$$
\operatorname{Var}(\text{total})=25\times60^2,\qquad \sigma_{\text{total}}=\sqrt{25}\times60=\boxed{300}.
$$

### 5. Why standard deviations do not simply add

Adding standard deviations, $25\times60=1500$, would be correct only if all workers rose and fell together, the perfectly correlated case of part 1. Independent fluctuations partly cancel, so the total spread grows like $\sqrt n$ rather than $n$.

### 6. Variants: six correlation questions

- **Correlation 1:** $Y=aX+b$ with $0<a<1$, so $X+Y$ and $X-Y$ are both increasing functions of $X$: correlation $\boxed{1}$.
- **Negative correlation:** $9+16+2\left(-\frac38\right)(3)(4)=16$, so the standard deviation is $\boxed{4}$.
- **Largest covariance:** $\sqrt{24\times6}=\boxed{12}$, reached when the variables are perfectly correlated; the means do not matter.
- **Standard deviations 1, 3, 4:** $16=1+9+2\rho\cdot3$ gives $\rho=\boxed{1}$, as in part 1.
- **Equal variances:** $\operatorname{Cov}(X+Y,X-Y)=16-16=0$, so the correlation is $\boxed{0}$.
- **Dice counts:** on one roll, the indicators of “1” and “5” have covariance $0-\frac1{36}$; summed over $n$ rolls, $\operatorname{Cov}(X,Y)=-\frac n{36}$ and $\operatorname{Var}X=\operatorname{Var}Y=\frac{5n}{36}$, so $\operatorname{Corr}=\boxed{-\frac15}$.

</details>
