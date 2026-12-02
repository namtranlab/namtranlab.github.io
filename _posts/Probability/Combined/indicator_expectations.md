# Indicator Expectations

## Question

Answer each of the following:

1. There are 100 doors, each hiding one dollar. You roll a fair 100-sided die 100 times and open the door with the rolled number, collecting its dollar the first time it is opened. What is the expected total collected? (Jane Street)
2. Nine married couples, 18 people, are split into 9 pairs uniformly at random. What is the expected number of couples paired together? (Optiver)

Assume rolls are independent, and in part 2 every pairing of the 18 people is equally likely, with same-gender pairs allowed.

**Variant (SIG):** $A$ ones and $B$ zeros are arranged in a uniformly random order. A cluster is a maximal run of adjacent 1s; for example, 1, 1, 0, 1 has 2 clusters. What is the expected number of clusters?

Difficulty: Medium (part 1 medium, part 2 medium, SIG variant medium).

## Hint

1. Write each total as a sum of indicator variables: one per door, or one per couple.
2. Find the probability that a single indicator equals 1. For a door, what is the chance that it is never rolled? For a couple, who is one spouse’s partner?
3. Use linearity of expectation. Do you need the indicators to be independent?
4. **Variant:** Count each cluster by its first 1. When does a particular 1 start a cluster?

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

</details>
