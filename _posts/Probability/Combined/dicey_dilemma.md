# Square or Product

## Question

Which pays more on average: rolling one fair six-sided die and receiving the square of the result, or rolling two fair six-sided dice and receiving the product of the results? By how much?

Asked at: Jane Street.
Difficulty: Easy.

## Hint

1. Let $X$ be the single roll. Compute $\mathbb E[X^2]$ using the sum of squares from 1 to 6.
2. Let $X$ and $Y$ be the two independent rolls. Use independence to compute $\mathbb E[XY]$.
3. Compare the two values. How is their difference related to the variance of one die?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Compute the expected square

For one fair die,

$$
\mathbb E[X^2]=\frac{1^2+2^2+\cdots+6^2}6=\frac{91}6\approx15.17.
$$

### 2. Compute the expected product

For independent rolls, the expectation of a product is the product of the expectations:

$$
\mathbb E[XY]=\mathbb E[X]\,\mathbb E[Y]=3.5\times3.5=\frac{49}4=12.25.
$$

### 3. Compare the options

$$
\mathbb E[X^2]-\mathbb E[XY]=\frac{91}6-\frac{49}4=\frac{182-147}{12}=\frac{35}{12}\approx2.92.
$$

Therefore, **squaring one die is better**:

$$
\boxed{\mathbb E[X^2]=\frac{91}6>\mathbb E[XY]=\frac{49}4,\text{ a gain of }\frac{35}{12}\approx2.92}.
$$

### 4. Explain the difference with variance

The difference is exactly the variance of one die:

$$
\mathbb E[X^2]-\bigl(\mathbb E[X]\bigr)^2=\operatorname{Var}(X)=\frac{35}{12}.
$$

Squaring uses the same number twice, so a large roll is rewarded twice. The product of two independent rolls averages away that effect: a large first roll is usually paired with an ordinary second roll.

### 5. Interpret the result

This is a general fact: for any random variable with non-zero variance, $\mathbb E[X^2]>\bigl(\mathbb E[X]\bigr)^2$. Perfectly correlated factors, the same die used twice, give a larger expected product than independent factors with the same distribution.

</details>
