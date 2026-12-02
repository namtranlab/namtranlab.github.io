# Even Head Counts

## Question

Answer each of the following:

1. Four fair coins are flipped. What are the probabilities of an even and of an odd number of heads? (Jane Street)
2. $n\ge1$ fair coins are flipped. What is the probability of an even number of heads? In particular, what is the probability of an odd number of heads with 100 coins? (Jane Street, Citadel)
3. Of $n$ coins, one is fair and $n-1$ land heads with probability $\lambda$, where $0<\lambda<1$. What is the probability of an even number of heads? (Jane Street, Citadel, SIG)
4. Of 10 coins, 5 are fair and 5 are biased by unknown amounts. What is the probability of an even number of heads? (Jane Street)
5. Coins land heads with probabilities $p_1,\ldots,p_n$. What is the probability of an even number of heads? (Jane Street)
6. A fair die and a die weighted in proportion to its face values are rolled. What is the probability that the total is odd? (Optiver)
7. Two fair coins are tossed, and a fair die is rolled for each head. What is the probability that the total of the dice is odd? (Optiver)

Assume everything is independent. In part 7, if no die is rolled the total is 0, which is even.

**Variant (Hudson River Trading):** A die is rolled until the first 6. What is the probability that the total of all the rolls is even?

Difficulty: Hard (part 1 easy, part 2 easy, part 3 medium, part 4 medium, part 5 hard, part 6 medium, part 7 medium, new-firm variants hard).

## Hint

1. **One fair component:** Reveal everything except one fair coin or die. Whatever the parity so far, what is the chance that the last fair item makes the total even?
2. **Small check:** For four coins, count the sequences with 0, 2 or 4 heads.
3. **General probabilities:** Look at $\mathbb E[(-1)^H]$, where $H$ is the number of heads. Write it as a product using independence, and relate it to $P(\text{even})-P(\text{odd})$.
4. **Random number of dice:** In part 7, condition on the number of heads. Which case has no fair die at all?
5. **Variants:** The final 6 does not change parity. The earlier rolls are a random number of rolls, each from 1 to 5. Use the $\mathbb E[(-1)^S]$ trick from part 5.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Four fair coins, even or odd | $\frac12$ each |
| 2. $n$ fair coins (including 100 coins, odd) | $\frac12$ |
| 3. One fair coin among biased ones | $\frac12$ |
| 4. Five fair and five biased coins | $\frac12$ |
| 5. Probabilities $p_1,\ldots,p_n$ | $\frac12\left(1+\prod_i(1-2p_i)\right)$ |
| 6. Fair die plus weighted die, odd total | $\frac12$ |
| 7. A die per head, odd total | $\frac38$ |

### 1. The one-fair-item argument

Reveal every coin or die except one fair one, and let $S$ be the total so far. If $S$ is even, the total is even exactly when the last item is even; if $S$ is odd, exactly when it is odd. The last item is fair and independent of $S$, so either way

$$
\boxed{P(\text{even total})=\frac12\quad\text{whenever at least one independent fair coin or die is included}}.
$$

### 2. Fair coins only (parts 1 and 2)

Part 2 follows directly from Step 1 for any $n\ge1$, so with 100 coins the odd case also has probability $\frac12$. For four coins, a direct count agrees: $\binom40+\binom42+\binom44=8$ of the 16 sequences have an even number of heads.

### 3. Mixed coins (parts 3 and 4)

One fair coin is enough, so both answers are $\frac12$. The values of $\lambda$ and of the unknown biases never enter.

### 4. The general formula (part 5)

$(-1)^H$ is $+1$ for an even count and $-1$ for an odd one, so $\mathbb E[(-1)^H]=P(\text{even})-P(\text{odd})$. By independence,

$$
\mathbb E[(-1)^H]=\prod_i\mathbb E[(-1)^{X_i}]=\prod_i(1-2p_i),\qquad\text{so}\qquad P(\text{even})=\boxed{\frac12\left(1+\prod_i(1-2p_i)\right)}.
$$

Any fair coin makes a factor zero, which recovers Steps 1 to 3.

### 5. Dice (parts 6 and 7)

Part 6 contains a fair die, so the answer is $\frac12$, whatever the weighting of the other die. In part 7, with 0, 1 or 2 heads (probabilities $\frac14,\frac12,\frac14$), the total is odd with probability 0, $\frac12$ and $\frac12$:

$$
P(\text{odd})=\frac12\times\frac12+\frac14\times\frac12=\boxed{\frac38}.
$$

### 6. Interpret the result

Parity is extremely fragile: a single independent fair component makes it a fair coin flip, regardless of everything else. Answers below $\frac12$, as in part 7, come only from cases with no fair component at all.

### 7. Variant: parity of a total before a 6

Each earlier roll is uniform on 1 to 5, so $\mathbb E[(-1)^X]=\frac{2-3}5=-\frac15$. With $K$ earlier rolls, $P(K=k)=\left(\frac56\right)^k\frac16$, so

$$
P(\text{even})=\frac12+\frac12\sum_{k\ge0}\left(\frac56\right)^k\frac16\left(-\frac15\right)^k=\frac12+\frac1{12}\cdot\frac1{1+\frac16}=\boxed{\frac47}.
$$

A simulation gives about 0.571.

</details>
