# Stick Breaking Comparison

## Question

You carry a stick of length 1 along a line of people. At each person, you break your stick at a uniformly random point, give that person one of the two pieces chosen at random, and keep the other. For a randomly chosen person who is not last, what is the probability that their piece is longer than the piece given to the next person?

Assume all breaks and choices are independent.

Asked at: IMC.

Difficulty: Hard.

## Hint

1. If the break point is uniform and a random piece is given away, what is the distribution of the fraction given away?
2. With $L$ in hand, person $i$ gets $VL$ and you keep $(1-V)L$; the next person gets $V'(1-V)L$. Why does $L$ not matter?
3. Compute $P\bigl(V>V'(1-V)\bigr)$ by conditioning on $V$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. The fraction given away is uniform

With a uniform break point $U$, the given piece is $U$ or $1-U$ with probability $\frac12$ each, and both are uniform. So each person receives a uniform fraction $V$ of the stick you hold, independently of the past.

### 2. Reduce to two uniforms

Person $i$ gets $VL$ and the next person gets $V'(1-V)L$, with $V$ and $V'$ independent uniforms. The length $L$ cancels, so the answer is the same for every person.

### 3. Condition on V

Given $V=v$, the event is $V'<\frac v{1-v}$, which is certain when $v\ge\frac12$:

$$
P=\int_0^{1/2}\frac v{1-v}\,dv+\frac12=\Bigl[-v-\ln(1-v)\Bigr]_0^{1/2}+\frac12=\boxed{\ln2}\approx0.693.
$$

A simulation gives about 0.694.

### 4. Interpret the result

Each person tends to get more than the next because the next person only shares in what is left. The answer is the same for everyone in the line, which is why choosing a random person does not change it.

</details>
