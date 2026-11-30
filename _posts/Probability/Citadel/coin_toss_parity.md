# Coin Toss Parity

## Question

A fair coin is tossed 5 times. What is the probability that the number of tails in the first 3 tosses equals the number of tails in the last 2 tosses?

Assume the tosses are independent.

## Hint

1. The common number of tails $k$ can be at most 2. List the possible values.
2. For each $k$, count the ways to get $k$ tails in the first 3 tosses and $k$ tails in the last 2.
3. Add up and divide by $2^5$. Can you see the sum as a single binomial coefficient?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. List the cases

The last 2 tosses contain 0, 1 or 2 tails, so the common count $k$ is 0, 1 or 2.

### 2. Count each case

The first 3 tosses have $k$ tails in $\binom3k$ ways, and the last 2 in $\binom2k$ ways:

| $k$ | $\binom3k$ | $\binom2k$ | Sequences |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 |
| 1 | 3 | 2 | 6 |
| 2 | 3 | 1 | 3 |
| Total | | | 10 |

### 3. Calculate the probability

All $2^5=32$ sequences are equally likely, so

$$
P=\frac{10}{32}=\boxed{\frac5{16}=31.25\%}.
$$

### 4. Check with Vandermonde’s identity

Since $\binom2k=\binom2{2-k}$, the count is

$$
\sum_k\binom3k\binom2{2-k}=\binom52=10.
$$

This has a direct meaning: choosing $k$ tails among the first 3 and $2-k$ **heads** among the last 2 is the same as choosing 2 marked positions out of 5. Flipping the last two tosses turns “equal tails” into “exactly 2 marks in total”.

</details>
