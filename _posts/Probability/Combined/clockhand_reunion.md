# Clockhand Reunion

## Question

It is 12:00, and the hour and minute hands of a clock coincide. After how many hours will they coincide again? Give a fractional answer if necessary.

Assume both hands move continuously at constant speeds.

Asked at: Jane Street, IMC, Squarepoint Capital.
Difficulty: Easy.

## Hint

1. Find the speed of each hand in degrees per hour.
2. Work in the frame of the hour hand: how fast does the minute hand gain on it?
3. For the hands to coincide again, how many degrees must the minute hand gain?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Find the speed of each hand

The minute hand completes a full turn every hour:

$$
360^\circ\text{ per hour}.
$$

The hour hand completes a full turn every 12 hours:

$$
\frac{360^\circ}{12}=30^\circ\text{ per hour}.
$$

### 2. Find the relative speed

Both hands turn in the same direction, so the minute hand gains on the hour hand at

$$
360^\circ-30^\circ=330^\circ\text{ per hour}.
$$

### 3. Calculate the time to the next meeting

At 12:00 the hands are together. They meet again when the minute hand has gained exactly one full lap, $360^\circ$, on the hour hand:

$$
t=\frac{360^\circ}{330^\circ\text{ per hour}}=\boxed{\frac{12}{11}\text{ hours}\approx1\text{ h }5\text{ min }27.3\text{ s}}.
$$

### 4. Verify the answer

After $\frac{12}{11}$ hours, the hour hand has turned

$$
30\times\frac{12}{11}=\frac{360}{11}^\circ\approx32.7^\circ,
$$

and the minute hand has turned

$$
360\times\frac{12}{11}=360^\circ+\frac{360}{11}^\circ.
$$

After removing the full turn, both hands point at $\frac{360}{11}^\circ$, so they coincide.

### 5. Interpret the result

The hands meet slightly after 1:05, not at 1:05 exactly, because the hour hand has moved on from the 1 by the time the minute hand reaches it. Over 12 hours the hands meet exactly 11 times, evenly spaced every $\frac{12}{11}$ hours.

</details>
