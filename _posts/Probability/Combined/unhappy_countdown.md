# Unhappy Countdown

## Question

Each day is good (G) or bad (B). After a good day, the next day is good with probability $\frac35$. After a bad day, the next day is bad with probability $\frac7{10}$. Today is bad. What is the expected number of days until the next bad day?

Assume the weather follows this Markov chain, and the count is the number of days until the next bad day after today (so tomorrow counts as 1).

Asked at: SIG.

Difficulty: Medium.

## Hint

1. Let $m_G$ be the expected number of days from a good day until a bad day. Condition on tomorrow to write an equation for $m_G$.
2. From today (bad), tomorrow is bad with probability $\frac7{10}$; otherwise you are in a good day. Combine.
3. As a check, compare with the long-run fraction of bad days.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Expected wait from a good day

From a good day, tomorrow is bad with probability $\frac25$, ending the wait; otherwise the situation repeats:

$$
m_G=1+\frac35m_G\quad\Longrightarrow\quad m_G=\frac52.
$$

### 2. Expected wait from today

$$
\mathbb E=1+\frac3{10}m_G=1+\frac3{10}\cdot\frac52=\boxed{\frac74}.
$$

### 3. Check with the stationary distribution

In the long run, the fraction of bad days $\pi_B$ satisfies $\pi_B=\frac{2/5}{2/5+3/10}=\frac47$. For a Markov chain, the expected return time to a state is the reciprocal of its long-run frequency: $\frac1{\pi_B}=\frac74$, matching Step 2.

### 4. Interpret the result

Bad days are “sticky”: after a bad day, another bad day usually follows at once, so the expected wait is only $\frac74$ days even though bad days make up only $\frac47$ of the time.

</details>
