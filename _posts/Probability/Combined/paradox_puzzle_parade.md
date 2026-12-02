# Paradox Puzzle Parade

## Question

There are 100 statements. Statement 1 says “at most 0 of these statements are true”, statement 2 says “at most 1 of these statements are true”, and so on, up to statement 100, which says “at most 99 of these statements are true”. Which statements are true, and how many?

Assume each statement is either true or false, consistently.

Asked at: Squarepoint Capital.

Difficulty: Medium.

## Hint

1. Let $k$ be the number of true statements. When is statement $i$ true?
2. Count the true statements in terms of $k$.
3. Set that count equal to $k$.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. When is statement i true?

Statement $i$ says “at most $i-1$ statements are true”, so it is true exactly when $k\le i-1$, that is, $i\ge k+1$.

### 2. Count the true statements

The true statements are $k+1,\ldots,100$: there are $100-k$ of them.

### 3. Solve for consistency

$$
100-k=k\quad\Longrightarrow\quad k=50.
$$

So statements 51 to 100 are true and 1 to 50 are false:

$$
\boxed{50\text{ true statements: numbers 51 to 100}}.
$$

### 4. Check

With 50 true statements, statement 51 (“at most 50”) is true and statement 50 (“at most 49”) is false, as claimed.

</details>
