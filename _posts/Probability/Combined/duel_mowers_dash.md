# Duel Mowers Dash

## Question

Mr. Rabbit can mow a lawn in 1 hour, while Mr. Turtle takes 1 hour and 15 minutes. How long, in minutes, will it take them to mow one lawn working together?

Assume each works at a constant rate, and working together their rates add.

**Variant (SIG):** One hose fills a pool in 20 minutes and another in 10 minutes; an open drain empties a full pool in 15 minutes. With both hoses running and the drain open, how long does it take to fill the pool?

Asked at: Jane Street, SIG.
Difficulty: Easy (main question easy, SIG variant easy).

## Hint

1. Convert both times to minutes.
2. What fraction of the lawn does each mow per minute?
3. Add the rates, then take the reciprocal to find the time for one whole lawn.
4. **Variant:** Treat the drain as a negative rate and add all three rates.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Find each rate

Mr. Rabbit takes 60 minutes and Mr. Turtle takes 75 minutes, so their rates are

$$
\frac1{60}\text{ and }\frac1{75}\text{ lawn per minute}.
$$

### 2. Add the rates

$$
\frac1{60}+\frac1{75}=\frac5{300}+\frac4{300}=\frac9{300}=\frac3{100}\text{ lawn per minute}.
$$

### 3. Calculate the time

$$
t=\frac1{3/100}=\boxed{\frac{100}3\approx33.3\text{ minutes}},
$$

which is 33 minutes and 20 seconds.

### 4. Check the answer

In $\frac{100}3$ minutes, Mr. Rabbit mows $\frac{100}{180}=\frac59$ of the lawn and Mr. Turtle mows $\frac{100}{225}=\frac49$. Together that is exactly one lawn.

### 5. Why the answer is not the average

Averaging the two times, 67.5 minutes, gives the time for **one** person working at an average speed. Two people working together must be faster than the faster person alone, so the answer has to be less than 60 minutes. The quantities that add are rates, not times.

### 6. Variant: two hoses and a drain

$$
\frac1{20}+\frac1{10}-\frac1{15}=\frac{3+6-4}{60}=\frac1{12}\text{ pool per minute},
$$

so the pool fills in $\boxed{12}$ minutes.

</details>
