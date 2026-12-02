# Drunken Seat Chaos

## Question

100 passengers board a plane with 100 seats in order; passenger $i$ has a ticket for seat $i$. The first passenger is drunk and takes a uniformly random seat. Each later passenger takes their own seat if it is free, and otherwise a uniformly random free seat. You are the last passenger. What is the probability that you get your own seat?

Assume all random choices are uniform over the free seats.

Asked at: IMC.

Difficulty: Hard.

## Hint

1. Whenever someone is displaced and chooses at random, the process ends for good the moment someone takes seat 1 or seat 100. Why?
2. At every random choice, compare the chance of taking seat 1 with the chance of taking seat 100.
3. Which of the two seats is left for the last passenger?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Only seats 1 and 100 matter

If a displaced passenger takes seat 1, everyone after them finds their own seat free, and you get seat 100. If someone takes seat 100, you will end up in seat 1. Any other choice just displaces a later passenger, who chooses again.

### 2. The two seats are treated symmetrically

Every random choice is uniform over the free seats, and seats 1 and 100 are both free until one of them is taken. So at each random choice, seat 1 and seat 100 are equally likely to be picked.

### 3. State the answer

When you board, exactly one of seats 1 and 100 is free, and each is equally likely:

$$
P(\text{your own seat})=\boxed{\frac12}.
$$

### 4. Interpret the result

The answer does not depend on the number of passengers (as long as there are at least 2). The long chain of displacements hides a simple race between two seats.

</details>
