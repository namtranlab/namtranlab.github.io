# Divisor Hunt

## Question

The number 20 has exactly 6 positive divisors. Using the same idea, find the number of positive divisors of 2160.

Assume divisors include 1 and the number itself.

**Variant (Two Sigma):** A positive divisor of $10^{99}$ is chosen at random. What is the probability that it is a multiple of $10^{80}$?

Asked at: Citadel, Two Sigma.
Difficulty: Easy (main question easy, new-firm variants easy).

## Hint

1. Factor 20 into primes and list its divisors. How does each divisor relate to the prime factorization?
2. A divisor chooses an exponent for each prime, from 0 up to the exponent in the number. How many choices are there for each prime?
3. Factor 2160 and multiply the numbers of choices.
4. **Variants:** A divisor of $10^{99}=2^{99}5^{99}$ is $2^a5^b$. Which exponents make it a multiple of $10^{80}$?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Check the method on 20

$20=2^2\cdot5$. Each divisor has the form $2^a5^b$ with $a\in\{0,1,2\}$ and $b\in\{0,1\}$, giving $3\times2=6$ divisors: 1, 2, 4, 5, 10, 20.

### 2. Reminder: the divisor-counting formula

If $n=p_1^{e_1}p_2^{e_2}\cdots p_r^{e_r}$, then the number of positive divisors is

$$
\boxed{(e_1+1)(e_2+1)\cdots(e_r+1)}.
$$

Each exponent can be chosen independently from $0$ to $e_i$.

### 3. Factor 2160

$$
2160=216\times10=2^3\cdot3^3\cdot2\cdot5=2^4\cdot3^3\cdot5.
$$

### 4. Count the divisors

$$
(4+1)(3+1)(1+1)=5\times4\times2=\boxed{40}.
$$

### 5. Interpret the result

The count depends only on the exponents, not on the primes themselves. This is why highly divisible numbers, such as 2160, use many small primes with moderate exponents.

### 6. Variant: divisors of a power of 10

Divisors are $2^a5^b$ with $0\le a,b\le99$: $100^2$ of them. Multiples of $10^{80}$ need $a,b\ge80$: $20^2$ of them. So $P=\frac{400}{10000}=\boxed{\frac1{25}}$.

</details>
