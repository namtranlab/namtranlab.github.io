# Triple Toss Trail

## Question

A fair coin is tossed 5 times. What is the probability of getting exactly 3 heads in a row at some point during the 5 tosses?

Assume the tosses are independent. “Exactly 3 heads in a row” means a run of exactly 3 heads, bounded by tails or by the start or end of the sequence. A run of 4 or 5 heads does not count. The answer for “at least 3 heads in a row” is also given.

**Variant (Transmarket Group):** A die is rolled 5 times. What is the probability of at least three 1s in a row?

Asked at: Jane Street, SIG, Transmarket Group, Old Mission.
Difficulty: Medium (main question easy, new-firm variants medium).

## Hint

1. There are $2^5=32$ equally likely sequences. Where can a run of exactly 3 heads start?
2. For each starting position, what must the tosses just before and just after the run be?
3. Fill in any remaining tosses freely and count. Check that no sequence is counted twice.
4. For “at least 3 in a row”, also count runs of 4 and 5 heads.
5. **Variants:** Treat “1” as success with probability $\frac16$, and place a run of at least 3 starting at position 1, 2 or 3 without double counting.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Reading | Favorable sequences | Probability |
|---|---:|---:|
| Run of exactly 3 heads | 5 | $\frac5{32}$ |
| Run of at least 3 heads | 8 | $\frac14$ |

### 1. Place a run of exactly 3 heads

A run of 3 heads occupies positions 1 through 3, 2 through 4, or 3 through 5. For it to be exactly 3 long, any toss directly before or after it must be tails.

- **Positions 1 through 3:** HHHT followed by either toss: HHHTH, HHHTT. That is 2 sequences.
- **Positions 2 through 4:** THHHT. That is 1 sequence.
- **Positions 3 through 5:** either toss, then THHH: HTHHH, TTHHH. That is 2 sequences.

Two separate runs of 3 would need at least $3+1+3=7$ tosses, so no sequence is counted twice. The total is 5.

### 2. Calculate the probability

$$
P(\text{a run of exactly 3 heads})=\boxed{\frac5{32}\approx15.63\%}.
$$

### 3. Count runs of at least 3 heads

A run of at least 3 heads adds the sequences with a run of 4 or 5:

$$
\text{HHHHT},\quad\text{THHHH},\quad\text{HHHHH}.
$$

That gives $5+3=8$ sequences, so

$$
P(\text{at least 3 heads in a row})=\frac8{32}=\boxed{\frac14}.
$$

### 4. Interpret the result

The two readings differ by the 3 sequences with longer runs. The word “exactly” matters, so it is worth stating which reading you use. In an interview, giving both answers shows that you noticed the ambiguity.

### 5. Variant: three 1s in a row on a die

Counting the 7,776 outcomes directly, 96 contain a run of at least three 1s, so

$$
P=\frac{96}{7776}=\boxed{\frac1{81}}.
$$

(By first run start: positions 1 to 3 give $\frac1{216}$; a run starting at 2 needs a non-1 first, $\frac56\cdot\frac1{216}$; starting at 3 needs a non-1 second, $\frac56\cdot\frac1{216}$, overlapping nothing. Total $\frac{1+\frac56+\frac56}{216}=\frac1{81}$.)

</details>
