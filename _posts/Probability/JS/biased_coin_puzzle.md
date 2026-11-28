# Biased Coin Puzzle

## Question

There are 1000 coins, 999 of which are fair and 1 is double-headed (biased). You randomly select one coin, flip it 10 times, and observe heads on every flip. What is the probability that the coin you selected is the biased coin?

**Variant:** The collection has 100 coins instead: 1 double-headed coin and 99 fair coins. You again select one at random, flip it 10 times, and observe heads every time. What is the probability that it is the double-headed coin?

## Hint

1. Distinguish the probability of selecting the biased coin before the flips from its probability after observing 10 heads.
2. Calculate the probability of 10 heads for each type of coin. For a fair coin, assume independent flips.
3. Use the law of total probability to calculate the overall probability of observing 10 heads, accounting for both coin types.
4. Apply Bayes’ theorem to update the probability that the selected coin is biased.
5. **Variant:** Only the prior changes. Replace 999 fair coins with 99 and repeat the Bayes calculation.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

Let:

- $B$: the selected coin is biased (double-headed).
- $F$: the selected coin is fair.
- $H$: all 10 flips are heads.

### 1. Reminder: Bayes’ theorem

Bayes’ theorem updates the probability of an event after observing evidence:

$$
\boxed{P(B\mid H)=\frac{P(H\mid B)P(B)}{P(H)}}.
$$

Here:

- $P(B)$ is the probability of choosing the biased coin **before** observing flips.
- $P(H\mid B)$ is the probability of 10 heads **if the coin is biased**.
- $P(H)$ is the overall probability of observing 10 heads.
- $P(B\mid H)$ is the probability the coin is biased **after** observing 10 heads.

### 2. Reminder: the law of total probability

If an event can occur through separate, non-overlapping cases that cover all possibilities, add the contribution from each case:

$$
\boxed{P(H)=\sum_i P(H\mid A_i)P(A_i)}.
$$

The cases $A_i$ must be mutually exclusive and collectively exhaustive. Here, the coin must be either biased or fair, so

$$
\boxed{P(H)=P(H\mid B)P(B)+P(H\mid F)P(F)}.
$$

Each contribution is the probability of selecting that type multiplied by the probability of observing 10 heads given that type.

### 3. Calculate the probabilities

There is 1 biased coin and 999 fair coins, each equally likely to be selected:

$$
P(B)=\frac1{1000},\qquad P(F)=\frac{999}{1000}.
$$

The biased coin always produces heads:

$$
P(H\mid B)=1.
$$

For a fair coin, the flips are independent, so

$$
P(H\mid F)=\left(\frac12\right)^{10}=\frac1{1024}.
$$

The law of total probability therefore gives

$$
P(H)=1\cdot\frac1{1000}+\frac1{1024}\cdot\frac{999}{1000}.
$$

### 4. Apply Bayes’ theorem

$$
\begin{aligned}
P(B\mid H)
&=\frac{P(H\mid B)P(B)}{P(H\mid B)P(B)+P(H\mid F)P(F)}\\[4pt]
&=\frac{1\cdot\frac1{1000}}{1\cdot\frac1{1000}+\frac1{1024}\cdot\frac{999}{1000}}\\[4pt]
&=\frac{1024}{1024+999}\\[4pt]
&=\boxed{\frac{1024}{2023}\approx50.62\%}.
\end{aligned}
$$

### 5. Interpret the result

Ten heads are 1,024 times more likely with the biased coin than with a fair coin. This slightly outweighs the initial 999-to-1 odds against choosing the biased coin, making its updated probability slightly above 50%.

Observing 10 heads does not prove that the coin is biased: a fair coin can also produce that sequence, and there are many more fair coins available to select.

### 6. Variant: 100 coins

The likelihoods are unchanged: $P(H\mid B)=1$ and $P(H\mid F)=\frac1{1024}$. Only the prior changes, to $P(B)=\frac1{100}$ and $P(F)=\frac{99}{100}$. Therefore,

$$
\begin{aligned}
P(B\mid H)
&=\frac{1\cdot\frac1{100}}{1\cdot\frac1{100}+\frac1{1024}\cdot\frac{99}{100}}\\[4pt]
&=\frac{1024}{1024+99}\\[4pt]
&=\boxed{\frac{1024}{1123}\approx91.18\%}.
\end{aligned}
$$

The same evidence, a likelihood ratio of 1,024 to 1, now faces prior odds of only 99 to 1 against the biased coin. The posterior odds are therefore 1,024 to 99, which makes the biased coin very likely.

</details>
