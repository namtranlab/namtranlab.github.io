# Tardy Pair Probability

## Question

Three people, A, B and C, are late independently. A and B are each late with probability $\frac12$, and C with probability $\frac13$. What is the probability that exactly two of them are late?

Assume the three events are independent.

Asked at: SIG.

Difficulty: Easy.

## Hint

1. “Exactly two” means one specific person is on time. List the three cases.
2. Multiply the probabilities within each case, using independence.
3. Add the three cases, which cannot happen together.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. List the cases

| Late | On time | Probability |
|---|---|---:|
| A, B | C | $\frac12\cdot\frac12\cdot\frac23=\frac16$ |
| A, C | B | $\frac12\cdot\frac12\cdot\frac13=\frac1{12}$ |
| B, C | A | $\frac12\cdot\frac12\cdot\frac13=\frac1{12}$ |

### 2. Add the cases

$$
P(\text{exactly two late})=\frac16+\frac1{12}+\frac1{12}=\boxed{\frac13}.
$$

### 3. Interpret the result

The cases are disjoint, so their probabilities add. Because the probabilities differ, the binomial formula does not apply directly; listing the cases is the reliable approach.

</details>
