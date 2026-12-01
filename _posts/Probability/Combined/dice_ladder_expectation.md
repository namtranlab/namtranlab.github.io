# Dice Ladder Expectation

## Question

Ab rolls a fair six-sided die and gets $k$. He then rolls a fair die with $6+k$ sides, numbered $1,2,\ldots,6+k$. What is the expected value of his second roll?

Assume both dice are fair.

Asked at: Citadel.
Difficulty: Easy.

## Hint

1. If the first roll is $k$, what is the expected value of a fair die with $6+k$ sides?
2. Use the law of total expectation: average the conditional expectation over the first roll.
3. The conditional expectation is linear in $k$, so you only need $\mathbb E[k]$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Find the conditional expectation

A fair die numbered 1 to $m$ has mean $\frac{m+1}2$. With $m=6+k$,

$$
\mathbb E[\text{second roll}\mid k]=\frac{7+k}2.
$$

### 2. Reminder: the law of total expectation

$$
\boxed{\mathbb E[Y]=\mathbb E\bigl[\mathbb E[Y\mid K]\bigr]}.
$$

The overall average is the average of the conditional averages.

### 3. Calculate the answer

Since the conditional expectation is linear in $k$ and $\mathbb E[k]=3.5$,

$$
\mathbb E[\text{second roll}]=\frac{7+3.5}2=\boxed{\frac{21}4=5.25}.
$$

### 4. Interpret the result

The second die has on average $6+3.5=9.5$ sides, and its mean is the mean of a die with that many sides, $\frac{9.5+1}2$. Averaging over the first roll only needs its mean here because the conditional expectation is linear in $k$.

</details>
