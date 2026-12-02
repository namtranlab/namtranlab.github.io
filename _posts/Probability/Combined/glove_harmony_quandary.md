# Close Glove Pairs

## Question

You have 5 pairs of gloves, with both gloves of pair $k$ numbered $k$ for $k=1,\ldots,5$. The 10 gloves are paired up uniformly at random. What is the probability that the two numbers in every pair differ by at most 1?

Assume every way of splitting the 10 gloves into 5 pairs is equally likely.

Asked at: Five Rings.
Difficulty: Hard.

## Hint

1. How many ways are there to split 10 items into 5 pairs?
2. Picture the numbers 1 to 5 in a line. A good pairing either keeps both gloves of a number together, or joins both gloves of $k$ with both gloves of $k+1$. Why can’t a single glove cross from $k$ to $k+1$?
3. Count good pairings like tilings of a strip of length 5 by squares and dominoes, and remember how many ways a domino can be paired.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Count all pairings

The number of ways to split 10 gloves into pairs is $9\times7\times5\times3\times1=945$.

### 2. Describe the good pairings

Look at the boundary between numbers $k$ and $k+1$. The gloves numbered at most $k$ are $2k$, an even number, so an even number of pairs cross this boundary: 0 or 2. If 2 pairs cross, both gloves of $k$ are paired with both gloves of $k+1$ (2 ways). So a good pairing is a tiling of the numbers 1 to 5 by **monominoes** (a number paired with itself, 1 way) and **dominoes** (two adjacent numbers cross-paired, 2 ways).

### 3. Count the tilings

With $T(n)$ the weighted count for $n$ numbers, $T(n)=T(n-1)+2T(n-2)$, $T(0)=T(1)=1$:

$$
T(2)=3,\quad T(3)=5,\quad T(4)=11,\quad T(5)=21.
$$

An exhaustive check over all 945 pairings confirms 21.

### 4. Calculate the probability

$$
P=\frac{21}{945}=\boxed{\frac1{45}}.
$$

</details>
