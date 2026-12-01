# Optimal Die Strategy

## Question

You have a 100-sided die where the number on the top face represents the dollar amount you win. You may reroll as many times as you want, but each additional roll costs one dollar. What strategy maximizes your net winnings?

Assume the die is fair, numbered 1 through 100, successive rolls are independent, and the first roll is free. The objective is to maximize expected net winnings.

Asked at: Jane Street.
Difficulty: Hard.

## Hint

1. After observing a roll, compare keeping its value with the expected future net payoff from paying to reroll.
2. Previous costs are already incurred under either choice, so they do not affect the decision.
3. Consider a cutoff strategy: keep the first result that is at least $k$. Find the probability that a roll is acceptable and the average accepted result.
4. Let $R$ be the expected number of additional paid rerolls just before a free or already-paid roll. Condition on whether the upcoming result is acceptable to obtain an equation for $R$.
5. Subtract expected reroll costs from expected final payout, then compare neighboring cutoffs to find the best one.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

The optimal strategy is

$$
\boxed{\text{Keep 87 or higher; reroll 86 or lower.}}
$$

The maximum expected net winnings for the whole game are approximately **$87.36**. This is an average, not a guaranteed payout.

### 1. Compare stopping with continuing

Let $V$ be the **expected future net payoff just before a free or already-paid roll**, assuming optimal decisions afterward.

It includes the eventual payout minus additional costs you will incur. It excludes costs already paid.

After observing a roll $x$:

| Decision | Expected future net payoff |
|---|---:|
| Stop | $x$ |
| Pay one dollar to reroll, then play optimally | $V-1$ |

Rerolling returns you to the same situation, regardless of the current result. Therefore, the optimal strategy uses a cutoff:

$$
\boxed{\text{Stop if }x\ge V-1;\text{ otherwise reroll}.}
$$

If the two values are equal, either choice is optimal.

### 2. Why previous costs do not affect the decision

Suppose you have already spent $c$ dollars. Your expected net winnings for the entire game are:

| Choice | Expected net winnings including previous costs |
|---|---:|
| Stop | $x-c$ |
| Continue | $V-1-c$ |

The same previous cost $c$ is subtracted under both choices, so comparing them is equivalent to comparing $x$ with $V-1$.

Previous costs still affect total winnings, but they do not affect which action is better now. The relevant quantity is **expected future net payoff**: expected future payout minus expected additional costs.

### 3. Evaluate a strategy that keeps k or higher

Suppose we keep the first result in

$$
k,k+1,\ldots,100.
$$

There are $101-k$ acceptable results, so the probability of accepting any roll is

$$
p=\frac{101-k}{100}.
$$

For example, a cutoff of 87 accepts 14 numbers: 87 through 100.

### 4. Expected final payout

Every acceptable number is equally likely to be the final number kept. Its average is

$$
\boxed{\mathbb E[\text{final payout}]=\frac{k+100}{2}}.
$$

With cutoff 87, the average final payout is $(87+100)/2=93.5$, before subtracting fees.

### 5. Expected additional reroll costs

Let $R$ be the expected number of **additional paid rerolls**, measured just before a free or already-paid roll.

| Upcoming result | Probability | Additional paid rerolls |
|---|---:|---|
| Acceptable | $p$ | 0 |
| Unacceptable | $1-p$ | Pay for one reroll, then expect another $R$ |

If the result is unacceptable, you pay for one new roll. You are then back in the same situation: about to receive an already-paid roll and using the same cutoff.

Therefore,

$$
\boxed{R=p\cdot0+(1-p)(1+R)}.
$$

The 1 counts the payment made after rejecting the upcoming result. The $R$ on the right counts expected further payments afterward. It is the same expected value because future rolls are independent and the strategy has not changed.

Solving,

$$
\begin{aligned}
R&=(1-p)+(1-p)R,\\
pR&=1-p,\\
R&=\frac{1-p}{p}.
\end{aligned}
$$

Substituting $p=(101-k)/100$ gives

$$
\boxed{R=\frac{k-1}{101-k}}.
$$

Each reroll costs one dollar, so this is also the expected additional cost in dollars.

**Does R depend on previous rolls?** Not at the specified moment just before a free or already-paid roll. If you already paid for five rerolls, the expected additional cost is still $R$, while expected total cost is $5+R$. Past rolls do not change the next roll’s distribution.

For example, if $p=1/2$, then

$$
R=\frac12(0)+\frac12(1+R),
$$

which gives $R=1$. Whether you previously paid 0, 5, or 20 dollars, the expected additional cost from this point is one dollar. Expected total costs would be 1, 6, or 21 dollars, respectively.

### 6. Expected net winnings under cutoff k

Before the free first roll, no past costs exist. Expected future net payoff is therefore also expected net winnings for the whole game:

$$
\boxed{
V_k=
\underbrace{\frac{k+100}{2}}_{\text{expected final payout}}
-\underbrace{\frac{k-1}{101-k}}_{\text{expected reroll costs}}.
}
$$

A higher cutoff increases the average payout, but also increases the cost of waiting for an acceptable result.

This is an expectation, not the actual result of an individual game. Actual net winnings equal the final payout minus the actual fees paid.

### 7. Find the best cutoff by hand

Let

$$
m=101-k
$$

be the number of acceptable results. Then $k=101-m$, and

$$
\begin{aligned}
V(m)
&=\frac{201-m}{2}-\frac{100-m}{m}\\
&=\boxed{101.5-\frac m2-\frac{100}{m}}.
\end{aligned}
$$

Compare accepting $m+1$ results with accepting $m$:

$$
\begin{aligned}
V(m+1)-V(m)
&=-\frac12+\frac{100}{m}-\frac{100}{m+1}\\
&=\boxed{-\frac12+\frac{100}{m(m+1)}}.
\end{aligned}
$$

Increasing the number of acceptable results helps when $m(m+1)<200$ and hurts when $m(m+1)>200$.

Since

$$
13\cdot14=182<200,
$$

moving from 13 acceptable results to 14 improves the value. But

$$
14\cdot15=210>200,
$$

moving from 14 acceptable results to 15 reduces it.

Because $m(m+1)$ increases with $m$, the value increases up to $m=14$ and decreases afterward. The best choice is therefore

$$
m=14,\qquad k=101-14=\boxed{87}.
$$

### 8. Calculate the value and verify the decision

With cutoff 87,

$$
\mathbb E[\text{final payout}]=\frac{87+100}{2}=93.5,
$$

$$
\mathbb E[\text{reroll costs}]=\frac{86}{14}\approx6.142857.
$$

Thus,

$$
V=93.5-\frac{86}{14}
=\frac{1223}{14}
\approx87.357143.
$$

After seeing a result, paying to reroll has expected future net payoff

$$
V-1=\frac{1209}{14}\approx86.357143.
$$

- A roll of 86 or less is worth replacing.
- A roll of 87 or more is worth keeping.

The optimal strategy is to **keep the first roll of 87 or higher**, yielding expected net winnings of approximately **$87.36**. Actual winnings vary from game to game.

</details>
