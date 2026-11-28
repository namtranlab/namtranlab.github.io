# Dice Dilemma 2

## Question

You choose at random between a fair four-sided die, with faces 1 through 4, and a fair six-sided die, with faces 1 through 6. You roll the chosen die and get a 2. What is the probability that you chose the four-sided die?

Assume each die is chosen with probability $\frac12$.

## Hint

Let $A$ be the event that the four-sided die was chosen, and $T$ the event that the roll is 2.

1. Find $P(T\mid A)$ and $P(T\mid A^c)$.
2. Use the law of total probability to find $P(T)$.
3. Apply Bayes’ theorem to find $P(A\mid T)$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

Let:

- $A$: the four-sided die was chosen.
- $A^c$: the six-sided die was chosen.
- $T$: the roll shows 2.

### 1. Write down the priors and likelihoods

Each die is equally likely to be chosen:

$$
P(A)=P(A^c)=\frac12.
$$

A 2 is one of 4 faces on the small die and one of 6 faces on the large die:

$$
P(T\mid A)=\frac14,\qquad P(T\mid A^c)=\frac16.
$$

### 2. Find the overall probability of rolling 2

By the law of total probability,

$$
P(T)=\frac14\cdot\frac12+\frac16\cdot\frac12=\frac18+\frac1{12}=\frac5{24}.
$$

### 3. Apply Bayes’ theorem

$$
P(A\mid T)=\frac{P(T\mid A)P(A)}{P(T)}=\frac{\frac18}{\frac5{24}}=\boxed{\frac35=60\%}.
$$

### 4. Interpret the result

A 2 can come from either die, but the four-sided die produces it more often, $\frac14$ against $\frac16$. With equal priors, the posterior odds equal this likelihood ratio, $\frac14:\frac16=3:2$, which gives $\frac35$.

Any result from 1 through 4 gives the same answer. A result of 5 or 6 would rule out the four-sided die completely.

</details>
