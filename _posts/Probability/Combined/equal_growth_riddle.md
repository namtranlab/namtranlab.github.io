# Equal Growth Riddle

## Question

A circle’s radius grows from 0 at a steady positive rate. At what radius are the rates of change of the circle’s circumference and area equal?

Assume rates are measured with respect to time, in a fixed unit of length, and the radius grows at a constant rate $r'>0$.

**Variant (SIG):** A ripple’s radius grows at 2 feet per second. How fast is its area growing after 10 seconds? The answer is $k\pi$ square feet per second; find $k$.

Asked at: Citadel, SIG.
Difficulty: Easy (main question easy, SIG variant easy).

## Hint

1. Write the circumference and the area as functions of the radius $r$.
2. Differentiate both with respect to time using the chain rule.
3. Set the two rates equal and solve for $r$.
4. **Variant:** Find the radius after 10 seconds, then use $\frac{dA}{dt}=2\pi r\,r'$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Write the formulas

$$
C=2\pi r,\qquad A=\pi r^2.
$$

### 2. Differentiate with respect to time

By the chain rule,

$$
\frac{dC}{dt}=2\pi r',\qquad \frac{dA}{dt}=2\pi r\,r'.
$$

### 3. Set the rates equal

$$
2\pi r'=2\pi r\,r'.
$$

Since $r'>0$, divide by $2\pi r'$:

$$
r=\boxed{1}.
$$

### 4. Interpret the result

The area grows at a rate equal to the circumference times $r'$, because a thin ring of width $dr$ has area about $C\,dr$. So the two rates differ by a factor of $r$, and they agree when $r=1$. The answer depends on the unit of length: the circumference and area have different units, so “equal rates” compares only the numbers.

### 5. Variant: a growing ripple

After 10 seconds the radius is $r=20$ feet, so

$$
\frac{dA}{dt}=2\pi\times20\times2=80\pi,\qquad k=\boxed{80}.
$$

</details>
