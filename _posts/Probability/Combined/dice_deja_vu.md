# Repeat Dice Roll

## Question

Two fair six-sided dice are rolled and the results noted. Both dice are then rolled again. What is the probability that the second roll gives the same results as the first?

Assume the dice are distinguishable (say, one red and one blue), so “the same results” means each die shows the same number as before. The answer for indistinguishable dice is also given.

Asked at: Optiver.
Difficulty: Easy.

## Hint

1. For distinguishable dice, what must each die do on the second roll?
2. For indistinguishable dice, condition on whether the first roll was a double.
3. If the first roll showed two different numbers, how many ordered second rolls reproduce the same pair?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Reading | Probability |
|---|---:|
| Distinguishable dice | $\frac1{36}\approx2.78\%$ |
| Indistinguishable dice (same pair of numbers) | $\frac{11}{216}\approx5.09\%$ |

### 1. Distinguishable dice

Each die must repeat its own number, which has probability $\frac16$, independently:

$$
P=\frac16\times\frac16=\boxed{\frac1{36}}.
$$

### 2. Indistinguishable dice: condition on the first roll

- **First roll is a double** (probability $\frac6{36}$): only that double repeats it, probability $\frac1{36}$.
- **First roll shows two different numbers** (probability $\frac{30}{36}$): either order repeats the pair, probability $\frac2{36}$.

### 3. Calculate the indistinguishable case

$$
P=\frac6{36}\times\frac1{36}+\frac{30}{36}\times\frac2{36}=\frac{6+60}{1296}=\frac{11}{216}.
$$

### 4. Interpret the result

The first roll does not matter when the dice are distinguishable, so the answer is just the chance of one specific ordered outcome. When only the pair of numbers matters, mixed pairs are twice as easy to repeat as doubles, which almost doubles the probability.

</details>
