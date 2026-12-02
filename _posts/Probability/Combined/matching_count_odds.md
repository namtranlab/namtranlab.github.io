# Matching Count Odds

## Question

Answer each of the following:

1. A fair coin is tossed 5 times. What is the probability that the number of tails in the first 3 tosses equals the number of tails in the last 2? (Citadel)
2. Two players each toss a fair coin 4 times. What is the probability that they get the same number of tails? (Optiver, SIG)

Assume all tosses are independent.

Difficulty: Medium (part 1 medium, part 2 medium).

## Hint

1. For each possible common count $k$, count the ways each group of tosses can have $k$ tails, and multiply.
2. Add over $k$ and divide by the total number of sequences.
3. Flip every toss in one of the groups. What does “equal numbers of tails” become? Use Vandermonde’s identity.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. First 3 vs. last 2 tosses | $\frac5{16}=31.25\%$ |
| 2. Two players, 4 tosses each | $\frac{35}{128}\approx27.34\%$ |

### 1. Reminder: Vandermonde’s identity

$$
\boxed{\sum_k\binom ak\binom b{c-k}=\binom{a+b}c}.
$$

Choosing $c$ items from two groups of sizes $a$ and $b$ means choosing $k$ from the first and $c-k$ from the second.

### 2. Turn “equal counts” into one count

Group 1 has $a$ tosses and group 2 has $b$. Flip every toss in group 2. Then “$k$ tails in group 1 and $k$ tails in group 2” becomes “$k$ tails in group 1 and $b-k$ tails in flipped group 2”, which is exactly $b$ tails in total among all $a+b$ tosses. Flipping does not change the distribution of fair tosses, so

$$
P(\text{equal counts})=\frac{\binom{a+b}b}{2^{a+b}}.
$$

### 3. Calculate part 1

With $a=3$ and $b=2$:

$$
\frac{\binom52}{2^5}=\frac{10}{32}=\boxed{\frac5{16}}.
$$

Directly: $\binom30\binom20+\binom31\binom21+\binom32\binom22=1+6+3=10$.

### 4. Calculate part 2

With $a=b=4$:

$$
\frac{\binom84}{2^8}=\frac{70}{256}=\boxed{\frac{35}{128}}.
$$

Directly: $1^2+4^2+6^2+4^2+1^2=70$.

### 5. Interpret the result

A sum of products of binomial coefficients often collapses to a single one once you see the right relabeling. For two players with $n$ tosses each, the matching probability $\binom{2n}n/4^n$ shrinks roughly like $\frac1{\sqrt{\pi n}}$.

</details>
