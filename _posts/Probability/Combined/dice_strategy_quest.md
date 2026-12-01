# Dice Strategy Quest

## Question

A fair 20-sided die starts showing 1, and you have 100 moves. Each move is either **roll**, which replaces the top face with a uniform random number from 1 to 20, or **take**, which adds the top face to your score without changing it. Commit to a threshold $n$ from 1 to 20: keep rolling until the die shows at least $n$. The move that first reaches the threshold counts as both a roll and a take, and every remaining move takes the same value. So if the threshold is reached on roll $R$, you score that value $101-R$ times. Which threshold maximizes the expected total score, and what is that score?

Assume rolls are independent, and if the threshold is never reached within 100 moves, the score is 0.

Asked at: Optiver.
Difficulty: Hard.

## Hint

1. For threshold $n$, what is the chance $p$ that a roll reaches it, and the average value $\mathbb E[V]$ of the roll that does?
2. The value reached and the number of rolls $R$ are independent. Write the expected score as $\mathbb E[V]\times\mathbb E[(101-R)^+]$.
3. Write $(101-R)^+$ as a sum of indicators $1\{R\le m\}$ and sum the geometric probabilities.
4. Compare neighboring thresholds.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Describe one block of rolling

With threshold $n$, a roll reaches it with probability $p=\frac{21-n}{20}$. The value reached is uniform on $n,\ldots,20$, so

$$
\mathbb E[V]=\frac{n+20}2.
$$

$R$ is geometric with success probability $p$, independent of $V$.

### 2. Compute the expected number of takes

$(101-R)^+=\sum_{m=1}^{100}1\{R\le m\}$, so with $q=1-p$,

$$
\mathbb E[(101-R)^+]=\sum_{m=1}^{100}(1-q^m)=100-\frac q{1-q}\left(1-q^{100}\right).
$$

### 3. Compare thresholds

The factor $q^{100}$ is negligible for these thresholds. The expected score is about $\mathbb E[V]\left(100-\frac qp\right)$:

| $n$ | $\mathbb E[V]$ | $\frac qp$ | Expected score |
|---:|---:|---:|---:|
| 16 | 18 | 3 | 1746 |
| 17 | 18.5 | 4 | 1776 |
| 18 | 19 | $\frac{17}3$ | 1792.33 |
| 19 | 19.5 | 9 | 1774.5 |
| 20 | 20 | 19 | 1620 |

### 4. State the answer

The best threshold is $n=18$, with expected score

$$
19\left[100-\frac{17}3\left(1-\left(\tfrac{17}{20}\right)^{100}\right)\right]\approx\boxed{1792.33}.
$$

### 5. Interpret the result

Each extra roll spent searching costs one take of the final value, roughly 19 points. Raising the threshold from 18 to 19 improves the average value by only 0.5 per take but costs about 3.3 extra rolls on average, which is not worth it. The best threshold balances a higher value per take against fewer takes.

</details>
