# Dice Duality

## Question

Answer each of the following:

1. Emma has two six-sided dice numbered 1 to 6. One is fair; the other is weighted so that each face’s probability is proportional to its number. She rolls both. What is the probability that the total is odd?
2. Abdelrahman tosses 2 fair coins, and for each head he rolls a fair six-sided die. What is the probability that the total of the dice rolled is odd?

Assume all coins and dice are independent. In part 2, if no die is rolled, the total is 0, which is even.

A related Jane Street note, Coin Flip Paradox, shows why one fair component makes the parity a fair coin flip.

## Hint

1. **Two dice:** The total is odd exactly when the two dice have different parities. Condition on the weighted die’s parity.
2. **Two dice:** What is the chance that the fair die is even?
3. **Coins and dice:** Condition on the number of heads, 0, 1 or 2. For each case, what is the chance that the total is odd?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Fair die plus weighted die | $\frac12$ |
| 2. Dice rolled for each head | $\frac38$ |

### 1. Use the fair die in part 1

Whatever the weighted die shows, the total is odd exactly when the fair die has the opposite parity. The fair die is odd or even with probability $\frac12$ each, independently of the weighted die. So

$$
P(\text{odd total})=\boxed{\frac12}.
$$

The weighting does not matter.

### 2. Condition on heads in part 2

The number of heads is 0, 1 or 2 with probabilities $\frac14$, $\frac12$, $\frac14$:

- **No heads:** no dice, total 0, which is even.
- **One head:** one fair die, odd with probability $\frac12$.
- **Two heads:** two fair dice, whose total is odd with probability $\frac12$, by the argument of Step 1.

### 3. Calculate part 2

$$
P(\text{odd total})=\frac14\times0+\frac12\times\frac12+\frac14\times\frac12=\boxed{\frac38}.
$$

### 4. Interpret the result

Once at least one fair die is rolled, the parity of the total is a fair coin flip, whatever else is added. The only way to lose that symmetry is to roll no dice at all, which in part 2 happens a quarter of the time and always gives an even total. That pulls the answer from $\frac12$ down to $\frac38$.

</details>
