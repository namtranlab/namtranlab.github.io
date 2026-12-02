# Roll Dollar Deeds

## Question

Answer each of the following:

1. You roll a fair six-sided die and win its value in dollars. What should you pay to play so that the expected net result is zero?
2. Each card in a standard deck is worth its rank (A = 1, J = 11, Q = 12, K = 13), and hearts are worth double. What is the expected value of a randomly drawn card?
3. A stack has 35 cards labeled 1 through 35. Each card drawn pays 5 times its number. What is the expected reward for drawing 2 cards, with replacement?
4. A container holds one 100 bill, three 20 bills and four 10 bills. You draw 7 bills at random without replacement. What is the expected total value?

Assume all draws and rolls are uniformly random.

**Variant (Belvedere Trading):** Three fair dice are rolled. What is the expected value of the product of the three numbers?

Asked at: Optiver, Belvedere Trading, Old Mission.
Difficulty: Easy (part 1 easy, part 2 easy, part 3 easy, part 4 easy, new-firm variants easy).

## Hint

1. **Fair price:** The fair price of a game is its expected payout.
2. **Hearts:** Find the average rank, then add the extra value contributed by hearts.
3. **Linearity:** For several draws, add the expected value of each draw. Does it matter whether draws are with or without replacement?
4. **Bills:** Each bill is left behind with the same probability. Use linearity on the bills that are taken, or on the one that is not.
5. **Variants:** For independent variables, the expectation of a product is the product of the expectations.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Fair price of a die roll | $3.5$ |
| 2. Card with doubled hearts | $8.75$ |
| 3. Two cards from 35 | $180$ |
| 4. Seven of eight bills | $175$ |

### 1. Reminder: linearity of expectation

$$
\boxed{\mathbb E[X_1+\cdots+X_n]=\mathbb E[X_1]+\cdots+\mathbb E[X_n]},
$$

for any random variables, independent or not.

### 2. Calculate part 1

The fair price is the expected payout:

$$
\frac{1+2+\cdots+6}6=\boxed{3.5}.
$$

### 3. Calculate part 2

The rank is uniform on 1 to 13, with mean 7. A heart (probability $\frac14$) adds its rank again, so

$$
\mathbb E[\text{value}]=7+\frac14\times7=\boxed{8.75}.
$$

### 4. Calculate part 3

Each draw pays 5 times a uniform number from 1 to 35, with mean $5\times18=90$. Two draws give

$$
2\times90=\boxed{180}.
$$

Linearity means the answer would be the same without replacement.

### 5. Calculate part 4

The 8 bills total $100+3\times20+4\times10=200$. Drawing 7 of 8 leaves exactly one bill behind, and each bill is equally likely to be the one left. So each bill is taken with probability $\frac78$:

$$
\mathbb E[\text{total}]=\frac78\times200=\boxed{175}.
$$

### 6. Interpret the result

All four parts are linearity of expectation. The fair price of a game is its expected payout, and expected totals add up item by item, so there is no need to list the many possible combinations of cards or bills.

### 7. Variant: the product of three dice

By independence, $\mathbb E[XYZ]=3.5^3=\boxed{42.875}$.

</details>
