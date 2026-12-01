# Intersecting Lines Probability

## Question

$X_1,X_2,X_3,X_4$ are independent and uniform on $(0,1)$. One segment joins $X_1$ and $X_2$, and another joins $X_3$ and $X_4$, both on the same line. What is the probability that the two segments intersect?

Assume “intersect” means the segments share at least one point, which happens with probability 1 exactly when they overlap.

Asked at: Citadel.
Difficulty: Medium.

## Hint

1. Only the relative order of the four points matters. Sort them and label the sorted positions 1 to 4.
2. The two segments correspond to a way of splitting the four sorted positions into two pairs. How many such splits are there, and are they equally likely?
3. For which splits do the segments fail to overlap?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Reduce to the order of the points

The four values are distinct with probability 1, and by symmetry all $4!=24$ orderings are equally likely. Whether the segments overlap depends only on which sorted positions belong to which segment.

### 2. List the pairings

Splitting sorted positions $\{1,2,3,4\}$ into two pairs can be done in 3 ways, and each is equally likely, since each corresponds to 8 of the 24 orderings:

| Pairing | Picture | Overlap? |
|---|---|---|
| $\{1,2\},\{3,4\}$ | one segment, then the other | No |
| $\{1,3\},\{2,4\}$ | segments cross over | Yes |
| $\{1,4\},\{2,3\}$ | one segment inside the other | Yes |

### 3. Calculate the probability

$$
P(\text{segments intersect})=\boxed{\frac23\approx66.67\%}.
$$

A simulation with 400,000 trials gives about 0.667.

### 4. Interpret the result

The segments fail to meet only when both endpoints of one segment are smaller than both endpoints of the other. That happens in just one of the three equally likely pairings, so overlapping is the typical case.

</details>
