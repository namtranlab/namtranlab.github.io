# Dicey Multiples

## Question

Two fair six-sided dice are rolled. What is the probability that the product of the two numbers is a multiple of 6?

Assume the dice are independent, so all 36 ordered outcomes are equally likely.

**Variant (SIG):** Two fair dice are rolled. What is the probability that their sum is divisible by 6?

Asked at: Optiver, SIG.
Difficulty: Easy (main question easy, SIG variant easy).

## Hint

1. A number is a multiple of 6 exactly when it has a factor 2 and a factor 3.
2. Count the outcomes whose product has no factor 2, and those with no factor 3.
3. Use inclusion-exclusion to count the outcomes missing at least one of the factors.
4. **Variant:** Which sums from 2 to 12 are multiples of 6, and how many outcomes give each?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Count products without a factor 2

The product is odd exactly when both dice are odd: $3\times3=9$ outcomes.

### 2. Count products without a factor 3

Neither die may be 3 or 6, so both come from $\{1,2,4,5\}$: $4\times4=16$ outcomes.

### 3. Count products without either factor

Both dice from $\{1,5\}$: $2\times2=4$ outcomes.

### 4. Apply inclusion-exclusion

The outcomes missing a factor 2 or a factor 3 number $9+16-4=21$. So the multiples of 6 number $36-21=15$:

$$
P(\text{multiple of }6)=\frac{15}{36}=\boxed{\frac5{12}\approx41.67\%}.
$$

### 5. Interpret the result

The answer also equals $P(\text{factor }2)\times P(\text{factor }3)=\frac34\times\frac59=\frac5{12}$. This is not a coincidence: for a fair die, a face’s remainder mod 2 and its remainder mod 3 are independent, since the six faces 1 to 6 cover every combination of the two remainders exactly once. So “the product is even” and “the product is a multiple of 3” are independent events.

### 6. Variant: a sum divisible by 6

The sum is 6 in 5 outcomes and 12 in 1 outcome:

$$
P=\frac{6}{36}=\boxed{\frac16}.
$$

Equivalently, whatever the first die shows, exactly one value of the second die makes the sum a multiple of 6.

</details>
