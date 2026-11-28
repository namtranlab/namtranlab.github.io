# Lucky Door Rollers

## Question

There are 100 doors, each hiding one dollar. You roll a fair 100-sided die 100 times. Each time you roll a number, you open the corresponding door and collect its dollar if that door has not been opened before. What is the expected total amount you collect?

Assume the rolls are independent, and each door can pay out only once.

## Hint

1. The total collected equals the number of distinct doors opened. Write it as a sum of indicator variables, one per door.
2. What is the probability that a particular door is never rolled in 100 rolls?
3. Use linearity of expectation. The indicators are not independent, but linearity does not need them to be.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Write the total as a sum of indicators

For door $i$, let $I_i=1$ if it is opened at least once and $I_i=0$ otherwise. The amount collected is

$$
T=I_1+I_2+\cdots+I_{100}.
$$

### 2. Find the probability that a door is opened

A single roll misses door $i$ with probability $\frac{99}{100}$. The rolls are independent, so

$$
P(\text{door }i\text{ never opened})=\left(\frac{99}{100}\right)^{100},
\qquad
\mathbb E[I_i]=1-\left(\frac{99}{100}\right)^{100}.
$$

### 3. Apply linearity of expectation

All 100 doors have the same expectation, so

$$
\mathbb E[T]=100\left[1-\left(\frac{99}{100}\right)^{100}\right]=\boxed{\approx63.40}.
$$

### 4. Why linearity is valid here

The indicators are dependent: if one door is opened often, fewer rolls remain for the others. Linearity of expectation holds for **any** random variables, dependent or not, so this dependence does not affect the calculation.

### 5. Interpret the result

Since $\left(1-\frac1n\right)^n\approx e^{-1}$, about $\frac1e\approx36.8\%$ of the doors are never opened, and you collect about $100\left(1-\frac1e\right)\approx63.2$. The exact value, 63.40, is slightly higher. Even with as many rolls as doors, repeats waste more than a third of the rolls.

</details>
