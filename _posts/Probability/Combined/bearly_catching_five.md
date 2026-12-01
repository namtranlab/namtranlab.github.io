# Bearly Catching Five

## Question

A bear aims to catch 3 fish from a stream. Once the bear has 3 fish, it will depart. The bear captures each fish with a probability of $1/2$. Determine the probability that the 5th fish is caught.

Assume catches on successive attempts are independent. “The 5th fish” means the fifth fish that would pass the bear’s fishing spot.

Asked at: Jane Street.
Difficulty: Medium.

## Hint

1. For the fifth fish to be caught, the bear must still be fishing when it arrives. How many of the first four fish could the bear have caught without leaving?
2. Count the sequences of successes and failures among the first four attempts that allow the bear to stay. Use combinations to count sequences with each allowed number of catches.
3. Multiply the probability that the bear is still fishing by the probability of catching the fifth fish.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Determine when the bear is still fishing

The bear leaves as soon as it catches its third fish. Therefore, it can catch the fifth fish only if it has caught **at most two of the first four fish**.

The allowed numbers of earlier catches are 0, 1, and 2.

For counting purposes, imagine assigning a potential success or failure to each of the first four fish, even if the bear would leave early. The bear remains for the fifth fish exactly when there are at most two successes among those four potential attempts. In these cases, the bear actually makes all four attempts.

### 2. Find the probability that the bear stays

Each of the first four potential attempts has two equally likely outcomes: catch or miss. Independence gives

$$
2^4=16
$$

equally likely sequences.

Count the sequences with at most two catches:

| Catches among the first four fish | Number of sequences |
|---|---:|
| 0 | $\binom40=1$ |
| 1 | $\binom41=4$ |
| 2 | $\binom42=6$ |

For example, exactly two catches means choosing which two of the four positions are catches; the other positions are misses.

Thus,

$$
P(\text{still fishing at fish 5})
=\frac{\binom40+\binom41+\binom42}{16}
=\frac{1+4+6}{16}
=\frac{11}{16}.
$$

### 3. Include the catch of the fifth fish

If the bear is still fishing, it catches the fifth fish with probability $1/2$, independently of the earlier outcomes. Therefore,

$$
P(\text{5th fish is caught})
=\frac{11}{16}\times\frac12
=\boxed{\frac{11}{32}=34.375\%}.
$$

The fifth fish can be the bear’s **first, second, or third catch**. The question does not require the bear to leave immediately after catching it.

</details>
