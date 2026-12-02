# Option Arbitrage

## Question

Answer each of the following, assuming zero interest unless stated:

1. Calls on the same stock and expiry cost 4 at strike 1000, 3.5 at strike 1010 and 2.75 at strike 1020. Find the arbitrage and the guaranteed profit. (Transmarket Group)
2. A stock costs 10, and a call and a put with strike 4 cost 4 and 3. Bonds paying 1 at expiry are available. Give an arbitrage as “# stock + # call + # put + # bonds”. (Goldman Sachs)
3. Under Black-Scholes, what is the value of an at-the-money call with expiry 1000 years on a stock priced 190? (Akuna Capital)

Assume options are European, you can buy or sell any quantity, and there are no transaction costs.

Difficulty: Hard (part 1 hard, part 2 hard, part 3 medium).

## Hint

1. **Butterfly:** Call prices must be convex in the strike. Check $C(1000)+C(1020)\ge2C(1010)$.
2. **Put-call parity:** With zero rates, $C-P=S-K$. Which side is too cheap?
3. **Long-dated call:** As $T\to\infty$, what happens to $N(d_1)$ and $N(d_2)$ in the Black-Scholes formula?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---|
| 1. Butterfly arbitrage | buy the 1000 and 1020 calls, sell two 1010 calls; profit $0.25$ |
| 2. Parity arbitrage | $-1$ stock $+1$ call $-1$ put $+4$ bonds; profit $5$ |
| 3. 1000-year call | $\approx190$ |

### 1. The butterfly

A long butterfly (long 1000 and 1020, short two 1010) pays at least 0 at expiry. Its cost is $4+2.75-2\times3.5=-0.25$: you are **paid** 0.25 to hold it. So the guaranteed profit is $\boxed{0.25}$ per share, more if the stock ends between 1000 and 1020.

### 2. Put-call parity

Parity requires $C-P=S-K=6$, but $C-P=1$: the call is too cheap relative to the put. Buy the call, sell the put, short the stock and buy 4 bonds. Cash today: $-4+3+10-4=+5$. At expiry: the call minus the put is worth $S-4$, the short stock costs $S$, and the bonds pay 4, totaling 0. So

$$
\boxed{-1\text{ stock}+1\text{ call}-1\text{ put}+4\text{ bonds}},\qquad\text{profit }5.
$$

### 3. The 1000-year call

In $C=S\,N(d_1)-Ke^{-rT}N(d_2)$, as $T\to\infty$ with $\sigma>0$, $d_1\to\infty$ and $d_2\to-\infty$ (or $Ke^{-rT}\to0$ when $r>0$). So $C\to S$:

$$
C\approx\boxed{190}.
$$

A call can never be worth more than the stock, and over a very long horizon the strike becomes irrelevant.

</details>
