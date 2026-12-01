# Chasing Aces

## Question

On average, how many cards must be turned over from a standard 52-card deck to see the first ace?

Assume the deck is well shuffled, and the count includes the ace itself.

Asked at: Optiver.
Difficulty: Medium.

## Hint

1. The 4 aces split the 48 other cards into 5 groups: before the first ace, between aces, and after the last ace.
2. By symmetry, how many non-aces does each group hold on average?
3. Add the ace itself.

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

</details>
