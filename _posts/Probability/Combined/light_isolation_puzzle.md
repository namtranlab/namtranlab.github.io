# Light Isolation Puzzle

## Question

A $3\times3$ grid of lamps has each lamp lit independently with probability $\frac12$. What is the probability that no two neighboring lamps (lamps in cells that share a side) are both lit?

Assume lamps are independent, and diagonal neighbors do not count as neighbors.

**Variant (Five Rings):** A fair coin is tossed $n$ times, and no two heads appear in a row. Let $p(n)$ be the probability that the first toss was heads. Find $p(10)$.

Asked at: Jane Street, Five Rings.
Difficulty: Medium (main question medium, new-firm variants medium).

## Hint

1. All $2^9$ patterns are equally likely, so the task is to count the valid patterns.
2. Work row by row. List the patterns of a single row of 3 lamps with no two adjacent lamps lit.
3. Two consecutive rows are compatible if no column has a lit lamp in both. Count compatible choices for each possible middle row.
4. **Variants:** Count sequences with no two adjacent heads, like rows with no two adjacent lit lamps. Which Fibonacci numbers appear?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Reduce to counting

Each of the 9 lamps is lit or unlit with probability $\frac12$, so all

$$
2^9=512
$$

patterns are equally likely. We need the number of patterns with no two side-adjacent lit lamps.

### 2. List the valid rows

Write a row as three digits, with 1 for lit. A row has no two adjacent lit lamps in exactly 5 cases:

$$
000,\ 100,\ 010,\ 001,\ 101.
$$

### 3. Count compatible neighbors for each row

A row above or below must not have a lit lamp in the same column. For each valid row, the number of compatible valid rows is:

| Row | Compatible rows | Count |
|---|---|---:|
| 000 | all five | 5 |
| 100 | 000, 010, 001 | 3 |
| 010 | 000, 100, 001, 101 | 4 |
| 001 | 000, 100, 010 | 3 |
| 101 | 000, 010 | 2 |

### 4. Count the full grids

Choose the middle row first. The top and bottom rows each need only to be compatible with the middle row, and they do not touch each other, so the choices multiply. A middle row with $c$ compatible rows gives $c^2$ grids:

$$
5^2+3^2+4^2+3^2+2^2=25+9+16+9+4=63.
$$

### 5. Calculate the probability

$$
P(\text{no two neighbors lit})=\boxed{\frac{63}{512}\approx12.30\%}.
$$

### 6. Interpret the result

Each grid has 12 neighboring pairs, and each pair is lit together with probability $\frac14$. Requiring all 12 pairs to avoid that is restrictive, so only about one pattern in eight qualifies. The row-by-row method (a transfer-matrix count) extends to larger grids, where listing patterns directly becomes impossible.

### 7. Variant: no two heads in a row

Sequences of length $n$ with no “HH” number $F_{n+2}$ (Fibonacci, $F_1=F_2=1$). Those starting with H must continue with T, then any valid sequence of length $n-2$: $F_n$ of them. So

$$
p(n)=\frac{F_n}{F_{n+2}},\qquad p(10)=\boxed{\frac{55}{144}}.
$$

</details>
