# Pigeonhole Guarantees

## Question

Answer each of the following:

1. What is the smallest number of people that guarantees five of them share a birth month? (Jane Street)
2. What is the smallest number of people that guarantees two of them share a birth month? (Jane Street)
3. A drawer holds 2 black, 4 blue and 5 gray socks. Picking without looking, what is the smallest number of socks that guarantees a matching pair? (Jane Street, Transmarket Group)

Assume the answer must work for every possible outcome, not just on average.

A related note, Sock Pair Puzzle, asks for the probability that two random socks match instead.

**Variant (Akuna Capital):** Each pair of six cities is joined by one of two kinds of transport. Show that some three cities are all joined by the same kind.

Difficulty: Medium (part 1 easy, part 2 easy, part 3 easy, new-firm variants medium).

## Hint

1. Sort the people or socks into groups: months or colors. How many groups are there?
2. Find the largest number that can still avoid the condition: how many can each group hold without triggering it?
3. One more than that number forces the condition. This is the pigeonhole principle.
4. **Variants:** Pick one city. By pigeonhole, at least 3 of its 5 links have the same kind. Look at the links among those 3 cities.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Five sharing a month | $49$ |
| 2. Two sharing a month | $13$ |
| 3. A matching pair of socks | $4$ |

### 1. Reminder: the pigeonhole principle

If more than $g(k-1)$ items are placed into $g$ groups, some group contains at least $k$ items. So the smallest number that guarantees $k$ in one group is

$$
\boxed{g(k-1)+1}.
$$

### 2. Five people in one month

With 12 months, 48 people can be spread four per month without five sharing. One more forces it:

$$
12\times4+1=\boxed{49}.
$$

### 3. Two people in one month

Twelve people can have different birth months, so 12 is not enough:

$$
12\times1+1=\boxed{13}.
$$

### 4. A matching pair of socks

There are 3 colors. One sock of each color avoids a pair, so 3 is not enough:

$$
3\times1+1=\boxed{4}.
$$

The numbers of socks of each color do not matter, as long as every color has at least two.

### 5. Interpret the result

These are guarantees, not probabilities. Two random people share a birth month fairly often, but only 13 people make it certain. The worst case is always to spread the items as evenly as possible.

### 6. Variant: three cities

City $A$ has 5 links, so at least 3 share a kind, say kind 1, to cities $B$, $C$, $D$. If any link among $B$, $C$, $D$ is kind 1, it forms a kind-1 triangle with $A$. Otherwise all three links among $B$, $C$, $D$ are kind 2, a kind-2 triangle. Either way, $\boxed{\text{a one-kind triangle exists}}$. (Five cities are not enough, so 6 is the smallest number that works.)

</details>
