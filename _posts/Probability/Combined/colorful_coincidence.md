# Colorful Coincidence

## Question

You have three fair six-sided dice: two blue and one red. You roll all three. What is the probability that exactly one of the blue dice shows the same number as the red die?

Assume the dice are independent.

Asked at: Citadel.
Difficulty: Easy.

## Hint

1. Roll the red die first and treat its value as fixed. What is the chance that a given blue die matches it?
2. “Exactly one” means one blue die matches and the other does not. How many ways can this happen?
3. Multiply the probabilities for one arrangement, then account for which blue die is the matching one.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Condition on the red die

Whatever the red die shows, each blue die matches it with probability $\frac16$ and misses with probability $\frac56$, independently of the other blue die.

### 2. Count the arrangements

Exactly one match happens in two disjoint ways: the first blue die matches and the second does not, or the reverse. Each has probability

$$
\frac16\times\frac56=\frac5{36}.
$$

### 3. Calculate the probability

$$
P(\text{exactly one match})=2\times\frac5{36}=\boxed{\frac5{18}\approx27.78\%}.
$$

### 4. Check with the full distribution

The number of matching blue dice is binomial with $n=2$ and $p=\frac16$:

$$
P(0)=\frac{25}{36},\qquad P(1)=\frac{10}{36},\qquad P(2)=\frac1{36},
$$

which add to 1. The case of both blue dice matching is easy to forget, and it must be excluded for “exactly one”.

</details>
