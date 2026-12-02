# Roadside Roulette

## Question

Sitting beside a road, you note that on average 1 car passes every 20 minutes. What is the probability that exactly one car passes during a given 5-minute interval?

Assume cars arrive independently at a constant average rate, so the number of cars in any interval follows a Poisson distribution.

**Variant (Two Sigma):** Clients arrive at two companies as independent Poisson processes with rates 6 and 10. Each client leaves excellent feedback with probability $\frac16$ and $\frac15$ respectively, and those clients receive a thank-you card. What is the expected time between thank-you cards?

**Variant (Five Rings):** An atom decays at an average rate of 1 event per second. The probability that it survives the next 3 seconds is $e^a$. Find $a$.

Asked at: Jane Street, Two Sigma, Five Rings.
Difficulty: Medium (main question easy, new-firm variants medium).

## Hint

1. Convert the rate to the expected number of cars in a 5-minute interval.
2. Write the Poisson probability of exactly $k$ arrivals when the mean is $\mu$.
3. Substitute $k=1$ and your value of $\mu$.
4. **Variants:** Thinning a Poisson process keeps it Poisson with a reduced rate, and independent Poisson processes add. The time to the first event is exponential.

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

### 6. Variants: thinning and waiting times

**Thank-you cards.** The card-earning clients form Poisson processes with rates $6\cdot\frac16=1$ and $10\cdot\frac15=2$; together they have rate 3, so the expected gap is $\boxed{\frac13}$.

**Decay.** No event in 3 seconds at rate 1 has probability $e^{-3}$, so $a=\boxed{-3}$.

</details>
