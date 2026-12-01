# Weighted Die Strategy

## Question

Two players, A and B, play a game with a 12-sided die numbered 1 through 12. The probability of rolling 12 is 40%, while the remaining 11 numbers share the remaining 60% equally. Before the die is rolled, A chooses a number and then B chooses a different number. The player whose number is closer to the roll wins. If the roll is equidistant from the two choices, the die is rolled again. What numbers should A and B choose to maximize their probability of winning?

Assume choices are integers from 1 through 12, both players play optimally, and rerolls are independent with the same probabilities and unchanged player choices.

Asked at: Jane Street.
Difficulty: Hard.

## Hint

1. Express the probability of each die result using a common denominator.
2. If A chooses $a$, consider B’s choices $a-1$ and $a+1$. Which rolls does each choice win? Can either produce a tie?
3. Consider why moving farther from A on the same side cannot improve B’s winning probability, even with rerolls after ties.
4. A should choose a number that minimizes B’s best response. Compare the probability mass below and above A’s choice.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

The optimal choices are

$$
\boxed{\text{A chooses 10, and B chooses 9.}}
$$

Their winning probabilities are

$$
\boxed{P(A\text{ wins})=\frac{28}{55}\approx50.91\%,\qquad
P(B\text{ wins})=\frac{27}{55}\approx49.09\%.}
$$

### 1. Write the probabilities as fractions

Let $X$ be the die result. For each integer $i$ from 1 through 11,

$$
P(X=i)=\frac{0.60}{11}=\frac3{55}.
$$

For 12,

$$
P(X=12)=0.40=\frac{22}{55}.
$$

### 2. Find B’s best response to A’s choice

Suppose A chooses $a$.

- If B chooses $a-1$, B wins on every roll below $a$.
- If B chooses $a+1$, B wins on every roll above $a$.

These choices are considered when they are within 1 through 12. Neither permits a tie, because the midpoint between adjacent integers is not an integer.

Moving farther away on a given side gives up some outcomes that the adjacent choice would win. We must also check that rerolls after ties do not make a farther choice better.

### 3. Why a farther choice cannot improve B’s chance

Suppose a farther choice gives B one-roll winning probability $w$ and tie probability $t$. Let $q$ be B’s eventual winning probability. After a tie, the same game restarts, so

$$
q=w+tq.
$$

Solving gives

$$
q=\frac{w}{1-t}.
$$

The adjacent choice on the same side wins on every result that would have been either a win or a tie for the farther choice. Its winning probability is therefore at least $w+t$.

Also,

$$
w+t-\frac{w}{1-t}
=\frac{t(1-w-t)}{1-t}\ge0,
$$

because $w+t\le1$. Thus the adjacent choice is at least as good, even accounting for tie rerolls.

B’s best winning probability against A’s choice $a$ is consequently

$$
\boxed{\max\{P(X<a),P(X>a)\}}.
$$

At an endpoint, the unavailable side has probability zero and can be ignored. A should minimize this maximum, thereby maximizing A’s own winning probability.

### 4. Compare the relevant choices

| A’s choice | B’s win probability choosing immediately below | B’s win probability choosing immediately above | B’s best choice |
|---|---:|---:|---:|
| 9 | $24/55$ | $28/55$ | 10 |
| 10 | $27/55$ | $25/55$ | 9 |
| 11 | $30/55$ | $22/55$ | 10 |

For example, when A chooses 10:

- B choosing 9 wins on rolls 1 through 9, with probability $9\cdot3/55=27/55$.
- B choosing 11 wins on rolls 11 and 12, with probability $3/55+22/55=25/55$.

Therefore, B prefers 9.

No other A choice is better:

- If A chooses 9 or less, B can win with probability at least $28/55$ by choosing immediately above A.
- If A chooses 11 or more, B can win with probability at least $30/55$ by choosing immediately below A.

A choosing 10 limits B’s best winning probability to $27/55$, so 10 is A’s optimal choice.

### 5. Calculate the final outcome

With A choosing 10 and B choosing 9:

- B wins on rolls 1 through 9.
- A wins on rolls 10, 11, and 12.
- There are no ties.

Hence,

$$
P(A\text{ wins})=\frac3{55}+\frac3{55}+\frac{22}{55}
=\boxed{\frac{28}{55}\approx50.91\%},
$$

$$
P(B\text{ wins})=9\cdot\frac3{55}
=\boxed{\frac{27}{55}\approx49.09\%}.
$$

</details>
