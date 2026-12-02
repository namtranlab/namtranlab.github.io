# Goat Gambit

## Question

A car is behind one of three doors and goats are behind the other two. You pick a door. Answer each of the following:

1. The host, who knows where the car is, opens another door to show a goat. What is your chance of winning the car if you switch? (IMC, Squarepoint Capital)
2. Instead, a spectator who does **not** know where the car is opens one of the other doors at random, and it happens to show a goat. What is your chance of winning if you switch? (Squarepoint Capital)

Assume the car is placed uniformly at random, and in part 1 the host always opens a goat door you did not pick.

Difficulty: Medium (part 1 medium, part 2 medium).

## Hint

1. **Host:** Your first pick is right with probability $\frac13$. Does the host’s action change that?
2. **Spectator:** List the equally likely cases (where the car is, which door is opened) and keep only those where a goat is shown.
3. Compare the two situations: what information does each door opening carry?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Switching wins with |
|---|---:|
| 1. Knowing host | $\frac23$ |
| 2. Ignorant spectator | $\frac12$ |

### 1. The knowing host

Your pick hides the car with probability $\frac13$. The host can always show a goat, so his action gives no information about your door. Switching wins whenever your first pick was wrong:

$$
P(\text{win by switching})=\boxed{\frac23}.
$$

### 2. The ignorant spectator: list the cases

You hold door 1. The car is behind door 1, 2 or 3 (probability $\frac13$ each), and the spectator opens door 2 or 3 (probability $\frac12$ each): six equally likely cases. A goat is shown in four of them: car 1 with door 2 or 3 opened, car 2 with door 3 opened, and car 3 with door 2 opened.

### 3. The ignorant spectator: condition on a goat

In two of those four cases the car is behind your door, and in the other two it is behind the remaining closed door:

$$
P(\text{win by switching})=\boxed{\frac12}.
$$

### 4. Interpret the result

The difference is information. The host’s choice is forced away from the car, which moves all the remaining probability onto the other closed door. The spectator’s choice is random, so seeing a goat only rules out the cases where the car was revealed, and the two closed doors stay equally likely.

</details>
