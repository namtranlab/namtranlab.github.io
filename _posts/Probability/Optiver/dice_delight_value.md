# Dice Delight Value

## Question

You are paid the value shown on a fair six-sided die, and you decide after each roll whether to keep it. Answer each of the following:

1. You may reroll once, but then you must keep the second result. What is the game worth?
2. You may reroll up to twice: after the first or second roll you may stop, and the third roll, if taken, must be kept. What is the game worth?
3. You roll a fair 8-sided die once. You may keep it or roll a fair 12-sided die once and keep that instead. What is your expected payout under the best strategy?

Assume rolls are independent and the game’s worth is its expected payout under optimal play.

A related Jane Street note, Dicey Decisions, solves part 1 and a 100-sided variant.

## Hint

1. **Work backward:** The last roll must be kept, so its value is the plain average of the die.
2. **One step earlier:** Keep a result only if it beats the value of continuing. Average over the six outcomes to get the value of that stage.
3. **Two rerolls:** Repeat the same step once more with the new continuation value.
4. **Two different dice:** Compare each 8-sided result with the average of a 12-sided die.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Rule | Value |
|---|---|---:|
| 1. One optional reroll | keep 4 or more | $\frac{17}4=4.25$ |
| 2. Two optional rerolls | keep 5 or more on the first roll | $\frac{14}3\approx4.67$ |
| 3. 8-sided, then optional 12-sided | keep 7 or 8 | $\frac{27}4=6.75$ |

### 1. Value the last roll

A roll you must keep is worth its average, $\frac{1+\cdots+6}6=3.5$.

### 2. Solve part 1

With one reroll left, keep a first roll above 3.5, that is 4, 5 or 6:

$$
V_1=\frac{4+5+6}6+\frac36\times3.5=2.5+1.75=\boxed{\frac{17}4}.
$$

### 3. Solve part 2

With two rerolls left, continuing is worth $V_1=4.25$. Keep the first roll only if it is 5 or 6:

$$
V_2=\frac{5+6}6+\frac46\times\frac{17}4=\frac{11}6+\frac{17}6=\boxed{\frac{14}3\approx4.67}.
$$

### 4. Solve part 3

A 12-sided die averages $\frac{13}2=6.5$. Keep the 8-sided result if it is 7 or 8:

$$
V=\frac{7+8}8+\frac68\times6.5=\frac{15}8+\frac{39}8=\boxed{\frac{27}4=6.75}.
$$

### 5. Interpret the result

Each extra option raises the value but by less each time: 3.5, then 4.25, then 4.67. The keeping threshold also rises, because the option to continue becomes more valuable. Part 3 shows the same rule with different dice: the second die is better on average, so you switch unless the first roll is already high.

</details>
