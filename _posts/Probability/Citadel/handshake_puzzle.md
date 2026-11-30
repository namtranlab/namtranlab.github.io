# Handshake Puzzle

## Question

You and your partner invite eight other couples to a party. Some people shake hands when they greet each other, but nobody shakes their own hand or their spouse’s. Afterwards, you ask every other person how many hands they shook, and all of their answers are different. How many hands did your partner shake?

Assume handshakes are mutual and each pair shakes hands at most once. The source question stops before asking; this is the standard question for this setup.

A related Jane Street note, Handshake Enigma, solves the same puzzle with 15 couples.

## Hint

1. How many people are there, and what is the largest possible number of handshakes for one person?
2. You asked everyone except yourself. How many answers did you get, and which values must they be?
3. The person with the most handshakes shook hands with everyone except one person. Who must have shaken no hands?
4. Remove that couple and repeat. Which count is left over at the end?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Find the possible counts

There are 9 couples, so 18 people. Each person can shake at most $18-2=16$ hands, so the possible counts are $0,1,\ldots,16$: 17 values.

### 2. Identify the answers

You asked the other 17 people, and their answers were all different. So they used every value from 0 to 16 exactly once.

### 3. Pair the largest count with the smallest

The person with 16 handshakes shook hands with everyone except their spouse. So everyone except that spouse shook at least one hand, and the person with 0 must be the spouse of the person with 16.

### 4. Remove couples and repeat

Remove that couple. Everyone left lost exactly one handshake, the one with the person who had 16. The remaining guests now have different counts $0,\ldots,14$, and the same argument pairs 15 with 1, then 14 with 2, and so on:

$$
(16,0),\ (15,1),\ (14,2),\ (13,3),\ (12,4),\ (11,5),\ (10,6),\ (9,7).
$$

### 5. Find your partner’s count

These 8 couples use every value except 8. The only guest left is the one with 8 handshakes, and they are not married to any other guest, so they must be your partner:

$$
\boxed{8}.
$$

You also shook 8 hands, since you lost one handshake at each of the 8 removals and end up with nobody left to greet.

### 6. Interpret the result

The answer is always half the maximum. With $n$ other couples there are $2n+1$ guests answering $0,\ldots,2n$, and the unpaired middle value $n$ belongs to your partner, exactly as in Handshake Enigma.

</details>
