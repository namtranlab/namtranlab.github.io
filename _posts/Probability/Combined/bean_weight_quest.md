# Bean Weight Quest

## Question

Answer each of the following:

1. There are 8 beans, one slightly heavier than the others. What is the least number of weighings on a balance scale needed to identify the heavier bean?
2. There are 14 identical-looking spheres, one strictly heavier than the others. Using a balance scale that shows whether the left side is heavier, the right side is heavier, or the sides balance, what is the least number of weighings needed to be certain of finding the heavier sphere? Give a general formula for $n$ spheres.

Assume all the light items weigh the same, the scale has no weights of its own, and the number of weighings must suffice in the worst case.

Asked at: Citadel, Optiver, SIG.
Difficulty: Medium (part 1 easy, part 2 medium).

## Hint

1. **Outcomes per weighing:** How many different results can a single weighing give? How many candidates can $k$ weighings distinguish?
2. **Strategy:** Instead of splitting into two halves, split into three groups and weigh two of them. What does each result tell you?
3. **Eight beans:** Find a first weighing that leaves at most 3 candidates in every case.
4. **General $n$:** Combine the counting bound with the three-group strategy to get a formula with a logarithm.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Items | Weighings |
|---|---:|---:|
| 1 | 8 | 2 |
| 2 | 14 | 3 |
| General | $n$ | $\lceil\log_3n\rceil$ |

### 1. Count what one weighing can tell you

A weighing has 3 possible results: left heavier, right heavier, or balance. So $k$ weighings have at most $3^k$ result patterns, and each pattern can point to at most one candidate. To identify the heavy item among $n$ candidates we need

$$
3^k\ge n.
$$

### 2. Use three groups, not two

Split the candidates into three groups and put two equal-sized groups on the scale. If one side is heavier, the heavy item is there. If they balance, it is in the group left off. Either way, about a third of the candidates remain.

### 3. Solve for 8 beans

Weigh 3 beans against 3 beans:

- **One side heavier:** the heavy bean is among those 3. Weigh 1 against 1. The heavier side is the answer, and a balance means it is the third bean.
- **Balance:** the heavy bean is among the 2 left off. Weigh them against each other.

This always works in 2 weighings. One weighing is not enough, because $3^1=3<8$. Therefore,

$$
\boxed{2\text{ weighings}}.
$$

### 4. Solve for 14 spheres

Two weighings distinguish at most $3^2=9<14$ candidates, so at least 3 are needed. Three suffice: weigh 5 against 5, leaving 4 aside. The heavy sphere is then among at most 5 candidates. Weigh 2 against 2 to leave at most 2, and a final weighing settles it. Therefore,

$$
\boxed{3\text{ weighings}}.
$$

### 5. State the general formula

The counting bound needs $3^k\ge n$, and the three-group strategy achieves it by keeping at most $\lceil n/3\rceil$ candidates each time. So the minimum is

$$
\boxed{\lceil\log_3n\rceil}.
$$

### 6. Why halving is not optimal

Splitting into two halves uses only two of the scale’s three outcomes, since a balance can never happen. That wastes information: 8 beans would need 3 weighings by halving, against 2 with three groups.

</details>
