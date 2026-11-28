# Handshake Enigma

## Question

There are 30 people forming 15 married couples. Each person may shake hands with anyone except themselves and their own spouse, and no pair shakes hands more than once. Among these 30 people, 29 have handshake counts that are all different. How many hands did the remaining person shake?

Assume handshakes are mutual: if A shakes hands with B, both count it.

## Hint

1. What is the largest number of handshakes any one person can make? How many possible counts are there?
2. The 29 different counts must use every possible value except one. Which values do they take?
3. The person with the largest count shook hands with everyone except one person. Who must the person with 0 handshakes be?
4. Remove that couple. How do the counts of everyone else change? Repeat the argument.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

Call the person whose count is unknown $X$.

### 1. Find the possible counts

Each person can shake hands with at most $30-2=28$ people: everyone except themselves and their spouse. So each count is one of the 29 values

$$
0,1,2,\ldots,28.
$$

The 29 people other than $X$ have different counts, so they use **every** value from 0 to 28 exactly once.

### 2. Pair the largest count with the smallest

The person with 28 handshakes shook hands with everyone except their spouse. Therefore, everyone except that spouse has at least one handshake. The person with 0 handshakes must be the spouse of the person with 28.

### 3. Remove that couple and repeat

Remove the couple with counts 28 and 0. Every remaining person shook hands with the person with 28, and none with the person with 0, so each remaining count drops by exactly 1. The other 27 people now have counts

$$
1-1,\ 2-1,\ \ldots,\ 27-1=0,1,\ldots,26,
$$

all different, and $X$’s count also drops by 1. This is the same situation as before, with 14 couples and a maximum of 26 handshakes per person. The same argument shows that the people with original counts 27 and 1 are married. Remove them too.

### 4. Continue until one couple remains

Each step removes the couple with the largest and smallest remaining counts:

$$
(28,0),\ (27,1),\ (26,2),\ \ldots,\ (15,13).
$$

That is 14 couples, using every value except 14. The remaining couple consists of $X$ and the person with 14 handshakes.

### 5. Find X’s count

After the 14 removals, $X$ and their spouse are the only people left, and they cannot shake hands with each other. So each has 0 handshakes in the reduced group. $X$ lost exactly 1 handshake at each of the 14 steps, so originally

$$
\boxed{X\text{ shook 14 hands}}.
$$

### 6. Interpret the result

$X$ has the same count as their spouse, 14, which is exactly half of the maximum of 28. The couples pair counts that add to 28, and the middle value 14 is the only one that cannot be paired with a different value, so it must be shared within the last couple.

</details>
