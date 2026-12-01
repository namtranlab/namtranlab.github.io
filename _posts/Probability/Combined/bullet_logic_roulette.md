# Bullet Logic Roulette

## Question

You and a companion are engaged in a game of Russian Roulette. The revolver has six chambers, with two bullets placed next to each other. At the start, the cylinder is spun randomly. Your companion takes the first turn and survives. You then decide whether to spin the cylinder again or leave it as is before your turn. What is the probability difference in your survival between choosing to spin and not to spin the cylinder?

Treat this as an abstract probability puzzle. Assume a spin selects each chamber with equal probability, and without another spin the mechanism advances to the next chamber in a fixed direction.

Asked at: Jane Street.
Difficulty: Medium.

## Hint

1. Represent the chambers in a circle using two adjacent bullet positions and four empty positions.
2. After a fresh random spin, what fraction of all chambers are empty?
3. Without another spin, use the information that the first chamber was empty. Of the four possible empty starting chambers, how many are followed by another empty chamber?
4. Subtract the two survival probabilities. Express the result as a fraction or a difference in percentage points.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Represent the chamber arrangement

Label the chambers in firing order:

$$
B,\ B,\ E,\ E,\ E,\ E,
$$

where $B$ means a bullet and $E$ means an empty chamber. The sequence wraps around from the last chamber to the first.

### 2. Survival probability after another spin

A fresh random spin makes all six chambers equally likely, regardless of the first outcome. Four of the six chambers are empty, so

$$
P(\text{survival}\mid\text{spin})=\frac46=\frac23.
$$

### 3. Survival probability without another spin

The companion’s survival tells us that the first chamber was empty. Since the original spin was random, each of the four empty chambers is equally likely to have been that first chamber.

Number the chambers 1 through 6 in the order shown above:

| First chamber, known to be empty | Next chamber | Next chamber empty? |
|---|---|---|
| 3 | 4 | Yes |
| 4 | 5 | Yes |
| 5 | 6 | Yes |
| 6 | 1 | No |

Three of the four possible empty starting chambers are followed by another empty chamber. Therefore,

$$
P(\text{survival}\mid\text{no spin})=\frac34.
$$

### 4. Calculate the difference

Subtract the survival probability with another spin from the probability without another spin:

$$
\frac34-\frac23
=\frac9{12}-\frac8{12}
=\boxed{\frac1{12}}.
$$

In this model, the survival probability without another spin is higher by $8\frac13$ percentage points: $75\%$ versus $66\frac23\%$.

</details>
