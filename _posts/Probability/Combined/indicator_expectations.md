# Indicator Expectations

## Question

Answer each of the following:

1. There are 100 doors, each hiding one dollar. You roll a fair 100-sided die 100 times and open the door with the rolled number, collecting its dollar the first time it is opened. What is the expected total collected? (Jane Street)
2. Nine married couples, 18 people, are split into 9 pairs uniformly at random. What is the expected number of couples paired together? (Optiver)

Assume rolls are independent, and in part 2 every pairing of the 18 people is equally likely, with same-gender pairs allowed.

**Variant (SIG):** $A$ ones and $B$ zeros are arranged in a uniformly random order. A cluster is a maximal run of adjacent 1s; for example, 1, 1, 0, 1 has 2 clusters. What is the expected number of clusters?

**Variant (Akuna Capital, Goldman Sachs, Squarepoint Capital):** 25 squares in a row are each colored black or white with equal probability. A connected component is a maximal run of one color; for example, BBWBWWWBBW has 6. What is the expected number of components?

**Variant (Squarepoint Capital):** 100 cars with independent uniform random speeds are lined up in random order. A block is a place where a faster car is directly behind a slower one. What is the expected number of blocks?

**Variant (Hudson River Trading):** 20 people of different, continuously distributed heights stand in a row. A person’s head is visible from the front if they are taller than everyone in front of them. What is the expected number of visible heads, to the nearest tenth?

**Variant (IMC):** A bowl holds 100 noodles. Repeatedly pick two free noodle ends at random and tie them together, until no free ends remain. What is the expected number of loops, to the nearest whole number?

**Variant (DRW):** $X$ letters are put into $X$ envelopes at random, one per envelope. What is the expected number of letters in the correct envelope?

**Variant (Squarepoint Capital):** Let $b(n)$ be the expected number of days of the year on which exactly one of $n$ people has a birthday. Two values of $n$ maximize $b(n)$. What is their sum?

Difficulty: Medium (part 1 medium, part 2 medium, SIG variant medium, new-firm variants medium).

## Hint

1. Write each total as a sum of indicator variables: one per door, or one per couple.
2. Find the probability that a single indicator equals 1. For a door, what is the chance that it is never rolled? For a couple, who is one spouse’s partner?
3. Use linearity of expectation. Do you need the indicators to be independent?
4. **Variant:** Count each cluster by its first 1. When does a particular 1 start a cluster?
5. **Variants:** In each part, find one indicator per position, person, tie or day, and the probability that it equals 1. Do not worry about dependence.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Dollars collected | $100\left[1-\left(\frac{99}{100}\right)^{100}\right]\approx63.40$ |
| 2. Couples reunited | $\frac9{17}\approx0.53$ |

### 1. Reminder: linearity of expectation

For indicators $I_1,\ldots,I_n$,

$$
\boxed{\mathbb E\left[\sum_iI_i\right]=\sum_iP(I_i=1)},
$$

whether or not the indicators are independent.

### 2. Doors

Door $i$ is never rolled with probability $\left(\frac{99}{100}\right)^{100}$, so it is opened with probability $1-\left(\frac{99}{100}\right)^{100}$. Adding over 100 doors,

$$
\mathbb E[\text{collected}]=100\left[1-\left(\frac{99}{100}\right)^{100}\right]\approx\boxed{63.40}.
$$

### 3. Couples

One spouse’s partner is equally likely to be any of the other 17 people, so a couple is together with probability $\frac1{17}$:

$$
\mathbb E[\text{couples together}]=9\times\frac1{17}=\boxed{\frac9{17}}.
$$

### 4. Why dependence does not matter

The doors are dependent (rolls used on one door are not available for another), and so are the couples (if one couple is together, the others are slightly more likely to be together). Linearity of expectation ignores dependence entirely, which is what makes these questions easy.

### 5. Interpret the result

About $\frac1e\approx37\%$ of the doors are never opened, since $\left(1-\frac1n\right)^n\approx\frac1e$. If pairs had to be mixed-gender, each wife’s partner would be uniform over 9 men and the expected number of couples would be exactly 1.

### 6. Variant: clusters of ones

A given 1 starts a cluster when it is first in the sequence, with probability $\frac1{A+B}$, or when the element just before it is a 0, with probability $\frac{A+B-1}{A+B}\cdot\frac B{A+B-1}=\frac B{A+B}$. By linearity over the $A$ ones,

$$
\mathbb E[\text{clusters}]=A\cdot\frac{B+1}{A+B}=\boxed{\frac{A(B+1)}{A+B}}.
$$

For example, 5 ones and 7 zeros give $\frac{10}3$, which an exhaustive count confirms.

### 7. Variants: more indicator counts

**Color components.** A new component starts at square 1 and at each of the 24 later squares whose color differs from the previous one, each with probability $\frac12$: $1+\frac{24}2=\boxed{13}$.

**Car blocks.** Each of the 99 adjacent pairs is a block with probability $\frac12$: $\boxed{49.5}$.

**Visible heads.** Person $k$ is the tallest of the first $k$ with probability $\frac1k$: $H_{20}=\sum_{k=1}^{20}\frac1k\approx\boxed{3.6}$.

**Noodle loops.** With $k$ noodles left there are $2k$ ends; after picking one end, the other end of the same noodle is chosen with probability $\frac1{2k-1}$, which closes a loop. So the expected number of loops is $\sum_{k=1}^{100}\frac1{2k-1}\approx3.28$, about $\boxed{3}$.

**Letters.** Each letter is correct with probability $\frac1X$, so the expected number is $\boxed{1}$, for every $X$.

**Unique birthdays.** $b(n)=n\left(\frac{364}{365}\right)^{n-1}$, and $\frac{b(n+1)}{b(n)}=\frac{n+1}n\cdot\frac{364}{365}\ge1$ exactly when $n\le364$. So $b(364)=b(365)$ is the maximum, and the sum is $\boxed{729}$.

</details>
