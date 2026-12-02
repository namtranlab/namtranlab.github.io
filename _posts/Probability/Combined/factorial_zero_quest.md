# Factorial Zero Quest

## Question

How many zeros does $100!$ end with?

Assume ordinary decimal notation.

Asked at: SIG.

Difficulty: Easy.

## Hint

1. Each trailing zero is a factor of $10=2\times5$. Which of the two prime factors is scarcer in $100!$?
2. Count the multiples of 5 up to 100. Do some numbers contribute more than one factor of 5?
3. Add the counts for 5 and 25.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Reduce to counting fives

Each trailing zero needs a factor 10, that is, a 2 and a 5. There are far more factors of 2 than of 5 in $100!$, so the number of trailing zeros equals the number of factors of 5.

### 2. Count the factors of 5

Every multiple of 5 contributes one factor, and every multiple of 25 contributes a second:

$$
\left\lfloor\frac{100}5\right\rfloor+\left\lfloor\frac{100}{25}\right\rfloor=20+4=\boxed{24}.
$$

### 3. Reminder: Legendre’s formula

The exponent of a prime $p$ in $n!$ is

$$
\boxed{\sum_{k\ge1}\left\lfloor\frac n{p^k}\right\rfloor}.
$$

### 4. Interpret the result

The common mistake is to count only the 20 multiples of 5 and miss the extra factor in 25, 50, 75 and 100.

</details>
