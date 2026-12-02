# Card Flip Gambit

## Question

You are participating in a card game at a casino involving a standard deck of 52 cards arranged face down. Each round, you flip over two cards; if both cards are black, they go to the dealer’s collection, if both are red, they go to your collection, otherwise, they are discarded. This continues for 26 rounds until all the cards are used. If your collection has more cards, you earn 10. Otherwise, if you lose or tie, you receive nothing. What is the fair value of playing this game?

**Variant (Squarepoint Capital):** A shuffled deck is dealt in pairs. Two reds score a point for you, two blacks a point for your opponent, mixed pairs are discarded. Whoever has more points at the end wins 1 from the other. What is the expected value of the game?

Asked at: Jane Street, Squarepoint Capital.
Difficulty: Easy (main question easy, new-firm variants easy).

## Hint

1. A standard deck contains the same number of red and black cards.
2. Each discarded mixed pair removes one red card and one black card. How does this affect the balance between the two colors?
3. Let $R$, $B$, and $M$ count red-red, black-black, and mixed pairs. Write an equation counting all red cards and another counting all black cards.
4. Compare the equations to determine whether your collection can ever exceed the dealer’s. Then calculate the expected payout.
5. **Variants:** Use the same balance argument as the main question.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Count the pair types

Let:

- $R$ be the number of red-red pairs, which go to your collection.
- $B$ be the number of black-black pairs, which go to the dealer’s collection.
- $M$ be the number of mixed pairs, which are discarded.

All 52 cards are used, and the deck contains 26 red cards and 26 black cards.

### 2. Count each color

Each red-red pair uses two red cards, and each mixed pair uses one red card. Therefore,

$$
2R+M=26.
$$

Likewise, each black-black pair uses two black cards, and each mixed pair uses one black card:

$$
2B+M=26.
$$

Subtracting the equations gives

$$
2R-2B=0
\quad\Longrightarrow\quad R=B.
$$

### 3. Compare the collections

You collect $2R$ cards, while the dealer collects $2B$. Since $R=B$, the collections always have the same size.

An intuitive explanation is that every discarded pair removes exactly one card of each color. Because the deck starts with equal numbers of red and black cards, equal numbers of each color remain in the two collections when all cards have been used.

Thus **every game ends in a tie**, regardless of the deck order.

### 4. Calculate the fair value

You receive 10 only if your collection is larger. That event is impossible, and a tie pays nothing. Hence,

$$
\mathbb E[\text{payout}]
=10\,P(\text{win})+0\,P(\text{lose or tie})
=10\times0+0\times1
=\boxed{0}.
$$

The fair entry price, defined as the expected payout, is therefore **0**.

### 5. Variant: winner takes 1

The red-red and black-black counts are always equal, so every game is a tie and the expected value is $\boxed{0}$.

</details>
