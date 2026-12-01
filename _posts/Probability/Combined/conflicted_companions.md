# Conflicted Companions

## Question

Jimmy has 8 friends and will invite 5 of them to a party. Two of the friends refuse to attend together. How many different groups of guests can he invite?

Assume a group is an unordered set of 5 friends, and the two who dislike each other cannot both be in it.

Asked at: Optiver.
Difficulty: Easy.

## Hint

1. How many groups of 5 can be chosen from 8 with no restriction?
2. Count the groups that contain both of the quarrelling friends.
3. Subtract.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Count all groups

$$
\binom85=56.
$$

### 2. Count the forbidden groups

If both quarrelling friends are invited, the other 3 guests come from the remaining 6 friends:

$$
\binom63=20.
$$

### 3. Calculate the answer

$$
56-20=\boxed{36}.
$$

### 4. Check by cases

Invite neither of the two: $\binom65=6$ groups. Invite exactly one of them: $2\times\binom64=30$ groups. The total is $6+30=36$.

</details>
