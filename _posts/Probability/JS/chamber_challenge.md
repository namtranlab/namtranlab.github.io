# Chamber Challenge

## Question

You and a companion play Russian Roulette using a revolver with six chambers containing one bullet. At the start of every turn, the cylinder is spun to randomize the next chamber. You alternate turns until someone fires the bullet and loses. What is the probability that you win if your companion takes the first turn?

Treat this as an abstract probability puzzle. Assume every spin selects each chamber uniformly and independently of earlier spins.

## Hint

1. Find the probability of losing and surviving on each turn.
2. Consider a round consisting of your companion’s turn followed, if necessary, by your turn.
3. If both players survive, the game returns to the same situation as at the start.
4. Let $p$ be your winning probability. Express it in terms of an immediate win and the probability of restarting the same situation.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Find the probabilities for one turn

Because the cylinder is independently randomized before each turn, the probability of losing on any turn is $1/6$, and the probability of surviving is $5/6$.

Let $p$ be your probability of winning when your companion takes the next turn.

### 2. Consider the first round

There are three possible outcomes:

| Outcome | Probability | Your eventual winning probability after this outcome |
|---|---:|---:|
| Your companion loses immediately | $1/6$ | $1$ |
| Your companion survives, then you lose | $(5/6)(1/6)=5/36$ | $0$ |
| Both players survive | $(5/6)^2=25/36$ | $p$ |

If both survive, your companion takes the next turn. Independent spins mean the situation is identical to the initial one, so your winning probability from that point is again $p$.

### 3. Form and solve the recurrence

Weight the winning probability in each case by the probability of that case:

$$
p=\frac16\cdot1+\frac5{36}\cdot0+\frac{25}{36}p.
$$

Thus,

$$
\begin{aligned}
p-\frac{25}{36}p&=\frac16,\\
\frac{11}{36}p&=\frac16,\\
p&=\frac16\cdot\frac{36}{11}.
\end{aligned}
$$

Therefore,

$$
\boxed{p=\frac6{11}\approx54.55\%}.
$$

### 4. Equivalent geometric-series calculation

You win if your companion loses on their first turn, or after one complete round of survival, or after two complete rounds of survival, and so on:

$$
p=\frac16+\frac{25}{36}\frac16+
\left(\frac{25}{36}\right)^2\frac16+\cdots.
$$

Using the geometric-series formula $a/(1-r)$,

$$
p=\frac{1/6}{1-25/36}=\boxed{\frac6{11}}.
$$

The probability of surviving $m$ complete rounds is $(25/36)^m$, which approaches zero. Thus the game ends with probability 1, and your companion’s winning probability is $1-6/11=5/11$.

</details>
