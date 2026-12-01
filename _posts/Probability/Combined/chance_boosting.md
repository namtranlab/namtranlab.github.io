# Chance Boosting

## Question

A uniform random number on $(0,1)$ is generated for free. You may then generate more uniform numbers, as many as you like, paying 0.02 for each extra number, and you may decide after seeing all previous values. Your reward is the largest number generated. What is the expected reward under the best strategy?

Assume draws are independent, and “best” means maximizing the reward minus the costs paid. Both the expected largest number and the expected net value are given.

Asked at: Optiver.
Difficulty: Hard.

## Hint

1. If your current best is $m$, what is the expected gain from one more draw, ignoring cost? Write it as an integral.
2. Draw again when that gain exceeds 0.02. Find the threshold $t$ at which they are equal.
3. Why is it optimal to use the same threshold at every step?
4. Under the threshold rule, find the expected final maximum and the expected number of paid draws.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Quantity | Value |
|---|---:|
| Optimal rule | stop once the maximum is at least $0.8$ |
| Expected largest number | $0.90$ |
| Expected net value (after costs) | $0.82$ |

### 1. Find the gain from one more draw

With current maximum $m$, a new draw $U$ improves it by $(U-m)^+$:

$$
\mathbb E[(U-m)^+]=\int_m^1(u-m)\,du=\frac{(1-m)^2}2.
$$

### 2. Find the threshold

Draw again when $\frac{(1-m)^2}2>0.02$, that is, $(1-m)^2>0.04$, or $m<0.8$. So the threshold is

$$
t=1-\sqrt{2\times0.02}=0.8.
$$

### 3. Why one threshold is optimal

Each extra draw costs the same and the future draws look the same, so the comparison in Step 2 does not change over time. Once $m\ge0.8$, any further draw has an expected gain of at most 0.02, so stopping is optimal; below 0.8, drawing again is strictly worthwhile. This one-step look-ahead rule is optimal because the maximum never decreases.

### 4. Find the expected largest number

The game ends with the first value above 0.8 (or the free first draw if it is already above 0.8). That value is uniform on $(0.8,1)$, so

$$
\mathbb E[\text{largest number}]=\boxed{0.9}.
$$

### 5. Find the expected net value

The first draw is below 0.8 with probability 0.8, and then each paid draw succeeds with probability 0.2, so on average $0.8\times5=4$ paid draws cost $4\times0.02=0.08$:

$$
\mathbb E[\text{net}]=0.9-0.08=\boxed{0.82}.
$$

Equivalently, the value is $\mathbb E[\max(U,0.8)]=0.64+0.18=0.82$. A simulation with 200,000 games gives 0.900 and 0.820.

### 6. Interpret the result

The threshold equals the net value of the game: at 0.8 you are exactly indifferent between stopping and paying to continue. This “reservation value” idea appears throughout optimal stopping and search problems.

</details>
