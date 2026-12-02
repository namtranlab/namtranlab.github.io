# Ferry Passengers

## Question

Answer each of the following:

1. A ferry starts with an unknown number of passengers. At the first stop, $\frac34$ of them get off and 7 new passengers board. The same thing happens at 2 more stops, after which the ferry reaches its final destination. What is the minimum number of passengers that could be on board at the end?
2. A bus starts with a whole number of passengers. At each stop, three quarters of them get off, and then exactly 7 new passengers board. This repeats for an indefinite number of stops, and the number of passengers must be a whole number after every stop. What is the smallest possible starting number?

Assume the number getting off at each stop is a whole number, so the count before each stop must be divisible by 4, and the starting count is a non-negative integer.

Asked at: Jane Street, SIG, IMC.
Difficulty: Hard (part 1 medium, part 2 hard).

## Hint

1. **Three stops:** Write the update rule $x\mapsto\frac x4+7$. Which counts must be divisible by 4?
2. **Three stops:** Work backward from the end. What is the smallest possible count before the last stop, given that it is at least 7 and divisible by 4?
3. **Indefinite stops:** Find the fixed point $c$ of the update rule, and show that the distance from $c$ is divided by 4 at every stop.
4. **Indefinite stops:** Multiply by 3 to work with integers. What must be true of $3x_0-28$ for the count to stay a whole number forever?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---|
| 1. Three stops | Minimum final count $10$, starting from $52$ |
| 2. Indefinitely many stops | No whole number works |

Let $x_k$ be the number of passengers after $k$ stops. Each stop applies

$$
x_{k+1}=\frac{x_k}4+7,
$$

and $x_k$ must be divisible by 4 before each stop.

### 1. Bound the counts before the last stop

Every count after a stop is at least 7, because 7 people board. The counts before stops 2 and 3, namely $x_1$ and $x_2$, must also be divisible by 4. So each is at least 8.

### 2. Work backward through the three stops

- $x_2$ must be divisible by 4. Since $x_2=\frac{x_1}4+7$, this requires $\frac{x_1}4\equiv1\pmod4$, so $x_1=4,20,36,\ldots$ Combined with $x_1\ge8$, the smallest choice is $x_1=20$.
- Then $x_2=5+7=12$, which is divisible by 4.
- Finally, $x_3=3+7=10$.

Working back one more step, $x_1=20$ requires $x_0=4(20-7)=52$, which is divisible by 4. The trip is

$$
52\ \longrightarrow\ 20\ \longrightarrow\ 12\ \longrightarrow\ 10.
$$

Any smaller final count would need $x_2=8$, which forces $x_1=4$, below the minimum of 8. Therefore, the minimum final count is

$$
\boxed{10}.
$$

### 3. Find the fixed point for indefinite stops

A count $c$ that never changes satisfies $c=\frac c4+7$, so

$$
c=\frac{28}3.
$$

Subtracting this from the update rule gives

$$
x_{k+1}-\frac{28}3=\frac14\left(x_k-\frac{28}3\right).
$$

Multiplying by 3 to clear the fraction,

$$
3x_{k+1}-28=\frac{3x_k-28}4,\qquad\text{so}\qquad 3x_k-28=\frac{3x_0-28}{4^k}.
$$

### 4. Show that no starting number works

If every $x_k$ is a whole number, then $3x_k-28$ is an integer for every $k$. That means $3x_0-28$ is divisible by $4^k$ for every $k$. The only integer divisible by every power of 4 is 0, so

$$
3x_0=28,
$$

which has no whole-number solution. Therefore,

$$
\boxed{\text{no starting number keeps the count whole for indefinitely many stops}}.
$$

The question as stated has no answer.

### 5. What the indefinite version can mean

The same argument shows how many stops a starting number can survive: surviving $k$ stops requires $4^k\mid3x_0-28$. For example, 3 stops require $3x_0\equiv28\pmod{64}$, whose smallest solution is $x_0=52$, matching Part 1. Each extra stop multiplies the required divisibility by 4, so every starting number eventually fails, and no single number works forever. If the question intends a fixed, finite number of stops, use this condition with that number.

</details>
