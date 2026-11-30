# Double Dice Delight

## Question

On average, how many times must a fair six-sided die be rolled to get two 6s in a row?

Assume the rolls are independent, and the count includes the roll that completes the pair.

## Hint

1. Define states by how much progress you have: no current 6, or the last roll was a 6.
2. Let $E_0$ and $E_1$ be the expected numbers of further rolls from these states. Condition on the next roll to write two equations.
3. Notice what happens after a 6 followed by a non-6. Solve the equations for $E_0$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

Let:

- $E_0$: expected further rolls when the last roll was not a 6 (or at the start).
- $E_1$: expected further rolls when the last roll was a 6.

### 1. Write the state equations

From state 0, a roll of 6 moves to state 1, and anything else stays in state 0. From state 1, a 6 finishes, and anything else sends you back to state 0:

$$
E_0=1+\frac16E_1+\frac56E_0,\qquad E_1=1+\frac56E_0.
$$

### 2. Solve the equations

From the first equation, $\frac16E_0=1+\frac16E_1$, so $E_0=6+E_1$. Substituting the second equation,

$$
E_0=6+1+\frac56E_0\quad\Longrightarrow\quad\frac16E_0=7\quad\Longrightarrow\quad E_0=\boxed{42}.
$$

### 3. Check with a quick argument

A single 6 takes 6 rolls on average. Each time you have just rolled a 6, the next roll completes the pair with probability $\frac16$, so on average you need 6 such attempts, and each failed attempt sends you back to waiting for a 6. This gives the general formula $6+36=42$, and for $k$ sixes in a row, $6+6^2+\cdots+6^k$.

### 4. Why the answer is not 36

A double 6 has probability $\frac1{36}$ per pair of rolls, which suggests 36. But consecutive pairs overlap, and a failure after a 6 wastes the progress made. The waiting time for a pattern depends on how the pattern overlaps with itself, so it is longer than $\frac1{36}$ would suggest.

</details>
