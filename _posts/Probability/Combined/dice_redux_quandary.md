# Dice Redux Quandary

## Question

A fair six-sided die shows the numbers 1 through 6. The number on one randomly chosen face is reduced by 1. What is the probability of rolling an even number with the altered die?

Assume the altered face is chosen uniformly at random, the die is still fair after the change, and 0 counts as even.

Asked at: Jane Street.
Difficulty: Easy.

## Hint

1. Before the change, how many faces are even?
2. If the reduced face was even, what does it become? If it was odd? Remember that 1 becomes 0.
3. Condition on whether the chosen face was even or odd, and use the law of total probability.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Track how the number of even faces changes

Originally there are 3 even faces (2, 4, 6) and 3 odd faces (1, 3, 5). Subtracting 1 flips the parity of the chosen face:

- **An even face is reduced:** it becomes odd, leaving 2 even faces.
- **An odd face is reduced:** it becomes even, giving 4 even faces. This includes $1\to0$, since 0 is even.

### 2. Find the probability of each case

The chosen face is equally likely to be any of the 6 faces, so

$$
P(\text{even face reduced})=P(\text{odd face reduced})=\frac12.
$$

### 3. Apply the law of total probability

$$
P(\text{roll even})=\frac12\cdot\frac26+\frac12\cdot\frac46=\frac16+\frac13=\boxed{\frac12}.
$$

### 4. Interpret the result

The change always alters the number of even faces by one, either up or down, and the two directions are equally likely. On average the die keeps 3 even faces out of 6, so the probability stays at $\frac12$.

Without the convention that 0 is even, reducing the face 1 would create a face that is neither counted as even nor odd. The question needs the standard convention for this case.

</details>
