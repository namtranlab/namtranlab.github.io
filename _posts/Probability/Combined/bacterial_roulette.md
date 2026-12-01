# Bacterial Roulette

## Question

A single bacterium exists on a petri dish. Every minute, it has an equal chance to die, remain unchanged, divide into two, or divide into three. Assuming each bacterium acts independently and identically, determine the probability that the entire bacterial colony will become extinct. The solution is expressed as $\sqrt{a}-b$, where $a$ and $b$ are integers. Calculate $a+b$.

Asked at: Jane Street.
Difficulty: Hard.

## Hint

1. Let $q$ be the probability of eventual extinction starting from one bacterium. Consider the four equally likely outcomes after the first minute.
2. If the bacterium divides into two, both descendant colonies must become extinct. Use independence to express that probability in terms of $q$. Do the same for three bacteria.
3. Average the extinction probabilities for the four outcomes to obtain an equation for $q$, then factor it.
4. To choose the correct root, let $q_n$ be the probability of extinction by minute $n$, starting with $q_0=0$. Derive a recurrence and consider its limit. Why can this sequence never exceed any fixed point in $[0,1]$?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Set up an equation for extinction

Let $q$ be the probability that the colony eventually becomes extinct, starting from one bacterium.

After one minute, there are four equally likely outcomes:

| Outcome | Probability of eventual extinction given this outcome |
|---|---:|
| The bacterium dies | $1$ |
| It remains unchanged | $q$ |
| It divides into two | $q^2$ |
| It divides into three | $q^3$ |

The powers arise from independence. With two bacteria, both descendant colonies must become extinct, giving probability $q\times q=q^2$. With three, all three must become extinct, giving $q^3$.

Averaging over the four outcomes gives

$$
q=\frac{1+q+q^2+q^3}{4}.
$$

Rearranging and factoring,

$$
q^3+q^2-3q+1=0,
$$

$$
(q-1)(q^2+2q-1)=0.
$$

The roots are

$$
q=1,\qquad q=\sqrt2-1,\qquad q=-1-\sqrt2.
$$

The negative root cannot be a probability. To choose between the other two, we must determine which root describes eventual extinction.

Note that $q=1$ means extinction is certain eventually. A positive chance of dying in minute 1 does **not** rule out $q=1$; it is consistent with eventual extinction being certain.

### 2. Consider extinction within a limited time

Define

$$
q_n=P(\text{the colony is extinct by minute }n).
$$

Initially there is one living bacterium, so $q_0=0$.

For extinction by minute $n+1$, consider the first minute:

- If the bacterium dies, extinction has already happened.
- If it remains unchanged, its colony has $n$ more minutes to become extinct, with probability $q_n$.
- If it divides into two, both colonies must become extinct within the next $n$ minutes, with probability $q_n^2$.
- If it divides into three, all three must become extinct within the next $n$ minutes, with probability $q_n^3$.

Therefore,

$$
q_{n+1}=f(q_n),\qquad f(x)=\frac{1+x+x^2+x^3}{4}.
$$

Starting from zero,

$$
q_0=0,\qquad q_1=0.25,\qquad q_2\approx0.3320,\qquad q_3\approx0.3697.
$$

### 3. Why does the sequence have a limit?

Once the colony is extinct, it stays extinct. Thus, being extinct by minute $n$ guarantees being extinct by minute $n+1$, and

$$
q_0\le q_1\le q_2\le\cdots\le1.
$$

An increasing sequence bounded above has a limit. Call this limit $q$.

Eventual extinction means extinction at some finite minute. As we include more and more minutes, the probabilities $q_n$ approach exactly the probability of eventual extinction.

Consecutive terms therefore become close:

$$
q_{n+1}-q_n\longrightarrow0.
$$

This difference is the probability that extinction occurs for the first time at minute $n+1$. However, consecutive terms becoming close does not by itself prove convergence; here convergence follows from the sequence being increasing and bounded.

### 4. Why is the limit itself a root?

The recurrence holds for every $n$:

$$
q_{n+1}=\frac{1+q_n+q_n^2+q_n^3}{4}.
$$

As $n$ grows, $q_n$ approaches $q$. The shifted sequence $q_{n+1}$ approaches the same limit. Also, $q_n^2$ approaches $q^2$ and $q_n^3$ approaches $q^3$.

Taking limits therefore gives

$$
q=\frac{1+q+q^2+q^3}{4}=f(q).
$$

This works because $f$ is continuous: inputs approaching $q$ produce outputs approaching $f(q)$.

Thus the limit is a **fixed point** of $f$, meaning $f(q)=q$. Equivalently, it is a root of

$$
q^3+q^2-3q+1=0.
$$

### 5. Why must it be the smallest root in [0,1]?

Let $r$ be any root in $[0,1]$, so $f(r)=r$. We will show that the sequence starting from zero can never go above $r$.

Initially,

$$
q_0=0\le r.
$$

The function $f$ is increasing on $[0,1]$: increasing $x$ increases each of the terms $x$, $x^2$, and $x^3$. Applying $f$ therefore preserves inequalities:

$$
q_1=f(q_0)\le f(r)=r.
$$

Repeating the same reasoning,

$$
q_2=f(q_1)\le f(r)=r,
$$

and, in general,

$$
q_n\le r\quad\Longrightarrow\quad q_{n+1}=f(q_n)\le f(r)=r.
$$

Every term is at most $r$, so its limit is also at most $r$:

$$
q\le r.
$$

This holds for **every root in $[0,1]$**. We have now shown that:

- The limit $q$ is itself a root in $[0,1]$.
- It is no greater than any other root in that interval.

Therefore, $q$ must be the **smallest root in $[0,1]$**.

In this problem, the roots in that interval are $\sqrt2-1\approx0.4142$ and $1$. Starting from zero, the sequence can never cross $\sqrt2-1$, so its limit cannot be $1$.

### 6. Calculate the requested answer

The probability of eventual extinction is

$$
q=\sqrt2-1.
$$

Thus $a=2$ and $b=1$, giving

$$
\boxed{a+b=3}.
$$

</details>
