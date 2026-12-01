# Circular Puzzle Quandary

## Question

Five people labeled 1, 2, 3, 4, 5 sit at a round table with 5 chairs. Person 4 sits directly to the right of 2, and 2 sits directly to the right of 5. Person 1 does not sit next to 2 or 5. Who sits directly to the left of 5?

Assume “directly to the right of” refers to the same direction around the table each time, and every seat has exactly two neighbors.

Asked at: Optiver.
Difficulty: Easy.

## Hint

1. The first two conditions fix a block of three consecutive people. Which order are they in?
2. Two seats remain, one next to 4 and one next to 5. Which of them can person 1 take?
3. Place person 3 and read off the neighbor on 5’s left.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Build the fixed block

2 is directly to the right of 5, and 4 is directly to the right of 2. Going around the table in the “right” direction, three consecutive seats are

$$
5,\ 2,\ 4.
$$

### 2. Place person 1

The two remaining seats are the one after 4 and the one between that seat and 5. The seat next to 5 would make 1 a neighbor of 5, which is not allowed. So 1 sits next to 4, and 1 is then adjacent to 4 and the last seat, not to 2 or 5.

### 3. Place person 3

Person 3 takes the last seat, which is next to 5 on the side opposite 2. Going around: $5,2,4,1,3$, and back to 5.

### 4. State the answer

5’s two neighbors are 2, on the right, and 3, on the other side. So the person directly to the left of 5 is

$$
\boxed{3}.
$$

### 5. Interpret the result

The arrangement is forced up to rotation: the two “right of” conditions fix a block, and the adjacency condition leaves only one seat for person 1. Whatever orientation you use for “right”, the answer is the same because the conditions use it consistently.

</details>
