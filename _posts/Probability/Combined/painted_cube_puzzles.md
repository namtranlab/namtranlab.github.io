# Painted Cube Puzzles

## Question

A large cube has its outer surface painted and is cut into unit cubes. Answer each of the following:

1. A $3\times3\times3$ cube is cut into 27 unit cubes. You pick one at random and inspect 5 of its 6 faces, chosen at random; all 5 are unpainted. What is the probability that the cube has exactly one painted face? (Jane Street, Citadel)
2. A random unit cube from a $3\times3\times3$ cube is rolled. What is the probability that the top face is painted? (Jane Street)
3. The same question for a $5\times5\times5$ cube. (Jane Street, Citadel, SIG)
4. For the $3\times3\times3$ cube, given that the rolled cube shows a painted top, what is the probability that it is a corner cube? (Jane Street, Citadel)
5. A $10\times10\times10$ cube is dipped in paint. How many unit cubes have at least one painted face? (Citadel)
6. A $4\times4\times4$ puzzle cube has stickers on its outer surface. How many small cubes carry at least one sticker? (Citadel)

Assume every unit cube is equally likely to be picked, a roll shows each face with probability $\frac16$, and in part 1 each face is equally likely to be the one left unseen.

**Variant (SIG, Five Rings, Hudson River Trading):** A random unit cube is taken from a painted $10\times10\times10$ cube. What is the expected number of painted faces on it? Answer the same question for a painted $10\times20\times30$ box cut into 6000 unit cubes.

Difficulty: Medium (part 1 medium, part 2 easy, part 3 easy, part 4 medium, part 5 easy, part 6 easy, SIG variant easy).

## Hint

1. **Classify:** In an $n\times n\times n$ cube, how many unit cubes have 0, 1, 2 or 3 painted faces?
2. **Five clean faces:** Which types can show five unpainted faces, and how likely is that for each? Combine with the prior using Bayes’ theorem.
3. **Rolling:** A random cube with a random top face is a uniformly random unit-cube face. Count painted faces out of all faces.
4. **Corner given painted:** Among the painted faces, what fraction belongs to corner cubes?
5. **Counting painted cubes:** Count the unpainted inner cube and subtract.
6. **Variant:** The painted unit faces add up to the painted surface area. Spread them over all the cubes.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Five clean faces, one painted face | $\frac12$ |
| 2. $3\times3\times3$, painted top | $\frac13$ |
| 3. $5\times5\times5$, painted top | $\frac15$ |
| 4. Corner given painted top | $\frac49$ |
| 5. $10\times10\times10$, painted cubes | $488$ |
| 6. $4\times4\times4$, stickered cubes | $56$ |

### 1. Classify the 3×3×3 cubes

| Painted faces | Cubes | Painted faces in total |
|---:|---:|---:|
| 0 | 1 | 0 |
| 1 | 6 | 6 |
| 2 | 12 | 24 |
| 3 | 8 | 24 |
| Total | 27 | 54 |

### 2. Five unpainted faces (Bayes)

Only the center cube and the six face-center cubes can show five unpainted faces. The center cube always does; a face-center cube does only if its painted face is the unseen one, probability $\frac16$:

$$
P(\text{one painted}\mid\text{5 clean})=\frac{\frac6{27}\cdot\frac16}{\frac6{27}\cdot\frac16+\frac1{27}\cdot1}=\boxed{\frac12}.
$$

If you were simply told that the cube has at least five unpainted faces, without a random inspection, the answer would be $\frac67$ instead: the observation procedure matters.

### 3. Rolling: painted top

Picking a random cube and a random top face picks a uniform unit-cube face. A cube of side $n$ has $6n^2$ painted faces out of $6n^3$:

$$
P(\text{painted top})=\frac1n:\qquad\boxed{\frac13}\text{ for }n=3,\qquad\boxed{\frac15}\text{ for }n=5.
$$

### 4. Corner given a painted top

Given a painted top, it is equally likely to be any of the 54 painted faces, 24 of which belong to corners:

$$
P(\text{corner}\mid\text{painted top})=\frac{24}{54}=\boxed{\frac49}.
$$

### 5. Counting painted cubes

A unit cube is unpainted exactly when it lies in the inner cube of side $n-2$:

$$
10^3-8^3=\boxed{488},\qquad4^3-2^3=\boxed{56}.
$$

Equivalently, $8+12(n-2)+6(n-2)^2$ counts corners, edges and face centers directly.

### 6. Interpret the result

The same classification table answers every part. Seeing paint is evidence for cubes with more paint (part 4), while seeing clean faces is evidence against paint, but the face-center cubes are so numerous that they still make up half of the posterior (part 1).

### 7. Variant: expected painted faces

Every painted square of the surface is a painted face of exactly one unit cube, so by linearity the expected number of painted faces is the surface area divided by the number of cubes:

$$
\frac{6\times10^2}{1000}=\boxed{\frac35},\qquad\frac{2(10\cdot20+20\cdot30+10\cdot30)}{6000}=\frac{2200}{6000}=\boxed{\frac{11}{30}}.
$$

</details>
