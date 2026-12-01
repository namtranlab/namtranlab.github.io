# Coin Flip Dynamics

## Question

To simulate an event with probability $\frac13$, toss a fair coin twice. HH means the event occurs; HT or TH means it does not; TT means you start over with two new tosses. What is the expected number of tosses needed?

Assume tosses are independent.

A related Jane Street note, Dice Fusion Fun, uses the same accept-or-repeat idea with dice.

## Hint

1. Each round uses 2 tosses. What is the probability that a round gives an answer?
2. The number of rounds is geometric. What is its mean?
3. Multiply by the tosses per round. As a check, why does the method give probability $\frac13$?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Probability that a round decides

A round of two tosses decides the outcome unless it is TT:

$$
P(\text{round decides})=1-\frac14=\frac34.
$$

### 2. Expected number of rounds

The number of rounds is geometric with success probability $\frac34$, so it has mean $\frac43$.

### 3. Expected number of tosses

Each round uses 2 tosses:

$$
\mathbb E[\text{tosses}]=2\times\frac43=\boxed{\frac83\approx2.67}.
$$

### 4. Check that the method is correct

Given that a round decides, the outcomes HH, HT and TH are equally likely, so the event occurs with probability $\frac13$, as required.

### 5. Interpret the result

Rejection sampling trades extra tosses for exact probabilities. Here a quarter of the rounds are wasted, which costs $\frac23$ of a toss on top of the 2 needed for one round.

</details>
