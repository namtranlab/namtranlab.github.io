# Even Quest Rolls

## Question

You roll a fair six-sided die until you get a 6. Given that every roll was even, what is the expected number of rolls, including the 6?

Assume rolls are independent.

Asked at: Optiver.
Difficulty: Hard.

## Hint

1. Rolls of 2 and 4 keep the condition alive but do not end the game. Rolls of 1, 3, 5 and 6 are different: each one ends the question, one way or another.
2. Let $T$ be the first roll that shows 1, 3, 5 or 6. Express “all rolls were even and the game ended at a 6” in terms of $T$.
3. Is the value shown at time $T$ independent of $T$ itself? Use this to find $\mathbb E[T\mid\text{condition}]$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Restate the condition

Let $T$ be the first roll showing 1, 3, 5 or 6. Every roll before $T$ is a 2 or a 4. All rolls are even and the game ends at a 6 exactly when the roll at time $T$ is a 6. In that case the game lasts exactly $T$ rolls.

### 2. Find the distribution of T

Each roll is in $\{1,3,5,6\}$ with probability $\frac46=\frac23$, so $T$ is geometric with mean $\frac32$.

### 3. Use independence

Given that a roll is in $\{1,3,5,6\}$, it is a 6 with probability $\frac14$, whatever the time $T$. So the event “the roll at $T$ is a 6” is independent of $T$, and conditioning on it does not change $T$’s distribution:

$$
\mathbb E[\text{rolls}\mid\text{all even}]=\mathbb E[T]=\boxed{\frac32}.
$$

A simulation with 300,000 games gives about 1.497.

### 4. Why the answer is not 3

The tempting argument says: given all rolls are even, each roll is 2, 4 or 6 with equal probability, so the wait for a 6 is geometric with mean 3. That conditions each roll separately, but the condition is on the whole sequence. Long sequences have many chances to show an odd number, so conditioning on “all even” heavily favors short games. Rolling a 6 quickly is the most likely way to avoid odd numbers.

</details>
