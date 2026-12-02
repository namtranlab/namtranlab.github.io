# Odds Before Evens

## Question

You roll a fair six-sided die repeatedly. What is the probability that all of the odd numbers 1, 3 and 5 appear before any even number?

Assume rolls are independent.

**Variant (IMC):** A die is rolled until the first odd number. What is the probability that 2, 4 and 6 have all appeared before it?

Asked at: SIG, IMC.
Difficulty: Medium (main question medium, new-firm variants medium).

## Hint

1. Repeated faces do not change anything. Think about the order in which the six faces make their **first** appearance.
2. Is every order of first appearances equally likely?
3. In how many of those orders do the three odd faces come first?
4. **Variants:** This is the mirror image of the main question: evens must fill the first three places in the order of first appearances.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Look at first appearances

Only the first time each face appears matters. The order of first appearances of the six faces is a uniformly random arrangement of $\{1,\ldots,6\}$, by symmetry between the faces.

### 2. Count the good orders

The event happens exactly when the three odd faces fill the first three places in this order. There are $3!$ ways to arrange the odd faces and $3!$ for the even faces:

$$
P=\frac{3!\times3!}{6!}=\frac{36}{720}=\boxed{\frac1{20}}.
$$

A simulation with 200,000 games gives about 0.050.

### 3. Check by a sequential argument

The first new face is odd with probability $\frac36$; then the next new face is odd with probability $\frac25$; then $\frac14$. The product is $\frac36\cdot\frac25\cdot\frac14=\frac1{20}$.

### 4. Interpret the result

Ignoring repeats turns an infinite process into a question about one random ordering. It is the same as asking that, in a shuffled list of three odd and three even cards, the odd cards come first.

### 5. Variant: evens before the first odd

By the same first-appearance argument, the three even faces must come first: $\frac{3!\,3!}{6!}=\boxed{\frac1{20}}$.

</details>
