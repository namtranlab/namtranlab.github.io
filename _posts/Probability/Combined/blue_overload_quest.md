# Blue Overload Quest

## Question

A basket holds 2 red orbs and 1 blue orb. On each turn, one orb is drawn at random and replaced by a blue orb, whatever its color. What is the expected number of draws until all the orbs are blue?

Assume each orb in the basket is equally likely to be drawn on every turn, independently of the past.

**Variant (SIG):** 20 cards show the numbers 1 to 10, each twice. Each turn you draw 2 cards at random; a matching pair is removed, otherwise both are returned. What is the expected number of turns until no cards remain?

Asked at: Citadel, SIG.
Difficulty: Medium (main question medium, SIG variant medium).

## Hint

1. Describe the basket by the number of red orbs. How does this number change after a draw?
2. With $r$ red orbs, what is the probability that a draw turns a red orb blue?
3. The time spent at each red count is geometric. Add the expected times.
4. **Variant:** With $k$ pairs left, what is the chance that a draw is a matching pair? Add the expected waits stage by stage.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Track the number of red orbs

The basket always holds 3 orbs. Drawing a red orb replaces it with a blue one, so the red count drops by 1. Drawing a blue orb replaces it with another blue one, so nothing changes. The red count goes $2\to1\to0$.

### 2. Find the waiting time at each stage

With $r$ red orbs, a draw is red with probability $\frac r3$. The number of draws until the next red one is geometric with mean $\frac3r$:

| Red orbs | Probability a draw is red | Expected draws in this stage |
|---:|---:|---:|
| 2 | $\frac23$ | $\frac32$ |
| 1 | $\frac13$ | $3$ |

### 3. Add the stages

By linearity of expectation,

$$
\mathbb E[\text{draws}]=\frac32+3=\boxed{\frac92=4.5}.
$$

### 4. Interpret the result

The last red orb is the slowest to find, since it is drawn only one time in three. This is the same structure as the coupon collector problem: the final stages dominate the total waiting time. With $n$ orbs of which $r$ start red, the same argument gives $n\left(\frac1r+\frac1{r-1}+\cdots+1\right)$.

### 5. Variant: removing matching pairs

With $k$ pairs left there are $\binom{2k}2=k(2k-1)$ possible draws, $k$ of them matching, so a turn succeeds with probability $\frac1{2k-1}$ and the stage lasts $2k-1$ turns on average. Adding the stages,

$$
\mathbb E[\text{turns}]=\sum_{k=1}^{10}(2k-1)=10^2=\boxed{100}.
$$

</details>
