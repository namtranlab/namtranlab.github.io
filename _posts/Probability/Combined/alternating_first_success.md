# Alternating First Success

## Question

Two players take turns, and the first to succeed wins. Answer each of the following:

1. You and a companion play Russian roulette with one bullet in six chambers, spinning before every turn. Your companion goes first. What is your probability of winning? (Jane Street)
2. Annie and Bob take turns flipping biased coins, Annie first. Annie’s coin shows heads with probability $\frac13$ and Bob’s with probability $\frac25$. The first to flip heads wins. What is Annie’s probability of winning? (Optiver)

Treat part 1 as an abstract probability puzzle. Assume all turns are independent.

**Variant (SIG):** (a) Two players alternately roll a fair die and keep a running total; whoever first makes the total a multiple of 7 wins. You may choose to go first or second. What is your winning probability with the better choice? (b) Player 1 wins on a roll of 1 or 2; otherwise Player 2 rolls and wins on 3 to 6; otherwise the game repeats. What is the larger of the two players’ winning probabilities? (The source of (a) says “a factor of 7”, read here as a multiple of 7.)

**Variant (Squarepoint Capital):** Player A flips a coin with heads probability $p$; player B flips a fair coin. A goes first, they alternate, and the first heads wins. If both players are equally likely to win, what is $p$?

Difficulty: Medium (part 1 medium, part 2 medium, SIG variant medium, new-firm variants medium).

## Hint

1. Consider one round: the first player’s turn, then the second player’s turn if needed. What is the probability that both fail?
2. If both fail, the game is back where it started. Write an equation for the first player’s winning probability.
3. In part 1, “winning” means your companion is the one who fires the bullet. Which player is “succeeding” on each turn?
4. **Variant:** In (a), can the very first roll make the total a multiple of 7? After that, how many faces work on each roll?
5. **Variants:** Set the first player’s winning probability equal to $\frac12$ and solve for $p$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. You win the roulette game | $\frac6{11}\approx54.55\%$ |
| 2. Annie wins | $\frac59\approx55.56\%$ |

### 1. The general formula

Let the first player succeed with probability $a$ per turn and the second with probability $b$. One round ends with the first player winning with probability $a$, and restarts with probability $(1-a)(1-b)$. So

$$
\boxed{P(\text{first player wins})=\frac a{1-(1-a)(1-b)}}.
$$

### 2. Solve the roulette game

Your companion goes first and loses with probability $\frac16$ on each turn, which is a win for you. You win when your companion fires first:

$$
P(\text{you win})=\frac{1/6}{1-\left(\frac56\right)^2}=\frac{1/6}{11/36}=\boxed{\frac6{11}}.
$$

### 3. Solve the coin game

Annie goes first with $a=\frac13$ and $b=\frac25$:

$$
P(\text{Annie wins})=\frac{1/3}{1-\frac23\cdot\frac35}=\frac{1/3}{3/5}=\boxed{\frac59}.
$$

### 4. Check by summing rounds

In part 2, Annie wins in round $r$ with probability $\left(\frac25\right)^{r-1}\frac13$, and the geometric series gives $\frac59$. In part 1, you win if your companion fires on turn 1, 3, 5, …, giving $\frac16\left(1+\frac{25}{36}+\left(\frac{25}{36}\right)^2+\cdots\right)=\frac6{11}$.

### 5. Interpret the result

Going first is an advantage when succeeding is good (Annie wins despite her worse coin) and a disadvantage when succeeding is bad (in roulette, the second player wins more often). The game ends with probability 1, since the chance of surviving $m$ rounds shrinks geometrically.

### 6. Variant: two more alternating games

(a) The first roll gives a total from 1 to 6, so it can never win. After that, whatever the total, exactly one face makes it a multiple of 7, so every later roll wins with probability $\frac16$. The second player is effectively first to try:

$$
P(\text{second player wins})=\frac{1/6}{1-\left(\frac56\right)^2}=\boxed{\frac6{11}},
$$

so choose to go second.

(b) With $a=\frac13$ and $b=\frac23$, the formula gives $p_1=\frac{1/3}{1-\frac23\cdot\frac13}=\frac37$ and $p_2=\frac47$, so the larger is $\boxed{\frac47}$.

### 7. Variant: a fair game with an unfair coin

$\frac{p}{1-(1-p)\frac12}=\frac12$ gives $\frac{2p}{1+p}=\frac12$, so $p=\boxed{\frac13}$. Going first is worth exactly the difference between a $\frac13$ coin and a fair one.

</details>
