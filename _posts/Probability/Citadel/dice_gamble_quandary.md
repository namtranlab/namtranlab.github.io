# Dice Gamble Quandary

## Question

You roll two fair dice. If both show 6, you win 100. If exactly one shows 6, you lose $x$. Otherwise, you roll both dice again, and keep rolling until you get either a double 6 or exactly one 6. What is the largest $x$ for which the game has non-negative expected value?

Assume all rolls are independent.

A related Jane Street note, Even Odd Duel, uses the same idea of conditioning on the roll that ends the game.

## Hint

1. Find the probabilities of a double 6, exactly one 6, and no 6 on a single roll of two dice.
2. Rolls with no 6 only delay the result. Given that a roll ends the game, what is the probability that it is a win?
3. Write the expected value in terms of $x$ and set it to be non-negative.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Classify a single roll

Of the 36 outcomes:

| Outcome | Count | Probability |
|---|---:|---:|
| Double 6 | 1 | $\frac1{36}$ |
| Exactly one 6 | 10 | $\frac{10}{36}$ |
| No 6 | 25 | $\frac{25}{36}$ |

### 2. Condition on the roll that ends the game

Rolls with no 6 change nothing, and the game ends with probability 1. Given that a roll ends the game, it is a double 6 with probability

$$
\frac{1}{1+10}=\frac1{11},
$$

and exactly one 6 with probability $\frac{10}{11}$.

### 3. Write the expected value

$$
\mathbb E[\text{value}]=\frac1{11}\times100-\frac{10}{11}\times x.
$$

### 4. Solve for the largest x

$$
\frac{100-10x}{11}\ge0\quad\Longleftrightarrow\quad x\le\boxed{10}.
$$

### 5. Interpret the result

A single 6 is ten times as likely as a double 6, so the loss can be at most a tenth of the prize. The rerolls make the game longer but do not change the odds, because they never decide anything.

</details>
