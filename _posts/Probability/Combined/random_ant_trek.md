# Random Ant Trek

## Question

An ant walks along the edges of a cube, choosing one of the three edges at its current corner uniformly at random at every step. Answer each of the following:

1. Starting at a corner, what is the expected number of steps to reach the opposite corner? (Worldquant)
2. What is the expected number of steps to return to the starting corner? (Worldquant)

Assume steps are independent.

Difficulty: Medium (part 1 medium, part 2 medium).

## Hint

1. **Distance states:** Group corners by their distance (0 to 3 edges) from the start. From each distance, where can one step take you?
2. **To the opposite corner:** Write equations for the expected steps from distances 0, 1 and 2.
3. **Return time:** For a random walk on a regular graph, the long-run time spent at each corner is equal. The expected return time is the reciprocal of that fraction.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. To the opposite corner | $10$ |
| 2. Back to the start | $8$ |

### 1. Distance equations

Let $E_k$ be the expected steps to the opposite corner from distance $k$. From 0 every step goes to distance 1; from 1, one edge goes back and two go forward; from 2, two edges go back and one finishes:

$$
E_0=1+E_1,\qquad E_1=1+\tfrac13E_0+\tfrac23E_2,\qquad E_2=1+\tfrac23E_1.
$$

### 2. Solve part 1

Substituting gives $E_1=9$, $E_2=7$ and $E_0=\boxed{10}$.

### 3. Solve part 2

The cube’s graph is regular, so in the long run the ant spends a fraction $\frac18$ of its steps at each corner. The expected return time to a corner is the reciprocal: $\boxed{8}$.

### 4. Interpret the result

Reaching the far corner takes longer than returning home, because the walk keeps drifting back toward the middle distances, while returning benefits from the start being one of only eight equally visited corners.

</details>
