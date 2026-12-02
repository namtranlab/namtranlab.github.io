# Bean Weight Quest

## Question

Answer each of the following:

1. There are 8 beans, one slightly heavier than the others. What is the least number of weighings on a balance scale needed to identify the heavier bean?
2. There are 14 identical-looking spheres, one strictly heavier than the others. Using a balance scale that shows whether the left side is heavier, the right side is heavier, or the sides balance, what is the least number of weighings needed to be certain of finding the heavier sphere? Give a general formula for $n$ spheres.

Assume all the light items weigh the same, the scale has no weights of its own, and the number of weighings must suffice in the worst case.

**Variant (Belvedere Trading):** Of 18 beans, one is heavier. What is the least number of weighings that guarantees finding it?

**Variant (Worldquant):** Of 12 identical-looking spheres, one is heavier **or** lighter, you do not know which. Using a balance three times, find the odd sphere and whether it is heavier or lighter.

Asked at: Citadel, Optiver, SIG, Belvedere Trading, Worldquant, IMC.
Difficulty: Hard (part 1 easy, part 2 medium, new-firm variants hard).

## Hint

1. **Outcomes per weighing:** How many different results can a single weighing give? How many candidates can $k$ weighings distinguish?
2. **Strategy:** Instead of splitting into two halves, split into three groups and weigh two of them. What does each result tell you?
3. **Eight beans:** Find a first weighing that leaves at most 3 candidates in every case.
4. **General $n$:** Combine the counting bound with the three-group strategy to get a formula with a logarithm.
5. **Variants:** For 18 beans, compare with $3^k$. For the 12 spheres there are 24 possibilities and $3^3=27$ outcomes, so each weighing must keep the remaining cases balanced.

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

### 7. Variants: more weighing puzzles

**18 beans.** $3^2=9<18\le27$, so $\boxed{3}$ weighings.

**12 spheres, heavier or lighter.** Number them 1 to 12. Weigh 1 to 4 against 5 to 8.

- **Balance:** the odd sphere is among 9 to 12. Weigh 9, 10, 11 against 1, 2, 3 (known good). If it balances, 12 is odd: weigh it against 1 to see heavier or lighter. If 9 to 11 go down (or up), the odd one is among them and is heavy (or light): weigh 9 against 10; the heavier (or lighter) one is odd, and a balance means 11.
- **Left side heavier:** either one of 1 to 4 is heavy or one of 5 to 8 is light. Weigh 1, 2, 5 against 3, 6, 9. If the left is heavier, the culprit is 1 or 2 heavy, or 6 light: weigh 1 against 2. If the right is heavier, it is 3 heavy or 5 light: weigh 3 against 9. If it balances, it is 4 heavy, or 7 or 8 light: weigh 7 against 8.
- **Right side heavier:** symmetric to the previous case.

Every one of the 24 possibilities is identified in three weighings, which is $\boxed{\text{possible}}$, as the count $24\le27$ allows.

</details>
