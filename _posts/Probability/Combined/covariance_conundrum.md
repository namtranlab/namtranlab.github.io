# Covariance Conundrum

## Question

Answer each of the following:

1. Random variables $X$ and $Y$ have standard deviations $\sigma_X=4$, $\sigma_Y=7$ and $\sigma_{X+Y}=11$. Determine the correlation $\rho(X,Y)$.
2. A pizza restaurant has 25 workers who make pizzas independently. The number of pizzas each worker makes in a day has standard deviation 60. What is the standard deviation of the restaurant’s total daily output?

Assume all variances are finite. In part 2, the workers’ outputs are independent.

Asked at: Citadel.
Difficulty: Easy (part 1 easy, part 2 easy).

## Hint

1. **Variance of a sum:** Write $\operatorname{Var}(X+Y)$ in terms of $\operatorname{Var}(X)$, $\operatorname{Var}(Y)$ and the covariance. Express the covariance using $\rho$.
2. **Correlation:** Substitute the given values and solve for $\rho$. What does the answer say about how $X$ and $Y$ are related?
3. **Pizza:** For independent variables, which quantities add: standard deviations or variances?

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

</details>
