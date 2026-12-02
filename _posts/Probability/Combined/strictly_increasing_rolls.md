# Strictly Increasing Rolls

## Question

Answer each of the following:

1. A fair six-sided die is rolled three times. What is the probability that the results are strictly increasing? (Jane Street, Belvedere Trading)
2. A fair 10-sided die, numbered 1 to 10, is rolled 5 times. The probability that the results are strictly increasing is $\frac x{10^5}$. Find $x$. (Optiver)

Assume rolls are independent.

**Variant (SIG):** A deck has 83 cards numbered 1 to 83. After a shuffle, the top 5 cards pay $x$ if they are in strictly increasing or strictly decreasing order, and entry costs 1. What value of $x$ makes the game fair? Also, if you draw 4 cards from a deck numbered 1 to 100 without replacement, what is the probability that they come out in increasing order?

**Variant (Two Sigma):** A fair die is rolled twice. What is the probability that the first roll is strictly less than the second?

**Variant (Belvedere Trading, DRW):** A 40-sided die and a 60-sided die are rolled. What is the probability that the 60-sided die shows a strictly larger number?

Difficulty: Easy (part 1 easy, part 2 easy, SIG variant easy, new-firm variants easy).

## Hint

1. How many ordered outcomes are there?
2. A strictly increasing sequence uses all different values. How many sets of $k$ different values can be chosen from $n$?
3. For each such set, how many of its orderings are strictly increasing?
4. **Variant:** Cards drawn without replacement are always different. What fraction of the orderings of a fixed set of cards is increasing? Decreasing?
5. **Variants:** For two equal dice, use symmetry and the probability of a tie. For different dice, condition on the smaller die’s value.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Three rolls of a six-sided die | $\frac5{54}\approx9.26\%$ |
| 2. Five rolls of a 10-sided die | $x=252$ |

### 1. Count increasing sequences

A strictly increasing sequence of $k$ rolls of an $n$-sided die uses $k$ different values, and each set of $k$ values has exactly one increasing order. So

$$
\boxed{P(\text{strictly increasing})=\frac{\binom nk}{n^k}}.
$$

### 2. Calculate part 1

$$
\frac{\binom63}{6^3}=\frac{20}{216}=\boxed{\frac5{54}}.
$$

### 3. Calculate part 2

$$
\frac{\binom{10}5}{10^5}=\frac{252}{10^5},\qquad x=\boxed{252}.
$$

### 4. Check with a symmetry argument

The rolls are all different with probability $\frac{n(n-1)\cdots(n-k+1)}{n^k}$, and then each of the $k!$ orders is equally likely, with exactly one increasing. Multiplying gives $\frac{\binom nk}{n^k}$ again.

### 5. Interpret the result

The tempting answer $\frac1{k!}$ ignores ties. With few faces, ties are common: three rolls of a six-sided die repeat a value 44% of the time, which cuts the answer from $\frac16$ to $\frac5{54}$.

### 6. Variant: cards drawn without replacement

Cards are never tied, so given which cards are drawn, all $k!$ orders are equally likely and exactly one is increasing. The deck size does not matter.

$$
P(\text{5 cards monotone})=\frac2{5!}=\frac1{60},\qquad P(\text{4 cards increasing})=\frac1{4!}=\boxed{\frac1{24}}.
$$

The game is fair when the expected payout $\frac x{60}$ equals the entry fee of 1, so $x=\boxed{60}$.

### 7. Variants: comparing two dice

**Two rolls.** Ties have probability $\frac16$, and the two strict orders are equally likely: $\frac12\left(1-\frac16\right)=\boxed{\frac5{12}}$.

**40 against 60 sides.** Given the 40-sided die shows $k$, the 60-sided die is larger with probability $\frac{60-k}{60}$. Averaging over $k$,

$$
P=\frac{60-20.5}{60}=\boxed{\frac{79}{120}}\approx65.8\%.
$$

</details>
