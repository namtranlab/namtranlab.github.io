# Duel Mowers Dash

## Question

Mr. Rabbit can mow a lawn in 1 hour, while Mr. Turtle takes 1 hour and 15 minutes. How long, in minutes, will it take them to mow one lawn working together?

Assume each works at a constant rate, and working together their rates add.

**Variant (SIG):** One hose fills a pool in 20 minutes and another in 10 minutes; an open drain empties a full pool in 15 minutes. With both hoses running and the drain open, how long does it take to fill the pool?

**Variant (Transmarket Group):** Two identical candles burn completely in 2 hours and 1 hour. At what time should both be lit so that at 4 pm one is exactly twice as long as the other? Give military time.

**Variant (Transmarket Group):** Alice and Bob alone would build a pipe in 120 and 100 minutes. They work together for 40 minutes, then Charlie joins and the three finish 10 minutes later. How long would Charlie take alone?

**Variant (Squarepoint Capital):** Two trains 30 miles apart approach each other at 20 and 40 mph. A bird flies back and forth between them at 10 mph until they meet. How far does the bird fly?

Asked at: Jane Street, SIG, Transmarket Group, Squarepoint Capital.
Difficulty: Easy (main question easy, SIG variant easy, new-firm variants easy).

## Hint

1. Convert both times to minutes.
2. What fraction of the lawn does each mow per minute?
3. Add the rates, then take the reciprocal to find the time for one whole lawn.
4. **Variant:** Treat the drain as a negative rate and add all three rates.
5. **Variants:** Work with rates and remaining fractions. For the bird, do not follow its path: find how long it flies.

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

### 7. Variants: more rate problems

**Candles.** After $t$ hours the slow candle has $1-\frac t2$ of its length left and the fast one $1-t$. Twice as long means $1-\frac t2=2(1-t)$, so $t=\frac23$ hour, 40 minutes. Light them at $\boxed{1520}$.

**Pipe.** In 50 minutes Alice and Bob do $50\left(\frac1{120}+\frac1{100}\right)=\frac{11}{12}$ of the job, so Charlie does $\frac1{12}$ in 10 minutes: alone he needs $\boxed{120}$ minutes.

**Bird.** The trains close at 60 mph and meet after half an hour, so the bird flies $10\times\frac12=\boxed{5}$ miles. (The classic version has a bird faster than the trains; the shortcut works either way.)

</details>
