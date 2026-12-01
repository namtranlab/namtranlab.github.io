# Max Stone Product

## Question

Suppose you have 20 stones, and you can place these stones into groups of any size. For example, if you form 10 groups of size 2, the score is the product of the group sizes, namely $2^{10}$. Determine the maximum possible score by choosing the optimal grouping.

All stones must be used, and each group must contain a positive integer number of stones.

**Variant:** You have 100 pennies instead, organized into stacks, and your payout is the product of the stack sizes. For example, stacks of 10, 20 and 70 pay $10\cdot20\cdot70=14000$. The best arrangement pays $a\cdot b^c$, where $a$ and $b$ are coprime. Determine $abc$.

Asked at: Jane Street.
Difficulty: Medium.

## Hint

1. Can a group of size 1 help maximize a product? Compare keeping it separate with combining it with another group.
2. For a group of size $n\ge5$, compare its contribution $n$ with the product obtained by splitting it into groups of sizes 3 and $n-3$.
3. A group of size 4 can be replaced by two groups of size 2 without changing the score.
4. Compare three groups of size 2 with two groups of size 3. Both use six stones.
5. Use these observations to build an optimal grouping whose sizes sum to 20.
6. **Variant:** The same rules apply to 100 pennies. What remainder does 100 leave when divided by 3, and how should that remainder be handled?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

The maximum score is obtained with **six groups of 3 and one group of 2**:

$$
20=3+3+3+3+3+3+2.
$$

Their product is

$$
\boxed{3^6\cdot2=1458}.
$$

### 1. Avoid groups of size 1

If a grouping contains a group of size 1, combine it with another group of size $a$. The contribution of these two groups changes from

$$
1\cdot a=a
$$

to

$$
a+1>a.
$$

The other groups are unchanged, so the total product increases. Thus an optimal grouping contains no groups of size 1.

### 2. Split groups of size 5 or larger

A group of size $n\ge5$ can be split into groups of sizes 3 and $n-3$. This preserves the number of stones but replaces the factor $n$ with $3(n-3)$.

The improvement is

$$
3(n-3)-n=2n-9>0\qquad\text{for }n\ge5.
$$

Therefore, no optimal grouping contains a group of size 5 or larger.

### 3. Reduce the remaining choices to 2 and 3

Only group sizes 2, 3, and 4 remain. A group of size 4 can be replaced by two groups of size 2 without changing the product, since

$$
4=2\cdot2.
$$

Consequently, we can find an optimal grouping using only groups of sizes 2 and 3.

### 4. Prefer two groups of 3 over three groups of 2

Both arrangements use six stones, but

$$
3\cdot3=9>2\cdot2\cdot2=8.
$$

Thus an optimal grouping using only 2s and 3s cannot contain three or more groups of size 2: replacing three such groups with two groups of size 3 would increase the score.

### 5. Fit the groups to 20 stones

Let $a$ be the number of groups of size 2 and $b$ the number of groups of size 3. We need

$$
2a+3b=20,
$$

with $a$ equal to 0, 1, or 2.

- If $a=0$, the remaining 20 stones cannot be divided into groups of 3.
- If $a=1$, the remaining 18 stones form six groups of 3.
- If $a=2$, the remaining 16 stones cannot be divided into groups of 3.

Therefore, the optimal choice is $a=1$ and $b=6$:

$$
\boxed{\text{Maximum score}=2\cdot3^6=1458}.
$$

### 6. Variant: 100 pennies

Steps 1 through 4 do not depend on the total, so the best arrangement again uses only stacks of 3 with at most two stacks of 2. Now we need $2a+3b=100$ with $a\in\{0,1,2\}$:

- If $a=0$, 100 is not divisible by 3.
- If $a=1$, the remaining 98 is not divisible by 3.
- If $a=2$, the remaining 96 forms 32 stacks of 3.

The maximum payout is therefore

$$
2^2\cdot3^{32}=4\cdot3^{32}.
$$

In the form $a\cdot b^c$ with $a$ and $b$ coprime, $a=4$, $b=3$ and $c=32$, so

$$
\boxed{abc=4\times3\times32=384}.
$$

The two stacks of 2 could equally be one stack of 4. Either way, the remainder of 1 when dividing by 3 is absorbed by turning a $3+1$ into $2+2$, since $2\cdot2>3\cdot1$.

</details>
