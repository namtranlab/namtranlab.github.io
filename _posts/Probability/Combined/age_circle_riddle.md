# Age Circle Riddle

## Question

Seven individuals, each with a unique age, are seated at random around a circular table with seven seats. Find the probability that they position themselves in order of increasing age, disregarding the direction.

Asked at: Jane Street, Optiver, Worldquant, Belvedere Trading, Goldman Sachs, IMC.
Difficulty: Easy.

## Hint

1. Label the people $1,2,\ldots,7$, from youngest to oldest.
2. Use the youngest person as your starting point and read clockwise. How many ways can the other six people be arranged?
3. Count the orders that satisfy the question. Increasing age can run either clockwise or counterclockwise, starting from the youngest person.
4. Divide the number of favorable arrangements by the total number of equally likely circular arrangements.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Label the people by age

Label the seven people $1,2,\ldots,7$, from youngest to oldest. Since every age is unique, their age order is unambiguous.

“Disregarding the direction” means that increasing age order can run clockwise or counterclockwise, starting from the youngest person and ending at the oldest.

### 2. Count the circular arrangements

The key idea is that **rotating everyone around the table does not change their order relative to one another**.

For example, with three people, these clockwise lists describe the same circular arrangement:

$$
A,B,C \qquad B,C,A \qquad C,A,B.
$$

We simply started reading at a different person. In every list, $B$ comes immediately after $A$, $C$ after $B$, and $A$ after $C$ around the circle.

We can count the circular arrangements of seven people in two equivalent ways.

**Method 1: Fix the youngest person as the starting point.**

Use person $1$ as our reference point. Moving clockwise from that person:

- The next position can contain any of the 6 remaining people.
- The following position can contain any of the 5 remaining people.
- The remaining positions have 4, 3, 2, and 1 choices, respectively.

Multiplying gives

$$
6\times5\times4\times3\times2\times1=6!=720.
$$

Every circular order is counted exactly once because we always start at person $1$ and read clockwise.

**Method 2: Count numbered seats, then remove repeated rotations.**

If the seven seats are numbered, there are

$$
7!=5040
$$

ways to seat the seven people. Each circular order appears 7 times in this count, once for each possible seat occupied by person $1$. Therefore, the number of circular arrangements is

$$
\frac{7!}{7}=6!=720.
$$

These circular arrangements are equally likely because each corresponds to the same number of numbered-seat arrangements.

### 3. Count the favorable arrangements

Reading clockwise from the youngest person, exactly two circular orders satisfy the condition:

- Increasing age clockwise: $1,2,3,4,5,6,7$.
- Increasing age counterclockwise: $1,7,6,5,4,3,2$.

We counted clockwise and counterclockwise orders separately in the total, so both are included as favorable outcomes.

### 4. Calculate the probability

$$
P=\frac{\text{favorable circular arrangements}}{\text{all circular arrangements}}
=\frac{2}{6!}
=\frac{2}{720}
=\boxed{\frac1{360}\approx0.278\%}.
$$

Alternatively, with numbered seats, the youngest person can occupy any of 7 seats, and there are 2 acceptable directions for each choice. This gives the same probability:

$$
P=\frac{7\times2}{7!}=\frac1{360}.
$$

</details>
