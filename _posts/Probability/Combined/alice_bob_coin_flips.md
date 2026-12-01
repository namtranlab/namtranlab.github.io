# Alice and Bob: Coin Flips

## Question

Alice and Bob each have a coin and flip it until they get a heads. If Bob flipped his coin more times than Alice, what is the expected number of times Alice flipped her coin?

Asked at: Jane Street.
Difficulty: Medium.

## Hint

Assume the coins are fair and all flips are independent. Count the final heads as a flip. Let $A$ and $B$ be Alice’s and Bob’s numbers of flips.

1. Start with Alice taking exactly $k$ flips. What sequence of tails and heads must she get?
2. For Bob to take longer than Alice, what must his first $k$ flips be? Use independence to find the probability of both events happening together.
3. Add these joint probabilities over $k=1,2,3,\ldots$ to find $P(B>A)$. The cases do not overlap, and the sum is a geometric series.
4. Restrict attention to games where Bob takes longer using conditional probability:

$$
P(A=k\mid B>A)=\frac{P(A=k,\ B>A)}{P(B>A)}.
$$

5. Find the weighted average by multiplying each possible $k$ by its conditional probability and adding. To evaluate the series, try multiplying it by its common ratio and subtracting.

Try working through these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### Answer

Assume Alice and Bob flip **fair coins independently**, counting the final heads as a flip. Let $A$ and $B$ be their respective numbers of flips. We want to find

$$
\mathbb E[A\mid B>A].
$$

### 1. Find the probability that Alice takes k flips and Bob takes longer

For Alice to take exactly $k$ flips, she must get $k-1$ tails followed by heads:

$$
P(A=k)=\left(\frac12\right)^k.
$$

For Bob to take longer than $k$ flips, his first $k$ flips must all be tails:

$$
P(B>k)=\left(\frac12\right)^k.
$$

Since their flips are independent,

$$
P(A=k,\ B>A)=\left(\frac12\right)^k\left(\frac12\right)^k
=\left(\frac14\right)^k.
$$

### 2. Find the probability that Bob takes longer

We add over all possible values of Alice’s number of flips:

$$
P(B>A)=\frac14+\frac1{16}+\frac1{64}+\cdots.
$$

These cases cannot overlap, and they cover every way Bob can take longer:

- Alice takes 1 flip and Bob takes more than 1: probability $1/4$.
- Alice takes 2 flips and Bob takes more than 2: probability $1/16$.
- Alice takes 3 flips and Bob takes more than 3: probability $1/64$.
- And so on.

To calculate this sum, write

$$
S=\frac14+\frac1{16}+\frac1{64}+\cdots.
$$

Multiplying by $1/4$ gives

$$
\frac14S=\frac1{16}+\frac1{64}+\cdots.
$$

Subtracting cancels all but the first term:

$$
S-\frac14S=\frac14
\quad\Longrightarrow\quad
S=\frac{1/4}{3/4}=\frac13.
$$

Thus $P(B>A)=1/3$.

### 3. Find Alice’s probabilities given that Bob takes longer

We now restrict attention to the games where $B>A$. The fraction of those games in which Alice takes $k$ flips is

$$
P(A=k\mid B>A)
=\frac{P(A=k,\ B>A)}{P(B>A)}
=\frac{4^{-k}}{1/3}
=\frac3{4^k}.
$$

Dividing by $1/3$ changes our reference group from all games to only the games where Bob takes longer. For example, out of 1,200 games, we would expect about 400 where Bob takes longer and about 300 where Alice takes one flip and Bob takes longer. Among those 400 games, the fraction where Alice takes one flip is $300/400=3/4$.

### 4. Calculate Alice’s expected number of flips

The expectation is the weighted average:

$$
E=1\cdot\frac34+2\cdot\frac3{16}+3\cdot\frac3{64}+\cdots.
$$

We can evaluate it using subtraction again:

$$
\frac14E=\frac3{16}+\frac6{64}+\frac9{256}+\cdots.
$$

Therefore,

$$
E-\frac14E
=\frac34+\frac3{16}+\frac3{64}+\cdots
=3\left(\frac14+\frac1{16}+\frac1{64}+\cdots\right)
=1.
$$

Hence

$$
\boxed{\mathbb E[A\mid B>A]=\frac43\text{ flips}.}
$$

Without the condition, Alice averages two flips. Learning that Bob took longer favors games where Alice finished quickly, bringing her conditional average down to $4/3$.

</details>
