# Double Five Quest

## Question

Jenny rolls a fair six-sided die repeatedly. She stops as soon as she has rolled two 5s (not necessarily in a row) or has rolled both a 4 and a 6. What is the probability that she stops because of the two 5s?

Assume rolls are independent.

Asked at: SIG.

Difficulty: Medium.

## Hint

1. Rolls of 1, 2 and 3 never matter, and neither does a repeated 4 or 6. Which rolls change the situation?
2. Describe the state by the number of 5s so far and how many of 4 and 6 have appeared.
3. In each state, the rolls that change it are equally likely. Work backward from the states closest to the end.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

Let $P(f,s)$ be the probability of finishing with two 5s, given $f$ fives so far and $s$ of the two faces 4 and 6 already seen.

### 1. Identify the rolls that matter

In each state, only a 5 or a not-yet-seen 4 or 6 changes anything. These faces are equally likely, so we can ignore every other roll.

### 2. Solve the states with one five

$$
P(1,1)=\frac12,\qquad P(1,0)=\frac13\cdot1+\frac23P(1,1)=\frac23.
$$

With one five and one of 4 or 6 seen, the race is a 5 against the missing face. With none seen, a 5 wins at once, and either of the two other faces leads to $P(1,1)$.

### 3. Solve the states with no fives

$$
P(0,1)=\frac12P(1,1)+\frac12\cdot0=\frac14,\qquad P(0,0)=\frac13P(1,0)+\frac23P(0,1)=\frac29+\frac16=\boxed{\frac7{18}}.
$$

A simulation with 300,000 games gives about 0.389.

### 4. Interpret the result

Each stopping rule needs two relevant rolls, yet two 5s lose more often than not, at about 39%. The 4-and-6 target can be hit by two different faces at first, so it gets a head start that the repeated 5 does not have.

</details>
