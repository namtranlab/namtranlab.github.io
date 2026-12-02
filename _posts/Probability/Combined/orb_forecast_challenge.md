# Orb Forecast Challenge

## Question

A bag holds 4 orbs: 2 blue and 2 red. You draw them one at a time without replacement. Before each draw, you predict the color of the next orb, and you earn one dollar for each correct prediction. What is the expected value of your winnings under the best strategy?

Assume each remaining orb is equally likely to be drawn next, and you see each orb’s color after it is drawn.

Asked at: Jane Street, Five Rings.
Difficulty: Medium.

## Hint

1. Your prediction does not affect which orb is drawn. What does that imply about choosing each prediction to maximize the chance of being right on that draw alone?
2. Which color should you predict when one color has more orbs remaining? What if the counts are equal?
3. Let $E(b,r)$ be the expected future winnings with $b$ blue and $r$ red orbs left. Write a recursion and evaluate $E(2,2)$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Find the optimal strategy

Your prediction has no effect on the draws, so it cannot change any future situation. Each prediction can therefore be chosen to maximize the chance of being correct on that draw alone: **predict the color with more orbs remaining**, and either color when the counts are equal.

With $b$ blue and $r$ red orbs left, this prediction is correct with probability

$$
\frac{\max(b,r)}{b+r}.
$$

### 2. Set up the recursion

Let $E(b,r)$ be the expected winnings from the remaining draws under this strategy. Then $E(0,0)=0$, and

$$
E(b,r)=\frac{\max(b,r)}{b+r}+\frac b{b+r}E(b-1,r)+\frac r{b+r}E(b,r-1).
$$

### 3. Evaluate the small cases

With only one color left, every prediction is correct:

$$
E(1,0)=E(0,1)=1,\qquad E(2,0)=E(0,2)=2.
$$

With one of each,

$$
E(1,1)=\frac12+\frac12E(0,1)+\frac12E(1,0)=\frac12+1=\frac32.
$$

With two of one color and one of the other,

$$
E(2,1)=\frac23+\frac23E(1,1)+\frac13E(2,0)=\frac23+1+\frac23=\frac73,
$$

and $E(1,2)=\frac73$ by symmetry.

### 4. Calculate the answer

$$
E(2,2)=\frac12+\frac12E(1,2)+\frac12E(2,1)=\frac12+\frac73=\boxed{\frac{17}6\approx2.83}.
$$

### 5. Interpret the result

Guessing at random would earn 2 on average, since each prediction is right with probability $\frac12$. Tracking the remaining orbs adds $\frac56$. The gain comes from the later draws, when the colors left are unbalanced, and especially from the last orb, whose color is always known.

</details>
