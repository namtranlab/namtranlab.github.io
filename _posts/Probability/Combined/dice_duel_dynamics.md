# Dice Duel Dynamics

## Question

Four people each roll a fair six-sided die. The person with the highest roll teams up with the person with the lowest roll, and the two people with the middle rolls form the other team. The team with the larger combined total wins, and the payoff is the difference between the two totals. Determine the probability of each outcome (the highest-plus-lowest team wins, the middle team wins, or a tie) and the expected payoff.

Assume the rolls are independent. With ties in the rolls, sort the four values and pair the largest with the smallest; this does not affect the totals. Measure the payoff as the signed difference (highest-plus-lowest total minus middle total), and also report the expected winning margin, its absolute value.

Asked at: Jane Street.
Difficulty: Hard.

## Hint

1. Sort the rolls as $s_1\le s_2\le s_3\le s_4$, and let $D=(s_1+s_4)-(s_2+s_3)$.
2. Replace every roll $x$ by $7-x$. This is another equally likely outcome. What happens to the sorted order, and to $D$?
3. Use this symmetry to relate the probabilities of the two teams winning, and to find the expected signed payoff.
4. The tie probability and the expected margin need counting. Enumerate the $6^4=1296$ outcomes, or count sorted patterns with $s_2-s_1=s_4-s_3$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Quantity | Value |
|---|---:|
| Highest-plus-lowest team wins | $\frac{10}{27}\approx37.04\%$ |
| Middle team wins | $\frac{10}{27}\approx37.04\%$ |
| Tie | $\frac7{27}\approx25.93\%$ |
| Expected signed payoff $\mathbb E[D]$ | $0$ |
| Expected winning margin $\mathbb E\lvert D\rvert$ | $\frac{203}{162}\approx1.25$ |

### 1. Define the payoff

Sort the four rolls as $s_1\le s_2\le s_3\le s_4$. The team totals are $s_1+s_4$ and $s_2+s_3$, and

$$
D=(s_1+s_4)-(s_2+s_3).
$$

The highest-plus-lowest team wins if $D>0$, the middle team wins if $D<0$, and the result is a tie if $D=0$.

### 2. Use the reflection symmetry

Replacing each roll $x$ by $7-x$ maps every outcome to another equally likely outcome. It reverses the sorted order: the new smallest value is $7-s_4$, and the new largest is $7-s_1$. The new difference is

$$
D'=\bigl((7-s_4)+(7-s_1)\bigr)-\bigl((7-s_3)+(7-s_2)\bigr)=-D.
$$

So $D$ and $-D$ have the same distribution. It follows that

$$
P(D>0)=P(D<0),\qquad \mathbb E[D]=\boxed{0}.
$$

Neither team has an advantage.

### 3. Count the ties

Symmetry fixes the two winning probabilities to be equal but does not give their value. That needs the tie probability. A tie means $s_2-s_1=s_4-s_3$: the gaps at the two ends of the sorted rolls are equal. Counting these outcomes by hand is possible but error-prone, so a short exhaustive enumeration is the most reliable way to finish:

```python
from itertools import product
from fractions import Fraction as F

dist = {}
for r in product(range(1, 7), repeat=4):  # all 1296 equally likely outcomes
    s = sorted(r)
    d = (s[0] + s[3]) - (s[1] + s[2])
    dist[d] = dist.get(d, 0) + 1

print(sorted(dist.items()))  # exact counts, not a simulation
```

The counts are:

| $D$ | $-5$ | $-4$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Outcomes | 4 | 20 | 60 | 136 | 260 | 336 | 260 | 136 | 60 | 20 | 4 |

The table is symmetric, as Step 2 predicts.

### 4. Calculate the probabilities

$$
P(\text{tie})=\frac{336}{1296}=\boxed{\frac7{27}},
$$

and each team wins with probability

$$
\frac12\left(1-\frac7{27}\right)=\frac{480}{1296}=\boxed{\frac{10}{27}}.
$$

### 5. Calculate the expected winning margin

Using the table,

$$
\mathbb E|D|=\frac{2(1\times260+2\times136+3\times60+4\times20+5\times4)}{1296}=\frac{1624}{1296}=\boxed{\frac{203}{162}\approx1.25}.
$$

### 6. Interpret the result

The game is fair: each team wins equally often, and the expected signed payoff is zero. Ties are common, about one game in four, because small equal gaps at both ends of the sorted rolls are likely. When a team does win, the margin is usually 1 or 2.

</details>
