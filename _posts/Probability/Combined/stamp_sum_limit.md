# Impossible Postage

## Question

You have an unlimited supply of stamps worth 5 and 21. What is the largest total value that cannot be made using these stamps?

Assume totals are made by using non-negative whole numbers of each stamp.

Asked at: Jane Street, Goldman Sachs.
Difficulty: Medium.

## Hint

1. Since $\gcd(5,21)=1$, every large enough total can be made. Why does it help to look at totals by their remainder when divided by 5?
2. For each remainder, find the smallest multiple of 21 with that remainder. Every larger total with the same remainder is then reachable by adding 5s.
3. The largest unreachable total sits just below the largest of these smallest values. Alternatively, recall the formula for two coprime values $a$ and $b$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Sort totals by remainder modulo 5

Adding a 5-stamp keeps the remainder modulo 5 unchanged. So once a total with a given remainder can be made, every larger total with the same remainder can be made too, by adding 5s.

The remainder of a total comes only from the 21-stamps, since $21\equiv1\pmod5$. Using $k$ stamps of 21 gives remainder $k\bmod5$.

### 2. Find the smallest reachable total for each remainder

| Remainder mod 5 | Smallest total | Made as |
|---:|---:|---|
| 0 | 0 | no stamps |
| 1 | 21 | $21$ |
| 2 | 42 | $2\times21$ |
| 3 | 63 | $3\times21$ |
| 4 | 84 | $4\times21$ |

### 3. Find the largest unreachable total

For remainder 4, the totals 4, 9, …, 79 are below 84 and cannot be made, while 84, 89, … can. For the other remainders, every total from 64 upward can be made. So the largest total that cannot be made is

$$
84-5=\boxed{79}.
$$

### 4. Verify the answer

Subtracting 21-stamps from 79 gives $79,\ 58,\ 37,\ 16$, none of which is a multiple of 5, so 79 cannot be made. The five consecutive totals after it can:

$$
80=16\times5,\quad81=21+12\times5,\quad82=2\times21+8\times5,\quad83=3\times21+4\times5,\quad84=4\times21.
$$

Adding 5s to these covers every larger total.

### 5. Reminder: the Frobenius formula

For coprime positive integers $a$ and $b$, the largest total that cannot be made is

$$
\boxed{ab-a-b}.
$$

Here $5\times21-5-21=79$, matching the direct argument.

</details>
