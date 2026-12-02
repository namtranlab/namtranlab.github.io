# Dice Ladder Expectation

## Question

Ab rolls a fair six-sided die and gets $k$. He then rolls a fair die with $6+k$ sides, numbered $1,2,\ldots,6+k$. What is the expected value of his second roll?

Assume both dice are fair.

**Variant (Hudson River Trading):** You roll a die, remove the face you rolled, and roll again until one of the other five values appears. What is the expected total of the two counted rolls?

**Variant (Five Rings):** You roll a die, and roll a second die only if the first shows 4 or less. What is the expected total of the dice rolled?

**Variant (Two Sigma):** Francisco rolls a die, then keeps rolling until he gets a value at least as large as the first. Let $N$ be the number of additional rolls. Find $\mathbb E N$.

**Variant (Two Sigma):** Roll one die and let $N$ be its value. Roll $N$ dice and let $M$ be their total. Roll $M$ dice and let $S$ be their total. Find $\mathbb E S$.

Asked at: Citadel, Hudson River Trading, Five Rings, Two Sigma.
Difficulty: Medium (main question easy, new-firm variants medium).

## Hint

1. If the first roll is $k$, what is the expected value of a fair die with $6+k$ sides?
2. Use the law of total expectation: average the conditional expectation over the first roll.
3. The conditional expectation is linear in $k$, so you only need $\mathbb E[k]$.
4. **Variants:** Condition on the first roll and use the law of total expectation. For a total of a random number of dice, multiply the expected number of dice by 3.5.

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

### 5. Variants: conditioning on the first roll

- **Removed face.** Given a first roll $a$, the second is uniform on the other five faces, with mean $\frac{21-a}5$. Averaging, $3.5+\frac{21-3.5}5=\boxed{7}$.
- **Second die on 4 or less.** $3.5+\frac46\times3.5=\boxed{\frac{35}6}\approx5.83$.
- **Until at least the first.** Given a first roll $a$, each roll succeeds with probability $\frac{7-a}6$, so $\mathbb E[N\mid a]=\frac6{7-a}$, and $\mathbb E N=\frac16\sum_{a=1}^6\frac6{7-a}=H_6=\boxed{\frac{49}{20}}=2.45$.
- **Three stages.** $\mathbb E[M\mid N]=3.5N$ and $\mathbb E[S\mid M]=3.5M$, so $\mathbb E S=3.5^3=\boxed{42.875}$.

</details>
