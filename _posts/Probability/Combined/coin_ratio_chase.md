# Coin Ratio Chase

## Question

You toss a fair coin repeatedly. After each toss you compute the ratio $r$ of heads to tosses so far. You stop the first time $r$ is strictly greater than $\frac12$ and record that ratio. What is the expected value of the recorded ratio?

Assume tosses are independent; you keep tossing while $r\le\frac12$, including when $r$ equals $\frac12$ exactly.

Asked at: SIG.

Difficulty: Hard.

## Hint

1. The first time heads outnumber tails, they lead by exactly one. If that happens on toss $2k+1$, what is the recorded ratio?
2. How many sequences of length $2k+1$ end with heads first taking the lead? These are counted by Catalan numbers.
3. Write the expected ratio as a series and recognize it, or check it numerically.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Describe the stopping time

Heads and tails can only be tied after an even number of tosses, and the first time heads lead they lead by exactly one. So stopping happens on an odd toss $2k+1$, with $k+1$ heads, and the recorded ratio is

$$
r=\frac{k+1}{2k+1}.
$$

### 2. Count the paths

The game stops at toss $2k+1$ exactly when the first $2k$ tosses never let heads lead and end tied, and toss $2k+1$ is heads. The number of such first $2k$ tosses is the Catalan number $C_k=\frac1{k+1}\binom{2k}k$, so

$$
P(\text{stop at }2k+1)=\frac{C_k}{2^{2k+1}}.
$$

These probabilities add up to 1, so the game stops with probability 1.

### 3. Write the expected ratio

$$
\mathbb E[r]=\sum_{k\ge0}\frac{C_k}{2^{2k+1}}\cdot\frac{k+1}{2k+1}=\sum_{k\ge0}\binom{2k}k\frac1{2^{2k+1}(2k+1)}.
$$

### 4. Evaluate the series

Using $\sum_k\binom{2k}k\frac{x^{2k+1}}{4^k(2k+1)}=\arcsin x$ at $x=1$,

$$
\mathbb E[r]=\frac12\arcsin1=\boxed{\frac\pi4\approx0.785}.
$$

A simulation with 200,000 games gives about 0.785.

### 5. Interpret the result

Half the time the first toss is heads and the ratio is 1. Otherwise the game can run a long time and stops at a ratio just above $\frac12$. The average of these, $\frac\pi4$, is a classic surprise: a fair coin and a simple stopping rule produce $\pi$. The terms decay slowly, so adding the series directly converges very slowly.

</details>
