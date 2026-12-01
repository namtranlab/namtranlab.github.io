# Dice Duel Balance

## Question

Alice rolls $m$ fair six-sided dice and Bob rolls $n$ fair eight-sided dice. Let $S_m$ be Alice’s total and $T_n$ Bob’s total. Find the product $m^*n^*$, where $m^*$ and $n^*$ are the smallest positive whole numbers such that $P(S_{m^*}<T_{n^*})=P(S_{m^*}>T_{n^*})$.

Assume all dice are independent, with faces numbered from 1.

Asked at: Optiver.
Difficulty: Hard.

## Hint

1. Each total has a symmetric distribution. About which value is $S_m$ symmetric? And $T_n$?
2. Consider $D=T_n-S_m$. About which value is it symmetric?
3. If that center is 0, the two probabilities are equal. If it is not 0, why must one probability be larger?
4. Solve for the smallest whole numbers that put the center at 0.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Find the centers of symmetry

A fair die numbered 1 to $k$ is symmetric about $\frac{k+1}2$, and so is a sum of such dice about the sum of the centers. So $S_m$ is symmetric about $3.5m$ and $T_n$ about $4.5n$, and $D=T_n-S_m$ is symmetric about

$$
c=4.5n-3.5m.
$$

### 2. Equal means give equal probabilities

If $c=0$, $D$ and $-D$ have the same distribution, so $P(D>0)=P(D<0)$, which is exactly the required condition.

### 3. Unequal means break the tie

If $c>0$, symmetry about $c$ gives $P(D<0)=P(D>2c)$. The event $D>2c$ is strictly smaller than $D>0$, because $D$ takes every integer value between its minimum and maximum, including values in $(0,2c]$. So $P(D<0)<P(D>0)$. The case $c<0$ is the mirror image. So the condition holds exactly when $c=0$.

### 4. Solve for the smallest dice counts

$$
4.5n=3.5m\quad\Longleftrightarrow\quad9n=7m.
$$

Since 7 and 9 share no factor, the smallest solution is $m^*=9$ and $n^*=7$, so

$$
m^*n^*=\boxed{63}.
$$

An exact computation over all $m\le9$ and $n\le7$ confirms that $(9,7)$ is the only pair in that range with equal probabilities.

### 5. Interpret the result

The condition sounds like a delicate balance between two complicated distributions, but symmetry reduces it to equal expected totals: 9 six-sided dice and 7 eight-sided dice both average 31.5.

</details>
