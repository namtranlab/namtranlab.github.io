# Doubling Lilypads

## Question

A pond starts with one lilypad at time $t=0$. The number of lilypads doubles every minute: 2 at $t=1$, 4 at $t=2$, 8 at $t=3$, and so on. At $t=60$ the pond is completely covered. What fraction of the pond is still uncovered at $t=58$?

Assume each lilypad covers the same area, so the covered area doubles every minute.

**Variant (SIG):** A single lily pad doubles in size every day and covers a pond in 10 days. If the pond starts with 8 such lily pads instead, how many days does it take to cover it?

Asked at: Citadel, SIG.
Difficulty: Easy (main question easy, SIG variant easy).

## Hint

1. Work backward from $t=60$. What fraction is covered one minute earlier?
2. Go back one more minute.
3. Subtract the covered fraction from 1.
4. **Variant:** 8 pads are $2^3$ times one pad. How many doublings does that save?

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

### 4. Variant: starting with 8 pads

Starting with $8=2^3$ pads is the same as starting 3 doublings ahead, so the pond is covered after

$$
10-3=\boxed{7}\text{ days}.
$$

</details>
