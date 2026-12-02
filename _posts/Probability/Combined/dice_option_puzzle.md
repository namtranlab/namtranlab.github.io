# Dice Option Puzzle

## Question

The underlying is the product $P$ of two fair six-sided dice. Answer each of the following:

1. What is the fair value of a put option with strike 4?
2. You make a market 2 units wide around the fair value of the call option with strike 19. What is the sum of your bid and ask? (For example, a market of 5 @ 7 gives 12.)
3. A fair 12-sided die shows the numbers 1 through 12. What is the fair value of a call option with strike 12 on the number rolled?

Assume a call with strike $K$ pays $\max(P-K,0)$, a put pays $\max(K-P,0)$, and fair value means expected payoff. In part 3 the source lists the faces as “1, 3, …, 12”, read here as 1 through 12.

**Variant (SIG, Old Mission):** An oil company’s shares will be worth 100 if a well succeeds (probability 30%) and 20 if it fails. You hold an option to buy the shares for 50 tomorrow, after the result is known. What is the option worth?

Asked at: Optiver, SIG, Old Mission, Transmarket Group.
Difficulty: Medium (part 1 easy, part 2 medium, part 3 easy, SIG variant easy).

## Hint

1. **Put:** The put pays only when the product is below 4. List those outcomes and their payoffs.
2. **Call:** The call pays only when the product is above 19. List the products 20, 24, 25, 30 and 36 with their counts.
3. **Market:** A market of width 2 centered on fair value $V$ is $(V-1)$ @ $(V+1)$. What is the sum?
4. **12-sided die:** Can the payoff ever be positive?
5. **Variant:** The option is a call with strike 50. In which outcome would you exercise it?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Put, strike 4 | $\frac14=0.25$ |
| 2. Bid + ask for the 19 call | $\frac{19}6\approx3.17$ |
| 3. 12-sided die, call strike 12 | $0$ |

### 1. Value the put

The product is below 4 only for:

| Product | Outcomes | Payoff each | Total |
|---:|---:|---:|---:|
| 1 | 1 | 3 | 3 |
| 2 | 2 | 2 | 4 |
| 3 | 2 | 1 | 2 |

$$
\text{Put}(4)=\frac{9}{36}=\boxed{\frac14}.
$$

### 2. Value the 19 call

| Product | Outcomes | Payoff each | Total |
|---:|---:|---:|---:|
| 20 | 2 | 1 | 2 |
| 24 | 2 | 5 | 10 |
| 25 | 1 | 6 | 6 |
| 30 | 2 | 11 | 22 |
| 36 | 1 | 17 | 17 |

$$
\text{Call}(19)=\frac{57}{36}=\frac{19}{12}\approx1.58.
$$

### 3. Make the market

A 2-unit-wide market centered on $\frac{19}{12}$ is about $0.58$ @ $2.58$. The sum of bid and ask is twice the fair value:

$$
2\times\frac{19}{12}=\boxed{\frac{19}6\approx3.17}.
$$

### 4. Value the 12-sided call

The die never exceeds 12, so a call with strike 12 never pays:

$$
\text{Call}(12)=\boxed{0}.
$$

If the option were a put instead, it would be worth $12-6.5=5.5$.

### 5. Interpret the result

Option values on a discrete underlying are just expected payoffs over the outcomes in the money. Deep out-of-the-money options, such as the 4 put and the 19 call on a product averaging 12.25, are cheap because only a few outcomes pay.

### 6. Variant: a call on an oil well

You exercise only if the well succeeds, gaining $100-50$:

$$
\text{Call}(50)=0.3\times50+0.7\times0=\boxed{15},
$$

ignoring interest.

</details>
