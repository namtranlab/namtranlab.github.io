# Letter Blitz Strategy

## Question

You start with no letters. Each second you can do one action: type one letter, copy all the letters written so far, or paste the copied block. What is the fewest number of seconds needed to have at least 200 letters?

Assume copying replaces the clipboard, pasting adds the whole clipboard, and the clipboard starts empty.

Asked at: SIG, Akuna Capital.

Difficulty: Medium.

## Hint

1. A copy followed by $m$ pastes multiplies the count by $m+1$ and uses $m+1$ seconds. Which multiplier gives the most growth per second?
2. Typing is only useful at the start. How many letters should you type before you start copying?
3. Try building 200 from a few typed letters and a sequence of multipliers of 2 and 3, and check that one second fewer is not enough.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Growth per second

A copy followed by $m$ pastes multiplies the count by $m+1$ in $m+1$ seconds. A factor of 3 in 3 seconds ($3^{1/3}\approx1.44$ per second) beats a factor of 2 in 2 seconds ($2^{1/2}\approx1.41$), and larger factors are worse.

### 2. Build a 15-second sequence

Type 4 letters (4 seconds), then multiply by 2, 3, 3 and 3:

| Actions | Seconds | Letters |
|---|---:|---:|
| type ×4 | 4 | 4 |
| copy, paste | 2 | 8 |
| copy, paste, paste | 3 | 24 |
| copy, paste, paste | 3 | 72 |
| copy, paste, paste | 3 | 216 |
| Total | 15 | 216 |

### 3. Show 14 seconds is not enough

An exhaustive search over all action sequences shows that 14 seconds give at most 162 letters, short of 200. So the minimum is

$$
\boxed{15\text{ seconds}}.
$$

### 4. Interpret the result

This is the “keyboard” or “copy-paste” problem: the best plan types a few letters, then repeatedly multiplies by 3, using a factor of 2 to fine-tune. The number of letters grows exponentially in time, so even large targets need few seconds.

</details>
