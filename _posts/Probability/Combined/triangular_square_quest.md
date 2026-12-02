# Triangular Square Quest

## Question

A right triangle has legs of length 15 and 10. What is the largest possible area of a square that fits entirely inside the triangle?

Assume the square may be placed in any position and orientation.

**Variant (Squarepoint Capital):** Two circles share a center. A chord of the outer circle of length 8 is tangent to the inner circle. What is the area between the circles?

**Variant (Transmarket Group):** An ant walks on the surface of a unit cube from one corner to the opposite corner. If $d$ is the shortest path length, find $d^2$.

Asked at: Citadel, Squarepoint Capital, Transmarket Group.
Difficulty: Medium (main question medium, new-firm variants easy).

## Hint

1. Two natural placements exist: a square in the right-angle corner with two sides along the legs, and a square with one side on the hypotenuse. Try both.
2. **Corner square:** Place the right angle at the origin with legs along the axes. The square’s far corner $(s,s)$ must lie on the hypotenuse. Write the hypotenuse’s equation.
3. **Hypotenuse square:** Use similar triangles with the altitude $h$ to the hypotenuse $c$. A square standing on the hypotenuse has side $\frac{ch}{c+h}$.
4. Compare the two areas.
5. **Variants:** For the annulus, draw the radius to the tangent point. For the ant, unfold two faces into a flat $1\times2$ rectangle.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Place the corner square

Put the right angle at the origin, with the legs along the axes to $(15,0)$ and $(0,10)$. The hypotenuse is

$$
\frac x{15}+\frac y{10}=1.
$$

A square with sides along the legs has its far corner at $(s,s)$, which must lie on the hypotenuse.

### 2. Solve for the corner square’s side

$$
\frac s{15}+\frac s{10}=1\quad\Longrightarrow\quad s=\frac{15\times10}{15+10}=6,
$$

so its area is 36.

### 3. Check the square on the hypotenuse

The hypotenuse is $c=\sqrt{15^2+10^2}=\sqrt{325}\approx18.03$, and the altitude to it is $h=\frac{15\times10}c\approx8.32$. A square standing on the hypotenuse has side

$$
\frac{ch}{c+h}=\frac{150}{c+h}\approx\frac{150}{26.35}\approx5.69,
$$

so its area is about 32.4, smaller than 36.

### 4. State the answer

$$
\boxed{36}.
$$

### 5. Interpret the result

For any right triangle with legs $a$ and $b$, the corner square has side $\frac{ab}{a+b}$, and the square on the hypotenuse has side $\frac{ab}{c+h}$. Since $c+h>a+b$, which follows from $(c+h)^2=c^2+2ab+h^2>(a+b)^2$, the corner square always wins.

### 6. Variants: two quick geometry facts

**Annulus.** The radius to the tangent point is perpendicular to the chord and bisects it, so $R^2-r^2=4^2$, and the area is $\pi(R^2-r^2)=\boxed{16\pi}$, without knowing either radius.

**Ant on a cube.** Unfolding two adjacent faces gives a $1\times2$ rectangle whose diagonal is the shortest path: $d^2=1^2+2^2=\boxed{5}$.

</details>
