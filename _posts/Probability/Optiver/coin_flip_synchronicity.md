# Coin Flip Synchronicity

## Question

Two players each toss a fair coin 4 times. What is the probability that they get the same number of tails?

Assume all tosses are independent.

A related Citadel note, Coin Toss Parity, uses the same counting trick.

## Hint

1. For each possible number of tails $k$, how many sequences of 4 tosses have exactly $k$ tails?
2. Both players must get the same $k$. Add up the squared counts and divide by the number of pairs of sequences.
3. Use Vandermonde’s identity to see the sum as a single binomial coefficient.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Count matching pairs

Each player gets $k$ tails in $\binom4k$ ways, so both get $k$ tails in $\binom4k^2$ ways:

$$
\sum_{k=0}^4\binom4k^2=1+16+36+16+1=70.
$$

### 2. Calculate the probability

There are $2^4\times2^4=256$ equally likely pairs of sequences:

$$
P(\text{same number of tails})=\frac{70}{256}=\boxed{\frac{35}{128}\approx27.34\%}.
$$

### 3. Check with Vandermonde’s identity

Since $\binom4k=\binom4{4-k}$,

$$
\sum_k\binom4k^2=\sum_k\binom4k\binom4{4-k}=\binom84=70.
$$

This has a direct meaning: flip every toss of the second player. Then “same number of tails” becomes “4 tails in total among 8 tosses”, which has probability $\frac{\binom84}{2^8}$.

### 4. Interpret the result

Matching is most likely around the middle, with 2 tails each contributing more than half of the matches. In general, two players with $n$ tosses each match with probability $\binom{2n}n/4^n\approx\frac1{\sqrt{\pi n}}$.

</details>
