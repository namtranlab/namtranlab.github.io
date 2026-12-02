# Win By Two

## Question

Answer each of the following:

1. Alice and Bob start at 0 points. Alice wins each game with probability 30%; the winner gains a point and the loser loses one. The first to reach 2 points wins. What is the probability that Alice wins? (Citadel, Optiver)
2. Player 1 has 1 unit and Player 2 has 2. On each flip, heads (probability $\frac23$) moves one unit from Player 2 to Player 1, and tails moves one unit the other way. What is the probability that Player 1 wins everything? (Citadel, Optiver, SIG, Old Mission, Squarepoint Capital)
3. In tennis, Novak and Carlos are at 30-30 and Novak wins each point with probability 0.6. With the usual deuce and advantage rules, what is the probability that Novak wins the game? (Optiver, Goldman Sachs)

Assume all games, flips and points are independent.

**Variant (Five Rings, Goldman Sachs):** A symmetric random walk on the points 0 to 10 starts at 6 and stops at 0 or 10. What is the probability of reaching 10 first?

**Variant (Akuna Capital, Five Rings, Goldman Sachs):** Vishnu has 1000 and Jason has 500. On each fair coin flip, one pays the other 1. What is the probability that Jason runs out first?

**Variant (Five Rings):** A table tennis game is at 10-10 and must be won by 2 points. You win each point with probability 40%. What is your chance of winning?

**Variant (IMC):** A dancer stands 3 cm from the left edge of a 20 cm platform and steps 10 cm left or right with equal probability, falling off once past either edge. What is the expected number of steps until it falls?

Difficulty: Medium (part 1 medium, part 2 medium, part 3 medium, new-firm variants medium).

## Hint

1. **Pairs of points:** When a player must get two ahead, look at the next two points. Which pairs decide, and which return to a tie?
2. **Tennis:** From 30-30, a split of the next two points leads to deuce. How does 30-30 compare with deuce?
3. **Gambler’s ruin:** For part 2, let $a_i$ be Player 1’s winning chance with $i$ units. Condition on the next flip and use $a_0=0$, $a_3=1$.
4. **Variants:** For a fair walk the probability of hitting a target is proportional to distance; for the table tennis game, use the win-by-two formula; for the platform, list the few positions the dancer can occupy.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Alice wins | $\frac9{58}\approx15.52\%$ |
| 2. Player 1 wins | $\frac47\approx57.14\%$ |
| 3. Novak wins from 30-30 | $\frac9{13}\approx69.23\%$ |

### 1. The win-by-two formula

From a tied position where one player needs two more points than the other, two points for the first player win, two for the second lose, and a split returns to the tie. Splits only restart the same situation, so

$$
\boxed{P(\text{win})=\frac{p^2}{p^2+q^2}}.
$$

### 2. Apply it to the basketball match

Alice’s score is always minus Bob’s, so reaching 2 points means getting two games ahead. With $p=0.3$, $q=0.7$:

$$
P=\frac{0.09}{0.09+0.49}=\boxed{\frac9{58}}.
$$

### 3. Apply it to tennis

From 30-30, two Novak points win, two Carlos points lose, and a split gives deuce, which is the same win-by-two situation. So 30-30 is equivalent to deuce:

$$
P=\frac{0.36}{0.36+0.16}=\boxed{\frac9{13}}.
$$

### 4. Solve the gambler’s ruin

$$
a_1=\frac23a_2,\qquad a_2=\frac23+\frac13a_1\quad\Longrightarrow\quad a_1=\frac49+\frac29a_1\quad\Longrightarrow\quad a_1=\boxed{\frac47}.
$$

### 5. The general gambler’s ruin formula

Starting at $i$ and stopping at 0 or $N$, with $r=\frac qp\ne1$,

$$
P(\text{reach }N)=\frac{1-r^i}{1-r^N}.
$$

Part 2 is $i=1$, $N=3$, $r=\frac12$. Parts 1 and 3 are $i=2$, $N=4$: for example, with $r=\frac73$, $\frac{1-(7/3)^2}{1-(7/3)^4}=\frac9{58}$.

### 6. Interpret the result

Needing a two-point margin amplifies any per-point edge: Alice wins 30% of games but only about 16% of matches, and Novak wins 60% of points but about 69% of games from 30-30.

### 7. Variants: more walks and margins

**Fair walks.** With $p=q$, the chance of reaching $N$ before 0 from $i$ is $\frac iN$: from 6 out of 10 it is $\boxed{\frac35}$; Jason, holding 500 of the 1500 total, goes broke first with probability $\boxed{\frac23}$.

**Table tennis.** $\dfrac{0.4^2}{0.4^2+0.6^2}=\boxed{\frac4{13}}\approx30.8\%$.

**Platform.** The dancer can only be at 3 cm or 13 cm; from 3 a left step falls off, and from 13 a right step falls off. So $E_3=1+\frac12E_{13}$ and $E_{13}=1+\frac12E_3$, giving $E_3=\boxed{2}$ steps.

</details>
