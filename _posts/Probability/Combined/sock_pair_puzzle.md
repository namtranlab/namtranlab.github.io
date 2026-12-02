# Sock Pair Puzzle

## Question

A drawer holds 10 pairs of socks, each pair a different color. You pick 2 socks at random. What is the probability that they are the same color?

Assume the 2 socks are drawn without replacement, and every pair of socks is equally likely.

A related note, Pigeonhole Guarantees, asks how many socks guarantee a match, rather than the chance of one.

**Variant (Old Mission):** A drawer has 3 red socks and $n$ blue socks. The probability of drawing two red socks in a row without replacement is $\frac12$. Find $n$.

Asked at: Citadel, Old Mission.
Difficulty: Easy (main question easy, new-firm variants easy).

## Hint

1. Draw the socks one at a time. After the first sock, how many socks remain, and how many of them match it?
2. Alternatively, count all ways to choose 2 of the 20 socks and the number of matching choices.
3. **Variants:** Write the probability of two reds in terms of $n$ and solve.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Draw one sock at a time

Whatever the first sock is, 19 socks remain and exactly 1 of them matches it:

$$
P(\text{same color})=\frac1{19}.
$$

### 2. Check by counting

There are $\binom{20}2=190$ ways to choose 2 socks, and 10 of them are matching pairs:

$$
\frac{10}{190}=\boxed{\frac1{19}\approx5.26\%}.
$$

### 3. Interpret the result

The first sock never matters; only the second sock has to find the single match among those left. With many colors, a random pair rarely matches, which is why the guaranteed-match question in Pigeonhole Guarantees needs a pigeonhole argument rather than probability.

### 4. Variant: finding the number of blue socks

$\frac3{n+3}\cdot\frac2{n+2}=\frac12$ gives $(n+3)(n+2)=12$, so $n=\boxed{1}$.

</details>
