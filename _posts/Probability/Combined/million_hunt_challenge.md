# Million Hunt Challenge

## Question

On a game show, one of 3 doors hides a million and the other two are empty. You may spin a wheel twice. On each spin, independently, the wheel reveals the prize door with probability $\frac35$ and otherwise tells you nothing. If neither spin reveals the door, you guess at random. What is the probability that you find the million?

Assume a revealed door is always correct, and a random guess picks each door with probability $\frac13$.

Asked at: Optiver.
Difficulty: Easy.

## Hint

1. What is the probability that neither spin reveals the door?
2. If the door is revealed, you win for sure. If not, what is your chance?
3. Combine the two cases with the law of total probability.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Probability of no reveal

Each spin fails to reveal the door with probability $\frac25$, independently:

$$
P(\text{no reveal})=\left(\frac25\right)^2=\frac4{25}.
$$

### 2. Combine the cases

$$
P(\text{win})=\left(1-\frac4{25}\right)\times1+\frac4{25}\times\frac13=\frac{21}{25}+\frac4{75}=\boxed{\frac{67}{75}\approx89.33\%}.
$$

### 3. Interpret the result

The two spins do most of the work: they reveal the door 84% of the time. The random guess only adds a third of the remaining 16%, about 5 percentage points.

</details>
