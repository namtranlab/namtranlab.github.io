# Hefty Hundred Showdown

## Question

Six weights of 101, 102, 103, 104, 105 and 106 are split at random into two groups of three, one on each side of a balance. What is the probability that the side holding the 106 weight is heavier? A second version uses weights of 201 to 206 grams; does the answer change?

Assume every split into two groups of three is equally likely.

Asked at: IMC.

Difficulty: Medium.

## Hint

1. The side with 106 is decided by which two other weights join it. How many choices are there?
2. That side is heavier when its total is more than half of the grand total. What does this require of the two other weights?
3. What happens to the comparison if every weight is shifted by the same amount?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Count the splits

The side with 106 gets two of the other five weights: $\binom52=10$ equally likely choices.

### 2. Find when that side is heavier

The total is 621, so the side with 106 is heavier when its total exceeds 310.5, that is, when the two other weights add up to at least 205. Among pairs from 101 to 105, only $101+102=203$ and $101+103=204$ fall short.

### 3. Calculate the probability

$$
P=\frac{10-2}{10}=\boxed{\frac45}.
$$

### 4. The 201 to 206 version

Shifting every weight by 100 adds 300 to each side, so the comparison is unchanged and the answer is again $\frac45$.

</details>
