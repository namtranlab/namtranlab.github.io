# Infinite Nested Radicals

## Question

Find the value of the infinitely nested radical

$$
\sqrt{2+\sqrt{2+\sqrt{2+\cdots}}}.
$$

Assume the expression means the limit of the sequence $a_1=\sqrt2$, $a_{n+1}=\sqrt{2+a_n}$.

**Variant (Squarepoint Capital):** The infinite power tower $x^{x^{x^{\cdots}}}$ equals 2. What is $x$?

Asked at: Citadel, Squarepoint Capital.
Difficulty: Medium (main question easy, new-firm variants medium).

## Hint

1. If the limit $x$ exists, the expression under the outer root is again $x$. Write an equation for $x$.
2. Solve it, and decide which root is the right one.
3. Why does the limit exist? Show the sequence is increasing and bounded above.
4. **Variants:** As with the nested root, the tower contains itself: write an equation for its value.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Set up the self-similar equation

If the limit is $x$, then the part under the first square root is the same expression again, so

$$
x=\sqrt{2+x}.
$$

### 2. Solve the equation

Squaring gives $x^2-x-2=0$, so $(x-2)(x+1)=0$. The value must be positive, so

$$
x=\boxed{2}.
$$

### 3. Why the limit exists

The sequence starts at $a_1=\sqrt2<2$. If $a_n<2$, then $a_{n+1}=\sqrt{2+a_n}<\sqrt4=2$, so every term is below 2. If $a_n<2$, then $a_n^2<a_n+2$, so $a_n<\sqrt{2+a_n}=a_{n+1}$, and the sequence increases. An increasing sequence that is bounded above converges, so Step 1 is justified.

### 4. Interpret the result

The equation in Step 1 is only valid once we know a limit exists; that is why Step 3 matters. A nice check: $a_n=2\cos\frac\pi{2^{n+1}}$, which follows from $2+2\cos\theta=4\cos^2\frac\theta2$, and this tends to $2\cos0=2$.

### 5. Variant: an infinite power tower

If the tower equals 2, then $x^2=2$, because the exponent is the tower itself. So $x=\boxed{\sqrt2}$, and one can check that the towers $\sqrt2,\sqrt2^{\sqrt2},\ldots$ increase to 2.

</details>
