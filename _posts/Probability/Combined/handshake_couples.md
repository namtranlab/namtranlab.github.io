# Handshake Couples

## Question

At a party of married couples, nobody shakes their own hand or their spouse’s, and each pair shakes hands at most once. Answer each of the following:

1. There are 15 couples. Among the 30 people, 29 have different handshake counts. How many hands did the 30th person shake? (Jane Street)
2. You and your partner host eight other couples. You ask everyone except yourself how many hands they shook, and all 17 answers differ. How many hands did your partner shake? (Citadel)

Assume handshakes are mutual. The Citadel source does not state its question; the standard one is used.

Difficulty: Hard (part 1 hard, part 2 hard).

## Hint

1. What is the largest possible handshake count? How many values are possible, and which ones must the different answers use?
2. The person with the largest count shook hands with everyone except their spouse. Who must have the count 0?
3. Remove that couple. How do everyone else’s counts change? Repeat until one couple is left.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. 15 couples | $14$ |
| 2. Nine couples, your partner | $8$ |

### 1. The possible counts

With $n$ couples, each person can shake at most $2n-2$ hands, so the counts lie in $0,1,\ldots,2n-2$: $2n-1$ values. In both parts, $2n-1$ people give different answers, so they use **every** value exactly once.

### 2. Pair the largest with the smallest

The person with $2n-2$ handshakes greeted everyone except their spouse, so everyone else shook at least one hand. The person with 0 must therefore be that spouse.

### 3. Peel off couples

Remove that couple. Every remaining person lost exactly one handshake, the one with the person who had the maximum. The situation repeats with one fewer couple, so the couples pair up the counts $(2n-2,0)$, $(2n-3,1)$, and so on, each pair adding up to $2n-2$.

### 4. Find the leftover count

The only value that cannot be paired with a different one is the middle value $n-1$. It belongs to the one person left among those asked, who is married to the remaining unasked person. That person, too, ends with $n-1$ handshakes, losing one at each removal.

### 5. Apply to both parts

- **15 couples:** the 30th person shook $\boxed{14}$ hands.
- **9 couples:** your partner shook $\boxed{8}$ hands, and so did you.

### 6. Interpret the result

The answer is always half the maximum. The symmetry of “largest pairs with smallest” leaves exactly one unpaired middle value, and it can only belong to the couple at the center of the puzzle.

</details>
