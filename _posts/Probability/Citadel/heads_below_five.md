# Heads Below Five

## Question

A fair coin is tossed ten times. What is the probability that the total number of heads is at most four?

Assume the tosses are independent.

A related Jane Street note, Coin Flip Quartet, counts exactly 4 heads in 9 tosses.

## Hint

1. The number of heads is binomial. How many of the $2^{10}$ sequences have exactly $k$ heads?
2. Add the counts for $k=0,1,2,3,4$.
3. Check with symmetry: how does $P(\le4)$ relate to $P(\ge6)$ and $P(=5)$?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Count sequences with k heads

Exactly $k$ heads means choosing their positions, in $\binom{10}k$ ways:

| $k$ | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| $\binom{10}k$ | 1 | 10 | 45 | 120 | 210 |

The total is 386.

### 2. Calculate the probability

$$
P(\text{at most 4 heads})=\frac{386}{1024}=\boxed{\frac{193}{512}\approx37.70\%}.
$$

### 3. Check with symmetry

Heads and tails are symmetric, so $P(\le4)=P(\ge6)$. With $P(=5)=\frac{252}{1024}$,

$$
P(\le4)=\frac12\left(1-\frac{252}{1024}\right)=\frac12\cdot\frac{772}{1024}=\frac{386}{1024}.
$$

### 4. Interpret the result

The most likely single outcome, exactly 5 heads, has probability about 24.6%. The rest splits evenly between “fewer than 5” and “more than 5”, so each side gets about 37.7%.

</details>
