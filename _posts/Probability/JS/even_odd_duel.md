# Even Odd Duel

## Question

You repeatedly roll two fair dice. If the total is even, you win immediately. If the total is 7, I win immediately. If the total is odd but not 7, you roll again. What is the probability that you eventually win?

Assume all rolls are independent.

## Hint

1. Find the probabilities of the three kinds of roll: even total, total 7, and odd total other than 7.
2. After a roll that continues the game, the situation is exactly the same as at the start.
3. Let $p$ be your winning probability. Write an equation for $p$ by conditioning on the first roll, or condition on the roll that ends the game.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Classify a single roll

Of the 36 equally likely ordered outcomes:

- **Even total:** both dice even or both odd, $9+9=18$ outcomes, probability $\frac12$.
- **Total 7:** $(1,6),(2,5),\ldots,(6,1)$, 6 outcomes, probability $\frac16$.
- **Odd, not 7:** the remaining $36-18-6=12$ outcomes, probability $\frac13$.

### 2. Set up the equation

Let $p$ be your probability of winning. Condition on the first roll:

- with probability $\frac12$ you win immediately;
- with probability $\frac16$ you lose immediately;
- with probability $\frac13$ the game restarts, and you then win with probability $p$.

Therefore,

$$
p=\frac12+\frac13p.
$$

### 3. Solve

$$
\frac23p=\frac12\quad\Longrightarrow\quad p=\boxed{\frac34}.
$$

### 4. Check by conditioning on the final roll

The game ends on the first roll that is even or a 7. Given that a roll ends the game, it is even with probability

$$
\frac{P(\text{even})}{P(\text{even})+P(7)}=\frac{1/2}{1/2+1/6}=\frac34.
$$

The rolls that continue the game are irrelevant: they only delay the result.

### 5. Interpret the result

Your winning outcomes are three times as likely as mine on each roll, 18 outcomes against 6, so you win three games out of four. The game also ends with probability 1, since each roll ends it with probability $\frac23$.

</details>
