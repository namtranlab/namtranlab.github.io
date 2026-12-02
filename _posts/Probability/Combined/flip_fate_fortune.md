# Flip Fate Fortune

## Question

You start with 100 dollars. A fair coin is tossed 10 times. Each heads adds 1 dollar to your current amount; each tails replaces your current amount by its reciprocal. What is the expected amount after the ten tosses?

Assume the tosses are independent.

Asked at: Akuna Capital.

Difficulty: Hard.

## Hint

1. What is the amount if there are no tails at all? How likely is that?
2. After any tails, the amount is reset to a reciprocal, so it is small. What does the final amount depend on after the **last** tails?
3. The exact value needs all $2^{10}$ sequences. Set up a short computation, or bound the answer by thinking about the last run of heads.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. The case with no tails

Ten heads give $110$, with probability $\frac1{1024}$, contributing about 0.11.

### 2. What happens after the last tails

The final amount is the reciprocal of the amount just before the last tails, plus 1 for each heads after it. If the amount before the last tails was large, its reciprocal is tiny; if it was itself a small reciprocal (for example two tails in a row), the reciprocal is large. So the answer depends on the whole sequence, not just the final run of heads.

### 3. Compute the exact expectation

The reciprocals interact in a complicated way, so the reliable route is to evaluate all $2^{10}$ sequences exactly:

```python
from fractions import Fraction as F
from itertools import product

total = F(0)
for flips in product((0, 1), repeat=10):     # 1 = heads, 0 = tails
    v = F(100)
    for h in flips:
        v = v + 1 if h else 1 / v
    total += v
print(float(total / 1024))   # exact enumeration, not a simulation
```

This gives

$$
\mathbb E[\text{final amount}]\approx\boxed{10.81}.
$$

### 4. Interpret the result

The starting 100 dollars barely matters: the first tails turns it into $\frac1{100}$. A tails right after a long-ago tails, though, takes the reciprocal of a small number and can create a large amount, which is why the answer is well above the average length of the final run of heads.

</details>
