# Shuffling Ascent

## Question

A 52-card deck has a particular card $B$ at the bottom. Each move takes the top card and inserts it at a uniformly random position in the deck. What is the expected number of moves until $B$ is first on top?

Assume the source’s move is “take the top card and reinsert it in one of the 52 positions uniformly at random” (it may go back on top), and positions are numbered 1 (top) to 52 (bottom).

Asked at: DRW.

Difficulty: Hard.

## Hint

1. Track $B$’s position $i$. Removing the top card moves $B$ up to $i-1$. When does the reinsertion push it back down?
2. Find the probability that $B$ moves up one place in a single move.
3. The time spent at each position is geometric. Add the expected times from position 52 to position 1.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. One move from position i

Removing the top card lifts $B$ to position $i-1$. The card is reinserted into one of 52 positions: if it goes above $B$, $B$ is pushed back to $i$; if it goes below $B$, $B$ stays at $i-1$. The positions below $B$ number $52-(i-1)=53-i$, so

$$
P(\text{B moves up})=\frac{53-i}{52}.
$$

### 2. Expected time at each position

The number of moves to leave position $i$ is geometric with mean $\frac{52}{53-i}$.

### 3. Add the stages

$$
\mathbb E[\text{moves}]=\sum_{i=2}^{52}\frac{52}{53-i}=52\sum_{j=1}^{51}\frac1j=52H_{51}\approx\boxed{235}.
$$

### 4. Interpret the result

This is a coupon-collector sum in disguise: $B$ climbs quickly at first, when many positions lie below it, and slowly near the top, where only the bottom few positions help. If the move were defined differently, for example inserting among only the 51 positions below the top, the same method applies with different probabilities.

</details>
