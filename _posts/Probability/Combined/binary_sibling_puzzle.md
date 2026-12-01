# Binary Sibling Puzzle

## Question

A family has two children. You are told that at least one of them is a girl. What is the probability that the other child is a boy?

Assume each child is a boy or a girl with probability $\frac12$, independently, and the information is “at least one is a girl”, without saying which child.

Asked at: Optiver.
Difficulty: Easy.

## Hint

1. List the equally likely gender combinations for an older and a younger child.
2. Which combinations are ruled out by the information?
3. Among those left, in how many is there a boy?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. List the possibilities

For (older, younger), the four equally likely cases are

$$
GG,\quad GB,\quad BG,\quad BB.
$$

### 2. Apply the information

“At least one is a girl” rules out only $BB$. Three equally likely cases remain: $GG$, $GB$, $BG$.

### 3. Calculate the probability

“The other child is a boy” means the family has one girl and one boy, which holds in $GB$ and $BG$:

$$
P=\boxed{\frac23}.
$$

### 4. Why the answer is not 1/2

The tempting answer, $\frac12$, would be right if you were told that a **specific** child is a girl, for example “the older child is a girl”. Then only $GG$ and $GB$ remain, and the other child is a boy with probability $\frac12$. “At least one” is weaker information: it does not identify which child, so the mixed families $GB$ and $BG$ both stay in play.

</details>
