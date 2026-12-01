# Cinema Seat Shuffle

## Question

You take 10 students, 5 boys and 5 girls, to the cinema, where they sit in one row of 10 seats. No two children of the same gender may sit next to each other. In how many different ways can the students be seated?

Assume the students are distinct people, and seatings differ if any student is in a different seat.

Asked at: Citadel.
Difficulty: Easy.

## Hint

1. With 5 boys and 5 girls in 10 seats and no two of the same gender adjacent, what must the pattern of genders look like?
2. How many gender patterns are possible?
3. For a fixed pattern, in how many ways can the boys fill their seats? The girls?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Find the gender patterns

Adjacent seats must alternate genders, so the row is either

$$
BGBGBGBGBG\quad\text{or}\quad GBGBGBGBGB.
$$

Both use exactly 5 boys and 5 girls, so both are valid. There are **2** patterns.

### 2. Place the boys and girls

For a fixed pattern, the 5 boys fill the 5 boys’ seats in $5!$ ways and the 5 girls fill the girls’ seats in $5!$ ways. These choices are independent, so they multiply.

### 3. Count the seatings

$$
2\times5!\times5!=2\times120\times120=\boxed{28800}.
$$

### 4. Interpret the result

Out of $10!=3628800$ unrestricted seatings, only $\frac{28800}{3628800}=\frac1{126}$ alternate. With unequal numbers, for example 6 boys and 4 girls, alternation would be impossible: equal numbers allow either gender to start, which is where the factor 2 comes from.

</details>
