# Biased Flip Picks

## Question

A group includes 98 unbiased coins, one coin with heads on both sides, and another coin with tails on both sides. A coin is picked randomly and tossed once, landing on a head. What is the chance that the tossed coin is the one with two heads?

## Hint

1. Let $D$ mean the two-headed coin was selected, and $H$ mean the toss landed on heads. We want $P(D\mid H)$.
2. Find the probability of selecting the two-headed coin and observing heads.
3. Find the total probability of observing heads by considering each type of coin: fair, two-headed, and two-tailed.
4. Use conditional probability:

$$
P(D\mid H)=\frac{P(D\cap H)}{P(H)}.
$$

Observing heads rules out the two-tailed coin, but it does not make all remaining coins equally likely. Compare how likely each type is to produce heads.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Define the events

Let $D$ mean we selected the two-headed coin, and $H$ mean we observed heads.

Each of the 100 coins is equally likely to be selected. However, after observing heads, their probabilities change: the two-headed coin always produces heads, while each fair coin produces heads only half the time.

### 2. Find the probability of selecting the two-headed coin and getting heads

The probability of selecting the two-headed coin is $1/100$. Given that selection, heads is certain. Thus,

$$
P(D\cap H)=P(D)P(H\mid D)=\frac1{100}\times1=\frac1{100}.
$$

### 3. Find the total probability of heads

Consider the three possible types of coin:

| Coin type | Probability of selecting this type | Probability of heads given this type |
|---|---:|---:|
| Fair | $98/100$ | $1/2$ |
| Two-headed | $1/100$ | $1$ |
| Two-tailed | $1/100$ | $0$ |

Multiply within each row, then add:

$$
P(H)=\frac{98}{100}\times\frac12+\frac1{100}\times1+\frac1{100}\times0
=\frac{49}{100}+\frac1{100}
=\frac12.
$$

### 4. Condition on observing heads

We now restrict attention to outcomes where heads appears. The fraction of those outcomes that involve the two-headed coin is

$$
P(D\mid H)=\frac{P(D\cap H)}{P(H)}
=\frac{1/100}{1/2}
=\boxed{\frac1{50}=2\%}.
$$

### 5. An intuitive way to count

Imagine labeling the two sides of every coin so they are distinguishable, even when both show the same symbol. Selecting a coin uniformly and observing a random side gives 200 equally likely side outcomes.

- The 98 fair coins contribute 98 heads sides.
- The two-headed coin contributes 2 heads sides.
- The two-tailed coin contributes no heads sides.

There are therefore 100 heads sides in total, of which 2 belong to the two-headed coin. Given that we observed heads, the desired probability is $2/100=1/50$.

### Why the answer is not 1/99

Heads rules out the two-tailed coin, leaving 99 possible coins. But those coins are not equally likely after the observation. The two-headed coin is twice as likely to produce heads as any individual fair coin, so it receives twice the conditional probability of each fair coin.

</details>
