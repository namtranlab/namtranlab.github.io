# Birthday Bonanza

## Question

Suppose you have a gathering of people. What is the smallest number you must have in that room so that, no matter how birthdays are distributed, there will definitely be five people born in the same month?

**Variant:** What is the least number of people needed in a group so that at least two of them have their birthday in the same month?

## Hint

1. Group people according to their birth month. How many groups are there?
2. To avoid having five people in any one group, how many people can each group contain at most?
3. Find the largest total that could still avoid five people sharing a birth month. Then consider what happens when one more person enters.
4. **Variant:** Repeat the same argument when the goal is only two people sharing a month. How many people can each month hold before the condition is forced?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Find the largest gathering that could avoid five matching birth months

There are **12 months**. To avoid having five people born in the same month, each month can contain at most **4 people**.

This allows

$$
12\times4=48
$$

people without necessarily having five born in the same month. For example, there could be exactly four people born in each month.

This example shows that **48 people are not enough to guarantee the condition**.

### 2. Add one more person

With 49 people, it is impossible for every month to contain at most four people, because that would account for at most 48 people.

Therefore, at least one month must contain five or more people.

This is the **pigeonhole principle**: placing 49 people into 12 month groups forces at least one group to contain at least five people.

### 3. State the minimum

Since 48 people can avoid the condition, but 49 people always satisfy it, the smallest required number is

$$
\boxed{49}.
$$

No assumption about how likely each birth month is is needed. The conclusion holds for every possible distribution of birthdays.

### 4. Variant: two people in the same month

To avoid two people sharing a birth month, each month can contain at most **1 person**. So 12 people, one born in each month, do not guarantee a match.

A 13th person must share a month with someone, because 13 people cannot fit into 12 months with at most one per month. In general, guaranteeing $k$ people in the same month requires

$$
12(k-1)+1
$$

people. For $k=2$ this gives

$$
\boxed{13}.
$$

</details>
