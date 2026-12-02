# Target Shooting Orders

## Question

An archer faces 4 columns of identical targets stacked vertically, with 2, 3, 3 and 4 targets. Each shot, the archer picks a column that still has targets and hits its lowest remaining target. In how many different orders can the archer hit all the targets?

Assume every shot hits, and orders differ in which column is chosen at each shot.

**Variant (IMC):** In how many distinct ways can 3 red, 7 blue and 9 green balls be arranged in a row?

**Variant (Old Mission):** How many arrangements of the letters of MISSISSIPPI are palindromes?

Asked at: Optiver, IMC, Old Mission.
Difficulty: Medium (main question easy, new-firm variants medium).

## Hint

1. Within a column, is the order of its targets free or forced?
2. So an order of shots is determined by which column is chosen at each of the 12 shots. How many times is each column chosen?
3. Count arrangements of a word with repeated letters.
4. **Variants:** Arrangements of repeated letters are multinomial coefficients. For a palindrome, only the first half is free; which letter must sit in the middle?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Reduce to choosing columns

Each column must be hit from the bottom up, so the order within a column is forced. A complete sequence is determined by the column chosen at each of the 12 shots.

### 2. Count the arrangements

Label the columns $W$, $X$, $Y$, $Z$. A sequence is an arrangement of the letters $WWXXXYYYZZZZ$: 2, 3, 3 and 4 copies. The number of distinct arrangements is the multinomial coefficient

$$
\frac{12!}{2!\,3!\,3!\,4!}=\frac{479001600}{2\times6\times6\times24}=\boxed{277200}.
$$

### 3. Interpret the result

Forced orders inside each column turn a sequencing problem into a counting-letters problem. The answer is the same as the number of ways to interleave four fixed sequences of lengths 2, 3, 3 and 4.

### 4. Variants: more multinomial counts

**Balls.** $\dfrac{19!}{3!\,7!\,9!}=\boxed{11085360}$.

**Palindromes.** MISSISSIPPI has one M, four I, four S and two P. In a palindrome of length 11, every letter except the middle one is paired with its mirror image, so the letter with an odd count, M, sits in the middle. The first 5 positions then hold two I, two S and one P in any order:

$$
\frac{5!}{2!\,2!\,1!}=\boxed{30}.
$$

</details>
