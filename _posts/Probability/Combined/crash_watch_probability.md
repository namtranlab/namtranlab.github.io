# Crash Watch Probability

## Question

You are at a bus station watching traffic. The probability of seeing at least one collision during a 60-minute period is $\frac34$. What is the probability of seeing at least one collision during a 30-minute period?

Assume collisions are equally likely at any moment, and what happens in non-overlapping time periods is independent. In other words, collisions follow a time-homogeneous process, such as a Poisson process.

Asked at: Jane Street, Optiver.
Difficulty: Medium.

## Hint

1. Work with the complement: what is the probability of seeing **no** collision in 60 minutes?
2. Split the hour into two 30-minute halves. How are the “no collision” events for the two halves related to the “no collision” event for the whole hour?
3. Use independence and the fact that both halves behave identically to solve for the probability of no collision in one half.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

Let $q$ be the probability of seeing no collision in a 30-minute period.

### 1. Take the complement

The probability of at least one collision in an hour is $\frac34$, so

$$
P(\text{no collision in 60 minutes})=1-\frac34=\frac14.
$$

### 2. Split the hour into two halves

There is no collision in the hour exactly when there is no collision in the first half **and** no collision in the second half. The halves do not overlap, so these events are independent, and each has probability $q$ because the process is the same at all times. Therefore,

$$
q^2=\frac14.
$$

### 3. Solve for one half hour

Since $q$ is a probability, it is non-negative:

$$
q=\frac12.
$$

The probability of at least one collision in 30 minutes is

$$
1-q=\boxed{\frac12}.
$$

### 4. Check with a Poisson model

If collisions form a Poisson process with rate $\mu$ per hour, then $P(\text{none in }t\text{ hours})=e^{-\mu t}$. The condition $e^{-\mu}=\frac14$ gives

$$
e^{-\mu/2}=\sqrt{\tfrac14}=\frac12,
$$

the same answer.

### 5. Why the answer is not 3/8

Halving the probability, $\frac12\times\frac34=\frac38$, treats probability as if it scaled linearly with time. That fails because seeing a collision in both halves is counted only once in the hour. The quantity that combines simply over time is the probability of **no** collision, which multiplies across independent periods.

</details>
