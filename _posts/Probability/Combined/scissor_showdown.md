# Rock Paper Scissors

## Question

You play rock, paper, scissors against an opponent who cannot choose rock. Each win earns you one dollar, each loss costs you one dollar, and a tie changes nothing. With optimal play by both sides, what is your expected gain per round?

Assume both players may use mixed (randomized) strategies, and the opponent plays optimally to minimize your gain. Rock beats scissors, scissors beat paper, and paper beats rock.

Asked at: Jane Street.
Difficulty: Medium.

## Hint

1. Write your payoff table: your three choices against the opponent’s two choices, paper and scissors.
2. Compare your paper with your scissors against each opponent choice. Is one of them always at least as good?
3. After removing the dominated choice, mix rock and scissors so that your expected gain is the same whichever choice the opponent makes.
4. Check that the opponent cannot do better by finding their own equalizing mix.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

The value of the game is

$$
\boxed{\frac13\text{ per round}},
$$

with you playing rock $\frac13$ and scissors $\frac23$ (never paper), and the opponent playing paper $\frac13$ and scissors $\frac23$.

### 1. Write the payoff table

Your gain for each pair of choices:

| You \ Opponent | Paper | Scissors |
|---|---:|---:|
| Rock | $-1$ | $+1$ |
| Paper | $0$ | $-1$ |
| Scissors | $+1$ | $0$ |

### 2. Remove the dominated choice

Against paper, scissors gives $+1$ and paper gives $0$. Against scissors, scissors gives $0$ and paper gives $-1$. Scissors is better than paper in both cases, so you should **never play paper**.

### 3. Find your equalizing mix

Play rock with probability $q$ and scissors with probability $1-q$. Your expected gain is

$$
\begin{aligned}
\text{against paper:}&\quad -q+(1-q)=1-2q,\\
\text{against scissors:}&\quad q.
\end{aligned}
$$

Setting them equal gives $1-2q=q$, so $q=\frac13$. You then gain $\frac13$ whatever the opponent does.

### 4. Check the opponent’s best response

Let the opponent play paper with probability $p$. Your gain from each choice is

$$
\text{rock: }1-2p,\qquad\text{paper: }p-1,\qquad\text{scissors: }p.
$$

The opponent wants to minimize your best option, $\max(1-2p,\,p)$. The two lines cross at $p=\frac13$, where both equal $\frac13$. Any other $p$ lets you gain more than $\frac13$. So the opponent can hold you to $\frac13$ and no less, and the value of the game is $\frac13$.

### 5. Interpret the result

Losing one option hurts the opponent: in standard rock, paper, scissors the value is 0. Without rock, their paper can be punished by your scissors and their scissors by your rock, and the best they can do is concede one dollar every three rounds on average.

</details>
