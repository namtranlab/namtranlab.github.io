# Dice Mystery Solver

## Question

You have a standard six-sided die and a second six-sided die whose faces are unreadable; its numbers need not be 1 to 6. Rolling both, every total from 1 to 12 is equally likely. What is the sum of the numbers on the unreadable die?

Assume each face of each die is equally likely.

Asked at: Two Sigma.

Difficulty: Medium.

## Hint

1. Each total from 1 to 12 must have probability $\frac1{12}$. How does the standard die split the totals into blocks?
2. Which values must the second die take so that the totals 1 to 6 and 7 to 12 are each covered once?
3. How many faces must show each value?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Find the needed values

The standard die gives each of 1 to 6 with probability $\frac16$. Adding 0 gives totals 1 to 6, and adding 6 gives totals 7 to 12. If the second die shows 0 or 6, each with probability $\frac12$, every total from 1 to 12 has probability $\frac16\cdot\frac12=\frac1{12}$.

### 2. Why this is forced

The smallest total, 1, needs the second die to show 0; the totals then cover a block of 6 consecutive values for each value of the second die, and to reach exactly 1 to 12 without overlap the other value must be 6, with both equally likely.

### 3. State the answer

Three faces show 0 and three show 6:

$$
0+0+0+6+6+6=\boxed{18}.
$$

</details>
