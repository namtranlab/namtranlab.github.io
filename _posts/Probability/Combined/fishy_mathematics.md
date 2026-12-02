# Fishy Mathematics

## Question

You catch 50 fish from a pond, tag them and release them. The next day you catch 40 fish and find that 10 of them are tagged. Estimate the total number of fish in the pond.

Assume the tagged fish mix evenly with the others, the population does not change overnight, and every fish is equally likely to be caught.

Asked at: SIG.

Difficulty: Easy.

## Hint

1. What fraction of the second catch is tagged?
2. That fraction should be about the same as the fraction of the whole pond that is tagged.
3. Set up the proportion and solve for the total.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Match the proportions

In the second catch, $\frac{10}{40}=\frac14$ of the fish are tagged. If the tagged fish are well mixed, about the same fraction of the whole pond is tagged:

$$
\frac{50}N\approx\frac14.
$$

### 2. Solve

$$
N\approx\frac{50\times40}{10}=\boxed{200}.
$$

### 3. Interpret the result

This is the capture-recapture (Lincoln-Petersen) estimate used by ecologists. It relies on the assumptions above; for example, if tagged fish avoid being caught again, the estimate is too high.

</details>
