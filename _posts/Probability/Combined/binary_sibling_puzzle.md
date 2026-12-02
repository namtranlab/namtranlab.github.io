# Binary Sibling Puzzle

## Question

A family has two children. You are told that at least one of them is a girl. What is the probability that the other child is a boy?

Assume each child is a boy or a girl with probability $\frac12$, independently, and the information is “at least one is a girl”, without saying which child.

**Variant (Two Sigma):** Parents with at least one girl attend a meeting. Jane has two children. What is the probability that both are girls?

**Variant (Old Mission):** Two dice total 8. What is the probability that one of them shows a 6?

**Variant (Akuna Capital):** Three coins are tossed and at least one is heads. What is the probability of exactly two heads?

**Variant (Old Mission):** Five coins are tossed and exactly 3 are heads. What is the probability that the sequence is THHTH?

**Variant (Two Sigma):** Three dice are rolled and at least two show even numbers. What is the probability that the total is at most 7?

**Variant (Old Mission):** The time to eat a slice of pizza is uniform between 1 and 5 minutes. After 2 minutes the slice is not finished. What is the probability it is finished in the next minute?

Asked at: Optiver, Two Sigma, Old Mission, Akuna Capital.
Difficulty: Medium (main question easy, new-firm variants medium).

## Hint

1. List the equally likely gender combinations for an older and a younger child.
2. Which combinations are ruled out by the information?
3. Among those left, in how many is there a boy?
4. **Variants:** In every case, list or measure the outcomes that satisfy the condition, then find the fraction that also satisfies the question.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. List the possibilities

For (older, younger), the four equally likely cases are

$$
GG,\quad GB,\quad BG,\quad BB.
$$

### 2. Apply the information

“At least one is a girl” rules out only $BB$. Three equally likely cases remain: $GG$, $GB$, $BG$.

### 3. Calculate the probability

“The other child is a boy” means the family has one girl and one boy, which holds in $GB$ and $BG$:

$$
P=\boxed{\frac23}.
$$

### 4. Why the answer is not 1/2

The tempting answer, $\frac12$, would be right if you were told that a **specific** child is a girl, for example “the older child is a girl”. Then only $GG$ and $GB$ remain, and the other child is a boy with probability $\frac12$. “At least one” is weaker information: it does not identify which child, so the mixed families $GB$ and $BG$ both stay in play.

### 5. Variants: conditioning by counting

- **Both girls:** of GG, GB, BG, only GG: $\boxed{\frac13}$.
- **Sum 8:** $(2,6),(3,5),(4,4),(5,3),(6,2)$, two of which contain a 6: $\boxed{\frac25}$.
- **Exactly two heads:** 3 of the 7 sequences with a head: $\boxed{\frac37}$.
- **THHTH:** all $\binom53=10$ sequences with 3 heads are equally likely: $\boxed{\frac1{10}}$.
- **Three dice:** 108 outcomes have at least two even dice, and 13 of them total 7 or less: $\boxed{\frac{13}{108}}$.
- **Pizza:** given more than 2 minutes, the time is uniform on $(2,5)$, so finishing by 3 has probability $\boxed{\frac13}$.

</details>
