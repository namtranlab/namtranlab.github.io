# Counting Codes

## Question

Answer each of the following:

1. A phone number has 6 digits, and each position can be any digit from 0 to 9 with no restrictions. How many different phone numbers are possible?
2. A safe has a three-digit passcode. The code is not an odd number, does not contain the digit 6, and has at least one repeated digit. How many codes satisfy these conditions?
3. How many integers from 1 to 100000 have digits that add up to 9? Examples are 81, 144 and 13212.

Assume in part 2 that codes run from 000 to 999, so a leading 0 is allowed, and “not odd” means the last digit is even.

**Variant (Five Rings):** How many non-negative integer solutions does $6\le x_1+x_2+x_3+x_4+x_5\le10$ have?

Asked at: Citadel, Five Rings.
Difficulty: Medium (part 1 easy, part 2 medium, part 3 medium, new-firm variants medium).

## Hint

1. **Phone numbers:** Each position is an independent choice. Use the multiplication principle.
2. **Safe code:** Count codes with no 6 and an even last digit, then subtract those whose three digits are all different.
3. **Digit sum:** Pad numbers below 100000 to five digits with leading zeros. Counting digit strings that sum to 9 is a stars and bars problem.
4. **Digit sum:** Does the upper limit of 9 per digit ever bind here? Check 100000 separately.
5. **Variants:** Count solutions with sum exactly $s$ by stars and bars, then add for $s=6$ to 10, or add a sixth slack variable.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Six-digit phone numbers | $1000000$ |
| 2. Safe codes | $100$ |
| 3. Digit sum 9, up to 100000 | $715$ |

### 1. Count phone numbers

Each of the 6 positions has 10 independent choices:

$$
10^6=\boxed{1000000}.
$$

### 2. Count safe codes without the repeat condition

Excluding 6 leaves 9 possible digits. The last digit must be even and not 6, so it is 0, 2, 4 or 8, giving 4 choices. The first two digits have 9 choices each:

$$
9\times9\times4=324.
$$

### 3. Subtract codes with all digits different

Choose the last digit (4 ways), then the first digit from the 8 remaining allowed digits, then the middle digit from the 7 left:

$$
4\times8\times7=224.
$$

So the codes with at least one repeat number

$$
324-224=\boxed{100}.
$$

If the code could not start with 0, the same method gives 85.

### 4. Count digit sums with stars and bars

Write each number from 1 to 99999 as a five-digit string $d_1d_2d_3d_4d_5$ with leading zeros. We need non-negative digits with

$$
d_1+d_2+d_3+d_4+d_5=9.
$$

By stars and bars, the number of solutions is

$$
\binom{9+4}4=\binom{13}4=715.
$$

No digit can exceed 9 because the total is 9, so the digit limit never binds. The string 00000 has sum 0, and 100000 has digit sum 1, so neither is counted. The answer is

$$
\boxed{715}.
$$

### 5. Interpret the result

All three parts are counting with the multiplication principle. The safe code shows the value of the complement: “at least one repeat” is awkward to count directly but easy as “all minus all-different”. The digit-sum count works because a fixed total turns digits into indistinguishable units shared among positions.

### 6. Variant: a range of sums

Exactly $s$ has $\binom{s+4}4$ solutions, and adding a slack variable shows that a sum of at most $m$ has $\binom{m+5}5$. So the count is

$$
\binom{15}5-\binom{10}5=3003-252=\boxed{2751}.
$$

</details>
