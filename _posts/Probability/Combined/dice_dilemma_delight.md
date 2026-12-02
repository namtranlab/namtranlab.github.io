# Single Versus Average

## Question

You can choose between two games, each costing 4 to enter. In the first, you roll one fair six-sided die and are paid its value. In the second, you roll 100 fair six-sided dice and are paid the average of their values. Which choice is preferable?

Assume all dice are independent. Compare the games by their expected net payoff first, then by how the payoffs are spread out.

Asked at: Citadel.
Difficulty: Medium.

## Hint

1. Compute the expected payout of each game. Does averaging change the expectation?
2. Subtract the entry fee. Is either game worth playing on average?
3. The games differ in spread. What is the standard deviation of the average of 100 dice compared with one die?
4. In each game, what is the probability of at least breaking even?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Compare the expected payouts

One die pays 3.5 on average. The average of 100 dice also has expectation 3.5, because averaging does not change the mean:

$$
\mathbb E[\text{single}]=\mathbb E[\text{average}]=3.5.
$$

### 2. Subtract the entry fee

Both games have the same expected net payoff:

$$
3.5-4=-0.5.
$$

A risk-neutral player is indifferent, and neither game is worth playing for profit on average.

### 3. Compare the spreads

One die has variance $\frac{35}{12}$, so its standard deviation is about 1.71. The average of 100 independent dice has variance $\frac{35}{12}\div100$, so its standard deviation is about 0.171, ten times smaller.

### 4. Compare the chances of not losing

- **One die:** you break even or profit with a 4, 5 or 6, probability $\frac12$, and strictly profit with a 5 or 6, probability $\frac13$.
- **Average of 100 dice:** the average reaches 4 with probability about 0.18%, computed exactly by convolving the 100 dice.

### 5. State the answer

$$
\boxed{\text{equal expected value }(-0.5)\text{; the single die is preferable if you want a real chance of profit}}
$$

The average of 100 dice almost guarantees a loss of about 0.5. The single die has the same expected loss but gives a one-in-three chance of a profit. A risk-averse player who must play would choose the average for its predictability.

### 6. Interpret the result

Averaging removes risk without changing the mean. When the expected value is negative, removing risk also removes almost all chance of winning. This is why a gambler facing an unfavorable game should prefer high variance.

</details>
