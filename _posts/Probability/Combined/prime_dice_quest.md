# Prime Dice Quest

## Question

You roll two six-sided dice whose faces are labeled with the first 6 prime numbers: 2, 3, 5, 7, 11, and 13. What is the probability that the sum of the two top faces is prime?

Assume the dice are fair and independent.

Asked at: Jane Street, SIG.
Difficulty: Easy.

## Hint

1. All the labels except one are odd. What is the parity of the sum when both dice show odd primes?
2. An even sum greater than 2 cannot be prime. Which outcomes can possibly give a prime sum?
3. For each odd prime $p$ on one die with 2 on the other, check whether $p+2$ is prime. Count ordered outcomes.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Use parity

The labels 3, 5, 7, 11, and 13 are odd. Two odd numbers have an even sum of at least 6, which is never prime. Two 2s give 4, which is not prime either.

So a prime sum needs **exactly one die showing 2** and the other showing an odd prime $p$. The sum is then $p+2$.

### 2. Check each odd prime

| $p$ | $p+2$ | Prime? |
|---:|---:|---|
| 3 | 5 | Yes |
| 5 | 7 | Yes |
| 7 | 9 | No |
| 11 | 13 | Yes |
| 13 | 15 | No |

Three values work: 3, 5, and 11.

### 3. Count ordered outcomes

Each working value appears in two ordered outcomes, with the 2 on either die. That gives $3\times2=6$ favorable outcomes out of 36:

$$
P(\text{prime sum})=\frac6{36}=\boxed{\frac16\approx16.67\%}.
$$

### 4. Interpret the result

Parity does most of the work: 25 of the 36 outcomes pair two odd primes and are ruled out immediately. The remaining check is whether $p$ and $p+2$ are **twin primes**, which holds for 3, 5, and 11 among these labels.

</details>
