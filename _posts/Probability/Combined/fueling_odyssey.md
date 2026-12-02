# Fuel Around Circuit

## Question

$N$ fuel caches lie around a circular route, each with a non-negative amount of fuel, and together they hold exactly enough fuel to drive one full lap. Show that there is a cache at which a traveler with an empty tank can start and complete the lap without running out of fuel.

Assume the traveler picks up all the fuel at each cache as they pass it, and fuel use is proportional to distance.

Asked at: Worldquant.
Difficulty: Hard.

## Hint

1. Pretend you may carry a negative amount of fuel. Start anywhere and track your fuel level around the whole lap. What is it at the end?
2. Where along the lap is your fuel level at its lowest?
3. What happens if you start the real trip at the cache right after that lowest point?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Allow negative fuel

Start at any cache with an empty tank and drive one full lap, allowing the fuel level to go negative. Since the total fuel equals the total need, the level returns to 0 at the end.

### 2. Find the lowest point

The fuel level, recorded just before each pickup, reaches a minimum value $m\le0$ at some cache $C$.

### 3. Start at the lowest point

Start the real trip at $C$, with an empty tank. Compared with the imaginary trip, your fuel level at every point is shifted up by $-m$, because you are effectively starting from the lowest level. Since $m$ was the minimum, every shifted level is at least $m-m=0$, so you never run out.

### 4. State the answer

$$
\boxed{\text{start at the cache where the imaginary fuel level is lowest}}.
$$

### 5. Interpret the result

The argument also gives an algorithm: one pass around the route finds the minimum, so the starting cache can be found in linear time. It is the classic “gas station” problem.

</details>
