# Rejection Sampling Tricks

## Question

Answer each of the following:

1. Using two standard six-sided dice, how can you generate one of 15 equally likely outcomes? (Jane Street)
2. Using only a fair six-sided die, generate a uniform integer from 1 to 10 by turning rolls into binary digits, accepting the number if it is in range and otherwise repeating. Why is every outcome equally likely, and how many rolls does it take on average? (Jane Street)
3. To simulate an event of probability $\frac13$, toss a fair coin twice: HH means the event happens, HT or TH means it does not, and TT means start over. What is the expected number of tosses? (Optiver, Akuna Capital, Goldman Sachs, Worldquant)

Assume all rolls and tosses are independent, and you may repeat as often as needed.

**Variant (Akuna Capital):** Using only fair coin flips, how can you simulate an event with probability $\frac25$?

**Variant (Akuna Capital):** How can you generate a uniformly random point inside an equilateral triangle without rejection sampling?

**Variant (Squarepoint Capital):** Numbers 1 to 100 arrive one at a time in random order. After each one, a stored value $X$ must be uniformly distributed over the numbers seen so far. Give an algorithm and prove it works.

Difficulty: Medium (part 1 medium, part 2 medium, part 3 easy, new-firm variants medium).

## Hint

1. **Rejection:** Generate a uniform choice from a convenient larger set, keep it only if it falls in a set whose size is a multiple of what you need, and otherwise start again.
2. **Uniformity:** Given acceptance, every accepted value has the same probability. Why?
3. **Bits from a die:** Which property of a roll is a fair 0 or 1? How many bits cover 10 values?
4. **Cost:** The number of attempts is geometric. Multiply its mean by the cost of one attempt.
5. **Variants:** For $\frac25$, find a uniform choice among a set whose size is a multiple of 5. For the triangle, start from a parallelogram. For the stream, decide whether the $n$th number replaces the stored one.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Method | Expected cost |
|---|---|---:|
| 1. 15 outcomes from two dice | accept 30 of 36 outcomes | $\frac65$ attempts |
| 2. 1 to 10 from parity bits | accept 10 of 16 values | $6.4$ rolls |
| 3. Probability $\frac13$ from coins | accept 3 of 4 outcomes | $\frac83$ tosses |

### 1. Why rejection sampling is exact

Each attempt produces a uniform outcome from a set $S$. Keep it if it is in a subset $A$, otherwise retry. Given acceptance, each element of $A$ has probability $\frac{1/|S|}{|A|/|S|}=\frac1{|A|}$, so the result is uniform on $A$, however many attempts it takes. The number of attempts is geometric with mean $\frac{|S|}{|A|}$.

### 2. Fifteen outcomes from two dice

Number the 36 ordered outcomes $1,\ldots,36$. If the number $m\le30$, output $((m-1)\bmod15)+1$; each output then comes from exactly 2 of the 30 accepted numbers. Otherwise roll again. An attempt succeeds with probability $\frac56$, so it takes $\frac65$ attempts on average. (Alternatively, one die gives a uniform choice of 3 by its value mod 3, and the other, rerolled on a 6, gives a uniform choice of 5.)

### 3. One to ten from parity bits

Each roll is odd or even with probability $\frac12$, which is one fair bit. Four bits give a uniform number $B$ from 0 to 15. Output $B+1$ if $B\le9$, otherwise start again. Each attempt uses 4 rolls and succeeds with probability $\frac{10}{16}$:

$$
\mathbb E[\text{rolls}]=4\times\frac{16}{10}=\boxed{6.4}.
$$

A more efficient method uses one roll for a single bit and a second roll, repeated on a 6, for a value 1 to 5, which averages only 2.2 rolls.

### 4. Probability one third from a coin

Two tosses decide unless they show TT, so a round succeeds with probability $\frac34$, and given success, HH has probability $\frac13$:

$$
\mathbb E[\text{tosses}]=2\times\frac43=\boxed{\frac83}.
$$

### 5. Interpret the result

Rejection sampling buys exact probabilities with extra randomness. The waste is the rejected fraction, so good methods accept as large a share of each attempt as possible, and use as much of each roll’s information as possible.

### 6. Variants: three more sampling tricks

**Probability $\frac25$.** Flip 3 coins for 8 equally likely outcomes. Call 2 of them “yes”, 3 “no”, and flip again on the other 3. Given a decision, $P(\text{yes})=\frac25$.

**Point in a triangle.** With vertices $A$, $B$, $C$, draw $u,v$ uniform on $(0,1)$. If $u+v>1$, replace them by $1-u$ and $1-v$; this folds the parallelogram onto the triangle, keeping the density uniform. Output $A+u(B-A)+v(C-A)$.

**Reservoir sampling.** Store the first number. When the $n$th number arrives, replace the stored value with probability $\frac1n$. By induction, before step $n$ each earlier number is stored with probability $\frac1{n-1}$; it survives step $n$ with probability $1-\frac1n$, giving $\frac1{n-1}\cdot\frac{n-1}n=\frac1n$, and the new number is stored with probability $\frac1n$ too.

</details>
