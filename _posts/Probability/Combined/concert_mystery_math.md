# Concert Mystery Math

## Question

Of the people attending a concert, $\frac5{12}$ are adults. A bus carrying 50 more people arrives. Now $\frac{11}{25}$ of the attendees are adults. What is the minimum number of adults who could have been at the concert before the bus arrived?

Assume the numbers of attendees and adults are whole numbers at both times, and the bus carries between 0 and 50 adults.

Asked at: Jane Street, Two Sigma.
Difficulty: Medium.

## Hint

1. Let $N$ be the number of attendees before the bus arrives. What must $N$ be divisible by for $\frac5{12}N$ to be a whole number?
2. After the bus arrives there are $N+50$ attendees. What must $N+50$, and therefore $N$, be divisible by?
3. Combine the two conditions to write $N$ in terms of a single positive integer, then express the number of adults on the bus.
4. That number must be between 0 and 50. Choose the smallest $N$ that works.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

Let:

- $N$: the number of attendees before the bus.
- $b$: the number of adults on the bus, with $0\le b\le50$.

### 1. Use the first fraction

Before the bus there are $\frac5{12}N$ adults. Since 5 and 12 share no factor, this is a whole number only when

$$
12\mid N.
$$

### 2. Use the second fraction

After the bus there are $N+50$ attendees and $\frac{11}{25}(N+50)$ adults. Since 11 and 25 share no factor, this requires $25\mid N+50$. Because $25\mid50$, this is the same as

$$
25\mid N.
$$

### 3. Combine the conditions

$N$ must be divisible by both 12 and 25, which share no factor, so $N$ is a multiple of 300:

$$
N=300m,\qquad m=1,2,3,\ldots
$$

Then the adults before and after are

$$
\frac5{12}\cdot300m=125m,\qquad \frac{11}{25}(300m+50)=132m+22.
$$

### 4. Check the bus

The adults on the bus are the difference:

$$
b=(132m+22)-125m=7m+22.
$$

We need $0\le b\le50$, which holds for $m=1,2,3,4$. The smallest choice, $m=1$, gives $N=300$ and

$$
\boxed{125\text{ adults before the bus}}.
$$

### 5. Verify the answer

With $m=1$, the bus carries $b=29$ adults and 21 children. Before: $125$ of $300$ is $\frac5{12}$. After: $125+29=154$ adults out of $350$ attendees, and

$$
\frac{154}{350}=\frac{11}{25}.
$$

Both fractions match, so 125 is achievable, and no smaller multiple of 300 exists.

</details>
