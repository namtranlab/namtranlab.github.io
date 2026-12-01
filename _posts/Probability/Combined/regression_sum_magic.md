# Regression Sum Magic

## Question

Random variables $X$ and $Y$ have $\mathbb E[X]=6$, $\operatorname{Var}(X)=2$, $\mathbb E[Y]=8$, $\operatorname{Var}(Y)=10$ and $\operatorname{Cov}(X,Y)=0$. Fit the simple linear regression $Y=aX+b$ by least squares. Find $a+b$.

Assume the population (theoretical) least-squares line, which minimizes $\mathbb E[(Y-aX-b)^2]$.

Asked at: Optiver.
Difficulty: Easy.

## Hint

1. Recall the formulas for the least-squares slope and intercept in terms of means, variance and covariance.
2. What is the slope when the covariance is zero?
3. The fitted line always passes through the point of means. Use this to find $b$.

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

</details>
