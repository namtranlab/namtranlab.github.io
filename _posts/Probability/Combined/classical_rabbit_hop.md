# Classical Rabbit Hop

## Question

A rabbit sits on the floor in front of an infinite staircase. For a given stair number $n$, determine the number of ways the rabbit can reach the $n^{th}$ stair under each of the following conditions separately:

1. No restrictions on the leaps.
2. The number of jumps must be odd.
3. The size of each jump must be odd.
4. The number of even-sized jumps is even.

Assume $n$ is a positive integer, every jump moves upward by a positive integer number of stairs, and the rabbit starts at stair 0 and must land exactly on stair $n$. Different orders of jumps count as different ways.

**Variant (Five Rings):** A rabbit climbs a 10-step staircase and may jump any number of steps at a time. How many ways are there to reach the top? (This is part 1 with $n=10$.)

**Variant (Five Rings):** The same rabbit must use an even number of jumps. How many ways are there?

**Variant (Five Rings, Goldman Sachs):** The rabbit may only jump 2 or more steps at a time. How many ways are there?

**Variant (Five Rings, Goldman Sachs):** The rabbit may jump only 1 or 2 steps at a time. How many ways are there?

Asked at: Jane Street, Five Rings, Goldman Sachs.
Difficulty: Hard (part 1 medium, part 2 medium, part 3 medium, part 4 hard, new-firm variants medium).

## Hint

1. **Unrestricted jumps:** Write $n$ as a row of $n$ ones. Place separators in the gaps to indicate where one jump ends and the next begins.
2. **Odd number of jumps:** Relate the number of jumps to the number of separators. Can you pair patterns with even and odd numbers of separators?
3. **Odd-sized jumps:** Split paths according to whether their first jump is 1 or at least 3. Remove a first jump of 1, or reduce a larger odd first jump by 2, to obtain smaller problems.
4. **Even number of even-sized jumps:** Try pairing paths by splitting a first jump $k\ge2$ into $(1,k-1)$, or reversing that operation. How does this affect the number of even-sized jumps?
5. **Variants:** Use parts 1 and 2 with $n=10$. For restricted jump sizes, condition on the first jump to get a Fibonacci-type recursion.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

For $n\ge2$, the answers are:

| Condition | Number of ways |
|---|---:|
| No restrictions | $2^{n-1}$ |
| Odd number of jumps | $2^{n-2}$ |
| Every jump has odd size | $F_n$ |
| Even number of even-sized jumps | $2^{n-2}$ |

Here $F_1=F_2=1$ and $F_n=F_{n-1}+F_{n-2}$ are the Fibonacci numbers. For $n=1$, all four answers are **1**.

### 1. No restrictions on the jumps

A path is an ordered list of positive integers whose sum is $n$. For example, $(2,1,2)$ reaches stair 5 in three jumps.

Represent $n$ as a row of $n$ ones. There are $n-1$ gaps between them. In each gap, either place a separator or leave it empty. Consecutive ones between separators form one jump.

For example, when $n=5$,

$$
1\,1\mid1\mid1\,1
$$

represents jumps $(2,1,2)$.

Every path corresponds to exactly one separator pattern, and each of the $n-1$ gaps has two independent choices. Therefore,

$$
\boxed{2^{n-1}}.
$$

### 2. The number of jumps must be odd

The number of jumps is one more than the number of separators. An odd number of jumps therefore requires an **even number of separators**.

For $n\ge2$, there is at least one gap. Toggle the separator in the first gap: insert it if absent, or remove it if present. This changes the parity of the number of separators. Applying the operation again returns the original pattern.

Thus every even-separator pattern pairs with exactly one odd-separator pattern. Half of all patterns have an even number of separators, so the answer is

$$
\boxed{\frac{2^{n-1}}2=2^{n-2}}.
$$

For $n=1$, the only path is $(1)$, which has one jump, so the answer is 1.

### 3. Every jump must have odd size

Let $a_n$ count paths to stair $n$ using only jumps of sizes $1,3,5,\ldots$.

For $n\ge3$, split paths into two non-overlapping cases:

- **The first jump is 1.** Remove it. The remaining jumps sum to $n-1$, giving $a_{n-1}$ possibilities. Conversely, prepend a jump of 1 to any such path.
- **The first jump is at least 3.** Reduce it by 2. It remains positive and odd, and the jumps now sum to $n-2$, giving $a_{n-2}$ possibilities. Conversely, increase the first jump of any odd-jump path to $n-2$ by 2.

Both transformations are reversible, so

$$
a_n=a_{n-1}+a_{n-2}.
$$

The initial values are

$$
a_1=1\quad\text{from }(1),\qquad
a_2=1\quad\text{from }(1,1).
$$

This is exactly the Fibonacci recurrence. Therefore,

$$
\boxed{a_n=F_n}.
$$

For example, the five paths to stair 5 are

$$
(5),\quad(3,1,1),\quad(1,3,1),\quad(1,1,3),\quad(1,1,1,1,1).
$$

Thus $a_5=F_5=5$.

### 4. The number of even-sized jumps is even

Zero counts as even, so paths containing no even-sized jumps satisfy this condition.

For $n\ge2$, pair paths using the following rule:

- If the first jump is $k\ge2$, replace it with two jumps $(1,k-1)$.
- If the first jump is 1, merge it with the next jump.

A path to $n\ge2$ beginning with 1 must have another jump, so the second operation is always possible. Both operations preserve the total number of stairs climbed.

For example,

$$
(4,1)\longleftrightarrow(1,3,1).
$$

The first path has one even-sized jump, and the second has zero.

To see why the rule always changes parity, consider splitting $k$ into $(1,k-1)$:

- If $k$ is even, both 1 and $k-1$ are odd. The number of even-sized jumps decreases by one.
- If $k$ is odd, $k-1$ is even. The number of even-sized jumps increases by one.

Merging reverses the same change. Applying the pairing rule twice returns the original path, so every path with an even number of even-sized jumps pairs with exactly one path with an odd number.

Exactly half of the unrestricted paths qualify:

$$
\boxed{\frac{2^{n-1}}2=2^{n-2}}.
$$

For $n=1$, the only path is $(1)$. It has zero even-sized jumps, so it qualifies and the answer is 1.

### 5. Variants: the 10-step staircase

**Any jumps:** $2^9=\boxed{512}$. **Even number of jumps:** half of them, $\boxed{256}$, by the pairing in part 2.

**Jumps of 1 or 2:** $c_n=c_{n-1}+c_{n-2}$ with $c_0=c_1=1$, a Fibonacci sequence, so $c_{10}=\boxed{89}$.

**Jumps of at least 2:** $d_n=d_{n-1}+d_{n-2}$ as well (either the first jump is exactly 2, or reduce a larger first jump by 1), with $d_1=0$, $d_2=1$, giving $d_{10}=\boxed{34}$.

</details>
