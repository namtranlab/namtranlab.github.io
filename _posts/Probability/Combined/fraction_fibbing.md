# Fraction Fibbing

## Question

Find the next term in each sequence:

1. $\frac11,\ \frac12,\ \frac13,\ \frac15,\ \frac18,\ \ldots$
2. $\frac35,\ \frac1{10},\ \frac{23}{30},\ \frac1{60},\ \frac{49}{60},\ -\frac1{60},\ \ldots$
3. $1,\ 4,\ 9,\ 16,\ 25,\ \ldots$

Assume each sequence follows the simplest rule that fits all the given terms.

Asked at: Optiver.
Difficulty: Medium (part 1 easy, part 2 medium, part 3 easy).

## Hint

1. **Fractions with numerator 1:** Look only at the denominators. How is each one related to the two before it?
2. **Mixed fractions:** Take differences of consecutive terms. Do the differences form a pattern with alternating signs?
3. **Integers:** Each term is a familiar kind of number.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Next term |
|---|---:|
| 1 | $\frac1{13}$ |
| 2 | $\frac{353}{420}$ |
| 3 | $36$ |

### 1. Solve part 1

The denominators $1,2,3,5,8$ are Fibonacci numbers: each is the sum of the two before. The next is $5+8=13$:

$$
\boxed{\frac1{13}}.
$$

### 2. Find the differences in part 2

$$
\begin{aligned}
\frac1{10}-\frac35&=-\frac12, &\frac{23}{30}-\frac1{10}&=\frac23, &\frac1{60}-\frac{23}{30}&=-\frac34,\\[4pt]
\frac{49}{60}-\frac1{60}&=\frac45, &-\frac1{60}-\frac{49}{60}&=-\frac56.
\end{aligned}
$$

The differences are $\pm\frac{k}{k+1}$ with alternating signs.

### 3. Solve part 2

The next difference is $+\frac67$:

$$
-\frac1{60}+\frac67=\frac{-7+360}{420}=\boxed{\frac{353}{420}}.
$$

### 4. Solve part 3

The terms are the squares $1^2,2^2,\ldots,5^2$, so the next is

$$
6^2=\boxed{36}.
$$

### 5. Interpret the result

Sequence questions reward checking a few standard transformations: the denominators or numerators alone, the differences, and familiar families such as squares and Fibonacci numbers. Part 2 looks irregular until you take differences, which reveal a clean pattern.

</details>
