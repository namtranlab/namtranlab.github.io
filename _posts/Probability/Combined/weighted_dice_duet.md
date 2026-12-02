# Weighted Dice Seven

## Question

A six-sided die is weighted so that the probability of rolling a face with $n$ dots is proportional to $n$. The die is rolled twice. What is the probability that the two results add up to 7?

Assume the two rolls are independent.

Asked at: Citadel.
Difficulty: Easy.

## Hint

1. The probabilities are proportional to $1,2,\ldots,6$. What constant makes them sum to 1?
2. List the ordered pairs that sum to 7.
3. Add the products of their probabilities.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Find the face probabilities

The weights add up to $1+2+\cdots+6=21$, so

$$
P(n)=\frac n{21},\qquad n=1,\ldots,6.
$$

### 2. List the pairs that sum to 7

The ordered pairs are $(n,7-n)$ for $n=1,\ldots,6$. Each has probability $\frac{n(7-n)}{441}$:

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| $n(7-n)$ | 6 | 10 | 12 | 12 | 10 | 6 |

### 3. Calculate the probability

$$
P(\text{sum}=7)=\frac{6+10+12+12+10+6}{441}=\frac{56}{441}=\boxed{\frac8{63}\approx12.70\%}.
$$

### 4. Interpret the result

A fair die gives $\frac16\approx16.67\%$. Weighting toward high faces makes the low faces rare, and every way to make 7 needs one low face paired with a high one. The products $n(7-n)$ are largest for the balanced pairs $(3,4)$ and $(4,3)$, but even these cannot make up for the rare 1s and 2s.

</details>
