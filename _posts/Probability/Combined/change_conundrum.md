# Change Conundrum

## Question

Brian has exactly 60 cents in nickels (5 cents), dimes (10 cents) and quarters (25 cents). Let $N$ be the number of coins. For some $N$, the total and $N$ determine exactly how many of each coin he has; for others, two or more combinations are possible. What is the smallest $N$ for which the total and $N$ are not enough to identify the coins?

Assume Brian has at least one coin and any of the three types may be absent.

Asked at: IMC.

Difficulty: Medium.

## Hint

1. Let $n$, $d$, $q$ be the numbers of nickels, dimes and quarters. Write the two equations for the total value and the number of coins.
2. The number of quarters is 0, 1 or 2. For each, list the possible $(n,d)$.
3. Group the combinations by $N=n+d+q$ and find the smallest $N$ that appears twice.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. List all combinations

Solving $5n+10d+25q=60$:

| $N$ | Combinations $(n,d,q)$ |
|---:|---|
| 3 | $(0,1,2)$ |
| 4 | $(2,0,2)$ |
| 5 | $(1,3,1)$ |
| 6 | $(0,6,0)$, $(3,2,1)$ |
| 7 | $(2,5,0)$, $(5,1,1)$ |
| 8 | $(4,4,0)$, $(7,0,1)$ |
| 9 to 12 | one each |

### 2. Find the first repeat

$N=3,4,5$ each have one combination, and no combination uses 1 or 2 coins. The first $N$ with two combinations is

$$
\boxed{6}:\ \text{six dimes, or three nickels, two dimes and a quarter}.
$$

### 3. Interpret the result

Two combinations with the same value and the same number of coins must differ by a trade that keeps both. The smallest such trade is 4 dimes for 3 nickels and 1 quarter: both are 40 cents in 4 coins. Six dimes is the first combination that contains 4 dimes to trade, which is why the ambiguity starts at $N=6$.

</details>
