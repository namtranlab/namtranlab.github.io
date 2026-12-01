# Pattern Waiting Times

## Question

A fair six-sided die is rolled repeatedly. On average, how many rolls are needed to see each pattern?

1. Two 6s in a row. (Citadel)
2. A 5 immediately followed by a 6. (Optiver)

Assume rolls are independent, and the count includes the roll that completes the pattern.

Difficulty: Medium (part 1 medium, part 2 medium).

## Hint

1. Define states by your progress: none, or the first symbol of the pattern was just rolled.
2. From the “first symbol just rolled” state, what does each possible roll do? In particular, what happens if the next roll is the first symbol again?
3. Write equations for the expected remaining rolls from each state and solve.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. 6 then 6 | $42$ |
| 2. 5 then 6 | $36$ |

Let $E_0$ be the expected remaining rolls with no progress, and $E_1$ the expected remaining rolls when the first symbol was just rolled.

### 1. Equations for 6 then 6

From state 1, a 6 finishes and any other roll sends you back to state 0:

$$
E_0=1+\frac16E_1+\frac56E_0,\qquad E_1=1+\frac56E_0.
$$

### 2. Solve for 6 then 6

The first equation gives $E_0=6+E_1$, so $E_0=7+\frac56E_0$ and

$$
E_0=\boxed{42}.
$$

### 3. Equations for 5 then 6

From state 1, a 6 finishes, another 5 keeps you in state 1, and anything else sends you back to state 0:

$$
E_0=1+\frac16E_1+\frac56E_0,\qquad E_1=1+\frac16E_1+\frac46E_0.
$$

### 4. Solve for 5 then 6

Again $E_0=6+E_1$, so $E_1=5+\frac56E_1$, giving $E_1=30$ and

$$
E_0=\boxed{36}.
$$

### 5. Why the waiting times differ

Both patterns have probability $\frac1{36}$ on any two consecutive rolls, which suggests 36 for both. Chasing 5-then-6, a failed second roll that shows 5 is itself a fresh start, so progress is never wasted. Chasing 6-then-6, every miss after a 6 sends you back to zero. A pattern that overlaps with itself takes longer to appear: for $k$ sixes in a row the wait is $6+6^2+\cdots+6^k$.

</details>
