# Equitable Odds Challenge

## Question

You can bet on a football match. Team Alpha pays odds of 2:1, so a winning stake of 1 returns 3 (a net gain of 2). Team Beta pays 3:1 and a draw pays 10:1. Let $A$, $B$ and $C$ be the smallest whole-dollar stakes on Alpha, Beta and the draw that give the same profit whatever the result. What is that profit? If betting is unwise, the answer is 0.

Assume you may bet on all three outcomes at once, and returns include the stake.

**Variant (SIG):** A stock will either double or halve in value by tomorrow. You can also bet with a friend at 1:1 odds on its direction. Let $A$ and $B$ be the smallest whole-dollar amounts you invest in the stock and bet on it falling, so that your profit is the same either way. What is that profit? (Two SIG questions ask this in slightly different words.)

**Variant (Goldman Sachs):** A Spanish bookmaker quotes odds of 3:2 for Spain to win a match, and a German bookmaker quotes 4:3 for Spain to win. How can you bet to lock in the best guaranteed return?

Asked at: Optiver, SIG, Goldman Sachs.
Difficulty: Medium (main question medium, SIG variant medium, new-firm variants medium).

## Hint

1. Write the total returned for each outcome: $3A$, $4B$ and $11C$. For the same profit in every case, how must these compare?
2. Find the smallest whole numbers with $3A=4B=11C$.
3. Subtract the total stake. Is the profit positive?
4. As a check, add up the implied probabilities $\frac13+\frac14+\frac1{11}$. What does a sum below 1 mean?
5. **Variant:** Write your profit if the stock doubles and if it halves, then set them equal.
6. **Variants:** Turn each quote into an implied probability. Bet on Spain where it is cheaper and against Spain where that is cheaper, in proportion to the implied probabilities.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Equalize the returns

The profit is the return minus the total stake $A+B+C$. It is the same for every outcome exactly when the returns are equal:

$$
3A=4B=11C.
$$

### 2. Find the smallest whole stakes

The common return must be a multiple of $3$, $4$ and $11$, so the smallest is $\operatorname{lcm}(3,4,11)=132$:

$$
A=44,\qquad B=33,\qquad C=12.
$$

### 3. Calculate the profit

The total stake is $44+33+12=89$, and every outcome returns 132:

$$
\text{profit}=132-89=\boxed{43}.
$$

### 4. Check with implied probabilities

Odds returning $r$ per unit imply a probability of $\frac1r$. Here

$$
\frac13+\frac14+\frac1{11}=\frac{44+33+12}{132}=\frac{89}{132}<1.
$$

A sum below 1 means the odds are too generous overall, and spreading stakes in proportion to these implied probabilities locks in a profit. This is an **arbitrage**.

### 5. Interpret the result

Bookmakers normally set odds whose implied probabilities add to more than 1, their margin. When they add to less than 1, betting on every outcome in the right proportions is risk-free, and the guaranteed return on the 89 staked is about 48%.

### 6. Variant: hedging a stock with an even-odds bet

If the stock doubles, the investment gains $A$ and the bet loses $B$; if it halves, the investment loses $\frac A2$ and the bet wins $B$. Equal profits require

$$
A-B=B-\frac A2\quad\Longleftrightarrow\quad B=\frac34A,
$$

so the smallest whole amounts are $A=4$ and $B=3$, and the profit is $4-3=\boxed{1}$ in either case. A riskless profit exists because the stock’s moves are lopsided (+100% or −50%) while the bet pays even odds.

### 7. Variant: two bookmakers

Read “odds $a:b$ for Spain” as an implied probability $\frac a{a+b}$: $\frac35$ in Spain and $\frac47$ in Germany. Bet **on** Spain in Germany (cost $\frac47$ per unit of payout) and **against** Spain in Spain (cost $1-\frac35=\frac25$ per unit of payout). Staking $\frac47$ and $\frac25$ returns 1 either way for a total stake of $\frac{34}{35}$, a guaranteed return of $\frac1{34}\approx\boxed{2.9\%}$.

</details>
