# Dice Order Statistics

## Question

You roll three fair six-sided dice. Answer each of the following:

1. What is the probability that the difference between the highest and lowest numbers is exactly 4?
2. What is the expected value of the smallest of the three numbers?
3. What is the probability that the largest number is exactly 4?

Assume the dice are independent.

**Variant (SIG):** Three fair dice are rolled. What is the expected value of the median?

**Variant (DRW):** Two fair dice are rolled. What is the expected value of the larger number?

**Variant (Squarepoint Capital):** Two fair dice are rolled. What is the probability that the larger number is 4?

**Variant (IMC):** Three numbers are drawn independently and uniformly from $(0,1)$. What is the probability that their median is below $\frac23$?

Asked at: Citadel, SIG, DRW, Squarepoint Capital, IMC.
Difficulty: Medium (part 1 medium, part 2 medium, part 3 easy, SIG variant medium, new-firm variants medium).

## Hint

1. **Largest value:** $P(\max\le k)$ is easy: every die must be at most $k$. Turn this into $P(\max=k)$ by subtraction.
2. **Smallest value:** For a variable taking values 1 to 6, use the tail-sum formula $\mathbb E[M]=\sum_{k=1}^6P(M\ge k)$. When is the minimum at least $k$?
3. **Range of 4:** The pair (lowest, highest) must be $(1,5)$ or $(2,6)$. For each pair, count outcomes with all dice between them and both endpoints used, by inclusion-exclusion.
4. **Variant:** Replace every die value $x$ by $7-x$. What happens to the median?
5. **Variants:** Use $P(\max\le k)=\left(\frac k6\right)^2$. For the median of three uniforms, count how many of the three fall below $\frac23$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Range exactly 4 | $\frac29\approx22.22\%$ |
| 2. Expected minimum | $\frac{49}{24}\approx2.04$ |
| 3. Maximum exactly 4 | $\frac{37}{216}\approx17.13\%$ |

There are $6^3=216$ equally likely ordered outcomes.

### 1. Find the distribution of the maximum

All three dice are at most $k$ with probability $\left(\frac k6\right)^3$. The maximum equals $k$ when all are at most $k$ but not all at most $k-1$:

$$
P(\max=4)=\frac{4^3-3^3}{216}=\frac{64-27}{216}=\boxed{\frac{37}{216}\approx17.13\%}.
$$

### 2. Find the expected minimum

The minimum is at least $k$ when every die shows at least $k$, which has probability $\left(\frac{7-k}6\right)^3$. By the tail-sum formula,

$$
\mathbb E[\min]=\sum_{k=1}^6\left(\frac{7-k}6\right)^3=\frac{216+125+64+27+8+1}{216}=\frac{441}{216}=\boxed{\frac{49}{24}\approx2.04}.
$$

### 3. Count outcomes with range exactly 4

The lowest and highest values must be $(a,a+4)$ with $a=1$ or $a=2$. For a fixed $a$, count outcomes where all dice lie in $[a,a+4]$ (5 values), subtract those that never show $a$ or never show $a+4$, and add back those that show neither:

$$
5^3-2\times4^3+3^3=125-128+27=24.
$$

### 4. Calculate part 1

Both choices of $a$ give 24 outcomes:

$$
P(\text{range}=4)=\frac{48}{216}=\boxed{\frac29\approx22.22\%}.
$$

### 5. Interpret the result

All three parts use the same move: events about the maximum or minimum are easiest through “all dice at most $k$” or “all dice at least $k$”, which multiply across independent dice. The expected minimum, about 2.04, is well below the single-die mean of 3.5, as the smallest of three values should be.

### 6. Variant: the median of three dice

Replacing each value $x$ by $7-x$ gives another equally likely outcome and turns the median $M$ into $7-M$. So $M$ and $7-M$ have the same distribution, and

$$
\mathbb E[M]=\boxed{3.5}.
$$

Unlike the minimum, the median is pulled neither up nor down.

### 7. Variants: more order statistics

**Expected maximum of two dice.** $\sum_{k=1}^6P(\max\ge k)=\sum_k\left[1-\left(\frac{k-1}6\right)^2\right]=\boxed{\frac{161}{36}}\approx4.47$.

**Maximum equal to 4.** $\frac{4^2-3^2}{36}=\boxed{\frac7{36}}$.

**Median below $\frac23$.** At least two of the three numbers must be below $\frac23$:

$$
3\left(\frac23\right)^2\frac13+\left(\frac23\right)^3=\frac{12}{27}+\frac8{27}=\boxed{\frac{20}{27}}.
$$

</details>
