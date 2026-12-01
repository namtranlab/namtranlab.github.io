# Indicator Expectations

## Question

Answer each of the following:

1. There are 100 doors, each hiding one dollar. You roll a fair 100-sided die 100 times and open the door with the rolled number, collecting its dollar the first time it is opened. What is the expected total collected? (Jane Street)
2. Nine married couples, 18 people, are split into 9 pairs uniformly at random. What is the expected number of couples paired together? (Optiver)

Assume rolls are independent, and in part 2 every pairing of the 18 people is equally likely, with same-gender pairs allowed.

Difficulty: Medium (part 1 medium, part 2 medium).

## Hint

1. Write each total as a sum of indicator variables: one per door, or one per couple.
2. Find the probability that a single indicator equals 1. For a door, what is the chance that it is never rolled? For a couple, who is one spouse’s partner?
3. Use linearity of expectation. Do you need the indicators to be independent?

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

</details>
