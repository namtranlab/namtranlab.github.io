# Prime Pair Puzzle

## Question

Answer each of the following:

1. Two different primes are chosen at random from those between 1 and 20, inclusive. What is the probability that their sum is even?
2. Four different primes are chosen at random from the first 16 primes. What is the probability that their sum is even?

Assume every set of distinct primes of the required size is equally likely.

Asked at: Jane Street.
Difficulty: Easy (part 1 easy, part 2 easy).

## Hint

1. **Parity of primes:** Which prime is even? What is the parity of a sum of odd numbers?
2. **Two primes:** How many primes are there from 1 to 20? When is the sum of two of them odd?
3. **Four primes:** Same idea. Find the probability that the prime 2 is **not** among the chosen ones, using combinations or a symmetry argument.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Two primes up to 20 | $\frac34$ |
| 2. Four of the first 16 primes | $\frac34$ |

### 1. Reduce to whether 2 is chosen

Every prime except 2 is odd. A sum of an even number of odd terms is even, and adding the single even prime 2 to an odd number of odd terms makes the sum odd. In both parts we choose an even number of primes (2 or 4), so

$$
\text{the sum is even}\quad\Longleftrightarrow\quad\text{2 is not chosen}.
$$

### 2. Calculate part 1

The primes from 1 to 20 are

$$
2,\ 3,\ 5,\ 7,\ 11,\ 13,\ 17,\ 19,
$$

eight in total (1 is not prime). The number of pairs avoiding 2 is $\binom72=21$, out of $\binom82=28$:

$$
P(\text{even sum})=\frac{21}{28}=\boxed{\frac34}.
$$

### 3. Calculate part 2

The first 16 primes contain 2 and 15 odd primes. The number of 4-element sets avoiding 2 is $\binom{15}4$, out of $\binom{16}4$:

$$
P(\text{even sum})=\frac{\binom{15}4}{\binom{16}4}=\frac{1365}{1820}=\boxed{\frac34}.
$$

### 4. Check with a symmetry argument

Choosing $k$ of $n$ items uniformly, each item is included with probability $\frac kn$. So 2 is chosen with probability $\frac28=\frac14$ in part 1 and $\frac4{16}=\frac14$ in part 2. Both answers are $1-\frac14=\frac34$.

### 5. Interpret the result

The two parts look different but share the same ratio, $\frac kn=\frac14$. Parity questions about primes almost always come down to the single even prime, 2.

</details>
