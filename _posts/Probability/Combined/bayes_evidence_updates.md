# Bayes Evidence Updates

## Question

Answer each of the following:

1. Of 1000 coins, 999 are fair and 1 is double-headed. A random coin is flipped 10 times and shows heads every time. What is the probability that it is the double-headed coin? (Jane Street, Optiver)
2. The same question with 100 coins: 99 fair and 1 double-headed. (Jane Street, Citadel, SIG, Akuna Capital, Five Rings, Hudson River Trading, Transmarket Group, Two Sigma)
3. A bag has 98 fair coins, one double-headed coin and one double-tailed coin. A random coin is tossed once and lands heads. What is the probability that it is the double-headed coin? (Jane Street, Citadel, SIG, DRW, Five Rings, Hudson River Trading, Transmarket Group, Two Sigma, Worldquant)
4. You pick a fair four-sided die or a fair six-sided die with equal probability and roll a 2. What is the probability that you picked the four-sided die? (Jane Street)
5. Of all students, 45% do not use a prep service, 30% are light users and 25% are heavy users. Heavy users are twice as likely as light users to get an offer, and light users twice as likely as non-users. Given an offer, what is the probability that the student is a heavy user? (Citadel)

Assume random choices are uniform and flips and rolls are independent.

**Variant (SIG, Goldman Sachs, Hudson River Trading):** Three pancakes are burnt on both sides, on one side, and on neither side. One is placed on top at random, with a random side up, and the visible side is burnt. What is the probability that its other side is also burnt? (Two SIG questions ask this in slightly different words.)

**Variant (Goldman Sachs, IMC):** A room has 2 boys and 3 girls. A baby of unknown gender, equally likely boy or girl, is added. A baby chosen at random is a boy. What is the probability that the added baby is a boy?

**Variant (Goldman Sachs):** Of three coins, one is double-headed, one double-tailed and one fair. A random coin is flipped and shows heads. If the same coin is flipped again, what is the probability of heads?

**Variant (DRW):** Urn 1 has four 1-chips and six 10-chips; urn 2 has three 1-chips and seven 10-chips. You pick an urn at random and draw a 1-chip. You may draw a second chip from the same urn or the other one, and are paid its value. What is the expected payout under the best choice?

Difficulty: Medium (part 1 medium, part 2 medium, part 3 medium, part 4 easy, part 5 medium, SIG variant medium, new-firm variants medium).

## Hint

1. **Set up hypotheses:** Name the possible explanations and their prior probabilities before the evidence.
2. **Likelihoods:** For each hypothesis, find the probability of the observed evidence.
3. **Total probability:** Add prior times likelihood over all hypotheses to get the probability of the evidence.
4. **Update:** The posterior of a hypothesis is its share of that total. Unknown constants, such as a base offer rate, often cancel.
5. **Variant:** As in part 3, count sides rather than pancakes. How many burnt sides could be showing?
6. **Variants:** Update the hypothesis first (which baby, which coin, which urn), then average the next outcome over the posterior.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

| Part | Answer |
|---|---:|
| 1. 1000 coins, 10 heads | $\frac{1024}{2023}\approx50.62\%$ |
| 2. 100 coins, 10 heads | $\frac{1024}{1123}\approx91.18\%$ |
| 3. One head, double-tailed coin present | $\frac1{50}=2\%$ |
| 4. Four-sided die given a 2 | $\frac35=60\%$ |
| 5. Heavy user given an offer | $\frac{20}{41}\approx48.78\%$ |

### 1. Reminder: Bayes’ theorem

For hypotheses $A_i$ that cover all possibilities and evidence $E$,

$$
\boxed{P(A\mid E)=\frac{P(E\mid A)P(A)}{\sum_iP(E\mid A_i)P(A_i)}}.
$$

The denominator is the law of total probability.

### 2. Ten heads from 1000 or 100 coins

The double-headed coin gives 10 heads for sure; a fair coin does with probability $\frac1{1024}$:

$$
P=\frac{\frac1{1000}}{\frac1{1000}+\frac{999}{1000}\cdot\frac1{1024}}=\boxed{\frac{1024}{2023}},\qquad P=\frac{1024}{1024+99}=\boxed{\frac{1024}{1123}}.
$$

The evidence is 1,024 to 1 in favor of the double-headed coin. Against prior odds of 999 to 1 that barely tips the balance; against 99 to 1 it is decisive.

### 3. One head, with a double-tailed coin

$$
P=\frac{\frac1{100}\cdot1}{\frac{98}{100}\cdot\frac12+\frac1{100}\cdot1+\frac1{100}\cdot0}=\frac{1/100}{1/2}=\boxed{\frac1{50}}.
$$

Heads rules out the double-tailed coin but does not make the other 99 coins equally likely: the double-headed coin is twice as likely to show heads. Counting coin sides, 2 of the 100 heads sides belong to it.

### 4. Which die rolled a 2

$$
P=\frac{\frac12\cdot\frac14}{\frac12\cdot\frac14+\frac12\cdot\frac16}=\boxed{\frac35}.
$$

With equal priors, the posterior odds equal the likelihood ratio $\frac14:\frac16=3:2$.

### 5. Heavy users given an offer

With a non-user offer rate $r$, light and heavy users have rates $2r$ and $4r$:

$$
P=\frac{0.25\times4r}{0.45r+0.30\times2r+0.25\times4r}=\frac{1}{2.05}=\boxed{\frac{20}{41}}.
$$

The unknown $r$ cancels.

### 6. Interpret the result

Every part is prior times likelihood, normalized. A small prior can be overturned by strong evidence (part 2) or survive it (part 1), and evidence that rules out one hypothesis still reweights the others unevenly (part 3).

### 7. Variant: the burnt pancake

The visible side is equally likely to be any of the 6 pancake sides. Three of them are burnt, and two of those belong to the pancake burnt on both sides:

$$
P(\text{other side burnt}\mid\text{burnt side showing})=\boxed{\frac23}.
$$

The tempting answer $\frac12$ treats the two possible pancakes as equally likely. They are not: the double-burnt pancake shows a burnt side twice as often.

### 8. Variants: predicting after an update

**Babies.** A boy is drawn with probability $\frac36$ if the new baby is a boy and $\frac26$ if not, so $P(\text{boy added}\mid\text{boy drawn})=\frac{3/6}{3/6+2/6}=\boxed{\frac35}$.

**Coins.** After heads, the coin is double-headed with probability $\frac23$ and fair with probability $\frac13$, so the next flip is heads with probability $\frac23\cdot1+\frac13\cdot\frac12=\boxed{\frac56}$.

**Urns.** A 1-chip means urn 1 with probability $\frac{0.4}{0.4+0.3}=\frac47$. Staying gives $\frac47\cdot\frac{63}9+\frac37\cdot\frac{72}9=\frac{52}7\approx7.43$; switching gives $\frac47\cdot7.3+\frac37\cdot6.4\approx6.91$. Stay: $\boxed{\frac{52}7}$.

</details>
