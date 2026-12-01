# Pigeonhole Guarantees

## Question

Answer each of the following:

1. What is the smallest number of people that guarantees five of them share a birth month? (Jane Street)
2. What is the smallest number of people that guarantees two of them share a birth month? (Jane Street)
3. A drawer holds 2 black, 4 blue and 5 grey socks. Picking without looking, what is the smallest number of socks that guarantees a matching pair? (Jane Street)

Assume the answer must work for every possible outcome, not just on average.

A related note, Sock Pair Puzzle, asks for the probability that two random socks match instead.

Difficulty: Easy (part 1 easy, part 2 easy, part 3 easy).

## Hint

1. Sort the people or socks into groups: months or colors. How many groups are there?
2. Find the largest number that can still avoid the condition: how many can each group hold without triggering it?
3. One more than that number forces the condition. This is the pigeonhole principle.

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

</details>
