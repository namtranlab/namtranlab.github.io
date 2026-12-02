# Planet Alignment

## Question

Three planets orbit a star in the same direction and in the same plane. The first completes an orbit every 40 years, the second every 60 years, and the third every 90 years. The three planets are currently in a straight line with the star. After how many years will all three next be aligned with the star again?

Assume circular orbits at constant angular speeds, all three planets start on the same side of the star, and “aligned” means all three are again on one ray from the star.

Asked at: Jane Street.
Difficulty: Medium.

## Hint

1. Measure each planet’s angle in full turns. How many turns has each completed after $t$ years?
2. Two planets are together again when their angle difference is a whole number of turns. Find how often planets 1 and 2 meet, and how often planets 2 and 3 meet.
3. All three are aligned when both pairs are together at the same time. Find the smallest such $t$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Write the positions in turns

After $t$ years, the planets have completed

$$
\frac t{40},\qquad\frac t{60},\qquad\frac t{90}
$$

turns. Only the fractional parts matter for their positions.

### 2. Find when planets 1 and 2 meet

Planets 1 and 2 are together when the difference in their turns is a whole number:

$$
\frac t{40}-\frac t{60}=\frac t{120}\in\mathbb Z.
$$

So they meet every 120 years.

### 3. Find when planets 2 and 3 meet

Similarly,

$$
\frac t{60}-\frac t{90}=\frac t{180}\in\mathbb Z,
$$

so planets 2 and 3 meet every 180 years.

### 4. Combine the conditions

All three are aligned when $t$ is a multiple of both 120 and 180. The smallest such $t$ is

$$
\operatorname{lcm}(120,180)=\boxed{360\text{ years}}.
$$

Planets 1 and 3 are then also together, since $\frac{360}{40}-\frac{360}{90}=9-4=5$ is a whole number.

### 5. Why the relative-period method matters

Here the answer equals $\operatorname{lcm}(40,60,90)=360$, when every planet is back at its starting point. That is a coincidence of these numbers. Planets can line up **somewhere else** before they all return to the start. For example, with periods of 3 and 5 years, the planets meet every

$$
\frac1{\frac13-\frac15}=7.5\text{ years},
$$

not every 15 years. The reliable method is to compare relative motion, as in Steps 2 to 4.

### 6. If opposite sides count as aligned

If “aligned” also allows planets on opposite sides of the star, two planets are aligned when their turn difference is a multiple of $\frac12$. That requires $t$ to be a multiple of 60 for planets 1 and 2, and of 90 for planets 2 and 3, giving $\operatorname{lcm}(60,90)=180$ years.

</details>
