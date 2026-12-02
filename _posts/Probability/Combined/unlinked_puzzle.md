# Uncorrelated Not Independent

## Question

If two random variables are uncorrelated, must they be independent? Give a counterexample.

Assume both variables have finite variance, so correlation is defined.

Asked at: Citadel.
Difficulty: Medium.

## Hint

1. Correlation measures only **linear** dependence. Look for a pair where one variable is a function of the other, but not a linear one.
2. Try a symmetric variable $X$ and $Y=X^2$. Compute $\operatorname{Cov}(X,Y)$.
3. Show dependence by finding events whose joint probability is not the product of their probabilities.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. State the answer

$$
\boxed{\text{No: uncorrelated does not imply independent}}.
$$

### 2. Build the counterexample

Let $X$ take the values $-1$, $0$ and $1$ with probability $\frac13$ each, and let $Y=X^2$.

### 3. Show they are uncorrelated

$\mathbb E[X]=0$ and $\mathbb E[XY]=\mathbb E[X^3]=\frac{-1+0+1}3=0$, so

$$
\operatorname{Cov}(X,Y)=\mathbb E[XY]-\mathbb E[X]\mathbb E[Y]=0.
$$

### 4. Show they are dependent

$Y$ is completely determined by $X$. For example,

$$
P(X=0,Y=1)=0,\qquad\text{but}\qquad P(X=0)P(Y=1)=\frac13\times\frac23=\frac29\ne0.
$$

### 5. Interpret the result

Correlation detects only linear relationships. Here the relationship is a perfect parabola, but its upward and downward halves cancel in the covariance. The same happens with $X\sim N(0,1)$ and $Y=X^2$. The implication does hold in one important case: if $X$ and $Y$ are **jointly normal**, uncorrelated does imply independent.

</details>
