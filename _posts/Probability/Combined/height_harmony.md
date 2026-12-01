# Height Harmony

## Question

Ten students of different heights line up in a row for a photograph. The two tallest must stand in the two central positions, and the others must be arranged so that heights decrease moving outward from the center on each side. How many arrangements are possible?

Assume the row has positions 1 through 10, the central positions are 5 and 6, and the two tallest may stand in either order.

Asked at: Citadel.
Difficulty: Easy.

## Hint

1. In how many ways can the two tallest students fill the central positions?
2. The other 8 students are split between the left side (positions 1 to 4) and the right side (positions 7 to 10). How many ways can you choose who goes left?
3. Once a side’s students are chosen, in how many ways can they be ordered?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Place the two tallest

The tallest two take positions 5 and 6 in either order: 2 ways. Both are taller than everyone else, so the decreasing condition next to the center always holds.

### 2. Split the other students

Choose which 4 of the remaining 8 students stand on the left; the other 4 stand on the right:

$$
\binom84=70.
$$

### 3. Order each side

On each side, heights must decrease moving outward, so the order is forced: the tallest of that side stands next to the center, and so on. Each side has exactly 1 arrangement.

### 4. Count the arrangements

$$
2\times70\times1\times1=\boxed{140}.
$$

### 5. Interpret the result

Order constraints turn arrangement problems into selection problems: once you decide **who** is on each side, the ordering takes care of itself. If the two tallest had fixed positions, the answer would be 70.

</details>
