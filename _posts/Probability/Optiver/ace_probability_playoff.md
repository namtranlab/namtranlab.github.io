# Ace Probability Playoff

## Question

In a tennis game, scores go 0, 15, 30, 40. A player at 40 wins the game with the next point unless the opponent is also at 40. At 40-40 (deuce), the next point gives a player the advantage; if the player with the advantage wins the following point, they win the game, and if they lose it, the score returns to deuce. Novak and Carlos are at 30-30, and Novak wins each point with probability 0.6, independently. What is the probability that Novak wins the game?

Assume points are independent with the same probability throughout.

A related Citadel note, Basketball Decider, uses the same “win by two” formula.

## Hint

1. From deuce, look at the next two points. Which pairs end the game, and which pair returns to deuce?
2. Find the probability $D$ that Novak wins from deuce.
3. From 30-30, list what the next two points can do. What state does a split take you to?
4. Do you notice anything about 30-30 compared with deuce?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

Let $p=0.6$ be Novak’s probability of winning a point and $q=0.4$ Carlos’s.

### 1. Solve deuce

From deuce, two Novak points win the game, two Carlos points lose it, and a split returns to deuce. Splits only restart the same situation, so

$$
D=\frac{p^2}{p^2+q^2}=\frac{0.36}{0.36+0.16}=\frac9{13}.
$$

### 2. Analyze 30-30

From 30-30, the next two points give:

- **Novak wins both** (probability $p^2=0.36$): 40-30, then game to Novak.
- **Carlos wins both** (probability $q^2=0.16$): game to Carlos.
- **One each** (probability $2pq=0.48$): 40-40, which is deuce.

### 3. Calculate the probability

$$
P(\text{Novak wins})=p^2+2pq\,D=0.36+0.48\times\frac9{13}=\frac{4.68+4.32}{13}=\boxed{\frac9{13}\approx69.23\%}.
$$

### 4. Interpret the result

30-30 is equivalent to deuce: in both cases a player needs two more points than the opponent, and a split leads to deuce. So the answer equals the deuce probability. Novak wins 60% of points but about 69% of games from this position, because winning by two amplifies a per-point edge.

</details>
