# Dice Bet Dilemma

## Question

A fair six-sided die is rolled, and you may bet on even or odd. For each 4 staked on even, you get back 6 if the result is even. For each 6 staked on odd, you get back 9 if the result is odd. Under the best strategy, how much should you stake?

Assume “get back” is the total returned, including your stake, and you may also bet on both outcomes or not at all.

**Variant (SIG):** A number $n$ is chosen uniformly from 2 to 10. You win $n$ if it is prime and lose $\frac n2$ if it is not. How much would you pay to play? Answer 0 if you would not play.

**Variant (Old Mission):** Two fair coins are tossed. You win 2 if exactly one shows heads and lose 7 if both show heads. What is your expected gain per play?

Asked at: Optiver, SIG, Old Mission.
Difficulty: Easy (main question easy, SIG variant easy, new-firm variants easy).

## Hint

1. Even and odd each have probability $\frac12$. What is the expected return per unit staked on each bet?
2. Could betting on both even and odd together guarantee a profit?
3. If every bet loses money on average, what is the best stake?
4. **Variant:** Compute the expected payoff. Would paying anything make sense if it is negative?
5. **Variants:** Exactly one head has probability $\frac12$ and two heads $\frac14$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Value the even bet

Stake 4: you get back 6 with probability $\frac12$ and nothing otherwise.

$$
\mathbb E[\text{net}]=\frac12\times6-4=-1,
$$

a loss of 25% of the stake.

### 2. Value the odd bet

Stake 6: you get back 9 with probability $\frac12$.

$$
\mathbb E[\text{net}]=\frac12\times9-6=-1.5,
$$

also a loss of 25% of the stake.

### 3. Check combinations

Betting 4 on even and 6 on odd costs 10 and returns either 6 or 9, so it loses for sure. Any mix of the two bets has negative expected value, because each component does.

### 4. State the answer

$$
\boxed{\text{stake }0}.
$$

### 5. Interpret the result

Both bets pay 1.5 times the stake on a fair 50% outcome, while a fair bet would pay 2 times. The payouts look generous in absolute terms, but they are the same unfavorable odds in disguise, so the best strategy is not to play.

### 6. Variant: a prime-number bet

The primes 2, 3, 5, 7 add up to 17; the others 4, 6, 8, 9, 10 add up to 37 and cost half that:

$$
\mathbb E=\frac{17-18.5}9=-\frac16<0,
$$

so you should pay $\boxed{0}$ and not play.

### 7. Variant: a coin bet

$\mathbb E=\frac12\times2-\frac14\times7=\boxed{-0.75}$, a losing game.

</details>
