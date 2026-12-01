# Card Select Strategy

## Question

A deck of 100 cards numbered 1 through 100 is shuffled and dealt one card at a time. For each card you choose to keep it or discard it, and each discard costs 1. At the end you are paid the average value of the cards you kept, minus your discard costs. What is the optimal strategy, and what are the expected earnings?

Assume you must keep at least one card, so the average is defined, and you decide on each card when it is dealt.

Asked at: Optiver.
Difficulty: Medium.

## Hint

1. What do you earn if you keep every card?
2. Suppose you discard $D$ cards. Even with perfect knowledge of the deck, what is the highest possible average of the cards you keep?
3. Compare that best case with the cost of the $D$ discards. Is discarding ever worth it?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Value of keeping everything

Keeping all 100 cards gives the average of 1 through 100, at no cost:

$$
\frac{1+100}2=50.5.
$$

### 2. Bound any strategy that discards

If you discard $D$ cards, you keep $100-D$ cards. Their average is at most the average of the $100-D$ largest cards, $D+1,\ldots,100$:

$$
\frac{(D+1)+100}2=50.5+\frac D2.
$$

So the payout is at most

$$
50.5+\frac D2-D=50.5-\frac D2.
$$

### 3. Conclude the optimal strategy

The bound is below 50.5 for every $D\ge1$, even with perfect knowledge of the deck. So the optimal strategy is to **keep every card**, and the expected earnings are

$$
\boxed{50.5}.
$$

### 4. Interpret the result

Discarding one card can raise the average by at most about half a point, but it always costs a full point. Selective strategies such as “discard low cards early” look attractive, but they cannot beat the perfect-information bound, which already loses.

</details>
