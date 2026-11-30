# Basketball Decider

## Question

Answer each of the following:

1. Alice and Bob both start with 0 points. In each game, Alice wins with probability 30%, independently of other games. The winner of a game gains 1 point and the loser loses 1 point. The first player to reach 2 points wins the match. What is the probability that Alice wins the match?
2. Player 1 starts with 1 unit and Player 2 with 2 units. A coin lands heads with probability $\frac23$ on each flip. On heads, Player 2 gives 1 unit to Player 1; on tails, Player 1 gives 1 unit to Player 2. What is the probability that Player 2 runs out first, so that Player 1 wins?

Assume all games and flips are independent, and play continues until someone wins.

## Hint

1. **Basketball:** Alice’s score is always the negative of Bob’s. Restate the match as a walk that starts at 0 and stops at $+2$ or $-2$.
2. **Basketball:** Look at games in pairs. After two games from a tied score, what can happen, and when does the situation repeat?
3. **Coin game:** Let $a_i$ be Player 1’s winning probability when Player 1 holds $i$ units. Condition on the next flip to write equations for $a_1$ and $a_2$.
4. **Coin game:** Use the boundary values $a_0=0$ and $a_3=1$, then solve.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Alice wins the match | $\frac9{58}\approx15.52\%$ |
| 2. Player 1 wins | $\frac47\approx57.14\%$ |

### 1. Restate the basketball match as a walk

Each game moves Alice’s score up or down by 1, and Bob’s score is always its negative, since every game adds 1 to one score and subtracts 1 from the other. So the match is a walk starting at 0 that ends when Alice’s score reaches $+2$ (Alice wins) or $-2$ (Bob wins).

### 2. Look at pairs of games

From a score of 0, the next two games give:

- **Alice wins both** (probability $p^2=0.09$): Alice reaches 2 and wins.
- **Bob wins both** (probability $q^2=0.49$): Bob wins.
- **One each** (probability $2pq=0.42$): the score returns to 0, and the match effectively restarts.

### 3. Calculate the basketball answer

Restarts do not change the odds, so only the deciding pairs matter:

$$
P(\text{Alice wins})=\frac{p^2}{p^2+q^2}=\frac{0.09}{0.09+0.49}=\boxed{\frac9{58}\approx15.52\%}.
$$

Alice wins 30% of single games but only about 16% of matches, because needing two net wins amplifies Bob’s advantage.

### 4. Set up the coin game equations

The two players hold 3 units in total. Let $a_i$ be Player 1’s winning probability when Player 1 holds $i$ units, so $a_0=0$ and $a_3=1$. Conditioning on the next flip,

$$
a_1=\frac23a_2+\frac13a_0=\frac23a_2,\qquad a_2=\frac23a_3+\frac13a_1=\frac23+\frac13a_1.
$$

### 5. Solve the coin game

Substituting the second equation into the first,

$$
a_1=\frac23\left(\frac23+\frac13a_1\right)=\frac49+\frac29a_1\quad\Longrightarrow\quad\frac79a_1=\frac49\quad\Longrightarrow\quad a_1=\boxed{\frac47\approx57.14\%}.
$$

### 6. Check with the gambler’s ruin formula

For a walk that gains 1 with probability $p$ and loses 1 with probability $q=1-p$, starting at $i$ and stopping at 0 or $N$, the probability of reaching $N$ is

$$
\boxed{\frac{1-(q/p)^i}{1-(q/p)^N}}\qquad(p\ne q).
$$

With $q/p=\frac12$, $i=1$, $N=3$, this gives $\frac{1-\frac12}{1-\frac18}=\frac47$, matching Step 5. Part 1 is the same formula with $i=2$, $N=4$ and $q/p=\frac73$.

</details>
