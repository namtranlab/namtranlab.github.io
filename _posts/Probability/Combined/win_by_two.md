# Win By Two

## Question

Answer each of the following:

1. Alice and Bob start at 0 points. Alice wins each game with probability 30%; the winner gains a point and the loser loses one. The first to reach 2 points wins. What is the probability that Alice wins? (Citadel, Optiver)
2. Player 1 has 1 unit and Player 2 has 2. On each flip, heads (probability $\frac23$) moves one unit from Player 2 to Player 1, and tails moves one unit the other way. What is the probability that Player 1 wins everything? (Citadel, Optiver, SIG)
3. In tennis, Novak and Carlos are at 30-30 and Novak wins each point with probability 0.6. With the usual deuce and advantage rules, what is the probability that Novak wins the game? (Optiver)

Assume all games, flips and points are independent.

Difficulty: Medium (part 1 medium, part 2 medium, part 3 medium).

## Hint

1. **Pairs of points:** When a player must get two ahead, look at the next two points. Which pairs decide, and which return to a tie?
2. **Tennis:** From 30-30, a split of the next two points leads to deuce. How does 30-30 compare with deuce?
3. **Gambler’s ruin:** For part 2, let $a_i$ be Player 1’s winning chance with $i$ units. Condition on the next flip and use $a_0=0$, $a_3=1$.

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

</details>
