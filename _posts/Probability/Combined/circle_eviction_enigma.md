# Circle Eviction Enigma

## Question

Answer each of the following:

1. The numbers $1,2,\ldots,2000$ are placed clockwise around a circle. Starting at 1, remove it, keep 2, remove 3, keep 4, and so on, alternating until you complete a full cycle. Then start a new cycle by removing the first remaining number, keeping the second, and so on. Repeat until every number has been removed. Which number is removed last?
2. The integers 1 through 1000 are arranged in a circle in increasing order. Starting at 1, eliminate 1, skip the next number, eliminate the next, and keep alternating around the circle, continuing the pattern without restarting at each lap, until one number remains. Which number is it?

Assume “cycle” in part 1 means one pass through the numbers remaining at the start of that pass.

Asked at: Citadel.
Difficulty: Hard (part 1 medium, part 2 hard).

## Hint

1. **Restart each cycle:** After the first cycle, which numbers remain? After the second? Find a pattern in terms of powers of 2.
2. **Restart each cycle:** Which number survives the most cycles?
3. **Continuous alternation:** Try small circles. If the circle has $2^m$ numbers, which one survives, and where does the next round start?
4. **Continuous alternation:** Write $1000=2^m+L$. After $L$ eliminations, how many numbers remain, and which number is next in line?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Restart each cycle, 2000 numbers | $1024$ |
| 2. Continuous alternation, 1000 numbers | $976$ |

### 1. Track the survivors when each cycle restarts

Each cycle removes the 1st, 3rd, 5th, … remaining numbers and keeps the 2nd, 4th, 6th, …

- After cycle 1, the survivors are the multiples of 2.
- In cycle 2, the list is $2,4,6,\ldots$, and keeping every second one leaves the multiples of 4.

Because every cycle restarts by removing the first number, the same thing happens each time: after $j$ cycles, the survivors are exactly the multiples of $2^j$ that are at most 2000.

### 2. Find the last number removed in part 1

The number removed last is the one that survives the most cycles, which is the number divisible by the highest power of 2. The largest power of 2 not exceeding 2000 is $2^{10}=1024$, and it is the only multiple of 1024 up to 2000. Therefore,

$$
\boxed{1024}.
$$

In general, the last number removed is the largest power of 2 not exceeding $n$.

### 3. Solve continuous alternation for a power of 2

Now the pattern carries over from one lap to the next. Suppose the circle has $2^m$ numbers. One full lap eliminates every second number and keeps the rest, and since the count is even, the next action is again an elimination at the start of the circle. So the situation repeats with $2^{m-1}$ numbers, still starting at the first. Repeating down to 1 number, the survivor is the **last** number in the original order.

### 4. Reduce part 2 to a power of 2

Write $1000=512+488$. Make the first 488 eliminations: these remove $1,3,5,\ldots,975$ and skip $2,4,\ldots,976$. Now $512=2^9$ numbers remain, and the next action eliminates 977. By Step 3, the survivor is the last number in the circle counted from 977, which is the number just before 977:

$$
\boxed{976}.
$$

In general, for $n=2^m+L$ with $0\le L<2^m$, the survivor is $2L$, or $n$ when $L=0$. This is the Josephus problem with the first person eliminated.

### 5. Why the two parts differ

The rules look alike, but restarting each cycle changes which numbers are removed whenever a cycle ends on an odd count. In part 1 the removed set depends only on divisibility by powers of 2; in part 2 the starting point drifts around the circle. Applying the continuous rule to 2000 numbers would give 1952, not 1024.

</details>
