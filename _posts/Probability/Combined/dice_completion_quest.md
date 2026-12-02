# Dice Completion Quest

## Question

You repeatedly roll a fair six-sided die. Consider two targets:

1. Every face 1 through 6 appears at least once. What is the expected number of rolls needed?
2. Every face appears at least twice. What is the expected number of rolls needed?

Rolls that give the first appearance of a face may also be followed by its second appearance before all faces have been seen once. Explain why it is incorrect to split target 2 into two independent phases (first collect one of each face, then wait for a second of each), and justify that the whole sequence must be considered together, for example with the tail-sum formula for expectations.

Assume the rolls are independent.

**Variant (Goldman Sachs):** A walk on 10 vertices moves to a uniformly random vertex (possibly the same one) at each step. What is the expected number of moves to visit every vertex, to the nearest whole number?

Asked at: Jane Street, Goldman Sachs.
Difficulty: Hard (part 1 medium, part 2 hard, new-firm variants medium).

## Hint

1. **At least once:** Split the process into stages according to how many distinct faces have been seen. How long does each stage last on average?
2. **Why two phases fail:** By the time every face has appeared once, how many faces have typically already appeared twice?
3. **At least twice:** Track the state $(a,b)$, where $a$ faces have not appeared yet and $b$ faces have appeared exactly once. Write a first-step equation for the expected remaining rolls from each state.
4. **Tail sum:** For a non-negative integer variable $T$, use

$$
\mathbb E[T]=\sum_{k\ge0}P(T>k),
$$

and compute $P(T\le k)$ for the whole sequence of $k$ rolls at once.
5. **Variants:** The starting vertex is already visited. Each move is a uniform coupon from 10, so this is the coupon collector problem with 9 coupons still missing.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Target | Expected rolls |
|---|---:|
| Every face at least once | $\frac{147}{10}=14.7$ |
| Every face at least twice | $\frac{390968681}{16200000}\approx24.13$ |

### 1. Every face at least once

When $j$ distinct faces have been seen, each roll shows a new face with probability $\frac{6-j}6$. The wait for the next new face is geometric with mean $\frac6{6-j}$. Adding the six stages,

$$
\mathbb E[T_1]=\frac66+\frac65+\frac64+\frac63+\frac62+\frac61=6\left(1+\frac12+\cdots+\frac16\right)=\boxed{\frac{147}{10}=14.7}.
$$

### 2. Why two independent phases are wrong

The two-phase idea says: first wait 14.7 rolls to see every face, then wait another 14.7 rolls to see every face again, for a total of 29.4. This **overcounts**. While you are waiting for the last few new faces, the faces you have already seen keep reappearing, so many of them reach two appearances before phase 1 even ends.

For example, the last new face takes on average 6 rolls to appear, and during that time the other five faces are being rolled repeatedly. The second phase does not start from scratch, so the stages are not independent, and their expected lengths cannot simply be added. The state of the whole process (how many faces have 0, 1, or at least 2 appearances) has to be tracked together.

### 3. Set up the state recursion for target 2

Let $E(a,b)$ be the expected number of further rolls when $a$ faces have not appeared and $b$ faces have appeared exactly once. The other $6-a-b$ faces are already done. On the next roll:

- with probability $\frac a6$ an unseen face appears, moving to $(a-1,b+1)$;
- with probability $\frac b6$ a once-seen face appears, moving to $(a,b-1)$;
- with probability $\frac{6-a-b}6$ a finished face appears, and the state is unchanged.

Conditioning on the first roll and solving for $E(a,b)$ gives

$$
\boxed{E(a,b)=\frac{6+a\,E(a-1,b+1)+b\,E(a,b-1)}{a+b}},\qquad E(0,0)=0.
$$

The answer is $E(6,0)$. Because every state depends only on states with fewer missing appearances, the recursion can be evaluated exactly from $E(0,0)$ upward.

### 4. Evaluate the recursion

There are only 28 states, so a short exact computation is the most reliable way to finish:

```python
from fractions import Fraction as F
from functools import lru_cache

@lru_cache(None)
def E(a, b):
    # a faces unseen, b faces seen exactly once
    if a == 0 and b == 0:
        return F(0)
    total = F(6)
    if a: total += a * E(a - 1, b + 1)
    if b: total += b * E(a, b - 1)
    return total / (a + b)

print(E(6, 0), float(E(6, 0)))  # exact recurrence, not a simulation
```

This gives

$$
\mathbb E[T_2]=\boxed{\frac{390968681}{16200000}\approx24.13}.
$$

### 5. Confirm with the tail-sum formula

The tail-sum formula treats the whole sequence at once: $T_2>k$ means that after $k$ rolls some face has appeared fewer than twice. A convenient way to evaluate it is to imagine rolls arriving at random times at rate 1 (a Poisson process). Then each face appears independently at rate $\frac16$, and a face has at least two appearances by time $t$ with probability $1-e^{-t/6}(1+\frac t6)$. Applying the continuous tail-sum formula to the finishing time,

$$
\mathbb E[T_2]=\int_0^\infty\left[1-\left(1-e^{-t/6}\left(1+\frac t6\right)\right)^6\right]dt\approx24.13,
$$

which matches the recursion. For target 1, a face only needs one appearance, so $1-e^{-t/6}\left(1+\frac t6\right)$ is replaced by $1-e^{-t/6}$, and the integral gives 14.7.

### 6. Interpret the result

Collecting a second copy of every face costs only about 9.4 extra rolls on average, not another 14.7. Most second appearances happen “for free” while you are still waiting for the rare missing faces.

### 7. Variant: covering a complete graph

With $j$ vertices unvisited, a move finds a new one with probability $\frac j{10}$. So

$$
\mathbb E=\sum_{j=1}^9\frac{10}j=10H_9\approx28.3,
$$

which rounds to $\boxed{28}$.

</details>
