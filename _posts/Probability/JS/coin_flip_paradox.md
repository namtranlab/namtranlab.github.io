# Coin Flip Paradox

## Question

Answer each of the following:

1. There are $n$ coins. One is fair, while the other $n-1$ land heads with probability $\lambda$, where $0<\lambda<1$. All $n$ coins are tossed. What is the probability of an even number of heads?
2. You have 10 coins: 5 are fair, and 5 are biased, landing heads with some probability other than $\frac12$. All 10 are tossed once. What is the probability that the total number of heads is even?
3. Fair coins are tossed a fixed number of times. If the number of tosses is odd, what is the probability that the number of heads is even? What if the number of tosses is even? Finally, how does the answer change if the coins have different probabilities of heads?

Assume all tosses are independent. In part 3, assume at least one toss.

## Hint

1. **One fair coin:** Toss every other coin first. Whatever parity they produce, what is the chance that the fair coin makes the total even?
2. **Five fair coins:** Does it matter how many fair coins there are, as long as there is at least one?
3. **Odd number of fair tosses:** Swap heads and tails in every toss. What happens to the parity of the number of heads when the number of tosses is odd?
4. **General probabilities:** Consider $\mathbb E[(-1)^H]$, where $H$ is the number of heads. Use independence to write it as a product, and relate it to $P(\text{even})-P(\text{odd})$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. One fair coin, $n-1$ biased coins | $\frac12$ |
| 2. Five fair coins, five biased coins | $\frac12$ |
| 3. Fair coins, odd or even number of tosses | $\frac12$ |
| 3. Probabilities $p_1,\ldots,p_n$ | $\frac12\left(1+\prod_i(1-2p_i)\right)$ |

### 1. One fair coin decides the parity

Toss the $n-1$ biased coins first, and let $S$ be their number of heads. $S$ is either even or odd.

- If $S$ is even, the total is even exactly when the fair coin shows tails.
- If $S$ is odd, the total is even exactly when the fair coin shows heads.

In either case the fair coin, which is independent of $S$, makes the total even with probability $\frac12$. By the law of total probability,

$$
P(\text{even})=\frac12P(S\text{ even})+\frac12P(S\text{ odd})=\boxed{\frac12}.
$$

The value of $\lambda$ never enters the calculation.

### 2. Several fair coins

The argument in Step 1 needs only **one** fair coin. With 5 fair and 5 biased coins, toss everything except one fair coin first. That last fair coin makes the total even with probability $\frac12$, whatever happened before, so

$$
P(\text{even})=\boxed{\frac12}.
$$

The unknown bias of the other coins does not matter.

### 3. Fair coins, odd or even number of tosses

**Even number of tosses:** every coin is fair, so Step 1 applies directly: $P(\text{even})=\frac12$.

**Odd number of tosses $n$:** there is also a symmetry argument. Swapping heads and tails in every toss maps a sequence with $k$ heads to one with $n-k$ heads. When $n$ is odd, $k$ and $n-k$ have opposite parity, so the swap pairs every even-heads sequence with an odd-heads sequence. For fair coins both sequences are equally likely, so $P(\text{even})=\frac12$.

Either way, for fair coins and at least one toss,

$$
\boxed{P(\text{even number of heads})=\frac12}.
$$

### 4. Coins with different probabilities

Let coin $i$ land heads with probability $p_i$, and let $H$ be the total number of heads. The quantity $(-1)^H$ equals $+1$ when $H$ is even and $-1$ when $H$ is odd, so

$$
\mathbb E[(-1)^H]=P(\text{even})-P(\text{odd}).
$$

Write $(-1)^H=\prod_i(-1)^{X_i}$, where $X_i$ is 1 for heads on coin $i$. The coins are independent, so the expectation of the product is the product of the expectations:

$$
\mathbb E[(-1)^H]=\prod_i\mathbb E[(-1)^{X_i}]=\prod_i\bigl((1-p_i)-p_i\bigr)=\prod_i(1-2p_i).
$$

Combining this with $P(\text{even})+P(\text{odd})=1$ gives

$$
\boxed{P(\text{even})=\frac12\left(1+\prod_i(1-2p_i)\right)}.
$$

### 5. Interpret the result

The product is zero whenever **any** $p_i=\frac12$, which is why a single fair coin forces the answer to $\frac12$ in every part. Without a fair coin the answer moves away from $\frac12$. For example, two coins with $p=\frac13$ and $p=\frac15$ give

$$
P(\text{even})=\frac12\left(1+\frac13\cdot\frac35\right)=\frac35.
$$

</details>
