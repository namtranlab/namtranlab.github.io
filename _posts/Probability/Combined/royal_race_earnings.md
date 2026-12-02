# Royal Race Earnings

## Question

Eve shuffles a standard 52-card deck. She wins 100 if the last queen in the deck comes before the last king. Her friend Jenny looks through the deck and tells Eve that exactly two queens come before the first king. Given this information, what are Eve’s expected winnings?

Assume a uniformly random shuffle, and that Jenny’s statement is true and is the only information Eve has.

Asked at: Citadel, SIG.
Difficulty: Medium.

## Hint

1. Only the relative order of the 4 queens and 4 kings matters. Write it as a sequence of 8 letters Q and K.
2. Restate “the last queen comes before the last king” in terms of the last letter of this sequence.
3. Jenny’s information fixes the first three letters. What are they, and what remains random?
4. Find the probability that the last of the remaining letters is a K.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Reduce to queens and kings

The other 44 cards do not affect the question. The relative order of the 4 queens and 4 kings is a uniformly random arrangement of the letters QQQQKKKK.

### 2. Restate the winning condition

The last queen comes before the last king exactly when the last of the 8 letters is a K.

### 3. Use Jenny’s information

“Exactly two queens before the first king” means the sequence starts with Q, Q, K. Given this, the remaining 5 letters are 2 Qs and 3 Ks in a uniformly random order.

### 4. Calculate the probability and expected winnings

The last of those 5 letters is a K with probability $\frac35$:

$$
\mathbb E[\text{winnings}]=100\times\frac35=\boxed{60}.
$$

### 5. Compare with no information

Without Jenny’s hint, the last of the 8 letters is equally likely to be Q or K, so Eve would expect 50. Learning that two queens appeared early means more kings are left for the end, which helps Eve.

</details>
