# Hat Chaos Calculus

## Question

$N$ people each leave a distinct hat in a common room. Each person then takes one hat at random. What is the probability that nobody gets their own hat back?

Assume the hats are handed out as a uniformly random permutation, so every assignment of hats to people is equally likely.

Asked at: Citadel.
Difficulty: Medium.

## Hint

1. Let $A_i$ be the event that person $i$ gets their own hat. You want $1-P(A_1\cup\cdots\cup A_N)$.
2. For any $k$ specific people, what is the probability that all of them get their own hats?
3. Apply inclusion-exclusion and simplify each term.
4. What happens to the answer as $N$ grows?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Probability that k given people all match

If $k$ specific people get their own hats, the other $N-k$ hats can be arranged in any of $(N-k)!$ ways, out of $N!$ in total:

$$
P(A_{i_1}\cap\cdots\cap A_{i_k})=\frac{(N-k)!}{N!}.
$$

### 2. Reminder: inclusion-exclusion

$$
\boxed{P\left(\bigcup_iA_i\right)=\sum_{k=1}^N(-1)^{k+1}\sum_{i_1<\cdots<i_k}P(A_{i_1}\cap\cdots\cap A_{i_k})}.
$$

### 3. Simplify the terms

There are $\binom Nk$ groups of $k$ people, each contributing $\frac{(N-k)!}{N!}$:

$$
\binom Nk\frac{(N-k)!}{N!}=\frac1{k!}.
$$

So $P(\text{at least one match})=\sum_{k=1}^N\frac{(-1)^{k+1}}{k!}$.

### 4. State the answer

$$
P(\text{nobody gets their own hat})=\boxed{\sum_{k=0}^N\frac{(-1)^k}{k!}}\ \longrightarrow\ \frac1e\approx36.79\%.
$$

### 5. Check small cases

| $N$ | 2 | 3 | 5 | 10 |
|---|---:|---:|---:|---:|
| Probability | $\frac12$ | $\frac13$ | $\frac{11}{30}\approx0.367$ | $\approx0.367879$ |

### 6. Interpret the result

The answer converges extremely fast to $\frac1e$ and barely depends on $N$ once $N\ge5$. Intuitively, each person avoids their own hat with probability $1-\frac1N$, and $\left(1-\frac1N\right)^N\approx\frac1e$, even though the events are not quite independent.

</details>
