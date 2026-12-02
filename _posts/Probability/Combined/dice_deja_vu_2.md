# First Repeated Value

## Question

You keep rolling a fair 100-sided die. On average, how many rolls does it take until a value appears that has appeared before?

Assume the count includes the repeating roll.

Asked at: Squarepoint Capital.
Difficulty: Medium.

## Hint

1. Let $T$ be the roll that shows the first repeat. Use $\mathbb E[T]=\sum_{k\ge0}P(T>k)$.
2. $T>k$ means the first $k$ rolls are all different. What is that probability?
3. Add the terms numerically; they shrink quickly after about 20.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Tail probabilities

The first $k$ rolls are all different with probability

$$
P(T>k)=\frac{100\cdot99\cdots(100-k+1)}{100^k}.
$$

### 2. Sum the tails

$$
\mathbb E[T]=\sum_{k=0}^{100}\frac{100!}{(100-k)!\,100^k}\approx\boxed{13.2}.
$$

### 3. Interpret the result

This is the birthday problem: with only 100 faces, a repeat comes after about 13 rolls, close to $\sqrt{\frac{\pi\cdot100}2}+\frac23\approx13.2$. Repeats arrive much sooner than the 100 faces suggest, because each new roll can match any of the earlier ones.

</details>
