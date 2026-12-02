# Coin Placement Game

## Question

Two players take turns placing identical coins inside a fixed circular table. Coins may not overlap or stick out over the edge. The player who cannot place a coin loses. If you move first, do you have a winning strategy?

Assume coins can be placed anywhere that satisfies the rules, and the table is large enough for at least one coin.

Asked at: Worldquant.
Difficulty: Medium.

## Hint

1. The table has a symmetry that maps every legal position to another one. Which point is fixed by it?
2. If you could always copy your opponent’s move, would you ever be the one unable to move?
3. What should your first move be so that copying is always possible?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Make the first move in the center

Place your first coin exactly at the center of the table.

### 2. Mirror every move

Whenever your opponent places a coin at a point $P$, place yours at the point opposite $P$ through the center.

### 3. Why the mirror move is always legal

After each of your turns, the coins are symmetric about the center. If your opponent’s coin at $P$ is legal, its mirror image lies inside the table too, since the table is symmetric. It cannot overlap your opponent’s new coin, because a coin overlapping its own mirror image would have to cover the center, which is already taken. It cannot overlap any older coin either, because then the opponent’s coin would overlap that coin’s mirror image.

### 4. State the answer

You always have a move after your opponent moves, so your opponent is the one who runs out first:

$$
\boxed{\text{yes: take the center, then mirror every move}}.
$$

### 5. Interpret the result

Symmetry strategies work whenever the board has a symmetry with a single fixed point that the first player can occupy. The same idea wins many “last player to move” games.

</details>
