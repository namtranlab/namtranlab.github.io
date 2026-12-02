# Sum Pair Puzzle

## Question

Five real numbers $a\le b\le c\le d\le e$, possibly repeated, have pairwise sums $5,11,11,13,13,14,16,19,22,22$. Find $a^2+b^2+c^2+d^2+e^2$.

Assume the ten listed sums are exactly the sums of the ten pairs.

Asked at: Five Rings.

Difficulty: Medium.

## Hint

1. Each number appears in 4 of the 10 pairs. What is $a+b+c+d+e$?
2. The smallest sums are $a+b$ and $a+c$; the largest are $d+e$ and $c+e$. Use them with the total to find $c$.
3. Find the rest, then check all ten sums.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Find the total

The ten sums add up to 146, and each number is counted 4 times, so $a+b+c+d+e=\frac{146}4=36.5$.

### 2. Find c

$a+b=5$ (the smallest sum) and $d+e=22$ (the largest), so $c=36.5-5-22=9.5$.

### 3. Find the others

$a+c=11$ gives $a=1.5$, so $b=3.5$. $c+e=22$ gives $e=12.5$, so $d=9.5$. The ten pairwise sums of $1.5,3.5,9.5,9.5,12.5$ match the list exactly.

### 4. Compute the answer

$$
1.5^2+3.5^2+9.5^2+9.5^2+12.5^2=2.25+12.25+90.25+90.25+156.25=\boxed{351.25}.
$$

</details>
