# Painted Cubes Quest

## Question

Answer each of the following:

1. A cube of edge 10 is made of $1\times1\times1$ unit cubes and dipped in paint, covering all of its outer surface. How many unit cubes have paint on at least one face?
2. A $4\times4\times4$ puzzle cube is made of $1\times1\times1$ cubes, with stickers on its outer surface. How many of the small cubes carry at least one sticker?

Assume only the outer surface of the large cube is painted or stickered.

A related Jane Street note, Cubed Color Chance, counts the painted faces of a cut-up cube.

## Hint

1. It is easier to count the cubes with **no** paint. Where are they?
2. The unpainted cubes form a smaller cube inside. What is its edge length?
3. Subtract from the total. Can you write the answer for an $n\times n\times n$ cube?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Edge 10 | $488$ |
| 2. Edge 4 | $56$ |

### 1. Count the unpainted cubes

A unit cube is unpainted exactly when it does not touch the surface. Removing one layer from every side leaves an inner cube of edge $n-2$, containing $(n-2)^3$ unit cubes.

### 2. Calculate part 1

$$
10^3-8^3=1000-512=\boxed{488}.
$$

### 3. Calculate part 2

$$
4^3-2^3=64-8=\boxed{56}.
$$

### 4. Check by counting surface cubes directly

The surface cubes are the 8 corners, the edge cubes ($12(n-2)$) and the face-center cubes ($6(n-2)^2$):

$$
8+12(n-2)+6(n-2)^2=6n^2-12n+8.
$$

For $n=10$ this gives $600-120+8=488$, and for $n=4$ it gives $96-48+8=56$.

### 5. Interpret the result

Counting the complement avoids double counting the edges and corners, where several painted faces meet. For a real $4\times4\times4$ puzzle cube, the 8 hidden inner cubes are usually replaced by a mechanism, but the count of stickered pieces is the same.

</details>
