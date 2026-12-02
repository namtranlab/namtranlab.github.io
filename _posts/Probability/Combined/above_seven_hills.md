# Above Seven Hills

## Question

Answer each of the following:

1. Find the smallest integer $n$ with $77n\ge700000$, that is, the smallest multiple of 77 that is at least 700000. Explain why no smaller multiple of 77 works.
2. Find the smallest multiple of 77 that is not less than 70000.

Assume $n$ is a positive integer.

**Variant (Old Mission):** In 2000 a Big Mac cost 89 cents. With a 20-dollar bill, you can buy $x$ Big Macs and have $y$ cents left over. Compute $xy$.

Asked at: Optiver, Old Mission.
Difficulty: Easy (part 1 easy, part 2 easy, new-firm variants easy).

## Hint

1. Divide the target by 77. What does the quotient tell you about which multiples lie below and above the target?
2. Do the division by hand: $77=7\times11$, so you can divide by 7 and then by 11, or use $77\times9=693$ to get started.
3. Round the quotient up, then check the multiple just below the target to show it falls short.
4. **Variants:** Twenty dollars is 2000 cents. Divide with remainder.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Smallest $n$ | Smallest multiple |
|---|---:|---:|
| 1. At least 700000 | $9091$ | $700007$ |
| 2. At least 70000 | $910$ | $70070$ |

### 1. Reduce to a division

The smallest multiple of 77 that is at least $T$ is $77\left\lceil\frac T{77}\right\rceil$: round the quotient up to the next whole number.

### 2. Divide 700000 by 77

Since $77\times9=693$, we get $77\times9000=693000$, leaving $700000-693000=7000$. Then $77\times90=6930$ leaves $70$, which is less than 77. So

$$
700000=77\times9090+70,\qquad\frac{700000}{77}\approx9090.9.
$$

### 3. Answer part 1

Rounding up gives $n=9091$ and

$$
77\times9091=699930+77=\boxed{700007}.
$$

No smaller multiple works: the one before it is $77\times9090=699930$, which is 70 short of 700000.

### 4. Answer part 2

Dividing by 10 in Step 2, $70000=77\times909+7$, since $77\times909=69993$. Rounding up gives $n=910$:

$$
77\times910=\boxed{70070}.
$$

The previous multiple, 69993, is 7 short.

### 5. Interpret the result

Both answers follow from the remainder: the target exceeds a multiple of 77 by the remainder $r$, so you need $77-r$ more to reach the next multiple. In part 1, $77-70=7$ gives 700007; in part 2, $77-7=70$ gives 70070. A quick check is that 700007 and 70070 are both divisible by 7 and by 11.

### 6. Variant: division with remainder

$2000=89\times22+42$, so $x=22$, $y=42$ and $xy=\boxed{924}$.

</details>
