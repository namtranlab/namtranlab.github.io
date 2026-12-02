# Marble Box Game

## Question

Players A and B each have 100 marbles and secretly put between 1 and 100 of them into a shared box. Two marbles are then drawn from the box with replacement. For each drawn marble belonging to A, A receives $100-a$, where $a$ is the number of marbles A put in. For each drawn marble belonging to B, B receives $100-b$ in the same way. If both players play optimally, what are A’s expected earnings?

Assume the payments come from a third party, both players maximize their own expected earnings, the choices are whole numbers, and “optimal” means a Nash equilibrium.

Asked at: Citadel.
Difficulty: Hard.

## Hint

1. Write A’s expected earnings as a function of $a$ and $b$. How many A marbles are drawn on average?
2. Treat $a$ as continuous and maximize over $a$ for fixed $b$ by setting the derivative to zero.
3. The game is symmetric. Look for an equilibrium with $a=b$.
4. Check nearby whole numbers to find the integer equilibrium, then compute A’s earnings.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Write the expected earnings

Each draw is one of A’s marbles with probability $\frac a{a+b}$, so two draws give A $\frac{2a}{a+b}$ marbles on average. A’s expected earnings are

$$
E_A(a,b)=\frac{2a(100-a)}{a+b}.
$$

### 2. Find A’s best response

Treating $a$ as continuous, set the derivative of $\frac{a(100-a)}{a+b}$ to zero:

$$
(100-2a)(a+b)-a(100-a)=0.
$$

### 3. Solve the symmetric equilibrium

At a symmetric equilibrium $a=b$, the condition becomes

$$
(100-2a)(2a)=a(100-a)\quad\Longrightarrow\quad200-4a=100-a\quad\Longrightarrow\quad a=\frac{100}3.
$$

### 4. Check the whole-number choice

Against $b=33$, A’s value of $\frac{a(100-a)}{a+b}$ is about 33.477 at $a=32$, 33.500 at $a=33$ and 33.493 at $a=34$. So $a=33$ is A’s best response to 33, and by symmetry $a=b=33$ is an equilibrium.

### 5. Compute A’s earnings

With $a=b=33$, each draw is A’s with probability $\frac12$, so A expects one marble, worth $100-33$:

$$
E_A=\boxed{67}.
$$

### 6. Interpret the result

Each player faces a trade-off: more marbles mean more draws but a smaller payment per draw. In equilibrium, each puts in about a third of their marbles. Together they would earn more by agreeing to put in just 1 marble each, earning 99 each, but each would then be tempted to add marbles, so that agreement is not stable.

</details>
