# Fair Door Hunt

## Question

On a game show, a prize of 200 is behind one of 7 doors, and the other 6 doors are empty. You do not know which door hides the prize. You open doors at random, one at a time, until you find the money, and each door you open costs $x$. What value of $x$ makes the game fair?

Assume you never reopen a door, every door is equally likely to hide the prize, and you pay for every door you open, including the one with the prize.

Asked at: Citadel.
Difficulty: Easy.

## Hint

1. Let $N$ be the number of doors opened. Opening doors in a random order, in which position does the prize appear?
2. Find $\mathbb E[N]$.
3. The game is fair when the expected cost equals the prize.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Find the distribution of the number of doors opened

Opening doors at random without repeats is the same as choosing a random order of the 7 doors. The prize door is equally likely to be in any of the 7 positions, so

$$
P(N=k)=\frac17,\qquad k=1,\ldots,7.
$$

### 2. Calculate the expected number of doors

$$
\mathbb E[N]=\frac{1+2+\cdots+7}7=4.
$$

### 3. Solve for the fair price

The game is fair when the expected total cost equals the prize:

$$
4x=200\quad\Longrightarrow\quad x=\boxed{50}.
$$

### 4. What if doors could be reopened

If each pick were a fresh random door, possibly one already opened, then $N$ would be geometric with success probability $\frac17$, so $\mathbb E[N]=7$ and the fair price would drop to $\frac{200}7\approx28.57$. Remembering which doors you have opened cuts the expected cost almost in half.

</details>
