# Triple Ten Toss

## Question

What is the probability of rolling a total of 10 with three fair six-sided dice?

Assume the dice are independent.

Asked at: Jane Street, Citadel.
Difficulty: Easy.

## Hint

1. How many equally likely ordered outcomes are there?
2. Count solutions of $a+b+c=10$ with each value from 1 to 6. Start with stars and bars, ignoring the upper limit.
3. Subtract the solutions where some die would have to show 7 or more. Can two dice exceed 6 at once?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Count all outcomes

There are $6^3=216$ equally likely ordered outcomes.

### 2. Count solutions without the upper limit

We need positive integers $a,b,c$ with $a+b+c=10$. By stars and bars, place 2 dividers in the 9 gaps between 10 units:

$$
\binom92=36.
$$

### 3. Remove solutions with a value above 6

If $a\ge7$, write $a=6+a'$ with $a'\ge1$. Then $a'+b+c=4$, which has $\binom32=3$ positive solutions. The same holds for $b$ and for $c$. Two values cannot both be 7 or more, since their sum would exceed 10. So there are $3\times3=9$ invalid solutions, and

$$
36-9=27
$$

valid ones.

### 4. Calculate the probability

$$
P(\text{total }10)=\frac{27}{216}=\boxed{\frac18=12.5\%}.
$$

### 5. Check by listing the unordered combinations

| Combination | Orderings |
|---|---:|
| 1, 3, 6 | 6 |
| 1, 4, 5 | 6 |
| 2, 2, 6 | 3 |
| 2, 3, 5 | 6 |
| 2, 4, 4 | 3 |
| 3, 3, 4 | 3 |
| Total | 27 |

### 6. Interpret the result

Totals of three dice range from 3 to 18 and are symmetric about 10.5, so 10 and 11 are the most likely totals, each with probability $\frac18$.

</details>
