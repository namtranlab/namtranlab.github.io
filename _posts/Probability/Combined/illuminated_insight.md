# Illuminated Insight

## Question

100 lamps start off. Person 1 toggles every lamp, person 2 toggles every second lamp, person 3 every third lamp, and so on, up to person 100, who toggles only lamp 100. How many lamps are on at the end?

Assume person $k$ toggles lamps $k,2k,3k,\ldots$

Asked at: Two Sigma.

Difficulty: Easy.

## Hint

1. Lamp $n$ is toggled once for each divisor of $n$. When does it end up on?
2. Divisors usually come in pairs $(d,\frac nd)$. When can a number have an odd number of divisors?
3. Count those numbers up to 100.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Count toggles

Lamp $n$ is toggled by person $d$ exactly when $d$ divides $n$, so it ends up on when $n$ has an odd number of divisors.

### 2. Which numbers have an odd number of divisors

Divisors pair up as $d$ and $\frac nd$, except when $d=\frac nd$, that is, when $n$ is a perfect square. So exactly the perfect squares have an odd number of divisors.

### 3. Count the squares

The squares up to 100 are $1,4,\ldots,100$:

$$
\boxed{10}\text{ lamps are on}.
$$

</details>
