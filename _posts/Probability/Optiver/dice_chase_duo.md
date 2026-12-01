# Dice Chase Duo

## Question

On average, how many rolls of a fair six-sided die are needed to see a 5 immediately followed by a 6?

Assume rolls are independent, and the count includes the 6 that completes the pattern.

A related Citadel note, Double Dice Delight, finds the waiting time for two 6s in a row, which turns out to be longer.

## Hint

1. Define states: no progress, or the last roll was a 5.
2. From the “last roll was 5” state, what does each roll do? Note what happens if you roll another 5.
3. Write equations for the expected remaining rolls and solve.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

Let $E_0$ be the expected remaining rolls with no progress, and $E_1$ the expected remaining rolls when the last roll was a 5.

### 1. Write the state equations

From state 0, a 5 moves to state 1 and anything else stays in state 0. From state 1, a 6 finishes, another 5 keeps you in state 1, and anything else sends you back to state 0:

$$
E_0=1+\frac16E_1+\frac56E_0,\qquad E_1=1+\frac16E_1+\frac46E_0.
$$

### 2. Solve the equations

The first equation gives $E_0=6+E_1$. Substituting into the second,

$$
E_1=1+\frac16E_1+\frac46(6+E_1)=5+\frac56E_1\quad\Longrightarrow\quad E_1=30,
$$

so

$$
E_0=\boxed{36}.
$$

### 3. Compare with two 6s in a row

Two 6s in a row take 42 rolls on average. The difference is what a failed attempt costs. Chasing 5-then-6, if you roll a 5 when you needed a 6, that 5 is itself a fresh start, so you keep your progress. Chasing 6-then-6, a miss after a 6 is never a 6, so it always sends you back to no progress.

### 4. Interpret the result

Both patterns have probability $\frac1{36}$ per pair of rolls, but their waiting times differ. A pattern that cannot overlap with itself, such as 56, takes exactly $\frac1{p}=36$ rolls on average; an overlapping pattern such as 66 takes longer.

</details>
