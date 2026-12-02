# Modular Arithmetic

## Question

Answer each of the following:

1. Find the smallest positive integer that leaves remainder $n$ when divided by $n+1$, for every $n$ from 1 to 9. (Two Sigma)
2. Find the remainder of $11^{2360}$ divided by 50. (Belvedere Trading)
3. Find $15^{2021}\bmod17$. (Belvedere Trading)
4. For how many integers $100\le k\le400$ is $k^k$ a perfect square? (Worldquant)
5. The integers $a$, $a+k$ and $a+2k$ have a prime product. Find $a^2+k^2$. (Belvedere Trading)
6. Find the smallest positive integer ending in 4 such that moving the 4 to the front multiplies the number by 4. (Worldquant)

Assume in part 5 that $k>0$, so the three integers increase.

Difficulty: Medium (part 1 easy, part 2 medium, part 3 medium, part 4 medium, part 5 medium, part 6 medium).

## Hint

1. **Remainder $n$ mod $n+1$:** that means the number plus 1 is divisible by every $n+1$.
2. **Powers mod $m$:** find a small power that equals 1 modulo $m$, then reduce the exponent.
3. **Perfect squares:** $k^k$ is a square if $k$ is even, or if $k$ itself is a square.
4. **Prime product:** two of the three factors must be $\pm1$. **Moving digits:** write the number as $10m+4$ and set up the equation.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. Remainders | $2519$ |
| 2. $11^{2360}\bmod50$ | $1$ |
| 3. $15^{2021}\bmod17$ | $2$ |
| 4. Square $k^k$ | $156$ |
| 5. $a^2+k^2$ | $13$ |
| 6. Ending in 4 | $102564$ |

### 1. Remainders

The number plus 1 is divisible by 2 to 10, so it is a multiple of $\operatorname{lcm}(2,\ldots,10)=2520$: the answer is $\boxed{2519}$.

### 2. A power mod 50

$11^5=161051\equiv1\pmod{50}$, and $2360$ is a multiple of 5, so $11^{2360}\equiv\boxed{1}$.

### 3. A power mod 17

$15\equiv-2$, and $2^8\equiv1\pmod{17}$. Since $2021=8\cdot252+5$, $15^{2021}\equiv-2^5=-32\equiv\boxed{2}$.

### 4. Square powers

$k^k$ is a square when $k$ is even (151 values from 100 to 400) or when $k$ is an odd square ($121,169,225,289,361$): $\boxed{156}$.

### 5. A prime product

For a prime product, two factors are $\pm1$ and the product is positive. With $k>0$, the only option is $-3,-1,1$, so $a=-3$, $k=2$ and $a^2+k^2=\boxed{13}$. (If $k<0$ were allowed, $1,-1,-3$ would give 5.)

### 6. Moving the last digit

For a number $10m+4$ where $m$ has $d$ digits, moving the 4 to the front gives $4\cdot10^d+m=4(10m+4)$, so $m=\frac{4\cdot10^d-16}{39}$. The smallest $d$ that makes this an integer is $d=5$, giving $m=10256$ and the number $\boxed{102564}$; indeed $410256=4\times102564$.

</details>
