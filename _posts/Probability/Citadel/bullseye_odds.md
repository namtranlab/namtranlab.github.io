# Bullseye Odds

## Question

Answer each of the following:

1. An archer hits the target on any single shot with probability $\frac34$. What is the probability that she hits it at least once in her next three shots?
2. Three darts land at random on a circular dartboard made of concentric circles with radii 1 ft, 2 ft and 3 ft. Given that every dart lands on the board, what is the probability that at least one lands inside the inner circle of radius 1 ft?
3. Alex rolls a pair of dice $n$ times. Let $p$ be the probability that the total is 4 or less on at least one roll. What is the largest $n$ for which $p<0.5$?

Assume all shots, darts and rolls are independent. In part 2, each dart is uniformly distributed over the area of the board.

A related Jane Street note, Dice Duel Dilemma, uses the same complement idea.

## Hint

1. **At least once:** Use the complement. What is the probability of failing on every attempt?
2. **Archer:** Find the probability of missing all three shots.
3. **Darts:** For a uniform point on the board, the probability of landing in a region is its share of the area. What fraction of the board is the inner circle?
4. **Dice:** How many of the 36 outcomes have total 4 or less? Write $p$ as a function of $n$ and test small values.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Archer hits at least once in 3 | $\frac{63}{64}\approx98.44\%$ |
| 2. At least one dart in the inner circle | $\frac{217}{729}\approx29.77\%$ |
| 3. Largest $n$ with $p<0.5$ | $3$ |

### 1. Reminder: the complement rule for “at least one”

If each of $n$ independent attempts succeeds with probability $s$, then all fail with probability $(1-s)^n$, so

$$
\boxed{P(\text{at least one success})=1-(1-s)^n}.
$$

### 2. Calculate part 1

The archer misses a shot with probability $\frac14$:

$$
P(\text{at least one hit})=1-\left(\frac14\right)^3=\boxed{\frac{63}{64}\approx98.44\%}.
$$

### 3. Find the dart’s success probability

A dart is uniform over the board of radius 3, so landing in the inner circle has probability equal to the area ratio:

$$
s=\frac{\pi\cdot1^2}{\pi\cdot3^2}=\frac19.
$$

The middle ring does not matter.

### 4. Calculate part 2

$$
P(\text{at least one in the inner circle})=1-\left(\frac89\right)^3=1-\frac{512}{729}=\boxed{\frac{217}{729}\approx29.77\%}.
$$

### 5. Find the dice success probability

A total of 4 or less comes from $(1,1)$, $(1,2)$, $(2,1)$, $(1,3)$, $(2,2)$, $(3,1)$: 6 of 36 outcomes, so $s=\frac16$ and

$$
p_n=1-\left(\frac56\right)^n.
$$

### 6. Calculate part 3

$p_n$ increases with $n$, so we need the last $n$ below 0.5:

| $n$ | $p_n$ |
|---:|---:|
| 3 | $1-\frac{125}{216}=\frac{91}{216}\approx0.421$ |
| 4 | $1-\frac{625}{1296}=\frac{671}{1296}\approx0.518$ |

Therefore, the largest $n$ is

$$
\boxed{3}.
$$

### 7. Interpret the result

All three parts reduce to one move: compute the chance that **nothing** happens, which multiplies across independent attempts. Adding the single-attempt probabilities instead overcounts, as Dice Duel Dilemma explains.

</details>
