# Counting Handshakes

## Question

Ten people sit around a circle. Every pair of different people shakes hands exactly once. How many handshakes take place in total?

Assume a handshake involves exactly two people and is counted once.

**Variant (Five Rings):** 100 people each shake hands with every other person once. How many handshakes are there?

Asked at: Citadel, Five Rings.
Difficulty: Easy (main question easy, new-firm variants easy).

## Hint

1. Does the circular seating matter?
2. Each handshake corresponds to a pair of people. How many pairs can be chosen from 10?
3. Check by counting from each person’s point of view, then correcting for double counting.
4. **Variants:** Use $\binom n2$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Ignore the seating

Every pair shakes hands, whatever their seats, so the circle is irrelevant. We just count pairs.

### 2. Count pairs

Each handshake is one unordered pair of people:

$$
\binom{10}2=\frac{10\times9}2=\boxed{45}.
$$

### 3. Check by double counting

Each of the 10 people shakes 9 hands, giving $10\times9=90$. Every handshake has been counted twice, once by each person, so the total is $\frac{90}2=45$.

### 4. Interpret the result

The general answer for $n$ people is $\binom n2=\frac{n(n-1)}2$. The circle would matter only if people shook hands with their neighbors alone, in which case there would be 10 handshakes.

### 5. Variant: 100 people

$\binom{100}2=\boxed{4950}$.

</details>
