# Coin Flip Quartet

## Question

We flip a fair coin 9 times. What is the probability of getting exactly 4 heads among all tosses?

## Hint

Assume all flips are independent.

1. Each flip has two possible outcomes. How many possible sequences are there for 9 flips? These sequences are equally likely.
2. A sequence with exactly 4 heads must have tails in the remaining 5 positions. Count how many ways you can choose 4 of the 9 positions for heads.
3. Use combinations to count these choices:

$$
\binom{n}{r}=\frac{n!}{r!(n-r)!}.
$$

4. Divide the number of sequences with exactly 4 heads by the total number of possible sequences.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Count all possible outcomes

Each of the 9 flips has two possible results: heads or tails. Therefore, there are

$$
2^9=512
$$

possible sequences. Because the coin is fair and the flips are independent, each sequence has probability

$$
\left(\frac12\right)^9=\frac1{512}.
$$

### 2. Count the outcomes with exactly 4 heads

Choose which 4 of the 9 positions contain heads. The remaining 5 positions must contain tails.

For example, HHHHTTTTT and HTHTHTHTT are two different sequences, each containing exactly 4 heads.

The number of ways to choose the positions is

$$
\binom94=\frac{9!}{4!\,5!}
=\frac{9\times8\times7\times6}{4\times3\times2\times1}
=126.
$$

We use combinations because choosing the same four positions in a different order does not create a new sequence. Dividing by $4!$ removes that repeated counting.

### 3. Calculate the probability

Divide the number of favorable sequences by the total number of equally likely sequences:

$$
P(\text{exactly 4 heads})
=\frac{126}{512}
=\boxed{\frac{63}{256}\approx24.61\%}.
$$

Equivalently, using the binomial probability formula,

$$
P(\text{exactly 4 heads})
=\binom94\left(\frac12\right)^4\left(\frac12\right)^5
=\frac{63}{256}.
$$

</details>
