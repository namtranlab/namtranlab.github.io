# Strictly Increasing Rolls

## Question

Answer each of the following:

1. A fair six-sided die is rolled three times. What is the probability that the results are strictly increasing? (Jane Street)
2. A fair 10-sided die, numbered 1 to 10, is rolled 5 times. The probability that the results are strictly increasing is $\frac x{10^5}$. Find $x$. (Optiver)

Assume rolls are independent.

Difficulty: Easy (part 1 easy, part 2 easy).

## Hint

1. How many ordered outcomes are there?
2. A strictly increasing sequence uses all different values. How many sets of $k$ different values can be chosen from $n$?
3. For each such set, how many of its orderings are strictly increasing?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Three rolls of a six-sided die | $\frac5{54}\approx9.26\%$ |
| 2. Five rolls of a 10-sided die | $x=252$ |

### 1. Count increasing sequences

A strictly increasing sequence of $k$ rolls of an $n$-sided die uses $k$ different values, and each set of $k$ values has exactly one increasing order. So

$$
\boxed{P(\text{strictly increasing})=\frac{\binom nk}{n^k}}.
$$

### 2. Calculate part 1

$$
\frac{\binom63}{6^3}=\frac{20}{216}=\boxed{\frac5{54}}.
$$

### 3. Calculate part 2

$$
\frac{\binom{10}5}{10^5}=\frac{252}{10^5},\qquad x=\boxed{252}.
$$

### 4. Check with a symmetry argument

The rolls are all different with probability $\frac{n(n-1)\cdots(n-k+1)}{n^k}$, and then each of the $k!$ orders is equally likely, with exactly one increasing. Multiplying gives $\frac{\binom nk}{n^k}$ again.

### 5. Interpret the result

The tempting answer $\frac1{k!}$ ignores ties. With few faces, ties are common: three rolls of a six-sided die repeat a value 44% of the time, which cuts the answer from $\frac16$ to $\frac5{54}$.

</details>
