# Dice Ascendancy Exploration

## Question

You roll a fair six-sided die three times. What is the probability that the three results are strictly increasing?

Assume the rolls are independent. “Strictly increasing” means first < second < third, so repeated values do not count.

## Hint

1. How many equally likely ordered outcomes are there for three rolls?
2. A strictly increasing sequence uses three different values. How many sets of three different values can you choose from 1 through 6?
3. For a given set of three values, how many of its orderings are strictly increasing?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Count all outcomes

Each roll has 6 results, and the rolls are independent, so there are

$$
6^3=216
$$

equally likely ordered outcomes.

### 2. Count the strictly increasing outcomes

A strictly increasing outcome uses three distinct values. Conversely, any set of three distinct values can be arranged in exactly one increasing order. For example, the set $\{2,3,6\}$ gives only the sequence $(2,3,6)$.

So the number of strictly increasing outcomes equals the number of 3-element subsets of $\{1,\ldots,6\}$:

$$
\binom63=20.
$$

### 3. Calculate the probability

$$
P(\text{strictly increasing})=\frac{20}{216}=\boxed{\frac5{54}\approx9.26\%}.
$$

### 4. Check with a symmetry argument

The three results are all distinct with probability

$$
\frac{6\times5\times4}{216}=\frac{120}{216}.
$$

Given that they are distinct, all $3!=6$ relative orders are equally likely, and exactly one of them is increasing. Therefore,

$$
P(\text{strictly increasing})=\frac{120}{216}\times\frac16=\frac{20}{216}=\frac5{54}.
$$

### 5. Why the answer is not 1/6

The answer $\frac16$ would hold if ties were impossible. With a six-sided die, about 44% of outcomes contain a repeated value, and none of those is strictly increasing. The answer is therefore much smaller than $\frac16$.

</details>
