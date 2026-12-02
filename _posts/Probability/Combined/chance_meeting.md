# Chance Meeting

## Question

Two quants plan to meet for dinner. Each arrives at a uniformly random time between 8:00 pm and 9:00 pm, independently of the other, waits exactly 10 minutes, and then leaves if the other has not arrived. What is the probability that they meet?

Assume arrival times are independent and uniform on the hour, and they meet exactly when their arrival times differ by at most 10 minutes. Someone arriving after 8:50 pm still waits the full 10 minutes, even past 9:00 pm.

**Variant (Five Rings):** $X$ and $Y$ are independent and uniform on $(0,1)$. Find $P\left(X-Y>\frac12\;\middle|\;X+Y<1\right)$.

Asked at: Citadel, SIG, Five Rings, Belvedere Trading.
Difficulty: Medium (main question medium, new-firm variants medium).

## Hint

1. Measure arrival times in hours after 8:00 pm, so each is uniform on $[0,1]$. Write the meeting condition as an inequality.
2. Represent the pair of arrival times as a point in the unit square. Which region corresponds to a meeting?
3. The complement consists of two triangles in the corners. Compute their area and subtract from 1.
4. **Variants:** Draw both regions in the unit square and compare areas.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

Let $X$ and $Y$ be the arrival times in hours after 8:00 pm, independent and uniform on $[0,1]$.

### 1. Write the meeting condition

Each person waits 10 minutes, which is $\frac16$ of an hour. They meet exactly when the later arrival comes within $\frac16$ hour of the earlier one:

$$
|X-Y|\le\frac16.
$$

### 2. Represent the problem geometrically

The point $(X,Y)$ is uniform on the unit square, so probabilities are areas. The meeting region is the band around the diagonal $Y=X$ between the lines $Y=X-\frac16$ and $Y=X+\frac16$.

### 3. Compute the complement

They fail to meet when $Y>X+\frac16$ or $Y<X-\frac16$. Each of these regions is a right triangle with legs $1-\frac16=\frac56$, so each has area $\frac12\left(\frac56\right)^2$. Together,

$$
P(\text{no meeting})=2\times\frac12\left(\frac56\right)^2=\frac{25}{36}.
$$

### 4. Calculate the probability

$$
P(\text{meet})=1-\frac{25}{36}=\boxed{\frac{11}{36}\approx30.56\%}.
$$

### 5. Interpret the result

Each person is present for only $\frac16$ of the hour, yet the chance of meeting is almost twice that. Either person can be the one who waits, which doubles the window: the band has width $\frac16$ on each side of the diagonal. In general, with waiting time $w$ as a fraction of the window, the answer is $1-(1-w)^2$.

### 6. Variant: conditioning in the unit square

$X+Y<1$ is a triangle of area $\frac12$. Inside it, $X-Y>\frac12$ is the triangle with corners $\left(\frac12,0\right)$, $(1,0)$, $\left(\frac34,\frac14\right)$, of area $\frac1{16}$. So $P=\frac{1/16}{1/2}=\boxed{\frac18}$.

</details>
