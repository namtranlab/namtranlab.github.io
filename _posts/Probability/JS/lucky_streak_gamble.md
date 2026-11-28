# Lucky Streak Gamble

## Question

You repeatedly roll a fair six-sided die. A roll of 1 through 5 is added to your total. You may stop at any time and keep your total. If you ever roll a 6, your total resets to 0 and the game ends. What stopping rule maximizes your expected score, and what is that maximum expected value?

Assume rolls are independent, and you decide whether to roll again after seeing each result.

## Hint

1. With current total $s$, compare stopping with rolling exactly once more and then stopping. What is the expected total after one more roll?
2. Find the values of $s$ for which one more roll increases the expected total.
3. Once the rule says stop, can rolling ever lead to a position where the rule says continue? Use this to argue the one-step rule is optimal.
4. Compute the expected score of that rule by working backward from the stopping totals.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

The optimal rule is to **keep rolling while your total is below 15, and stop as soon as it reaches 15 or more**. The maximum expected score is

$$
\boxed{\frac{2893395172951}{470184984576}\approx6.15}.
$$

### 1. Compare stopping with one more roll

With total $s$, one more roll gives $s+k$ for $k=1,\ldots,5$, each with probability $\frac16$, and 0 with probability $\frac16$:

$$
\mathbb E[\text{total after one roll}]=\frac16\sum_{k=1}^5(s+k)=\frac{5s+15}6.
$$

### 2. Find when one more roll helps

Rolling once more beats stopping when

$$
\frac{5s+15}6>s\quad\Longleftrightarrow\quad s<15.
$$

The expected gain from the dice is $\frac{15}6=2.5$, while the expected loss is $\frac s6$. At $s=15$ they balance exactly, so stopping and rolling are equally good there.

### 3. Why this one-step rule is optimal

Once $s\ge15$, any further roll either ends the game or increases the total, which keeps it at least 15. So once stopping is favorable, it stays favorable after any continuation. For such problems, the rule “stop as soon as one more step does not help” is optimal. Below 15, rolling once more already increases the expected total, so stopping early can never be optimal.

### 4. Compute the value of the rule

Let $V(s)$ be the expected final score from total $s$ under the rule. Then $V(s)=s$ for $s\ge15$, and

$$
V(s)=\frac16\sum_{k=1}^5V(s+k)\qquad(s<15),
$$

since a 6 gives 0. Working backward from $s=14$ down to $s=0$ is mechanical but long, so a short exact computation finishes it:

```python
from fractions import Fraction as F
from functools import lru_cache

@lru_cache(None)
def V(s):
    if s >= 15:
        return F(s)          # stop and keep the total
    return sum(V(s + k) for k in range(1, 6)) / 6   # a 6 contributes 0

print(V(0), float(V(0)))     # exact recurrence, not a simulation
```

The result is

$$
V(0)=\frac{2893395172951}{470184984576}\approx6.15.
$$

### 5. Interpret the result

Stopping at 15 does not mean you usually end with 15. Many games end with a 6 and a score of 0, which pulls the average down to about 6.15. The threshold comes from a simple balance: one more roll gains 2.5 on average and risks losing your whole total with probability $\frac16$, which is worth it only while $\frac s6<2.5$.

</details>
