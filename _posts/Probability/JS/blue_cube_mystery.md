# Blue Cube Mystery

## Question

A $3\times3\times3$ cube, painted blue on the exterior, is divided into 27 smaller $1\times1\times1$ cubes. You pick one cube at random from the 27 and observe 5 faces that lack color. Determine the probability that this cube has a single face that is painted.

**Observation assumption:** You inspect five distinct faces of the selected cube, chosen uniformly at random. Equivalently, each of its six faces is equally likely to be the one left unseen. This is not five repeated observations with possible repeats.

## Hint

1. Classify the small cubes by how many painted faces they have: interior, face centers, edge middles, and corners.
2. Which types can produce five unpainted observed faces?
3. For each possible type, calculate the chance of observing five unpainted faces. Remember that a painted face must be left unseen.
4. Use Bayes’ theorem to combine the prior chance of selecting each type with its likelihood of producing the observation:

$$
P(A\mid B)=\frac{P(B\mid A)P(A)}{P(B)}.
$$

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Count the types of small cubes

| Painted faces | Number of cubes | Location |
|---|---:|---|
| 0 | 1 | Center of the large cube |
| 1 | 6 | Center of each exterior face |
| 2 | 12 | Middle of each edge |
| 3 | 8 | Corners |

The counts sum to $1+6+12+8=27$.

Seeing five distinct unpainted faces rules out cubes with two or three painted faces. Only the unpainted center cube and the six cubes with one painted face can produce this observation.

### 2. Calculate the likelihood of the observation

Let $A$ mean the cube has exactly one painted face, $C$ mean it has no painted faces, and $B$ mean the five observed faces are all unpainted.

For the unpainted center cube, any five faces are unpainted:

$$
P(B\mid C)=1.
$$

For a cube with one painted face, all five observed faces are unpainted only if the painted face is the one left unseen:

$$
P(B\mid A)=\frac16.
$$

**Why is this probability $1/6$?** A cube has six faces. Inspecting five different faces leaves exactly one unseen. Each face is equally likely to be unseen, and only one is painted. Thus exactly one of the six equally likely choices hides the painted face.

Another way to see this is to consider the opposite event. When you randomly select five different faces out of six, the probability that the single painted face is included is $5/6$. Therefore, the probability that it is **not included** is

$$
1-\frac56=\frac16.
$$

Since only one face is painted, excluding it means that **all five selected faces are unpainted**.

For example, label the painted face 1 and the unpainted faces 2 through 6:

| Unseen face | Are all five observed faces unpainted? |
|---|---|
| 1 (painted) | Yes |
| 2, 3, 4, 5, or 6 | No: face 1 is observed |

### 3. Apply Bayes’ theorem

The prior probabilities are

$$
P(A)=\frac6{27},\qquad P(C)=\frac1{27}.
$$

**Reminder: The law of total probability.** Find the probability of an event by splitting it into separate, non-overlapping cases and adding their contributions. If $A_1,\ldots,A_n$ are mutually exclusive cases that cover all possibilities, then

$$
P(B)=\sum_{i=1}^{n}P(B\mid A_i)P(A_i).
$$

Each contribution is the probability of selecting that case, $P(A_i)$, multiplied by the probability of observing $B$ given that case, $P(B\mid A_i)$.

For this problem, the cases are cubes with 0, 1, 2, or 3 painted faces. Cubes with 2 or 3 painted faces cannot show five unpainted faces, so their contributions are zero. Only $A$ (one painted face) and $C$ (no painted faces) can produce $B$. Therefore, the total probability of the observation is

$$
P(B)=P(B\mid A)P(A)+P(B\mid C)P(C).
$$

Therefore,

$$
P(A\mid B)=\frac{P(B\mid A)P(A)}{P(B\mid A)P(A)+P(B\mid C)P(C)}.
$$

Substituting,

$$
P(A\mid B)
=\frac{\frac16\cdot\frac6{27}}
{\frac16\cdot\frac6{27}+1\cdot\frac1{27}}
=\frac{1/27}{2/27}
=\boxed{\frac12}.
$$

Although there are six cubes with one painted face, each is only one-sixth as likely as the center cube to produce this observation. These effects exactly balance.

### 4. Why the observation procedure matters

If we were merely told that the selected cube **has at least five unpainted faces**, without randomly inspecting faces, redefine $B$ to mean this condition. A cube with one painted face ($A$) always satisfies it, as does a cube with no painted faces ($C$). Therefore,

$$
P(B\mid A)=1,\qquad P(B\mid C)=1.
$$

Applying Bayes’ theorem,

$$
P(A\mid B)
=\frac{1\cdot\frac6{27}}
{1\cdot\frac6{27}+1\cdot\frac1{27}}
=\boxed{\frac67}.
$$

Equivalently, there are seven eligible cubes: six with one painted face and one with none.

The answer $1/2$ uses the stated assumption that five distinct faces are chosen randomly and all five are found to be unpainted.

</details>
