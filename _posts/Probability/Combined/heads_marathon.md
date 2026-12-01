# Heads Marathon

## Question

Thirty people each flip their own fair coin 162 times. What is the expected value of the longest unbroken run of heads among all 30 people?

Assume all flips are independent. Each person’s flips form a separate sequence, so a run cannot continue from one person’s flips into another’s, and the answer is the expected maximum over the 30 longest runs.

Asked at: Jane Street.
Difficulty: Hard.

## Hint

1. Let $L$ be the longest run of heads for one person, and $M$ the maximum over all 30 people. Express $P(M<k)$ in terms of $P(L<k)$.
2. For a non-negative integer variable, use the tail-sum formula:

$$
\mathbb E[M]=\sum_{k\ge1}P(M\ge k).
$$

3. To find $P(L<k)$, track the length of the current run of heads as the flips are made. Which transitions are allowed if no run may reach length $k$?
4. The recursion is easy to evaluate numerically. As a sanity check, how long a run of heads would you expect in about 4,860 flips?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

Let:

- $L$: the longest run of heads in one person’s 162 flips.
- $M$: the longest run among all 30 people.

### 1. Reduce the maximum to one person

The 30 sequences are independent, and $M<k$ exactly when **every** person’s longest run is below $k$. Therefore,

$$
P(M<k)=P(L<k)^{30}.
$$

### 2. Apply the tail-sum formula

For a non-negative integer variable,

$$
\mathbb E[M]=\sum_{k\ge1}P(M\ge k)=\sum_{k\ge1}\left[1-P(L<k)^{30}\right].
$$

### 3. Compute P(L < k) with a run-length recursion

Fix $k$. While flipping, record the length $r$ of the current run of heads, which must stay below $k$. Each flip moves the state as follows:

- **Tails** (probability $\frac12$): $r$ resets to 0.
- **Heads** (probability $\frac12$): $r$ becomes $r+1$, which is allowed only if $r+1<k$.

Start with $r=0$ and apply 162 flips. The total probability remaining in the allowed states is $P(L<k)$. This is an exact calculation, but it has 162 steps for each $k$, so it is best done with a short program:

```python
def prob_longest_below(n, k):
    # exact probability that n fair flips contain no run of k heads
    dist = [0.0] * k
    dist[0] = 1.0
    for _ in range(n):
        new = [0.0] * k
        for r, p in enumerate(dist):
            new[0] += p / 2              # tails resets the run
            if r + 1 < k:
                new[r + 1] += p / 2      # heads extends the run
        dist = new
    return sum(dist)

E = sum(1 - prob_longest_below(162, k) ** 30 for k in range(1, 163))
print(E)  # exact recurrence, not a simulation
```

### 4. State the answer

$$
\mathbb E[M]=\boxed{\approx11.49}.
$$

The distribution of $M$ is concentrated near this value:

| $k$ | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $P(M=k)$ | 0.093 | 0.222 | 0.248 | 0.186 | 0.113 | 0.062 | 0.033 |

A Monte Carlo check with 4,000 simulated groups gives an average of about 11.45, consistent with the exact value.

### 5. Check the size with a rule of thumb

For one person the same method gives $\mathbb E[L]\approx6.68$. A useful approximation for the longest run of heads in $N$ fair flips is

$$
\log_2\frac N2+\frac{\gamma}{\ln2}-\frac12,
$$

where $\gamma\approx0.577$. With $N=162$ it gives about 6.67. Combining all $30\times162=4860$ flips gives about 11.58, slightly above the exact 11.49, because runs cannot cross from one person’s sequence to the next.

### 6. Interpret the result

The longest run grows only logarithmically. Multiplying the number of flips by 30 adds only $\log_2 30\approx4.9$ to the typical longest run, which is why the answer rises from about 6.7 for one person to about 11.5 for thirty.

</details>
