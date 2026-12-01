# Target Tower Takedown

## Question

An archer faces 4 columns of identical targets stacked vertically, with 2, 3, 3 and 4 targets. Each shot, the archer picks a column that still has targets and hits its lowest remaining target. In how many different orders can the archer hit all the targets?

Assume every shot hits, and orders differ in which column is chosen at each shot.

Asked at: Optiver.
Difficulty: Easy.

## Hint

1. Within a column, is the order of its targets free or forced?
2. So an order of shots is determined by which column is chosen at each of the 12 shots. How many times is each column chosen?
3. Count arrangements of a word with repeated letters.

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

</details>
