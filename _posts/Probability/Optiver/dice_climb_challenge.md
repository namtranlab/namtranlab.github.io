# Dice Climb Challenge

## Question

A fair 10-sided die, numbered 1 through 10, is rolled 5 times. The probability that the results are strictly increasing can be written as $\frac x{10^5}$. Find $x$.

Assume the rolls are independent.

A related Jane Street note, Dice Ascendancy Exploration, solves the same question for three rolls of a six-sided die.

## Hint

1. How many ordered outcomes are there?
2. A strictly increasing sequence uses 5 different values. How many sets of 5 values can you choose from 1 to 10?
3. For each set, how many orderings are strictly increasing?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Count all outcomes

There are $10^5$ equally likely ordered outcomes.

### 2. Count the strictly increasing outcomes

Each set of 5 different values has exactly one increasing order, and a strictly increasing sequence must use 5 different values. So the favorable outcomes correspond to 5-element subsets:

$$
\binom{10}5=252.
$$

### 3. State the answer

$$
P=\frac{252}{10^5},\qquad x=\boxed{252}.
$$

### 4. Interpret the result

The probability is about 0.25%. Two things make it small: all five values must be different, which happens with probability $\frac{10\cdot9\cdot8\cdot7\cdot6}{10^5}\approx30\%$, and then only one of the $5!=120$ orders is increasing.

</details>
