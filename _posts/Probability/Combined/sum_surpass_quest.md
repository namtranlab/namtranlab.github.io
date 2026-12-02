# Sum Surpass Quest

## Question

$U_1,U_2,\ldots$ are independent and uniform on $(0,1)$. Let $T$ be the first $n$ for which $U_1+\cdots+U_n>1$. Find $\mathbb E[T]$.

Assume $T$ is defined as above; the source question names the stopping time without stating it, and this is the standard version.

Asked at: Goldman Sachs.

Difficulty: Hard.

## Hint

1. Use the tail-sum formula $\mathbb E[T]=\sum_{n\ge0}P(T>n)$.
2. $T>n$ means $U_1+\cdots+U_n\le1$. What is the volume of that region of the unit cube?
3. Sum the resulting series.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Rewrite the tail

$T>n$ exactly when the first $n$ uniforms sum to at most 1.

### 2. Compute the probability

The region $\{u_i\ge0,\ u_1+\cdots+u_n\le1\}$ is a simplex of volume $\frac1{n!}$, so $P(T>n)=\frac1{n!}$.

### 3. Sum the series

$$
\mathbb E[T]=\sum_{n\ge0}\frac1{n!}=\boxed{e}\approx2.718.
$$

### 4. Interpret the result

Two uniforms often already exceed 1, but sometimes three or more are needed, and the average is exactly $e$. This gives a famous way to estimate $e$ by simulation.

</details>
