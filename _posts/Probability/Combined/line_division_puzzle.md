# Line Division Puzzle

## Question

What is the greatest number of regions into which 10 straight lines, no two parallel, can divide a plane? For example, one line divides the plane into 2 regions.

Assume the maximum is reached by lines in general position: no two parallel and no three through a common point.

Asked at: Jane Street, Five Rings.
Difficulty: Medium.

## Hint

1. Add the lines one at a time. When the $n$th line is added, how many of the earlier lines can it cross?
2. Those crossing points cut the new line into pieces. How many pieces are there, and what does each piece do to the region it passes through?
3. Turn this into a recurrence for the number of regions $R(n)$, and sum it.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

Let $R(n)$ be the maximum number of regions formed by $n$ lines.

### 1. Count what a new line adds

Suppose $n-1$ lines are already drawn, and we add the $n$th line. It crosses each earlier line at most once, so it meets at most $n-1$ crossing points. These points cut the new line into at most $n$ pieces.

Each piece runs through one existing region and splits it into two. So the new line adds at most $n$ regions, with equality exactly when it crosses every earlier line at a different point.

### 2. Write the recurrence

With no lines there is 1 region. Therefore,

$$
R(0)=1,\qquad R(n)=R(n-1)+n.
$$

### 3. Solve the recurrence

Adding up the increments,

$$
R(n)=1+(1+2+\cdots+n)=1+\frac{n(n+1)}2.
$$

### 4. Apply it to 10 lines

$$
R(10)=1+\frac{10\times11}2=1+55=\boxed{56}.
$$

### 5. Check small cases

$R(1)=2$, $R(2)=4$, and $R(3)=7$, which match a quick sketch: three lines in general position make a triangle surrounded by 6 unbounded regions.

### 6. Why “no two parallel” is not enough

The maximum also needs **no three lines through one point**. If three lines meet at a single point, the newest one crosses the others at fewer distinct points and adds fewer regions. With 10 lines all through one point, for example, there are only 20 regions.

</details>
