# Ordered Triple Comparison

## Question

Two players A and B play a game. Player A randomly chooses 3 distinct integers from 1 to 9 and then arranges them in descending order to form an ordered triple. Player B does the same with 3 distinct integers chosen from 1 to 8. Determine the probability that the ordered triple produced by player A is strictly larger than that produced by player B. Solve this problem by hand.

Assume each player chooses uniformly and independently. Triples are compared **lexicographically**: compare the first entries; if equal, compare the second entries; if those are also equal, compare the third entries. Requiring all three corresponding entries to be strictly larger would be a different problem.

Asked at: Jane Street.
Difficulty: Medium.

## Hint

1. Split the problem into two cases: A’s selection includes 9, or it does not.
2. If A includes 9, what happens when the first entries of the sorted triples are compared?
3. If A excludes 9, both players select from the same set. Use symmetry to compare their winning probabilities.
4. Account for ties before dividing the remaining probability equally between the players.
5. Combine the two cases using the law of total probability.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Understand “A chooses 9”

“A chooses 9” means that 9 is **one of the three numbers A selects**, not that A selects only 9.

For example, A might select $\{2,5,9\}$, producing the descending triple

$$
(9,5,2).
$$

B can select only numbers from 1 through 8, so B’s first entry is at most 8. Under lexicographic comparison, A wins immediately whenever A includes 9, regardless of the other two entries.

### 2. Calculate the probability that A includes 9

A has

$$
\binom93=\frac{9\times8\times7}{3\times2\times1}=84
$$

equally likely selections. We count combinations because selecting the same three numbers in a different order produces the same sorted triple.

To count selections containing 9, fix 9 as one selected number and choose two more from the other eight:

$$
\binom82=\frac{8\times7}{2\times1}=28.
$$

Let $I$ be the event that A includes 9. Then

$$
P(I)=\frac{\binom82}{\binom93}=\frac{28}{84}=\frac13.
$$

Equivalently, A selects 3 of 9 numbers symmetrically, so any particular number has probability $3/9=1/3$ of being included.

Thus,

$$
P(A>B\mid I)=1,\qquad P(I^c)=\frac23.
$$

### 3. Consider the case where A excludes 9

Conditional on excluding 9, A chooses uniformly from the three-element subsets of $\{1,\ldots,8\}$. This is exactly B’s selection distribution. Their choices remain independent.

Each player has

$$
\binom83=\frac{8\times7\times6}{3\times2\times1}=56
$$

possible triples.

For any triple A selects, exactly one of B’s 56 equally likely triples matches it. Therefore,

$$
P(A=B\mid I^c)=\frac1{56}.
$$

By symmetry, A and B are equally likely to win in this case. A lexicographic comparison gives exactly one of three outcomes: A wins, B wins, or a tie. Therefore,

$$
P(A>B\mid I^c)+P(B>A\mid I^c)+P(A=B\mid I^c)=1.
$$

The first two probabilities are equal, so

$$
2P(A>B\mid I^c)+\frac1{56}=1.
$$

Hence,

$$
P(A>B\mid I^c)=\frac{1-\frac1{56}}{2}=\frac{55}{112}.
$$

### 4. Combine the cases using the law of total probability

The law of total probability adds contributions from non-overlapping cases that cover every possibility. Here, A either includes 9 or excludes it:

$$
P(A>B)=P(A>B\mid I)P(I)+P(A>B\mid I^c)P(I^c).
$$

Substituting,

$$
\begin{aligned}
P(A>B)
&=1\cdot\frac13+\frac{55}{112}\cdot\frac23\\
&=\frac{56}{168}+\frac{55}{168}\\
&=\frac{111}{168}\\
&=\boxed{\frac{37}{56}\approx66.07\%}.
\end{aligned}
$$

</details>
