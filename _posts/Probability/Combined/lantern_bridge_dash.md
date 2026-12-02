# Lantern Bridge Dash

## Question

David, Emma, Frank, and Grace must cross a river at night by a bridge that holds at most 2 people at a time. They have only 1 lantern, which must be carried on every crossing. A pair crosses at the pace of the slower person. David takes 10 minutes, Emma 5 minutes, Frank 2 minutes, and Grace 1 minute. What is the minimum total time for everyone to reach the other side?

Assume the lantern cannot be thrown across, and each crossing takes the time of the slowest person on it.

Asked at: Jane Street, SIG, Belvedere Trading.
Difficulty: Medium.

## Hint

1. Every trip across needs the lantern, so someone must bring it back after each trip except the last. How many forward trips and return trips are needed at minimum?
2. The obvious plan uses Grace, the fastest, to escort everyone. How long does it take?
3. Consider sending the two slowest people across **together**, so David’s 10 minutes also covers Emma.
4. To avoid making a slow person walk back, make sure fast people are waiting on the far side before the slow pair crosses.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Try the escort plan

Grace escorts each person across and returns alone:

| Step | Crossing | Time |
|---:|---|---:|
| 1 | Grace and David cross | 10 |
| 2 | Grace returns | 1 |
| 3 | Grace and Emma cross | 5 |
| 4 | Grace returns | 1 |
| 5 | Grace and Frank cross | 2 |
| | Total | 19 |

David and Emma cross separately here, so both 10 and 5 are paid.

### 2. Send the two slowest together

| Step | Crossing | Time |
|---:|---|---:|
| 1 | Grace and Frank cross | 2 |
| 2 | Grace returns | 1 |
| 3 | David and Emma cross | 10 |
| 4 | Frank returns | 2 |
| 5 | Grace and Frank cross | 2 |
| | Total | 17 |

Emma’s 5 minutes are now hidden inside David’s 10.

### 3. Show that 17 minutes is optimal

Any plan needs at least 3 forward trips, and one fewer return trip than forward trips, so at least 2 returns. David’s forward crossing always costs 10.

- **David or Emma walks back at some point.** That return costs at least 5. Adding David’s 10, at least two other forward trips and at least one other return, each at least 1, gives at least $10+5+1+1+1=18$.
- **Only Frank and Grace walk back, and David and Emma cross separately.** Their forward trips cost $10+5$. At least one more forward trip and 2 returns add at least 3, for a total of at least 18.
- **Only Frank and Grace walk back, and David and Emma cross together.** That trip costs 10. If it were the first trip, one of them would have to bring the lantern back, which this case excludes. Otherwise a return just before it brought the lantern back. If that return was by Grace, she is on the near side, does not cross with David and Emma, and so must later cross again. Then the next return cannot be by Grace either, because she is still on the near side. Either way, **Frank makes at least one return**, costing 2. Having walked back, Frank crosses forward at least twice, and each of his forward trips costs at least 2. With at least one more return costing at least 1, the total is at least $10+2+2+2+1=17$.

Every plan takes at least 17 minutes, and Step 2 achieves 17. Therefore, the minimum is

$$
\boxed{17\text{ minutes}}.
$$

### 4. Interpret the result

The key idea is to pay for the two slow walkers only once, by sending them together, and to station a fast walker on the far side beforehand so that nobody slow has to walk back.

</details>
