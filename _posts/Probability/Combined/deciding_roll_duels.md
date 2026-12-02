# Deciding Roll Duels

## Question

In each game, some rolls decide the outcome and the rest are rerolled. Answer each of the following:

1. Two fair dice are rolled repeatedly. An even total wins for you, a total of 7 wins for me, and any other odd total is rolled again. What is your probability of winning? (Jane Street)
2. Two fair dice are rolled. A double 6 wins 100; exactly one 6 loses $x$; anything else is rolled again until one of these happens. What is the largest $x$ that keeps the expected value non-negative? (Citadel)
3. Dave and Buster each roll a fair die. Buster wins on a tie, Dave wins if Buster’s die is higher, and they roll again if Dave’s is higher. What is the probability that Buster wins? (Optiver)
4. A red and a blue fair 10-sided die are rolled repeatedly until they match. Each roll where blue is at least 3 more than red earns 1. What are the expected total earnings? (Optiver)

Assume all rolls are independent.

**Variant (Two Sigma):** Two dice are rolled repeatedly. What is the probability that a sum of 5 appears before a sum of 2?

Difficulty: Medium (part 1 medium, part 2 medium, part 3 medium, part 4 medium, new-firm variants easy).

## Hint

1. **Count outcomes:** For each game, classify the outcomes of one roll into those that end the game in each way and those that cause a reroll.
2. **Ignore rerolls:** A reroll changes nothing. Given that a roll is decisive, what is the chance of each result?
3. **Expected value:** In part 2, write the expected value using the conditional probabilities and solve for $x$.
4. **Earnings before stopping:** In part 4, how many rolls are made on average, and what fraction of them earn? Wald’s identity applies.
5. **Variants:** Only rolls totaling 5 or 2 decide. Count their outcomes.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Even beats 7 | $\frac34$ |
| 2. Largest loss $x$ | $10$ |
| 3. Buster wins | $\frac27$ |
| 4. Expected earnings | $\frac{14}5=2.8$ |

### 1. The key idea

When a game repeats independent rounds until a decisive outcome, only the relative frequencies of the decisive outcomes matter:

$$
\boxed{P(\text{outcome }A\mid\text{game ends})=\frac{P(A)}{P(\text{decisive})}}.
$$

### 2. Even beats 7

An even total has 18 of 36 outcomes and a 7 has 6:

$$
P(\text{you win})=\frac{18}{18+6}=\boxed{\frac34}.
$$

### 3. The largest fair loss

A double 6 has 1 outcome and exactly one 6 has 10. Given a decisive roll, you win with probability $\frac1{11}$:

$$
\frac{100}{11}-\frac{10x}{11}\ge0\quad\Longleftrightarrow\quad x\le\boxed{10}.
$$

### 4. Buster’s chances

Ties have 6 outcomes and “Buster higher” has 15; the other 15 are rerolls:

$$
P(\text{Buster wins})=\frac6{6+15}=\boxed{\frac27}.
$$

### 5. Earnings before the game ends

Blue exceeds red by at least 3 in $7+6+\cdots+1=28$ of 100 pairs, and the game ends on the 10 matching pairs. The number of rolls has mean 10, and each roll earns with probability $\frac{28}{100}$ (the final matching roll earns nothing automatically). By Wald’s identity,

$$
\mathbb E[\text{earnings}]=10\times\frac{28}{100}=\boxed{\frac{14}5}.
$$

### 6. Interpret the result

Rerolls make these games longer but never change who is favored. The answers depend only on counting outcomes: 18 against 6, 1 against 10, 6 against 15, and 28 earning outcomes for every 10 ending ones.

### 7. Variant: sum 5 before sum 2

A sum of 5 has 4 outcomes and a sum of 2 has 1, so $P=\frac4{4+1}=\boxed{\frac45}$.

</details>
