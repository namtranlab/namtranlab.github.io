# Reroll or Keep

## Question

In each game you see a roll and then decide whether to keep it or roll again. Find the expected payout under the best strategy:

1. A six-sided die pays its value. You may reroll once, and must keep the second result. (Jane Street, Citadel, Optiver, SIG, Akuna Capital, Belvedere Trading, DRW, Goldman Sachs, Hudson River Trading, Transmarket Group)
2. As in part 1, but you may reroll up to twice; a third roll, if taken, must be kept. (Optiver, SIG, Akuna Capital, Belvedere Trading, DRW, Goldman Sachs, Hudson River Trading, Transmarket Group)
3. A 100-sided die pays its value. You may pay 1 to reroll once and must keep the second result. (Jane Street)
4. A six-sided die pays the face value if it is odd and double the face value if it is even. You may reroll once. (Citadel)
5. Two six-sided dice pay the product of their values. You may pay 4 to reroll both once. (Citadel)
6. An 8-sided die pays its value. You may instead roll a 12-sided die once and take that. (Optiver)

Assume fair dice, independent rolls, and payouts net of any reroll cost.

Difficulty: Medium (part 1 easy, part 2 medium, part 3 medium, part 4 medium, part 5 medium, part 6 easy).

## Hint

1. **Work backward:** A roll you must keep is worth its plain average. Subtract any cost to get the value of continuing.
2. **Keep or reroll:** Keep the current result exactly when it is higher than the value of continuing.
3. **Several rerolls:** With two rerolls left, continuing is worth the value of the one-reroll game, so repeat the step.
4. **Unusual payoffs:** For doubled evens or products, list the possible payouts and their average first.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Rule | Value |
|---|---|---:|
| 1. One reroll, six-sided | keep 4 or more | $\frac{17}4=4.25$ |
| 2. Two rerolls, six-sided | keep 5 or more first, then 4 or more | $\frac{14}3\approx4.67$ |
| 3. One paid reroll, 100-sided | keep 50 or more | $\frac{12501}{200}=62.505$ |
| 4. Doubled evens | keep 8 or 12 | $7$ |
| 5. Products, reroll costs 4 | keep 9 or more | $\frac{125}9\approx13.89$ |
| 6. 8-sided or 12-sided | keep 7 or 8 | $\frac{27}4=6.75$ |

### 1. The general rule

If continuing is worth $C$ (the average of what you would get, minus any cost), the best decision after seeing $x$ is to keep $x$ when $x>C$. So the value of a stage is the average of $\max(x,C)$ over the possible results $x$.

### 2. Six-sided die with one reroll

A forced roll is worth 3.5, so keep 4, 5 or 6:

$$
V_1=\frac{4+5+6}6+\frac36\times3.5=\boxed{\frac{17}4}.
$$

### 3. Six-sided die with two rerolls

Now continuing is worth $V_1=4.25$, so keep only 5 or 6 on the first roll:

$$
V_2=\frac{5+6}6+\frac46\times\frac{17}4=\boxed{\frac{14}3}.
$$

### 4. 100-sided die with a paid reroll

A reroll is worth $50.5-1=49.5$, so keep 50 or more:

$$
V=\frac{50+51+\cdots+100}{100}+\frac{49}{100}\times49.5=\frac{3825+2425.5}{100}=\boxed{62.505}.
$$

### 5. Doubled evens

The payouts for faces 1 to 6 are $1,4,3,8,5,12$, with average 5.5. Keep only 8 or 12:

$$
V=\frac{8+12}6+\frac46\times5.5=\boxed{7}.
$$

### 6. Product of two dice with a paid reroll

The product averages $3.5^2=12.25$, so a reroll is worth $8.25$, and you keep products of 9 or more. The 16 products of 8 or less add up to 73, out of a total of 441 for all 36 outcomes:

$$
V=\frac{441-73}{36}+\frac{16}{36}\times8.25=\boxed{\frac{125}9}.
$$

With unlimited paid rerolls, the best rule would keep 11 or more, worth $\frac{263}{17}\approx15.47$.

### 7. Switching dice

A 12-sided die averages 6.5, so keep the 8-sided result only if it is 7 or 8:

$$
V=\frac{7+8}8+\frac68\times6.5=\boxed{\frac{27}4}.
$$

### 8. Interpret the result

Every part is the same comparison: what you hold against what you expect from continuing, after costs. Each extra option raises the value by less than the one before (3.5, 4.25, 4.67) and raises the bar for keeping. With unlimited rerolls the continuation value depends on the strategy itself, as in the Paid Rerolls card.

</details>
