# Betting Brilliance

## Question

You can repeatedly bet on a game you win with probability 75%, at even odds (1:1). Under the optimal long-run strategy, what fraction of your bankroll should you bet each time?

Assume bets are independent and “optimal” means maximizing the long-run growth rate of your bankroll, which is the Kelly criterion.

Asked at: SIG, IMC, Old Mission.

Difficulty: Medium.

## Hint

1. If you bet a fraction $f$ of your bankroll, by what factor does it change after a win? After a loss?
2. Over many bets, the bankroll grows like the product of these factors. Maximize the expected logarithm of one factor.
3. Differentiate with respect to $f$ and set the result to zero.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Write the growth per bet

Betting a fraction $f$, the bankroll is multiplied by $1+f$ after a win and by $1-f$ after a loss.

### 2. Maximize the expected log growth

Long-run growth is governed by the average logarithm of these factors:

$$
g(f)=0.75\ln(1+f)+0.25\ln(1-f).
$$

### 3. Solve

$$
g'(f)=\frac{0.75}{1+f}-\frac{0.25}{1-f}=0\quad\Longrightarrow\quad0.75(1-f)=0.25(1+f)\quad\Longrightarrow\quad f=\boxed{\frac12}.
$$

### 4. Reminder: the Kelly formula

For even-money bets won with probability $p$, the optimal fraction is

$$
\boxed{f^*=p-q=2p-1}.
$$

Here $0.75-0.25=0.5$.

### 5. Interpret the result

Betting everything maximizes the expected wealth after one bet but loses everything at the first loss, so it is ruinous in the long run. Kelly betting balances growth against that risk. Betting more than half grows more slowly, and betting more than about $f=0.84$ makes the long-run growth rate negative, so the bankroll shrinks over time despite the favorable odds.

</details>
