# Uniform Uncertainty

## Question

Answer each of the following:

1. $X$ is uniform on $(0,1)$. Find $\operatorname{Var}(X)$. (IMC)
2. $\operatorname{Var}(X)=25$ and $\mathbb E[X]=3$. Find $\mathbb E[X^2]$. (Five Rings)
3. A random permutation of $1,\ldots,1000$ has $Y$ fixed points and $X$ non-fixed points. Find $\operatorname{Var}(Y-X)$. (Worldquant)
4. The entries of a $2\times2$ matrix $A$ are independent Bernoulli$(0.5)$. Find $\mathbb E[\det(A-A^T)]$. (Worldquant)

Assume standard definitions.

Difficulty: Medium (part 1 easy, part 2 easy, part 3 medium, part 4 medium).

## Hint

1. **Variance formula:** $\operatorname{Var}(X)=\mathbb E[X^2]-(\mathbb E X)^2$.
2. **Fixed points:** $X=1000-Y$, so $Y-X$ is a linear function of $Y$. The number of fixed points has mean 1 and variance 1.
3. **Matrix:** Write out $A-A^T$. Its determinant depends only on $a_{12}-a_{21}$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Variance of a uniform | $\frac1{12}$ |
| 2. Second moment | $34$ |
| 3. Fixed minus moved | $4$ |
| 4. Expected determinant | $\frac12$ |

### 1. Uniform variance

$\mathbb E[X^2]=\int_0^1x^2\,dx=\frac13$ and $\mathbb E[X]=\frac12$, so $\operatorname{Var}(X)=\frac13-\frac14=\boxed{\frac1{12}}$.

### 2. Second moment

$\mathbb E[X^2]=\operatorname{Var}(X)+(\mathbb E X)^2=25+9=\boxed{34}$.

### 3. Fixed points

With indicators $I_i$ for “$i$ is fixed”, $\mathbb E[Y]=1$ and $\operatorname{Var}(Y)=n\cdot\frac1n\left(1-\frac1n\right)+n(n-1)\left(\frac1{n(n-1)}-\frac1{n^2}\right)=1$. Since $Y-X=2Y-1000$,

$$
\operatorname{Var}(Y-X)=4\operatorname{Var}(Y)=\boxed{4}.
$$

### 4. The antisymmetric matrix

$A-A^T=\begin{pmatrix}0&a_{12}-a_{21}\\a_{21}-a_{12}&0\end{pmatrix}$, whose determinant is $(a_{12}-a_{21})^2$. That is 1 when the two entries differ, probability $\frac12$, and 0 otherwise: $\boxed{\frac12}$.

</details>
