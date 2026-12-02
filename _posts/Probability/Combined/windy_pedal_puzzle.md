# Windy Pedal Puzzle

## Question

A cyclist rides 1 mile in 3 minutes with the wind behind him, and in 4 minutes against the wind. How long does he take to ride 1 mile with no wind, and at what speed?

Assume the wind adds a fixed amount to his speed when it helps and subtracts the same amount when it opposes him, and his own effort is the same in all cases.

**Variant (Belvedere Trading):** A car drives one lap at 100 mph and a second lap at 200 mph. What is its average speed over both laps?

**Variant (Transmarket Group):** A driver does a one-mile lap at 30 mph. How fast must the second lap be to average 60 mph over both laps? Answer $-1$ if it is impossible.

Asked at: Jane Street, Belvedere Trading, Transmarket Group.
Difficulty: Medium (main question easy, new-firm variants medium).

## Hint

1. Convert both times into speeds.
2. Let $v$ be his still-air speed and $w$ the wind’s effect. Write two equations.
3. Solve for $v$, then convert back into the time for 1 mile.
4. Is the answer the average of 3 and 4 minutes? Why not?
5. **Variants:** Average speed is total distance over total time. How much time does a 60 mph average over two miles allow?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Convert times into speeds

One mile in 3 minutes is $\frac13$ mile per minute, or 20 miles per hour. One mile in 4 minutes is 15 miles per hour.

### 2. Set up the equations

With still-air speed $v$ and wind effect $w$,

$$
v+w=20,\qquad v-w=15.
$$

### 3. Solve for the still-air speed

Adding the equations,

$$
2v=35\quad\Longrightarrow\quad v=17.5\text{ miles per hour}.
$$

### 4. Convert back into a time

$$
t=\frac{1\text{ mile}}{17.5\text{ miles per hour}}=\frac2{35}\text{ hour}=\boxed{\frac{24}7\text{ minutes}\approx3\text{ min }26\text{ s}},
$$

at a speed of 17.5 miles per hour.

### 5. Why the answer is not 3.5 minutes

The wind changes **speed** by a fixed amount, so it is the speeds that average:

$$
v=\frac{20+15}2.
$$

Averaging the times instead gives 3.5 minutes, which corresponds to about 17.14 miles per hour, a different answer. The correct time is the harmonic mean of the two times:

$$
\frac{2\times3\times4}{3+4}=\frac{24}7.
$$

### 6. Variants: averaging speeds over laps

**100 and 200 mph.** Equal distances give the harmonic mean: $\frac{2\cdot100\cdot200}{300}=\boxed{\frac{400}3}\approx133.3$ mph, not 150.

**Averaging 60 mph.** Two miles at 60 mph take 2 minutes, but the first lap at 30 mph already took 2 minutes. No finite speed works: $\boxed{-1}$.

</details>
