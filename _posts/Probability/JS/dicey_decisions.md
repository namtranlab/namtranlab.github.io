# Dicey Decisions

## Question

Answer each of the following:

1. A casino offers a game with a six-sided die that pays the number rolled. You roll once. If you are satisfied, you collect that payout. Otherwise, you may roll a second time and must accept the second result. What is the fair value of this game?
2. A 100-sided die is numbered 1 through 100. You roll it and see the result. You can either keep that value in dollars, or pay one dollar to discard it and roll again, keeping the second result no matter what. What is the fair price to play if you use the optimal strategy?

Assume the dice are fair, rolls are independent, and the fair value is the expected payout under the optimal strategy. In part 2, the payout is the kept value minus any reroll cost.

A related existing note, Optimal Die Strategy, allows unlimited paid rerolls. Here only one reroll is allowed, so the decision is a single comparison.

## Hint

1. **Six-sided die:** If you reroll, what is your expected payout? Keep the first roll only when it beats that value.
2. **Six-sided die:** Average the payout over the six possible first rolls under that rule.
3. **100-sided die:** Rerolling is worth the expected second roll minus the cost. Which first rolls are worth keeping?
4. **100-sided die:** Split the expected payout into the kept first rolls and the rerolled cases.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Optimal rule | Fair value |
|---|---|---:|
| 1. Six-sided die | Keep 4, 5 or 6 | $\frac{17}4=4.25$ |
| 2. 100-sided die, reroll costs 1 | Keep 50 or more | $\frac{12501}{200}=62.505$ |

### 1. Value the second roll

A second roll must be accepted, so its expected value is the plain average of a die. For a six-sided die,

$$
\mathbb E[\text{second roll}]=\frac{1+2+\cdots+6}6=3.5.
$$

### 2. Choose the keeping rule for the six-sided die

After seeing the first roll $x$, keep it if $x>3.5$ and reroll if $x<3.5$. So you keep 4, 5 or 6, and reroll 1, 2 or 3.

### 3. Calculate the fair value for the six-sided die

$$
\mathbb E[\text{payout}]=\frac{4+5+6}6+\frac36\times3.5=2.5+1.75=\boxed{\frac{17}4=4.25}.
$$

The option to reroll adds 0.75 to the value of a single roll.

### 4. Choose the keeping rule for the 100-sided die

The second roll has mean $\frac{1+100}2=50.5$, but it costs one dollar, so rerolling is worth

$$
50.5-1=49.5.
$$

Keep the first roll $x$ if $x>49.5$, that is, if $x\ge50$. Reroll if $x\le49$.

### 5. Calculate the fair value for the 100-sided die

The kept rolls 50 through 100 contribute their values, each with probability $\frac1{100}$. The 49 rerolled cases each contribute 49.5:

$$
\begin{aligned}
\mathbb E[\text{payout}]
&=\frac{50+51+\cdots+100}{100}+\frac{49}{100}\times49.5\\[4pt]
&=\frac{3825}{100}+\frac{2425.5}{100}\\[4pt]
&=\boxed{\frac{12501}{200}=62.505}.
\end{aligned}
$$

### 6. Verify the threshold

Keeping from a threshold $t$ gives an expected payout of $\frac1{100}\left[\sum_{k=t}^{100}k+(t-1)\times49.5\right]$. Near the optimum:

| Threshold $t$ | 48 | 49 | 50 | 51 | 52 |
|---|---:|---:|---:|---:|---:|
| Expected payout | 62.485 | 62.500 | 62.505 | 62.500 | 62.485 |

The maximum is at $t=50$, as the comparison in Step 4 predicts.

### 7. Interpret the result

In both games, the rule is to compare what you hold with what you **expect** to get by continuing, after subtracting any cost. Past costs are irrelevant, and only the comparison at the moment of decision matters. With unlimited rerolls, as in Optimal Die Strategy, the value of continuing itself depends on the strategy, so the threshold has to be found differently.

</details>
