# River Rush Riddle

## Question

You are in a river of unknown width and current speed. If you stay still in the water and do not swim, it takes you 6 seconds to reach the other side. If you swim with the current at 3 feet per second, it takes 4 seconds. What is the width of the river, in feet?

Assume, as the puzzle intends, that the current carries you along the crossing distance, and swimming with the current adds your swimming speed to the current speed. Both speeds are constant.

Asked at: Jane Street.
Difficulty: Easy.

## Hint

1. Let $w$ be the width and $c$ the current speed. Write the distance covered when you only drift.
2. When you swim with the current, what is your total speed? Write a second equation.
3. Both expressions equal $w$. Solve for $c$, then for $w$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Write the drifting equation

When you only drift, your speed is the current speed $c$, and you cover the width in 6 seconds:

$$
w=6c.
$$

### 2. Write the swimming equation

Swimming with the current, your speed is $c+3$, and you cover the width in 4 seconds:

$$
w=4(c+3).
$$

### 3. Solve the system

Setting the two expressions equal,

$$
6c=4c+12\quad\Longrightarrow\quad c=6\text{ ft/s}.
$$

Then

$$
w=6\times6=\boxed{36\text{ feet}}.
$$

### 4. Verify the answer

Drifting: $36\div6=6$ seconds. Swimming: $36\div(6+3)=4$ seconds. Both match.

### 5. A note on the physical setup

In a real river, the current flows **along** the banks and cannot carry you across. The puzzle only works if the current carries you over the distance being measured, so it is best read as a relative-speed problem: two equations in the unknown speed and distance, with speeds that add. The algebra in Steps 1 to 3 is the intended content.

</details>
