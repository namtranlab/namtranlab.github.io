# One Extra Coin

## Question

Emilia has $n+1$ fair coins, while Ron has $n$ fair coins. Both flip all of their coins. What is the probability that Emilia flips more heads than Ron?

Assume all flips are independent and $n\ge0$ is an integer.

Asked at: Jane Street, Citadel, SIG, Goldman Sachs, Hudson River Trading, Worldquant.
Difficulty: Medium.

## Hint

1. Set aside one of Emilia’s coins. Compare the heads on her remaining $n$ coins with Ron’s $n$ coins.
2. Use symmetry: in that comparison of $n$ coins against $n$ coins, which is more likely, Emilia ahead or Ron ahead?
3. Consider each of the three cases (Emilia ahead, Ron ahead, tied) and ask whether the extra coin can change the result.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

Let:

- $E$: the number of heads on Emilia’s first $n$ coins.
- $X$: the result of Emilia’s extra coin, 1 for heads and 0 for tails.
- $R$: the number of heads on Ron’s $n$ coins.

Emilia’s total is $E+X$.

### 1. Compare equal-sized groups

$E$ and $R$ each count heads in $n$ fair, independent flips, so they have the same distribution. Swapping their roles shows that

$$
P(E>R)=P(E<R).
$$

Call this common value $p$, and let $q=P(E=R)$. The three cases cover every possibility, so

$$
2p+q=1.
$$

### 2. Check how the extra coin affects each case

- **$E>R$:** then $E+X\ge E>R$, so Emilia wins whatever the extra coin shows.
- **$E<R$:** then $E+1\le R$, so $E+X\le R$ and Emilia cannot win.
- **$E=R$:** Emilia wins exactly when the extra coin is heads, with probability $\frac12$.

### 3. Calculate the probability

Combining the cases,

$$
P(\text{Emilia wins})=p+\frac12q=\frac{2p+q}{2}=\boxed{\frac12}.
$$

### 4. Verify with a small case

For $n=1$, Emilia has 2 coins and Ron has 1. Emilia wins when she has 2 heads (probability $\frac14$), or 1 head while Ron has 0 (probability $\frac12\cdot\frac12=\frac14$). The total is $\frac12$, as predicted.

### 5. Interpret the result

The answer does not depend on $n$. Another way to see it: Emilia has more heads than Ron exactly when she has **no more** tails than Ron. Swapping heads and tails turns “Emilia wins” into its complement, and a fair coin treats heads and tails identically, so the two events must each have probability $\frac12$.

</details>
