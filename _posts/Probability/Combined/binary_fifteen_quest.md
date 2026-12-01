# Binary Fifteen Quest

## Question

Identify the smallest positive multiple of 15 that is composed solely of the digits 1 and 0.

The number is written in ordinary decimal notation; only its digits are restricted to 0 and 1.

Asked at: Jane Street.
Difficulty: Easy.

## Hint

1. Since $15=3\times5$, and 3 and 5 are coprime, a number is divisible by 15 exactly when it is divisible by both 3 and 5.
2. Use the divisibility rule for 5 to determine the final digit.
3. Use the divisibility rule for 3: the sum of the digits must be divisible by 3. What does the digit sum count when only 0s and 1s are allowed?
4. Determine the minimum number of digits needed, then find the smallest arrangement satisfying both rules.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Apply the divisibility rule for 5

A decimal number is divisible by 5 if its final digit is 0 or 5. Since only 0 and 1 are allowed, our number must end in **0**.

### 2. Apply the divisibility rule for 3

A number is divisible by 3 if its digit sum is divisible by 3.

With only 0s and 1s, the digit sum equals the number of 1s. Therefore, the number of 1s must be a multiple of 3.

The number must be positive, so it cannot consist entirely of zeros. It needs at least one 1, and the smallest positive multiple of 3 is 3. Thus it must contain **at least three 1s**.

### 3. Find the smallest possible number

We need at least three 1s and a final 0, so at least four digits are required.

With exactly four digits, the only arrangement containing three 1s and ending in 0 is

$$
1110.
$$

No positive number with fewer digits can satisfy both requirements. Any number with more digits, written without leading zeros, is larger. Therefore, this is the smallest candidate.

### 4. Verify the answer

The digit sum is $1+1+1+0=3$, so 1110 is divisible by 3. It ends in 0, so it is divisible by 5. Indeed,

$$
1110=15\times74.
$$

The smallest positive multiple is therefore

$$
\boxed{1110}.
$$

</details>
