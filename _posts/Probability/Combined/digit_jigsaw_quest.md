# Digit Jigsaw Quest

## Question

Find the smallest positive integer whose digits multiply to exactly 10000.

Assume ordinary decimal notation. The product is taken over all digits of the number.

**Variant (Two Sigma):** How many 10-digit numbers have only prime digits (2, 3, 5 or 7) whose product is exactly 100000?

Asked at: Jane Street, Two Sigma.
Difficulty: Easy (main question easy, new-firm variants easy).

## Hint

1. Factor 10000 into primes. Which digits can appear, and why can 0 never appear?
2. Each factor of 5 must come from a digit 5. How many 5s are needed?
3. Combine the factors of 2 into as few digits as possible, because a number with fewer digits is smaller.
4. Among the possible digit sets of minimum size, arrange the digits in increasing order and compare.
5. **Variants:** Factor $100000=2^55^5$. Which prime digits can appear, and how many of each?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Factor the target

$$
10000=10^4=2^4\cdot5^4.
$$

A digit 0 would make the product 0, so every digit is from 1 to 9. The only digits whose prime factors are just 2s and 5s are

$$
1,\ 2,\ 4,\ 5,\ 8.
$$

### 2. Place the factors of 5

No digit contains $5^2=25$ or $5\cdot2=10$, so each factor of 5 needs its own digit 5. That requires **four 5s**.

### 3. Place the factors of 2

The remaining $2^4=16$ must be split among digits from $\{2,4,8\}$. One digit is not enough, since the largest is $8=2^3$. Two digits work:

$$
16=2\times8=4\times4.
$$

Digits equal to 1 only add length, so the minimum total is $4+2=6$ digits.

### 4. Choose the smallest arrangement

A 6-digit number is smaller than any longer one, so we compare the 6-digit options. For a fixed set of digits, the smallest number lists them in increasing order:

| Digit set | Smallest number |
|---|---:|
| $\{2,8,5,5,5,5\}$ | 255558 |
| $\{4,4,5,5,5,5\}$ | 445555 |

The first starts with a smaller digit, so the answer is

$$
\boxed{255558}.
$$

### 5. Verify the answer

$$
2\times5\times5\times5\times5\times8=2\times625\times8=10000.
$$

### 6. Why fewer digits come first

It can be tempting to prefer small digits such as 2, 2, 2, 2, giving 22225555. But that number has 8 digits, and any 6-digit number is smaller. **Minimize the number of digits first**, then make the leading digits as small as possible.

### 7. Variant: prime digits with a fixed product

$100000=2^5\cdot5^5$, so the digits are five 2s and five 5s (3 and 7 cannot appear). The number of arrangements is $\binom{10}5=\boxed{252}$.

</details>
