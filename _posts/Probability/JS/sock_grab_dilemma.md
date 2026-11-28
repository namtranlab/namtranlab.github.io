# Sock Grab Dilemma

## Question

Your drawer holds 2 black socks, 4 blue socks, and 5 grey socks. You pick socks without looking. What is the least number of socks you must take to be sure of having a matching pair of the same color?

Assume you cannot see the socks while picking, so the answer must work in the worst case.

## Hint

1. How many colors are there?
2. What is the largest number of socks you could take without getting two of the same color?
3. What happens when you take one more sock? Which principle does this use?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Find the worst case

There are 3 colors. You can take one sock of each color, black, blue, and grey, without making a pair. So

$$
3\text{ socks}
$$

are not enough to guarantee a match.

### 2. Add one more sock

A fourth sock must be black, blue, or grey, and each color already has one sock in your hand. So it completes a pair. This is the **pigeonhole principle**: 4 socks in 3 color groups force at least one group to contain 2 socks.

### 3. State the answer

$$
\boxed{4}.
$$

### 4. Why the sock counts do not matter

The numbers 2, 4, and 5 are a distraction. Only the number of colors matters, as long as every color has at least two socks so that a pair is possible. Black has exactly 2, which is enough.

The question asks for a guarantee, not a probability. Taking 2 socks **might** give a pair, but only 4 socks make a pair certain.

</details>
