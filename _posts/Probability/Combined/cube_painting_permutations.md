# Coloring a Cube

## Question

Answer each of the following:

1. Each face of a cube gets a different one of 6 colors. How many distinct colorings are there, counting rotations of the cube as the same? The same count applies to numbering the faces of a die 1 to 6. (Goldman Sachs, Two Sigma)
2. A bracelet has 6 equally spaced positions for 3 red and 3 blue beads. How many distinct bracelets are there, counting rotations (but not reflections) as the same? (Old Mission)
3. The 6 faces of a cube get 6 different colors at random. What is the probability that the red, green and blue faces meet at one corner? (Two Sigma)
4. Each corner of a cube gets one of two colors so that corners joined by an edge always differ. How many such colorings are there? (IMC)

Assume in part 4 that the corners are labeled, so rotations count as different.

Difficulty: Medium (part 1 medium, part 2 medium, part 3 medium, part 4 easy).

## Hint

1. **Rotations of a cube:** A cube has 24 rotations. When all colors differ, no rotation except the identity fixes a coloring.
2. **Bracelets:** Use Burnside’s lemma: average the number of colorings fixed by each of the 6 rotations.
3. **Meeting at a corner:** Three faces meet at a corner exactly when no two of them are opposite.
4. **Corners:** The cube’s corners split into two sets of 4 with no edges inside a set.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Six-color cube | $30$ |
| 2. Bracelets | $4$ |
| 3. Red, green, blue at a corner | $\frac25$ |
| 4. Corner colorings | $2$ |

### 1. Six different colors

There are $6!=720$ colorings of the labeled faces. Each is fixed only by the identity, so each distinct coloring appears $24$ times: $\frac{720}{24}=\boxed{30}$.

### 2. Bracelets by Burnside’s lemma

The identity fixes $\binom63=20$ arrangements. Rotations by 2 or 4 positions split the beads into two cycles of 3, fixing 2 arrangements each. Rotations by 1, 3 or 5 positions fix none with 3 of each color. So the count is $\frac{20+2+2}6=\boxed{4}$.

### 3. Three colors at a corner

The cube’s faces form 3 opposite pairs. Given red’s face, green avoids its opposite with probability $\frac45$; then blue must avoid both opposites, with probability $\frac24$:

$$
P=\frac45\cdot\frac12=\boxed{\frac25}.
$$

### 4. Corners with neighbors differing

The cube’s corners split into two sets of 4 (like a checkerboard), and every edge joins the two sets. Each set must be one color and the sets must differ: $\boxed{2}$ colorings.

</details>
