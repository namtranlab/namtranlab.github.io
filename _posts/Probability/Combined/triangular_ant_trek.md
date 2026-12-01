# Triangular Ant Trek

## Question

Three ants sit on an equilateral triangle, one at each corner. Each ant independently picks a direction, clockwise or counterclockwise, and walks along the edges at the same speed. What is the probability that no two ants collide?

Assume each direction has probability $\frac12$, and the source’s wording (one ant on each side) is read in the standard way: one ant per corner, all moving around the perimeter.

Asked at: Citadel.
Difficulty: Easy.

## Hint

1. How many equally likely combinations of directions are there?
2. If two neighboring ants walk toward each other along the same edge, they collide. Which direction patterns avoid this completely?
3. Count those patterns and divide.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Count the patterns

Each of the 3 ants has 2 choices, so there are $2^3=8$ equally likely direction patterns.

### 2. Find the safe patterns

If the ants do not all move the same way, then some ant moving clockwise is followed, going clockwise, by an ant moving counterclockwise. Those two walk toward each other along the edge between them and collide. If all three move in the same direction, they chase each other around the triangle at equal speed and never meet. So the safe patterns are “all clockwise” and “all counterclockwise”.

### 3. Calculate the probability

$$
P(\text{no collision})=\frac28=\boxed{\frac14}.
$$

### 4. Interpret the result

The argument works for any polygon: with $n$ ants on the corners of an $n$-gon, only the two uniform patterns are safe, so the probability is $\frac2{2^n}=\frac1{2^{n-1}}$. Collisions become almost certain as the number of ants grows.

</details>
