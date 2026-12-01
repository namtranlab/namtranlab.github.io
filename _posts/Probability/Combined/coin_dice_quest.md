# Coin Dice Quest

## Question

A fair coin is tossed until the first head appears. If the first head comes on toss $n$, a fair six-sided die is then rolled $n$ times. What is the probability that at least one 1 appears among the die rolls?

Assume all tosses and rolls are independent.

Asked at: Optiver.
Difficulty: Medium.

## Hint

1. Find $P(N=n)$ for the toss of the first head.
2. Given $N=n$, what is the probability of no 1 in $n$ rolls?
3. Use the law of total probability and sum the geometric series for the complement.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Distribution of the number of rolls

The first head comes on toss $n$ with probability

$$
P(N=n)=\left(\frac12\right)^n,\qquad n=1,2,\ldots
$$

### 2. Condition on the number of rolls

Given $N=n$, the probability of no 1 in $n$ rolls is $\left(\frac56\right)^n$.

### 3. Sum over n

By the law of total probability,

$$
P(\text{no }1)=\sum_{n\ge1}\left(\frac12\right)^n\left(\frac56\right)^n=\sum_{n\ge1}\left(\frac5{12}\right)^n=\frac{5/12}{1-5/12}=\frac57.
$$

### 4. Calculate the answer

$$
P(\text{at least one }1)=1-\frac57=\boxed{\frac27\approx28.57\%}.
$$

### 5. Interpret the result

On average the die is rolled twice, and two rolls give a 1 with probability $1-\frac{25}{36}\approx30.6\%$. The true answer is a little lower because the number of rolls is random, and $1-\left(\frac56\right)^n$ grows more slowly than linearly in $n$, so averaging over $n$ loses a little.

</details>
