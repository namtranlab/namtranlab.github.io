# Prep Odds Mixup

## Question

Of all students, 45% do not use a particular prep service, 25% are heavy users and 30% are light users. Heavy users are twice as likely as light users to receive an offer, and light users are twice as likely as non-users. What is the probability that a student who received an offer was a heavy user?

Assume the offer probabilities are proportional as stated and the three groups cover all students.

A related Jane Street note, Dice Dilemma 2, uses the same Bayes’ theorem setup.

## Hint

1. Let a non-user receive an offer with probability $r$. Write the offer probabilities for light and heavy users in terms of $r$.
2. Use the law of total probability to find $P(\text{offer})$ in terms of $r$.
3. Apply Bayes’ theorem. Does the unknown $r$ cancel?

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

Let $H$, $L$ and $N$ be the events that a student is a heavy user, light user or non-user, and $O$ the event of an offer.

### 1. Write the offer rates

With $P(O\mid N)=r$,

$$
P(O\mid L)=2r,\qquad P(O\mid H)=4r.
$$

### 2. Find the overall offer probability

$$
P(O)=0.45r+0.30\times2r+0.25\times4r=(0.45+0.60+1.00)r=2.05r.
$$

### 3. Apply Bayes’ theorem

$$
P(H\mid O)=\frac{P(O\mid H)P(H)}{P(O)}=\frac{0.25\times4r}{2.05r}=\frac{1}{2.05}=\boxed{\frac{20}{41}\approx48.78\%}.
$$

The unknown base rate $r$ cancels, so only the ratios matter.

### 4. Interpret the result

Heavy users are only a quarter of the students, but each is four times as likely as a non-user to get an offer. Among students with offers, they make up almost half. A posterior is proportional to prior times likelihood: $0.25\times4=1.00$ against $0.60$ and $0.45$ for the other groups.

</details>
