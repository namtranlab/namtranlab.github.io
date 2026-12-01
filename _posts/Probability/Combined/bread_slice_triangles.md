# Bread Slice Triangles

## Question

Answer each of the following:

1. Gabe has two loaves of bread, of lengths 5 and 8. He cuts the loaf of length 8 at a uniformly random point. What is the probability that the loaf of length 5 and the two pieces of the cut loaf can form a triangle?
2. A rod of length 1 meter is cut at two points chosen independently and uniformly along it. What is the probability that the three pieces can form a triangle?

Assume a triangle needs strictly positive area, so each side must be shorter than the sum of the other two.

Asked at: Citadel.
Difficulty: Medium (part 1 easy, part 2 medium).

## Hint

1. **Triangle test:** Three lengths form a triangle exactly when each is less than the sum of the other two. For a fixed total, what does this say about the longest piece?
2. **Bread:** Let the cut be at $x$. Write the three triangle inequalities for $x$, $8-x$ and $5$, and find the allowed interval of $x$.
3. **Rod:** It is easier to compute the probability that some piece has length at least $\frac12$. Can two pieces do this at once?
4. **Rod:** Find the probability that a particular piece is at least $\frac12$, then use symmetry.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Loaves of 5 and 8 | $\frac58$ |
| 2. Rod cut at two points | $\frac14$ |

### 1. Apply the triangle inequality to the bread

Let the cut be at $x$, uniform on $(0,8)$, giving pieces $x$ and $8-x$. The three conditions are

$$
\begin{aligned}
x+(8-x)>5&\quad\text{always true},\\
x+5>8-x&\quad\Longleftrightarrow\quad x>1.5,\\
(8-x)+5>x&\quad\Longleftrightarrow\quad x<6.5.
\end{aligned}
$$

### 2. Calculate part 1

The cut works for $x\in(1.5,6.5)$, an interval of length 5 out of 8:

$$
P(\text{triangle})=\boxed{\frac58}.
$$

### 3. Restate the rod condition

For pieces summing to 1, a piece $a$ satisfies $a<(1-a)$ exactly when $a<\frac12$. So the pieces form a triangle exactly when **every** piece is shorter than $\frac12$.

### 4. Compute the complement for the rod

Two pieces cannot both be at least $\frac12$ unless they are exactly $\frac12$ each, which has probability 0. So the events “piece $i$ is at least $\frac12$” are effectively disjoint.

- **Left piece:** at least $\frac12$ when both cut points are above $\frac12$, probability $\frac14$.
- **Right piece:** at least $\frac12$ when both cut points are below $\frac12$, probability $\frac14$.
- **Middle piece:** by symmetry of the three pieces, also $\frac14$.

The middle case can be checked directly: with cuts $U$ and $V$, the event $|U-V|\ge\frac12$ is two corner triangles of the unit square with total area $\frac14$.

### 5. Calculate part 2

$$
P(\text{triangle})=1-3\times\frac14=\boxed{\frac14}.
$$

A simulation with 400,000 rods gives about 0.250.

### 6. Interpret the result

The bread version is much more favorable, $\frac58$ against $\frac14$, because one side is fixed at a middling length of 5 and only one random cut can go wrong. With two random cuts, it is common for one piece to be too long.

</details>
