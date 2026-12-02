# Dartboard Rings

## Question

A dartboard consists of circles of radius 1, 2 and 3, and darts land uniformly on the board. Answer each of the following:

1. What is the probability that a dart lands in the middle ring, between radius 1 and 2? (Belvedere Trading)
2. Three darts are thrown. What is the probability that each lands in a different region? (IMC)
3. A point is chosen uniformly in the unit disk. What is its expected distance from the center? (Five Rings)

Assume darts are independent and every dart hits the board.

Difficulty: Medium (part 1 easy, part 2 medium, part 3 medium).

## Hint

1. **Areas:** With a uniform dart, a region’s probability is its share of the area. What are the areas of the three regions?
2. **Different regions:** Count the orders in which three darts can occupy the three regions.
3. **Distance:** The chance of being within distance $r$ of the center is $r^2$. Find the density of the distance and its mean.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Middle ring | $\frac13$ |
| 2. Three different regions | $\frac{10}{81}$ |
| 3. Expected distance | $\frac23$ |

### 1. Region probabilities

The regions have areas in the ratio $1:3:5$ (that is, $\pi$, $4\pi-\pi$ and $9\pi-4\pi$), so their probabilities are $\frac19$, $\frac39$ and $\frac59$. The middle ring has probability $\boxed{\frac13}$.

### 2. Three different regions

Assign the three darts to the three regions in any of $3!$ orders:

$$
P=6\cdot\frac19\cdot\frac39\cdot\frac59=\frac{90}{729}=\boxed{\frac{10}{81}}.
$$

### 3. Expected distance

The distance $R$ satisfies $P(R\le r)=r^2$, so its density is $2r$ and

$$
\mathbb E[R]=\int_0^1r\cdot2r\,dr=\boxed{\frac23}.
$$

### 4. Interpret the result

Uniform points in a disk are pulled toward the rim, because outer rings have more area. That is why the expected distance is $\frac23$ rather than $\frac12$, and why the outer ring alone gets more than half the darts.

</details>
