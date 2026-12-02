# Twenty-Five Horses

## Question

There are 25 horses, each with a different constant speed. A race can include at most 5 horses, and it shows only their finishing order, not their times. What is the fewest number of races needed to determine the 3 fastest horses, in order?

Assume speeds never change, so a faster horse always beats a slower one.

Asked at: Jane Street, Goldman Sachs, Transmarket Group.
Difficulty: Medium.

## Hint

1. Every horse must race at least once. How many races does that take?
2. After those races, how can you find the fastest horse with one more race?
3. Use the results to eliminate horses that cannot be in the top 3. A horse is eliminated if at least three horses are known to be faster than it.
4. How many candidates remain for second and third place? Can one more race settle them?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Race in groups

Split the horses into 5 groups of 5 and race each group: 5 races. Label the groups A to E, and label horses within each group by finishing position, so A1 beat A2, and so on.

### 2. Race the group winners

Race A1, B1, C1, D1, E1: race 6. Relabel the groups so that the winners finish in the order A1, B1, C1, D1, E1. Then A1 is the fastest of all 25 horses, because it beat every other group winner, and each of them beat the rest of their group.

### 3. Eliminate horses that cannot be in the top 3

A horse cannot be in the top 3 if at least three horses are known to be faster:

- Groups D and E: D1 is beaten by C1, B1, and A1, so every horse in D and E is out.
- Group C: C1 can still be third, but C2 is beaten by C1, B1, A1, so C2 onward are out.
- Group B: B1 and B2 can still be second or third, but B3 is out.
- Group A: A2 and A3 can still be second or third, but A4 is out.

The candidates for second and third place are

$$
A2,\ A3,\ B1,\ B2,\ C1.
$$

### 4. Race the candidates

These are exactly 5 horses, so one race settles them: race 7. The top two in this race are the second and third fastest overall. The total is

$$
\boxed{7\text{ races}}.
$$

### 5. Why fewer races are not enough

Five races are needed just to race every horse once, since an unraced horse could be the fastest. After any 5 races that cover all horses, the fastest could be any of the 5 heat winners, so a 6th race is needed to compare them. After 6 races, the candidates for second and third place still include horses that have never met each other, such as A2 and B1 in the plan above. A careful case analysis shows that this remains true for every 6-race plan, so 7 is the minimum.

</details>
