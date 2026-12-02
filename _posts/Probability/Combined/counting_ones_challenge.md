# Counting Ones Challenge

## Question

How many times does the digit 1 appear when you write out all the integers from 1 through 1000?

Assume the numbers are written in ordinary decimal notation, without leading zeros, and every occurrence of the digit counts (so 11 contributes two 1s).

**Variant (IMC):** How many positive integers up to 100000 contain two adjacent digits 1 somewhere in their decimal form?

**Variant (Akuna Capital):** What is the sum of all integers from 1 to 100 that contain neither the digit 7 nor the digit 8?

**Variant (Two Sigma):** What is the total of all the digits of all the numbers from 1 to 1,000,000? For example, 46 contributes $4+6=10$.

Asked at: Jane Street, IMC, Akuna Capital, Two Sigma.
Difficulty: Medium (main question easy, new-firm variants medium).

## Hint

1. Handle 1000 separately and focus on 1 through 999.
2. Pad every number from 0 to 999 with leading zeros to exactly three digits. Do the added zeros change the count of 1s?
3. In the padded list, how often does each digit appear in the units position? In the tens and hundreds positions?
4. **Variants:** Pad numbers with leading zeros so every position behaves the same. For the adjacent 1s, count strings that **avoid** “11” with a short recursion and subtract.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Pad the numbers to three digits

Write each number from 0 to 999 as a three-digit string: 000, 001, …, 999. Leading zeros add only 0s, and including 0 adds no 1s, so the count of 1s from 1 to 999 is unchanged.

### 2. Count by position

The 1,000 strings 000 through 999 are every possible choice of three digits. Fix the units position: each of the 10 digits appears there in exactly

$$
\frac{1000}{10}=100
$$

strings, because the other two positions can be anything. The same holds for the tens and hundreds positions.

Therefore, the digit 1 appears 100 times in each of the three positions:

$$
3\times100=300.
$$

### 3. Add the last number

The number 1000 contains one more 1. The total is

$$
300+1=\boxed{301}.
$$

### 4. Verify with a smaller case

From 1 through 100, the same method gives $2\times10=20$ ones for 1 through 99, plus one for 100, which is 21. Listing them directly: 1, 10, 11 (two), 12 through 19, and 21, 31, …, 91 give $1+1+2+8+8=20$, plus 100 gives 21.

### 5. Interpret the result

Counting **by position** avoids the usual pitfall of counting numbers that contain a 1. That approach undercounts, because numbers such as 11, 111 and 101 contain more than one 1.

### 6. Variants: digit counting by position

**Digit sum to 1,000,000.** The strings 000000 to 999999 use each digit 100,000 times in each of 6 positions, so the digits add up to $6\times45\times100000=27000000$. The number 1,000,000 adds 1: $\boxed{27000001}$.

**Avoiding 7 and 8.** Among 00 to 99, both digits come from the 8 allowed digits $\{0,1,2,3,4,5,6,9\}$, which add up to 30. Each allowed digit appears 8 times in each position, so the sum is $8\times30\times10+8\times30=2640$. Adding 100 gives $\boxed{2740}$.

**Two adjacent 1s.** Let $a_n$ count digit strings of length $n$ with no “11”. A string ends in a non-1 digit (9 ways, any valid prefix) or in a 1 preceded by a non-1, giving $a_n=9a_{n-1}+9a_{n-2}$ with $a_0=1$, $a_1=10$. Then $a_5=96309$, so 3,691 of the strings 00000 to 99999 contain “11”; 100000 does not. The answer is $\boxed{3691}$.

</details>
