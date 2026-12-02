# Auction Gamble

## Question

A painting’s value is uniformly distributed between 0 and 100,000, and you do not know it. You make one offer. If your offer is higher than the value, you buy the painting at your offer and sell it to a museum for 1.5 times its value. Otherwise nothing happens. What offer maximizes your expected profit? If no offer can make a profit, offer 0.

Assume the value is uniform on $[0,100000]$ and independent of your offer.

Asked at: SIG.

Difficulty: Medium.

## Hint

1. Scale the value to be uniform on $[0,1]$ and let $b$ be your offer. When do you buy, and what is your profit then?
2. Given that your offer is accepted, what is the expected value of the painting?
3. Write the expected profit as a function of $b$. Is it ever positive?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Set up the profit

Scale so the value $V$ is uniform on $[0,1]$, and offer $b$. You buy exactly when $V<b$, paying $b$ and receiving $1.5V$.

### 2. Condition on winning

Given $V<b$, the value is uniform on $[0,b]$, with mean $\frac b2$. So a winning deal is worth on average

$$
1.5\times\frac b2-b=-\frac b4.
$$

### 3. Calculate the expected profit

$$
\mathbb E[\text{profit}]=P(V<b)\left(-\frac b4\right)=-\frac{b^2}4<0\quad\text{for every }b>0.
$$

So the best offer is

$$
\boxed{0}.
$$

### 4. Interpret the result

This is the winner’s curse. Your offer is accepted only when the painting is worth less than your offer, on average half of it. A 50% markup cannot cover paying twice the average value of the paintings you actually win. The museum premium would have to be more than 2 times the value for bidding to pay.

</details>
