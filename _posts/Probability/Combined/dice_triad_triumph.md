# Dice Triad Triumph

## Question

You roll 5 fair six-sided dice and add the highest 3 results. What is the probability that this total equals 18?

Assume the dice are independent.

Asked at: Jane Street, Two Sigma.
Difficulty: Medium.

## Hint

1. What is the largest possible value of a single die? What must the three highest dice be for their sum to reach 18?
2. Restate the event in terms of how many of the 5 dice show a 6.
3. Count outcomes with exactly 3, exactly 4, and exactly 5 sixes using combinations, then add them.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Restate the event

Each die shows at most 6, so the three highest dice sum to at most $3\times6=18$. The sum equals 18 exactly when all three of the highest dice are 6, which means

$$
\text{at least 3 of the 5 dice show a 6}.
$$

### 2. Count the outcomes

There are $6^5=7776$ equally likely outcomes. To get exactly $k$ sixes, choose which $k$ dice show 6, and give each of the other $5-k$ dice one of the 5 other values:

| Sixes | Count |
|---:|---:|
| 3 | $\binom53\times5^2=250$ |
| 4 | $\binom54\times5=25$ |
| 5 | $\binom55=1$ |
| Total | 276 |

### 3. Calculate the probability

$$
P(\text{top three sum to }18)=\frac{276}{7776}=\boxed{\frac{23}{648}\approx3.55\%}.
$$

Equivalently, the number of sixes is binomial with $n=5$ and $p=\frac16$:

$$
\sum_{k=3}^5\binom5k\left(\frac16\right)^k\left(\frac56\right)^{5-k}=\frac{23}{648}.
$$

### 4. Interpret the result

Rolling extra dice helps: with only 3 dice, the probability of 18 is $\frac1{216}\approx0.46\%$. Two extra dice give more chances to collect three sixes and raise the probability by a factor of almost 8.

</details>
