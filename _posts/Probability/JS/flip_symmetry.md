# Flip Symmetry

## Question

Answer each of the following:

1. You flip four fair coins at once. What is the probability that the number of heads is even? What is the probability that it is odd?
2. You toss 100 fair coins at once. What is the probability of an odd number of heads?

Assume all flips are independent.

A related note, Coin Flip Paradox, covers coins with different probabilities of heads.

## Hint

1. **Four coins:** List the possible even numbers of heads, and count each with $\binom4k$.
2. **Any number of coins:** Flip all coins except the last. Whatever parity they produce, what is the chance that the last coin makes the total even?
3. **100 coins:** Apply the same argument. Does the number of coins matter, as long as there is at least one?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Four coins, even number of heads | $\frac12$ |
| 1. Four coins, odd number of heads | $\frac12$ |
| 2. 100 coins, odd number of heads | $\frac12$ |

### 1. Count directly for four coins

There are $2^4=16$ equally likely sequences. An even number of heads means 0, 2, or 4 heads:

$$
\binom40+\binom42+\binom44=1+6+1=8.
$$

Therefore,

$$
P(\text{even})=\frac8{16}=\boxed{\frac12},\qquad P(\text{odd})=1-\frac12=\boxed{\frac12}.
$$

### 2. Let the last coin decide

Flip all coins except the last one, and let $S$ be the number of heads so far.

- If $S$ is even, the total is even exactly when the last coin is tails.
- If $S$ is odd, the total is even exactly when the last coin is heads.

Either way, the last coin is fair and independent of $S$, so it makes the total even with probability $\frac12$. This works for any number of coins $n\ge1$.

### 3. Apply it to 100 coins

By Step 2,

$$
P(\text{odd number of heads among 100 coins})=\boxed{\frac12}.
$$

### 4. Check with the binomial theorem

The difference between the even and odd counts is

$$
\sum_{k=0}^n(-1)^k\binom nk=(1-1)^n=0\qquad(n\ge1).
$$

So exactly half of the $2^n$ sequences have an even number of heads.

### 5. Interpret the result

The answer does not depend on the number of coins. It also does not need **every** coin to be fair. One fair coin, flipped independently of the others, is enough to make the parity a fair coin flip, as shown in Coin Flip Paradox.

</details>
