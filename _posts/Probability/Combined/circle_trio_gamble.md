# Circle Trio Gamble

## Question

Answer each of the following:

1. Three points are chosen at random on the circumference of a circle. What is the probability that all three lie on some semicircle?
2. A table is made from a circular disc with three legs attached at random points on its edge. What is the probability that the table stands stably?
3. Four points are chosen at random on the surface of a unit sphere. What is the probability that the tetrahedron they form contains the center of the sphere?

Assume points are chosen independently and uniformly. In part 2, the table is stable exactly when the center of the disc lies strictly inside the triangle formed by the three legs.

**Variant (Squarepoint Capital):** $n=100$ points are chosen uniformly on a circle. The probability that all lie on some semicircle is $\frac a{b^c}$ with $b$ as small as possible. Find $a+b+c$.

Asked at: Citadel, Squarepoint Capital.
Difficulty: Hard (part 1 medium, part 2 medium, part 3 hard, new-firm variants medium).

## Hint

1. **Semicircle:** For each point, consider the event that the other two lie within the semicircle starting at that point and going clockwise. Can two of these events happen at once?
2. **Table:** When does the triangle of three points on a circle contain the center? Relate this to part 1.
3. **Sphere:** Choose each point by first choosing a random line through the center and then one of its two endpoints. For three fixed lines and a fixed fourth point, how many of the 8 endpoint choices give a tetrahedron containing the center?
4. **Check in two dimensions:** The same trick with 2 lines and a fixed third point should reproduce part 2.
5. **Variants:** Generalize the leading-point argument: each of the $n$ points leads with probability $\left(\frac12\right)^{n-1}$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Three points on a semicircle | $\frac34$ |
| 2. Tripod table is stable | $\frac14$ |
| 3. Tetrahedron contains the center | $\frac18$ |

### 1. Split by the leading point

Call point $i$ **leading** if the other two points lie within the half-circle that starts at point $i$ and runs clockwise. All three points lie on some semicircle exactly when one of them is leading, and with probability 1 at most one point can be leading.

### 2. Calculate part 1

For a given point, each other point lands in its clockwise half-circle with probability $\frac12$, independently:

$$
P(\text{point }i\text{ leads})=\left(\frac12\right)^2=\frac14.
$$

The three events are disjoint, so

$$
P(\text{same semicircle})=3\times\frac14=\boxed{\frac34}.
$$

A simulation with 200,000 trials gives about 0.749.

### 3. Calculate part 2

A triangle inscribed in a circle contains the center exactly when its vertices do **not** all lie on one semicircle. Therefore,

$$
P(\text{stable})=1-\frac34=\boxed{\frac14}.
$$

### 4. Set up the sphere with random lines

Choosing a uniform point on the sphere is the same as choosing a uniform random line through the center and then one of its two endpoints with probability $\frac12$ each. Choose the first three points this way and the fourth point directly.

### 5. Count the good endpoint choices

Fix the three lines and the fourth point. There are $2^3=8$ equally likely ways to pick the endpoints. With probability 1, exactly one of these 8 choices gives a tetrahedron containing the center. The reason is that the center lies inside exactly when it can be written as a positive combination of the four points, and flipping endpoints flips the signs of the coefficients, so exactly one sign pattern makes them all positive. Therefore,

$$
P(\text{contains the center})=\boxed{\frac18}.
$$

### 6. Check the method in two dimensions

On a circle, fix 2 random lines and a third point. Of the $2^2=4$ endpoint choices, exactly one gives a triangle containing the center, so the probability is $\frac14$, matching part 2. In general, $n+1$ random points on the sphere in $\mathbb R^n$ surround the center with probability $\frac1{2^n}$.

### 7. Variant: 100 points

The leading-point events are disjoint, so $P=\frac n{2^{n-1}}=\frac{100}{2^{99}}=\frac{25}{2^{97}}$, giving $a+b+c=25+2+97=\boxed{124}$.

</details>
