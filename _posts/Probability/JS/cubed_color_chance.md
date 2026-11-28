# Cubed Color Chance

## Question

A large cube has its outer faces painted, and is then cut into unit cubes. One unit cube is chosen at random and rolled, so each of its six faces is equally likely to land on top. Answer each of the following:

1. The large cube is $3\times3\times3$, cut into 27 unit cubes. What is the probability that the top face is painted?
2. The large cube is $5\times5\times5$, cut into 125 unit cubes. What is the probability that the top face is painted?
3. The large cube is $3\times3\times3$, and the top face of the rolled cube is painted. What is the probability that the chosen cube is a corner cube?

Assume the unit cube is chosen uniformly at random and the roll is fair.

A related existing note, Blue Cube Mystery, conditions on five unpainted faces instead of one painted face.

## Hint

1. **3×3×3 cube:** Choosing a random cube and then a random face is the same as choosing one face uniformly from all unit-cube faces. How many unit-cube faces are there, and how many are painted?
2. **5×5×5 cube:** Count painted faces using the surface of the large cube. Can you find a formula for an $n\times n\times n$ cube?
3. **Corner cube given painted top:** Use the same face-counting view. Among all painted unit-cube faces, what fraction belong to corner cubes? Alternatively, apply Bayes’ theorem to the four types of cubes.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. $3\times3\times3$, painted top | $\frac13$ |
| 2. $5\times5\times5$, painted top | $\frac15$ |
| 3. $3\times3\times3$, corner given painted top | $\frac49$ |

### 1. Turn the experiment into choosing one face

Every unit cube is equally likely, and each of its 6 faces is equally likely to land on top. Therefore, every one of the unit-cube faces is equally likely to be the top face. The probability that the top is painted is

$$
\frac{\text{painted unit-cube faces}}{\text{all unit-cube faces}}.
$$

### 2. Count the faces for the 3×3×3 cube

There are $27\times6=162$ unit-cube faces. The painted ones are exactly the small squares on the surface of the large cube: 6 large faces with 9 squares each, so $6\times9=54$. Therefore,

$$
P(\text{painted top})=\frac{54}{162}=\boxed{\frac13}.
$$

### 3. Count the faces for the 5×5×5 cube

There are $125\times6=750$ unit-cube faces and $6\times25=150$ painted ones:

$$
P(\text{painted top})=\frac{150}{750}=\boxed{\frac15}.
$$

In general, an $n\times n\times n$ cube has $6n^2$ painted faces out of $6n^3$, giving $\frac1n$.

### 4. Classify the 3×3×3 unit cubes

| Type | Number of cubes | Painted faces each | Painted faces in total |
|---|---:|---:|---:|
| Corner | 8 | 3 | 24 |
| Edge | 12 | 2 | 24 |
| Face center | 6 | 1 | 6 |
| Interior | 1 | 0 | 0 |
| Total | 27 | | 54 |

The total of 54 painted faces matches Step 2.

### 5. Find the probability of a corner cube given a painted top

Given that the top face is painted, it is equally likely to be any of the 54 painted unit-cube faces. Of these, 24 belong to corner cubes, so

$$
P(\text{corner}\mid\text{painted top})=\frac{24}{54}=\boxed{\frac49}.
$$

Equivalently, by Bayes’ theorem,

$$
P(\text{corner}\mid\text{painted top})=\frac{\frac8{27}\cdot\frac36}{\frac13}=\frac{4/27}{1/3}=\frac49.
$$

### 6. Interpret the result

Corner cubes make up only $\frac8{27}\approx30\%$ of the cubes, but they carry $\frac49\approx44\%$ of the paint. Seeing a painted face is evidence in favor of cubes with more painted faces, which is why the probability of a corner rises after the observation.

</details>
