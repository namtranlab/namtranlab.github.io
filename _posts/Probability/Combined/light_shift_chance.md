# Traffic Light Change

## Question

A traffic light cycles green (40 seconds), yellow (4 seconds), red (40 seconds), and back to green. What is the probability that the light changes color during a 4-second interval?

Assume the interval starts at a uniformly random time in the cycle.

Asked at: Transmarket Group.
Difficulty: Medium.

## Hint

1. How long is one full cycle, and how many color changes does it contain?
2. A 4-second interval contains a change if it starts within 4 seconds before a change. How much of the cycle is that?
3. Check that no 4-second interval can contain two changes.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Describe the cycle

The cycle lasts $40+4+40=84$ seconds and has 3 changes: green to yellow, yellow to red, red to green.

### 2. Measure the favorable start times

An interval contains a given change exactly when it starts in the 4 seconds before it. The three 4-second windows do not overlap, since the changes are at least 4 seconds apart, so they cover $3\times4=12$ seconds.

### 3. Calculate the probability

$$
P=\frac{12}{84}=\boxed{\frac17}.
$$

### 4. Interpret the result

The short yellow phase does not change the count: every change, wherever it is, adds a 4-second window. (An interval starting exactly at the start of yellow touches two changes only at its endpoints, which has probability 0.)

</details>
