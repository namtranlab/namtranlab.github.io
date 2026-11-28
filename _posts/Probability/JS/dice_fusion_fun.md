# Dice Fusion Fun

## Question

Answer each of the following:

1. You need to simulate a fair 15-sided die, but you only have two standard six-sided dice. How can you generate one of 15 equally likely outcomes?
2. You need a uniform random integer from 1 through 10 using only rolls of a fair six-sided die. Do it by mapping each roll to a binary digit, using several rolls to build a binary number, and accepting that number if it lies in a target range; otherwise repeat. Explain why every valid outcome is equally likely.

Assume all rolls are independent, and you may roll as many times as needed.

## Hint

1. **15-sided die:** Two dice give 36 equally likely ordered outcomes. Number them, and use only a multiple of 15 of them. What do you do with the rest?
2. **Alternative for part 1:** $15=3\times5$. Can one die produce a uniform choice from 3 values, and the other a uniform choice from 5 values?
3. **Binary digits:** Which property of a die roll is equally likely to be 0 or 1? How many binary digits are needed to cover 10 values?
4. **Rejection:** Show that, conditional on acceptance, every accepted value has the same probability. Then compute the expected number of rolls.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Method | Expected rolls |
|---|---|---:|
| 1 | Two dice, accept 30 of 36 outcomes | $\frac65$ pairs |
| 2 | Four parity bits, accept 10 of 16 values | $\frac{32}5=6.4$ |

### 1. Number the outcomes of two dice

Roll both dice and record the ordered pair $(a,b)$. Assign it the number

$$
n=6(a-1)+b,
$$

which runs through $1,2,\ldots,36$, each with probability $\frac1{36}$.

### 2. Accept 30 outcomes for the 15-sided die

If $n\le30$, output

$$
((n-1)\bmod15)+1.
$$

Each output value comes from exactly two of the numbers $1,\ldots,30$, for example $n=1$ and $n=16$ both give 1. If $n>30$, discard the roll and roll both dice again.

Given acceptance, each of the 30 numbers is equally likely, so each of the 15 outputs has probability $\frac2{30}=\frac1{15}$. An attempt succeeds with probability $\frac{30}{36}=\frac56$, so the expected number of attempts is $\frac65$.

**Alternative:** The first die gives a uniform choice from 3 values with no rejection, because $(a-1)\bmod3$ takes each value for exactly two faces. Roll the second die until it is not a 6 to get a uniform value from 1 through 5. Combining a choice of 3 and a choice of 5 gives 15 equally likely outcomes.

### 3. Build binary digits from die rolls

A roll is odd with probability $\frac36=\frac12$ and even with probability $\frac12$. Map odd to 0 and even to 1. Each roll then gives one fair, independent binary digit.

Ten values need 4 binary digits, since $2^3=8<10\le16=2^4$. Roll four times and read the bits as a number $B$ from 0 to 15. Each value of $B$ has probability $\frac1{16}$.

### 4. Accept or repeat

- If $0\le B\le9$, output $B+1$.
- If $10\le B\le15$, discard all four rolls and start again.

Given acceptance, each value from 0 to 9 has probability

$$
\frac{1/16}{10/16}=\frac1{10}.
$$

Attempts are independent, and each succeeds with probability $\frac{10}{16}$, so the process ends with probability 1. The final output is uniform on $\{1,\ldots,10\}$ regardless of how many attempts it takes.

### 5. Calculate the expected number of rolls

The number of attempts is geometric with success probability $\frac58$, so on average $\frac85$ attempts are needed, each using 4 rolls:

$$
\mathbb E[\text{rolls}]=4\times\frac85=\boxed{\frac{32}5=6.4}.
$$

### 6. A faster method (supplementary)

The binary method wastes information, because it uses only the parity of each roll. A more efficient method uses one roll for a single bit (odd or even) and a second roll, rerolled while it shows 6, for a value $j$ from 1 through 5. Output $5\times\text{bit}+j$. This is uniform on 1 through 10 and uses on average

$$
1+\frac65=2.2
$$

rolls, compared with 6.4 for the binary method.

</details>
