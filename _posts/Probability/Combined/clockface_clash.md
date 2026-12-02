# Clockface Clash

## Question

Find the angle, in degrees, between the hour and minute hands of a standard clock at each of the following times:

1. 9:45 PM.
2. 3:15 PM.

Assume both hands move continuously at constant speeds, and report the smaller of the two angles the hands make, so the answer lies between 0° and 180°.

Asked at: Jane Street, Optiver, Akuna Capital, Belvedere Trading, DRW, Old Mission.
Difficulty: Easy (part 1 easy, part 2 easy).

## Hint

1. How many degrees does the minute hand move per minute? How many does the hour hand move per hour, and therefore per minute?
2. Measure each hand’s position clockwise from 12 at the given time. Remember that the hour hand has moved past the hour mark.
3. Take the absolute difference of the two positions. If it exceeds 180°, subtract it from 360°.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Time | Angle |
|---|---:|
| 9:45 | $22.5^\circ$ |
| 3:15 | $7.5^\circ$ |

### 1. Find the speed of each hand

The minute hand completes $360^\circ$ in 60 minutes, so it moves

$$
\frac{360^\circ}{60}=6^\circ\text{ per minute}.
$$

The hour hand completes $360^\circ$ in 12 hours, which is $30^\circ$ per hour, or

$$
\frac{30^\circ}{60}=0.5^\circ\text{ per minute}.
$$

### 2. Write a general position formula

At $H$ hours and $M$ minutes, measured clockwise from 12,

$$
\text{minute hand}=6M,\qquad \text{hour hand}=30H+0.5M.
$$

The hour hand term $0.5M$ is the part that is easy to forget: the hour hand does not jump from one number to the next, it moves steadily during the hour.

### 3. Calculate the angle at 9:45

$$
\begin{aligned}
\text{minute hand}&=6\times45=270^\circ,\\
\text{hour hand}&=30\times9+0.5\times45=270^\circ+22.5^\circ=292.5^\circ.
\end{aligned}
$$

The angle between them is

$$
292.5^\circ-270^\circ=\boxed{22.5^\circ}.
$$

The minute hand points exactly at the 9, while the hour hand has moved three quarters of the way from the 9 to the 10. One hour mark is $30^\circ$, and three quarters of that is $22.5^\circ$.

### 4. Calculate the angle at 3:15

$$
\begin{aligned}
\text{minute hand}&=6\times15=90^\circ,\\
\text{hour hand}&=30\times3+0.5\times15=90^\circ+7.5^\circ=97.5^\circ.
\end{aligned}
$$

The angle between them is

$$
97.5^\circ-90^\circ=\boxed{7.5^\circ}.
$$

### 5. Why the answer is not 0°

At 3:15 the minute hand points at the 3, so it is tempting to say the hands overlap. They do not, because the hour hand has already moved a quarter of the way from the 3 toward the 4. A quarter of $30^\circ$ is $7.5^\circ$.

The same shortcut works for both parts: when the minute hand points exactly at the hour number, the angle is the fraction of the hour elapsed times $30^\circ$.

</details>
