# Dice Duel

## Question

Answer each of the following:

1. Dave and Buster each roll a fair six-sided die at the same time. Buster wins if the dice are equal. Dave wins if Buster’s die is strictly greater. If Dave’s die is strictly greater, they roll again. What is the probability that Buster wins?
2. A red and a blue fair 10-sided die, numbered 1 to 10, are rolled together repeatedly. The game ends when they show the same number. On any roll where the blue die is at least 3 more than the red die, you earn 1 and the game continues. Every other roll earns nothing. What are your expected total earnings?

Assume all rolls are independent.

A related Jane Street note, Even Odd Duel, conditions on the roll that ends the game in the same way.

## Hint

1. **Duel:** Count the outcomes for each result among the 36. Rerolls only delay the decision.
2. **Duel:** Given that a roll is decisive, what is the chance that it is a tie?
3. **Earnings:** Count the pairs with blue at least 3 above red, and the pairs that end the game.
4. **Earnings:** On average, how many earning rolls happen for each game-ending roll?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Buster wins | $\frac27\approx28.57\%$ |
| 2. Expected earnings | $\frac{14}5=2.8$ |

### 1. Classify the duel outcomes

Of the 36 outcomes: 6 are ties (Buster wins), 15 have Buster’s die greater (Dave wins), and 15 have Dave’s die greater (reroll).

### 2. Solve part 1

Rerolls change nothing, so only the decisive outcomes matter:

$$
P(\text{Buster wins})=\frac{6}{6+15}=\boxed{\frac27}.
$$

### 3. Count the earning rolls in part 2

Blue exceeds red by exactly $d$ in $10-d$ pairs. For $d=3,\ldots,9$:

$$
7+6+5+4+3+2+1=28
$$

of the 100 pairs earn 1. Ties, which end the game, are 10 of the 100 pairs.

### 4. Solve part 2

Each roll ends the game with probability $\frac1{10}$, so the number of rolls $N$ has mean 10. Every roll, including the last, earns with probability $\frac{28}{100}$ (the last roll is a tie, so it earns 0 automatically). By Wald’s identity,

$$
\mathbb E[\text{earnings}]=\mathbb E[N]\times\frac{28}{100}=\boxed{\frac{14}5=2.8}.
$$

Equivalently, the earnings are the count of earning rolls before the first tie, with ratio $\frac{28}{10}$ of earning outcomes to ending outcomes.

### 5. Interpret the result

Both parts use the same idea: in a sequence of independent rolls, only the relative frequencies of the outcomes that matter count. Buster’s 6 winning outcomes face Dave’s 15, and the 28 earning outcomes are counted against the 10 ending ones.

</details>
