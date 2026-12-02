# Dark Deck Dilemma

## Question

You may choose one of two decks. The first has 13 red and 13 black cards; the second has 26 red and 26 black cards. You draw two cards from the chosen deck without replacement, and you win if both are black. Which deck should you choose?

Assume each deck is well shuffled.

**Variant (Old Mission):** A bag has 6 red and 10 blue jellybeans. A child draws 4 one at a time without replacement. What is the probability that the first two are red and the last two blue?

Asked at: Citadel, Old Mission.
Difficulty: Easy (main question easy, new-firm variants easy).

## Hint

1. For each deck, find the probability that the first card is black, then that the second is black given the first was.
2. Both decks are half black. Where does the difference come from?
3. Compare the two products.
4. **Variants:** Multiply the conditional probabilities draw by draw.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Calculate the small deck

$$
P(\text{both black})=\frac{13}{26}\times\frac{12}{25}=\frac{6}{25}=24\%.
$$

### 2. Calculate the large deck

$$
P(\text{both black})=\frac{26}{52}\times\frac{25}{51}=\frac{25}{102}\approx24.51\%.
$$

### 3. Compare

$$
\frac{25}{102}>\frac6{25},
$$

so choose the **second deck**, with 52 cards:

$$
\boxed{\text{the 52-card deck, }\tfrac{25}{102}\approx24.51\%\text{ vs. }24\%}.
$$

### 4. Interpret the result

The first card is black with probability $\frac12$ in both decks. The difference is in the second draw: removing one black card hurts more in a small deck, $\frac{12}{25}=0.48$, than in a large one, $\frac{25}{51}\approx0.49$. As the deck grows, the probability rises toward $\frac14$, the value for drawing with replacement.

### 5. Variant: a specific order without replacement

$$
\frac6{16}\cdot\frac5{15}\cdot\frac{10}{14}\cdot\frac9{13}=\boxed{\frac{45}{728}}\approx6.2\%.
$$

</details>
