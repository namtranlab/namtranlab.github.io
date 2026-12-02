# Tournament Meetings

## Question

Answer each of the following:

1. In a single-elimination tournament of 8 teams, pairings in each round are random and every match is a coin flip. What is the probability that two given teams meet? (Five Rings)
2. The same with 9 teams: when the number of teams left is odd, one random team gets a bye. What is the probability that two given teams meet? (Five Rings)
3. 128 chess players of distinct ratings play a single-elimination bracket in which the higher rating always wins, with players placed in the bracket at random. What is the probability that the top two players meet in the final? (Five Rings)
4. 50 players numbered 1 to 50 play table tennis on one table: two random players start, the loser leaves, and the winner faces a new random opponent each round. The higher number always wins. What is the probability that player 49 is still in after the first 10 rounds? (Five Rings)

Assume all random choices are uniform.

Difficulty: Hard (part 1 medium, part 2 medium, part 3 medium, part 4 hard).

## Hint

1. **Random tournaments:** Count the total number of matches, and use symmetry over all pairs of teams.
2. **Seeded bracket:** The top two meet in the final exactly when they start in different halves.
3. **King of the table:** Player 49 can only lose to player 50. When do they meet in the first 10 rounds?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. 8 teams | $\frac14$ |
| 2. 9 teams | $\frac29$ |
| 3. Top two meet in the final | $\frac{64}{127}$ |
| 4. Player 49 survives 10 rounds | $\frac{234}{245}\approx95.5\%$ |

### 1. Symmetry over pairs

Every match eliminates one team, so $n$ teams play $n-1$ matches. Random pairings and coin-flip results treat all pairs of teams alike, and two teams meet at most once, so

$$
P(\text{meet})=\frac{n-1}{\binom n2}=\frac2n.
$$

### 2. Parts 1 and 2

With 8 teams, $\frac28=\boxed{\frac14}$; with 9 teams (random byes keep the symmetry), $\frac29=\boxed{\frac29}$. Simulations give 0.250 and 0.222.

### 3. The seeded bracket

The best player wins every match, and so does the second best except against the best. They meet in the final exactly when they start in different halves of the bracket. Given the best player’s spot, 64 of the other 127 spots are in the other half:

$$
P=\boxed{\frac{64}{127}}.
$$

### 4. King of the table

After $r$ rounds, $r+1$ players have played, and the current winner is the best of them. Player 49 is eliminated in the first 10 rounds only if both 49 and 50 are among the first 11 players drawn, since whichever arrives first holds the table until the other comes. So

$$
P(\text{49 survives})=1-\frac{11\cdot10}{50\cdot49}=\boxed{\frac{234}{245}}.
$$

A simulation gives about 0.956.

</details>
