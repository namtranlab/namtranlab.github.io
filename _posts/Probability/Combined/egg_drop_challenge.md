# Egg Drop Challenge

## Question

You have two identical eggs and a building with 100 floors. You want to find the highest floor from which an egg can be dropped without breaking. What is the smallest number of drops that guarantees finding it in the worst case?

Assume an egg that survives can be reused, a broken egg cannot, the critical floor could be any of the floors (or none), and the eggs behave identically.

Asked at: Optiver.
Difficulty: Hard.

## Hint

1. With one egg left, what is the only safe strategy?
2. With two eggs and at most $d$ drops, if the first egg breaks on the first drop, how many floors below can the second egg check?
3. Find how many floors $d$ drops can cover in total, and find the smallest $d$ that covers 100.
4. Describe the floors for the first egg’s drops.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. One egg left

With one egg, you must test floors one by one from the lowest untested floor upward, because a break ends your testing.

### 2. Count what d drops can cover

Let $f(d)$ be the most floors that $d$ drops with two eggs can handle. Drop the first egg from floor $d$. If it breaks, the second egg checks floors 1 to $d-1$ in the remaining $d-1$ drops. If it survives, you have $d-1$ drops and two eggs for the floors above. So

$$
f(d)=d+f(d-1),\qquad f(d)=1+2+\cdots+d=\frac{d(d+1)}2.
$$

### 3. Find the smallest d

We need $\frac{d(d+1)}2\ge100$. Since $\frac{13\times14}2=91<100$ and $\frac{14\times15}2=105\ge100$,

$$
\boxed{14\text{ drops}}.
$$

### 4. Give the strategy

Drop the first egg from floors 14, 27, 39, 50, 60, 69, 77, 84, 90, 95, 99, 100, reducing the step by one each time. If it breaks, test the floors in the last gap one by one with the second egg. Every path uses at most 14 drops.

### 5. Why equal steps are worse

Dropping every 10 floors seems natural, but it can take 10 drops for the first egg plus 9 for the second, 19 in total. Shrinking the steps balances the worst cases: each extra drop of the first egg is paid for by one fewer floor to check with the second.

</details>
