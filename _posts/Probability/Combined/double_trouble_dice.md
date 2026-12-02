# Double Trouble Dice

## Question

You roll a fair six-sided die. You may keep the roll and win its value in dollars, or roll again. If you roll again and the two rolls total at least 7, you lose an amount equal to your first roll; if the total is less than 7, you win the total of both rolls. Under the best strategy, what is the expected payout?

Assume rolls are independent and the decision is made after seeing the first roll.

**Variant (Two Sigma):** Same game, but if you roll again and the total is less than 7, you earn only the **second** roll (if the total is 7 or more you still pay your first roll). What is the expected value under optimal play?

Asked at: Optiver, Two Sigma.
Difficulty: Medium (main question medium, new-firm variants medium).

## Hint

1. For a first roll $x$, which second rolls keep the total below 7?
2. Write the expected payout of rolling again given $x$, counting the winning totals and the losses.
3. Compare with keeping $x$ for each $x$, then average the better choice over the six first rolls.
4. **Variants:** Recompute the value of rolling again for each first roll when only the second roll is paid.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Value of rolling again

Given a first roll $x$, a second roll $y\le6-x$ pays $x+y$, and $y\ge7-x$ costs $x$. There are $x$ losing values of $y$, so

$$
R(x)=\frac16\left[\sum_{y=1}^{6-x}(x+y)-x\cdot x\right].
$$

### 2. Compare with keeping

| $x$ | Keep | Roll again $R(x)$ | Best |
|---:|---:|---:|---|
| 1 | 1 | $\frac{20-1}6=\frac{19}6\approx3.17$ | roll |
| 2 | 2 | $\frac{18-4}6=\frac73\approx2.33$ | roll |
| 3 | 3 | $\frac{15-9}6=1$ | keep |
| 4 | 4 | $\frac{11-16}6<0$ | keep |
| 5 | 5 | $\frac{6-25}6<0$ | keep |
| 6 | 6 | $-6$ | keep |

### 3. Calculate the expected payout

$$
\mathbb E=\frac16\left(\frac{19}6+\frac73+3+4+5+6\right)=\frac16\times\frac{141}6=\boxed{\frac{47}{12}\approx3.92}.
$$

### 4. Interpret the result

Rolling again is only worth it on a 1 or 2. A higher first roll both raises what you would give up and makes busting more likely, because more second rolls push the total to 7 or above. The option adds about 0.42 to the plain value of 3.5.

### 5. Variant: paid only the second roll

Rolling again after $x$ is worth $\frac16\left[\sum_{y=1}^{6-x}y-x\cdot x\right]$: $\frac73$ for $x=1$, $1$ for $x=2$, and negative for $x\ge3$. So roll again only on a 1:

$$
\mathbb E=\frac16\left(\frac73+2+3+4+5+6\right)=\boxed{\frac{67}{18}}\approx3.72.
$$

</details>
