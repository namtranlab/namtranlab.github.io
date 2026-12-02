# Marble Mirage

## Question

You must split 50 red and 50 blue marbles between two drawers, with no drawer empty. A drawer is then chosen at random and a marble is drawn from it. How should you arrange the marbles to maximize the chance of drawing red, and what is that chance?

Assume each drawer is chosen with probability $\frac12$ and each marble in it is equally likely.

Asked at: Squarepoint Capital.

Difficulty: Medium.

## Hint

1. Each drawer contributes half of the total probability. Which drawer can you make a guaranteed red?
2. What is the cheapest way to do that?
3. Put everything else in the other drawer and compute.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Make one drawer a sure win

A drawer containing a single red marble gives red with probability 1, and it uses as few red marbles as possible.

### 2. Put the rest in the other drawer

The other drawer holds 49 red and 50 blue marbles, giving red with probability $\frac{49}{99}$.

### 3. Calculate the probability

$$
P(\text{red})=\frac12\cdot1+\frac12\cdot\frac{49}{99}=\boxed{\frac{74}{99}}\approx74.7\%.
$$

### 4. Why this is best

Whatever the split, each drawer adds half its red fraction. One drawer can reach red fraction 1 only by holding red marbles alone, and holding more than one red there only lowers the other drawer’s fraction. So the single red marble is optimal, much better than an even split, which gives $\frac12$.

</details>
