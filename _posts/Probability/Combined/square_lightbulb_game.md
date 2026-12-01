# Square Lightbulb Game

## Question

Four lightbulbs sit at the corners A, B, C, D of a square, and all start on. A player walks around the square clockwise, A to B to C to D to A, and so on, starting at A. On each step, if the bulb being left is on, the player toggles the bulb at the next corner; if it is off, nothing changes. After 4 steps the bulbs are A on, B off, C on, D off. What is the configuration after the 1000th step? Solve it by hand.

Assume step 1 moves from A to B.

Asked at: Optiver.
Difficulty: Medium.

## Hint

1. Write “on” as 1 and “off” as 0. Toggling the next bulb when the current one is on is the same as replacing the next bulb by its sum with the current one, mod 2.
2. Group the steps into laps of 4 steps. The configuration after each lap is a fixed function of the configuration before it.
3. Track the configuration lap by lap until it returns to all on.
4. 1000 steps is 250 laps. Reduce 250 modulo the cycle length.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Rewrite the rule

With 1 for on and 0 for off, a step from corner $X$ to the next corner $Y$ does

$$
Y\leftarrow Y+X\pmod 2.
$$

If $X=0$ nothing changes, and if $X=1$ the bulb $Y$ flips.

### 2. Work lap by lap

One lap is 4 steps, updating B, C, D and then A in turn. Applying the rule to (A, B, C, D):

| Lap | A | B | C | D |
|---:|---|---|---|---|
| 0 | on | on | on | on |
| 1 | on | off | on | off |
| 2 | on | on | off | off |
| 3 | on | off | off | off |
| 4 | off | on | on | on |
| 5 | on | on | off | on |
| 6 | off | off | off | on |
| 7 | on | off | off | on |
| 8 | on | on | on | off |
| 9 | off | off | on | on |
| 10 | off | off | on | off |
| 11 | on | off | on | on |
| 12 | off | on | off | on |
| 13 | off | on | on | off |
| 14 | off | on | off | off |
| 15 | on | on | on | on |

Lap 1 matches the given configuration after 4 steps.

### 3. Find the cycle

After 15 laps (60 steps) all bulbs are on again, so the pattern repeats every 15 laps.

### 4. Reduce 1000 steps

1000 steps is exactly 250 laps, and $250=16\times15+10$. So the configuration after step 1000 equals the one after lap 10:

$$
\boxed{\text{A off, B off, C on, D off}}.
$$

### 5. Interpret the result

Each lap is a linear map on the 16 possible configurations, working mod 2. It never reaches all-off from a nonzero state, and here it cycles through all 15 nonzero configurations before repeating. Finding the cycle reduces a 1000-step simulation to a 15-row table.

</details>
