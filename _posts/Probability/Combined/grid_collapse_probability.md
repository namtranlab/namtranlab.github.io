# Grid Collapse Probability

## Question

16 cups stand in a $4\times4$ grid. When a ball lands in a cup, that cup’s whole row and column are removed. Each throw lands uniformly on one of the 16 original positions, even if that position has already been removed. What is the probability that all cups are removed in just 4 throws?

Assume throws are independent; a throw landing on a removed position removes nothing.

Asked at: IMC.

Difficulty: Medium.

## Hint

1. Each useful throw removes one row and one column. What must each of the 4 throws do?
2. After $j$ useful throws, how many cups are left?
3. Multiply the probabilities that each throw lands on a remaining cup.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Every throw must remove a new row and column

Four throws can remove all 4 rows and 4 columns only if each throw lands on a cup that is still in play.

### 2. Count the remaining cups

After $j$ useful throws, $(4-j)^2$ cups remain: 16, 9, 4, 1.

### 3. Calculate the probability

$$
\frac{16}{16}\cdot\frac9{16}\cdot\frac4{16}\cdot\frac1{16}=\frac{576}{65536}=\boxed{\frac9{1024}}\approx0.88\%.
$$

</details>
