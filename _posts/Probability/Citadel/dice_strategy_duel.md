# Dice Strategy Duel

## Question

Answer each of the following:

1. A fair six-sided die is rolled. You earn the face value if it is odd and double the face value if it is even. You may roll once more, in which case you must keep the second result. What are your expected earnings under the optimal strategy?
2. Two fair six-sided dice are rolled. You may keep the product of the two numbers, or pay 4 to roll both dice again and keep the new product. What are your expected winnings under the optimal strategy?

Assume rolls are independent. In part 2, only one paid reroll is allowed, and the expected winnings subtract the 4 if you reroll.

A related Jane Street note, Dicey Decisions, solves the plain one-reroll die game.

## Hint

1. **Keep or reroll:** You decide after seeing the first result. Compare it with the expected value of rerolling, after any cost.
2. **Doubled evens:** List the six possible earnings and their average.
3. **Products:** Find the average product of two dice. What is a reroll worth after paying 4?
4. **Products:** Count the products below the threshold and add up the rest.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Optimal rule | Expected value |
|---|---|---:|
| 1. Doubled evens | Keep 8 or 12 | $7$ |
| 2. Products, reroll costs 4 | Keep products of 9 or more | $\frac{125}9\approx13.89$ |

### 1. List the earnings for part 1

| Face | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Earnings | 1 | 4 | 3 | 8 | 5 | 12 |

The average is $\frac{33}6=5.5$, which is the value of a forced second roll.

### 2. Calculate part 1

Keep the first result only if it beats 5.5, that is, keep 8 or 12 and reroll otherwise:

$$
\mathbb E=\frac{8+12}6+\frac46\times5.5=\frac{20}6+\frac{22}6=\boxed{7}.
$$

### 3. Value a reroll in part 2

The product of two independent dice has mean $3.5\times3.5=12.25$. After paying 4, a reroll is worth $12.25-4=8.25$. Keep a product if it is more than 8.25, that is, 9 or more.

### 4. Count the low products

Products of 8 or less come from 16 of the 36 outcomes, and those products add up to 73. All 36 products add up to $21\times21=441$, so the kept products add up to $441-73=368$.

### 5. Calculate part 2

$$
\mathbb E=\frac{368}{36}+\frac{16}{36}\times8.25=\frac{368+132}{36}=\boxed{\frac{125}9\approx13.89}.
$$

If unlimited paid rerolls were allowed, the best rule would keep products of 11 or more, worth $\frac{263}{17}\approx15.47$.

### 6. Interpret the result

Both parts follow the rule from Dicey Decisions: keep what you have when it beats the expected value of continuing, after costs. Doubling the even faces makes the high results 8 and 12 much more valuable, so it is worth rerolling everything else, including a 5.

</details>
