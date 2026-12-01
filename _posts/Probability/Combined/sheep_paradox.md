# Sheep Paradox

## Question

On a magical grassland there are 100 tigers and 1 sheep. Tigers are perfectly logical and care first about their own survival; given that, they prefer eating a sheep to eating grass. At any moment, one tiger can eat one sheep, and a tiger that eats a sheep turns into a sheep itself. How many sheep remain?

Assume every tiger knows the rules and that all tigers reason perfectly, and only one tiger can eat at a time.

Asked at: Citadel.
Difficulty: Medium.

## Hint

1. Start small. With 1 tiger and 1 sheep, what happens?
2. With 2 tigers and 1 sheep, what happens to a tiger that eats the sheep?
3. Find the pattern: for $n$ tigers, does a tiger eat the sheep? Use what $n-1$ tigers would do.
4. Apply the pattern to 100 tigers.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Solve the smallest case

With 1 tiger, eating the sheep is safe: the tiger becomes a sheep, but there are no tigers left to eat it. So the tiger eats.

### 2. Solve two tigers

If one of 2 tigers eats the sheep, it becomes a sheep facing 1 tiger, which will eat it by Step 1. So neither tiger eats, and the sheep survives.

### 3. Find the pattern

A tiger that eats leaves $n-1$ tigers facing one sheep, itself. It is safe exactly when $n-1$ tigers would **not** eat. So

- $n$ tigers eat when $n-1$ tigers would not;
- $n$ tigers do not eat when $n-1$ tigers would.

Starting from “1 tiger eats”, the answers alternate: tigers eat when $n$ is odd and hold back when $n$ is even.

### 4. Apply it to 100 tigers

100 is even, so no tiger eats, and

$$
\boxed{1\text{ sheep remains}}.
$$

### 5. Interpret the result

This is backward induction: each case is decided by the case below it, so a large problem is solved by working up from the smallest one. The outcome flips with every extra tiger, which is why the answer depends only on whether the number of tigers is odd or even.

</details>
