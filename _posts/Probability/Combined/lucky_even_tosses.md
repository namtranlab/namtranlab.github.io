# Even Running Total

## Question

A fair six-sided die is rolled repeatedly until the running total of all rolls is even. What is the expected number of rolls?

Assume the rolls are independent.

**Variant (IMC):** How many rolls of a fair six-sided die are needed on average to see the first odd number?

**Variant (IMC):** How many rolls of a fair 12-sided die are needed on average to see the first odd number?

Asked at: Citadel, IMC.
Difficulty: Easy (main question easy, new-firm variants easy).

## Hint

1. Only the parity of the total matters. What is the chance that the first roll makes the total even?
2. If the total is odd, what does the next roll need to be to make it even? How likely is that?
3. Combine the two cases using conditioning or a geometric waiting time.
4. **Variants:** Each roll is odd with probability $\frac12$ on both dice.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Look at the first roll

The first roll is even with probability $\frac12$, and then the game ends after 1 roll.

### 2. Handle an odd start

If the first roll is odd, the total is odd. Each later roll makes it even exactly when that roll is odd, with probability $\frac12$, and an even roll keeps it odd. So the number of further rolls is geometric with mean 2.

### 3. Combine the cases

$$
\mathbb E[\text{rolls}]=\frac12\times1+\frac12\times(1+2)=\boxed{2}.
$$

### 4. Interpret the result

Every roll, the first included, ends the game with probability $\frac12$: the first because the total starts at 0, which is even, and later ones because an odd roll flips an odd total to even. So the number of rolls is geometric with success probability $\frac12$, whose mean is 2.

### 5. Variants: waiting for an odd roll

Each roll is odd with probability $\frac12$, so the wait is geometric with mean $\boxed{2}$ on either die.

</details>
