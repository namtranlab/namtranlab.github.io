# Bust on Six

## Question

In each game a roll of 6 ends the game with nothing. Find the optimal strategy and its expected value:

1. You roll a fair die repeatedly, adding each roll of 1 to 5 to your total, and may stop at any time to keep the total. A 6 resets the total to 0 and ends the game. (Jane Street)
2. You roll a fair die. A 6 ends the game with nothing. Otherwise you may stop and take the value of that last roll, or roll again under the same rules. (Optiver)

Assume rolls are independent and you decide after seeing each roll.

**Variant (Two Sigma):** You roll a die until a 5 or a 6. On a 5 you collect the total of the earlier rolls; on a 6 you get nothing. You may also cash out at any time with your current total. With optimal play, what is the expected payout, to two decimal places?

Difficulty: Hard (part 1 hard, part 2 medium, new-firm variants hard).

## Hint

1. **Accumulating total:** With total $s$, compare stopping with rolling exactly once more. What is the expected total after one more roll?
2. **Why one step is enough:** Once stopping is better, can continuing ever lead back to a position where rolling is better?
3. **Last roll only:** The game looks the same before every roll, so it has one value $V$. After a roll $k\le5$, you take $\max(k,V)$. Write an equation for $V$.
4. **Solve:** Guess which rolls to keep, solve for $V$, and check the guess.
5. **Variants:** With total $s$, compare cashing out with one more roll: a 1 to 4 adds to $s$, a 5 pays $s$ anyway, and a 6 loses it.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Optimal rule | Expected value |
|---|---|---:|
| 1. Accumulating total | stop once the total is 15 or more | $\frac{2893395172951}{470184984576}\approx6.15$ |
| 2. Last roll only | keep 3 or more, roll again on 1 or 2 | $3$ |

### 1. One more roll in part 1

With total $s$, one more roll gives $s+k$ for $k=1,\ldots,5$ and 0 on a 6:

$$
\mathbb E[\text{total after one roll}]=\frac{5s+15}6,
$$

which beats $s$ exactly when $s<15$.

### 2. Why the one-step rule is optimal

Once $s\ge15$, any continuation either ends at 0 or keeps the total at least 15, so stopping stays favorable. Below 15, rolling once more already improves the expected total. So: roll while the total is below 15.

### 3. Value of part 1

Let $V(s)$ be the expected final score from total $s$. Then $V(s)=s$ for $s\ge15$ and $V(s)=\frac16\sum_{k=1}^5V(s+k)$ for $s<15$. Working backward from 14 to 0 is mechanical, so a short exact computation finishes it:

```python
from fractions import Fraction as F
from functools import lru_cache

@lru_cache(None)
def V(s):
    if s >= 15:
        return F(s)                                   # stop
    return sum(V(s + k) for k in range(1, 6)) / 6     # a 6 contributes 0

print(V(0), float(V(0)))   # exact recurrence, not a simulation
```

This gives $V(0)\approx\boxed{6.15}$.

### 4. Value of part 2

Keep 4 or 5 and roll again on 1 to 3:

$$
V=\frac{4+5}6+\frac36V\quad\Longrightarrow\quad V=\boxed{3}.
$$

With $V=3$, a roll of 3 is exactly as good as continuing, and keeping it gives the same equation solution, so the rule is consistent.

### 5. Interpret the result

In part 1 the risk grows with what you hold: a 6 wipes out the whole total, so you stop once the expected gain of 2.5 no longer covers the expected loss $\frac s6$. In part 2 the value of the game, 3, is also the keeping threshold: you keep a roll exactly when it is worth at least as much as starting over.

### 6. Variant: cashing out before a 6

One more roll keeps $s$ plus the roll on 1 to 4, pays $s$ on a 5, and loses $s$ on a 6:

$$
\mathbb E[\text{after one roll}]=\frac{4s+10}6+\frac s6=\frac{5s+10}6,
$$

which beats $s$ exactly when $s<10$. So roll while the total is below 10, and cash out at 10 or more. Evaluating this rule exactly, as in part 1, gives $\boxed{3.03}$.

</details>
