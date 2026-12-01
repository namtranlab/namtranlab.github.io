# Canoe Clock Conundrum

## Question

Friends paddle upstream from their campsite for 3 hours, then turn and paddle downstream for 5 hours, ending 32 miles downstream of the campsite. The next day they paddle upstream from that point back to the campsite, arriving at 7:00 pm (1900). The river flows at 2 mph, and they row at a constant $x$ mph in still water, so they move at $x-2$ upstream and $x+2$ downstream. At what time did they leave on the return journey? Give the answer in military time (for example, 4:30 pm is 1630).

Assume the speeds are constant and turning around takes no time.

Asked at: Optiver.
Difficulty: Easy.

## Hint

1. Write the net downstream distance after the first day in terms of $x$, and set it equal to 32.
2. Solve for $x$.
3. Find the time needed to paddle 32 miles upstream, then subtract it from 1900.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Write the first day’s displacement

Upstream for 3 hours moves them $3(x-2)$ miles up; downstream for 5 hours moves them $5(x+2)$ miles down. The net position downstream of the campsite is

$$
5(x+2)-3(x-2)=2x+16.
$$

### 2. Solve for the rowing speed

$$
2x+16=32\quad\Longrightarrow\quad x=8\text{ mph}.
$$

### 3. Find the return time

Upstream they move at $8-2=6$ mph, so 32 miles take

$$
\frac{32}6=5\tfrac13\text{ hours}=5\text{ h }20\text{ min}.
$$

### 4. Calculate the departure time

$$
19{:}00-5{:}20=13{:}40\quad\Longrightarrow\quad\boxed{1340}.
$$

### 5. Interpret the result

The key step is to use the **net** displacement: the 3 hours upstream partly cancel the 5 hours downstream. Treating 32 miles as the downstream distance alone would give $x=4.4$ and the wrong answer.

</details>
