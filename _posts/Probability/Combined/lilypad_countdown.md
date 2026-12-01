# Lilypad Countdown

## Question

A pond starts with one lilypad at time $t=0$. The number of lilypads doubles every minute: 2 at $t=1$, 4 at $t=2$, 8 at $t=3$, and so on. At $t=60$ the pond is completely covered. What fraction of the pond is still uncovered at $t=58$?

Assume each lilypad covers the same area, so the covered area doubles every minute.

Asked at: Citadel.
Difficulty: Easy.

## Hint

1. Work backward from $t=60$. What fraction is covered one minute earlier?
2. Go back one more minute.
3. Subtract the covered fraction from 1.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Work backward

The coverage doubles each minute, so going back one minute halves it:

| Time | Fraction covered |
|---:|---:|
| 60 | 1 |
| 59 | $\frac12$ |
| 58 | $\frac14$ |

### 2. Calculate the uncovered fraction

$$
1-\frac14=\boxed{\frac34}.
$$

### 3. Interpret the result

Two minutes before the pond is full, three quarters of it is still open water. Exponential growth does most of its visible work at the very end: after 58 of the 60 minutes, only a quarter of the pond is covered. The tempting shortcut of scaling linearly in time (58 of 60 minutes, so about 97% covered) is badly wrong.

</details>
