# Die Dilemma

## Question

You roll a fair six-sided die. If it shows 6, the game ends and you get nothing. Otherwise you may stop and take the value $k$ of that roll, or roll again under the same rules. What is your expected gain under the best strategy?

Assume rolls are independent and you may continue as many times as you like.

A related Jane Street note, Lucky Streak Gamble, has the same risk of losing everything to a 6, but accumulates a total.

## Hint

1. Let $V$ be the value of the game before a roll. After rolling $k\in\{1,\ldots,5\}$, you choose the better of $k$ and $V$.
2. Write an equation for $V$ that averages over the six outcomes, with a 6 contributing 0.
3. Guess which values you should keep, solve the equation, and check that the guess is consistent.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Write the optimality equation

The game looks the same before every roll, so it has a single value $V$. After rolling $k\le5$ you take $\max(k,V)$, and a 6 gives 0:

$$
V=\frac16\sum_{k=1}^5\max(k,V).
$$

### 2. Guess a stopping set

Suppose you keep 4 or 5 and roll again on 1, 2 or 3:

$$
V=\frac{4+5}6+\frac36V\quad\Longrightarrow\quad\frac12V=\frac32\quad\Longrightarrow\quad V=3.
$$

### 3. Check consistency

With $V=3$, rolls of 1 and 2 are worth less than continuing, rolls of 4 and 5 are worth more, and a roll of 3 is exactly as good as continuing. Keeping 3 instead gives $V=\frac{3+4+5}6+\frac26V$, which also solves to $V=3$. So the guess is consistent, and

$$
\mathbb E[\text{gain}]=\boxed{3},
$$

with the rule: keep any roll of 3 or more, and roll again on 1 or 2.

### 4. Interpret the result

The value of the game, 3, is also the threshold for keeping: you keep a roll exactly when it is at least what the game is worth. The constant risk of a 6 keeps the value well below the 5 you could get by waiting for the top non-losing face.

</details>
