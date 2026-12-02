# At Least Once

## Question

Answer each of the following:

1. Which gives a better chance: at least one 6 in 4 rolls of one die, or at least one double 6 in 24 rolls of two dice? Answer 1 for the first, 2 for the second, or 3 if they are equal. (Jane Street, Goldman Sachs)
2. An archer hits with probability $\frac34$ per shot. What is the probability of at least one hit in 3 shots? (Citadel, Belvedere Trading)
3. Three darts land uniformly on a dartboard of radius 3 ft. What is the probability that at least one lands within 1 ft of the center? (Citadel, Belvedere Trading, DRW)
4. Alex rolls two dice $n$ times. What is the largest $n$ for which the probability of a total of 4 or less on at least one roll is below 0.5? (Citadel)

Assume all attempts are independent.

**Variant (IMC):** A bag holds 6 marbles of different colors, including one blue and one green. You draw 4 times with replacement. What is the probability of seeing blue at least once and green at least once?

**Variant (Old Mission):** At a college, 30% of students major in English, 45% in History and 15% in both. What percentage major in neither?

Difficulty: Easy (part 1 easy, part 2 easy, part 3 easy, part 4 easy, new-firm variants easy).

## Hint

1. **Complement:** “At least once” is the complement of “never”. With success probability $s$ per attempt, what is the probability of never succeeding in $n$ attempts?
2. **Single-attempt probabilities:** Find $s$ in each part: a 6, a double 6, a hit, landing in the inner circle (use areas), a total of 4 or less.
3. **Comparing:** Compute $1-(1-s)^n$ for each case. In part 4, test small $n$.
4. **Variants:** “At least one of each” and “neither” call for inclusion-exclusion on the complements.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Better game | Game 1 ($51.77\%$ vs. $49.14\%$) |
| 2. Archer, 3 shots | $\frac{63}{64}\approx98.44\%$ |
| 3. Dart in the inner circle | $\frac{217}{729}\approx29.77\%$ |
| 4. Largest $n$ below 0.5 | $3$ |

### 1. Reminder: the complement rule

$$
\boxed{P(\text{at least one success in }n)=1-(1-s)^n}.
$$

### 2. The two dice games

$$
1-\left(\frac56\right)^4=\frac{671}{1296}\approx51.77\%,\qquad 1-\left(\frac{35}{36}\right)^{24}\approx49.14\%.
$$

So the first game is better: $\boxed{1}$.

### 3. The archer

$$
1-\left(\frac14\right)^3=\boxed{\frac{63}{64}}.
$$

### 4. The darts

A uniform dart lands in the inner circle with probability $\frac{\pi\cdot1^2}{\pi\cdot3^2}=\frac19$:

$$
1-\left(\frac89\right)^3=\boxed{\frac{217}{729}}.
$$

### 5. Totals of 4 or less

Six of the 36 outcomes total 4 or less, so $s=\frac16$. Then $1-\left(\frac56\right)^3\approx0.421$ and $1-\left(\frac56\right)^4\approx0.518$, so the largest $n$ is $\boxed{3}$.

### 6. Why the dice games are not equal

Multiplying, $4\times\frac16=24\times\frac1{36}=\frac23$, suggests the dice games are equal. That product is the expected **number** of successes, which counts games with several successes more than once. The complement rule gives the probability of at least one, and there the games differ. This is the Chevalier de Méré’s historical puzzle.

### 7. Variants: inclusion-exclusion

**Blue and green.** Missing blue has probability $\left(\frac56\right)^4$, missing green the same, and missing both $\left(\frac46\right)^4$:

$$
1-2\left(\frac56\right)^4+\left(\frac46\right)^4=\boxed{\frac{151}{648}}\approx23.3\%.
$$

**Majors.** $30\%+45\%-15\%=60\%$ major in at least one subject, so $\boxed{40\%}$ major in neither.

</details>
