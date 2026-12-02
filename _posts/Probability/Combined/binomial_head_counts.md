# Binomial Counts

## Question

Answer each of the following:

1. A fair coin is flipped 9 times. What is the probability of exactly 4 heads? (Jane Street)
2. A fair coin is tossed 10 times. What is the probability of at most 4 heads? (Citadel)
3. A fair six-sided die is rolled 6 times, and a roll is a success if it shows a prime. What is the probability of exactly 3 successes? (Optiver)
4. Three fair six-sided dice are rolled. What is the probability that the product of the three numbers is prime? (Optiver)

Assume all flips and rolls are independent, and 1 is not prime.

**Variant (DRW):** A fair coin is tossed 3 times. What is the probability of exactly two heads?

**Variant (Goldman Sachs):** A fair coin is tossed 4 times. What is the probability of the sequence HTHT?

**Variant (Old Mission):** A fair coin is tossed 4 times. What is the probability that all 4 tosses show the same side?

Difficulty: Easy (part 1 easy, part 2 easy, part 3 easy, part 4 easy, new-firm variants easy).

## Hint

1. **Counting sequences:** How many sequences of $n$ trials have exactly $k$ successes? Use combinations.
2. **Binomial probability:** With success probability $p$, each such sequence has probability $p^k(1-p)^{n-k}$.
3. **Prime dice:** Which faces are prime? What is the success probability?
4. **Prime product:** A product is prime only if one factor is prime and the others are 1. Count those outcomes directly.
5. **Variants:** A specific sequence of $n$ fair tosses has probability $2^{-n}$; count the sequences you want.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Exactly 4 heads in 9 | $\frac{63}{256}\approx24.61\%$ |
| 2. At most 4 heads in 10 | $\frac{193}{512}\approx37.70\%$ |
| 3. Exactly 3 prime rolls in 6 | $\frac5{16}=31.25\%$ |
| 4. Prime product of three dice | $\frac1{24}\approx4.17\%$ |

### 1. Reminder: the binomial formula

For $n$ independent trials with success probability $p$,

$$
\boxed{P(\text{exactly }k\text{ successes})=\binom nk p^k(1-p)^{n-k}}.
$$

We use combinations because only which trials succeed matters, not the order in which we choose them.

### 2. Exactly 4 heads in 9 flips

$$
\binom94\left(\frac12\right)^9=\frac{126}{512}=\boxed{\frac{63}{256}}.
$$

### 3. At most 4 heads in 10 flips

$$
\frac{\binom{10}0+\binom{10}1+\binom{10}2+\binom{10}3+\binom{10}4}{2^{10}}=\frac{1+10+45+120+210}{1024}=\boxed{\frac{193}{512}}.
$$

By symmetry this is also $\frac12\left(1-P(5\text{ heads})\right)=\frac12\left(1-\frac{252}{1024}\right)$.

### 4. Exactly 3 prime rolls in 6

The primes 2, 3 and 5 give success probability $\frac12$, so this is a coin-flip problem:

$$
\binom63\left(\frac12\right)^6=\frac{20}{64}=\boxed{\frac5{16}}.
$$

### 5. A prime product of three dice

Two dice must show 1 and the third 2, 3 or 5: $3\times3=9$ of 216 outcomes:

$$
\frac9{216}=\boxed{\frac1{24}}.
$$

### 6. Interpret the result

Parts 1 to 3 are the same binomial count with different $n$ and $k$; a die with half its faces prime behaves exactly like a fair coin. Part 4 is the reminder that a prime product is a very special event, not “each factor is prime”.

### 7. Variants: small binomial counts

- **Two heads in three:** $\binom32/8=\boxed{\frac38}$.
- **HTHT:** one sequence of 16: $\boxed{\frac1{16}}$.
- **All four the same:** HHHH or TTTT: $\frac2{16}=\boxed{\frac18}$.

</details>
