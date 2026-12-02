# Last Roll Roulette

## Question

A fair six-sided die is rolled repeatedly until the running total reaches or exceeds 1000. Which number is most likely to be the final roll?

Assume rolls are independent.

Asked at: Optiver, SIG.
Difficulty: Hard.

## Hint

1. For the final roll to be $k$, where must the running total be just before it?
2. Far from the start, how likely is the running total to land on any particular value? Think about the average step size.
3. Combine the two: how does $P(\text{final roll}=k)$ depend on $k$?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Where the final roll starts

The final roll is $k$ exactly when the running total is at some $s$ with $1000-k\le s\le999$ and the next roll is $k$. So there are $k$ possible starting totals for a final roll of $k$.

### 2. How often a total is visited

The running total moves forward by 3.5 on average per roll, so far from the start each particular value is hit with probability close to $\frac1{3.5}=\frac27$.

### 3. Combine

Each of the $k$ starting totals is visited with probability about $\frac27$, and then the roll is $k$ with probability $\frac16$:

$$
P(\text{final roll}=k)\approx k\times\frac27\times\frac16=\frac k{21}.
$$

So the probabilities are about $\frac1{21},\frac2{21},\ldots,\frac6{21}$, and the most likely final roll is

$$
\boxed{6},
$$

with probability about $\frac27\approx28.6\%$. An exact computation over all totals up to 1000 gives the same values to four decimal places.

### 4. Interpret the result

This is the inspection paradox: the roll that crosses the line is more likely to be a big one, because big rolls cover more ground and so have more ways to cross. Each face is equally likely on an ordinary roll, but not on the roll that ends the game.

</details>
