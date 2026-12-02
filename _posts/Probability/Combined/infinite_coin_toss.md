# St. Petersburg Game

## Question

A fair coin is tossed until the first heads, which comes on toss $n$. Answer each of the following:

1. The payout is $2^n$. What is the fair value of the game? Answer $-1$ if it is infinite. (Akuna Capital, Belvedere Trading, Goldman Sachs, IMC, Squarepoint Capital)
2. The payout is $\min(64,2^n)$. What is the expected payout? (Goldman Sachs)

Assume tosses are independent.

Difficulty: Medium (part 1 medium, part 2 easy).

## Hint

1. The first heads comes on toss $n$ with probability $2^{-n}$. What does each $n$ contribute to the expectation?
2. **Uncapped:** Does the series converge?
3. **Capped:** For which $n$ is the payout 64? Sum those terms separately.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Uncapped payout | $\infty$, so $-1$ |
| 2. Payout capped at 64 | $7$ |

### 1. The uncapped game

Each $n$ contributes $2^{-n}\cdot2^n=1$, so

$$
\mathbb E=\sum_{n\ge1}1=\infty,\qquad\text{answer }\boxed{-1}.
$$

### 2. The capped game

For $n\le6$ the payout is $2^n$, contributing 1 each; for $n\ge7$ it is 64, contributing $64\sum_{n\ge7}2^{-n}=64\cdot2^{-6}=1$:

$$
\mathbb E=6+1=\boxed{7}.
$$

### 3. Interpret the result

This is the St. Petersburg paradox: the fair value is infinite, yet nobody would pay much to play. Any realistic cap on the payout makes the value small: each doubling of the cap adds only 1 to it.

</details>
