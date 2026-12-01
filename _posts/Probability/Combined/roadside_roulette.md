# Roadside Roulette

## Question

Sitting beside a road, you note that on average 1 car passes every 20 minutes. What is the probability that exactly one car passes during a given 5-minute interval?

Assume cars arrive independently at a constant average rate, so the number of cars in any interval follows a Poisson distribution.

Asked at: Jane Street.
Difficulty: Easy.

## Hint

1. Convert the rate to the expected number of cars in a 5-minute interval.
2. Write the Poisson probability of exactly $k$ arrivals when the mean is $\mu$.
3. Substitute $k=1$ and your value of $\mu$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Find the mean number of cars

One car per 20 minutes is a rate of $\frac1{20}$ cars per minute. In 5 minutes, the expected number of cars is

$$
\mu=5\times\frac1{20}=\frac14.
$$

### 2. Reminder: the Poisson distribution

If arrivals occur independently at a constant rate, the number $N$ in an interval with mean $\mu$ satisfies

$$
\boxed{P(N=k)=\frac{\mu^ke^{-\mu}}{k!}},\qquad k=0,1,2,\ldots
$$

### 3. Calculate the probability

$$
P(N=1)=\frac14e^{-1/4}=\boxed{\frac1{4e^{1/4}}\approx19.47\%}.
$$

### 4. Compare with the other outcomes

$$
P(N=0)=e^{-1/4}\approx77.88\%,\qquad P(N\ge2)=1-e^{-1/4}\left(1+\frac14\right)\approx2.65\%.
$$

The three probabilities add to 1.

### 5. Why the answer is not 1/4

The expected number of cars is $\frac14$, but that is not the probability of exactly one car. The expectation also counts the small chance of two or more cars, so $P(N=1)$ is a little smaller than $\frac14$. For a rare event in a short interval, $P(N=1)\approx\mu$ is a good approximation, and the exact Poisson formula refines it.

</details>
