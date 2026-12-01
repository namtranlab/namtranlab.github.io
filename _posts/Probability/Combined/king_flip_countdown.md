# King Flip Countdown

## Question

A dealer shuffles 10 standard decks together: 520 cards, with 40 of each rank. He turns cards over one at a time from the top, and the game ends when the fifth king appears. You win if your guess of the total number of cards turned over (including the fifth king) is closest to the actual number. What should you guess to maximize your chance of winning? Note that this is not the same as the expected value.

Assume a perfect shuffle, so every arrangement of the 520 cards is equally likely, and your guess should be the single most likely value.

Asked at: Citadel.
Difficulty: Hard.

## Hint

1. Let $N$ be the position of the fifth king. For $N=n$, the $n$th card must be a king, and exactly 4 of the first $n-1$ cards must be kings. Write $P(N=n)$ with binomial coefficients.
2. To find the most likely $n$, compare consecutive probabilities: when is $P(N=n+1)\ge P(N=n)$?
3. Simplify the ratio to a linear inequality in $n$.
4. For comparison, the expected position follows from splitting the 480 non-kings into 41 gaps around the kings.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Write the distribution

Choose which 4 of the first $n-1$ cards are kings, and which 35 of the last $520-n$ cards are the remaining kings:

$$
P(N=n)=\frac{\binom{n-1}4\binom{520-n}{35}}{\binom{520}{40}}.
$$

### 2. Compare consecutive values

$$
\frac{P(N=n+1)}{P(N=n)}=\frac{\binom n4}{\binom{n-1}4}\cdot\frac{\binom{519-n}{35}}{\binom{520-n}{35}}=\frac n{n-4}\cdot\frac{485-n}{520-n}.
$$

### 3. Find where the probabilities stop increasing

The ratio is at least 1 when

$$
n(485-n)\ge(n-4)(520-n)\quad\Longleftrightarrow\quad-39n\ge-2080\quad\Longleftrightarrow\quad n\le53.3.
$$

So $P(N=n)$ increases up to $n=54$ and decreases afterward. The best guess is

$$
\boxed{54},
$$

with probability about 1.65%.

### 4. Compare with the expected value

The 40 kings split the 480 other cards into 41 gaps, each containing $\frac{480}{41}$ cards on average. The fifth king comes after 5 gaps and 5 kings:

$$
\mathbb E[N]=5\times\frac{480}{41}+5=\frac{5\times521}{41}\approx63.5.
$$

### 5. Why the guess is not the expected value

The distribution of $N$ is skewed to the right: small values are bounded below by 5, but a long run without kings can push $N$ far out. The long right tail pulls the mean above the peak, so the most likely value, 54, sits well below the mean, 63.5. To maximize the chance of being exactly right, guess the mode, not the mean.

</details>
