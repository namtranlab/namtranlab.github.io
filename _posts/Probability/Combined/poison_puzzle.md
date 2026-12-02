# Poisoned Barrel

## Question

A king has 8 barrels of wine, one of which is poisoned. Anyone who drinks any amount from the poisoned barrel dies exactly 1 month later. Three servants are willing to taste the wine. What is the least number of months needed to identify the poisoned barrel?

Assume each servant can taste from any number of barrels at the start, and you learn only who dies.

Asked at: Jane Street, Five Rings, Goldman Sachs, Two Sigma.
Difficulty: Medium.

## Hint

1. After one month, each servant is either alive or dead. How many different outcomes can three servants produce?
2. Compare that number with the number of barrels.
3. Label the barrels with three-digit binary numbers. How could each digit tell one servant which barrels to taste?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Count the possible outcomes

After one month, each of the 3 servants is either alive or dead, so there are

$$
2^3=8
$$

possible outcomes. There are also 8 barrels, so one month can be enough if every barrel produces a different outcome.

### 2. Label the barrels in binary

Number the barrels 0 to 7 and write each number with three binary digits:

| Barrel | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Binary | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |

### 3. Assign the barrels to servants

Servant $i$ tastes every barrel whose $i$th binary digit is 1. For example, servant 1 tastes barrels 4, 5, 6, and 7, and barrel 5 (binary 101) is tasted by servants 1 and 3.

### 4. Read the answer after one month

The servants who die are exactly those whose digit is 1 in the poisoned barrel’s number. For example, if servants 1 and 3 die, the binary number is 101, so barrel 5 is poisoned. If nobody dies, barrel 0 is poisoned.

Different barrels have different binary labels, so each barrel produces a different pattern of deaths. Therefore, the least number of months is

$$
\boxed{1}.
$$

No test can give an answer in less than a month, because no information arrives until the poison acts.

### 5. Interpret the result

Each servant provides one yes-or-no answer, one binary digit. Three digits distinguish $2^3=8$ barrels, so the test is perfectly efficient. With 2 months available, each servant could die in month 1, die in month 2, or survive, which distinguishes $3^3=27$ barrels.

</details>
