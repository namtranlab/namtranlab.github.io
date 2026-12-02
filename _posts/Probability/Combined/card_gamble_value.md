# Card Gamble Value

## Question

You have ten cards, each numbered from 1 to 10, placed face down. You randomly pick one card and see its number. You can either receive a payment of 3.50 or take the card’s number as your payout. What is the fair value for participating in this game?

Asked at: Jane Street.
Difficulty: Easy.

## Hint

1. You see the card’s number before choosing your payout. For each number, which option pays more?
2. Separate the cards into those for which you take the fixed payment and those for which you take the card’s number.
3. Each card is equally likely. Average the payouts under your optimal choices to find the fair entry price.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Choose the better payout after seeing the card

Let $X$ be the card’s number. Your optimal payout is

$$
\max(3.50,X).
$$

- For cards 1, 2, and 3, take the fixed payment of 3.50.
- For cards 4 through 10, take the card’s number.

The choice is made after observing the card, so you can choose differently for different outcomes.

### 2. Calculate the expected payout

Each card has probability $1/10$. Therefore,

$$
\begin{aligned}
\mathbb E[\text{payout}]
&=\frac1{10}\sum_{k=1}^{10}\max(3.50,k)\\
&=\frac{3(3.50)+(4+5+6+7+8+9+10)}{10}\\
&=\frac{10.50+49}{10}\\
&=\boxed{5.95}.
\end{aligned}
$$

### 3. Interpret the fair value

The fair entry price is the expected payout, so it is **5.95**. Paying this amount gives an expected net profit of zero:

$$
\mathbb E[\text{net profit}]=5.95-5.95=0.
$$

</details>
