# Fives Before Six

## Question

A fair six-sided die is rolled repeatedly until the first 6 appears. Answer each of the following:

1. What is the expected number of 5s rolled before stopping?
2. What is the probability that exactly four 5s are rolled before stopping?

Assume the rolls are independent.

**Variant (Two Sigma):** You roll a fair die until a number other than 1 appears, and you are paid that final number. What is the expected payout?

Asked at: Citadel, Two Sigma.
Difficulty: Medium (part 1 medium, part 2 medium, new-firm variants easy).

## Hint

1. Rolls showing 1 through 4 do not affect either question. Ignore them and look only at rolls that show a 5 or a 6.
2. Among those rolls, how likely is a 5 compared with a 6?
3. The number of 5s before the first 6 is now a familiar distribution. Find its mean and the probability of the value 4.
4. **Variants:** Ignore the rolls of 1. What is the distribution of the final roll?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Expected number of 5s | $1$ |
| 2. Exactly four 5s | $\frac1{32}=3.125\%$ |

### 1. Keep only the rolls that matter

Rolls of 1 to 4 neither end the game nor count as 5s, so remove them. Each remaining roll is a 5 or a 6 with equal probability:

$$
P(5\mid5\text{ or }6)=P(6\mid5\text{ or }6)=\frac12,
$$

independently from one remaining roll to the next.

### 2. Identify the distribution

The game is now a sequence of fair coin flips (5 or 6) that stops at the first 6. The number $F$ of 5s before the first 6 satisfies

$$
P(F=k)=\left(\frac12\right)^k\cdot\frac12=\left(\frac12\right)^{k+1},\qquad k=0,1,2,\ldots
$$

### 3. Calculate part 1

This geometric distribution has mean

$$
\mathbb E[F]=\sum_{k\ge0}k\left(\frac12\right)^{k+1}=\boxed{1}.
$$

### 4. Calculate part 2

$$
P(F=4)=\left(\frac12\right)^5=\boxed{\frac1{32}}.
$$

### 5. Interpret the result

The game lasts 6 rolls on average, and five sixths of those rolls are not 6s, so about 5 rolls come before the 6. Each of these is a 5 with probability $\frac15$, which gives an expected count of 1, matching Step 3. Throwing away irrelevant outcomes turns a six-sided problem into a coin-flip problem.

### 6. Variant: the first roll that is not 1

Given that a roll is not 1, it is uniform on 2 to 6, so the payout averages $\frac{2+3+4+5+6}5=\boxed{4}$.

</details>
