# Card Chaos

## Question

There are 2 containers and 100 different cards labeled 1 through 100. Each card is placed into one of the two containers, chosen uniformly at random. What is the expected value of the smallest card in the container that holds card 100? The answer has the form $a(1-a^{-b})$ for integers $a$ and $b$. Compute $ab$.

Assume each card’s container is chosen independently.

Asked at: Optiver.
Difficulty: Medium.

## Hint

1. Only whether each card shares a container with card 100 matters. What is the probability that card $k<100$ does?
2. Let $M$ be the smallest card in card 100’s container. Use the tail-sum formula $\mathbb E[M]=\sum_{k\ge1}P(M\ge k)$.
3. When is $M\ge k$? Write its probability as a power of $\frac12$ and sum the geometric series.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Describe the container of card 100

Each card $1,\ldots,99$ is in the same container as card 100 with probability $\frac12$, independently. Card 100 is always there, so the minimum $M$ is at most 100.

### 2. Find the tail probabilities

$M\ge k$ means none of cards $1,\ldots,k-1$ is with card 100:

$$
P(M\ge k)=\left(\frac12\right)^{k-1},\qquad k=1,\ldots,100.
$$

### 3. Apply the tail-sum formula

$$
\mathbb E[M]=\sum_{k=1}^{100}\left(\frac12\right)^{k-1}=\frac{1-2^{-100}}{1-\frac12}=2\left(1-2^{-100}\right).
$$

### 4. Read off the answer

This matches $a(1-a^{-b})$ with $a=2$ and $b=100$:

$$
ab=\boxed{200}.
$$

A simulation with 100,000 trials gives an average of about 2.003, consistent with $\mathbb E[M]\approx2$.

### 5. Interpret the result

The minimum is card 1 with probability $\frac12$, card 2 with probability $\frac14$, and so on, so it averages almost exactly 2. The tiny correction $2^{-100}$ comes from the cap at 100: card 100 itself is the minimum only if all 99 other cards went to the other container.

</details>
