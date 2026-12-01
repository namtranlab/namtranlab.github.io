# Dice Dilemma

## Question

Answer each of the following:

1. You roll a fair six-sided die repeatedly until a 5 or a 6 appears, which ends the game. If the final roll is a 5, you are paid the sum of all earlier rolls, which can only be 1, 2, 3 or 4. If the final roll is a 6, you are paid nothing. What is the expected payout?
2. You roll a fair six-sided die. If it shows 3 or more, you eat that many Brussels sprouts and the game ends. Otherwise, you eat that many sprouts and roll again, until the game ends. On average, how many sprouts do you eat?

Assume all rolls are independent.

Asked at: Citadel.
Difficulty: Medium (part 1 medium, part 2 medium).

## Hint

1. **Payout game:** Let $N$ be the number of rolls showing 1 to 4 before the game ends. What is its distribution and mean?
2. **Payout game:** Given that the game has ended, is the final roll being a 5 independent of the earlier rolls? Use this to split the expectation.
3. **Sprouts:** Let $S$ be the total eaten. Condition on the first roll to write an equation for $\mathbb E[S]$.
4. **Sprouts:** Alternatively, find the expected number of rolls and use Wald’s identity. Why does Wald’s identity fit part 2 but not part 1 directly?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Expected payout | $\frac52=2.5$ |
| 2. Expected sprouts | $\frac{21}4=5.25$ |

### 1. Describe the earlier rolls

Each roll is 1 to 4 with probability $\frac23$ and ends the game with probability $\frac13$. So the number $N$ of earlier rolls satisfies $P(N=n)=\left(\frac23\right)^n\frac13$, with mean

$$
\mathbb E[N]=\frac{2/3}{1/3}=2.
$$

Each earlier roll is uniform on $\{1,2,3,4\}$ with mean 2.5, so the earlier rolls sum to $2\times2.5=5$ on average.

### 2. Use independence of the final roll

The final roll is a 5 or a 6, each with probability $\frac12$, independently of how many rolls came before and what they were. So

$$
\mathbb E[\text{payout}]=P(\text{final roll is }5)\times\mathbb E[\text{sum of earlier rolls}]=\frac12\times5=\boxed{\frac52}.
$$

### 3. Check part 1 by first-step analysis

Let $V$ be the expected payout. On the first roll, with probability $\frac23$ you roll 1 to 4: that roll is paid only if the game later ends with a 5, worth $2.5\times\frac12$ on average, and the rest of the game is worth $V$ again. Otherwise the game ends with nothing from this roll:

$$
V=\frac23\left(\frac{2.5}2+V\right)\quad\Longrightarrow\quad\frac13V=\frac56\quad\Longrightarrow\quad V=\frac52.
$$

### 4. Solve part 2 by first-step analysis

Every roll is eaten, including the one that ends the game. Let $S$ be the total. The first roll averages 3.5, and with probability $\frac13$ (a roll of 1 or 2) the game restarts:

$$
\mathbb E[S]=3.5+\frac13\mathbb E[S]\quad\Longrightarrow\quad\mathbb E[S]=\boxed{\frac{21}4=5.25}.
$$

### 5. Check part 2 with Wald’s identity

The number of rolls $T$ is geometric with success probability $\frac23$, so $\mathbb E[T]=\frac32$. Wald’s identity gives $\mathbb E[S]=\mathbb E[T]\times3.5=5.25$. It applies here because **every** roll counts toward $S$. In part 1, only the earlier rolls count, and only when the game ends with a 5, so the independence argument of Step 2 is needed instead.

</details>
