# Dice Paradox Puzzle

## Question

A six-sided die with faces 1 through 6 is weighted so that, for each of the numbers 2, 3, 4, 5 and 6, the probability of rolling that number once equals the probability of getting that number as the sum of two rolls. Let $p_1$ be the probability of rolling a 1. Then $p_1$ is the unique positive root of an equation $\sum_{k=1}^6c_kp_1^k=1$ for certain real coefficients $c_1,\ldots,c_6$. Determine $\sum_{k=1}^6c_k$.

Assume the two rolls are independent, and the face probabilities $p_1,\ldots,p_6$ are positive and sum to 1.

Asked at: Citadel.
Difficulty: Hard.

## Hint

1. Write $p_n$ for the probability of face $n$. The sum of two rolls equals $n$ only if both rolls are smaller than $n$. Write $p_n$ as a sum of products $p_ip_{n-i}$.
2. Starting from $p_2$, express each $p_n$ as a multiple of a power of $p_1$.
3. Do you recognize the sequence of multipliers?
4. The probabilities sum to 1. Read off the coefficients $c_k$ and add them.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Write the condition as a recurrence

For $n=2,\ldots,6$, a sum of $n$ requires two faces $i$ and $n-i$, each at least 1:

$$
p_n=\sum_{i=1}^{n-1}p_ip_{n-i}.
$$

### 2. Solve for each face in terms of p₁

$$
\begin{aligned}
p_2&=p_1^2,\\
p_3&=2p_1p_2=2p_1^3,\\
p_4&=2p_1p_3+p_2^2=5p_1^4,\\
p_5&=2p_1p_4+2p_2p_3=14p_1^5,\\
p_6&=2p_1p_5+2p_2p_4+p_3^2=42p_1^6.
\end{aligned}
$$

### 3. Recognize the Catalan numbers

The multipliers $1,1,2,5,14,42$ are the Catalan numbers $C_0,\ldots,C_5$. They satisfy $C_m=\sum_{i=0}^{m-1}C_iC_{m-1-i}$, which is exactly the recurrence of Step 1 with $p_n=C_{n-1}p_1^n$.

### 4. Use the normalization

The six probabilities sum to 1:

$$
p_1+p_1^2+2p_1^3+5p_1^4+14p_1^5+42p_1^6=1.
$$

The left side increases from 0 as $p_1$ increases, so there is exactly one positive root. The coefficients are $c_k=C_{k-1}$.

### 5. Calculate the answer

$$
\sum_{k=1}^6c_k=1+1+2+5+14+42=\boxed{65}.
$$

### 6. Interpret the result

The condition “one roll looks like the sum of two rolls” forces the face probabilities to follow the Catalan recurrence. This is the same recurrence that counts bracketings and binary trees, which appear whenever a quantity splits into two independent parts in all possible ways.

</details>
