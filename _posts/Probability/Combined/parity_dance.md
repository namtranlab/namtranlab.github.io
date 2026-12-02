# Absolute Differences

## Question

Start with the numbers 1 to 50. At each step, remove any two numbers and put back their absolute difference. Continue until one number remains. Is the final number odd or even?

Assume the two numbers can be chosen freely at every step.

Asked at: SIG.
Difficulty: Medium.

## Hint

1. Look for a quantity that does not change, or changes predictably, at every step.
2. How does the parity of $|a-b|$ compare with the parity of $a+b$?
3. What is the parity of $1+2+\cdots+50$?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Find an invariant

Replacing $a$ and $b$ by $|a-b|$ changes the sum of all numbers by $a+b-|a-b|=2\min(a,b)$, an even number. So the **parity of the sum** never changes.

### 2. Compute the starting parity

$$
1+2+\cdots+50=\frac{50\times51}2=1275,
$$

which is odd.

### 3. State the answer

At the end, the sum is the single remaining number, so it has the same parity as 1275:

$$
\boxed{\text{odd}}.
$$

### 4. Interpret the result

The choices at each step change the final value but not its parity. Invariants like this are the standard tool when a process allows many choices but asks about something that cannot depend on them.

</details>
