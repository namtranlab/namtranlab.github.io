# Passenger Puzzle Roll

## Question

Two fair six-sided dice are rolled, and their results are multiplied. What is the probability that the product is a perfect square?

Assume the dice are independent, and 1 counts as a perfect square.

This question was originally paired with a bus-passenger puzzle (three quarters get off and 7 get on at each stop). That part is solved in Ferry Flux, which shows it has no whole-number solution when the stops continue indefinitely.

Asked at: Jane Street.
Difficulty: Easy.

## Hint

1. There are 36 equally likely ordered outcomes. Which products from 1 to 36 are perfect squares?
2. Pairs with equal values always give a square. Are there any pairs with different values whose product is a square?
3. Count ordered pairs, remembering that $(a,b)$ and $(b,a)$ are different outcomes when $a\ne b$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. List the possible square products

The product of two dice lies between 1 and 36. The perfect squares in that range are

$$
1,\ 4,\ 9,\ 16,\ 25,\ 36.
$$

### 2. Find the pairs that give each square

| Square | Ordered pairs |
|---:|---|
| 1 | $(1,1)$ |
| 4 | $(2,2)$, $(1,4)$, $(4,1)$ |
| 9 | $(3,3)$ |
| 16 | $(4,4)$ |
| 25 | $(5,5)$ |
| 36 | $(6,6)$ |

The pair $(2,8)$ would also give 16, and $(4,9)$ would give 36, but 8 and 9 are not on a die.

### 3. Count and calculate

There are 6 equal pairs and 2 more ordered pairs, $(1,4)$ and $(4,1)$, for 8 favorable outcomes:

$$
P(\text{square product})=\frac8{36}=\boxed{\frac29\approx22.22\%}.
$$

### 4. Why the answer is not 1/6

Equal pairs give a square in 6 of the 36 outcomes, which would suggest $\frac16$. That misses products of **different** numbers that happen to be squares. Here the only such case uses 1 and 4, which are both squares themselves, and it contributes two ordered outcomes.

</details>
