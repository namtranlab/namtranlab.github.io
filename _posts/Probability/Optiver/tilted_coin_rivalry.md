# Tilted Coin Rivalry

## Question

Annie and Bob take turns flipping their own biased coins, with Annie first. Annie’s coin shows heads with probability $\frac13$ and Bob’s with probability $\frac25$. The first person to flip heads wins. What is the probability that Annie wins?

Assume all flips are independent.

A related Jane Street note, Chamber Challenge, solves an alternating game the same way.

## Hint

1. Consider one round: Annie flips, then Bob flips if needed. What is the probability that both miss?
2. If both miss, the game is back where it started.
3. Let $p$ be Annie’s winning probability. Write an equation for $p$ and solve it.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Analyze one round

Annie wins immediately with probability $\frac13$. Both miss with probability

$$
\frac23\times\frac35=\frac25,
$$

and then the game restarts.

### 2. Write the equation

$$
p=\frac13+\frac25p.
$$

### 3. Solve

$$
\frac35p=\frac13\quad\Longrightarrow\quad p=\boxed{\frac59\approx55.56\%}.
$$

### 4. Check by summing rounds

Annie wins in round $r$ with probability $\left(\frac25\right)^{r-1}\frac13$. Summing the geometric series gives $\frac{1/3}{1-2/5}=\frac59$.

### 5. Interpret the result

Bob’s coin is better, $\frac25$ against $\frac13$, but going first is worth more here: Annie wins about 56% of games. Going first gives her a full turn before Bob has any chance.

</details>
