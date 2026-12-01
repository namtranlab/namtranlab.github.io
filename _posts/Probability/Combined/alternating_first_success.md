# Alternating First Success

## Question

Two players take turns, and the first to succeed wins. Answer each of the following:

1. You and a companion play Russian roulette with one bullet in six chambers, spinning before every turn. Your companion goes first. What is your probability of winning? (Jane Street)
2. Annie and Bob take turns flipping biased coins, Annie first. Annie’s coin shows heads with probability $\frac13$ and Bob’s with probability $\frac25$. The first to flip heads wins. What is Annie’s probability of winning? (Optiver)

Treat part 1 as an abstract probability puzzle. Assume all turns are independent.

Difficulty: Medium (part 1 medium, part 2 medium).

## Hint

1. Consider one round: the first player’s turn, then the second player’s turn if needed. What is the probability that both fail?
2. If both fail, the game is back where it started. Write an equation for the first player’s winning probability.
3. In part 1, “winning” means your companion is the one who fires the bullet. Which player is “succeeding” on each turn?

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

</details>
