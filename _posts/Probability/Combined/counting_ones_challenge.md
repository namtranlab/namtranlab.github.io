# Counting Ones Challenge

## Question

How many times does the digit 1 appear when you write out all the integers from 1 through 1000?

Assume the numbers are written in ordinary decimal notation, without leading zeros, and every occurrence of the digit counts (so 11 contributes two 1s).

Asked at: Jane Street.
Difficulty: Easy.

## Hint

1. Handle 1000 separately and focus on 1 through 999.
2. Pad every number from 0 to 999 with leading zeros to exactly three digits. Do the added zeros change the count of 1s?
3. In the padded list, how often does each digit appear in the units position? In the tens and hundreds positions?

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

</details>
