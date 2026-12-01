# Card Flip Maximizer

## Question

Imagine you have a standard deck of 52 cards, with exactly 26 red cards and 26 black cards. One by one, you flip over cards without replacing them. Each red card adds +1 to your score, and each black card subtracts 1. At which moment should you stop flipping in order to achieve the greatest possible expected score?

Assume the deck is uniformly shuffled, and you can decide whether to stop after observing each card.

Asked at: Jane Street.
Difficulty: Hard.

## Hint

1. Describe your position using the numbers of red and black cards remaining. Express your current score in terms of those numbers.
2. Compare stopping now with drawing one more card and making optimal decisions afterward.
3. Keep your current score separate from the additional points you might earn in the future.
4. Begin with simple positions: no red cards remaining, no black cards remaining, or one of each.
5. Work backward from smaller remaining decks to larger ones. After each possible next card, you already know the best value of the smaller position.
6. Be careful about assuming the score is a martingale: without replacement, the probability of the next color changes after observing cards.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

The optimal strategy compares stopping now with drawing another card and making optimal decisions afterward. There is no single fixed score or number of flips at which you should always stop.

The maximum expected final score is

$$
\boxed{2.62447554899\ldots\approx2.62448}.
$$

This is an **average payoff under optimal play**, not a score at which you should stop.

### 1. Describe the current position

Let $r$ be the number of red cards remaining, $b$ the number of black cards remaining, and $s$ your current score.

You have drawn $26-r$ reds and $26-b$ blacks, so

$$
s=(26-r)-(26-b)=\boxed{b-r}.
$$

For example, with 3 reds and 5 blacks remaining, your score is $5-3=2$.

The pair $(r,b)$ tells us the current score and all future draw probabilities. The order of earlier cards does not otherwise affect the decision.

### 2. Understand the difference between C and V

Both quantities measure **additional points from now onward**, excluding your current score.

| Quantity | Meaning |
|---|---|
| $C(r,b)$ | Expected additional score if you **draw one more card now**, then make optimal decisions afterward |
| $V(r,b)$ | Best expected additional score when you may **choose between stopping and drawing now** |

Stopping adds zero points. Therefore,

$$
\boxed{V(r,b)=\max\{0,C(r,b)\}}.
$$

If your current score is $s$, the expected final scores are:

| Choice | Expected additional score | Expected final score |
|---|---:|---:|
| Stop now | $0$ | $s$ |
| Draw now, then play optimally | $C(r,b)$ | $s+C(r,b)$ |
| Choose optimally now and afterward | $V(r,b)$ | $s+V(r,b)$ |

For example, suppose your current score is 2:

- If $C(r,b)=-0.5$, continuing gives expected final score 1.5. Stop and keep 2, so $V(r,b)=0$.
- If $C(r,b)=0.4$, continuing gives expected final score 2.4. Continue, so $V(r,b)=0.4$.

Thus **C can be negative, but V cannot**, because stopping is always available.

### 3. Derive the expected value of drawing

To calculate $C(r,b)$, assume you draw the next card. There are two branches.

**Red next:** This occurs with probability $r/(r+b)$. You gain 1 immediately, leaving $(r-1,b)$. Your best expected additional gain after that card is $V(r-1,b)$.

The gain along this branch, measured from before the draw, is

$$
\underbrace{1}_{\text{immediate gain}}+
\underbrace{V(r-1,b)}_{\text{optimal future gain}}.
$$

**Black next:** This occurs with probability $b/(r+b)$. You lose 1 immediately, leaving $(r,b-1)$. Your best expected gain afterward is $V(r,b-1)$.

The gain along this branch is

$$
\underbrace{-1}_{\text{immediate loss}}+
\underbrace{V(r,b-1)}_{\text{optimal future gain}}.
$$

Multiply each branch’s value by its probability and add:

$$
\boxed{
C(r,b)=\frac{r}{r+b}[1+V(r-1,b)]
+\frac{b}{r+b}[-1+V(r,b-1)].
}
$$

Terms for a color with no cards remaining are omitted. This expression applies when at least one card remains.

We use **V inside the formula** because after drawing the next card, you may choose whether to stop. Evaluating C forces only the next draw, not all future draws.

Now choose between stopping and drawing:

$$
\boxed{
V(r,b)=\max\left\{0,
\frac{r}{r+b}[1+V(r-1,b)]
+\frac{b}{r+b}[-1+V(r,b-1)]\right\}.
}
$$

- If $C(r,b)>0$, continue.
- If $C(r,b)<0$, stop.
- If $C(r,b)=0$, either choice has the same expected payoff.

### 4. Boundary values

If only black cards remain, stop:

$$
\boxed{V(0,b)=0}.
$$

If only red cards remain, take them all:

$$
\boxed{V(r,0)=r}.
$$

These include $V(0,0)=0$. They provide the starting values for calculating larger positions.

### 5. Example: one red and one black remain

We know $V(0,1)=0$ and $V(1,0)=1$. Therefore,

$$
\begin{aligned}
C(1,1)
&=\frac12[1+V(0,1)]+\frac12[-1+V(1,0)]\\
&=\frac12[1+0]+\frac12[-1+1]\\
&=\frac12.
\end{aligned}
$$

| Next card | Optimal action afterward | Total additional score |
|---|---|---:|
| Red | Stop before the remaining black | $1$ |
| Black | Take the remaining red | $0$ |

Drawing gives expected additional gain $1/2$, while stopping gives zero:

$$
V(1,1)=\max\left\{0,\frac12\right\}=\boxed{\frac12}.
$$

Here C and V are equal because drawing is optimal.

### 6. Example where C and V differ

Consider one red and three blacks remaining. First calculate the smaller position $(1,2)$:

$$
\begin{aligned}
C(1,2)
&=\frac13[1+V(0,2)]+\frac23[-1+V(1,1)]\\
&=\frac13(1)+\frac23\left(-\frac12\right)=0.
\end{aligned}
$$

Thus $V(1,2)=0$.

Now calculate $(1,3)$:

$$
\begin{aligned}
C(1,3)
&=\frac14[1+V(0,3)]+\frac34[-1+V(1,2)]\\
&=\frac14(1)+\frac34(-1)=-\frac12.
\end{aligned}
$$

Drawing would lose half a point on average, even with optimal decisions afterward. Therefore,

$$
\boxed{V(1,3)=\max\left\{0,-\frac12\right\}=0}.
$$

Your current score is $3-1=2$. Stopping keeps 2, whereas drawing gives expected final score 1.5. The optimal decision is to stop.

This illustrates the distinction:

$$
\boxed{C(1,3)=-\frac12,\qquad V(1,3)=0}.
$$

### 7. Build up to the full deck

Each position uses values for positions with one fewer card. We can calculate backward from small positions until reaching $(26,26)$. This method is called **dynamic programming**.

For example,

$$
\begin{aligned}
V(2,1)
&=\max\left\{0,\frac23[1+V(1,1)]+\frac13[-1+V(2,0)]\right\}\\
&=\frac23\left(\frac32\right)+\frac13(1)=\frac43.
\end{aligned}
$$

Then

$$
\begin{aligned}
V(2,2)
&=\max\left\{0,\frac12[1+V(1,2)]+\frac12[-1+V(2,1)]\right\}\\
&=\frac12(1)+\frac12\left(\frac13\right)=\frac23.
\end{aligned}
$$

The following Python code repeats the calculation for the full deck. The cache stores previously calculated values so each position is evaluated only once.

```python
from functools import lru_cache

@lru_cache(None)
def V(r, b):
    """Best expected additional score when stopping is allowed."""
    if r == 0:
        return 0.0       # Only black cards remain: stop.

    if b == 0:
        return float(r)  # Only red cards remain: take them all.

    return max(0.0, C(r, b))


def C(r, b):
    """Expected additional score if we draw now, then play optimally."""
    total = r + b
    if total == 0:
        raise ValueError("No cards remain to draw.")

    value = 0.0
    if r > 0:
        value += r / total * (1 + V(r - 1, b))
    if b > 0:
        value += b / total * (-1 + V(r, b - 1))
    return value


print(V(26, 26))
```

The result, up to floating-point rounding, is

$$
V(26,26)=2.624475548993925\ldots
$$

Your initial score is zero, so this additional value is also the maximum expected final score. It comes from evaluating the recurrence, **not from simulation**.

Some examples of the resulting strategy are:

| Red remaining | Black remaining | Current score | Optimal action |
|---:|---:|---:|---|
| 12 | 14 | $2$ | Continue |
| 11 | 15 | $4$ | Stop |
| 3 | 5 | $2$ | Stop |

The same score can lead to different decisions depending on how many cards remain. Also, you never need to stop with a negative score: drawing the entire remaining deck guarantees a final score of zero.

### 8. Why the finite-deck score is not a martingale

A martingale requires that, given all observations so far, the expected next score equal the current score.

After $k$ draws, if the score is $S_k=s$, the remaining deck has $s$ more black cards than red cards. Thus,

$$
\mathbb E[X_{k+1}\mid\text{observed cards}]=-\frac{s}{52-k},
$$

and

$$
\mathbb E[S_{k+1}\mid\text{observed cards}]=s-\frac{s}{52-k}.
$$

This generally differs from $s$, so the score is not a martingale. For example, after a red first card, there are 25 reds and 26 blacks left, giving expected next increment $-1/51$.

Stopping at any fixed, predetermined number of draws has expected score zero by symmetry. But a stopping decision based on observed cards can have positive expected value.

A simple counterexample to the claim that every strategy has expectation zero is:

- If the first card is red, stop with score $+1$.
- If the first card is black, draw the rest of the deck and finish at $0$.

This strategy has expected score

$$
\frac12(1)+\frac12(0)=\frac12.
$$

It is not optimal, but it shows why applying the martingale optional stopping theorem to the finite-deck score is invalid.

### 9. What if draws are independent and fair forever?

An “infinite deck” gives a different model if each draw is independently red or black with probability $1/2$. Drawing with replacement and reshuffling also gives this model.

Now, regardless of earlier draws,

$$
\mathbb E[X_{n+1}\mid\text{past draws}]=\frac12(1)+\frac12(-1)=0,
$$

so

$$
\mathbb E[S_{n+1}\mid\text{past draws}]=S_n.
$$

The running score is a martingale in this model.

**With a fixed deadline:** If your stopping time $\tau$ must satisfy $\tau\le N$ for a fixed finite $N$, optional stopping gives

$$
\mathbb E[S_\tau]=0.
$$

**Without a deadline:** Consider stopping the first time the score reaches $+1$. A fair random walk reaches $+1$ with probability 1, so the final score is 1 almost surely. However, the expected waiting time is infinite:

$$
\mathbb E[\tau]=\infty.
$$

Finishing in finite time with probability 1 does not imply a finite average waiting time. Rare, extremely long waits can make that average infinite. Optional stopping does not automatically preserve expectation for this unrestricted stopping rule.

To see the issue, define $\tau_N=\min(\tau,N)$: stop at $+1$ or at draw $N$, whichever comes first. For every finite deadline,

$$
\mathbb E[S_{\tau_N}]=0.
$$

As the deadline increases, the chance of reaching $+1$ before it approaches 1. But the increasingly rare paths that miss the target can have increasingly large losses, offsetting the gains for every finite deadline.

Although $S_{\tau_N}\to1$ almost surely, expectation and limit cannot be interchanged here:

$$
\mathbb E\left[\lim_{N\to\infty}S_{\tau_N}\right]=1,
\qquad
\lim_{N\to\infty}\mathbb E[S_{\tau_N}]=0.
$$

With unlimited time and no lower score limit, any positive integer target can be reached with probability 1, with infinite expected waiting time. That idealized model has no finite greatest expected score.

For the original finite deck without replacement, the optimal expected score remains

$$
\boxed{V(26,26)\approx2.62448}.
$$

</details>
