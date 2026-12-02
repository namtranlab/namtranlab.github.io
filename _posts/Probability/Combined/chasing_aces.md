# Chasing Aces

## Question

On average, how many cards must be turned over from a standard 52-card deck to see the first ace?

Assume the deck is well shuffled, and the count includes the ace itself.

**Variant (Two Sigma):** A deck of 52 cards is split into a 39-card deck and a 13-card deck. You and a friend each take one deck and turn cards until the first ace; fewer cards wins. A deck with no ace loses, and ties have no winner. Which deck should you choose: answer 13, 39, or $-1$ if it makes no difference?

**Variant (Worldquant):** A basket holds 4 green and 50 red apples. Apples are removed one at a time, without replacement, until all 4 green apples are out. What is the expected number of apples left in the basket?

Asked at: Optiver, Two Sigma, Worldquant, Akuna Capital, Hudson River Trading, IMC.
Difficulty: Medium (main question medium, new-firm variants medium).

## Hint

1. The 4 aces split the 48 other cards into 5 groups: before the first ace, between aces, and after the last ace.
2. By symmetry, how many non-aces does each group hold on average?
3. Add the ace itself.
4. **Variants:** Use the gap idea again: the special cards split the others into equally sized gaps on average. For the split deck, also ask how likely the small deck is to have no ace at all.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Split the non-aces into gaps

The 4 aces divide the deck into 5 gaps. Every non-ace falls into one of them.

### 2. Use symmetry

A given non-ace is equally likely to be in any of the 5 gaps, because its position relative to the 4 aces is uniformly random. So the gap before the first ace holds on average

$$
\frac{48}5=9.6
$$

non-aces.

### 3. Calculate the answer

The first ace comes after those cards:

$$
\mathbb E[\text{cards turned}]=9.6+1=\boxed{\frac{53}5=10.6}.
$$

### 4. Interpret the result

In general, with $n$ cards of which $k$ are special, the first special card is at position $\frac{n+1}{k+1}$ on average. The tempting answer $\frac{52}4=13$ treats the aces as evenly spaced with one at the end of each block, which ignores the extra gap at the end of the deck.

### 5. Variants: gaps between special cards

**Apples.** The 4 green apples split the 50 red ones into 5 gaps of $\frac{50}5=10$ on average. The apples left after the last green one are exactly the last gap, so on average $\boxed{10}$ apples remain.

**Split deck.** An exact count over all placements of the 4 aces gives: the 39-card deck wins with probability $\frac{10622}{20825}\approx51.0\%$, the 13-card deck with $\frac{9472}{20825}\approx45.5\%$, and ties happen $\approx3.5\%$ of the time. Choose $\boxed{39}$. The small deck often finds an ace quickly, but it has no ace at all with probability $\binom{39}4/\binom{52}4\approx30\%$, and then it loses automatically.

</details>
