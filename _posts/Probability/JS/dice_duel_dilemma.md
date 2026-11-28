# Dice Duel Dilemma

## Question

You can play one of two games with fair six-sided dice. Which gives a better chance of winning? Answer 1 for the first game, 2 for the second, or 3 if the chances are equal.

- **Game 1:** Roll one die 4 times. You win if at least one roll is a 6.
- **Game 2:** Roll two dice 24 times. You win if at least one roll is a double 6.

Assume all rolls are independent.

## Hint

1. “At least one” events are easiest through their complement. What is the probability of never succeeding?
2. In Game 1, what is the probability that a single roll is not a 6? In Game 2, what is the probability that a single roll of two dice is not a double 6?
3. Raise each failure probability to the number of attempts, subtract from 1, and compare.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Use the complement

For independent attempts with success probability $p$, the probability of no success in $n$ attempts is $(1-p)^n$. Therefore,

$$
P(\text{at least one success})=1-(1-p)^n.
$$

### 2. Calculate Game 1

A single die is not a 6 with probability $\frac56$. Over 4 rolls,

$$
P(\text{win Game 1})=1-\left(\frac56\right)^4=1-\frac{625}{1296}=\frac{671}{1296}\approx51.77\%.
$$

### 3. Calculate Game 2

Two dice show a double 6 with probability $\frac1{36}$. Over 24 rolls,

$$
P(\text{win Game 2})=1-\left(\frac{35}{36}\right)^{24}\approx1-0.5086=49.14\%.
$$

### 4. Compare the games

$$
51.77\%>49.14\%,
$$

so Game 1 is better:

$$
\boxed{1}.
$$

### 5. Why the games are not equal

A tempting argument says both games are equal: Game 1 gives $4\times\frac16=\frac23$ and Game 2 gives $24\times\frac1{36}=\frac23$. That calculation is the **expected number of successes**, not the probability of at least one. It counts outcomes with several successes more than once. Multiple successes are relatively more common in Game 1, where each attempt is more likely to succeed, so the overcount differs between the games.

This is the historical problem of the Chevalier de Méré, which helped motivate the early development of probability theory.

</details>
