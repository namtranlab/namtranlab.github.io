# Matching Pair Draw

## Question

Marissa has a pack of 40 cards: four cards each of the numbers 1 through 10. A matching pair (two cards with the same number) is removed from the pack. She then draws 2 more cards at random from the remaining cards. What is the probability that they also form a matching pair?

Assume the 2 cards are drawn without replacement and all pairs of remaining cards are equally likely.

**Variant (Old Mission):** What is the probability that the first two cards of a shuffled deck have the same rank?

Asked at: Citadel, Old Mission.
Difficulty: Medium (main question medium, new-firm variants easy).

## Hint

1. After the first pair is removed, how many cards remain, and how many of each number?
2. Count the matching pairs available: from numbers with 4 cards left, and from the number with only 2 left.
3. Divide by the total number of ways to draw 2 of the remaining cards.
4. **Variants:** After the first card, how many of the remaining 51 match its rank?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Describe the remaining pack

38 cards remain. Nine numbers still have 4 cards each, and the number of the removed pair has only 2 cards left.

### 2. Count the matching pairs

Each number with 4 cards gives $\binom42=6$ pairs, and the depleted number gives $\binom22=1$:

$$
9\times6+1=55.
$$

### 3. Calculate the probability

There are $\binom{38}2=703$ equally likely pairs, so

$$
P(\text{matching pair})=\frac{55}{703}\approx7.82\%.
$$

### 4. Check by drawing one card at a time

Draw the first card. With probability $\frac{36}{38}$ it is one of the 9 full numbers, leaving 3 matches among 37 cards; with probability $\frac2{38}$ it is the depleted number, leaving 1 match:

$$
\frac{36}{38}\times\frac3{37}+\frac2{38}\times\frac1{37}=\frac{108+2}{1406}=\frac{110}{1406}=\boxed{\frac{55}{703}}.
$$

### 5. Interpret the result

It is tempting to think that removing a pair makes another match less likely. In fact it is slightly **more** likely: from a full pack the probability is $\frac3{39}\approx7.69\%$, against $\frac{55}{703}\approx7.82\%$ here. Only one number loses matching cards, while the other nine numbers keep all four cards in a smaller pack.

### 6. Variant: a pair off the top

Whatever the first card, 3 of the remaining 51 match it: $\frac3{51}=\boxed{\frac1{17}}$.

</details>
