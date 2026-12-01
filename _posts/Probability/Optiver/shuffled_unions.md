# Shuffled Unions

## Question

Nine married couples, 18 people in all, are split into 9 pairs uniformly at random. What is the expected number of married couples who end up paired together?

Assume every way of splitting the 18 people into 9 pairs is equally likely, and same-gender pairs are allowed.

## Hint

1. Define an indicator for each couple that equals 1 if they are paired together.
2. For one particular couple, what is the probability that the wife’s partner is her husband?
3. Use linearity of expectation.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Use indicators

For couple $i$, let $I_i=1$ if they are paired together. The number of reunited couples is $I_1+\cdots+I_9$.

### 2. Probability for one couple

By symmetry, one spouse’s partner is equally likely to be any of the other 17 people, so

$$
P(I_i=1)=\frac1{17}.
$$

### 3. Apply linearity

$$
\mathbb E[\text{reunited couples}]=9\times\frac1{17}=\boxed{\frac9{17}\approx0.53}.
$$

### 4. Interpret the result

Linearity works even though the indicators are dependent: if one couple is together, the others are slightly more likely to be together too. Allowing same-gender pairs is what makes each person’s partner uniform over all 17 others; restricting to mixed pairs would give $9\times\frac19=1$.

</details>
