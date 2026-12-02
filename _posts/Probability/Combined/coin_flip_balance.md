# Choosing Coin Biases

## Question

Alice and Bob each choose the probability of heads for their own coin, then both flip. If both show heads, Alice pays Bob 6. If both show tails, Alice pays Bob 4. Otherwise, Bob pays Alice 5. Alice must announce her probability $p_1$ before Bob chooses his $p_2$. Answer each of the following:

1. The set of $p_1$ for which Bob’s expected value is non-positive whatever he chooses is an interval $[a,b]$ with rational endpoints. Find $b-a$.
2. If $p_1=\frac34$, the values of $p_2$ that give Bob a positive expected return form an interval $(a,1]$. Find $a$.

Assume $p_1,p_2\in[0,1]$ and the flips are independent.

Asked at: Optiver.
Difficulty: Medium (part 1 medium, part 2 medium).

## Hint

1. Write Bob’s expected value $E_B(p_1,p_2)$ from the four outcomes.
2. For fixed $p_1$, $E_B$ is linear in $p_2$. Where does a linear function on $[0,1]$ reach its maximum?
3. **Part 1:** Require Bob’s value to be at most 0 at both $p_2=0$ and $p_2=1$, and solve for $p_1$.
4. **Part 2:** Substitute $p_1=\frac34$ and solve $E_B>0$ for $p_2$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Interval $\left[\frac49,\frac5{11}\right]$ | $b-a=\frac1{99}$ |
| 2. Bob profits for $p_2>a$ | $a=\frac{11}{24}$ |

### 1. Write Bob’s expected value

Bob gains 6 on HH and 4 on TT, and loses 5 on HT or TH:

$$
E_B=6p_1p_2+4(1-p_1)(1-p_2)-5\bigl[p_1(1-p_2)+(1-p_1)p_2\bigr].
$$

Collecting terms in $p_2$,

$$
E_B=(4-9p_1)+(20p_1-9)\,p_2.
$$

### 2. Find Bob’s best response

For fixed $p_1$, $E_B$ is linear in $p_2$, so Bob’s best value is at an endpoint:

$$
\max_{p_2}E_B=\max\bigl(4-9p_1,\ 11p_1-5\bigr),
$$

from $p_2=0$ and $p_2=1$.

### 3. Solve part 1

Bob cannot make a profit exactly when both endpoint values are at most 0:

$$
4-9p_1\le0\quad\text{and}\quad11p_1-5\le0\quad\Longleftrightarrow\quad\frac49\le p_1\le\frac5{11}.
$$

So $b-a=\frac5{11}-\frac49=\frac{45-44}{99}=\boxed{\frac1{99}}$.

### 4. Solve part 2

With $p_1=\frac34$,

$$
E_B=\left(4-\frac{27}4\right)+\left(15-9\right)p_2=-\frac{11}4+6p_2,
$$

which is positive when $p_2>\frac{11}{24}$. So $a=\boxed{\frac{11}{24}}$.

### 5. Interpret the result

Alice can protect herself only by choosing $p_1$ in a very narrow window around 0.45. Announcing $p_1=\frac34$ is far outside it, and Bob then profits by choosing any $p_2$ above $\frac{11}{24}$, most of all with $p_2=1$.

</details>
