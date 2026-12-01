# Prime Roll Luck

## Question

Answer each of the following:

1. A fair six-sided die is rolled 6 times. A roll is a success if it shows a prime number. What is the probability of exactly 3 successes?
2. Three fair six-sided dice are rolled. What is the probability that the product of the three numbers is prime?

Assume all rolls are independent, and recall that 1 is not prime.

A related Jane Street note, Coin Flip Quartet, uses the same binomial count.

## Hint

1. **Successes:** Which faces are prime? What is the probability of a success on one roll?
2. **Successes:** The number of successes is binomial. Count the ways to place 3 successes among 6 rolls.
3. **Product:** A product of whole numbers is prime only if one factor is prime and all the others equal 1. Count those outcomes.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Exactly 3 prime rolls in 6 | $\frac5{16}=31.25\%$ |
| 2. Product of three dice is prime | $\frac1{24}\approx4.17\%$ |

### 1. Success probability

The prime faces are 2, 3 and 5, so each roll succeeds with probability $\frac36=\frac12$.

### 2. Solve part 1

The number of successes is binomial with $n=6$ and $p=\frac12$:

$$
P(3)=\binom63\left(\frac12\right)^6=\frac{20}{64}=\boxed{\frac5{16}}.
$$

### 3. Characterize prime products

If a product of positive whole numbers is prime, one factor must be that prime and the rest must be 1, since any factor above 1 would be a nontrivial divisor. So two dice show 1 and the third shows 2, 3 or 5.

### 4. Solve part 2

Choose which die shows the prime (3 ways) and which prime it is (3 ways): 9 outcomes out of 216.

$$
P(\text{prime product})=\frac9{216}=\boxed{\frac1{24}}.
$$

### 5. Interpret the result

Part 1 is a coin-flip problem in disguise, since half the faces are prime. Part 2 is a reminder that a product is prime only in a very special situation; requiring the dice to be prime individually would be a very different question.

</details>
