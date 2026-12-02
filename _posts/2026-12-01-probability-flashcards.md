---
layout: distill
title: "Probability Flashcards by Difficulty"
description: Interview-style probability and logic puzzles as flashcards. Pick a question, then reveal hints one at a time or the full solution.
tags: Probability Quant Interview Puzzles
giscus_comments: false
date: 2026-12-01
featured: false
hidden: true  # exclude from the paginated /blog/ list; the post URL still works

authors:
  - name: Nam Tran
    url: "/"
    affiliations:
      name: MSE, NTU

_styles: >
  .fc-toolbar { display: flex; flex-wrap: wrap; align-items: center; gap: 0.5rem; margin: 1rem 0 1.25rem; padding: 0.75rem 1rem; background: #f0f4ff; border: 0.5px solid #d6defa; border-radius: 10px; }
  .fc-toolbar select { flex: 1 1 16rem; min-width: 0; padding: 0.4rem 0.5rem; border: 1px solid #c7d2f5; border-radius: 6px; background: #fff; font-size: 0.9rem; }
  .fc-toolbar select.fc-deck { flex: 0 0 auto; font-weight: 600; }
  .fc-counter { font-size: 0.8rem; color: #555; white-space: nowrap; }
  .fc-btn { border: 1px solid #5b7de8; background: #fff; color: #3c5bd0; border-radius: 6px; padding: 0.35rem 0.8rem; font-size: 0.85rem; font-weight: 600; cursor: pointer; }
  .fc-btn:hover { background: #e4eaff; }
  .fc-btn.fc-primary { background: #5b7de8; color: #fff; }
  .fc-btn.fc-primary:hover { background: #4a6bd6; }
  .fc-card { display: none; border: 0.5px solid #e0e0e0; border-radius: 10px; overflow: hidden; margin-bottom: 1.5rem; }
  .fc-card.active { display: block; }
  .fc-head { background: #f0f4ff; padding: 0.9rem 1.25rem; display: flex; align-items: center; gap: 0.75rem; border-bottom: 0.5px solid #e0e0e0; }
  .fc-badge { font-size: 0.7rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.07em; background: #5b7de8; color: #fff; padding: 2px 9px; border-radius: 20px; flex-shrink: 0; }
  .fc-title { font-size: 1.05rem; font-weight: 600; color: #1a1a2e; }
  .fc-question { padding: 1rem 1.5rem 0.25rem; }
  .fc-actions { display: flex; flex-wrap: wrap; gap: 0.5rem; padding: 0.5rem 1.5rem 1rem; }
  .fc-hint { display: none; margin: 0 1.5rem 1rem; padding: 0.75rem 1rem; background: #fff8e1; border: 1px solid #ffe082; border-radius: 6px; }
  .fc-hint.open { display: block; }
  .fc-hint li.fc-locked { display: none; }
  .fc-solution { display: none; margin: 0 1.5rem 1.25rem; padding: 0.75rem 1.1rem; background: #f0fff4; border: 1px solid #9ae6b4; border-radius: 6px; }
  .fc-solution.open { display: block; }
  .fc-label { font-size: 0.72rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.07em; color: #856404; margin-bottom: 0.4rem; }
  .fc-solution .fc-label { color: #276749; }
  .fc-solution h4 { font-size: 0.98rem; margin-top: 1.1rem; }
  .fc-keys { font-size: 0.78rem; color: #666; margin-top: -0.5rem; }
  .fc-keys kbd { font-size: 0.72rem; padding: 1px 5px; border: 1px solid #ccc; border-radius: 4px; background: #fafafa; }
  .fc-card table { width: 100%; border-collapse: collapse; margin: 0.75rem 0; font-size: 0.88rem; }
  .fc-card th { background: #f0f4ff; text-align: left; padding: 6px 9px; border: 1px solid #ddd; }
  .fc-card td { padding: 6px 9px; border: 1px solid #ddd; vertical-align: top; }
---


<script>
(function () {
  var all, cards = [], select, deckSel, counter, current = 0;

  function hintItems(card) {
    return card.querySelectorAll('.fc-hint li');
  }

  function resetCard(card) {
    var hint = card.querySelector('.fc-hint');
    var sol = card.querySelector('.fc-solution');
    hint.classList.remove('open');
    sol.classList.remove('open');
    hintItems(card).forEach(function (li) { li.classList.add('fc-locked'); });
    updateButtons(card);
  }

  function shownHints(card) {
    var n = 0;
    hintItems(card).forEach(function (li) { if (!li.classList.contains('fc-locked')) n++; });
    return n;
  }

  function updateButtons(card) {
    var hBtn = card.querySelector('.fc-hint-btn');
    var sBtn = card.querySelector('.fc-sol-btn');
    var total = hintItems(card).length;
    var shown = card.querySelector('.fc-hint').classList.contains('open') ? shownHints(card) : 0;
    if (shown === 0) hBtn.textContent = 'Show hint 1 of ' + total;
    else if (shown < total) hBtn.textContent = 'Next hint (' + (shown + 1) + ' of ' + total + ')';
    else hBtn.textContent = 'Hide hints';
    sBtn.textContent = card.querySelector('.fc-solution').classList.contains('open') ? 'Hide solution' : 'Show solution';
  }

  function nextHint(card) {
    var hint = card.querySelector('.fc-hint');
    var items = hintItems(card);
    var shown = hint.classList.contains('open') ? shownHints(card) : 0;
    if (shown >= items.length) {          // all shown: hide again
      hint.classList.remove('open');
      items.forEach(function (li) { li.classList.add('fc-locked'); });
    } else {
      hint.classList.add('open');
      items[shown].classList.remove('fc-locked');
    }
    updateButtons(card);
  }

  function toggleSolution(card) {
    card.querySelector('.fc-solution').classList.toggle('open');
    updateButtons(card);
  }

  function show(i) {
    if (!cards.length) return;
    current = (i + cards.length) % cards.length;
    all.forEach(function (c) {
      if (c === cards[current]) { c.classList.add('active'); } else if (c.classList.contains('active')) { c.classList.remove('active'); resetCard(c); }
    });
    select.value = String(current);
    counter.textContent = (current + 1) + ' / ' + cards.length;
    if (history.replaceState) history.replaceState(null, '', '#' + cards[current].id);
  }

  // Show only the cards of one deck ('all' for every deck) and rebuild the question list.
  function setDeck(deck, keepId) {
    deckSel.value = deck;
    cards = all.filter(function (c) { return deck === 'all' || c.getAttribute('data-deck') === deck; });
    select.innerHTML = '';
    cards.forEach(function (c, k) {
      var opt = document.createElement('option');
      opt.value = String(k);
      opt.textContent = (k + 1) + '. ' + (deck === 'all' ? '[' + c.getAttribute('data-deck-label') + '] ' : '') + c.getAttribute('data-title');
      select.appendChild(opt);
    });
    var start = 0;
    cards.forEach(function (c, k) { if (c.id === keepId) start = k; });
    show(start);
  }

  document.addEventListener('DOMContentLoaded', function () {
    all = Array.prototype.slice.call(document.querySelectorAll('.fc-card'));
    select = document.getElementById('fc-select');
    deckSel = document.getElementById('fc-deck');
    counter = document.getElementById('fc-counter');
    if (!all.length) return;
    var decks = [], labels = {}, counts = {};
    all.forEach(function (card) {
      var d = card.getAttribute('data-deck');
      if (!(d in counts)) { decks.push(d); counts[d] = 0; labels[d] = card.getAttribute('data-deck-label'); }
      counts[d]++;
      card.querySelector('.fc-hint-btn').addEventListener('click', function () { nextHint(card); });
      card.querySelector('.fc-sol-btn').addEventListener('click', function () { toggleSolution(card); });
      resetCard(card);
    });
    [['all', 'All decks (' + all.length + ')']].concat(decks.map(function (d) { return [d, labels[d] + ' (' + counts[d] + ')']; }))
      .forEach(function (o) {
        var opt = document.createElement('option');
        opt.value = o[0]; opt.textContent = o[1];
        deckSel.appendChild(opt);
      });
    deckSel.addEventListener('change', function () {
      var cur = cards[current];
      setDeck(deckSel.value, cur ? cur.id : null);
    });
    select.addEventListener('change', function () { show(parseInt(select.value, 10)); });
    document.getElementById('fc-prev').addEventListener('click', function () { show(current - 1); });
    document.getElementById('fc-next').addEventListener('click', function () { show(current + 1); });
    document.getElementById('fc-random').addEventListener('click', function () {
      var j = current;
      while (cards.length > 1 && j === current) j = Math.floor(Math.random() * cards.length);
      show(j);
    });
    document.addEventListener('keydown', function (e) {
      var tag = (e.target.tagName || '').toLowerCase();
      if (tag === 'select' || tag === 'input' || tag === 'textarea' || e.metaKey || e.ctrlKey || e.altKey) return;
      if (e.key === 'ArrowRight') show(current + 1);
      else if (e.key === 'ArrowLeft') show(current - 1);
      else if (e.key === 'h' || e.key === 'H') nextHint(cards[current]);
      else if (e.key === 's' || e.key === 'S') toggleSolution(cards[current]);
      else if (e.key === 'r' || e.key === 'R') document.getElementById('fc-random').click();
    });
    setDeck('all', window.location.hash.slice(1));
  });
})();
</script>


<div class="fc-toolbar">
  <select id="fc-deck" class="fc-deck" aria-label="Choose a deck"></select>
  <button type="button" class="fc-btn" id="fc-prev" aria-label="Previous question">&#8592; Prev</button>
  <select id="fc-select" aria-label="Choose a question"></select>
  <button type="button" class="fc-btn" id="fc-next" aria-label="Next question">Next &#8594;</button>
  <button type="button" class="fc-btn fc-primary" id="fc-random">Random</button>
  <span class="fc-counter" id="fc-counter"></span>
</div>

<p class="fc-keys">Keyboard: <kbd>&#8592;</kbd> <kbd>&#8594;</kbd> previous / next, <kbd>H</kbd> next hint, <kbd>S</kbd> solution, <kbd>R</kbd> random.</p>


<div class="fc-card" id="above-seven-hills" data-title="Above Seven Hills" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 1</span><span class="fc-title">Above Seven Hills</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. Find the smallest integer $$n$$ with $$77n\ge700000$$, that is, the smallest multiple of 77 that is at least 700000. Explain why no smaller multiple of 77 works.
2. Find the smallest multiple of 77 that is not less than 70000.

Assume $$n$$ is a positive integer.

**Variant (Old Mission):** In 2000 a Big Mac cost 89 cents. With a 20-dollar bill, you can buy $$x$$ Big Macs and have $$y$$ cents left over. Compute $$xy$$.

Asked at: Optiver, Old Mission.
Difficulty: Easy (part 1 easy, part 2 easy, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Divide the target by 77. What does the quotient tell you about which multiples lie below and above the target?
2. Do the division by hand: $$77=7\times11$$, so you can divide by 7 and then by 11, or use $$77\times9=693$$ to get started.
3. Round the quotient up, then check the multiple just below the target to show it falls short.
4. **Variants:** Twenty dollars is 2000 cents. Divide with remainder.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Smallest $$n$$ | Smallest multiple |
|---|---:|---:|
| 1. At least 700000 | $$9091$$ | $$700007$$ |
| 2. At least 70000 | $$910$$ | $$70070$$ |

#### 1. Reduce to a division {#fc-above-seven-hills-s1}

The smallest multiple of 77 that is at least $$T$$ is $$77\left\lceil\frac T{77}\right\rceil$$: round the quotient up to the next whole number.

#### 2. Divide 700000 by 77 {#fc-above-seven-hills-s2}

Since $$77\times9=693$$, we get $$77\times9000=693000$$, leaving $$700000-693000=7000$$. Then $$77\times90=6930$$ leaves $$70$$, which is less than 77. So

$$
700000=77\times9090+70,\qquad\frac{700000}{77}\approx9090.9.
$$

#### 3. Answer part 1 {#fc-above-seven-hills-s3}

Rounding up gives $$n=9091$$ and

$$
77\times9091=699930+77=\boxed{700007}.
$$

No smaller multiple works: the one before it is $$77\times9090=699930$$, which is 70 short of 700000.

#### 4. Answer part 2 {#fc-above-seven-hills-s4}

Dividing by 10 in Step 2, $$70000=77\times909+7$$, since $$77\times909=69993$$. Rounding up gives $$n=910$$:

$$
77\times910=\boxed{70070}.
$$

The previous multiple, 69993, is 7 short.

#### 5. Interpret the result {#fc-above-seven-hills-s5}

Both answers follow from the remainder: the target exceeds a multiple of 77 by the remainder $$r$$, so you need $$77-r$$ more to reach the next multiple. In part 1, $$77-70=7$$ gives 700007; in part 2, $$77-7=70$$ gives 70070. A quick check is that 700007 and 70070 are both divisible by 7 and by 11.

#### 6. Variant: division with remainder {#fc-above-seven-hills-s6}

$$2000=89\times22+42$$, so $$x=22$$, $$y=42$$ and $$xy=\boxed{924}$$.

</div>
</div>


<div class="fc-card" id="age-circle-riddle" data-title="Age Circle Riddle" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 2</span><span class="fc-title">Age Circle Riddle</span></div>
<div class="fc-question" markdown="1">

Seven individuals, each with a unique age, are seated at random around a circular table with seven seats. Find the probability that they position themselves in order of increasing age, disregarding the direction.

Asked at: Jane Street, Optiver, Worldquant, Belvedere Trading, Goldman Sachs, IMC.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Label the people $$1,2,\ldots,7$$, from youngest to oldest.
2. Use the youngest person as your starting point and read clockwise. How many ways can the other six people be arranged?
3. Count the orders that satisfy the question. Increasing age can run either clockwise or counterclockwise, starting from the youngest person.
4. Divide the number of favorable arrangements by the total number of equally likely circular arrangements.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Label the people by age {#fc-age-circle-riddle-s1}

Label the seven people $$1,2,\ldots,7$$, from youngest to oldest. Since every age is unique, their age order is unambiguous.

“Disregarding the direction” means that increasing age order can run clockwise or counterclockwise, starting from the youngest person and ending at the oldest.

#### 2. Count the circular arrangements {#fc-age-circle-riddle-s2}

The key idea is that **rotating everyone around the table does not change their order relative to one another**.

For example, with three people, these clockwise lists describe the same circular arrangement:

$$
A,B,C \qquad B,C,A \qquad C,A,B.
$$

We simply started reading at a different person. In every list, $$B$$ comes immediately after $$A$$, $$C$$ after $$B$$, and $$A$$ after $$C$$ around the circle.

We can count the circular arrangements of seven people in two equivalent ways.

**Method 1: Fix the youngest person as the starting point.**

Use person $$1$$ as our reference point. Moving clockwise from that person:

- The next position can contain any of the 6 remaining people.
- The following position can contain any of the 5 remaining people.
- The remaining positions have 4, 3, 2, and 1 choices, respectively.

Multiplying gives

$$
6\times5\times4\times3\times2\times1=6!=720.
$$

Every circular order is counted exactly once because we always start at person $$1$$ and read clockwise.

**Method 2: Count numbered seats, then remove repeated rotations.**

If the seven seats are numbered, there are

$$
7!=5040
$$

ways to seat the seven people. Each circular order appears 7 times in this count, once for each possible seat occupied by person $$1$$. Therefore, the number of circular arrangements is

$$
\frac{7!}{7}=6!=720.
$$

These circular arrangements are equally likely because each corresponds to the same number of numbered-seat arrangements.

#### 3. Count the favorable arrangements {#fc-age-circle-riddle-s3}

Reading clockwise from the youngest person, exactly two circular orders satisfy the condition:

- Increasing age clockwise: $$1,2,3,4,5,6,7$$.
- Increasing age counterclockwise: $$1,7,6,5,4,3,2$$.

We counted clockwise and counterclockwise orders separately in the total, so both are included as favorable outcomes.

#### 4. Calculate the probability {#fc-age-circle-riddle-s4}

$$
P=\frac{\text{favorable circular arrangements}}{\text{all circular arrangements}}
=\frac{2}{6!}
=\frac{2}{720}
=\boxed{\frac1{360}\approx0.278\%}.
$$

Alternatively, with numbered seats, the youngest person can occupy any of 7 seats, and there are 2 acceptable directions for each choice. This gives the same probability:

$$
P=\frac{7\times2}{7!}=\frac1{360}.
$$

</div>
</div>


<div class="fc-card" id="at-least-once-odds" data-title="At Least Once Odds" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 3</span><span class="fc-title">At Least Once Odds</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. Which game gives a better chance: rolling one die 4 times and needing at least one 6, or rolling two dice 24 times and needing at least one double 6? Answer 1, 2, or 3 if equal. (Jane Street, Goldman Sachs)
2. An archer hits with probability $$\frac34$$ per shot. What is the probability of at least one hit in 3 shots? (Citadel, Belvedere Trading)
3. Three darts land uniformly on a dartboard of radius 3 ft. What is the probability that at least one lands within 1 ft of the center? (Citadel, Belvedere Trading, DRW)
4. Alex rolls two dice $$n$$ times. What is the largest $$n$$ for which the probability of a total of 4 or less on at least one roll is below 0.5? (Citadel)

Assume all attempts are independent.

**Variant (IMC):** A bag holds 6 marbles of different colors, including blue and green. You draw 4 times with replacement. What is the probability of seeing at least one blue and at least one green?

**Variant (Old Mission):** At a college, 30% of students major in English, 45% in History and 15% in both. What percentage major in neither?

Difficulty: Easy (part 1 easy, part 2 easy, part 3 easy, part 4 easy, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Complement:** “At least once” is the complement of “never”. With success probability $$s$$ per attempt, what is the probability of never succeeding in $$n$$ attempts?
2. **Single-attempt probabilities:** Find $$s$$ in each part: a 6, a double 6, a hit, landing in the inner circle (use areas), a total of 4 or less.
3. **Comparing:** Compute $$1-(1-s)^n$$ for each case. In part 4, test small $$n$$.
4. **Variants:** “At least one of each” and “neither” call for inclusion-exclusion on the complements.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Better game | Game 1 ($$51.77\%$$ vs. $$49.14\%$$) |
| 2. Archer, 3 shots | $$\frac{63}{64}\approx98.44\%$$ |
| 3. Dart in the inner circle | $$\frac{217}{729}\approx29.77\%$$ |
| 4. Largest $$n$$ below 0.5 | $$3$$ |

#### 1. Reminder: the complement rule {#fc-at-least-once-odds-s1}

$$
\boxed{P(\text{at least one success in }n)=1-(1-s)^n}.
$$

#### 2. The two dice games {#fc-at-least-once-odds-s2}

$$
1-\left(\frac56\right)^4=\frac{671}{1296}\approx51.77\%,\qquad 1-\left(\frac{35}{36}\right)^{24}\approx49.14\%.
$$

So the first game is better: $$\boxed{1}$$.

#### 3. The archer {#fc-at-least-once-odds-s3}

$$
1-\left(\frac14\right)^3=\boxed{\frac{63}{64}}.
$$

#### 4. The darts {#fc-at-least-once-odds-s4}

A uniform dart lands in the inner circle with probability $$\frac{\pi\cdot1^2}{\pi\cdot3^2}=\frac19$$:

$$
1-\left(\frac89\right)^3=\boxed{\frac{217}{729}}.
$$

#### 5. Totals of 4 or less {#fc-at-least-once-odds-s5}

Six of the 36 outcomes total 4 or less, so $$s=\frac16$$. Then $$1-\left(\frac56\right)^3\approx0.421$$ and $$1-\left(\frac56\right)^4\approx0.518$$, so the largest $$n$$ is $$\boxed{3}$$.

#### 6. Why the dice games are not equal {#fc-at-least-once-odds-s6}

Multiplying, $$4\times\frac16=24\times\frac1{36}=\frac23$$, suggests the dice games are equal. That product is the expected **number** of successes, which counts games with several successes more than once. The complement rule gives the probability of at least one, and there the games differ. This is the Chevalier de Méré’s historical puzzle.

#### 7. Variants: inclusion-exclusion {#fc-at-least-once-odds-s7}

**Blue and green.** Missing blue has probability $$\left(\frac56\right)^4$$, missing green the same, and missing both $$\left(\frac46\right)^4$$:

$$
1-2\left(\frac56\right)^4+\left(\frac46\right)^4=\boxed{\frac{151}{648}}\approx23.3\%.
$$

**Majors.** $$30\%+45\%-15\%=60\%$$ major in at least one subject, so $$\boxed{40\%}$$ major in neither.

</div>
</div>


<div class="fc-card" id="binary-fifteen-quest" data-title="Binary Fifteen Quest" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 4</span><span class="fc-title">Binary Fifteen Quest</span></div>
<div class="fc-question" markdown="1">

Identify the smallest positive multiple of 15 that is composed solely of the digits 1 and 0.

The number is written in ordinary decimal notation; only its digits are restricted to 0 and 1.

Asked at: Jane Street.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Since $$15=3\times5$$, and 3 and 5 are coprime, a number is divisible by 15 exactly when it is divisible by both 3 and 5.
2. Use the divisibility rule for 5 to determine the final digit.
3. Use the divisibility rule for 3: the sum of the digits must be divisible by 3. What does the digit sum count when only 0s and 1s are allowed?
4. Determine the minimum number of digits needed, then find the smallest arrangement satisfying both rules.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Apply the divisibility rule for 5 {#fc-binary-fifteen-quest-s1}

A decimal number is divisible by 5 if its final digit is 0 or 5. Since only 0 and 1 are allowed, our number must end in **0**.

#### 2. Apply the divisibility rule for 3 {#fc-binary-fifteen-quest-s2}

A number is divisible by 3 if its digit sum is divisible by 3.

With only 0s and 1s, the digit sum equals the number of 1s. Therefore, the number of 1s must be a multiple of 3.

The number must be positive, so it cannot consist entirely of zeros. It needs at least one 1, and the smallest positive multiple of 3 is 3. Thus it must contain **at least three 1s**.

#### 3. Find the smallest possible number {#fc-binary-fifteen-quest-s3}

We need at least three 1s and a final 0, so at least four digits are required.

With exactly four digits, the only arrangement containing three 1s and ending in 0 is

$$
1110.
$$

No positive number with fewer digits can satisfy both requirements. Any number with more digits, written without leading zeros, is larger. Therefore, this is the smallest candidate.

#### 4. Verify the answer {#fc-binary-fifteen-quest-s4}

The digit sum is $$1+1+1+0=3$$, so 1110 is divisible by 3. It ends in 0, so it is divisible by 5. Indeed,

$$
1110=15\times74.
$$

The smallest positive multiple is therefore

$$
\boxed{1110}.
$$

</div>
</div>


<div class="fc-card" id="binomial-head-counts" data-title="Binomial Head Counts" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 5</span><span class="fc-title">Binomial Head Counts</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. A fair coin is flipped 9 times. What is the probability of exactly 4 heads? (Jane Street)
2. A fair coin is tossed 10 times. What is the probability of at most 4 heads? (Citadel)
3. A fair six-sided die is rolled 6 times, and a roll is a success if it shows a prime. What is the probability of exactly 3 successes? (Optiver)
4. Three fair six-sided dice are rolled. What is the probability that the product of the three numbers is prime? (Optiver)

Assume all flips and rolls are independent, and 1 is not prime.

**Variant (DRW):** A fair coin is tossed 3 times. What is the probability of exactly two heads?

**Variant (Goldman Sachs):** A fair coin is tossed 4 times. What is the probability of the sequence HTHT?

**Variant (Old Mission):** What is the probability that 4 tosses all show the same side?

Difficulty: Easy (part 1 easy, part 2 easy, part 3 easy, part 4 easy, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Counting sequences:** How many sequences of $$n$$ trials have exactly $$k$$ successes? Use combinations.
2. **Binomial probability:** With success probability $$p$$, each such sequence has probability $$p^k(1-p)^{n-k}$$.
3. **Prime dice:** Which faces are prime? What is the success probability?
4. **Prime product:** A product is prime only if one factor is prime and the others are 1. Count those outcomes directly.
5. **Variants:** A specific sequence of $$n$$ fair tosses has probability $$2^{-n}$$; count the sequences you want.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Exactly 4 heads in 9 | $$\frac{63}{256}\approx24.61\%$$ |
| 2. At most 4 heads in 10 | $$\frac{193}{512}\approx37.70\%$$ |
| 3. Exactly 3 prime rolls in 6 | $$\frac5{16}=31.25\%$$ |
| 4. Prime product of three dice | $$\frac1{24}\approx4.17\%$$ |

#### 1. Reminder: the binomial formula {#fc-binomial-head-counts-s1}

For $$n$$ independent trials with success probability $$p$$,

$$
\boxed{P(\text{exactly }k\text{ successes})=\binom nk p^k(1-p)^{n-k}}.
$$

We use combinations because only which trials succeed matters, not the order in which we choose them.

#### 2. Exactly 4 heads in 9 flips {#fc-binomial-head-counts-s2}

$$
\binom94\left(\frac12\right)^9=\frac{126}{512}=\boxed{\frac{63}{256}}.
$$

#### 3. At most 4 heads in 10 flips {#fc-binomial-head-counts-s3}

$$
\frac{\binom{10}0+\binom{10}1+\binom{10}2+\binom{10}3+\binom{10}4}{2^{10}}=\frac{1+10+45+120+210}{1024}=\boxed{\frac{193}{512}}.
$$

By symmetry this is also $$\frac12\left(1-P(5\text{ heads})\right)=\frac12\left(1-\frac{252}{1024}\right)$$.

#### 4. Exactly 3 prime rolls in 6 {#fc-binomial-head-counts-s4}

The primes 2, 3 and 5 give success probability $$\frac12$$, so this is a coin-flip problem:

$$
\binom63\left(\frac12\right)^6=\frac{20}{64}=\boxed{\frac5{16}}.
$$

#### 5. A prime product of three dice {#fc-binomial-head-counts-s5}

Two dice must show 1 and the third 2, 3 or 5: $$3\times3=9$$ of 216 outcomes:

$$
\frac9{216}=\boxed{\frac1{24}}.
$$

#### 6. Interpret the result {#fc-binomial-head-counts-s6}

Parts 1 to 3 are the same binomial count with different $$n$$ and $$k$$; a die with half its faces prime behaves exactly like a fair coin. Part 4 is the reminder that a prime product is a very special event, not “each factor is prime”.

#### 7. Variants: small binomial counts {#fc-binomial-head-counts-s7}

- **Two heads in three:** $$\binom32/8=\boxed{\frac38}$$.
- **HTHT:** one sequence of 16: $$\boxed{\frac1{16}}$$.
- **All four the same:** HHHH or TTTT: $$\frac2{16}=\boxed{\frac18}$$.

</div>
</div>


<div class="fc-card" id="canoe-clock-conundrum" data-title="Canoe Clock Conundrum" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 6</span><span class="fc-title">Canoe Clock Conundrum</span></div>
<div class="fc-question" markdown="1">

Friends paddle upstream from their campsite for 3 hours, then turn and paddle downstream for 5 hours, ending 32 miles downstream of the campsite. The next day they paddle upstream from that point back to the campsite, arriving at 7:00 pm (1900). The river flows at 2 mph, and they row at a constant $$x$$ mph in still water, so they move at $$x-2$$ upstream and $$x+2$$ downstream. At what time did they leave on the return journey? Give the answer in military time (for example, 4:30 pm is 1630).

Assume the speeds are constant and turning around takes no time.

Asked at: Optiver.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Write the net downstream distance after the first day in terms of $$x$$, and set it equal to 32.
2. Solve for $$x$$.
3. Find the time needed to paddle 32 miles upstream, then subtract it from 1900.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Write the first day’s displacement {#fc-canoe-clock-conundrum-s1}

Upstream for 3 hours moves them $$3(x-2)$$ miles up; downstream for 5 hours moves them $$5(x+2)$$ miles down. The net position downstream of the campsite is

$$
5(x+2)-3(x-2)=2x+16.
$$

#### 2. Solve for the rowing speed {#fc-canoe-clock-conundrum-s2}

$$
2x+16=32\quad\Longrightarrow\quad x=8\text{ mph}.
$$

#### 3. Find the return time {#fc-canoe-clock-conundrum-s3}

Upstream they move at $$8-2=6$$ mph, so 32 miles take

$$
\frac{32}6=5\tfrac13\text{ hours}=5\text{ h }20\text{ min}.
$$

#### 4. Calculate the departure time {#fc-canoe-clock-conundrum-s4}

$$
19{:}00-5{:}20=13{:}40\quad\Longrightarrow\quad\boxed{1340}.
$$

#### 5. Interpret the result {#fc-canoe-clock-conundrum-s5}

The key step is to use the **net** displacement: the 3 hours upstream partly cancel the 5 hours downstream. Treating 32 miles as the downstream distance alone would give $$x=4.4$$ and the wrong answer.

</div>
</div>


<div class="fc-card" id="card-flip-gambit" data-title="Card Flip Gambit" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 7</span><span class="fc-title">Card Flip Gambit</span></div>
<div class="fc-question" markdown="1">

You are participating in a card game at a casino involving a standard deck of 52 cards arranged face down. Each round, you flip over two cards; if both cards are black, they go to the dealer’s collection, if both are red, they go to your collection, otherwise, they are discarded. This continues for 26 rounds until all the cards are used. If your collection has more cards, you earn 10. Otherwise, if you lose or tie, you receive nothing. What is the fair value of playing this game?

**Variant (Squarepoint Capital):** A shuffled deck is dealt in pairs. Two reds score a point for you, two blacks a point for your opponent, mixed pairs are discarded. Whoever has more points at the end wins 1 from the other. What is the expected value of the game?

Asked at: Jane Street, Squarepoint Capital.
Difficulty: Easy (main question easy, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. A standard deck contains the same number of red and black cards.
2. Each discarded mixed pair removes one red card and one black card. How does this affect the balance between the two colors?
3. Let $$R$$, $$B$$, and $$M$$ count red-red, black-black, and mixed pairs. Write an equation counting all red cards and another counting all black cards.
4. Compare the equations to determine whether your collection can ever exceed the dealer’s. Then calculate the expected payout.
5. **Variants:** Use the same balance argument as the main question.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Count the pair types {#fc-card-flip-gambit-s1}

Let:

- $$R$$ be the number of red-red pairs, which go to your collection.
- $$B$$ be the number of black-black pairs, which go to the dealer’s collection.
- $$M$$ be the number of mixed pairs, which are discarded.

All 52 cards are used, and the deck contains 26 red cards and 26 black cards.

#### 2. Count each color {#fc-card-flip-gambit-s2}

Each red-red pair uses two red cards, and each mixed pair uses one red card. Therefore,

$$
2R+M=26.
$$

Likewise, each black-black pair uses two black cards, and each mixed pair uses one black card:

$$
2B+M=26.
$$

Subtracting the equations gives

$$
2R-2B=0
\quad\Longrightarrow\quad R=B.
$$

#### 3. Compare the collections {#fc-card-flip-gambit-s3}

You collect $$2R$$ cards, while the dealer collects $$2B$$. Since $$R=B$$, the collections always have the same size.

An intuitive explanation is that every discarded pair removes exactly one card of each color. Because the deck starts with equal numbers of red and black cards, equal numbers of each color remain in the two collections when all cards have been used.

Thus **every game ends in a tie**, regardless of the deck order.

#### 4. Calculate the fair value {#fc-card-flip-gambit-s4}

You receive 10 only if your collection is larger. That event is impossible, and a tie pays nothing. Hence,

$$
\mathbb E[\text{payout}]
=10\,P(\text{win})+0\,P(\text{lose or tie})
=10\times0+0\times1
=\boxed{0}.
$$

The fair entry price, defined as the expected payout, is therefore **0**.

#### 5. Variant: winner takes 1 {#fc-card-flip-gambit-s5}

The red-red and black-black counts are always equal, so every game is a tie and the expected value is $$\boxed{0}$$.

</div>
</div>


<div class="fc-card" id="card-gamble-value" data-title="Card Gamble Value" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 8</span><span class="fc-title">Card Gamble Value</span></div>
<div class="fc-question" markdown="1">

You have ten cards, each numbered from 1 to 10, placed face down. You randomly pick one card and see its number. You can either receive a payment of 3.50 or take the card’s number as your payout. What is the fair value for participating in this game?

Asked at: Jane Street.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. You see the card’s number before choosing your payout. For each number, which option pays more?
2. Separate the cards into those for which you take the fixed payment and those for which you take the card’s number.
3. Each card is equally likely. Average the payouts under your optimal choices to find the fair entry price.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Choose the better payout after seeing the card {#fc-card-gamble-value-s1}

Let $$X$$ be the card’s number. Your optimal payout is

$$
\max(3.50,X).
$$

- For cards 1, 2, and 3, take the fixed payment of 3.50.
- For cards 4 through 10, take the card’s number.

The choice is made after observing the card, so you can choose differently for different outcomes.

#### 2. Calculate the expected payout {#fc-card-gamble-value-s2}

Each card has probability $$1/10$$. Therefore,

$$
\begin{aligned}
\mathbb E[\text{payout}]
&=\frac1{10}\sum_{k=1}^{10}\max(3.50,k)\\
&=\frac{3(3.50)+(4+5+6+7+8+9+10)}{10}\\
&=\frac{10.50+49}{10}\\
&=\boxed{5.95}.
\end{aligned}
$$

#### 3. Interpret the fair value {#fc-card-gamble-value-s3}

The fair entry price is the expected payout, so it is **5.95**. Paying this amount gives an expected net profit of zero:

$$
\mathbb E[\text{net profit}]=5.95-5.95=0.
$$

</div>
</div>


<div class="fc-card" id="cheesecake-geometry" data-title="Cheesecake Geometry" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 9</span><span class="fc-title">Cheesecake Geometry</span></div>
<div class="fc-question" markdown="1">

How can a round cheesecake be cut with exactly three straight cuts to produce eight identical pieces?

Assume the cheesecake is a solid cylinder of uniform height, each cut is a single flat plane, and the pieces are not moved between cuts. “Identical” means congruent: the same shape and size.

Asked at: Citadel.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Try using only vertical cuts, looking down from above. What is the most pieces three straight lines can make in a disc, and can they all be equal?
2. A cut does not have to be vertical. Which direction has not been used yet?
3. First make 4 equal pieces with two cuts, then think about how one more cut could double every piece at once.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Why vertical cuts alone fail {#fc-cheesecake-geometry-s1}

Seen from above, three vertical cuts are three straight lines across a disc. Three lines can make at most 7 regions, and those regions are not all the same shape. Three lines through the center make only 6 equal wedges. So eight identical pieces need a different idea.

#### 2. Make four equal wedges {#fc-cheesecake-geometry-s2}

Cut vertically through the center, then cut vertically through the center again at a right angle to the first cut. This gives 4 identical quarter-wedges, each a quarter of the cylinder.

#### 3. Use the third dimension {#fc-cheesecake-geometry-s3}

Make the third cut **horizontal**, parallel to the base and exactly halfway up the cake. It passes through all four wedges at once and splits each into a top half and a bottom half of the same shape.

#### 4. State the answer {#fc-cheesecake-geometry-s4}

$$
\boxed{\text{two perpendicular vertical cuts through the center, then one horizontal cut halfway up}}
$$

This gives 8 congruent pieces, each a quarter-wedge of half the height.

#### 5. Interpret the result {#fc-cheesecake-geometry-s5}

The trick is to stop thinking of the cake as a flat disc. A horizontal plane meets every existing piece, so a single cut can double the number of pieces, which no vertical cut can do here.

</div>
</div>


<div class="fc-card" id="cinema-seat-shuffle" data-title="Cinema Seat Shuffle" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 10</span><span class="fc-title">Cinema Seat Shuffle</span></div>
<div class="fc-question" markdown="1">

You take 10 students, 5 boys and 5 girls, to the cinema, where they sit in one row of 10 seats. No two children of the same gender may sit next to each other. In how many different ways can the students be seated?

Assume the students are distinct people, and seatings differ if any student is in a different seat.

Asked at: Citadel.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. With 5 boys and 5 girls in 10 seats and no two of the same gender adjacent, what must the pattern of genders look like?
2. How many gender patterns are possible?
3. For a fixed pattern, in how many ways can the boys fill their seats? The girls?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Find the gender patterns {#fc-cinema-seat-shuffle-s1}

Adjacent seats must alternate genders, so the row is either

$$
BGBGBGBGBG\quad\text{or}\quad GBGBGBGBGB.
$$

Both use exactly 5 boys and 5 girls, so both are valid. There are **2** patterns.

#### 2. Place the boys and girls {#fc-cinema-seat-shuffle-s2}

For a fixed pattern, the 5 boys fill the 5 boys’ seats in $$5!$$ ways and the 5 girls fill the girls’ seats in $$5!$$ ways. These choices are independent, so they multiply.

#### 3. Count the seatings {#fc-cinema-seat-shuffle-s3}

$$
2\times5!\times5!=2\times120\times120=\boxed{28800}.
$$

#### 4. Interpret the result {#fc-cinema-seat-shuffle-s4}

Out of $$10!=3628800$$ unrestricted seatings, only $$\frac{28800}{3628800}=\frac1{126}$$ alternate. With unequal numbers, for example 6 boys and 4 girls, alternation would be impossible: equal numbers allow either gender to start, which is where the factor 2 comes from.

</div>
</div>


<div class="fc-card" id="circular-puzzle-quandary" data-title="Circular Puzzle Quandary" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 11</span><span class="fc-title">Circular Puzzle Quandary</span></div>
<div class="fc-question" markdown="1">

Five people labeled 1, 2, 3, 4, 5 sit at a round table with 5 chairs. Person 4 sits directly to the right of 2, and 2 sits directly to the right of 5. Person 1 does not sit next to 2 or 5. Who sits directly to the left of 5?

Assume “directly to the right of” refers to the same direction around the table each time, and every seat has exactly two neighbors.

Asked at: Optiver.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. The first two conditions fix a block of three consecutive people. Which order are they in?
2. Two seats remain, one next to 4 and one next to 5. Which of them can person 1 take?
3. Place person 3 and read off the neighbor on 5’s left.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Build the fixed block {#fc-circular-puzzle-quandary-s1}

2 is directly to the right of 5, and 4 is directly to the right of 2. Going around the table in the “right” direction, three consecutive seats are

$$
5,\ 2,\ 4.
$$

#### 2. Place person 1 {#fc-circular-puzzle-quandary-s2}

The two remaining seats are the one after 4 and the one between that seat and 5. The seat next to 5 would make 1 a neighbor of 5, which is not allowed. So 1 sits next to 4, and 1 is then adjacent to 4 and the last seat, not to 2 or 5.

#### 3. Place person 3 {#fc-circular-puzzle-quandary-s3}

Person 3 takes the last seat, which is next to 5 on the side opposite 2. Going around: $$5,2,4,1,3$$, and back to 5.

#### 4. State the answer {#fc-circular-puzzle-quandary-s4}

5’s two neighbors are 2, on the right, and 3, on the other side. So the person directly to the left of 5 is

$$
\boxed{3}.
$$

#### 5. Interpret the result {#fc-circular-puzzle-quandary-s5}

The arrangement is forced up to rotation: the two “right of” conditions fix a block, and the adjacency condition leaves only one seat for person 1. Whatever orientation you use for “right”, the answer is the same because the conditions use it consistently.

</div>
</div>


<div class="fc-card" id="clockface-clash" data-title="Clockface Clash" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 12</span><span class="fc-title">Clockface Clash</span></div>
<div class="fc-question" markdown="1">

Find the angle, in degrees, between the hour and minute hands of a standard clock at each of the following times:

1. 9:45 PM.
2. 3:15 PM.

Assume both hands move continuously at constant speeds, and report the smaller of the two angles the hands make, so the answer lies between 0° and 180°.

Asked at: Jane Street, Optiver, Akuna Capital, Belvedere Trading, DRW, Old Mission.
Difficulty: Easy (part 1 easy, part 2 easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. How many degrees does the minute hand move per minute? How many does the hour hand move per hour, and therefore per minute?
2. Measure each hand’s position clockwise from 12 at the given time. Remember that the hour hand has moved past the hour mark.
3. Take the absolute difference of the two positions. If it exceeds 180°, subtract it from 360°.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Time | Angle |
|---|---:|
| 9:45 | $$22.5^\circ$$ |
| 3:15 | $$7.5^\circ$$ |

#### 1. Find the speed of each hand {#fc-clockface-clash-s1}

The minute hand completes $$360^\circ$$ in 60 minutes, so it moves

$$
\frac{360^\circ}{60}=6^\circ\text{ per minute}.
$$

The hour hand completes $$360^\circ$$ in 12 hours, which is $$30^\circ$$ per hour, or

$$
\frac{30^\circ}{60}=0.5^\circ\text{ per minute}.
$$

#### 2. Write a general position formula {#fc-clockface-clash-s2}

At $$H$$ hours and $$M$$ minutes, measured clockwise from 12,

$$
\text{minute hand}=6M,\qquad \text{hour hand}=30H+0.5M.
$$

The hour hand term $$0.5M$$ is the part that is easy to forget: the hour hand does not jump from one number to the next, it moves steadily during the hour.

#### 3. Calculate the angle at 9:45 {#fc-clockface-clash-s3}

$$
\begin{aligned}
\text{minute hand}&=6\times45=270^\circ,\\
\text{hour hand}&=30\times9+0.5\times45=270^\circ+22.5^\circ=292.5^\circ.
\end{aligned}
$$

The angle between them is

$$
292.5^\circ-270^\circ=\boxed{22.5^\circ}.
$$

The minute hand points exactly at the 9, while the hour hand has moved three quarters of the way from the 9 to the 10. One hour mark is $$30^\circ$$, and three quarters of that is $$22.5^\circ$$.

#### 4. Calculate the angle at 3:15 {#fc-clockface-clash-s4}

$$
\begin{aligned}
\text{minute hand}&=6\times15=90^\circ,\\
\text{hour hand}&=30\times3+0.5\times15=90^\circ+7.5^\circ=97.5^\circ.
\end{aligned}
$$

The angle between them is

$$
97.5^\circ-90^\circ=\boxed{7.5^\circ}.
$$

#### 5. Why the answer is not 0° {#fc-clockface-clash-s5}

At 3:15 the minute hand points at the 3, so it is tempting to say the hands overlap. They do not, because the hour hand has already moved a quarter of the way from the 3 toward the 4. A quarter of $$30^\circ$$ is $$7.5^\circ$$.

The same shortcut works for both parts: when the minute hand points exactly at the hour number, the angle is the fraction of the hour elapsed times $$30^\circ$$.

</div>
</div>


<div class="fc-card" id="clockhand-reunion" data-title="Clockhand Reunion" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 13</span><span class="fc-title">Clockhand Reunion</span></div>
<div class="fc-question" markdown="1">

It is 12:00, and the hour and minute hands of a clock coincide. After how many hours will they coincide again? Give a fractional answer if necessary.

Assume both hands move continuously at constant speeds.

Asked at: Jane Street, IMC, Squarepoint Capital.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Find the speed of each hand in degrees per hour.
2. Work in the frame of the hour hand: how fast does the minute hand gain on it?
3. For the hands to coincide again, how many degrees must the minute hand gain?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Find the speed of each hand {#fc-clockhand-reunion-s1}

The minute hand completes a full turn every hour:

$$
360^\circ\text{ per hour}.
$$

The hour hand completes a full turn every 12 hours:

$$
\frac{360^\circ}{12}=30^\circ\text{ per hour}.
$$

#### 2. Find the relative speed {#fc-clockhand-reunion-s2}

Both hands turn in the same direction, so the minute hand gains on the hour hand at

$$
360^\circ-30^\circ=330^\circ\text{ per hour}.
$$

#### 3. Calculate the time to the next meeting {#fc-clockhand-reunion-s3}

At 12:00 the hands are together. They meet again when the minute hand has gained exactly one full lap, $$360^\circ$$, on the hour hand:

$$
t=\frac{360^\circ}{330^\circ\text{ per hour}}=\boxed{\frac{12}{11}\text{ hours}\approx1\text{ h }5\text{ min }27.3\text{ s}}.
$$

#### 4. Verify the answer {#fc-clockhand-reunion-s4}

After $$\frac{12}{11}$$ hours, the hour hand has turned

$$
30\times\frac{12}{11}=\frac{360}{11}^\circ\approx32.7^\circ,
$$

and the minute hand has turned

$$
360\times\frac{12}{11}=360^\circ+\frac{360}{11}^\circ.
$$

After removing the full turn, both hands point at $$\frac{360}{11}^\circ$$, so they coincide.

#### 5. Interpret the result {#fc-clockhand-reunion-s5}

The hands meet slightly after 1:05, not at 1:05 exactly, because the hour hand has moved on from the 1 by the time the minute hand reaches it. Over 12 hours the hands meet exactly 11 times, evenly spaced every $$\frac{12}{11}$$ hours.

</div>
</div>


<div class="fc-card" id="colorful-coincidence" data-title="Colorful Coincidence" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 14</span><span class="fc-title">Colorful Coincidence</span></div>
<div class="fc-question" markdown="1">

You have three fair six-sided dice: two blue and one red. You roll all three. What is the probability that exactly one of the blue dice shows the same number as the red die?

Assume the dice are independent.

**Variant (Belvedere Trading):** A die is rolled, a 38-slot roulette wheel (0, 00 and 1 to 36) is spun, and a card is drawn, with aces as 1. What is the probability that all three show the same number?

Asked at: Citadel, Belvedere Trading.
Difficulty: Easy (main question easy, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Roll the red die first and treat its value as fixed. What is the chance that a given blue die matches it?
2. “Exactly one” means one blue die matches and the other does not. How many ways can this happen?
3. Multiply the probabilities for one arrangement, then account for which blue die is the matching one.
4. **Variants:** Only the numbers 1 to 6 are possible on the die. For each, multiply the chances on the wheel and the card.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Condition on the red die {#fc-colorful-coincidence-s1}

Whatever the red die shows, each blue die matches it with probability $$\frac16$$ and misses with probability $$\frac56$$, independently of the other blue die.

#### 2. Count the arrangements {#fc-colorful-coincidence-s2}

Exactly one match happens in two disjoint ways: the first blue die matches and the second does not, or the reverse. Each has probability

$$
\frac16\times\frac56=\frac5{36}.
$$

#### 3. Calculate the probability {#fc-colorful-coincidence-s3}

$$
P(\text{exactly one match})=2\times\frac5{36}=\boxed{\frac5{18}\approx27.78\%}.
$$

#### 4. Check with the full distribution {#fc-colorful-coincidence-s4}

The number of matching blue dice is binomial with $$n=2$$ and $$p=\frac16$$:

$$
P(0)=\frac{25}{36},\qquad P(1)=\frac{10}{36},\qquad P(2)=\frac1{36},
$$

which add to 1. The case of both blue dice matching is easy to forget, and it must be excluded for “exactly one”.

#### 5. Variant: die, wheel and card {#fc-colorful-coincidence-s5}

For each $$k$$ from 1 to 6: $$\frac16\cdot\frac1{38}\cdot\frac4{52}$$. Adding six terms gives $$\frac1{38}\cdot\frac1{13}=\boxed{\frac1{494}}$$.

</div>
</div>


<div class="fc-card" id="conflicted-companions" data-title="Conflicted Companions" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 15</span><span class="fc-title">Conflicted Companions</span></div>
<div class="fc-question" markdown="1">

Jimmy has 8 friends and will invite 5 of them to a party. Two of the friends refuse to attend together. How many different groups of guests can he invite?

Assume a group is an unordered set of 5 friends, and the two who dislike each other cannot both be in it.

**Variant (IMC):** Kaushik has 7 nesting dolls of different sizes. An arrangement nests at least 2 of them, each inside the next larger one. How many arrangements are possible?

Asked at: Optiver, IMC.
Difficulty: Easy (main question easy, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. How many groups of 5 can be chosen from 8 with no restriction?
2. Count the groups that contain both of the quarrelling friends.
3. Subtract.
4. **Variants:** Once you choose which dolls to use, is the nesting order forced?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Count all groups {#fc-conflicted-companions-s1}

$$
\binom85=56.
$$

#### 2. Count the forbidden groups {#fc-conflicted-companions-s2}

If both quarrelling friends are invited, the other 3 guests come from the remaining 6 friends:

$$
\binom63=20.
$$

#### 3. Calculate the answer {#fc-conflicted-companions-s3}

$$
56-20=\boxed{36}.
$$

#### 4. Check by cases {#fc-conflicted-companions-s4}

Invite neither of the two: $$\binom65=6$$ groups. Invite exactly one of them: $$2\times\binom64=30$$ groups. The total is $$6+30=36$$.

#### 5. Variant: nesting dolls {#fc-conflicted-companions-s5}

The nesting order is forced by size, so an arrangement is a subset of at least 2 dolls: $$2^7-1-7=\boxed{120}$$.

</div>
</div>


<div class="fc-card" id="dark-deck-dilemma" data-title="Dark Deck Dilemma" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 16</span><span class="fc-title">Dark Deck Dilemma</span></div>
<div class="fc-question" markdown="1">

You may choose one of two decks. The first has 13 red and 13 black cards; the second has 26 red and 26 black cards. You draw two cards from the chosen deck without replacement, and you win if both are black. Which deck should you choose?

Assume each deck is well shuffled.

**Variant (Old Mission):** A bag has 6 red and 10 blue jellybeans. A child draws 4 one at a time without replacement. What is the probability that the first two are red and the last two blue?

Asked at: Citadel, Old Mission.
Difficulty: Easy (main question easy, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. For each deck, find the probability that the first card is black, then that the second is black given the first was.
2. Both decks are half black. Where does the difference come from?
3. Compare the two products.
4. **Variants:** Multiply the conditional probabilities draw by draw.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Calculate the small deck {#fc-dark-deck-dilemma-s1}

$$
P(\text{both black})=\frac{13}{26}\times\frac{12}{25}=\frac{6}{25}=24\%.
$$

#### 2. Calculate the large deck {#fc-dark-deck-dilemma-s2}

$$
P(\text{both black})=\frac{26}{52}\times\frac{25}{51}=\frac{25}{102}\approx24.51\%.
$$

#### 3. Compare {#fc-dark-deck-dilemma-s3}

$$
\frac{25}{102}>\frac6{25},
$$

so choose the **second deck**, with 52 cards:

$$
\boxed{\text{the 52-card deck, }\tfrac{25}{102}\approx24.51\%\text{ vs. }24\%}.
$$

#### 4. Interpret the result {#fc-dark-deck-dilemma-s4}

The first card is black with probability $$\frac12$$ in both decks. The difference is in the second draw: removing one black card hurts more in a small deck, $$\frac{12}{25}=0.48$$, than in a large one, $$\frac{25}{51}\approx0.49$$. As the deck grows, the probability rises toward $$\frac14$$, the value for drawing with replacement.

#### 5. Variant: a specific order without replacement {#fc-dark-deck-dilemma-s5}

$$
\frac6{16}\cdot\frac5{15}\cdot\frac{10}{14}\cdot\frac9{13}=\boxed{\frac{45}{728}}\approx6.2\%.
$$

</div>
</div>


<div class="fc-card" id="dice-bet-dilemma" data-title="Dice Bet Dilemma" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 17</span><span class="fc-title">Dice Bet Dilemma</span></div>
<div class="fc-question" markdown="1">

A fair six-sided die is rolled, and you may bet on even or odd. For each 4 staked on even, you get back 6 if the result is even. For each 6 staked on odd, you get back 9 if the result is odd. Under the best strategy, how much should you stake?

Assume “get back” is the total returned, including your stake, and you may also bet on both outcomes or not at all.

**Variant (SIG):** A number $$n$$ is chosen uniformly from 2 to 10. You win $$n$$ if it is prime and lose $$\frac n2$$ if it is not. How much would you pay to play? Answer 0 if you would not play.

**Variant (Old Mission):** Two fair coins are tossed. You win 2 if exactly one shows heads and lose 7 if both show heads. What is your expected gain per play?

Asked at: Optiver, SIG, Old Mission.
Difficulty: Easy (main question easy, SIG variant easy, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Even and odd each have probability $$\frac12$$. What is the expected return per unit staked on each bet?
2. Could betting on both even and odd together guarantee a profit?
3. If every bet loses money on average, what is the best stake?
4. **Variant:** Compute the expected payoff. Would paying anything make sense if it is negative?
5. **Variants:** Exactly one head has probability $$\frac12$$ and two heads $$\frac14$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Value the even bet {#fc-dice-bet-dilemma-s1}

Stake 4: you get back 6 with probability $$\frac12$$ and nothing otherwise.

$$
\mathbb E[\text{net}]=\frac12\times6-4=-1,
$$

a loss of 25% of the stake.

#### 2. Value the odd bet {#fc-dice-bet-dilemma-s2}

Stake 6: you get back 9 with probability $$\frac12$$.

$$
\mathbb E[\text{net}]=\frac12\times9-6=-1.5,
$$

also a loss of 25% of the stake.

#### 3. Check combinations {#fc-dice-bet-dilemma-s3}

Betting 4 on even and 6 on odd costs 10 and returns either 6 or 9, so it loses for sure. Any mix of the two bets has negative expected value, because each component does.

#### 4. State the answer {#fc-dice-bet-dilemma-s4}

$$
\boxed{\text{stake }0}.
$$

#### 5. Interpret the result {#fc-dice-bet-dilemma-s5}

Both bets pay 1.5 times the stake on a fair 50% outcome, while a fair bet would pay 2 times. The payouts look generous in absolute terms, but they are the same unfavorable odds in disguise, so the best strategy is not to play.

#### 6. Variant: a prime-number bet {#fc-dice-bet-dilemma-s6}

The primes 2, 3, 5, 7 add up to 17; the others 4, 6, 8, 9, 10 add up to 37 and cost half that:

$$
\mathbb E=\frac{17-18.5}9=-\frac16<0,
$$

so you should pay $$\boxed{0}$$ and not play.

#### 7. Variant: a coin bet {#fc-dice-bet-dilemma-s7}

$$\mathbb E=\frac12\times2-\frac14\times7=\boxed{-0.75}$$, a losing game.

</div>
</div>


<div class="fc-card" id="dice-deja-vu" data-title="Dice Deja Vu" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 18</span><span class="fc-title">Dice Deja Vu</span></div>
<div class="fc-question" markdown="1">

Two fair six-sided dice are rolled and the results noted. Both dice are then rolled again. What is the probability that the second roll gives the same results as the first?

Assume the dice are distinguishable (say, one red and one blue), so “the same results” means each die shows the same number as before. The answer for indistinguishable dice is also given.

Asked at: Optiver.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. For distinguishable dice, what must each die do on the second roll?
2. For indistinguishable dice, condition on whether the first roll was a double.
3. If the first roll showed two different numbers, how many ordered second rolls reproduce the same pair?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Reading | Probability |
|---|---:|
| Distinguishable dice | $$\frac1{36}\approx2.78\%$$ |
| Indistinguishable dice (same pair of numbers) | $$\frac{11}{216}\approx5.09\%$$ |

#### 1. Distinguishable dice {#fc-dice-deja-vu-s1}

Each die must repeat its own number, which has probability $$\frac16$$, independently:

$$
P=\frac16\times\frac16=\boxed{\frac1{36}}.
$$

#### 2. Indistinguishable dice: condition on the first roll {#fc-dice-deja-vu-s2}

- **First roll is a double** (probability $$\frac6{36}$$): only that double repeats it, probability $$\frac1{36}$$.
- **First roll shows two different numbers** (probability $$\frac{30}{36}$$): either order repeats the pair, probability $$\frac2{36}$$.

#### 3. Calculate the indistinguishable case {#fc-dice-deja-vu-s3}

$$
P=\frac6{36}\times\frac1{36}+\frac{30}{36}\times\frac2{36}=\frac{6+60}{1296}=\frac{11}{216}.
$$

#### 4. Interpret the result {#fc-dice-deja-vu-s4}

The first roll does not matter when the dice are distinguishable, so the answer is just the chance of one specific ordered outcome. When only the pair of numbers matters, mixed pairs are twice as easy to repeat as doubles, which almost doubles the probability.

</div>
</div>


<div class="fc-card" id="dice-redux-quandary" data-title="Dice Redux Quandary" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 19</span><span class="fc-title">Dice Redux Quandary</span></div>
<div class="fc-question" markdown="1">

A fair six-sided die shows the numbers 1 through 6. The number on one randomly chosen face is reduced by 1. What is the probability of rolling an even number with the altered die?

Assume the altered face is chosen uniformly at random, the die is still fair after the change, and 0 counts as even.

Asked at: Jane Street.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Before the change, how many faces are even?
2. If the reduced face was even, what does it become? If it was odd? Remember that 1 becomes 0.
3. Condition on whether the chosen face was even or odd, and use the law of total probability.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Track how the number of even faces changes {#fc-dice-redux-quandary-s1}

Originally there are 3 even faces (2, 4, 6) and 3 odd faces (1, 3, 5). Subtracting 1 flips the parity of the chosen face:

- **An even face is reduced:** it becomes odd, leaving 2 even faces.
- **An odd face is reduced:** it becomes even, giving 4 even faces. This includes $$1\to0$$, since 0 is even.

#### 2. Find the probability of each case {#fc-dice-redux-quandary-s2}

The chosen face is equally likely to be any of the 6 faces, so

$$
P(\text{even face reduced})=P(\text{odd face reduced})=\frac12.
$$

#### 3. Apply the law of total probability {#fc-dice-redux-quandary-s3}

$$
P(\text{roll even})=\frac12\cdot\frac26+\frac12\cdot\frac46=\frac16+\frac13=\boxed{\frac12}.
$$

#### 4. Interpret the result {#fc-dice-redux-quandary-s4}

The change always alters the number of even faces by one, either up or down, and the two directions are equally likely. On average the die keeps 3 even faces out of 6, so the probability stays at $$\frac12$$.

Without the convention that 0 is even, reducing the face 1 would create a face that is neither counted as even nor odd. The question needs the standard convention for this case.

</div>
</div>


<div class="fc-card" id="dicey-dilemma" data-title="Dicey Dilemma" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 20</span><span class="fc-title">Dicey Dilemma</span></div>
<div class="fc-question" markdown="1">

You are offered a choice: either roll one fair six-sided die and receive the square of the result, or roll two fair six-sided dice and receive the product of their results. Which option has the higher expected payout, and by how much?

Assume the payout is the number obtained, the dice are independent in the second option, and “better” means higher expected payout.

Asked at: Jane Street.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Let $$X$$ be the single roll. Compute $$\mathbb E[X^2]$$ using the sum of squares from 1 to 6.
2. Let $$X$$ and $$Y$$ be the two independent rolls. Use independence to compute $$\mathbb E[XY]$$.
3. Compare the two values. How is their difference related to the variance of one die?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Compute the expected square {#fc-dicey-dilemma-s1}

For one fair die,

$$
\mathbb E[X^2]=\frac{1^2+2^2+\cdots+6^2}6=\frac{91}6\approx15.17.
$$

#### 2. Compute the expected product {#fc-dicey-dilemma-s2}

For independent rolls, the expectation of a product is the product of the expectations:

$$
\mathbb E[XY]=\mathbb E[X]\,\mathbb E[Y]=3.5\times3.5=\frac{49}4=12.25.
$$

#### 3. Compare the options {#fc-dicey-dilemma-s3}

$$
\mathbb E[X^2]-\mathbb E[XY]=\frac{91}6-\frac{49}4=\frac{182-147}{12}=\frac{35}{12}\approx2.92.
$$

Therefore, **squaring one die is better**:

$$
\boxed{\mathbb E[X^2]=\frac{91}6>\mathbb E[XY]=\frac{49}4,\text{ a gain of }\frac{35}{12}\approx2.92}.
$$

#### 4. Explain the difference with variance {#fc-dicey-dilemma-s4}

The difference is exactly the variance of one die:

$$
\mathbb E[X^2]-\bigl(\mathbb E[X]\bigr)^2=\operatorname{Var}(X)=\frac{35}{12}.
$$

Squaring uses the same number twice, so a large roll is rewarded twice. The product of two independent rolls averages away that effect: a large first roll is usually paired with an ordinary second roll.

#### 5. Interpret the result {#fc-dicey-dilemma-s5}

This is a general fact: for any random variable with non-zero variance, $$\mathbb E[X^2]>\bigl(\mathbb E[X]\bigr)^2$$. Perfectly correlated factors, the same die used twice, give a larger expected product than independent factors with the same distribution.

</div>
</div>


<div class="fc-card" id="digit-jigsaw-quest" data-title="Digit Jigsaw Quest" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 21</span><span class="fc-title">Digit Jigsaw Quest</span></div>
<div class="fc-question" markdown="1">

Find the smallest positive integer whose digits multiply to exactly 10000.

Assume ordinary decimal notation. The product is taken over all digits of the number.

**Variant (Two Sigma):** How many 10-digit numbers have only prime digits (2, 3, 5 or 7) whose product is exactly 100000?

Asked at: Jane Street, Two Sigma.
Difficulty: Easy (main question easy, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Factor 10000 into primes. Which digits can appear, and why can 0 never appear?
2. Each factor of 5 must come from a digit 5. How many 5s are needed?
3. Combine the factors of 2 into as few digits as possible, because a number with fewer digits is smaller.
4. Among the possible digit sets of minimum size, arrange the digits in increasing order and compare.
5. **Variants:** Factor $$100000=2^55^5$$. Which prime digits can appear, and how many of each?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Factor the target {#fc-digit-jigsaw-quest-s1}

$$
10000=10^4=2^4\cdot5^4.
$$

A digit 0 would make the product 0, so every digit is from 1 to 9. The only digits whose prime factors are just 2s and 5s are

$$
1,\ 2,\ 4,\ 5,\ 8.
$$

#### 2. Place the factors of 5 {#fc-digit-jigsaw-quest-s2}

No digit contains $$5^2=25$$ or $$5\cdot2=10$$, so each factor of 5 needs its own digit 5. That requires **four 5s**.

#### 3. Place the factors of 2 {#fc-digit-jigsaw-quest-s3}

The remaining $$2^4=16$$ must be split among digits from $$\{2,4,8\}$$. One digit is not enough, since the largest is $$8=2^3$$. Two digits work:

$$
16=2\times8=4\times4.
$$

Digits equal to 1 only add length, so the minimum total is $$4+2=6$$ digits.

#### 4. Choose the smallest arrangement {#fc-digit-jigsaw-quest-s4}

A 6-digit number is smaller than any longer one, so we compare the 6-digit options. For a fixed set of digits, the smallest number lists them in increasing order:

| Digit set | Smallest number |
|---|---:|
| $$\{2,8,5,5,5,5\}$$ | 255558 |
| $$\{4,4,5,5,5,5\}$$ | 445555 |

The first starts with a smaller digit, so the answer is

$$
\boxed{255558}.
$$

#### 5. Verify the answer {#fc-digit-jigsaw-quest-s5}

$$
2\times5\times5\times5\times5\times8=2\times625\times8=10000.
$$

#### 6. Why fewer digits come first {#fc-digit-jigsaw-quest-s6}

It can be tempting to prefer small digits such as 2, 2, 2, 2, giving 22225555. But that number has 8 digits, and any 6-digit number is smaller. **Minimize the number of digits first**, then make the leading digits as small as possible.

#### 7. Variant: prime digits with a fixed product {#fc-digit-jigsaw-quest-s7}

$$100000=2^5\cdot5^5$$, so the digits are five 2s and five 5s (3 and 7 cannot appear). The number of arrangements is $$\binom{10}5=\boxed{252}$$.

</div>
</div>


<div class="fc-card" id="divisor-hunt" data-title="Divisor Hunt" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 22</span><span class="fc-title">Divisor Hunt</span></div>
<div class="fc-question" markdown="1">

The number 20 has exactly 6 positive divisors. Using the same idea, find the number of positive divisors of 2160.

Assume divisors include 1 and the number itself.

**Variant (Two Sigma):** A positive divisor of $$10^{99}$$ is chosen at random. What is the probability that it is a multiple of $$10^{80}$$?

Asked at: Citadel, Two Sigma.
Difficulty: Easy (main question easy, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Factor 20 into primes and list its divisors. How does each divisor relate to the prime factorization?
2. A divisor chooses an exponent for each prime, from 0 up to the exponent in the number. How many choices are there for each prime?
3. Factor 2160 and multiply the numbers of choices.
4. **Variants:** A divisor of $$10^{99}=2^{99}5^{99}$$ is $$2^a5^b$$. Which exponents make it a multiple of $$10^{80}$$?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Check the method on 20 {#fc-divisor-hunt-s1}

$$20=2^2\cdot5$$. Each divisor has the form $$2^a5^b$$ with $$a\in\{0,1,2\}$$ and $$b\in\{0,1\}$$, giving $$3\times2=6$$ divisors: 1, 2, 4, 5, 10, 20.

#### 2. Reminder: the divisor-counting formula {#fc-divisor-hunt-s2}

If $$n=p_1^{e_1}p_2^{e_2}\cdots p_r^{e_r}$$, then the number of positive divisors is

$$
\boxed{(e_1+1)(e_2+1)\cdots(e_r+1)}.
$$

Each exponent can be chosen independently from $$0$$ to $$e_i$$.

#### 3. Factor 2160 {#fc-divisor-hunt-s3}

$$
2160=216\times10=2^3\cdot3^3\cdot2\cdot5=2^4\cdot3^3\cdot5.
$$

#### 4. Count the divisors {#fc-divisor-hunt-s4}

$$
(4+1)(3+1)(1+1)=5\times4\times2=\boxed{40}.
$$

#### 5. Interpret the result {#fc-divisor-hunt-s5}

The count depends only on the exponents, not on the primes themselves. This is why highly divisible numbers, such as 2160, use many small primes with moderate exponents.

#### 6. Variant: divisors of a power of 10 {#fc-divisor-hunt-s6}

Divisors are $$2^a5^b$$ with $$0\le a,b\le99$$: $$100^2$$ of them. Multiples of $$10^{80}$$ need $$a,b\ge80$$: $$20^2$$ of them. So $$P=\frac{400}{10000}=\boxed{\frac1{25}}$$.

</div>
</div>


<div class="fc-card" id="duel-mowers-dash" data-title="Duel Mowers Dash" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 23</span><span class="fc-title">Duel Mowers Dash</span></div>
<div class="fc-question" markdown="1">

Mr. Rabbit can mow a lawn in 1 hour, while Mr. Turtle takes 1 hour and 15 minutes. How long, in minutes, will it take them to mow one lawn working together?

Assume each works at a constant rate, and working together their rates add.

**Variant (SIG):** One hose fills a pool in 20 minutes and another in 10 minutes; an open drain empties a full pool in 15 minutes. With both hoses running and the drain open, how long does it take to fill the pool?

**Variant (Transmarket Group):** Two identical candles burn completely in 2 hours and 1 hour. At what time should both be lit so that at 4 pm one is exactly twice as long as the other? Give military time.

**Variant (Transmarket Group):** Alice and Bob alone would build a pipe in 120 and 100 minutes. They work together for 40 minutes, then Charlie joins and the three finish 10 minutes later. How long would Charlie take alone?

**Variant (Squarepoint Capital):** Two trains 30 miles apart approach each other at 20 and 40 mph. A bird flies back and forth between them at 10 mph until they meet. How far does the bird fly?

Asked at: Jane Street, SIG, Transmarket Group, Squarepoint Capital.
Difficulty: Easy (main question easy, SIG variant easy, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Convert both times to minutes.
2. What fraction of the lawn does each mow per minute?
3. Add the rates, then take the reciprocal to find the time for one whole lawn.
4. **Variant:** Treat the drain as a negative rate and add all three rates.
5. **Variants:** Work with rates and remaining fractions. For the bird, do not follow its path: find how long it flies.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Find each rate {#fc-duel-mowers-dash-s1}

Mr. Rabbit takes 60 minutes and Mr. Turtle takes 75 minutes, so their rates are

$$
\frac1{60}\text{ and }\frac1{75}\text{ lawn per minute}.
$$

#### 2. Add the rates {#fc-duel-mowers-dash-s2}

$$
\frac1{60}+\frac1{75}=\frac5{300}+\frac4{300}=\frac9{300}=\frac3{100}\text{ lawn per minute}.
$$

#### 3. Calculate the time {#fc-duel-mowers-dash-s3}

$$
t=\frac1{3/100}=\boxed{\frac{100}3\approx33.3\text{ minutes}},
$$

which is 33 minutes and 20 seconds.

#### 4. Check the answer {#fc-duel-mowers-dash-s4}

In $$\frac{100}3$$ minutes, Mr. Rabbit mows $$\frac{100}{180}=\frac59$$ of the lawn and Mr. Turtle mows $$\frac{100}{225}=\frac49$$. Together that is exactly one lawn.

#### 5. Why the answer is not the average {#fc-duel-mowers-dash-s5}

Averaging the two times, 67.5 minutes, gives the time for **one** person working at an average speed. Two people working together must be faster than the faster person alone, so the answer has to be less than 60 minutes. The quantities that add are rates, not times.

#### 6. Variant: two hoses and a drain {#fc-duel-mowers-dash-s6}

$$
\frac1{20}+\frac1{10}-\frac1{15}=\frac{3+6-4}{60}=\frac1{12}\text{ pool per minute},
$$

so the pool fills in $$\boxed{12}$$ minutes.

#### 7. Variants: more rate problems {#fc-duel-mowers-dash-s7}

**Candles.** After $$t$$ hours the slow candle has $$1-\frac t2$$ of its length left and the fast one $$1-t$$. Twice as long means $$1-\frac t2=2(1-t)$$, so $$t=\frac23$$ hour, 40 minutes. Light them at $$\boxed{1520}$$.

**Pipe.** In 50 minutes Alice and Bob do $$50\left(\frac1{120}+\frac1{100}\right)=\frac{11}{12}$$ of the job, so Charlie does $$\frac1{12}$$ in 10 minutes: alone he needs $$\boxed{120}$$ minutes.

**Bird.** The trains close at 60 mph and meet after half an hour, so the bird flies $$10\times\frac12=\boxed{5}$$ miles. (The classic version has a bird faster than the trains; the shortcut works either way.)

</div>
</div>


<div class="fc-card" id="factorial-zero-quest" data-title="Factorial Zero Quest" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 24</span><span class="fc-title">Factorial Zero Quest</span></div>
<div class="fc-question" markdown="1">

How many zeros does $$100!$$ end with?

Assume ordinary decimal notation.

**Variant (Five Rings):** How many trailing zeros does $$142!$$ have when written in binary?

Asked at: SIG, Five Rings, Akuna Capital.

Difficulty: Easy (main question easy, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Each trailing zero is a factor of $$10=2\times5$$. Which of the two prime factors is scarcer in $$100!$$?
2. Count the multiples of 5 up to 100. Do some numbers contribute more than one factor of 5?
3. Add the counts for 5 and 25.
4. **Variants:** In binary, a trailing zero is a factor of 2. Apply Legendre’s formula with $$p=2$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Reduce to counting fives {#fc-factorial-zero-quest-s1}

Each trailing zero needs a factor 10, that is, a 2 and a 5. There are far more factors of 2 than of 5 in $$100!$$, so the number of trailing zeros equals the number of factors of 5.

#### 2. Count the factors of 5 {#fc-factorial-zero-quest-s2}

Every multiple of 5 contributes one factor, and every multiple of 25 contributes a second:

$$
\left\lfloor\frac{100}5\right\rfloor+\left\lfloor\frac{100}{25}\right\rfloor=20+4=\boxed{24}.
$$

#### 3. Reminder: Legendre’s formula {#fc-factorial-zero-quest-s3}

The exponent of a prime $$p$$ in $$n!$$ is

$$
\boxed{\sum_{k\ge1}\left\lfloor\frac n{p^k}\right\rfloor}.
$$

#### 4. Interpret the result {#fc-factorial-zero-quest-s4}

The common mistake is to count only the 20 multiples of 5 and miss the extra factor in 25, 50, 75 and 100.

#### 5. Variant: trailing zeros in binary {#fc-factorial-zero-quest-s5}

Trailing zeros in base 2 count the factors of 2:

$$
71+35+17+8+4+2+1=\boxed{138}.
$$

</div>
</div>


<div class="fc-card" id="fair-door-hunt" data-title="Fair Door Hunt" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 25</span><span class="fc-title">Fair Door Hunt</span></div>
<div class="fc-question" markdown="1">

On a game show, a prize of 200 is behind one of 7 doors, and the other 6 doors are empty. You do not know which door hides the prize. You open doors at random, one at a time, until you find the money, and each door you open costs $$x$$. What value of $$x$$ makes the game fair?

Assume you never reopen a door, every door is equally likely to hide the prize, and you pay for every door you open, including the one with the prize.

Asked at: Citadel.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Let $$N$$ be the number of doors opened. Opening doors in a random order, in which position does the prize appear?
2. Find $$\mathbb E[N]$$.
3. The game is fair when the expected cost equals the prize.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Find the distribution of the number of doors opened {#fc-fair-door-hunt-s1}

Opening doors at random without repeats is the same as choosing a random order of the 7 doors. The prize door is equally likely to be in any of the 7 positions, so

$$
P(N=k)=\frac17,\qquad k=1,\ldots,7.
$$

#### 2. Calculate the expected number of doors {#fc-fair-door-hunt-s2}

$$
\mathbb E[N]=\frac{1+2+\cdots+7}7=4.
$$

#### 3. Solve for the fair price {#fc-fair-door-hunt-s3}

The game is fair when the expected total cost equals the prize:

$$
4x=200\quad\Longrightarrow\quad x=\boxed{50}.
$$

#### 4. What if doors could be reopened {#fc-fair-door-hunt-s4}

If each pick were a fresh random door, possibly one already opened, then $$N$$ would be geometric with success probability $$\frac17$$, so $$\mathbb E[N]=7$$ and the fair price would drop to $$\frac{200}7\approx28.57$$. Remembering which doors you have opened cuts the expected cost almost in half.

</div>
</div>


<div class="fc-card" id="fishy-mathematics" data-title="Fishy Mathematics" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 26</span><span class="fc-title">Fishy Mathematics</span></div>
<div class="fc-question" markdown="1">

You catch 50 fish from a pond, tag them and release them. The next day you catch 40 fish and find that 10 of them are tagged. Estimate the total number of fish in the pond.

Assume the tagged fish mix evenly with the others, the population does not change overnight, and every fish is equally likely to be caught.

Asked at: SIG.

Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. What fraction of the second catch is tagged?
2. That fraction should be about the same as the fraction of the whole pond that is tagged.
3. Set up the proportion and solve for the total.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Match the proportions {#fc-fishy-mathematics-s1}

In the second catch, $$\frac{10}{40}=\frac14$$ of the fish are tagged. If the tagged fish are well mixed, about the same fraction of the whole pond is tagged:

$$
\frac{50}N\approx\frac14.
$$

#### 2. Solve {#fc-fishy-mathematics-s2}

$$
N\approx\frac{50\times40}{10}=\boxed{200}.
$$

#### 3. Interpret the result {#fc-fishy-mathematics-s3}

This is the capture-recapture (Lincoln-Petersen) estimate used by ecologists. It relies on the assumptions above; for example, if tagged fish avoid being caught again, the estimate is too high.

</div>
</div>


<div class="fc-card" id="handshake-hoopla" data-title="Handshake Hoopla" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 27</span><span class="fc-title">Handshake Hoopla</span></div>
<div class="fc-question" markdown="1">

Ten people sit around a circle. Every pair of different people shakes hands exactly once. How many handshakes take place in total?

Assume a handshake involves exactly two people and is counted once.

**Variant (Five Rings):** 100 people each shake hands with every other person once. How many handshakes are there?

Asked at: Citadel, Five Rings.
Difficulty: Easy (main question easy, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Does the circular seating matter?
2. Each handshake corresponds to a pair of people. How many pairs can be chosen from 10?
3. Check by counting from each person’s point of view, then correcting for double counting.
4. **Variants:** Use $$\binom n2$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Ignore the seating {#fc-handshake-hoopla-s1}

Every pair shakes hands, whatever their seats, so the circle is irrelevant. We just count pairs.

#### 2. Count pairs {#fc-handshake-hoopla-s2}

Each handshake is one unordered pair of people:

$$
\binom{10}2=\frac{10\times9}2=\boxed{45}.
$$

#### 3. Check by double counting {#fc-handshake-hoopla-s3}

Each of the 10 people shakes 9 hands, giving $$10\times9=90$$. Every handshake has been counted twice, once by each person, so the total is $$\frac{90}2=45$$.

#### 4. Interpret the result {#fc-handshake-hoopla-s4}

The general answer for $$n$$ people is $$\binom n2=\frac{n(n-1)}2$$. The circle would matter only if people shook hands with their neighbors alone, in which case there would be 10 handshakes.

#### 5. Variant: 100 people {#fc-handshake-hoopla-s5}

$$\binom{100}2=\boxed{4950}$$.

</div>
</div>


<div class="fc-card" id="height-harmony" data-title="Height Harmony" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 28</span><span class="fc-title">Height Harmony</span></div>
<div class="fc-question" markdown="1">

Ten students of different heights line up in a row for a photograph. The two tallest must stand in the two central positions, and the others must be arranged so that heights decrease moving outward from the center on each side. How many arrangements are possible?

Assume the row has positions 1 through 10, the central positions are 5 and 6, and the two tallest may stand in either order.

Asked at: Citadel.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. In how many ways can the two tallest students fill the central positions?
2. The other 8 students are split between the left side (positions 1 to 4) and the right side (positions 7 to 10). How many ways can you choose who goes left?
3. Once a side’s students are chosen, in how many ways can they be ordered?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Place the two tallest {#fc-height-harmony-s1}

The tallest two take positions 5 and 6 in either order: 2 ways. Both are taller than everyone else, so the decreasing condition next to the center always holds.

#### 2. Split the other students {#fc-height-harmony-s2}

Choose which 4 of the remaining 8 students stand on the left; the other 4 stand on the right:

$$
\binom84=70.
$$

#### 3. Order each side {#fc-height-harmony-s3}

On each side, heights must decrease moving outward, so the order is forced: the tallest of that side stands next to the center, and so on. Each side has exactly 1 arrangement.

#### 4. Count the arrangements {#fc-height-harmony-s4}

$$
2\times70\times1\times1=\boxed{140}.
$$

#### 5. Interpret the result {#fc-height-harmony-s5}

Order constraints turn arrangement problems into selection problems: once you decide **who** is on each side, the ordering takes care of itself. If the two tallest had fixed positions, the answer would be 70.

</div>
</div>


<div class="fc-card" id="illuminated-insight" data-title="Illuminated Insight" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 29</span><span class="fc-title">Illuminated Insight</span></div>
<div class="fc-question" markdown="1">

100 lamps start off. Person 1 toggles every lamp, person 2 toggles every second lamp, person 3 every third lamp, and so on, up to person 100, who toggles only lamp 100. How many lamps are on at the end?

Assume person $$k$$ toggles lamps $$k,2k,3k,\ldots$$

Asked at: Two Sigma.

Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Lamp $$n$$ is toggled once for each divisor of $$n$$. When does it end up on?
2. Divisors usually come in pairs $$(d,\frac nd)$$. When can a number have an odd number of divisors?
3. Count those numbers up to 100.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Count toggles {#fc-illuminated-insight-s1}

Lamp $$n$$ is toggled by person $$d$$ exactly when $$d$$ divides $$n$$, so it ends up on when $$n$$ has an odd number of divisors.

#### 2. Which numbers have an odd number of divisors {#fc-illuminated-insight-s2}

Divisors pair up as $$d$$ and $$\frac nd$$, except when $$d=\frac nd$$, that is, when $$n$$ is a perfect square. So exactly the perfect squares have an odd number of divisors.

#### 3. Count the squares {#fc-illuminated-insight-s3}

The squares up to 100 are $$1,4,\ldots,100$$:

$$
\boxed{10}\text{ lamps are on}.
$$

</div>
</div>


<div class="fc-card" id="leggy-livestock-logic" data-title="Leggy Livestock Logic" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 30</span><span class="fc-title">Leggy Livestock Logic</span></div>
<div class="fc-question" markdown="1">

A group of chickens (2 legs each), cows (4 legs each) and spiders (8 legs each) has 440 legs in total. There are twice as many chickens as cows, and twice as many spiders as chickens. How many spiders are there?

Assume every animal has its usual number of legs.

Asked at: SIG.

Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Let the number of cows be $$c$$. Write the numbers of chickens and spiders in terms of $$c$$.
2. Write the total number of legs in terms of $$c$$ and set it equal to 440.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Express everything in cows {#fc-leggy-livestock-logic-s1}

With $$c$$ cows, there are $$2c$$ chickens and $$4c$$ spiders.

#### 2. Count legs {#fc-leggy-livestock-logic-s2}

$$
2(2c)+4c+8(4c)=4c+4c+32c=40c=440\quad\Longrightarrow\quad c=11.
$$

#### 3. State the answer {#fc-leggy-livestock-logic-s3}

$$
4c=\boxed{44}\text{ spiders}.
$$

#### 4. Check {#fc-leggy-livestock-logic-s4}

11 cows, 22 chickens and 44 spiders have $$44+44+352=440$$ legs.

</div>
</div>


<div class="fc-card" id="lilypad-countdown" data-title="Lilypad Countdown" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 31</span><span class="fc-title">Lilypad Countdown</span></div>
<div class="fc-question" markdown="1">

A pond starts with one lilypad at time $$t=0$$. The number of lilypads doubles every minute: 2 at $$t=1$$, 4 at $$t=2$$, 8 at $$t=3$$, and so on. At $$t=60$$ the pond is completely covered. What fraction of the pond is still uncovered at $$t=58$$?

Assume each lilypad covers the same area, so the covered area doubles every minute.

**Variant (SIG):** A single lily pad doubles in size every day and covers a pond in 10 days. If the pond starts with 8 such lily pads instead, how many days does it take to cover it?

Asked at: Citadel, SIG.
Difficulty: Easy (main question easy, SIG variant easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Work backward from $$t=60$$. What fraction is covered one minute earlier?
2. Go back one more minute.
3. Subtract the covered fraction from 1.
4. **Variant:** 8 pads are $$2^3$$ times one pad. How many doublings does that save?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Work backward {#fc-lilypad-countdown-s1}

The coverage doubles each minute, so going back one minute halves it:

| Time | Fraction covered |
|---:|---:|
| 60 | 1 |
| 59 | $$\frac12$$ |
| 58 | $$\frac14$$ |

#### 2. Calculate the uncovered fraction {#fc-lilypad-countdown-s2}

$$
1-\frac14=\boxed{\frac34}.
$$

#### 3. Interpret the result {#fc-lilypad-countdown-s3}

Two minutes before the pond is full, three quarters of it is still open water. Exponential growth does most of its visible work at the very end: after 58 of the 60 minutes, only a quarter of the pond is covered. The tempting shortcut of scaling linearly in time (58 of 60 minutes, so about 97% covered) is badly wrong.

#### 4. Variant: starting with 8 pads {#fc-lilypad-countdown-s4}

Starting with $$8=2^3$$ pads is the same as starting 3 doublings ahead, so the pond is covered after

$$
10-3=\boxed{7}\text{ days}.
$$

</div>
</div>


<div class="fc-card" id="lucky-even-tosses" data-title="Lucky Even Tosses" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 32</span><span class="fc-title">Lucky Even Tosses</span></div>
<div class="fc-question" markdown="1">

A fair six-sided die is rolled repeatedly until the running total of all rolls is even. What is the expected number of rolls?

Assume the rolls are independent.

**Variant (IMC):** How many rolls of a fair six-sided die are needed on average to see the first odd number?

**Variant (IMC):** How many rolls of a fair 12-sided die are needed on average to see the first odd number?

Asked at: Citadel, IMC.
Difficulty: Easy (main question easy, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Only the parity of the total matters. What is the chance that the first roll makes the total even?
2. If the total is odd, what does the next roll need to be to make it even? How likely is that?
3. Combine the two cases using conditioning or a geometric waiting time.
4. **Variants:** Each roll is odd with probability $$\frac12$$ on both dice.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Look at the first roll {#fc-lucky-even-tosses-s1}

The first roll is even with probability $$\frac12$$, and then the game ends after 1 roll.

#### 2. Handle an odd start {#fc-lucky-even-tosses-s2}

If the first roll is odd, the total is odd. Each later roll makes it even exactly when that roll is odd, with probability $$\frac12$$, and an even roll keeps it odd. So the number of further rolls is geometric with mean 2.

#### 3. Combine the cases {#fc-lucky-even-tosses-s3}

$$
\mathbb E[\text{rolls}]=\frac12\times1+\frac12\times(1+2)=\boxed{2}.
$$

#### 4. Interpret the result {#fc-lucky-even-tosses-s4}

Every roll, the first included, ends the game with probability $$\frac12$$: the first because the total starts at 0, which is even, and later ones because an odd roll flips an odd total to even. So the number of rolls is geometric with success probability $$\frac12$$, whose mean is 2.

#### 5. Variants: waiting for an odd roll {#fc-lucky-even-tosses-s5}

Each roll is odd with probability $$\frac12$$, so the wait is geometric with mean $$\boxed{2}$$ on either die.

</div>
</div>


<div class="fc-card" id="million-hunt-challenge" data-title="Million Hunt Challenge" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 33</span><span class="fc-title">Million Hunt Challenge</span></div>
<div class="fc-question" markdown="1">

On a game show, one of 3 doors hides a million and the other two are empty. You may spin a wheel twice. On each spin, independently, the wheel reveals the prize door with probability $$\frac35$$ and otherwise tells you nothing. If neither spin reveals the door, you guess at random. What is the probability that you find the million?

Assume a revealed door is always correct, and a random guess picks each door with probability $$\frac13$$.

Asked at: Optiver.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. What is the probability that neither spin reveals the door?
2. If the door is revealed, you win for sure. If not, what is your chance?
3. Combine the two cases with the law of total probability.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Probability of no reveal {#fc-million-hunt-challenge-s1}

Each spin fails to reveal the door with probability $$\frac25$$, independently:

$$
P(\text{no reveal})=\left(\frac25\right)^2=\frac4{25}.
$$

#### 2. Combine the cases {#fc-million-hunt-challenge-s2}

$$
P(\text{win})=\left(1-\frac4{25}\right)\times1+\frac4{25}\times\frac13=\frac{21}{25}+\frac4{75}=\boxed{\frac{67}{75}\approx89.33\%}.
$$

#### 3. Interpret the result {#fc-million-hunt-challenge-s3}

The two spins do most of the work: they reveal the door 84% of the time. The random guess only adds a third of the remaining 16%, about 5 percentage points.

</div>
</div>


<div class="fc-card" id="passenger-puzzle-roll" data-title="Passenger Puzzle Roll" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 34</span><span class="fc-title">Passenger Puzzle Roll</span></div>
<div class="fc-question" markdown="1">

Two fair six-sided dice are rolled, and their results are multiplied. What is the probability that the product is a perfect square?

Assume the dice are independent, and 1 counts as a perfect square.

This question was originally paired with a bus-passenger puzzle (three quarters get off and 7 get on at each stop). That part is solved in Ferry Flux, which shows it has no whole-number solution when the stops continue indefinitely.

Asked at: Jane Street.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. There are 36 equally likely ordered outcomes. Which products from 1 to 36 are perfect squares?
2. Pairs with equal values always give a square. Are there any pairs with different values whose product is a square?
3. Count ordered pairs, remembering that $$(a,b)$$ and $$(b,a)$$ are different outcomes when $$a\ne b$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. List the possible square products {#fc-passenger-puzzle-roll-s1}

The product of two dice lies between 1 and 36. The perfect squares in that range are

$$
1,\ 4,\ 9,\ 16,\ 25,\ 36.
$$

#### 2. Find the pairs that give each square {#fc-passenger-puzzle-roll-s2}

| Square | Ordered pairs |
|---:|---|
| 1 | $$(1,1)$$ |
| 4 | $$(2,2)$$, $$(1,4)$$, $$(4,1)$$ |
| 9 | $$(3,3)$$ |
| 16 | $$(4,4)$$ |
| 25 | $$(5,5)$$ |
| 36 | $$(6,6)$$ |

The pair $$(2,8)$$ would also give 16, and $$(4,9)$$ would give 36, but 8 and 9 are not on a die.

#### 3. Count and calculate {#fc-passenger-puzzle-roll-s3}

There are 6 equal pairs and 2 more ordered pairs, $$(1,4)$$ and $$(4,1)$$, for 8 favorable outcomes:

$$
P(\text{square product})=\frac8{36}=\boxed{\frac29\approx22.22\%}.
$$

#### 4. Why the answer is not 1/6 {#fc-passenger-puzzle-roll-s4}

Equal pairs give a square in 6 of the 36 outcomes, which would suggest $$\frac16$$. That misses products of **different** numbers that happen to be squares. Here the only such case uses 1 and 4, which are both squares themselves, and it contributes two ordered outcomes.

</div>
</div>


<div class="fc-card" id="power-surprise" data-title="Power Surprise" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 35</span><span class="fc-title">Power Surprise</span></div>
<div class="fc-question" markdown="1">

Given the function $$f(x)=x^x$$, find its derivative with respect to $$x$$.

Assume $$x>0$$, so that $$x^x$$ is defined as $$e^{x\ln x}$$.

Asked at: Jane Street.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Neither the power rule (fixed exponent) nor the exponential rule (fixed base) applies directly, because both the base and the exponent vary.
2. Rewrite $$x^x$$ as $$e^{x\ln x}$$, or take logarithms of $$y=x^x$$ before differentiating.
3. Differentiate $$x\ln x$$ with the product rule, then apply the chain rule.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Rewrite with the exponential function {#fc-power-surprise-s1}

For $$x>0$$,

$$
x^x=e^{x\ln x}.
$$

#### 2. Differentiate the exponent {#fc-power-surprise-s2}

By the product rule,

$$
\frac d{dx}(x\ln x)=1\cdot\ln x+x\cdot\frac1x=\ln x+1.
$$

#### 3. Apply the chain rule {#fc-power-surprise-s3}

$$
f'(x)=e^{x\ln x}\cdot(\ln x+1)=\boxed{x^x(\ln x+1)}.
$$

#### 4. Check with logarithmic differentiation {#fc-power-surprise-s4}

Let $$y=x^x$$. Then $$\ln y=x\ln x$$. Differentiating both sides,

$$
\frac{y'}y=\ln x+1\quad\Longrightarrow\quad y'=x^x(\ln x+1).
$$

#### 5. Why the usual rules each give half the answer {#fc-power-surprise-s5}

Treating the exponent as fixed gives the power rule result $$x\cdot x^{x-1}=x^x$$. Treating the base as fixed gives the exponential rule result $$x^x\ln x$$. Each is wrong alone, but their **sum** is the correct derivative:

$$
x^x+x^x\ln x=x^x(\ln x+1).
$$

This is the multivariable chain rule at work: $$x$$ appears in two places, and the derivative adds the contribution from each.

#### 6. Interpret the result {#fc-power-surprise-s6}

The derivative is zero when $$\ln x=-1$$, that is, at $$x=\frac1e$$. This is where $$x^x$$ reaches its minimum value, $$e^{-1/e}\approx0.692$$.

</div>
</div>


<div class="fc-card" id="prime-dice-quest" data-title="Prime Dice Quest" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 36</span><span class="fc-title">Prime Dice Quest</span></div>
<div class="fc-question" markdown="1">

You roll two six-sided dice whose faces are labeled with the first 6 prime numbers: 2, 3, 5, 7, 11, and 13. What is the probability that the sum of the two top faces is prime?

Assume the dice are fair and independent.

Asked at: Jane Street, SIG.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. All the labels except one are odd. What is the parity of the sum when both dice show odd primes?
2. An even sum greater than 2 cannot be prime. Which outcomes can possibly give a prime sum?
3. For each odd prime $$p$$ on one die with 2 on the other, check whether $$p+2$$ is prime. Count ordered outcomes.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Use parity {#fc-prime-dice-quest-s1}

The labels 3, 5, 7, 11, and 13 are odd. Two odd numbers have an even sum of at least 6, which is never prime. Two 2s give 4, which is not prime either.

So a prime sum needs **exactly one die showing 2** and the other showing an odd prime $$p$$. The sum is then $$p+2$$.

#### 2. Check each odd prime {#fc-prime-dice-quest-s2}

| $$p$$ | $$p+2$$ | Prime? |
|---:|---:|---|
| 3 | 5 | Yes |
| 5 | 7 | Yes |
| 7 | 9 | No |
| 11 | 13 | Yes |
| 13 | 15 | No |

Three values work: 3, 5, and 11.

#### 3. Count ordered outcomes {#fc-prime-dice-quest-s3}

Each working value appears in two ordered outcomes, with the 2 on either die. That gives $$3\times2=6$$ favorable outcomes out of 36:

$$
P(\text{prime sum})=\frac6{36}=\boxed{\frac16\approx16.67\%}.
$$

#### 4. Interpret the result {#fc-prime-dice-quest-s4}

Parity does most of the work: 25 of the 36 outcomes pair two odd primes and are ruled out immediately. The remaining check is whether $$p$$ and $$p+2$$ are **twin primes**, which holds for 3, 5, and 11 among these labels.

</div>
</div>


<div class="fc-card" id="prime-pair-puzzle" data-title="Prime Pair Puzzle" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 37</span><span class="fc-title">Prime Pair Puzzle</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. Two different primes are chosen at random from those between 1 and 20, inclusive. What is the probability that their sum is even?
2. Four different primes are chosen at random from the first 16 primes. What is the probability that their sum is even?

Assume every set of distinct primes of the required size is equally likely.

Asked at: Jane Street.
Difficulty: Easy (part 1 easy, part 2 easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Parity of primes:** Which prime is even? What is the parity of a sum of odd numbers?
2. **Two primes:** How many primes are there from 1 to 20? When is the sum of two of them odd?
3. **Four primes:** Same idea. Find the probability that the prime 2 is **not** among the chosen ones, using combinations or a symmetry argument.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Two primes up to 20 | $$\frac34$$ |
| 2. Four of the first 16 primes | $$\frac34$$ |

#### 1. Reduce to whether 2 is chosen {#fc-prime-pair-puzzle-s1}

Every prime except 2 is odd. A sum of an even number of odd terms is even, and adding the single even prime 2 to an odd number of odd terms makes the sum odd. In both parts we choose an even number of primes (2 or 4), so

$$
\text{the sum is even}\quad\Longleftrightarrow\quad\text{2 is not chosen}.
$$

#### 2. Calculate part 1 {#fc-prime-pair-puzzle-s2}

The primes from 1 to 20 are

$$
2,\ 3,\ 5,\ 7,\ 11,\ 13,\ 17,\ 19,
$$

eight in total (1 is not prime). The number of pairs avoiding 2 is $$\binom72=21$$, out of $$\binom82=28$$:

$$
P(\text{even sum})=\frac{21}{28}=\boxed{\frac34}.
$$

#### 3. Calculate part 2 {#fc-prime-pair-puzzle-s3}

The first 16 primes contain 2 and 15 odd primes. The number of 4-element sets avoiding 2 is $$\binom{15}4$$, out of $$\binom{16}4$$:

$$
P(\text{even sum})=\frac{\binom{15}4}{\binom{16}4}=\frac{1365}{1820}=\boxed{\frac34}.
$$

#### 4. Check with a symmetry argument {#fc-prime-pair-puzzle-s4}

Choosing $$k$$ of $$n$$ items uniformly, each item is included with probability $$\frac kn$$. So 2 is chosen with probability $$\frac28=\frac14$$ in part 1 and $$\frac4{16}=\frac14$$ in part 2. Both answers are $$1-\frac14=\frac34$$.

#### 5. Interpret the result {#fc-prime-pair-puzzle-s5}

The two parts look different but share the same ratio, $$\frac kn=\frac14$$. Parity questions about primes almost always come down to the single even prime, 2.

</div>
</div>


<div class="fc-card" id="river-rush-riddle" data-title="River Rush Riddle" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 38</span><span class="fc-title">River Rush Riddle</span></div>
<div class="fc-question" markdown="1">

You are in a river of unknown width and current speed. If you stay still in the water and do not swim, it takes you 6 seconds to reach the other side. If you swim with the current at 3 feet per second, it takes 4 seconds. What is the width of the river, in feet?

Assume, as the puzzle intends, that the current carries you along the crossing distance, and swimming with the current adds your swimming speed to the current speed. Both speeds are constant.

Asked at: Jane Street.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Let $$w$$ be the width and $$c$$ the current speed. Write the distance covered when you only drift.
2. When you swim with the current, what is your total speed? Write a second equation.
3. Both expressions equal $$w$$. Solve for $$c$$, then for $$w$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Write the drifting equation {#fc-river-rush-riddle-s1}

When you only drift, your speed is the current speed $$c$$, and you cover the width in 6 seconds:

$$
w=6c.
$$

#### 2. Write the swimming equation {#fc-river-rush-riddle-s2}

Swimming with the current, your speed is $$c+3$$, and you cover the width in 4 seconds:

$$
w=4(c+3).
$$

#### 3. Solve the system {#fc-river-rush-riddle-s3}

Setting the two expressions equal,

$$
6c=4c+12\quad\Longrightarrow\quad c=6\text{ ft/s}.
$$

Then

$$
w=6\times6=\boxed{36\text{ feet}}.
$$

#### 4. Verify the answer {#fc-river-rush-riddle-s4}

Drifting: $$36\div6=6$$ seconds. Swimming: $$36\div(6+3)=4$$ seconds. Both match.

#### 5. A note on the physical setup {#fc-river-rush-riddle-s5}

In a real river, the current flows **along** the banks and cannot carry you across. The puzzle only works if the current carries you over the distance being measured, so it is best read as a relative-speed problem: two equations in the unknown speed and distance, with speeds that add. The algebra in Steps 1 to 3 is the intended content.

</div>
</div>


<div class="fc-card" id="roll-dollar-deeds" data-title="Roll Dollar Deeds" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 39</span><span class="fc-title">Roll Dollar Deeds</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. You roll a fair six-sided die and win its value in dollars. What should you pay to play so that the expected net result is zero?
2. Each card in a standard deck is worth its rank (A = 1, J = 11, Q = 12, K = 13), and hearts are worth double. What is the expected value of a randomly drawn card?
3. A stack has 35 cards labeled 1 through 35. Each card drawn pays 5 times its number. What is the expected reward for drawing 2 cards, with replacement?
4. A container holds one 100 bill, three 20 bills and four 10 bills. You draw 7 bills at random without replacement. What is the expected total value?

Assume all draws and rolls are uniformly random.

**Variant (Belvedere Trading):** Three fair dice are rolled. What is the expected value of the product of the three numbers?

Asked at: Optiver, Belvedere Trading, Old Mission.
Difficulty: Easy (part 1 easy, part 2 easy, part 3 easy, part 4 easy, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Fair price:** The fair price of a game is its expected payout.
2. **Hearts:** Find the average rank, then add the extra value contributed by hearts.
3. **Linearity:** For several draws, add the expected value of each draw. Does it matter whether draws are with or without replacement?
4. **Bills:** Each bill is left behind with the same probability. Use linearity on the bills that are taken, or on the one that is not.
5. **Variants:** For independent variables, the expectation of a product is the product of the expectations.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Fair price of a die roll | $$3.5$$ |
| 2. Card with doubled hearts | $$8.75$$ |
| 3. Two cards from 35 | $$180$$ |
| 4. Seven of eight bills | $$175$$ |

#### 1. Reminder: linearity of expectation {#fc-roll-dollar-deeds-s1}

$$
\boxed{\mathbb E[X_1+\cdots+X_n]=\mathbb E[X_1]+\cdots+\mathbb E[X_n]},
$$

for any random variables, independent or not.

#### 2. Calculate part 1 {#fc-roll-dollar-deeds-s2}

The fair price is the expected payout:

$$
\frac{1+2+\cdots+6}6=\boxed{3.5}.
$$

#### 3. Calculate part 2 {#fc-roll-dollar-deeds-s3}

The rank is uniform on 1 to 13, with mean 7. A heart (probability $$\frac14$$) adds its rank again, so

$$
\mathbb E[\text{value}]=7+\frac14\times7=\boxed{8.75}.
$$

#### 4. Calculate part 3 {#fc-roll-dollar-deeds-s4}

Each draw pays 5 times a uniform number from 1 to 35, with mean $$5\times18=90$$. Two draws give

$$
2\times90=\boxed{180}.
$$

Linearity means the answer would be the same without replacement.

#### 5. Calculate part 4 {#fc-roll-dollar-deeds-s5}

The 8 bills total $$100+3\times20+4\times10=200$$. Drawing 7 of 8 leaves exactly one bill behind, and each bill is equally likely to be the one left. So each bill is taken with probability $$\frac78$$:

$$
\mathbb E[\text{total}]=\frac78\times200=\boxed{175}.
$$

#### 6. Interpret the result {#fc-roll-dollar-deeds-s6}

All four parts are linearity of expectation. The fair price of a game is its expected payout, and expected totals add up item by item, so there is no need to list the many possible combinations of cards or bills.

#### 7. Variant: the product of three dice {#fc-roll-dollar-deeds-s7}

By independence, $$\mathbb E[XYZ]=3.5^3=\boxed{42.875}$$.

</div>
</div>


<div class="fc-card" id="sock-pair-puzzle" data-title="Sock Pair Puzzle" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 40</span><span class="fc-title">Sock Pair Puzzle</span></div>
<div class="fc-question" markdown="1">

A drawer holds 10 pairs of socks, each pair a different color. You pick 2 socks at random. What is the probability that they are the same color?

Assume the 2 socks are drawn without replacement, and every pair of socks is equally likely.

A related note, Pigeonhole Guarantees, asks how many socks guarantee a match, rather than the chance of one.

**Variant (Old Mission):** A drawer has 3 red socks and $$n$$ blue socks. The probability of drawing two red socks in a row without replacement is $$\frac12$$. Find $$n$$.

Asked at: Citadel, Old Mission.
Difficulty: Easy (main question easy, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Draw the socks one at a time. After the first sock, how many socks remain, and how many of them match it?
2. Alternatively, count all ways to choose 2 of the 20 socks and the number of matching choices.
3. **Variants:** Write the probability of two reds in terms of $$n$$ and solve.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Draw one sock at a time {#fc-sock-pair-puzzle-s1}

Whatever the first sock is, 19 socks remain and exactly 1 of them matches it:

$$
P(\text{same color})=\frac1{19}.
$$

#### 2. Check by counting {#fc-sock-pair-puzzle-s2}

There are $$\binom{20}2=190$$ ways to choose 2 socks, and 10 of them are matching pairs:

$$
\frac{10}{190}=\boxed{\frac1{19}\approx5.26\%}.
$$

#### 3. Interpret the result {#fc-sock-pair-puzzle-s3}

The first sock never matters; only the second sock has to find the single match among those left. With many colors, a random pair rarely matches, which is why the guaranteed-match question in Pigeonhole Guarantees needs a pigeonhole argument rather than probability.

#### 4. Variant: finding the number of blue socks {#fc-sock-pair-puzzle-s4}

$$\frac3{n+3}\cdot\frac2{n+2}=\frac12$$ gives $$(n+3)(n+2)=12$$, so $$n=\boxed{1}$$.

</div>
</div>


<div class="fc-card" id="strictly-increasing-rolls" data-title="Strictly Increasing Rolls" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 41</span><span class="fc-title">Strictly Increasing Rolls</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. A fair six-sided die is rolled three times. What is the probability that the results are strictly increasing? (Jane Street, Belvedere Trading)
2. A fair 10-sided die, numbered 1 to 10, is rolled 5 times. The probability that the results are strictly increasing is $$\frac x{10^5}$$. Find $$x$$. (Optiver)

Assume rolls are independent.

**Variant (SIG):** A deck has 83 cards numbered 1 to 83. After a shuffle, the top 5 cards pay $$x$$ if they are in strictly increasing or strictly decreasing order, and entry costs 1. What value of $$x$$ makes the game fair? Also, if you draw 4 cards from a deck numbered 1 to 100 without replacement, what is the probability that they come out in increasing order?

**Variant (Two Sigma):** A fair die is rolled twice. What is the probability that the first roll is strictly less than the second?

**Variant (Belvedere Trading, DRW):** A 40-sided die and a 60-sided die are rolled. What is the probability that the 60-sided die shows a strictly larger number?

Difficulty: Easy (part 1 easy, part 2 easy, SIG variant easy, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. How many ordered outcomes are there?
2. A strictly increasing sequence uses all different values. How many sets of $$k$$ different values can be chosen from $$n$$?
3. For each such set, how many of its orderings are strictly increasing?
4. **Variant:** Cards drawn without replacement are always different. What fraction of the orderings of a fixed set of cards is increasing? Decreasing?
5. **Variants:** For two equal dice, use symmetry and the probability of a tie. For different dice, condition on the smaller die’s value.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Three rolls of a six-sided die | $$\frac5{54}\approx9.26\%$$ |
| 2. Five rolls of a 10-sided die | $$x=252$$ |

#### 1. Count increasing sequences {#fc-strictly-increasing-rolls-s1}

A strictly increasing sequence of $$k$$ rolls of an $$n$$-sided die uses $$k$$ different values, and each set of $$k$$ values has exactly one increasing order. So

$$
\boxed{P(\text{strictly increasing})=\frac{\binom nk}{n^k}}.
$$

#### 2. Calculate part 1 {#fc-strictly-increasing-rolls-s2}

$$
\frac{\binom63}{6^3}=\frac{20}{216}=\boxed{\frac5{54}}.
$$

#### 3. Calculate part 2 {#fc-strictly-increasing-rolls-s3}

$$
\frac{\binom{10}5}{10^5}=\frac{252}{10^5},\qquad x=\boxed{252}.
$$

#### 4. Check with a symmetry argument {#fc-strictly-increasing-rolls-s4}

The rolls are all different with probability $$\frac{n(n-1)\cdots(n-k+1)}{n^k}$$, and then each of the $$k!$$ orders is equally likely, with exactly one increasing. Multiplying gives $$\frac{\binom nk}{n^k}$$ again.

#### 5. Interpret the result {#fc-strictly-increasing-rolls-s5}

The tempting answer $$\frac1{k!}$$ ignores ties. With few faces, ties are common: three rolls of a six-sided die repeat a value 44% of the time, which cuts the answer from $$\frac16$$ to $$\frac5{54}$$.

#### 6. Variant: cards drawn without replacement {#fc-strictly-increasing-rolls-s6}

Cards are never tied, so given which cards are drawn, all $$k!$$ orders are equally likely and exactly one is increasing. The deck size does not matter.

$$
P(\text{5 cards monotone})=\frac2{5!}=\frac1{60},\qquad P(\text{4 cards increasing})=\frac1{4!}=\boxed{\frac1{24}}.
$$

The game is fair when the expected payout $$\frac x{60}$$ equals the entry fee of 1, so $$x=\boxed{60}$$.

#### 7. Variants: comparing two dice {#fc-strictly-increasing-rolls-s7}

**Two rolls.** Ties have probability $$\frac16$$, and the two strict orders are equally likely: $$\frac12\left(1-\frac16\right)=\boxed{\frac5{12}}$$.

**40 against 60 sides.** Given the 40-sided die shows $$k$$, the 60-sided die is larger with probability $$\frac{60-k}{60}$$. Averaging over $$k$$,

$$
P=\frac{60-20.5}{60}=\boxed{\frac{79}{120}}\approx65.8\%.
$$

</div>
</div>


<div class="fc-card" id="tardy-pair-probability" data-title="Tardy Pair Probability" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 42</span><span class="fc-title">Tardy Pair Probability</span></div>
<div class="fc-question" markdown="1">

Three people, A, B and C, are late independently. A and B are each late with probability $$\frac12$$, and C with probability $$\frac13$$. What is the probability that exactly two of them are late?

Assume the three events are independent.

Asked at: SIG.

Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. “Exactly two” means one specific person is on time. List the three cases.
2. Multiply the probabilities within each case, using independence.
3. Add the three cases, which cannot happen together.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. List the cases {#fc-tardy-pair-probability-s1}

| Late | On time | Probability |
|---|---|---:|
| A, B | C | $$\frac12\cdot\frac12\cdot\frac23=\frac16$$ |
| A, C | B | $$\frac12\cdot\frac12\cdot\frac13=\frac1{12}$$ |
| B, C | A | $$\frac12\cdot\frac12\cdot\frac13=\frac1{12}$$ |

#### 2. Add the cases {#fc-tardy-pair-probability-s2}

$$
P(\text{exactly two late})=\frac16+\frac1{12}+\frac1{12}=\boxed{\frac13}.
$$

#### 3. Interpret the result {#fc-tardy-pair-probability-s3}

The cases are disjoint, so their probabilities add. Because the probabilities differ, the binomial formula does not apply directly; listing the cases is the reliable approach.

</div>
</div>


<div class="fc-card" id="triangular-ant-trek" data-title="Triangular Ant Trek" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 43</span><span class="fc-title">Triangular Ant Trek</span></div>
<div class="fc-question" markdown="1">

Three ants sit on an equilateral triangle, one at each corner. Each ant independently picks a direction, clockwise or counterclockwise, and walks along the edges at the same speed. What is the probability that no two ants collide?

Assume each direction has probability $$\frac12$$, and the source’s wording (one ant on each side) is read in the standard way: one ant per corner, all moving around the perimeter.

Asked at: Citadel.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. How many equally likely combinations of directions are there?
2. If two neighboring ants walk toward each other along the same edge, they collide. Which direction patterns avoid this completely?
3. Count those patterns and divide.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Count the patterns {#fc-triangular-ant-trek-s1}

Each of the 3 ants has 2 choices, so there are $$2^3=8$$ equally likely direction patterns.

#### 2. Find the safe patterns {#fc-triangular-ant-trek-s2}

If the ants do not all move the same way, then some ant moving clockwise is followed, going clockwise, by an ant moving counterclockwise. Those two walk toward each other along the edge between them and collide. If all three move in the same direction, they chase each other around the triangle at equal speed and never meet. So the safe patterns are “all clockwise” and “all counterclockwise”.

#### 3. Calculate the probability {#fc-triangular-ant-trek-s3}

$$
P(\text{no collision})=\frac28=\boxed{\frac14}.
$$

#### 4. Interpret the result {#fc-triangular-ant-trek-s4}

The argument works for any polygon: with $$n$$ ants on the corners of an $$n$$-gon, only the two uniform patterns are safe, so the probability is $$\frac2{2^n}=\frac1{2^{n-1}}$$. Collisions become almost certain as the number of ants grows.

</div>
</div>


<div class="fc-card" id="triple-ten-toss" data-title="Triple Ten Toss" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 44</span><span class="fc-title">Triple Ten Toss</span></div>
<div class="fc-question" markdown="1">

What is the probability of rolling a total of 10 with three fair six-sided dice?

Assume the dice are independent.

Asked at: Jane Street, Citadel.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. How many equally likely ordered outcomes are there?
2. Count solutions of $$a+b+c=10$$ with each value from 1 to 6. Start with stars and bars, ignoring the upper limit.
3. Subtract the solutions where some die would have to show 7 or more. Can two dice exceed 6 at once?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Count all outcomes {#fc-triple-ten-toss-s1}

There are $$6^3=216$$ equally likely ordered outcomes.

#### 2. Count solutions without the upper limit {#fc-triple-ten-toss-s2}

We need positive integers $$a,b,c$$ with $$a+b+c=10$$. By stars and bars, place 2 dividers in the 9 gaps between 10 units:

$$
\binom92=36.
$$

#### 3. Remove solutions with a value above 6 {#fc-triple-ten-toss-s3}

If $$a\ge7$$, write $$a=6+a'$$ with $$a'\ge1$$. Then $$a'+b+c=4$$, which has $$\binom32=3$$ positive solutions. The same holds for $$b$$ and for $$c$$. Two values cannot both be 7 or more, since their sum would exceed 10. So there are $$3\times3=9$$ invalid solutions, and

$$
36-9=27
$$

valid ones.

#### 4. Calculate the probability {#fc-triple-ten-toss-s4}

$$
P(\text{total }10)=\frac{27}{216}=\boxed{\frac18=12.5\%}.
$$

#### 5. Check by listing the unordered combinations {#fc-triple-ten-toss-s5}

| Combination | Orderings |
|---|---:|
| 1, 3, 6 | 6 |
| 1, 4, 5 | 6 |
| 2, 2, 6 | 3 |
| 2, 3, 5 | 6 |
| 2, 4, 4 | 3 |
| 3, 3, 4 | 3 |
| Total | 27 |

#### 6. Interpret the result {#fc-triple-ten-toss-s6}

Totals of three dice range from 3 to 18 and are symmetric about 10.5, so 10 and 11 are the most likely totals, each with probability $$\frac18$$.

</div>
</div>


<div class="fc-card" id="weighted-dice-duet" data-title="Weighted Dice Duet" data-deck="easy" data-deck-label="Easy">
<div class="fc-head"><span class="fc-badge">Easy 45</span><span class="fc-title">Weighted Dice Duet</span></div>
<div class="fc-question" markdown="1">

A six-sided die is weighted so that the probability of rolling a face with $$n$$ dots is proportional to $$n$$. The die is rolled twice. What is the probability that the two results add up to 7?

Assume the two rolls are independent.

Asked at: Citadel.
Difficulty: Easy.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. The probabilities are proportional to $$1,2,\ldots,6$$. What constant makes them sum to 1?
2. List the ordered pairs that sum to 7.
3. Add the products of their probabilities.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Find the face probabilities {#fc-weighted-dice-duet-s1}

The weights add up to $$1+2+\cdots+6=21$$, so

$$
P(n)=\frac n{21},\qquad n=1,\ldots,6.
$$

#### 2. List the pairs that sum to 7 {#fc-weighted-dice-duet-s2}

The ordered pairs are $$(n,7-n)$$ for $$n=1,\ldots,6$$. Each has probability $$\frac{n(7-n)}{441}$$:

| $$n$$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| $$n(7-n)$$ | 6 | 10 | 12 | 12 | 10 | 6 |

#### 3. Calculate the probability {#fc-weighted-dice-duet-s3}

$$
P(\text{sum}=7)=\frac{6+10+12+12+10+6}{441}=\frac{56}{441}=\boxed{\frac8{63}\approx12.70\%}.
$$

#### 4. Interpret the result {#fc-weighted-dice-duet-s4}

A fair die gives $$\frac16\approx16.67\%$$. Weighting toward high faces makes the low faces rare, and every way to make 7 needs one low face paired with a high one. The products $$n(7-n)$$ are largest for the balanced pairs $$(3,4)$$ and $$(4,3)$$, but even these cannot make up for the rare 1s and 2s.

</div>
</div>


<div class="fc-card" id="absolute-gap-expectations" data-title="Absolute Gap Expectations" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 1</span><span class="fc-title">Absolute Gap Expectations</span></div>
<div class="fc-question" markdown="1">

Find $$\mathbb E\vert X-Y\vert $$ in each case, where $$X$$ and $$Y$$ are independent:

1. $$X$$ and $$Y$$ are rolls of a fair six-sided die. (Jane Street)
2. $$X$$ and $$Y$$ are rolls of a fair 30-sided die numbered 1 to 30. (Jane Street, DRW)
3. $$X\sim N(0,1)$$ and $$Y\sim N(0,4)$$. (Citadel)
4. $$X$$ and $$Y$$ are uniform on $$(3,4)$$. (Citadel, DRW, Worldquant)

Assume $$N(\mu,\sigma^2)$$ has mean $$\mu$$ and variance $$\sigma^2$$.

Difficulty: Medium (part 1 easy, part 2 medium, part 3 medium, part 4 medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Dice:** For $$d\ge1$$, count the ordered pairs with $$\vert X-Y\vert =d$$, then sum $$d\,P(\vert X-Y\vert =d)$$ for a general $$n$$-sided die.
2. **Normals:** $$Y-X$$ is normal. Find its variance, then compute $$\mathbb E\vert Z\vert $$ for a centered normal.
3. **Uniforms:** Shift both variables to $$(0,1)$$. Use the unit square to find $$P(\vert X-Y\vert >d)$$, then the tail formula.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Six-sided dice | $$\frac{35}{18}\approx1.94$$ |
| 2. 30-sided dice | $$\frac{899}{90}\approx9.99$$ |
| 3. $$N(0,1)$$ and $$N(0,4)$$ | $$\sqrt{\frac{10}\pi}\approx1.784$$ |
| 4. Uniforms on $$(3,4)$$ | $$\frac13$$ |

#### 1. Dice: the distribution of the gap {#fc-absolute-gap-expectations-s1}

For an $$n$$-sided die and $$d\ge1$$, there are $$n-d$$ pairs with $$Y=X+d$$ and $$n-d$$ with $$X=Y+d$$:

$$
P(|X-Y|=d)=\frac{2(n-d)}{n^2}.
$$

#### 2. Dice: the general formula {#fc-absolute-gap-expectations-s2}

$$
\mathbb E|X-Y|=\frac2{n^2}\sum_{d=1}^{n-1}d(n-d)=\boxed{\frac{n^2-1}{3n}}.
$$

For $$n=6$$ this gives $$\frac{35}{18}$$, and for $$n=30$$ it gives $$\frac{899}{90}$$.

#### 3. Normals: the difference {#fc-absolute-gap-expectations-s3}

$$Y-X$$ is normal with mean 0 and variance $$4+1=5$$, since variances of independent variables add.

#### 4. Normals: the mean absolute value {#fc-absolute-gap-expectations-s4}

For $$Z\sim N(0,\sigma^2)$$, $$\mathbb E\vert Z\vert =\sigma\sqrt{2/\pi}$$, by integrating over the positive half and doubling. With $$\sigma=\sqrt5$$,

$$
\mathbb E|Y-X|=\sqrt5\sqrt{\frac2\pi}=\boxed{\sqrt{\frac{10}\pi}}.
$$

#### 5. Uniforms {#fc-absolute-gap-expectations-s5}

After shifting to $$(0,1)$$, the event $$\vert X-Y\vert >d$$ is two corner triangles of the unit square with total area $$(1-d)^2$$. By the tail formula,

$$
\mathbb E|X-Y|=\int_0^1(1-d)^2\,dd=\boxed{\frac13}.
$$

#### 6. Interpret the result {#fc-absolute-gap-expectations-s6}

The dice formula tends to $$\frac n3$$ as $$n$$ grows, which matches the continuous answer: two independent uniform points on an interval of length $$L$$ are on average $$\frac L3$$ apart. For normals, the mean gap is about 0.8 standard deviations of the difference.

</div>
</div>


<div class="fc-card" id="alice-bob-coin-flips" data-title="Alice and Bob: Coin Flips" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 2</span><span class="fc-title">Alice and Bob: Coin Flips</span></div>
<div class="fc-question" markdown="1">

Alice and Bob each have a coin and flip it until they get a heads. If Bob flipped his coin more times than Alice, what is the expected number of times Alice flipped her coin?

Asked at: Jane Street.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

Assume the coins are fair and all flips are independent. Count the final heads as a flip. Let $$A$$ and $$B$$ be Alice’s and Bob’s numbers of flips.

1. Start with Alice taking exactly $$k$$ flips. What sequence of tails and heads must she get?
2. For Bob to take longer than Alice, what must his first $$k$$ flips be? Use independence to find the probability of both events happening together.
3. Add these joint probabilities over $$k=1,2,3,\ldots$$ to find $$P(B>A)$$. The cases do not overlap, and the sum is a geometric series.
4. Restrict attention to games where Bob takes longer using conditional probability:

   $$
   P(A=k\mid B>A)=\frac{P(A=k,\ B>A)}{P(B>A)}.
   $$

5. Find the weighted average by multiplying each possible $$k$$ by its conditional probability and adding. To evaluate the series, try multiplying it by its common ratio and subtracting.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### Answer {#fc-alice-bob-coin-flips-s1}

Assume Alice and Bob flip **fair coins independently**, counting the final heads as a flip. Let $$A$$ and $$B$$ be their respective numbers of flips. We want to find

$$
\mathbb E[A\mid B>A].
$$

#### 1. Find the probability that Alice takes k flips and Bob takes longer {#fc-alice-bob-coin-flips-s2}

For Alice to take exactly $$k$$ flips, she must get $$k-1$$ tails followed by heads:

$$
P(A=k)=\left(\frac12\right)^k.
$$

For Bob to take longer than $$k$$ flips, his first $$k$$ flips must all be tails:

$$
P(B>k)=\left(\frac12\right)^k.
$$

Since their flips are independent,

$$
P(A=k,\ B>A)=\left(\frac12\right)^k\left(\frac12\right)^k
=\left(\frac14\right)^k.
$$

#### 2. Find the probability that Bob takes longer {#fc-alice-bob-coin-flips-s3}

We add over all possible values of Alice’s number of flips:

$$
P(B>A)=\frac14+\frac1{16}+\frac1{64}+\cdots.
$$

These cases cannot overlap, and they cover every way Bob can take longer:

- Alice takes 1 flip and Bob takes more than 1: probability $$1/4$$.
- Alice takes 2 flips and Bob takes more than 2: probability $$1/16$$.
- Alice takes 3 flips and Bob takes more than 3: probability $$1/64$$.
- And so on.

To calculate this sum, write

$$
S=\frac14+\frac1{16}+\frac1{64}+\cdots.
$$

Multiplying by $$1/4$$ gives

$$
\frac14S=\frac1{16}+\frac1{64}+\cdots.
$$

Subtracting cancels all but the first term:

$$
S-\frac14S=\frac14
\quad\Longrightarrow\quad
S=\frac{1/4}{3/4}=\frac13.
$$

Thus $$P(B>A)=1/3$$.

#### 3. Find Alice’s probabilities given that Bob takes longer {#fc-alice-bob-coin-flips-s4}

We now restrict attention to the games where $$B>A$$. The fraction of those games in which Alice takes $$k$$ flips is

$$
P(A=k\mid B>A)
=\frac{P(A=k,\ B>A)}{P(B>A)}
=\frac{4^{-k}}{1/3}
=\frac3{4^k}.
$$

Dividing by $$1/3$$ changes our reference group from all games to only the games where Bob takes longer. For example, out of 1,200 games, we would expect about 400 where Bob takes longer and about 300 where Alice takes one flip and Bob takes longer. Among those 400 games, the fraction where Alice takes one flip is $$300/400=3/4$$.

#### 4. Calculate Alice’s expected number of flips {#fc-alice-bob-coin-flips-s5}

The expectation is the weighted average:

$$
E=1\cdot\frac34+2\cdot\frac3{16}+3\cdot\frac3{64}+\cdots.
$$

We can evaluate it using subtraction again:

$$
\frac14E=\frac3{16}+\frac6{64}+\frac9{256}+\cdots.
$$

Therefore,

$$
E-\frac14E
=\frac34+\frac3{16}+\frac3{64}+\cdots
=3\left(\frac14+\frac1{16}+\frac1{64}+\cdots\right)
=1.
$$

Hence

$$
\boxed{\mathbb E[A\mid B>A]=\frac43\text{ flips}.}
$$

Without the condition, Alice averages two flips. Learning that Bob took longer favors games where Alice finished quickly, bringing her conditional average down to $$4/3$$.

</div>
</div>


<div class="fc-card" id="alternating-first-success" data-title="Alternating First Success" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 3</span><span class="fc-title">Alternating First Success</span></div>
<div class="fc-question" markdown="1">

Two players take turns, and the first to succeed wins. Answer each of the following:

1. You and a companion play Russian roulette with one bullet in six chambers, spinning before every turn. Your companion goes first. What is your probability of winning? (Jane Street)
2. Annie and Bob take turns flipping biased coins, Annie first. Annie’s coin shows heads with probability $$\frac13$$ and Bob’s with probability $$\frac25$$. The first to flip heads wins. What is Annie’s probability of winning? (Optiver)

Treat part 1 as an abstract probability puzzle. Assume all turns are independent.

**Variant (SIG):** (a) Two players alternately roll a fair die and keep a running total; whoever first makes the total a multiple of 7 wins. You may choose to go first or second. What is your winning probability with the better choice? (b) Player 1 wins on a roll of 1 or 2; otherwise Player 2 rolls and wins on 3 to 6; otherwise the game repeats. What is the larger of the two players’ winning probabilities? (The source of (a) says “a factor of 7”, read here as a multiple of 7.)

**Variant (Squarepoint Capital):** Player A flips a coin with heads probability $$p$$; player B flips a fair coin. A goes first, they alternate, and the first heads wins. If both players are equally likely to win, what is $$p$$?

Difficulty: Medium (part 1 medium, part 2 medium, SIG variant medium, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Consider one round: the first player’s turn, then the second player’s turn if needed. What is the probability that both fail?
2. If both fail, the game is back where it started. Write an equation for the first player’s winning probability.
3. In part 1, “winning” means your companion is the one who fires the bullet. Which player is “succeeding” on each turn?
4. **Variant:** In (a), can the very first roll make the total a multiple of 7? After that, how many faces work on each roll?
5. **Variants:** Set the first player’s winning probability equal to $$\frac12$$ and solve for $$p$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. You win the roulette game | $$\frac6{11}\approx54.55\%$$ |
| 2. Annie wins | $$\frac59\approx55.56\%$$ |

#### 1. The general formula {#fc-alternating-first-success-s1}

Let the first player succeed with probability $$a$$ per turn and the second with probability $$b$$. One round ends with the first player winning with probability $$a$$, and restarts with probability $$(1-a)(1-b)$$. So

$$
\boxed{P(\text{first player wins})=\frac a{1-(1-a)(1-b)}}.
$$

#### 2. Solve the roulette game {#fc-alternating-first-success-s2}

Your companion goes first and loses with probability $$\frac16$$ on each turn, which is a win for you. You win when your companion fires first:

$$
P(\text{you win})=\frac{1/6}{1-\left(\frac56\right)^2}=\frac{1/6}{11/36}=\boxed{\frac6{11}}.
$$

#### 3. Solve the coin game {#fc-alternating-first-success-s3}

Annie goes first with $$a=\frac13$$ and $$b=\frac25$$:

$$
P(\text{Annie wins})=\frac{1/3}{1-\frac23\cdot\frac35}=\frac{1/3}{3/5}=\boxed{\frac59}.
$$

#### 4. Check by summing rounds {#fc-alternating-first-success-s4}

In part 2, Annie wins in round $$r$$ with probability $$\left(\frac25\right)^{r-1}\frac13$$, and the geometric series gives $$\frac59$$. In part 1, you win if your companion fires on turn 1, 3, 5, …, giving $$\frac16\left(1+\frac{25}{36}+\left(\frac{25}{36}\right)^2+\cdots\right)=\frac6{11}$$.

#### 5. Interpret the result {#fc-alternating-first-success-s5}

Going first is an advantage when succeeding is good (Annie wins despite her worse coin) and a disadvantage when succeeding is bad (in roulette, the second player wins more often). The game ends with probability 1, since the chance of surviving $$m$$ rounds shrinks geometrically.

#### 6. Variant: two more alternating games {#fc-alternating-first-success-s6}

(a) The first roll gives a total from 1 to 6, so it can never win. After that, whatever the total, exactly one face makes it a multiple of 7, so every later roll wins with probability $$\frac16$$. The second player is effectively first to try:

$$
P(\text{second player wins})=\frac{1/6}{1-\left(\frac56\right)^2}=\boxed{\frac6{11}},
$$

so choose to go second.

(b) With $$a=\frac13$$ and $$b=\frac23$$, the formula gives $$p_1=\frac{1/3}{1-\frac23\cdot\frac13}=\frac37$$ and $$p_2=\frac47$$, so the larger is $$\boxed{\frac47}$$.

#### 7. Variant: a fair game with an unfair coin {#fc-alternating-first-success-s7}

$$\frac{p}{1-(1-p)\frac12}=\frac12$$ gives $$\frac{2p}{1+p}=\frac12$$, so $$p=\boxed{\frac13}$$. Going first is worth exactly the difference between a $$\frac13$$ coin and a fair one.

</div>
</div>


<div class="fc-card" id="approaching-infinity" data-title="Approaching Infinity" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 4</span><span class="fc-title">Approaching Infinity</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. What is the limit of $$\left(1+\frac1n\right)^n$$ as $$n\to\infty$$? (Squarepoint Capital)
2. 100 is invested at 1% interest compounded daily. To the nearest dollar, what is it worth after 15 days, and after 100 days? (Five Rings)
3. How can you quickly approximate $$\sqrt{110}$$ by hand? (Belvedere Trading)
4. Can an irrational number raised to an irrational power be rational? (Squarepoint Capital)

Assume part 2 means multiplying by 1.01 each day.

Difficulty: Medium (part 1 easy, part 2 easy, part 3 easy, part 4 medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Limit:** This is one of the standard definitions of a famous constant.
2. **Compounding:** Use $$(1.01)^n\approx e^{n\ln1.01}$$, with $$\ln1.01\approx0.00995$$.
3. **Square root:** Start from $$\sqrt{100}=10$$ and use the tangent line, or one step of Newton’s method.
4. **Irrational powers:** Consider $$\sqrt2^{\sqrt2}$$. Whether it is rational or not, you can finish the argument.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---|
| 1. Limit | $$e\approx2.718$$ |
| 2. Compounding | $$116$$ after 15 days, $$270$$ after 100 days |
| 3. $$\sqrt{110}$$ | $$\approx10.5$$, refined to $$10.488$$ |
| 4. Irrational power | yes |

#### 1. The limit {#fc-approaching-infinity-s1}

$$\left(1+\frac1n\right)^n\to\boxed{e}$$; taking logarithms, $$n\ln\left(1+\frac1n\right)\to1$$.

#### 2. Compounding {#fc-approaching-infinity-s2}

$$100\times1.01^{15}\approx100e^{0.149}\approx\boxed{116}$$ and $$100\times1.01^{100}\approx100e^{0.995}\approx\boxed{270}$$.

#### 3. The square root {#fc-approaching-infinity-s3}

The tangent line at 100 gives $$\sqrt{110}\approx10+\frac{10}{2\cdot10}=10.5$$. One Newton step improves it: $$\frac12\left(10.5+\frac{110}{10.5}\right)\approx\boxed{10.488}$$, against the true $$10.4881$$.

#### 4. Irrational to an irrational power {#fc-approaching-infinity-s4}

Let $$a=\sqrt2^{\sqrt2}$$. If $$a$$ is rational, we are done. If not, then $$a^{\sqrt2}=\sqrt2^{\sqrt2\cdot\sqrt2}=\sqrt2^2=2$$ is rational, with irrational base $$a$$ and exponent $$\sqrt2$$. Either way, $$\boxed{\text{yes}}$$. (In fact $$\sqrt2^{\sqrt2}$$ is irrational, but the proof does not need that.)

</div>
</div>


<div class="fc-card" id="auction-gamble" data-title="Auction Gamble" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 5</span><span class="fc-title">Auction Gamble</span></div>
<div class="fc-question" markdown="1">

A painting’s value is uniformly distributed between 0 and 100,000, and you do not know it. You make one offer. If your offer is higher than the value, you buy the painting at your offer and sell it to a museum for 1.5 times its value. Otherwise nothing happens. What offer maximizes your expected profit? If no offer can make a profit, offer 0.

Assume the value is uniform on $$[0,100000]$$ and independent of your offer.

Asked at: SIG.

Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Scale the value to be uniform on $$[0,1]$$ and let $$b$$ be your offer. When do you buy, and what is your profit then?
2. Given that your offer is accepted, what is the expected value of the painting?
3. Write the expected profit as a function of $$b$$. Is it ever positive?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Set up the profit {#fc-auction-gamble-s1}

Scale so the value $$V$$ is uniform on $$[0,1]$$, and offer $$b$$. You buy exactly when $$V<b$$, paying $$b$$ and receiving $$1.5V$$.

#### 2. Condition on winning {#fc-auction-gamble-s2}

Given $$V<b$$, the value is uniform on $$[0,b]$$, with mean $$\frac b2$$. So a winning deal is worth on average

$$
1.5\times\frac b2-b=-\frac b4.
$$

#### 3. Calculate the expected profit {#fc-auction-gamble-s3}

$$
\mathbb E[\text{profit}]=P(V<b)\left(-\frac b4\right)=-\frac{b^2}4<0\quad\text{for every }b>0.
$$

So the best offer is

$$
\boxed{0}.
$$

#### 4. Interpret the result {#fc-auction-gamble-s4}

This is the winner’s curse. Your offer is accepted only when the painting is worth less than your offer, on average half of it. A 50% markup cannot cover paying twice the average value of the paintings you actually win. The museum premium would have to be more than 2 times the value for bidding to pay.

</div>
</div>


<div class="fc-card" id="bayes-evidence-updates" data-title="Bayes Evidence Updates" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 6</span><span class="fc-title">Bayes Evidence Updates</span></div>
<div class="fc-question" markdown="1">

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

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Set up hypotheses:** Name the possible explanations and their prior probabilities before the evidence.
2. **Likelihoods:** For each hypothesis, find the probability of the observed evidence.
3. **Total probability:** Add prior times likelihood over all hypotheses to get the probability of the evidence.
4. **Update:** The posterior of a hypothesis is its share of that total. Unknown constants, such as a base offer rate, often cancel.
5. **Variant:** As in part 3, count sides rather than pancakes. How many burnt sides could be showing?
6. **Variants:** Update the hypothesis first (which baby, which coin, which urn), then average the next outcome over the posterior.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. 1000 coins, 10 heads | $$\frac{1024}{2023}\approx50.62\%$$ |
| 2. 100 coins, 10 heads | $$\frac{1024}{1123}\approx91.18\%$$ |
| 3. One head, double-tailed coin present | $$\frac1{50}=2\%$$ |
| 4. Four-sided die given a 2 | $$\frac35=60\%$$ |
| 5. Heavy user given an offer | $$\frac{20}{41}\approx48.78\%$$ |

#### 1. Reminder: Bayes’ theorem {#fc-bayes-evidence-updates-s1}

For hypotheses $$A_i$$ that cover all possibilities and evidence $$E$$,

$$
\boxed{P(A\mid E)=\frac{P(E\mid A)P(A)}{\sum_iP(E\mid A_i)P(A_i)}}.
$$

The denominator is the law of total probability.

#### 2. Ten heads from 1000 or 100 coins {#fc-bayes-evidence-updates-s2}

The double-headed coin gives 10 heads for sure; a fair coin does with probability $$\frac1{1024}$$:

$$
P=\frac{\frac1{1000}}{\frac1{1000}+\frac{999}{1000}\cdot\frac1{1024}}=\boxed{\frac{1024}{2023}},\qquad P=\frac{1024}{1024+99}=\boxed{\frac{1024}{1123}}.
$$

The evidence is 1,024 to 1 in favor of the double-headed coin. Against prior odds of 999 to 1 that barely tips the balance; against 99 to 1 it is decisive.

#### 3. One head, with a double-tailed coin {#fc-bayes-evidence-updates-s3}

$$
P=\frac{\frac1{100}\cdot1}{\frac{98}{100}\cdot\frac12+\frac1{100}\cdot1+\frac1{100}\cdot0}=\frac{1/100}{1/2}=\boxed{\frac1{50}}.
$$

Heads rules out the double-tailed coin but does not make the other 99 coins equally likely: the double-headed coin is twice as likely to show heads. Counting coin sides, 2 of the 100 heads sides belong to it.

#### 4. Which die rolled a 2 {#fc-bayes-evidence-updates-s4}

$$
P=\frac{\frac12\cdot\frac14}{\frac12\cdot\frac14+\frac12\cdot\frac16}=\boxed{\frac35}.
$$

With equal priors, the posterior odds equal the likelihood ratio $$\frac14:\frac16=3:2$$.

#### 5. Heavy users given an offer {#fc-bayes-evidence-updates-s5}

With a non-user offer rate $$r$$, light and heavy users have rates $$2r$$ and $$4r$$:

$$
P=\frac{0.25\times4r}{0.45r+0.30\times2r+0.25\times4r}=\frac{1}{2.05}=\boxed{\frac{20}{41}}.
$$

The unknown $$r$$ cancels.

#### 6. Interpret the result {#fc-bayes-evidence-updates-s6}

Every part is prior times likelihood, normalized. A small prior can be overturned by strong evidence (part 2) or survive it (part 1), and evidence that rules out one hypothesis still reweights the others unevenly (part 3).

#### 7. Variant: the burnt pancake {#fc-bayes-evidence-updates-s7}

The visible side is equally likely to be any of the 6 pancake sides. Three of them are burnt, and two of those belong to the pancake burnt on both sides:

$$
P(\text{other side burnt}\mid\text{burnt side showing})=\boxed{\frac23}.
$$

The tempting answer $$\frac12$$ treats the two possible pancakes as equally likely. They are not: the double-burnt pancake shows a burnt side twice as often.

#### 8. Variants: predicting after an update {#fc-bayes-evidence-updates-s8}

**Babies.** A boy is drawn with probability $$\frac36$$ if the new baby is a boy and $$\frac26$$ if not, so $$P(\text{boy added}\mid\text{boy drawn})=\frac{3/6}{3/6+2/6}=\boxed{\frac35}$$.

**Coins.** After heads, the coin is double-headed with probability $$\frac23$$ and fair with probability $$\frac13$$, so the next flip is heads with probability $$\frac23\cdot1+\frac13\cdot\frac12=\boxed{\frac56}$$.

**Urns.** A 1-chip means urn 1 with probability $$\frac{0.4}{0.4+0.3}=\frac47$$. Staying gives $$\frac47\cdot\frac{63}9+\frac37\cdot\frac{72}9=\frac{52}7\approx7.43$$; switching gives $$\frac47\cdot7.3+\frac37\cdot6.4\approx6.91$$. Stay: $$\boxed{\frac{52}7}$$.

</div>
</div>


<div class="fc-card" id="bearly-catching-five" data-title="Bearly Catching Five" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 7</span><span class="fc-title">Bearly Catching Five</span></div>
<div class="fc-question" markdown="1">

A bear aims to catch 3 fish from a stream. Once the bear has 3 fish, it will depart. The bear captures each fish with a probability of $$1/2$$. Determine the probability that the 5th fish is caught.

Assume catches on successive attempts are independent. “The 5th fish” means the fifth fish that would pass the bear’s fishing spot.

Asked at: Jane Street.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. For the fifth fish to be caught, the bear must still be fishing when it arrives. How many of the first four fish could the bear have caught without leaving?
2. Count the sequences of successes and failures among the first four attempts that allow the bear to stay. Use combinations to count sequences with each allowed number of catches.
3. Multiply the probability that the bear is still fishing by the probability of catching the fifth fish.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Determine when the bear is still fishing {#fc-bearly-catching-five-s1}

The bear leaves as soon as it catches its third fish. Therefore, it can catch the fifth fish only if it has caught **at most two of the first four fish**.

The allowed numbers of earlier catches are 0, 1, and 2.

For counting purposes, imagine assigning a potential success or failure to each of the first four fish, even if the bear would leave early. The bear remains for the fifth fish exactly when there are at most two successes among those four potential attempts. In these cases, the bear actually makes all four attempts.

#### 2. Find the probability that the bear stays {#fc-bearly-catching-five-s2}

Each of the first four potential attempts has two equally likely outcomes: catch or miss. Independence gives

$$
2^4=16
$$

equally likely sequences.

Count the sequences with at most two catches:

| Catches among the first four fish | Number of sequences |
|---|---:|
| 0 | $$\binom40=1$$ |
| 1 | $$\binom41=4$$ |
| 2 | $$\binom42=6$$ |

For example, exactly two catches means choosing which two of the four positions are catches; the other positions are misses.

Thus,

$$
P(\text{still fishing at fish 5})
=\frac{\binom40+\binom41+\binom42}{16}
=\frac{1+4+6}{16}
=\frac{11}{16}.
$$

#### 3. Include the catch of the fifth fish {#fc-bearly-catching-five-s3}

If the bear is still fishing, it catches the fifth fish with probability $$1/2$$, independently of the earlier outcomes. Therefore,

$$
P(\text{5th fish is caught})
=\frac{11}{16}\times\frac12
=\boxed{\frac{11}{32}=34.375\%}.
$$

The fifth fish can be the bear’s **first, second, or third catch**. The question does not require the bear to leave immediately after catching it.

</div>
</div>


<div class="fc-card" id="betting-brilliance" data-title="Betting Brilliance" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 8</span><span class="fc-title">Betting Brilliance</span></div>
<div class="fc-question" markdown="1">

You can repeatedly bet on a game you win with probability 75%, at even odds (1:1). Under the optimal long-run strategy, what fraction of your bankroll should you bet each time?

Assume bets are independent and “optimal” means maximizing the long-run growth rate of your bankroll, which is the Kelly criterion.

Asked at: SIG, IMC, Old Mission.

Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. If you bet a fraction $$f$$ of your bankroll, by what factor does it change after a win? After a loss?
2. Over many bets, the bankroll grows like the product of these factors. Maximize the expected logarithm of one factor.
3. Differentiate with respect to $$f$$ and set the result to zero.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Write the growth per bet {#fc-betting-brilliance-s1}

Betting a fraction $$f$$, the bankroll is multiplied by $$1+f$$ after a win and by $$1-f$$ after a loss.

#### 2. Maximize the expected log growth {#fc-betting-brilliance-s2}

Long-run growth is governed by the average logarithm of these factors:

$$
g(f)=0.75\ln(1+f)+0.25\ln(1-f).
$$

#### 3. Solve {#fc-betting-brilliance-s3}

$$
g'(f)=\frac{0.75}{1+f}-\frac{0.25}{1-f}=0\quad\Longrightarrow\quad0.75(1-f)=0.25(1+f)\quad\Longrightarrow\quad f=\boxed{\frac12}.
$$

#### 4. Reminder: the Kelly formula {#fc-betting-brilliance-s4}

For even-money bets won with probability $$p$$, the optimal fraction is

$$
\boxed{f^*=p-q=2p-1}.
$$

Here $$0.75-0.25=0.5$$.

#### 5. Interpret the result {#fc-betting-brilliance-s5}

Betting everything maximizes the expected wealth after one bet but loses everything at the first loss, so it is ruinous in the long run. Kelly betting balances growth against that risk. Betting more than half grows more slowly, and betting more than about $$f=0.84$$ makes the long-run growth rate negative, so the bankroll shrinks over time despite the favorable odds.

</div>
</div>


<div class="fc-card" id="binary-sibling-puzzle" data-title="Binary Sibling Puzzle" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 9</span><span class="fc-title">Binary Sibling Puzzle</span></div>
<div class="fc-question" markdown="1">

A family has two children. You are told that at least one of them is a girl. What is the probability that the other child is a boy?

Assume each child is a boy or a girl with probability $$\frac12$$, independently, and the information is “at least one is a girl”, without saying which child.

**Variant (Two Sigma):** Parents with at least one girl attend a meeting. Jane has two children. What is the probability that both are girls?

**Variant (Old Mission):** Two dice total 8. What is the probability that one of them shows a 6?

**Variant (Akuna Capital):** Three coins are tossed and at least one is heads. What is the probability of exactly two heads?

**Variant (Old Mission):** Five coins are tossed and exactly 3 are heads. What is the probability that the sequence is THHTH?

**Variant (Two Sigma):** Three dice are rolled and at least two show even numbers. What is the probability that the total is at most 7?

**Variant (Old Mission):** The time to eat a slice of pizza is uniform between 1 and 5 minutes. After 2 minutes the slice is not finished. What is the probability it is finished in the next minute?

Asked at: Optiver, Two Sigma, Old Mission, Akuna Capital.
Difficulty: Medium (main question easy, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. List the equally likely gender combinations for an older and a younger child.
2. Which combinations are ruled out by the information?
3. Among those left, in how many is there a boy?
4. **Variants:** In every case, list or measure the outcomes that satisfy the condition, then find the fraction that also satisfies the question.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. List the possibilities {#fc-binary-sibling-puzzle-s1}

For (older, younger), the four equally likely cases are

$$
GG,\quad GB,\quad BG,\quad BB.
$$

#### 2. Apply the information {#fc-binary-sibling-puzzle-s2}

“At least one is a girl” rules out only $$BB$$. Three equally likely cases remain: $$GG$$, $$GB$$, $$BG$$.

#### 3. Calculate the probability {#fc-binary-sibling-puzzle-s3}

“The other child is a boy” means the family has one girl and one boy, which holds in $$GB$$ and $$BG$$:

$$
P=\boxed{\frac23}.
$$

#### 4. Why the answer is not 1/2 {#fc-binary-sibling-puzzle-s4}

The tempting answer, $$\frac12$$, would be right if you were told that a **specific** child is a girl, for example “the older child is a girl”. Then only $$GG$$ and $$GB$$ remain, and the other child is a boy with probability $$\frac12$$. “At least one” is weaker information: it does not identify which child, so the mixed families $$GB$$ and $$BG$$ both stay in play.

#### 5. Variants: conditioning by counting {#fc-binary-sibling-puzzle-s5}

- **Both girls:** of GG, GB, BG, only GG: $$\boxed{\frac13}$$.
- **Sum 8:** $$(2,6),(3,5),(4,4),(5,3),(6,2)$$, two of which contain a 6: $$\boxed{\frac25}$$.
- **Exactly two heads:** 3 of the 7 sequences with a head: $$\boxed{\frac37}$$.
- **THHTH:** all $$\binom53=10$$ sequences with 3 heads are equally likely: $$\boxed{\frac1{10}}$$.
- **Three dice:** 108 outcomes have at least two even dice, and 13 of them total 7 or less: $$\boxed{\frac{13}{108}}$$.
- **Pizza:** given more than 2 minutes, the time is uniform on $$(2,5)$$, so finishing by 3 has probability $$\boxed{\frac13}$$.

</div>
</div>


<div class="fc-card" id="blue-overload-quest" data-title="Blue Overload Quest" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 10</span><span class="fc-title">Blue Overload Quest</span></div>
<div class="fc-question" markdown="1">

A basket holds 2 red orbs and 1 blue orb. On each turn, one orb is drawn at random and replaced by a blue orb, whatever its color. What is the expected number of draws until all the orbs are blue?

Assume each orb in the basket is equally likely to be drawn on every turn, independently of the past.

**Variant (SIG):** 20 cards show the numbers 1 to 10, each twice. Each turn you draw 2 cards at random; a matching pair is removed, otherwise both are returned. What is the expected number of turns until no cards remain?

Asked at: Citadel, SIG.
Difficulty: Medium (main question medium, SIG variant medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Describe the basket by the number of red orbs. How does this number change after a draw?
2. With $$r$$ red orbs, what is the probability that a draw turns a red orb blue?
3. The time spent at each red count is geometric. Add the expected times.
4. **Variant:** With $$k$$ pairs left, what is the chance that a draw is a matching pair? Add the expected waits stage by stage.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Track the number of red orbs {#fc-blue-overload-quest-s1}

The basket always holds 3 orbs. Drawing a red orb replaces it with a blue one, so the red count drops by 1. Drawing a blue orb replaces it with another blue one, so nothing changes. The red count goes $$2\to1\to0$$.

#### 2. Find the waiting time at each stage {#fc-blue-overload-quest-s2}

With $$r$$ red orbs, a draw is red with probability $$\frac r3$$. The number of draws until the next red one is geometric with mean $$\frac3r$$:

| Red orbs | Probability a draw is red | Expected draws in this stage |
|---:|---:|---:|
| 2 | $$\frac23$$ | $$\frac32$$ |
| 1 | $$\frac13$$ | $$3$$ |

#### 3. Add the stages {#fc-blue-overload-quest-s3}

By linearity of expectation,

$$
\mathbb E[\text{draws}]=\frac32+3=\boxed{\frac92=4.5}.
$$

#### 4. Interpret the result {#fc-blue-overload-quest-s4}

The last red orb is the slowest to find, since it is drawn only one time in three. This is the same structure as the coupon collector problem: the final stages dominate the total waiting time. With $$n$$ orbs of which $$r$$ start red, the same argument gives $$n\left(\frac1r+\frac1{r-1}+\cdots+1\right)$$.

#### 5. Variant: removing matching pairs {#fc-blue-overload-quest-s5}

With $$k$$ pairs left there are $$\binom{2k}2=k(2k-1)$$ possible draws, $$k$$ of them matching, so a turn succeeds with probability $$\frac1{2k-1}$$ and the stage lasts $$2k-1$$ turns on average. Adding the stages,

$$
\mathbb E[\text{turns}]=\sum_{k=1}^{10}(2k-1)=10^2=\boxed{100}.
$$

</div>
</div>


<div class="fc-card" id="bread-slice-triangles" data-title="Bread Slice Triangles" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 11</span><span class="fc-title">Bread Slice Triangles</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. Gabe has two loaves of bread, of lengths 5 and 8. He cuts the loaf of length 8 at a uniformly random point. What is the probability that the loaf of length 5 and the two pieces of the cut loaf can form a triangle?
2. A rod of length 1 meter is cut at two points chosen independently and uniformly along it. What is the probability that the three pieces can form a triangle?

Assume a triangle needs strictly positive area, so each side must be shorter than the sum of the other two.

**Variant (Goldman Sachs):** $$X$$, $$Y$$ and $$Z$$ are independent and uniform on $$(0,1)$$. What is the probability that they can be the side lengths of a triangle?

Asked at: Citadel, Goldman Sachs, Worldquant.
Difficulty: Medium (part 1 easy, part 2 medium, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Triangle test:** Three lengths form a triangle exactly when each is less than the sum of the other two. For a fixed total, what does this say about the longest piece?
2. **Bread:** Let the cut be at $$x$$. Write the three triangle inequalities for $$x$$, $$8-x$$ and $$5$$, and find the allowed interval of $$x$$.
3. **Rod:** It is easier to compute the probability that some piece has length at least $$\frac12$$. Can two pieces do this at once?
4. **Rod:** Find the probability that a particular piece is at least $$\frac12$$, then use symmetry.
5. **Variants:** The triangle fails when the largest side is at least the sum of the other two. By symmetry, compute this for one side being the largest and multiply by 3.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Loaves of 5 and 8 | $$\frac58$$ |
| 2. Rod cut at two points | $$\frac14$$ |

#### 1. Apply the triangle inequality to the bread {#fc-bread-slice-triangles-s1}

Let the cut be at $$x$$, uniform on $$(0,8)$$, giving pieces $$x$$ and $$8-x$$. The three conditions are

$$
\begin{aligned}
x+(8-x)>5&\quad\text{always true},\\
x+5>8-x&\quad\Longleftrightarrow\quad x>1.5,\\
(8-x)+5>x&\quad\Longleftrightarrow\quad x<6.5.
\end{aligned}
$$

#### 2. Calculate part 1 {#fc-bread-slice-triangles-s2}

The cut works for $$x\in(1.5,6.5)$$, an interval of length 5 out of 8:

$$
P(\text{triangle})=\boxed{\frac58}.
$$

#### 3. Restate the rod condition {#fc-bread-slice-triangles-s3}

For pieces summing to 1, a piece $$a$$ satisfies $$a<(1-a)$$ exactly when $$a<\frac12$$. So the pieces form a triangle exactly when **every** piece is shorter than $$\frac12$$.

#### 4. Compute the complement for the rod {#fc-bread-slice-triangles-s4}

Two pieces cannot both be at least $$\frac12$$ unless they are exactly $$\frac12$$ each, which has probability 0. So the events “piece $$i$$ is at least $$\frac12$$” are effectively disjoint.

- **Left piece:** at least $$\frac12$$ when both cut points are above $$\frac12$$, probability $$\frac14$$.
- **Right piece:** at least $$\frac12$$ when both cut points are below $$\frac12$$, probability $$\frac14$$.
- **Middle piece:** by symmetry of the three pieces, also $$\frac14$$.

The middle case can be checked directly: with cuts $$U$$ and $$V$$, the event $$\vert U-V\vert \ge\frac12$$ is two corner triangles of the unit square with total area $$\frac14$$.

#### 5. Calculate part 2 {#fc-bread-slice-triangles-s5}

$$
P(\text{triangle})=1-3\times\frac14=\boxed{\frac14}.
$$

A simulation with 400,000 rods gives about 0.250.

#### 6. Interpret the result {#fc-bread-slice-triangles-s6}

The bread version is much more favorable, $$\frac58$$ against $$\frac14$$, because one side is fixed at a middling length of 5 and only one random cut can go wrong. With two random cuts, it is common for one piece to be too long.

#### 7. Variant: three independent sides {#fc-bread-slice-triangles-s7}

The event $$Z\ge X+Y$$ has probability $$\int_0^1\frac{z^2}2\,dz=\frac16$$, and the three such events are disjoint, so

$$
P(\text{triangle})=1-3\times\frac16=\boxed{\frac12}.
$$

A simulation gives about 0.500.

</div>
</div>


<div class="fc-card" id="bullet-logic-roulette" data-title="Bullet Logic Roulette" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 12</span><span class="fc-title">Bullet Logic Roulette</span></div>
<div class="fc-question" markdown="1">

You and a companion are engaged in a game of Russian Roulette. The revolver has six chambers, with two bullets placed next to each other. At the start, the cylinder is spun randomly. Your companion takes the first turn and survives. You then decide whether to spin the cylinder again or leave it as is before your turn. What is the probability difference in your survival between choosing to spin and not to spin the cylinder?

Treat this as an abstract probability puzzle. Assume a spin selects each chamber with equal probability, and without another spin the mechanism advances to the next chamber in a fixed direction.

Asked at: Jane Street.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Represent the chambers in a circle using two adjacent bullet positions and four empty positions.
2. After a fresh random spin, what fraction of all chambers are empty?
3. Without another spin, use the information that the first chamber was empty. Of the four possible empty starting chambers, how many are followed by another empty chamber?
4. Subtract the two survival probabilities. Express the result as a fraction or a difference in percentage points.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Represent the chamber arrangement {#fc-bullet-logic-roulette-s1}

Label the chambers in firing order:

$$
B,\ B,\ E,\ E,\ E,\ E,
$$

where $$B$$ means a bullet and $$E$$ means an empty chamber. The sequence wraps around from the last chamber to the first.

#### 2. Survival probability after another spin {#fc-bullet-logic-roulette-s2}

A fresh random spin makes all six chambers equally likely, regardless of the first outcome. Four of the six chambers are empty, so

$$
P(\text{survival}\mid\text{spin})=\frac46=\frac23.
$$

#### 3. Survival probability without another spin {#fc-bullet-logic-roulette-s3}

The companion’s survival tells us that the first chamber was empty. Since the original spin was random, each of the four empty chambers is equally likely to have been that first chamber.

Number the chambers 1 through 6 in the order shown above:

| First chamber, known to be empty | Next chamber | Next chamber empty? |
|---|---|---|
| 3 | 4 | Yes |
| 4 | 5 | Yes |
| 5 | 6 | Yes |
| 6 | 1 | No |

Three of the four possible empty starting chambers are followed by another empty chamber. Therefore,

$$
P(\text{survival}\mid\text{no spin})=\frac34.
$$

#### 4. Calculate the difference {#fc-bullet-logic-roulette-s4}

Subtract the survival probability with another spin from the probability without another spin:

$$
\frac34-\frac23
=\frac9{12}-\frac8{12}
=\boxed{\frac1{12}}.
$$

In this model, the survival probability without another spin is higher by $$8\frac13$$ percentage points: $$75\%$$ versus $$66\frac23\%$$.

</div>
</div>


<div class="fc-card" id="card-chaos" data-title="Card Chaos" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 13</span><span class="fc-title">Card Chaos</span></div>
<div class="fc-question" markdown="1">

There are 2 containers and 100 different cards labeled 1 through 100. Each card is placed into one of the two containers, chosen uniformly at random. What is the expected value of the smallest card in the container that holds card 100? The answer has the form $$a(1-a^{-b})$$ for integers $$a$$ and $$b$$. Compute $$ab$$.

Assume each card’s container is chosen independently.

Asked at: Optiver.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Only whether each card shares a container with card 100 matters. What is the probability that card $$k<100$$ does?
2. Let $$M$$ be the smallest card in card 100’s container. Use the tail-sum formula $$\mathbb E[M]=\sum_{k\ge1}P(M\ge k)$$.
3. When is $$M\ge k$$? Write its probability as a power of $$\frac12$$ and sum the geometric series.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Describe the container of card 100 {#fc-card-chaos-s1}

Each card $$1,\ldots,99$$ is in the same container as card 100 with probability $$\frac12$$, independently. Card 100 is always there, so the minimum $$M$$ is at most 100.

#### 2. Find the tail probabilities {#fc-card-chaos-s2}

$$M\ge k$$ means none of cards $$1,\ldots,k-1$$ is with card 100:

$$
P(M\ge k)=\left(\frac12\right)^{k-1},\qquad k=1,\ldots,100.
$$

#### 3. Apply the tail-sum formula {#fc-card-chaos-s3}

$$
\mathbb E[M]=\sum_{k=1}^{100}\left(\frac12\right)^{k-1}=\frac{1-2^{-100}}{1-\frac12}=2\left(1-2^{-100}\right).
$$

#### 4. Read off the answer {#fc-card-chaos-s4}

This matches $$a(1-a^{-b})$$ with $$a=2$$ and $$b=100$$:

$$
ab=\boxed{200}.
$$

A simulation with 100,000 trials gives an average of about 2.003, consistent with $$\mathbb E[M]\approx2$$.

#### 5. Interpret the result {#fc-card-chaos-s5}

The minimum is card 1 with probability $$\frac12$$, card 2 with probability $$\frac14$$, and so on, so it averages almost exactly 2. The tiny correction $$2^{-100}$$ comes from the cap at 100: card 100 itself is the minimum only if all 99 other cards went to the other container.

</div>
</div>


<div class="fc-card" id="card-select-strategy" data-title="Card Select Strategy" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 14</span><span class="fc-title">Card Select Strategy</span></div>
<div class="fc-question" markdown="1">

A deck of 100 cards numbered 1 through 100 is shuffled and dealt one card at a time. For each card you choose to keep it or discard it, and each discard costs 1. At the end you are paid the average value of the cards you kept, minus your discard costs. What is the optimal strategy, and what are the expected earnings?

Assume you must keep at least one card, so the average is defined, and you decide on each card when it is dealt.

Asked at: Optiver.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. What do you earn if you keep every card?
2. Suppose you discard $$D$$ cards. Even with perfect knowledge of the deck, what is the highest possible average of the cards you keep?
3. Compare that best case with the cost of the $$D$$ discards. Is discarding ever worth it?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Value of keeping everything {#fc-card-select-strategy-s1}

Keeping all 100 cards gives the average of 1 through 100, at no cost:

$$
\frac{1+100}2=50.5.
$$

#### 2. Bound any strategy that discards {#fc-card-select-strategy-s2}

If you discard $$D$$ cards, you keep $$100-D$$ cards. Their average is at most the average of the $$100-D$$ largest cards, $$D+1,\ldots,100$$:

$$
\frac{(D+1)+100}2=50.5+\frac D2.
$$

So the payout is at most

$$
50.5+\frac D2-D=50.5-\frac D2.
$$

#### 3. Conclude the optimal strategy {#fc-card-select-strategy-s3}

The bound is below 50.5 for every $$D\ge1$$, even with perfect knowledge of the deck. So the optimal strategy is to **keep every card**, and the expected earnings are

$$
\boxed{50.5}.
$$

#### 4. Interpret the result {#fc-card-select-strategy-s4}

Discarding one card can raise the average by at most about half a point, but it always costs a full point. Selective strategies such as “discard low cards early” look attractive, but they cannot beat the perfect-information bound, which already loses.

</div>
</div>


<div class="fc-card" id="chance-meeting" data-title="Chance Meeting" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 15</span><span class="fc-title">Chance Meeting</span></div>
<div class="fc-question" markdown="1">

Two quants plan to meet for dinner. Each arrives at a uniformly random time between 8:00 pm and 9:00 pm, independently of the other, waits exactly 10 minutes, and then leaves if the other has not arrived. What is the probability that they meet?

Assume arrival times are independent and uniform on the hour, and they meet exactly when their arrival times differ by at most 10 minutes. Someone arriving after 8:50 pm still waits the full 10 minutes, even past 9:00 pm.

**Variant (Five Rings):** $$X$$ and $$Y$$ are independent and uniform on $$(0,1)$$. Find $$P\left(X-Y>\frac12\;\middle\vert \;X+Y<1\right)$$.

Asked at: Citadel, SIG, Five Rings, Belvedere Trading.
Difficulty: Medium (main question medium, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Measure arrival times in hours after 8:00 pm, so each is uniform on $$[0,1]$$. Write the meeting condition as an inequality.
2. Represent the pair of arrival times as a point in the unit square. Which region corresponds to a meeting?
3. The complement consists of two triangles in the corners. Compute their area and subtract from 1.
4. **Variants:** Draw both regions in the unit square and compare areas.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

Let $$X$$ and $$Y$$ be the arrival times in hours after 8:00 pm, independent and uniform on $$[0,1]$$.

#### 1. Write the meeting condition {#fc-chance-meeting-s1}

Each person waits 10 minutes, which is $$\frac16$$ of an hour. They meet exactly when the later arrival comes within $$\frac16$$ hour of the earlier one:

$$
|X-Y|\le\frac16.
$$

#### 2. Represent the problem geometrically {#fc-chance-meeting-s2}

The point $$(X,Y)$$ is uniform on the unit square, so probabilities are areas. The meeting region is the band around the diagonal $$Y=X$$ between the lines $$Y=X-\frac16$$ and $$Y=X+\frac16$$.

#### 3. Compute the complement {#fc-chance-meeting-s3}

They fail to meet when $$Y>X+\frac16$$ or $$Y<X-\frac16$$. Each of these regions is a right triangle with legs $$1-\frac16=\frac56$$, so each has area $$\frac12\left(\frac56\right)^2$$. Together,

$$
P(\text{no meeting})=2\times\frac12\left(\frac56\right)^2=\frac{25}{36}.
$$

#### 4. Calculate the probability {#fc-chance-meeting-s4}

$$
P(\text{meet})=1-\frac{25}{36}=\boxed{\frac{11}{36}\approx30.56\%}.
$$

#### 5. Interpret the result {#fc-chance-meeting-s5}

Each person is present for only $$\frac16$$ of the hour, yet the chance of meeting is almost twice that. Either person can be the one who waits, which doubles the window: the band has width $$\frac16$$ on each side of the diagonal. In general, with waiting time $$w$$ as a fraction of the window, the answer is $$1-(1-w)^2$$.

#### 6. Variant: conditioning in the unit square {#fc-chance-meeting-s6}

$$X+Y<1$$ is a triangle of area $$\frac12$$. Inside it, $$X-Y>\frac12$$ is the triangle with corners $$\left(\frac12,0\right)$$, $$(1,0)$$, $$\left(\frac34,\frac14\right)$$, of area $$\frac1{16}$$. So $$P=\frac{1/16}{1/2}=\boxed{\frac18}$$.

</div>
</div>


<div class="fc-card" id="change-conundrum" data-title="Change Conundrum" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 16</span><span class="fc-title">Change Conundrum</span></div>
<div class="fc-question" markdown="1">

Brian has exactly 60 cents in nickels (5 cents), dimes (10 cents) and quarters (25 cents). Let $$N$$ be the number of coins. For some $$N$$, the total and $$N$$ determine exactly how many of each coin he has; for others, two or more combinations are possible. What is the smallest $$N$$ for which the total and $$N$$ are not enough to identify the coins?

Assume Brian has at least one coin and any of the three types may be absent.

Asked at: IMC.

Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Let $$n$$, $$d$$, $$q$$ be the numbers of nickels, dimes and quarters. Write the two equations for the total value and the number of coins.
2. The number of quarters is 0, 1 or 2. For each, list the possible $$(n,d)$$.
3. Group the combinations by $$N=n+d+q$$ and find the smallest $$N$$ that appears twice.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. List all combinations {#fc-change-conundrum-s1}

Solving $$5n+10d+25q=60$$:

| $$N$$ | Combinations $$(n,d,q)$$ |
|---:|---|
| 3 | $$(0,1,2)$$ |
| 4 | $$(2,0,2)$$ |
| 5 | $$(1,3,1)$$ |
| 6 | $$(0,6,0)$$, $$(3,2,1)$$ |
| 7 | $$(2,5,0)$$, $$(5,1,1)$$ |
| 8 | $$(4,4,0)$$, $$(7,0,1)$$ |
| 9 to 12 | one each |

#### 2. Find the first repeat {#fc-change-conundrum-s2}

$$N=3,4,5$$ each have one combination, and no combination uses 1 or 2 coins. The first $$N$$ with two combinations is

$$
\boxed{6}:\ \text{six dimes, or three nickels, two dimes and a quarter}.
$$

#### 3. Interpret the result {#fc-change-conundrum-s3}

Two combinations with the same value and the same number of coins must differ by a trade that keeps both. The smallest such trade is 4 dimes for 3 nickels and 1 quarter: both are 40 cents in 4 coins. Six dimes is the first combination that contains 4 dimes to trade, which is why the ambiguity starts at $$N=6$$.

</div>
</div>


<div class="fc-card" id="chasing-aces" data-title="Chasing Aces" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 17</span><span class="fc-title">Chasing Aces</span></div>
<div class="fc-question" markdown="1">

On average, how many cards must be turned over from a standard 52-card deck to see the first ace?

Assume the deck is well shuffled, and the count includes the ace itself.

**Variant (Two Sigma):** A deck of 52 cards is split into a 39-card deck and a 13-card deck. You and a friend each take one deck and turn cards until the first ace; fewer cards wins. A deck with no ace loses, and ties have no winner. Which deck should you choose: answer 13, 39, or $$-1$$ if it makes no difference?

**Variant (Worldquant):** A basket holds 4 green and 50 red apples. Apples are removed one at a time, without replacement, until all 4 green apples are out. What is the expected number of apples left in the basket?

Asked at: Optiver, Two Sigma, Worldquant, Akuna Capital, Hudson River Trading, IMC.
Difficulty: Medium (main question medium, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. The 4 aces split the 48 other cards into 5 groups: before the first ace, between aces, and after the last ace.
2. By symmetry, how many non-aces does each group hold on average?
3. Add the ace itself.
4. **Variants:** Use the gap idea again: the special cards split the others into equally sized gaps on average. For the split deck, also ask how likely the small deck is to have no ace at all.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Split the non-aces into gaps {#fc-chasing-aces-s1}

The 4 aces divide the deck into 5 gaps. Every non-ace falls into one of them.

#### 2. Use symmetry {#fc-chasing-aces-s2}

A given non-ace is equally likely to be in any of the 5 gaps, because its position relative to the 4 aces is uniformly random. So the gap before the first ace holds on average

$$
\frac{48}5=9.6
$$

non-aces.

#### 3. Calculate the answer {#fc-chasing-aces-s3}

The first ace comes after those cards:

$$
\mathbb E[\text{cards turned}]=9.6+1=\boxed{\frac{53}5=10.6}.
$$

#### 4. Interpret the result {#fc-chasing-aces-s4}

In general, with $$n$$ cards of which $$k$$ are special, the first special card is at position $$\frac{n+1}{k+1}$$ on average. The tempting answer $$\frac{52}4=13$$ treats the aces as evenly spaced with one at the end of each block, which ignores the extra gap at the end of the deck.

#### 5. Variants: gaps between special cards {#fc-chasing-aces-s5}

**Apples.** The 4 green apples split the 50 red ones into 5 gaps of $$\frac{50}5=10$$ on average. The apples left after the last green one are exactly the last gap, so on average $$\boxed{10}$$ apples remain.

**Split deck.** An exact count over all placements of the 4 aces gives: the 39-card deck wins with probability $$\frac{10622}{20825}\approx51.0\%$$, the 13-card deck with $$\frac{9472}{20825}\approx45.5\%$$, and ties happen $$\approx3.5\%$$ of the time. Choose $$\boxed{39}$$. The small deck often finds an ace quickly, but it has no ace at all with probability $$\binom{39}4/\binom{52}4\approx30\%$$, and then it loses automatically.

</div>
</div>


<div class="fc-card" id="coin-clash" data-title="Coin Clash" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 18</span><span class="fc-title">Coin Clash</span></div>
<div class="fc-question" markdown="1">

Emilia has $$n+1$$ fair coins, while Ron has $$n$$ fair coins. Both flip all of their coins. What is the probability that Emilia flips more heads than Ron?

Assume all flips are independent and $$n\ge0$$ is an integer.

Asked at: Jane Street, Citadel, SIG, Goldman Sachs, Hudson River Trading, Worldquant.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Set aside one of Emilia’s coins. Compare the heads on her remaining $$n$$ coins with Ron’s $$n$$ coins.
2. Use symmetry: in that comparison of $$n$$ coins against $$n$$ coins, which is more likely, Emilia ahead or Ron ahead?
3. Consider each of the three cases (Emilia ahead, Ron ahead, tied) and ask whether the extra coin can change the result.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

Let:

- $$E$$: the number of heads on Emilia’s first $$n$$ coins.
- $$X$$: the result of Emilia’s extra coin, 1 for heads and 0 for tails.
- $$R$$: the number of heads on Ron’s $$n$$ coins.

Emilia’s total is $$E+X$$.

#### 1. Compare equal-sized groups {#fc-coin-clash-s1}

$$E$$ and $$R$$ each count heads in $$n$$ fair, independent flips, so they have the same distribution. Swapping their roles shows that

$$
P(E>R)=P(E<R).
$$

Call this common value $$p$$, and let $$q=P(E=R)$$. The three cases cover every possibility, so

$$
2p+q=1.
$$

#### 2. Check how the extra coin affects each case {#fc-coin-clash-s2}

- **$$E>R$$:** then $$E+X\ge E>R$$, so Emilia wins whatever the extra coin shows.
- **$$E<R$$:** then $$E+1\le R$$, so $$E+X\le R$$ and Emilia cannot win.
- **$$E=R$$:** Emilia wins exactly when the extra coin is heads, with probability $$\frac12$$.

#### 3. Calculate the probability {#fc-coin-clash-s3}

Combining the cases,

$$
P(\text{Emilia wins})=p+\frac12q=\frac{2p+q}{2}=\boxed{\frac12}.
$$

#### 4. Verify with a small case {#fc-coin-clash-s4}

For $$n=1$$, Emilia has 2 coins and Ron has 1. Emilia wins when she has 2 heads (probability $$\frac14$$), or 1 head while Ron has 0 (probability $$\frac12\cdot\frac12=\frac14$$). The total is $$\frac12$$, as predicted.

#### 5. Interpret the result {#fc-coin-clash-s5}

The answer does not depend on $$n$$. Another way to see it: Emilia has more heads than Ron exactly when she has **no more** tails than Ron. Swapping heads and tails turns “Emilia wins” into its complement, and a fair coin treats heads and tails identically, so the two events must each have probability $$\frac12$$.

</div>
</div>


<div class="fc-card" id="coin-dice-quest" data-title="Coin Dice Quest" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 19</span><span class="fc-title">Coin Dice Quest</span></div>
<div class="fc-question" markdown="1">

A fair coin is tossed until the first head appears. If the first head comes on toss $$n$$, a fair six-sided die is then rolled $$n$$ times. What is the probability that at least one 1 appears among the die rolls?

Assume all tosses and rolls are independent.

Asked at: Optiver.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Find $$P(N=n)$$ for the toss of the first head.
2. Given $$N=n$$, what is the probability of no 1 in $$n$$ rolls?
3. Use the law of total probability and sum the geometric series for the complement.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Distribution of the number of rolls {#fc-coin-dice-quest-s1}

The first head comes on toss $$n$$ with probability

$$
P(N=n)=\left(\frac12\right)^n,\qquad n=1,2,\ldots
$$

#### 2. Condition on the number of rolls {#fc-coin-dice-quest-s2}

Given $$N=n$$, the probability of no 1 in $$n$$ rolls is $$\left(\frac56\right)^n$$.

#### 3. Sum over n {#fc-coin-dice-quest-s3}

By the law of total probability,

$$
P(\text{no }1)=\sum_{n\ge1}\left(\frac12\right)^n\left(\frac56\right)^n=\sum_{n\ge1}\left(\frac5{12}\right)^n=\frac{5/12}{1-5/12}=\frac57.
$$

#### 4. Calculate the answer {#fc-coin-dice-quest-s4}

$$
P(\text{at least one }1)=1-\frac57=\boxed{\frac27\approx28.57\%}.
$$

#### 5. Interpret the result {#fc-coin-dice-quest-s5}

On average the die is rolled twice, and two rolls give a 1 with probability $$1-\frac{25}{36}\approx30.6\%$$. The true answer is a little lower because the number of rolls is random, and $$1-\left(\frac56\right)^n$$ grows more slowly than linearly in $$n$$, so averaging over $$n$$ loses a little.

</div>
</div>


<div class="fc-card" id="coin-flip-balance" data-title="Coin Flip Balance" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 20</span><span class="fc-title">Coin Flip Balance</span></div>
<div class="fc-question" markdown="1">

Alice and Bob each choose the probability of heads for their own coin, then both flip. If both show heads, Alice pays Bob 6. If both show tails, Alice pays Bob 4. Otherwise, Bob pays Alice 5. Alice must announce her probability $$p_1$$ before Bob chooses his $$p_2$$. Answer each of the following:

1. The set of $$p_1$$ for which Bob’s expected value is non-positive whatever he chooses is an interval $$[a,b]$$ with rational endpoints. Find $$b-a$$.
2. If $$p_1=\frac34$$, the values of $$p_2$$ that give Bob a positive expected return form an interval $$(a,1]$$. Find $$a$$.

Assume $$p_1,p_2\in[0,1]$$ and the flips are independent.

Asked at: Optiver.
Difficulty: Medium (part 1 medium, part 2 medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Write Bob’s expected value $$E_B(p_1,p_2)$$ from the four outcomes.
2. For fixed $$p_1$$, $$E_B$$ is linear in $$p_2$$. Where does a linear function on $$[0,1]$$ reach its maximum?
3. **Part 1:** Require Bob’s value to be at most 0 at both $$p_2=0$$ and $$p_2=1$$, and solve for $$p_1$$.
4. **Part 2:** Substitute $$p_1=\frac34$$ and solve $$E_B>0$$ for $$p_2$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Interval $$\left[\frac49,\frac5{11}\right]$$ | $$b-a=\frac1{99}$$ |
| 2. Bob profits for $$p_2>a$$ | $$a=\frac{11}{24}$$ |

#### 1. Write Bob’s expected value {#fc-coin-flip-balance-s1}

Bob gains 6 on HH and 4 on TT, and loses 5 on HT or TH:

$$
E_B=6p_1p_2+4(1-p_1)(1-p_2)-5\bigl[p_1(1-p_2)+(1-p_1)p_2\bigr].
$$

Collecting terms in $$p_2$$,

$$
E_B=(4-9p_1)+(20p_1-9)\,p_2.
$$

#### 2. Find Bob’s best response {#fc-coin-flip-balance-s2}

For fixed $$p_1$$, $$E_B$$ is linear in $$p_2$$, so Bob’s best value is at an endpoint:

$$
\max_{p_2}E_B=\max\bigl(4-9p_1,\ 11p_1-5\bigr),
$$

from $$p_2=0$$ and $$p_2=1$$.

#### 3. Solve part 1 {#fc-coin-flip-balance-s3}

Bob cannot make a profit exactly when both endpoint values are at most 0:

$$
4-9p_1\le0\quad\text{and}\quad11p_1-5\le0\quad\Longleftrightarrow\quad\frac49\le p_1\le\frac5{11}.
$$

So $$b-a=\frac5{11}-\frac49=\frac{45-44}{99}=\boxed{\frac1{99}}$$.

#### 4. Solve part 2 {#fc-coin-flip-balance-s4}

With $$p_1=\frac34$$,

$$
E_B=\left(4-\frac{27}4\right)+\left(15-9\right)p_2=-\frac{11}4+6p_2,
$$

which is positive when $$p_2>\frac{11}{24}$$. So $$a=\boxed{\frac{11}{24}}$$.

#### 5. Interpret the result {#fc-coin-flip-balance-s5}

Alice can protect herself only by choosing $$p_1$$ in a very narrow window around 0.45. Announcing $$p_1=\frac34$$ is far outside it, and Bob then profits by choosing any $$p_2$$ above $$\frac{11}{24}$$, most of all with $$p_2=1$$.

</div>
</div>


<div class="fc-card" id="coin-stratagem" data-title="Coin Stratagem" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 21</span><span class="fc-title">Coin Stratagem</span></div>
<div class="fc-question" markdown="1">

Two players take turns placing identical coins inside a fixed circular table. Coins may not overlap or stick out over the edge. The player who cannot place a coin loses. If you move first, do you have a winning strategy?

Assume coins can be placed anywhere that satisfies the rules, and the table is large enough for at least one coin.

Asked at: Worldquant.

Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. The table has a symmetry that maps every legal position to another one. Which point is fixed by it?
2. If you could always copy your opponent’s move, would you ever be the one unable to move?
3. What should your first move be so that copying is always possible?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Make the first move in the center {#fc-coin-stratagem-s1}

Place your first coin exactly at the center of the table.

#### 2. Mirror every move {#fc-coin-stratagem-s2}

Whenever your opponent places a coin at a point $$P$$, place yours at the point opposite $$P$$ through the center.

#### 3. Why the mirror move is always legal {#fc-coin-stratagem-s3}

After each of your turns, the coins are symmetric about the center. If your opponent’s coin at $$P$$ is legal, its mirror image lies inside the table too, since the table is symmetric. It cannot overlap your opponent’s new coin, because a coin overlapping its own mirror image would have to cover the center, which is already taken. It cannot overlap any older coin either, because then the opponent’s coin would overlap that coin’s mirror image.

#### 4. State the answer {#fc-coin-stratagem-s4}

You always have a move after your opponent moves, so your opponent is the one who runs out first:

$$
\boxed{\text{yes: take the center, then mirror every move}}.
$$

#### 5. Interpret the result {#fc-coin-stratagem-s5}

Symmetry strategies work whenever the board has a symmetry with a single fixed point that the first player can occupy. The same idea wins many “last player to move” games.

</div>
</div>


<div class="fc-card" id="concert-mystery-math" data-title="Concert Mystery Math" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 22</span><span class="fc-title">Concert Mystery Math</span></div>
<div class="fc-question" markdown="1">

Of the people attending a concert, $$\frac5{12}$$ are adults. A bus carrying 50 more people arrives. Now $$\frac{11}{25}$$ of the attendees are adults. What is the minimum number of adults who could have been at the concert before the bus arrived?

Assume the numbers of attendees and adults are whole numbers at both times, and the bus carries between 0 and 50 adults.

Asked at: Jane Street, Two Sigma.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Let $$N$$ be the number of attendees before the bus arrives. What must $$N$$ be divisible by for $$\frac5{12}N$$ to be a whole number?
2. After the bus arrives there are $$N+50$$ attendees. What must $$N+50$$, and therefore $$N$$, be divisible by?
3. Combine the two conditions to write $$N$$ in terms of a single positive integer, then express the number of adults on the bus.
4. That number must be between 0 and 50. Choose the smallest $$N$$ that works.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

Let:

- $$N$$: the number of attendees before the bus.
- $$b$$: the number of adults on the bus, with $$0\le b\le50$$.

#### 1. Use the first fraction {#fc-concert-mystery-math-s1}

Before the bus there are $$\frac5{12}N$$ adults. Since 5 and 12 share no factor, this is a whole number only when

$$
12\mid N.
$$

#### 2. Use the second fraction {#fc-concert-mystery-math-s2}

After the bus there are $$N+50$$ attendees and $$\frac{11}{25}(N+50)$$ adults. Since 11 and 25 share no factor, this requires $$25\mid N+50$$. Because $$25\mid50$$, this is the same as

$$
25\mid N.
$$

#### 3. Combine the conditions {#fc-concert-mystery-math-s3}

$$N$$ must be divisible by both 12 and 25, which share no factor, so $$N$$ is a multiple of 300:

$$
N=300m,\qquad m=1,2,3,\ldots
$$

Then the adults before and after are

$$
\frac5{12}\cdot300m=125m,\qquad \frac{11}{25}(300m+50)=132m+22.
$$

#### 4. Check the bus {#fc-concert-mystery-math-s4}

The adults on the bus are the difference:

$$
b=(132m+22)-125m=7m+22.
$$

We need $$0\le b\le50$$, which holds for $$m=1,2,3,4$$. The smallest choice, $$m=1$$, gives $$N=300$$ and

$$
\boxed{125\text{ adults before the bus}}.
$$

#### 5. Verify the answer {#fc-concert-mystery-math-s5}

With $$m=1$$, the bus carries $$b=29$$ adults and 21 children. Before: $$125$$ of $$300$$ is $$\frac5{12}$$. After: $$125+29=154$$ adults out of $$350$$ attendees, and

$$
\frac{154}{350}=\frac{11}{25}.
$$

Both fractions match, so 125 is achievable, and no smaller multiple of 300 exists.

</div>
</div>


<div class="fc-card" id="counting-ones-challenge" data-title="Counting Ones Challenge" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 23</span><span class="fc-title">Counting Ones Challenge</span></div>
<div class="fc-question" markdown="1">

How many times does the digit 1 appear when you write out all the integers from 1 through 1000?

Assume the numbers are written in ordinary decimal notation, without leading zeros, and every occurrence of the digit counts (so 11 contributes two 1s).

**Variant (IMC):** How many positive integers up to 100000 contain two adjacent digits 1 somewhere in their decimal form?

**Variant (Akuna Capital):** What is the sum of all integers from 1 to 100 that contain neither the digit 7 nor the digit 8?

**Variant (Two Sigma):** What is the total of all the digits of all the numbers from 1 to 1,000,000? For example, 46 contributes $$4+6=10$$.

Asked at: Jane Street, IMC, Akuna Capital, Two Sigma.
Difficulty: Medium (main question easy, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Handle 1000 separately and focus on 1 through 999.
2. Pad every number from 0 to 999 with leading zeros to exactly three digits. Do the added zeros change the count of 1s?
3. In the padded list, how often does each digit appear in the units position? In the tens and hundreds positions?
4. **Variants:** Pad numbers with leading zeros so every position behaves the same. For the adjacent 1s, count strings that **avoid** “11” with a short recursion and subtract.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Pad the numbers to three digits {#fc-counting-ones-challenge-s1}

Write each number from 0 to 999 as a three-digit string: 000, 001, …, 999. Leading zeros add only 0s, and including 0 adds no 1s, so the count of 1s from 1 to 999 is unchanged.

#### 2. Count by position {#fc-counting-ones-challenge-s2}

The 1,000 strings 000 through 999 are every possible choice of three digits. Fix the units position: each of the 10 digits appears there in exactly

$$
\frac{1000}{10}=100
$$

strings, because the other two positions can be anything. The same holds for the tens and hundreds positions.

Therefore, the digit 1 appears 100 times in each of the three positions:

$$
3\times100=300.
$$

#### 3. Add the last number {#fc-counting-ones-challenge-s3}

The number 1000 contains one more 1. The total is

$$
300+1=\boxed{301}.
$$

#### 4. Verify with a smaller case {#fc-counting-ones-challenge-s4}

From 1 through 100, the same method gives $$2\times10=20$$ ones for 1 through 99, plus one for 100, which is 21. Listing them directly: 1, 10, 11 (two), 12 through 19, and 21, 31, …, 91 give $$1+1+2+8+8=20$$, plus 100 gives 21.

#### 5. Interpret the result {#fc-counting-ones-challenge-s5}

Counting **by position** avoids the usual pitfall of counting numbers that contain a 1. That approach undercounts, because numbers such as 11, 111 and 101 contain more than one 1.

#### 6. Variants: digit counting by position {#fc-counting-ones-challenge-s6}

**Digit sum to 1,000,000.** The strings 000000 to 999999 use each digit 100,000 times in each of 6 positions, so the digits add up to $$6\times45\times100000=27000000$$. The number 1,000,000 adds 1: $$\boxed{27000001}$$.

**Avoiding 7 and 8.** Among 00 to 99, both digits come from the 8 allowed digits $$\{0,1,2,3,4,5,6,9\}$$, which add up to 30. Each allowed digit appears 8 times in each position, so the sum is $$8\times30\times10+8\times30=2640$$. Adding 100 gives $$\boxed{2740}$$.

**Two adjacent 1s.** Let $$a_n$$ count digit strings of length $$n$$ with no “11”. A string ends in a non-1 digit (9 ways, any valid prefix) or in a 1 preceded by a non-1, giving $$a_n=9a_{n-1}+9a_{n-2}$$ with $$a_0=1$$, $$a_1=10$$. Then $$a_5=96309$$, so 3,691 of the strings 00000 to 99999 contain “11”; 100000 does not. The answer is $$\boxed{3691}$$.

</div>
</div>


<div class="fc-card" id="covariance-conundrum" data-title="Covariance Conundrum" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 24</span><span class="fc-title">Covariance Conundrum</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. Random variables $$X$$ and $$Y$$ have standard deviations $$\sigma_X=4$$, $$\sigma_Y=7$$ and $$\sigma_{X+Y}=11$$. Determine the correlation $$\rho(X,Y)$$.
2. A pizza restaurant has 25 workers who make pizzas independently. The number of pizzas each worker makes in a day has standard deviation 60. What is the standard deviation of the restaurant’s total daily output?

Assume all variances are finite. In part 2, the workers’ outputs are independent.

**Variant (Five Rings, Transmarket Group):** $$X$$ and $$Y$$ have correlation 1 and $$\sigma_Y<\sigma_X$$. Find the correlation between $$X+Y$$ and $$X-Y$$.

**Variant (Transmarket Group):** $$\operatorname{Var}(X)=9$$, $$\operatorname{Var}(Y)=16$$ and $$\rho(X,Y)=-\frac38$$. Find the standard deviation of $$X+Y$$.

**Variant (Akuna Capital):** $$\operatorname{Var}(X_1)=24$$ and $$\operatorname{Var}(X_2)=6$$ (the means are $$-3$$ and 7). What is the largest possible $$\operatorname{Cov}(X_1,X_2)$$?

**Variant (Five Rings):** $$X$$ and $$Y$$ have standard deviations 1 and 3, and $$X+Y$$ has standard deviation 4. Find their correlation.

**Variant (Transmarket Group):** $$X$$ and $$Y$$ both have variance 16. Find $$\operatorname{Corr}(X+Y,X-Y)$$.

**Variant (Squarepoint Capital):** A fair die is rolled $$n$$ times. Let $$X$$ count the 1s and $$Y$$ the 5s. Find $$\operatorname{Corr}(X,Y)$$.

Asked at: Citadel, Five Rings, Transmarket Group, Akuna Capital, Squarepoint Capital.
Difficulty: Medium (part 1 easy, part 2 easy, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Variance of a sum:** Write $$\operatorname{Var}(X+Y)$$ in terms of $$\operatorname{Var}(X)$$, $$\operatorname{Var}(Y)$$ and the covariance. Express the covariance using $$\rho$$.
2. **Correlation:** Substitute the given values and solve for $$\rho$$. What does the answer say about how $$X$$ and $$Y$$ are related?
3. **Pizza:** For independent variables, which quantities add: standard deviations or variances?
4. **Variants:** Use $$\operatorname{Cov}(X+Y,X-Y)=\operatorname{Var}X-\operatorname{Var}Y$$, the variance-of-a-sum formula, and $$\vert \operatorname{Cov}\vert \le\sigma_X\sigma_Y$$. For the dice counts, write each count as a sum of per-roll indicators.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Correlation | $$\rho=1$$ |
| 2. Standard deviation of total output | $$300$$ |

#### 1. Reminder: the variance of a sum {#fc-covariance-conundrum-s1}

For any two random variables with finite variances,

$$
\boxed{\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)+2\rho\,\sigma_X\sigma_Y},
$$

since $$\operatorname{Cov}(X,Y)=\rho\,\sigma_X\sigma_Y$$.

#### 2. Solve for the correlation {#fc-covariance-conundrum-s2}

Substituting the values,

$$
11^2=4^2+7^2+2\rho\times4\times7\quad\Longrightarrow\quad121=65+56\rho\quad\Longrightarrow\quad\rho=\boxed{1}.
$$

#### 3. Interpret part 1 {#fc-covariance-conundrum-s3}

$$\sigma_{X+Y}=11=4+7=\sigma_X+\sigma_Y$$. Standard deviations add exactly only when the variables are perfectly positively correlated, so $$Y$$ is an increasing linear function of $$X$$ (plus a constant), namely $$Y=\frac74X+c$$.

#### 4. Solve part 2 {#fc-covariance-conundrum-s4}

The 25 outputs are independent, so their covariances are zero and the variances add:

$$
\operatorname{Var}(\text{total})=25\times60^2,\qquad \sigma_{\text{total}}=\sqrt{25}\times60=\boxed{300}.
$$

#### 5. Why standard deviations do not simply add {#fc-covariance-conundrum-s5}

Adding standard deviations, $$25\times60=1500$$, would be correct only if all workers rose and fell together, the perfectly correlated case of part 1. Independent fluctuations partly cancel, so the total spread grows like $$\sqrt n$$ rather than $$n$$.

#### 6. Variants: six correlation questions {#fc-covariance-conundrum-s6}

- **Correlation 1:** $$Y=aX+b$$ with $$0<a<1$$, so $$X+Y$$ and $$X-Y$$ are both increasing functions of $$X$$: correlation $$\boxed{1}$$.
- **Negative correlation:** $$9+16+2\left(-\frac38\right)(3)(4)=16$$, so the standard deviation is $$\boxed{4}$$.
- **Largest covariance:** $$\sqrt{24\times6}=\boxed{12}$$, reached when the variables are perfectly correlated; the means do not matter.
- **Standard deviations 1, 3, 4:** $$16=1+9+2\rho\cdot3$$ gives $$\rho=\boxed{1}$$, as in part 1.
- **Equal variances:** $$\operatorname{Cov}(X+Y,X-Y)=16-16=0$$, so the correlation is $$\boxed{0}$$.
- **Dice counts:** on one roll, the indicators of “1” and “5” have covariance $$0-\frac1{36}$$; summed over $$n$$ rolls, $$\operatorname{Cov}(X,Y)=-\frac n{36}$$ and $$\operatorname{Var}X=\operatorname{Var}Y=\frac{5n}{36}$$, so $$\operatorname{Corr}=\boxed{-\frac15}$$.

</div>
</div>


<div class="fc-card" id="crash-watch-probability" data-title="Crash Watch Probability" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 25</span><span class="fc-title">Crash Watch Probability</span></div>
<div class="fc-question" markdown="1">

You are at a bus station watching traffic. The probability of seeing at least one collision during a 60-minute period is $$\frac34$$. What is the probability of seeing at least one collision during a 30-minute period?

Assume collisions are equally likely at any moment, and what happens in non-overlapping time periods is independent. In other words, collisions follow a time-homogeneous process, such as a Poisson process.

Asked at: Jane Street, Optiver.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Work with the complement: what is the probability of seeing **no** collision in 60 minutes?
2. Split the hour into two 30-minute halves. How are the “no collision” events for the two halves related to the “no collision” event for the whole hour?
3. Use independence and the fact that both halves behave identically to solve for the probability of no collision in one half.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

Let $$q$$ be the probability of seeing no collision in a 30-minute period.

#### 1. Take the complement {#fc-crash-watch-probability-s1}

The probability of at least one collision in an hour is $$\frac34$$, so

$$
P(\text{no collision in 60 minutes})=1-\frac34=\frac14.
$$

#### 2. Split the hour into two halves {#fc-crash-watch-probability-s2}

There is no collision in the hour exactly when there is no collision in the first half **and** no collision in the second half. The halves do not overlap, so these events are independent, and each has probability $$q$$ because the process is the same at all times. Therefore,

$$
q^2=\frac14.
$$

#### 3. Solve for one half hour {#fc-crash-watch-probability-s3}

Since $$q$$ is a probability, it is non-negative:

$$
q=\frac12.
$$

The probability of at least one collision in 30 minutes is

$$
1-q=\boxed{\frac12}.
$$

#### 4. Check with a Poisson model {#fc-crash-watch-probability-s4}

If collisions form a Poisson process with rate $$\mu$$ per hour, then $$P(\text{none in }t\text{ hours})=e^{-\mu t}$$. The condition $$e^{-\mu}=\frac14$$ gives

$$
e^{-\mu/2}=\sqrt{\tfrac14}=\frac12,
$$

the same answer.

#### 5. Why the answer is not 3/8 {#fc-crash-watch-probability-s5}

Halving the probability, $$\frac12\times\frac34=\frac38$$, treats probability as if it scaled linearly with time. That fails because seeing a collision in both halves is counted only once in the hour. The quantity that combines simply over time is the probability of **no** collision, which multiplies across independent periods.

</div>
</div>


<div class="fc-card" id="cube-painting-permutations" data-title="Cube Painting Permutations" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 26</span><span class="fc-title">Cube Painting Permutations</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. Each face of a cube gets a different one of 6 colors. How many distinct colorings are there, counting rotations of the cube as the same? (Goldman Sachs; Two Sigma asks the same about numbering a die)
2. A bracelet has 6 equally spaced positions for 3 red and 3 blue beads. How many distinct bracelets are there, counting rotations (but not reflections) as the same? (Old Mission)
3. The 6 faces of a cube get 6 different colors at random. What is the probability that the red, green and blue faces meet at one corner? (Two Sigma)
4. Each corner of a cube is colored with one of two colors so that corners joined by an edge always differ. How many such colorings are there? (IMC)

Assume in part 4 that the corners are labeled, so rotations count as different.

Difficulty: Medium (part 1 medium, part 2 medium, part 3 medium, part 4 easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Rotations of a cube:** A cube has 24 rotations. When all colors differ, no rotation except the identity fixes a coloring.
2. **Bracelets:** Use Burnside’s lemma: average the number of colorings fixed by each of the 6 rotations.
3. **Meeting at a corner:** Three faces meet at a corner exactly when no two of them are opposite.
4. **Corners:** The cube’s corners split into two sets of 4 with no edges inside a set.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Six-color cube | $$30$$ |
| 2. Bracelets | $$4$$ |
| 3. Red, green, blue at a corner | $$\frac25$$ |
| 4. Corner colorings | $$2$$ |

#### 1. Six different colors {#fc-cube-painting-permutations-s1}

There are $$6!=720$$ colorings of the labeled faces. Each is fixed only by the identity, so each distinct coloring appears $$24$$ times: $$\frac{720}{24}=\boxed{30}$$.

#### 2. Bracelets by Burnside’s lemma {#fc-cube-painting-permutations-s2}

The identity fixes $$\binom63=20$$ arrangements. Rotations by 2 or 4 positions split the beads into two cycles of 3, fixing 2 arrangements each. Rotations by 1, 3 or 5 positions fix none with 3 of each color. So the count is $$\frac{20+2+2}6=\boxed{4}$$.

#### 3. Three colors at a corner {#fc-cube-painting-permutations-s3}

The cube’s faces form 3 opposite pairs. Given red’s face, green avoids its opposite with probability $$\frac45$$; then blue must avoid both opposites, with probability $$\frac24$$:

$$
P=\frac45\cdot\frac12=\boxed{\frac25}.
$$

#### 4. Corners with neighbors differing {#fc-cube-painting-permutations-s4}

The cube’s corners split into two sets of 4 (like a checkerboard), and every edge joins the two sets. Each set must be one color and the sets must differ: $$\boxed{2}$$ colorings.

</div>
</div>


<div class="fc-card" id="deciding-roll-duels" data-title="Deciding Roll Duels" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 27</span><span class="fc-title">Deciding Roll Duels</span></div>
<div class="fc-question" markdown="1">

In each game, some rolls decide the outcome and the rest are rerolled. Answer each of the following:

1. Two fair dice are rolled repeatedly. An even total wins for you, a total of 7 wins for me, and any other odd total is rolled again. What is your probability of winning? (Jane Street)
2. Two fair dice are rolled. A double 6 wins 100; exactly one 6 loses $$x$$; anything else is rolled again until one of these happens. What is the largest $$x$$ that keeps the expected value non-negative? (Citadel)
3. Dave and Buster each roll a fair die. Buster wins on a tie, Dave wins if Buster’s die is higher, and they roll again if Dave’s is higher. What is the probability that Buster wins? (Optiver)
4. A red and a blue fair 10-sided die are rolled repeatedly until they match. Each roll where blue is at least 3 more than red earns 1. What are the expected total earnings? (Optiver)

Assume all rolls are independent.

**Variant (Two Sigma):** Two dice are rolled repeatedly. What is the probability that a sum of 5 appears before a sum of 2?

Difficulty: Medium (part 1 medium, part 2 medium, part 3 medium, part 4 medium, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Count outcomes:** For each game, classify the outcomes of one roll into those that end the game in each way and those that cause a reroll.
2. **Ignore rerolls:** A reroll changes nothing. Given that a roll is decisive, what is the chance of each result?
3. **Expected value:** In part 2, write the expected value using the conditional probabilities and solve for $$x$$.
4. **Earnings before stopping:** In part 4, how many rolls are made on average, and what fraction of them earn? Wald’s identity applies.
5. **Variants:** Only rolls totaling 5 or 2 decide. Count their outcomes.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Even beats 7 | $$\frac34$$ |
| 2. Largest loss $$x$$ | $$10$$ |
| 3. Buster wins | $$\frac27$$ |
| 4. Expected earnings | $$\frac{14}5=2.8$$ |

#### 1. The key idea {#fc-deciding-roll-duels-s1}

When a game repeats independent rounds until a decisive outcome, only the relative frequencies of the decisive outcomes matter:

$$
\boxed{P(\text{outcome }A\mid\text{game ends})=\frac{P(A)}{P(\text{decisive})}}.
$$

#### 2. Even beats 7 {#fc-deciding-roll-duels-s2}

An even total has 18 of 36 outcomes and a 7 has 6:

$$
P(\text{you win})=\frac{18}{18+6}=\boxed{\frac34}.
$$

#### 3. The largest fair loss {#fc-deciding-roll-duels-s3}

A double 6 has 1 outcome and exactly one 6 has 10. Given a decisive roll, you win with probability $$\frac1{11}$$:

$$
\frac{100}{11}-\frac{10x}{11}\ge0\quad\Longleftrightarrow\quad x\le\boxed{10}.
$$

#### 4. Buster’s chances {#fc-deciding-roll-duels-s4}

Ties have 6 outcomes and “Buster higher” has 15; the other 15 are rerolls:

$$
P(\text{Buster wins})=\frac6{6+15}=\boxed{\frac27}.
$$

#### 5. Earnings before the game ends {#fc-deciding-roll-duels-s5}

Blue exceeds red by at least 3 in $$7+6+\cdots+1=28$$ of 100 pairs, and the game ends on the 10 matching pairs. The number of rolls has mean 10, and each roll earns with probability $$\frac{28}{100}$$ (the final matching roll earns nothing automatically). By Wald’s identity,

$$
\mathbb E[\text{earnings}]=10\times\frac{28}{100}=\boxed{\frac{14}5}.
$$

#### 6. Interpret the result {#fc-deciding-roll-duels-s6}

Rerolls make these games longer but never change who is favored. The answers depend only on counting outcomes: 18 against 6, 1 against 10, 6 against 15, and 28 earning outcomes for every 10 ending ones.

#### 7. Variant: sum 5 before sum 2 {#fc-deciding-roll-duels-s7}

A sum of 5 has 4 outcomes and a sum of 2 has 1, so $$P=\frac4{4+1}=\boxed{\frac45}$$.

</div>
</div>


<div class="fc-card" id="dialing-dreams" data-title="Dialing Dreams" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 28</span><span class="fc-title">Dialing Dreams</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. A phone number has 6 digits, and each position can be any digit from 0 to 9 with no restrictions. How many different phone numbers are possible?
2. A safe has a three-digit passcode. The code is not an odd number, does not contain the digit 6, and has at least one repeated digit. How many codes satisfy these conditions?
3. How many integers from 1 to 100000 have digits that add up to 9? Examples are 81, 144 and 13212.

Assume in part 2 that codes run from 000 to 999, so a leading 0 is allowed, and “not odd” means the last digit is even.

**Variant (Five Rings):** How many non-negative integer solutions does $$6\le x_1+x_2+x_3+x_4+x_5\le10$$ have?

Asked at: Citadel, Five Rings.
Difficulty: Medium (part 1 easy, part 2 medium, part 3 medium, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Phone numbers:** Each position is an independent choice. Use the multiplication principle.
2. **Safe code:** Count codes with no 6 and an even last digit, then subtract those whose three digits are all different.
3. **Digit sum:** Pad numbers below 100000 to five digits with leading zeros. Counting digit strings that sum to 9 is a stars and bars problem.
4. **Digit sum:** Does the upper limit of 9 per digit ever bind here? Check 100000 separately.
5. **Variants:** Count solutions with sum exactly $$s$$ by stars and bars, then add for $$s=6$$ to 10, or add a sixth slack variable.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Six-digit phone numbers | $$1000000$$ |
| 2. Safe codes | $$100$$ |
| 3. Digit sum 9, up to 100000 | $$715$$ |

#### 1. Count phone numbers {#fc-dialing-dreams-s1}

Each of the 6 positions has 10 independent choices:

$$
10^6=\boxed{1000000}.
$$

#### 2. Count safe codes without the repeat condition {#fc-dialing-dreams-s2}

Excluding 6 leaves 9 possible digits. The last digit must be even and not 6, so it is 0, 2, 4 or 8, giving 4 choices. The first two digits have 9 choices each:

$$
9\times9\times4=324.
$$

#### 3. Subtract codes with all digits different {#fc-dialing-dreams-s3}

Choose the last digit (4 ways), then the first digit from the 8 remaining allowed digits, then the middle digit from the 7 left:

$$
4\times8\times7=224.
$$

So the codes with at least one repeat number

$$
324-224=\boxed{100}.
$$

If the code could not start with 0, the same method gives 85.

#### 4. Count digit sums with stars and bars {#fc-dialing-dreams-s4}

Write each number from 1 to 99999 as a five-digit string $$d_1d_2d_3d_4d_5$$ with leading zeros. We need non-negative digits with

$$
d_1+d_2+d_3+d_4+d_5=9.
$$

By stars and bars, the number of solutions is

$$
\binom{9+4}4=\binom{13}4=715.
$$

No digit can exceed 9 because the total is 9, so the digit limit never binds. The string 00000 has sum 0, and 100000 has digit sum 1, so neither is counted. The answer is

$$
\boxed{715}.
$$

#### 5. Interpret the result {#fc-dialing-dreams-s5}

All three parts are counting with the multiplication principle. The safe code shows the value of the complement: “at least one repeat” is awkward to count directly but easy as “all minus all-different”. The digit-sum count works because a fixed total turns digits into indistinguishable units shared among positions.

#### 6. Variant: a range of sums {#fc-dialing-dreams-s6}

Exactly $$s$$ has $$\binom{s+4}4$$ solutions, and adding a slack variable shows that a sum of at most $$m$$ has $$\binom{m+5}5$$. So the count is

$$
\binom{15}5-\binom{10}5=3003-252=\boxed{2751}.
$$

</div>
</div>


<div class="fc-card" id="dice-deja-vu-2" data-title="Dice Deja Vu 2" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 29</span><span class="fc-title">Dice Deja Vu 2</span></div>
<div class="fc-question" markdown="1">

You keep rolling a fair 100-sided die. On average, how many rolls does it take until a value appears that has appeared before?

Assume the count includes the repeating roll.

Asked at: Squarepoint Capital.

Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Let $$T$$ be the roll that shows the first repeat. Use $$\mathbb E[T]=\sum_{k\ge0}P(T>k)$$.
2. $$T>k$$ means the first $$k$$ rolls are all different. What is that probability?
3. Add the terms numerically; they shrink quickly after about 20.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Tail probabilities {#fc-dice-deja-vu-2-s1}

The first $$k$$ rolls are all different with probability

$$
P(T>k)=\frac{100\cdot99\cdots(100-k+1)}{100^k}.
$$

#### 2. Sum the tails {#fc-dice-deja-vu-2-s2}

$$
\mathbb E[T]=\sum_{k=0}^{100}\frac{100!}{(100-k)!\,100^k}\approx\boxed{13.2}.
$$

#### 3. Interpret the result {#fc-dice-deja-vu-2-s3}

This is the birthday problem: with only 100 faces, a repeat comes after about 13 rolls, close to $$\sqrt{\frac{\pi\cdot100}2}+\frac23\approx13.2$$. Repeats arrive much sooner than the 100 faces suggest, because each new roll can match any of the earlier ones.

</div>
</div>


<div class="fc-card" id="dice-delight" data-title="Dice Delight" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 30</span><span class="fc-title">Dice Delight</span></div>
<div class="fc-question" markdown="1">

A six-sided die has faces 1 through 6 with probabilities $$\frac16$$, $$\frac15-x$$, $$\frac1{10}+2x$$, $$\frac15-x$$, $$\frac16$$ and $$\frac16$$. Find the value of $$x$$ that maximizes the probability of a total of 7 when the die is rolled twice.

Assume the rolls are independent and all probabilities are non-negative, so $$-\frac1{20}\le x\le\frac15$$.

Asked at: Optiver.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Check that the probabilities add up to 1 for every $$x$$.
2. A total of 7 comes from the pairs $$(1,6)$$, $$(2,5)$$, $$(3,4)$$ and their reverses. Write $$P(7)$$ in terms of $$x$$.
3. $$P(7)$$ is a quadratic in $$x$$. Find its vertex and check that it lies in the allowed range.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

Write $$p_1,\ldots,p_6$$ for the face probabilities.

#### 1. Check the probabilities {#fc-dice-delight-s1}

$$
\frac16+\left(\frac15-x\right)+\left(\frac1{10}+2x\right)+\left(\frac15-x\right)+\frac16+\frac16=\frac12+\frac12=1.
$$

#### 2. Write the probability of a 7 {#fc-dice-delight-s2}

$$
P(7)=2\left(p_1p_6+p_2p_5+p_3p_4\right)=2\left[\frac1{36}+\frac16\left(\frac15-x\right)+\left(\frac1{10}+2x\right)\left(\frac15-x\right)\right].
$$

#### 3. Differentiate {#fc-dice-delight-s3}

$$
\frac{d}{dx}P(7)=2\left[-\frac16+2\left(\frac15-x\right)-\left(\frac1{10}+2x\right)\right]=2\left[\frac2{15}-4x\right].
$$

The second derivative is $$-8<0$$, so the quadratic has a maximum where the derivative is zero:

$$
x=\boxed{\frac1{30}}.
$$

This lies inside $$\left[-\frac1{20},\frac15\right]$$.

#### 4. Compute the maximum {#fc-dice-delight-s4}

At $$x=\frac1{30}$$ the faces have probabilities $$\frac16,\frac16,\frac16,\frac16,\frac16,\frac16$$, a fair die, and

$$
P(7)=\frac16\approx16.67\%,
$$

compared with $$\frac{73}{450}\approx16.22\%$$ at $$x=0$$.

#### 5. Interpret the result {#fc-dice-delight-s5}

The optimum makes the die fair. For a total of 7, each pair $$(k,7-k)$$ contributes $$p_kp_{7-k}$$, and with faces 2, 3 and 4 tied together by $$x$$, the products are balanced best when the probabilities are equal.

</div>
</div>


<div class="fc-card" id="dice-dilemma" data-title="Dice Dilemma" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 31</span><span class="fc-title">Dice Dilemma</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. You roll a fair six-sided die repeatedly until a 5 or a 6 appears, which ends the game. If the final roll is a 5, you are paid the sum of all earlier rolls, which can only be 1, 2, 3 or 4. If the final roll is a 6, you are paid nothing. What is the expected payout?
2. You roll a fair six-sided die. If it shows 3 or more, you eat that many Brussels sprouts and the game ends. Otherwise, you eat that many sprouts and roll again, until the game ends. On average, how many sprouts do you eat?

Assume all rolls are independent.

**Variant (Akuna Capital):** A die has faces 1, 2, 3, 1, 2, 3. You collect the value of every roll, and stop as soon as two consecutive rolls show the same value. What is the expected total collected?

**Variant (DRW, Hudson River Trading):** You roll a die, then keep rolling until you get a value different from the first roll. You are paid the total of all rolls. What is the fair value?

**Variant (DRW):** You roll a die; on 1, 2 or 3 the game ends and you are paid your total including that roll; on 4, 5 or 6 the value is added and you roll again. What is the expected payout?

**Variant (Two Sigma):** On 1, 2 or 3 you gain 1 and roll again; on 4 or 5 you keep your earnings and stop; on 6 you lose everything and stop. What is the most you should pay to play?

Asked at: Citadel, Akuna Capital, DRW, Hudson River Trading, Two Sigma.
Difficulty: Medium (part 1 medium, part 2 medium, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Payout game:** Let $$N$$ be the number of rolls showing 1 to 4 before the game ends. What is its distribution and mean?
2. **Payout game:** Given that the game has ended, is the final roll being a 5 independent of the earlier rolls? Use this to split the expectation.
3. **Sprouts:** Let $$S$$ be the total eaten. Condition on the first roll to write an equation for $$\mathbb E[S]$$.
4. **Sprouts:** Alternatively, find the expected number of rolls and use Wald’s identity. Why does Wald’s identity fit part 2 but not part 1 directly?
5. **Variants:** Count rolls with a geometric distribution and use Wald’s identity when every roll counts; when only some outcomes keep the money, use independence of the ending roll, as in part 1.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Expected payout | $$\frac52=2.5$$ |
| 2. Expected sprouts | $$\frac{21}4=5.25$$ |

#### 1. Describe the earlier rolls {#fc-dice-dilemma-s1}

Each roll is 1 to 4 with probability $$\frac23$$ and ends the game with probability $$\frac13$$. So the number $$N$$ of earlier rolls satisfies $$P(N=n)=\left(\frac23\right)^n\frac13$$, with mean

$$
\mathbb E[N]=\frac{2/3}{1/3}=2.
$$

Each earlier roll is uniform on $$\{1,2,3,4\}$$ with mean 2.5, so the earlier rolls sum to $$2\times2.5=5$$ on average.

#### 2. Use independence of the final roll {#fc-dice-dilemma-s2}

The final roll is a 5 or a 6, each with probability $$\frac12$$, independently of how many rolls came before and what they were. So

$$
\mathbb E[\text{payout}]=P(\text{final roll is }5)\times\mathbb E[\text{sum of earlier rolls}]=\frac12\times5=\boxed{\frac52}.
$$

#### 3. Check part 1 by first-step analysis {#fc-dice-dilemma-s3}

Let $$V$$ be the expected payout. On the first roll, with probability $$\frac23$$ you roll 1 to 4: that roll is paid only if the game later ends with a 5, worth $$2.5\times\frac12$$ on average, and the rest of the game is worth $$V$$ again. Otherwise the game ends with nothing from this roll:

$$
V=\frac23\left(\frac{2.5}2+V\right)\quad\Longrightarrow\quad\frac13V=\frac56\quad\Longrightarrow\quad V=\frac52.
$$

#### 4. Solve part 2 by first-step analysis {#fc-dice-dilemma-s4}

Every roll is eaten, including the one that ends the game. Let $$S$$ be the total. The first roll averages 3.5, and with probability $$\frac13$$ (a roll of 1 or 2) the game restarts:

$$
\mathbb E[S]=3.5+\frac13\mathbb E[S]\quad\Longrightarrow\quad\mathbb E[S]=\boxed{\frac{21}4=5.25}.
$$

#### 5. Check part 2 with Wald’s identity {#fc-dice-dilemma-s5}

The number of rolls $$T$$ is geometric with success probability $$\frac23$$, so $$\mathbb E[T]=\frac32$$. Wald’s identity gives $$\mathbb E[S]=\mathbb E[T]\times3.5=5.25$$. It applies here because **every** roll counts toward $$S$$. In part 1, only the earlier rolls count, and only when the game ends with a 5, so the independence argument of Step 2 is needed instead.

#### 6. Variants: four more roll-until games {#fc-dice-dilemma-s6}

- **Faces 1, 2, 3, 1, 2, 3.** After the first roll, each roll repeats the previous value with probability $$\frac13$$, so there are $$1+3=4$$ rolls on average. Every roll counts and averages 2, so by Wald’s identity the total averages $$4\times2=\boxed{8}$$.
- **Until a different value.** Given a first roll $$a$$, the number of repeats of $$a$$ averages $$\frac15$$, and the final roll averages $$\frac{21-a}5$$. So $$\mathbb E=\mathbb E\left[a+\frac a5+\frac{21-a}5\right]=3.5+4.2=\boxed{7.7}$$.
- **Stop on 1 to 3.** Every roll counts, and each roll ends the game with probability $$\frac12$$: $$\mathbb E=\frac{3.5}{1/2}=\boxed{7}$$, as in part 2.
- **Gain 1 on 1 to 3.** The number of gains is geometric with mean 1, and independently the game ends with a keep (4 or 5) with probability $$\frac23$$: the game is worth $$\boxed{\frac23}$$.

</div>
</div>


<div class="fc-card" id="dice-dilemma-delight" data-title="Dice Dilemma Delight" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 32</span><span class="fc-title">Dice Dilemma Delight</span></div>
<div class="fc-question" markdown="1">

You can choose between two games, each costing 4 to enter. In the first, you roll one fair six-sided die and are paid its value. In the second, you roll 100 fair six-sided dice and are paid the average of their values. Which choice is preferable?

Assume all dice are independent. Compare the games by their expected net payoff first, then by how the payoffs are spread out.

Asked at: Citadel.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Compute the expected payout of each game. Does averaging change the expectation?
2. Subtract the entry fee. Is either game worth playing on average?
3. The games differ in spread. What is the standard deviation of the average of 100 dice compared with one die?
4. In each game, what is the probability of at least breaking even?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Compare the expected payouts {#fc-dice-dilemma-delight-s1}

One die pays 3.5 on average. The average of 100 dice also has expectation 3.5, because averaging does not change the mean:

$$
\mathbb E[\text{single}]=\mathbb E[\text{average}]=3.5.
$$

#### 2. Subtract the entry fee {#fc-dice-dilemma-delight-s2}

Both games have the same expected net payoff:

$$
3.5-4=-0.5.
$$

A risk-neutral player is indifferent, and neither game is worth playing for profit on average.

#### 3. Compare the spreads {#fc-dice-dilemma-delight-s3}

One die has variance $$\frac{35}{12}$$, so its standard deviation is about 1.71. The average of 100 independent dice has variance $$\frac{35}{12}\div100$$, so its standard deviation is about 0.171, ten times smaller.

#### 4. Compare the chances of not losing {#fc-dice-dilemma-delight-s4}

- **One die:** you break even or profit with a 4, 5 or 6, probability $$\frac12$$, and strictly profit with a 5 or 6, probability $$\frac13$$.
- **Average of 100 dice:** the average reaches 4 with probability about 0.18%, computed exactly by convolving the 100 dice.

#### 5. State the answer {#fc-dice-dilemma-delight-s5}

$$
\boxed{\text{equal expected value }(-0.5)\text{; the single die is preferable if you want a real chance of profit}}
$$

The average of 100 dice almost guarantees a loss of about 0.5. The single die has the same expected loss but gives a one-in-three chance of a profit. A risk-averse player who must play would choose the average for its predictability.

#### 6. Interpret the result {#fc-dice-dilemma-delight-s6}

Averaging removes risk without changing the mean. When the expected value is negative, removing risk also removes almost all chance of winning. This is why a gambler facing an unfavorable game should prefer high variance.

</div>
</div>


<div class="fc-card" id="dice-ladder-expectation" data-title="Dice Ladder Expectation" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 33</span><span class="fc-title">Dice Ladder Expectation</span></div>
<div class="fc-question" markdown="1">

Ab rolls a fair six-sided die and gets $$k$$. He then rolls a fair die with $$6+k$$ sides, numbered $$1,2,\ldots,6+k$$. What is the expected value of his second roll?

Assume both dice are fair.

**Variant (Hudson River Trading):** You roll a die, remove the face you rolled, and roll again until one of the other five values appears. What is the expected total of the two counted rolls?

**Variant (Five Rings):** You roll a die, and roll a second die only if the first shows 4 or less. What is the expected total of the dice rolled?

**Variant (Two Sigma):** Francisco rolls a die, then keeps rolling until he gets a value at least as large as the first. Let $$N$$ be the number of additional rolls. Find $$\mathbb E N$$.

**Variant (Two Sigma):** Roll one die and let $$N$$ be its value. Roll $$N$$ dice and let $$M$$ be their total. Roll $$M$$ dice and let $$S$$ be their total. Find $$\mathbb E S$$.

Asked at: Citadel, Hudson River Trading, Five Rings, Two Sigma.
Difficulty: Medium (main question easy, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. If the first roll is $$k$$, what is the expected value of a fair die with $$6+k$$ sides?
2. Use the law of total expectation: average the conditional expectation over the first roll.
3. The conditional expectation is linear in $$k$$, so you only need $$\mathbb E[k]$$.
4. **Variants:** Condition on the first roll and use the law of total expectation. For a total of a random number of dice, multiply the expected number of dice by 3.5.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Find the conditional expectation {#fc-dice-ladder-expectation-s1}

A fair die numbered 1 to $$m$$ has mean $$\frac{m+1}2$$. With $$m=6+k$$,

$$
\mathbb E[\text{second roll}\mid k]=\frac{7+k}2.
$$

#### 2. Reminder: the law of total expectation {#fc-dice-ladder-expectation-s2}

$$
\boxed{\mathbb E[Y]=\mathbb E\bigl[\mathbb E[Y\mid K]\bigr]}.
$$

The overall average is the average of the conditional averages.

#### 3. Calculate the answer {#fc-dice-ladder-expectation-s3}

Since the conditional expectation is linear in $$k$$ and $$\mathbb E[k]=3.5$$,

$$
\mathbb E[\text{second roll}]=\frac{7+3.5}2=\boxed{\frac{21}4=5.25}.
$$

#### 4. Interpret the result {#fc-dice-ladder-expectation-s4}

The second die has on average $$6+3.5=9.5$$ sides, and its mean is the mean of a die with that many sides, $$\frac{9.5+1}2$$. Averaging over the first roll only needs its mean here because the conditional expectation is linear in $$k$$.

#### 5. Variants: conditioning on the first roll {#fc-dice-ladder-expectation-s5}

- **Removed face.** Given a first roll $$a$$, the second is uniform on the other five faces, with mean $$\frac{21-a}5$$. Averaging, $$3.5+\frac{21-3.5}5=\boxed{7}$$.
- **Second die on 4 or less.** $$3.5+\frac46\times3.5=\boxed{\frac{35}6}\approx5.83$$.
- **Until at least the first.** Given a first roll $$a$$, each roll succeeds with probability $$\frac{7-a}6$$, so $$\mathbb E[N\mid a]=\frac6{7-a}$$, and $$\mathbb E N=\frac16\sum_{a=1}^6\frac6{7-a}=H_6=\boxed{\frac{49}{20}}=2.45$$.
- **Three stages.** $$\mathbb E[M\mid N]=3.5N$$ and $$\mathbb E[S\mid M]=3.5M$$, so $$\mathbb E S=3.5^3=\boxed{42.875}$$.

</div>
</div>


<div class="fc-card" id="dice-mystery-solver" data-title="Dice Mystery Solver" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 34</span><span class="fc-title">Dice Mystery Solver</span></div>
<div class="fc-question" markdown="1">

You have a standard six-sided die and a second six-sided die whose faces are unreadable; its numbers need not be 1 to 6. Rolling both, every total from 1 to 12 is equally likely. What is the sum of the numbers on the unreadable die?

Assume each face of each die is equally likely.

Asked at: Two Sigma.

Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Each total from 1 to 12 must have probability $$\frac1{12}$$. How does the standard die split the totals into blocks?
2. Which values must the second die take so that the totals 1 to 6 and 7 to 12 are each covered once?
3. How many faces must show each value?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Find the needed values {#fc-dice-mystery-solver-s1}

The standard die gives each of 1 to 6 with probability $$\frac16$$. Adding 0 gives totals 1 to 6, and adding 6 gives totals 7 to 12. If the second die shows 0 or 6, each with probability $$\frac12$$, every total from 1 to 12 has probability $$\frac16\cdot\frac12=\frac1{12}$$.

#### 2. Why this is forced {#fc-dice-mystery-solver-s2}

The smallest total, 1, needs the second die to show 0; the totals then cover a block of 6 consecutive values for each value of the second die, and to reach exactly 1 to 12 without overlap the other value must be 6, with both equally likely.

#### 3. State the answer {#fc-dice-mystery-solver-s3}

Three faces show 0 and three show 6:

$$
0+0+0+6+6+6=\boxed{18}.
$$

</div>
</div>


<div class="fc-card" id="dice-option-puzzle" data-title="Dice Option Puzzle" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 35</span><span class="fc-title">Dice Option Puzzle</span></div>
<div class="fc-question" markdown="1">

The underlying is the product $$P$$ of two fair six-sided dice. Answer each of the following:

1. What is the fair value of a put option with strike 4?
2. You make a market 2 units wide around the fair value of the call option with strike 19. What is the sum of your bid and ask? (For example, a market of 5 @ 7 gives 12.)
3. A fair 12-sided die shows the numbers 1 through 12. What is the fair value of a call option with strike 12 on the number rolled?

Assume a call with strike $$K$$ pays $$\max(P-K,0)$$, a put pays $$\max(K-P,0)$$, and fair value means expected payoff. In part 3 the source lists the faces as “1, 3, …, 12”, read here as 1 through 12.

**Variant (SIG, Old Mission):** An oil company’s shares will be worth 100 if a well succeeds (probability 30%) and 20 if it fails. You hold an option to buy the shares for 50 tomorrow, after the result is known. What is the option worth?

Asked at: Optiver, SIG, Old Mission, Transmarket Group.
Difficulty: Medium (part 1 easy, part 2 medium, part 3 easy, SIG variant easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Put:** The put pays only when the product is below 4. List those outcomes and their payoffs.
2. **Call:** The call pays only when the product is above 19. List the products 20, 24, 25, 30 and 36 with their counts.
3. **Market:** A market of width 2 centered on fair value $$V$$ is $$(V-1)$$ @ $$(V+1)$$. What is the sum?
4. **12-sided die:** Can the payoff ever be positive?
5. **Variant:** The option is a call with strike 50. In which outcome would you exercise it?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Put, strike 4 | $$\frac14=0.25$$ |
| 2. Bid + ask for the 19 call | $$\frac{19}6\approx3.17$$ |
| 3. 12-sided die, call strike 12 | $$0$$ |

#### 1. Value the put {#fc-dice-option-puzzle-s1}

The product is below 4 only for:

| Product | Outcomes | Payoff each | Total |
|---:|---:|---:|---:|
| 1 | 1 | 3 | 3 |
| 2 | 2 | 2 | 4 |
| 3 | 2 | 1 | 2 |

$$
\text{Put}(4)=\frac{9}{36}=\boxed{\frac14}.
$$

#### 2. Value the 19 call {#fc-dice-option-puzzle-s2}

| Product | Outcomes | Payoff each | Total |
|---:|---:|---:|---:|
| 20 | 2 | 1 | 2 |
| 24 | 2 | 5 | 10 |
| 25 | 1 | 6 | 6 |
| 30 | 2 | 11 | 22 |
| 36 | 1 | 17 | 17 |

$$
\text{Call}(19)=\frac{57}{36}=\frac{19}{12}\approx1.58.
$$

#### 3. Make the market {#fc-dice-option-puzzle-s3}

A 2-unit-wide market centered on $$\frac{19}{12}$$ is about $$0.58$$ @ $$2.58$$. The sum of bid and ask is twice the fair value:

$$
2\times\frac{19}{12}=\boxed{\frac{19}6\approx3.17}.
$$

#### 4. Value the 12-sided call {#fc-dice-option-puzzle-s4}

The die never exceeds 12, so a call with strike 12 never pays:

$$
\text{Call}(12)=\boxed{0}.
$$

If the option were a put instead, it would be worth $$12-6.5=5.5$$.

#### 5. Interpret the result {#fc-dice-option-puzzle-s5}

Option values on a discrete underlying are just expected payoffs over the outcomes in the money. Deep out-of-the-money options, such as the 4 put and the 19 call on a product averaging 12.25, are cheap because only a few outcomes pay.

#### 6. Variant: a call on an oil well {#fc-dice-option-puzzle-s6}

You exercise only if the well succeeds, gaining $$100-50$$:

$$
\text{Call}(50)=0.3\times50+0.7\times0=\boxed{15},
$$

ignoring interest.

</div>
</div>


<div class="fc-card" id="dice-range-quest" data-title="Dice Range Quest" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 36</span><span class="fc-title">Dice Range Quest</span></div>
<div class="fc-question" markdown="1">

You roll three fair six-sided dice. Answer each of the following:

1. What is the probability that the difference between the highest and lowest numbers is exactly 4?
2. What is the expected value of the smallest of the three numbers?
3. What is the probability that the largest number is exactly 4?

Assume the dice are independent.

**Variant (SIG):** Three fair dice are rolled. What is the expected value of the median?

**Variant (DRW):** Two fair dice are rolled. What is the expected value of the larger number?

**Variant (Squarepoint Capital):** Two fair dice are rolled. What is the probability that the larger number is 4?

**Variant (IMC):** Three numbers are drawn independently and uniformly from $$(0,1)$$. What is the probability that their median is below $$\frac23$$?

Asked at: Citadel, SIG, DRW, Squarepoint Capital, IMC.
Difficulty: Medium (part 1 medium, part 2 medium, part 3 easy, SIG variant medium, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Largest value:** $$P(\max\le k)$$ is easy: every die must be at most $$k$$. Turn this into $$P(\max=k)$$ by subtraction.
2. **Smallest value:** For a variable taking values 1 to 6, use the tail-sum formula $$\mathbb E[M]=\sum_{k=1}^6P(M\ge k)$$. When is the minimum at least $$k$$?
3. **Range of 4:** The pair (lowest, highest) must be $$(1,5)$$ or $$(2,6)$$. For each pair, count outcomes with all dice between them and both endpoints used, by inclusion-exclusion.
4. **Variant:** Replace every die value $$x$$ by $$7-x$$. What happens to the median?
5. **Variants:** Use $$P(\max\le k)=\left(\frac k6\right)^2$$. For the median of three uniforms, count how many of the three fall below $$\frac23$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Range exactly 4 | $$\frac29\approx22.22\%$$ |
| 2. Expected minimum | $$\frac{49}{24}\approx2.04$$ |
| 3. Maximum exactly 4 | $$\frac{37}{216}\approx17.13\%$$ |

There are $$6^3=216$$ equally likely ordered outcomes.

#### 1. Find the distribution of the maximum {#fc-dice-range-quest-s1}

All three dice are at most $$k$$ with probability $$\left(\frac k6\right)^3$$. The maximum equals $$k$$ when all are at most $$k$$ but not all at most $$k-1$$:

$$
P(\max=4)=\frac{4^3-3^3}{216}=\frac{64-27}{216}=\boxed{\frac{37}{216}\approx17.13\%}.
$$

#### 2. Find the expected minimum {#fc-dice-range-quest-s2}

The minimum is at least $$k$$ when every die shows at least $$k$$, which has probability $$\left(\frac{7-k}6\right)^3$$. By the tail-sum formula,

$$
\mathbb E[\min]=\sum_{k=1}^6\left(\frac{7-k}6\right)^3=\frac{216+125+64+27+8+1}{216}=\frac{441}{216}=\boxed{\frac{49}{24}\approx2.04}.
$$

#### 3. Count outcomes with range exactly 4 {#fc-dice-range-quest-s3}

The lowest and highest values must be $$(a,a+4)$$ with $$a=1$$ or $$a=2$$. For a fixed $$a$$, count outcomes where all dice lie in $$[a,a+4]$$ (5 values), subtract those that never show $$a$$ or never show $$a+4$$, and add back those that show neither:

$$
5^3-2\times4^3+3^3=125-128+27=24.
$$

#### 4. Calculate part 1 {#fc-dice-range-quest-s4}

Both choices of $$a$$ give 24 outcomes:

$$
P(\text{range}=4)=\frac{48}{216}=\boxed{\frac29\approx22.22\%}.
$$

#### 5. Interpret the result {#fc-dice-range-quest-s5}

All three parts use the same move: events about the maximum or minimum are easiest through “all dice at most $$k$$” or “all dice at least $$k$$”, which multiply across independent dice. The expected minimum, about 2.04, is well below the single-die mean of 3.5, as the smallest of three values should be.

#### 6. Variant: the median of three dice {#fc-dice-range-quest-s6}

Replacing each value $$x$$ by $$7-x$$ gives another equally likely outcome and turns the median $$M$$ into $$7-M$$. So $$M$$ and $$7-M$$ have the same distribution, and

$$
\mathbb E[M]=\boxed{3.5}.
$$

Unlike the minimum, the median is pulled neither up nor down.

#### 7. Variants: more order statistics {#fc-dice-range-quest-s7}

**Expected maximum of two dice.** $$\sum_{k=1}^6P(\max\ge k)=\sum_k\left[1-\left(\frac{k-1}6\right)^2\right]=\boxed{\frac{161}{36}}\approx4.47$$.

**Maximum equal to 4.** $$\frac{4^2-3^2}{36}=\boxed{\frac7{36}}$$.

**Median below $$\frac23$$.** At least two of the three numbers must be below $$\frac23$$:

$$
3\left(\frac23\right)^2\frac13+\left(\frac23\right)^3=\frac{12}{27}+\frac8{27}=\boxed{\frac{20}{27}}.
$$

</div>
</div>


<div class="fc-card" id="dice-triad-triumph" data-title="Dice Triad Triumph" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 37</span><span class="fc-title">Dice Triad Triumph</span></div>
<div class="fc-question" markdown="1">

You roll 5 fair six-sided dice and add the highest 3 results. What is the probability that this total equals 18?

Assume the dice are independent.

Asked at: Jane Street, Two Sigma.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. What is the largest possible value of a single die? What must the three highest dice be for their sum to reach 18?
2. Restate the event in terms of how many of the 5 dice show a 6.
3. Count outcomes with exactly 3, exactly 4, and exactly 5 sixes using combinations, then add them.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Restate the event {#fc-dice-triad-triumph-s1}

Each die shows at most 6, so the three highest dice sum to at most $$3\times6=18$$. The sum equals 18 exactly when all three of the highest dice are 6, which means

$$
\text{at least 3 of the 5 dice show a 6}.
$$

#### 2. Count the outcomes {#fc-dice-triad-triumph-s2}

There are $$6^5=7776$$ equally likely outcomes. To get exactly $$k$$ sixes, choose which $$k$$ dice show 6, and give each of the other $$5-k$$ dice one of the 5 other values:

| Sixes | Count |
|---:|---:|
| 3 | $$\binom53\times5^2=250$$ |
| 4 | $$\binom54\times5=25$$ |
| 5 | $$\binom55=1$$ |
| Total | 276 |

#### 3. Calculate the probability {#fc-dice-triad-triumph-s3}

$$
P(\text{top three sum to }18)=\frac{276}{7776}=\boxed{\frac{23}{648}\approx3.55\%}.
$$

Equivalently, the number of sixes is binomial with $$n=5$$ and $$p=\frac16$$:

$$
\sum_{k=3}^5\binom5k\left(\frac16\right)^k\left(\frac56\right)^{5-k}=\frac{23}{648}.
$$

#### 4. Interpret the result {#fc-dice-triad-triumph-s4}

Rolling extra dice helps: with only 3 dice, the probability of 18 is $$\frac1{216}\approx0.46\%$$. Two extra dice give more chances to collect three sixes and raise the probability by a factor of almost 8.

</div>
</div>


<div class="fc-card" id="dicey-multiples" data-title="Dicey Multiples" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 38</span><span class="fc-title">Dicey Multiples</span></div>
<div class="fc-question" markdown="1">

Two fair six-sided dice are rolled. What is the probability that the product of the two numbers is a multiple of 6?

Assume the dice are independent, so all 36 ordered outcomes are equally likely.

**Variant (SIG):** Two fair dice are rolled. What is the probability that their sum is divisible by 6?

**Variant (Two Sigma):** 100 fair 100-sided dice are rolled. What is the probability that their total is divisible by 100?

**Variant (Two Sigma):** 9 fair dice are rolled. What is the probability that the product is a multiple of 4?

**Variant (Five Rings):** Two fair dice are rolled. What is the probability that their sum is at least their product?

Asked at: Optiver, SIG, Two Sigma, Five Rings.
Difficulty: Medium (main question easy, SIG variant easy, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. A number is a multiple of 6 exactly when it has a factor 2 and a factor 3.
2. Count the outcomes whose product has no factor 2, and those with no factor 3.
3. Use inclusion-exclusion to count the outcomes missing at least one of the factors.
4. **Variant:** Which sums from 2 to 12 are multiples of 6, and how many outcomes give each?
5. **Variants:** For divisibility of a sum, fix all dice but one. For a product to miss a factor 4, either every die is odd or exactly one die contributes a single factor 2.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Count products without a factor 2 {#fc-dicey-multiples-s1}

The product is odd exactly when both dice are odd: $$3\times3=9$$ outcomes.

#### 2. Count products without a factor 3 {#fc-dicey-multiples-s2}

Neither die may be 3 or 6, so both come from $$\{1,2,4,5\}$$: $$4\times4=16$$ outcomes.

#### 3. Count products without either factor {#fc-dicey-multiples-s3}

Both dice from $$\{1,5\}$$: $$2\times2=4$$ outcomes.

#### 4. Apply inclusion-exclusion {#fc-dicey-multiples-s4}

The outcomes missing a factor 2 or a factor 3 number $$9+16-4=21$$. So the multiples of 6 number $$36-21=15$$:

$$
P(\text{multiple of }6)=\frac{15}{36}=\boxed{\frac5{12}\approx41.67\%}.
$$

#### 5. Interpret the result {#fc-dicey-multiples-s5}

The answer also equals $$P(\text{factor }2)\times P(\text{factor }3)=\frac34\times\frac59=\frac5{12}$$. This is not a coincidence: for a fair die, a face’s remainder mod 2 and its remainder mod 3 are independent, since the six faces 1 to 6 cover every combination of the two remainders exactly once. So “the product is even” and “the product is a multiple of 3” are independent events.

#### 6. Variant: a sum divisible by 6 {#fc-dicey-multiples-s6}

The sum is 6 in 5 outcomes and 12 in 1 outcome:

$$
P=\frac{6}{36}=\boxed{\frac16}.
$$

Equivalently, whatever the first die shows, exactly one value of the second die makes the sum a multiple of 6.

#### 7. Variants: more two-dice and many-dice counts {#fc-dicey-multiples-s7}

**Sum divisible by 100.** Whatever the other 99 dice show, exactly one value of the last die makes the total a multiple of 100: $$\boxed{\frac1{100}}$$.

**Product a multiple of 4.** The product misses a factor 4 when all 9 dice are odd, probability $$\left(\frac12\right)^9$$, or when exactly one die is 2 or 6 and the rest are odd, probability $$9\cdot\frac13\cdot\left(\frac12\right)^8$$. So

$$
P=1-\frac1{512}-\frac{9}{768}=\boxed{\frac{505}{512}}.
$$

**Sum at least product.** $$a+b\ge ab$$ exactly when $$(a-1)(b-1)\le1$$: whenever a die shows 1 (11 outcomes), or $$(2,2)$$. That is 12 outcomes: $$\boxed{\frac13}$$.

</div>
</div>


<div class="fc-card" id="digit-dawn-probability" data-title="Digit Dawn Probability" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 39</span><span class="fc-title">Digit Dawn Probability</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. Among the powers $$2^n$$, what fraction have leading digit 1? (Akuna Capital)
2. How many digits does $$99^{99}$$ have? (Five Rings, Worldquant)

Assume in part 1 that “probability” means the long-run fraction of $$n=1,2,3,\ldots$$

Difficulty: Medium (part 1 medium, part 2 easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Number of digits:** A positive integer $$x$$ has $$\lfloor\log_{10}x\rfloor+1$$ digits. Compute $$99\log_{10}99$$.
2. **Leading digit:** $$2^n$$ starts with 1 exactly when the fractional part of $$n\log_{10}2$$ lies in $$[0,\log_{10}2)$$.
3. **Equidistribution:** Since $$\log_{10}2$$ is irrational, the fractional parts of $$n\log_{10}2$$ spread evenly over $$[0,1)$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Leading digit 1 | $$\log_{10}2\approx30.1\%$$ |
| 2. Digits of $$99^{99}$$ | $$198$$ |

#### 1. Logarithms count digits {#fc-digit-dawn-probability-s1}

$$x$$ has $$\lfloor\log_{10}x\rfloor+1$$ digits, and its leading digit is determined by the fractional part of $$\log_{10}x$$: the leading digit is 1 exactly when that fractional part is below $$\log_{10}2$$.

#### 2. Digits of 99 to the 99 {#fc-digit-dawn-probability-s2}

$$\log_{10}99=2+\log_{10}0.99\approx2-0.00436=1.99564$$, so $$99\log_{10}99\approx197.57$$ and $$99^{99}$$ has $$\boxed{198}$$ digits.

#### 3. Leading digit of powers of 2 {#fc-digit-dawn-probability-s3}

$$\log_{10}2^n=n\log_{10}2$$. Because $$\log_{10}2$$ is irrational, the fractional parts of $$n\log_{10}2$$ are equidistributed in $$[0,1)$$, so the fraction of $$n$$ with leading digit 1 is

$$
\boxed{\log_{10}2\approx0.301}.
$$

#### 4. Interpret the result {#fc-digit-dawn-probability-s4}

This is Benford’s law: in many growing quantities, the leading digit $$d$$ appears with frequency $$\log_{10}\left(1+\frac1d\right)$$, so 1 leads about 30% of the time and 9 only about 5%.

</div>
</div>


<div class="fc-card" id="double-five-quest" data-title="Double Five Quest" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 40</span><span class="fc-title">Double Five Quest</span></div>
<div class="fc-question" markdown="1">

Jenny rolls a fair six-sided die repeatedly. She stops as soon as she has rolled two 5s (not necessarily in a row) or has rolled both a 4 and a 6. What is the probability that she stops because of the two 5s?

Assume rolls are independent.

Asked at: SIG.

Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Rolls of 1, 2 and 3 never matter, and neither does a repeated 4 or 6. Which rolls change the situation?
2. Describe the state by the number of 5s so far and how many of 4 and 6 have appeared.
3. In each state, the rolls that change it are equally likely. Work backward from the states closest to the end.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

Let $$P(f,s)$$ be the probability of finishing with two 5s, given $$f$$ fives so far and $$s$$ of the two faces 4 and 6 already seen.

#### 1. Identify the rolls that matter {#fc-double-five-quest-s1}

In each state, only a 5 or a not-yet-seen 4 or 6 changes anything. These faces are equally likely, so we can ignore every other roll.

#### 2. Solve the states with one five {#fc-double-five-quest-s2}

$$
P(1,1)=\frac12,\qquad P(1,0)=\frac13\cdot1+\frac23P(1,1)=\frac23.
$$

With one five and one of 4 or 6 seen, the race is a 5 against the missing face. With none seen, a 5 wins at once, and either of the two other faces leads to $$P(1,1)$$.

#### 3. Solve the states with no fives {#fc-double-five-quest-s3}

$$
P(0,1)=\frac12P(1,1)+\frac12\cdot0=\frac14,\qquad P(0,0)=\frac13P(1,0)+\frac23P(0,1)=\frac29+\frac16=\boxed{\frac7{18}}.
$$

A simulation with 300,000 games gives about 0.389.

#### 4. Interpret the result {#fc-double-five-quest-s4}

Each stopping rule needs two relevant rolls, yet two 5s lose more often than not, at about 39%. The 4-and-6 target can be hit by two different faces at first, so it gets a head start that the repeated 5 does not have.

</div>
</div>


<div class="fc-card" id="double-trouble-dice" data-title="Double Trouble Dice" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 41</span><span class="fc-title">Double Trouble Dice</span></div>
<div class="fc-question" markdown="1">

You roll a fair six-sided die. You may keep the roll and win its value in dollars, or roll again. If you roll again and the two rolls total at least 7, you lose an amount equal to your first roll; if the total is less than 7, you win the total of both rolls. Under the best strategy, what is the expected payout?

Assume rolls are independent and the decision is made after seeing the first roll.

**Variant (Two Sigma):** Same game, but if you roll again and the total is less than 7, you earn only the **second** roll (if the total is 7 or more you still pay your first roll). What is the expected value under optimal play?

Asked at: Optiver, Two Sigma.
Difficulty: Medium (main question medium, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. For a first roll $$x$$, which second rolls keep the total below 7?
2. Write the expected payout of rolling again given $$x$$, counting the winning totals and the losses.
3. Compare with keeping $$x$$ for each $$x$$, then average the better choice over the six first rolls.
4. **Variants:** Recompute the value of rolling again for each first roll when only the second roll is paid.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Value of rolling again {#fc-double-trouble-dice-s1}

Given a first roll $$x$$, a second roll $$y\le6-x$$ pays $$x+y$$, and $$y\ge7-x$$ costs $$x$$. There are $$x$$ losing values of $$y$$, so

$$
R(x)=\frac16\left[\sum_{y=1}^{6-x}(x+y)-x\cdot x\right].
$$

#### 2. Compare with keeping {#fc-double-trouble-dice-s2}

| $$x$$ | Keep | Roll again $$R(x)$$ | Best |
|---:|---:|---:|---|
| 1 | 1 | $$\frac{20-1}6=\frac{19}6\approx3.17$$ | roll |
| 2 | 2 | $$\frac{18-4}6=\frac73\approx2.33$$ | roll |
| 3 | 3 | $$\frac{15-9}6=1$$ | keep |
| 4 | 4 | $$\frac{11-16}6<0$$ | keep |
| 5 | 5 | $$\frac{6-25}6<0$$ | keep |
| 6 | 6 | $$-6$$ | keep |

#### 3. Calculate the expected payout {#fc-double-trouble-dice-s3}

$$
\mathbb E=\frac16\left(\frac{19}6+\frac73+3+4+5+6\right)=\frac16\times\frac{141}6=\boxed{\frac{47}{12}\approx3.92}.
$$

#### 4. Interpret the result {#fc-double-trouble-dice-s4}

Rolling again is only worth it on a 1 or 2. A higher first roll both raises what you would give up and makes busting more likely, because more second rolls push the total to 7 or above. The option adds about 0.42 to the plain value of 3.5.

#### 5. Variant: paid only the second roll {#fc-double-trouble-dice-s5}

Rolling again after $$x$$ is worth $$\frac16\left[\sum_{y=1}^{6-x}y-x\cdot x\right]$$: $$\frac73$$ for $$x=1$$, $$1$$ for $$x=2$$, and negative for $$x\ge3$$. So roll again only on a 1:

$$
\mathbb E=\frac16\left(\frac73+2+3+4+5+6\right)=\boxed{\frac{67}{18}}\approx3.72.
$$

</div>
</div>


<div class="fc-card" id="dual-positivity-quandary" data-title="Dual Positivity Quandary" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 42</span><span class="fc-title">Dual Positivity Quandary</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. $$X$$ and $$Y$$ are independent standard normals. Find $$P(X>0\text{ and }X+Y>0)$$. (Goldman Sachs, Squarepoint Capital)
2. $$X$$ and $$Y$$ are independent standard normals. Find $$P(Y>4X)$$. (Five Rings, Hudson River Trading, Squarepoint Capital)
3. $$X$$, $$Y$$, $$Z$$ are independent with distribution $$N(12,12)$$. Find $$P(X-Y>Z)$$. (Five Rings)
4. $$X$$ is normal with mean 50 and variance 4. Find $$P(X>54)$$. (DRW)

Assume $$N(\mu,\sigma^2)$$ has mean $$\mu$$ and variance $$\sigma^2$$.

Difficulty: Medium (part 1 medium, part 2 easy, part 3 medium, part 4 easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Rotational symmetry:** The pair $$(X,Y)$$ of independent standard normals is rotation invariant, so the probability of a wedge through the origin is its angle divided by $$360^\circ$$.
2. **Half-planes:** A condition like $$Y>4X$$ is a half-plane through the origin.
3. **Linear combinations:** $$X-Y-Z$$ is normal. Find its mean and variance, then standardize.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. $$X>0$$ and $$X+Y>0$$ | $$\frac38$$ |
| 2. $$Y>4X$$ | $$\frac12$$ |
| 3. $$X-Y>Z$$ | $$\approx2.28\%$$ |
| 4. $$X>54$$ | $$\approx2.28\%$$ |

#### 1. Wedges for a symmetric pair {#fc-dual-positivity-quandary-s1}

The density of $$(X,Y)$$ depends only on the distance from the origin, so any wedge with its tip at the origin has probability equal to its angle over $$360^\circ$$.

#### 2. Part 1 {#fc-dual-positivity-quandary-s2}

$$X>0$$ is the right half-plane, and $$X+Y>0$$ is the half-plane above the line $$Y=-X$$. Their intersection is a wedge from angle $$-45^\circ$$ to $$90^\circ$$, which is $$135^\circ$$:

$$
P=\frac{135}{360}=\boxed{\frac38}.
$$

A simulation gives about 0.374.

#### 3. Part 2 {#fc-dual-positivity-quandary-s3}

$$Y>4X$$ is a half-plane through the origin, so $$P=\boxed{\frac12}$$, whatever the slope.

#### 4. Parts 3 and 4 {#fc-dual-positivity-quandary-s4}

$$X-Y-Z$$ is normal with mean $$12-12-12=-12$$ and variance $$3\times12=36$$, so

$$
P(X-Y-Z>0)=P\left(Z_0>\frac{12}6\right)=P(Z_0>2)\approx\boxed{2.28\%},
$$

where $$Z_0$$ is standard normal. In part 4, $$54$$ is $$\frac{54-50}2=2$$ standard deviations above the mean, giving the same $$\boxed{2.28\%}$$.

</div>
</div>


<div class="fc-card" id="duo-draw-drama" data-title="Duo Draw Drama" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 43</span><span class="fc-title">Duo Draw Drama</span></div>
<div class="fc-question" markdown="1">

Marissa has a pack of 40 cards: four cards each of the numbers 1 through 10. A matching pair (two cards with the same number) is removed from the pack. She then draws 2 more cards at random from the remaining cards. What is the probability that they also form a matching pair?

Assume the 2 cards are drawn without replacement and all pairs of remaining cards are equally likely.

**Variant (Old Mission):** What is the probability that the first two cards of a shuffled deck have the same rank?

Asked at: Citadel, Old Mission.
Difficulty: Medium (main question medium, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. After the first pair is removed, how many cards remain, and how many of each number?
2. Count the matching pairs available: from numbers with 4 cards left, and from the number with only 2 left.
3. Divide by the total number of ways to draw 2 of the remaining cards.
4. **Variants:** After the first card, how many of the remaining 51 match its rank?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Describe the remaining pack {#fc-duo-draw-drama-s1}

38 cards remain. Nine numbers still have 4 cards each, and the number of the removed pair has only 2 cards left.

#### 2. Count the matching pairs {#fc-duo-draw-drama-s2}

Each number with 4 cards gives $$\binom42=6$$ pairs, and the depleted number gives $$\binom22=1$$:

$$
9\times6+1=55.
$$

#### 3. Calculate the probability {#fc-duo-draw-drama-s3}

There are $$\binom{38}2=703$$ equally likely pairs, so

$$
P(\text{matching pair})=\frac{55}{703}\approx7.82\%.
$$

#### 4. Check by drawing one card at a time {#fc-duo-draw-drama-s4}

Draw the first card. With probability $$\frac{36}{38}$$ it is one of the 9 full numbers, leaving 3 matches among 37 cards; with probability $$\frac2{38}$$ it is the depleted number, leaving 1 match:

$$
\frac{36}{38}\times\frac3{37}+\frac2{38}\times\frac1{37}=\frac{108+2}{1406}=\frac{110}{1406}=\boxed{\frac{55}{703}}.
$$

#### 5. Interpret the result {#fc-duo-draw-drama-s5}

It is tempting to think that removing a pair makes another match less likely. In fact it is slightly **more** likely: from a full pack the probability is $$\frac3{39}\approx7.69\%$$, against $$\frac{55}{703}\approx7.82\%$$ here. Only one number loses matching cards, while the other nine numbers keep all four cards in a smaller pack.

#### 6. Variant: a pair off the top {#fc-duo-draw-drama-s6}

Whatever the first card, 3 of the remaining 51 match it: $$\frac3{51}=\boxed{\frac1{17}}$$.

</div>
</div>


<div class="fc-card" id="endless-square-roots" data-title="Endless Square Roots" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 44</span><span class="fc-title">Endless Square Roots</span></div>
<div class="fc-question" markdown="1">

Find the value of the infinitely nested radical

$$
\sqrt{2+\sqrt{2+\sqrt{2+\cdots}}}.
$$

Assume the expression means the limit of the sequence $$a_1=\sqrt2$$, $$a_{n+1}=\sqrt{2+a_n}$$.

**Variant (Squarepoint Capital):** The infinite power tower $$x^{x^{x^{\cdots}}}$$ equals 2. What is $$x$$?

Asked at: Citadel, Squarepoint Capital.
Difficulty: Medium (main question easy, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. If the limit $$x$$ exists, the expression under the outer root is again $$x$$. Write an equation for $$x$$.
2. Solve it, and decide which root is the right one.
3. Why does the limit exist? Show the sequence is increasing and bounded above.
4. **Variants:** As with the nested root, the tower contains itself: write an equation for its value.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Set up the self-similar equation {#fc-endless-square-roots-s1}

If the limit is $$x$$, then the part under the first square root is the same expression again, so

$$
x=\sqrt{2+x}.
$$

#### 2. Solve the equation {#fc-endless-square-roots-s2}

Squaring gives $$x^2-x-2=0$$, so $$(x-2)(x+1)=0$$. The value must be positive, so

$$
x=\boxed{2}.
$$

#### 3. Why the limit exists {#fc-endless-square-roots-s3}

The sequence starts at $$a_1=\sqrt2<2$$. If $$a_n<2$$, then $$a_{n+1}=\sqrt{2+a_n}<\sqrt4=2$$, so every term is below 2. If $$a_n<2$$, then $$a_n^2<a_n+2$$, so $$a_n<\sqrt{2+a_n}=a_{n+1}$$, and the sequence increases. An increasing sequence that is bounded above converges, so Step 1 is justified.

#### 4. Interpret the result {#fc-endless-square-roots-s4}

The equation in Step 1 is only valid once we know a limit exists; that is why Step 3 matters. A nice check: $$a_n=2\cos\frac\pi{2^{n+1}}$$, which follows from $$2+2\cos\theta=4\cos^2\frac\theta2$$, and this tends to $$2\cos0=2$$.

#### 5. Variant: an infinite power tower {#fc-endless-square-roots-s5}

If the tower equals 2, then $$x^2=2$$, because the exponent is the tower itself. So $$x=\boxed{\sqrt2}$$, and one can check that the towers $$\sqrt2,\sqrt2^{\sqrt2},\ldots$$ increase to 2.

</div>
</div>


<div class="fc-card" id="equal-growth-riddle" data-title="Equal Growth Riddle" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 45</span><span class="fc-title">Equal Growth Riddle</span></div>
<div class="fc-question" markdown="1">

A circle’s radius grows from 0 at a steady positive rate. At what radius are the rates of change of the circle’s circumference and area equal?

Assume rates are measured with respect to time, in a fixed unit of length, and the radius grows at a constant rate $$r'>0$$.

**Variant (SIG, Goldman Sachs, Transmarket Group):** A ripple’s radius grows at 2 feet per second. How fast is its area growing after 10 seconds? The answer is $$k\pi$$ square feet per second; find $$k$$.

**Variant (Transmarket Group):** A 50-foot ladder slides down a wall, with its foot moving away at 4 feet per minute. How fast is the top falling when the foot is 30 feet from the wall?

**Variant (Transmarket Group):** For the same ladder, how fast is the angle between the ladder and the ground decreasing at that moment, in radians per minute?

Asked at: Citadel, SIG, Transmarket Group.
Difficulty: Medium (main question easy, SIG variant easy, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Write the circumference and the area as functions of the radius $$r$$.
2. Differentiate both with respect to time using the chain rule.
3. Set the two rates equal and solve for $$r$$.
4. **Variant:** Find the radius after 10 seconds, then use $$\frac{dA}{dt}=2\pi r\,r'$$.
5. **Variants:** Differentiate $$x^2+y^2=50^2$$ and $$\cos\theta=\frac x{50}$$ with respect to time.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Write the formulas {#fc-equal-growth-riddle-s1}

$$
C=2\pi r,\qquad A=\pi r^2.
$$

#### 2. Differentiate with respect to time {#fc-equal-growth-riddle-s2}

By the chain rule,

$$
\frac{dC}{dt}=2\pi r',\qquad \frac{dA}{dt}=2\pi r\,r'.
$$

#### 3. Set the rates equal {#fc-equal-growth-riddle-s3}

$$
2\pi r'=2\pi r\,r'.
$$

Since $$r'>0$$, divide by $$2\pi r'$$:

$$
r=\boxed{1}.
$$

#### 4. Interpret the result {#fc-equal-growth-riddle-s4}

The area grows at a rate equal to the circumference times $$r'$$, because a thin ring of width $$dr$$ has area about $$C\,dr$$. So the two rates differ by a factor of $$r$$, and they agree when $$r=1$$. The answer depends on the unit of length: the circumference and area have different units, so “equal rates” compares only the numbers.

#### 5. Variant: a growing ripple {#fc-equal-growth-riddle-s5}

After 10 seconds the radius is $$r=20$$ feet, so

$$
\frac{dA}{dt}=2\pi\times20\times2=80\pi,\qquad k=\boxed{80}.
$$

#### 6. Variants: the sliding ladder {#fc-equal-growth-riddle-s6}

When $$x=30$$, $$y=40$$. Differentiating $$x^2+y^2=2500$$ gives $$x\,x'+y\,y'=0$$, so $$y'=-\frac{30}{40}\cdot4=-3$$: the top falls at $$\boxed{3}$$ feet per minute.

From $$\cos\theta=\frac x{50}$$, $$-\sin\theta\,\theta'=\frac{x'}{50}$$, and $$\sin\theta=\frac{40}{50}$$, so $$\theta'=-\frac{4}{50\times0.8}=-0.1$$: the angle shrinks at $$\boxed{0.1}$$ radians per minute.

</div>
</div>


<div class="fc-card" id="equitable-odds-challenge" data-title="Equitable Odds Challenge" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 46</span><span class="fc-title">Equitable Odds Challenge</span></div>
<div class="fc-question" markdown="1">

You can bet on a football match. Team Alpha pays odds of 2:1, so a winning stake of 1 returns 3 (a net gain of 2). Team Beta pays 3:1 and a draw pays 10:1. Let $$A$$, $$B$$ and $$C$$ be the smallest whole-dollar stakes on Alpha, Beta and the draw that give the same profit whatever the result. What is that profit? If betting is unwise, the answer is 0.

Assume you may bet on all three outcomes at once, and returns include the stake.

**Variant (SIG):** A stock will either double or halve in value by tomorrow. You can also bet with a friend at 1:1 odds on its direction. Let $$A$$ and $$B$$ be the smallest whole-dollar amounts you invest in the stock and bet on it falling, so that your profit is the same either way. What is that profit? (Two SIG questions ask this in slightly different words.)

**Variant (Goldman Sachs):** A Spanish bookmaker quotes odds of 3:2 for Spain to win a match, and a German bookmaker quotes 4:3 for Spain to win. How can you bet to lock in the best guaranteed return?

Asked at: Optiver, SIG, Goldman Sachs.
Difficulty: Medium (main question medium, SIG variant medium, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Write the total returned for each outcome: $$3A$$, $$4B$$ and $$11C$$. For the same profit in every case, how must these compare?
2. Find the smallest whole numbers with $$3A=4B=11C$$.
3. Subtract the total stake. Is the profit positive?
4. As a check, add up the implied probabilities $$\frac13+\frac14+\frac1{11}$$. What does a sum below 1 mean?
5. **Variant:** Write your profit if the stock doubles and if it halves, then set them equal.
6. **Variants:** Turn each quote into an implied probability. Bet on Spain where it is cheaper and against Spain where that is cheaper, in proportion to the implied probabilities.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Equalize the returns {#fc-equitable-odds-challenge-s1}

The profit is the return minus the total stake $$A+B+C$$. It is the same for every outcome exactly when the returns are equal:

$$
3A=4B=11C.
$$

#### 2. Find the smallest whole stakes {#fc-equitable-odds-challenge-s2}

The common return must be a multiple of $$3$$, $$4$$ and $$11$$, so the smallest is $$\operatorname{lcm}(3,4,11)=132$$:

$$
A=44,\qquad B=33,\qquad C=12.
$$

#### 3. Calculate the profit {#fc-equitable-odds-challenge-s3}

The total stake is $$44+33+12=89$$, and every outcome returns 132:

$$
\text{profit}=132-89=\boxed{43}.
$$

#### 4. Check with implied probabilities {#fc-equitable-odds-challenge-s4}

Odds returning $$r$$ per unit imply a probability of $$\frac1r$$. Here

$$
\frac13+\frac14+\frac1{11}=\frac{44+33+12}{132}=\frac{89}{132}<1.
$$

A sum below 1 means the odds are too generous overall, and spreading stakes in proportion to these implied probabilities locks in a profit. This is an **arbitrage**.

#### 5. Interpret the result {#fc-equitable-odds-challenge-s5}

Bookmakers normally set odds whose implied probabilities add to more than 1, their margin. When they add to less than 1, betting on every outcome in the right proportions is risk-free, and the guaranteed return on the 89 staked is about 48%.

#### 6. Variant: hedging a stock with an even-odds bet {#fc-equitable-odds-challenge-s6}

If the stock doubles, the investment gains $$A$$ and the bet loses $$B$$; if it halves, the investment loses $$\frac A2$$ and the bet wins $$B$$. Equal profits require

$$
A-B=B-\frac A2\quad\Longleftrightarrow\quad B=\frac34A,
$$

so the smallest whole amounts are $$A=4$$ and $$B=3$$, and the profit is $$4-3=\boxed{1}$$ in either case. A riskless profit exists because the stock’s moves are lopsided (+100% or −50%) while the bet pays even odds.

#### 7. Variant: two bookmakers {#fc-equitable-odds-challenge-s7}

Read “odds $$a:b$$ for Spain” as an implied probability $$\frac a{a+b}$$: $$\frac35$$ in Spain and $$\frac47$$ in Germany. Bet **on** Spain in Germany (cost $$\frac47$$ per unit of payout) and **against** Spain in Spain (cost $$1-\frac35=\frac25$$ per unit of payout). Staking $$\frac47$$ and $$\frac25$$ returns 1 either way for a total stake of $$\frac{34}{35}$$, a guaranteed return of $$\frac1{34}\approx\boxed{2.9\%}$$.

</div>
</div>


<div class="fc-card" id="fives-roulette" data-title="Fives Roulette" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 47</span><span class="fc-title">Fives Roulette</span></div>
<div class="fc-question" markdown="1">

A fair six-sided die is rolled repeatedly until the first 6 appears. Answer each of the following:

1. What is the expected number of 5s rolled before stopping?
2. What is the probability that exactly four 5s are rolled before stopping?

Assume the rolls are independent.

**Variant (Two Sigma):** You roll a fair die until a number other than 1 appears, and you are paid that final number. What is the expected payout?

Asked at: Citadel, Two Sigma.
Difficulty: Medium (part 1 medium, part 2 medium, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Rolls showing 1 through 4 do not affect either question. Ignore them and look only at rolls that show a 5 or a 6.
2. Among those rolls, how likely is a 5 compared with a 6?
3. The number of 5s before the first 6 is now a familiar distribution. Find its mean and the probability of the value 4.
4. **Variants:** Ignore the rolls of 1. What is the distribution of the final roll?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Expected number of 5s | $$1$$ |
| 2. Exactly four 5s | $$\frac1{32}=3.125\%$$ |

#### 1. Keep only the rolls that matter {#fc-fives-roulette-s1}

Rolls of 1 to 4 neither end the game nor count as 5s, so remove them. Each remaining roll is a 5 or a 6 with equal probability:

$$
P(5\mid5\text{ or }6)=P(6\mid5\text{ or }6)=\frac12,
$$

independently from one remaining roll to the next.

#### 2. Identify the distribution {#fc-fives-roulette-s2}

The game is now a sequence of fair coin flips (5 or 6) that stops at the first 6. The number $$F$$ of 5s before the first 6 satisfies

$$
P(F=k)=\left(\frac12\right)^k\cdot\frac12=\left(\frac12\right)^{k+1},\qquad k=0,1,2,\ldots
$$

#### 3. Calculate part 1 {#fc-fives-roulette-s3}

This geometric distribution has mean

$$
\mathbb E[F]=\sum_{k\ge0}k\left(\frac12\right)^{k+1}=\boxed{1}.
$$

#### 4. Calculate part 2 {#fc-fives-roulette-s4}

$$
P(F=4)=\left(\frac12\right)^5=\boxed{\frac1{32}}.
$$

#### 5. Interpret the result {#fc-fives-roulette-s5}

The game lasts 6 rolls on average, and five sixths of those rolls are not 6s, so about 5 rolls come before the 6. Each of these is a 5 with probability $$\frac15$$, which gives an expected count of 1, matching Step 3. Throwing away irrelevant outcomes turns a six-sided problem into a coin-flip problem.

#### 6. Variant: the first roll that is not 1 {#fc-fives-roulette-s6}

Given that a roll is not 1, it is uniform on 2 to 6, so the payout averages $$\frac{2+3+4+5+6}5=\boxed{4}$$.

</div>
</div>


<div class="fc-card" id="fraction-fibbing" data-title="Fraction Fibbing" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 48</span><span class="fc-title">Fraction Fibbing</span></div>
<div class="fc-question" markdown="1">

Find the next term in each sequence:

1. $$\frac11,\ \frac12,\ \frac13,\ \frac15,\ \frac18,\ \ldots$$
2. $$\frac35,\ \frac1{10},\ \frac{23}{30},\ \frac1{60},\ \frac{49}{60},\ -\frac1{60},\ \ldots$$
3. $$1,\ 4,\ 9,\ 16,\ 25,\ \ldots$$

Assume each sequence follows the simplest rule that fits all the given terms.

Asked at: Optiver.
Difficulty: Medium (part 1 easy, part 2 medium, part 3 easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Fractions with numerator 1:** Look only at the denominators. How is each one related to the two before it?
2. **Mixed fractions:** Take differences of consecutive terms. Do the differences form a pattern with alternating signs?
3. **Integers:** Each term is a familiar kind of number.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Next term |
|---|---:|
| 1 | $$\frac1{13}$$ |
| 2 | $$\frac{353}{420}$$ |
| 3 | $$36$$ |

#### 1. Solve part 1 {#fc-fraction-fibbing-s1}

The denominators $$1,2,3,5,8$$ are Fibonacci numbers: each is the sum of the two before. The next is $$5+8=13$$:

$$
\boxed{\frac1{13}}.
$$

#### 2. Find the differences in part 2 {#fc-fraction-fibbing-s2}

$$
\begin{aligned}
\frac1{10}-\frac35&=-\frac12, &\frac{23}{30}-\frac1{10}&=\frac23, &\frac1{60}-\frac{23}{30}&=-\frac34,\\[4pt]
\frac{49}{60}-\frac1{60}&=\frac45, &-\frac1{60}-\frac{49}{60}&=-\frac56.
\end{aligned}
$$

The differences are $$\pm\frac{k}{k+1}$$ with alternating signs.

#### 3. Solve part 2 {#fc-fraction-fibbing-s3}

The next difference is $$+\frac67$$:

$$
-\frac1{60}+\frac67=\frac{-7+360}{420}=\boxed{\frac{353}{420}}.
$$

#### 4. Solve part 3 {#fc-fraction-fibbing-s4}

The terms are the squares $$1^2,2^2,\ldots,5^2$$, so the next is

$$
6^2=\boxed{36}.
$$

#### 5. Interpret the result {#fc-fraction-fibbing-s5}

Sequence questions reward checking a few standard transformations: the denominators or numerators alone, the differences, and familiar families such as squares and Fibonacci numbers. Part 2 looks irregular until you take differences, which reveal a clean pattern.

</div>
</div>


<div class="fc-card" id="goat-gambit" data-title="Goat Gambit" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 49</span><span class="fc-title">Goat Gambit</span></div>
<div class="fc-question" markdown="1">

A car is behind one of three doors and goats are behind the other two. You pick a door. Answer each of the following:

1. The host, who knows where the car is, opens another door to show a goat. What is your chance of winning the car if you switch? (IMC, Squarepoint Capital)
2. Instead, a spectator who does **not** know where the car is opens one of the other doors at random, and it happens to show a goat. What is your chance of winning if you switch? (Squarepoint Capital)

Assume the car is placed uniformly at random, and in part 1 the host always opens a goat door you did not pick.

Difficulty: Medium (part 1 medium, part 2 medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Host:** Your first pick is right with probability $$\frac13$$. Does the host’s action change that?
2. **Spectator:** List the equally likely cases (where the car is, which door is opened) and keep only those where a goat is shown.
3. Compare the two situations: what information does each door opening carry?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Switching wins with |
|---|---:|
| 1. Knowing host | $$\frac23$$ |
| 2. Ignorant spectator | $$\frac12$$ |

#### 1. The knowing host {#fc-goat-gambit-s1}

Your pick hides the car with probability $$\frac13$$. The host can always show a goat, so his action gives no information about your door. Switching wins whenever your first pick was wrong:

$$
P(\text{win by switching})=\boxed{\frac23}.
$$

#### 2. The ignorant spectator: list the cases {#fc-goat-gambit-s2}

You hold door 1. The car is behind door 1, 2 or 3 (probability $$\frac13$$ each), and the spectator opens door 2 or 3 (probability $$\frac12$$ each): six equally likely cases. A goat is shown in four of them: car 1 with door 2 or 3 opened, car 2 with door 3 opened, and car 3 with door 2 opened.

#### 3. The ignorant spectator: condition on a goat {#fc-goat-gambit-s3}

In two of those four cases the car is behind your door, and in the other two it is behind the remaining closed door:

$$
P(\text{win by switching})=\boxed{\frac12}.
$$

#### 4. Interpret the result {#fc-goat-gambit-s4}

The difference is information. The host’s choice is forced away from the car, which moves all the remaining probability onto the other closed door. The spectator’s choice is random, so seeing a goat only rules out the cases where the car was revealed, and the two closed doors stay equally likely.

</div>
</div>


<div class="fc-card" id="grid-collapse-probability" data-title="Grid Collapse Probability" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 50</span><span class="fc-title">Grid Collapse Probability</span></div>
<div class="fc-question" markdown="1">

16 cups stand in a $$4\times4$$ grid. When a ball lands in a cup, that cup’s whole row and column are removed. Each throw lands uniformly on one of the 16 original positions, even if that position has already been removed. What is the probability that all cups are removed in just 4 throws?

Assume throws are independent; a throw landing on a removed position removes nothing.

Asked at: IMC.

Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Each useful throw removes one row and one column. What must each of the 4 throws do?
2. After $$j$$ useful throws, how many cups are left?
3. Multiply the probabilities that each throw lands on a remaining cup.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Every throw must remove a new row and column {#fc-grid-collapse-probability-s1}

Four throws can remove all 4 rows and 4 columns only if each throw lands on a cup that is still in play.

#### 2. Count the remaining cups {#fc-grid-collapse-probability-s2}

After $$j$$ useful throws, $$(4-j)^2$$ cups remain: 16, 9, 4, 1.

#### 3. Calculate the probability {#fc-grid-collapse-probability-s3}

$$
\frac{16}{16}\cdot\frac9{16}\cdot\frac4{16}\cdot\frac1{16}=\frac{576}{65536}=\boxed{\frac9{1024}}\approx0.88\%.
$$

</div>
</div>


<div class="fc-card" id="hat-chaos-calculus" data-title="Hat Chaos Calculus" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 51</span><span class="fc-title">Hat Chaos Calculus</span></div>
<div class="fc-question" markdown="1">

$$N$$ people each leave a distinct hat in a common room. Each person then takes one hat at random. What is the probability that nobody gets their own hat back?

Assume the hats are handed out as a uniformly random permutation, so every assignment of hats to people is equally likely.

Asked at: Citadel.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Let $$A_i$$ be the event that person $$i$$ gets their own hat. You want $$1-P(A_1\cup\cdots\cup A_N)$$.
2. For any $$k$$ specific people, what is the probability that all of them get their own hats?
3. Apply inclusion-exclusion and simplify each term.
4. What happens to the answer as $$N$$ grows?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Probability that k given people all match {#fc-hat-chaos-calculus-s1}

If $$k$$ specific people get their own hats, the other $$N-k$$ hats can be arranged in any of $$(N-k)!$$ ways, out of $$N!$$ in total:

$$
P(A_{i_1}\cap\cdots\cap A_{i_k})=\frac{(N-k)!}{N!}.
$$

#### 2. Reminder: inclusion-exclusion {#fc-hat-chaos-calculus-s2}

$$
\boxed{P\left(\bigcup_iA_i\right)=\sum_{k=1}^N(-1)^{k+1}\sum_{i_1<\cdots<i_k}P(A_{i_1}\cap\cdots\cap A_{i_k})}.
$$

#### 3. Simplify the terms {#fc-hat-chaos-calculus-s3}

There are $$\binom Nk$$ groups of $$k$$ people, each contributing $$\frac{(N-k)!}{N!}$$:

$$
\binom Nk\frac{(N-k)!}{N!}=\frac1{k!}.
$$

So $$P(\text{at least one match})=\sum_{k=1}^N\frac{(-1)^{k+1}}{k!}$$.

#### 4. State the answer {#fc-hat-chaos-calculus-s4}

$$
P(\text{nobody gets their own hat})=\boxed{\sum_{k=0}^N\frac{(-1)^k}{k!}}\ \longrightarrow\ \frac1e\approx36.79\%.
$$

#### 5. Check small cases {#fc-hat-chaos-calculus-s5}

| $$N$$ | 2 | 3 | 5 | 10 |
|---|---:|---:|---:|---:|
| Probability | $$\frac12$$ | $$\frac13$$ | $$\frac{11}{30}\approx0.367$$ | $$\approx0.367879$$ |

#### 6. Interpret the result {#fc-hat-chaos-calculus-s6}

The answer converges extremely fast to $$\frac1e$$ and barely depends on $$N$$ once $$N\ge5$$. Intuitively, each person avoids their own hat with probability $$1-\frac1N$$, and $$\left(1-\frac1N\right)^N\approx\frac1e$$, even though the events are not quite independent.

</div>
</div>


<div class="fc-card" id="hefty-hundred-showdown" data-title="Hefty Hundred Showdown" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 52</span><span class="fc-title">Hefty Hundred Showdown</span></div>
<div class="fc-question" markdown="1">

Six weights of 101, 102, 103, 104, 105 and 106 are split at random into two groups of three, one on each side of a balance. What is the probability that the side holding the 106 weight is heavier? A second version uses weights of 201 to 206 grams; does the answer change?

Assume every split into two groups of three is equally likely.

Asked at: IMC.

Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. The side with 106 is decided by which two other weights join it. How many choices are there?
2. That side is heavier when its total is more than half of the grand total. What does this require of the two other weights?
3. What happens to the comparison if every weight is shifted by the same amount?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Count the splits {#fc-hefty-hundred-showdown-s1}

The side with 106 gets two of the other five weights: $$\binom52=10$$ equally likely choices.

#### 2. Find when that side is heavier {#fc-hefty-hundred-showdown-s2}

The total is 621, so the side with 106 is heavier when its total exceeds 310.5, that is, when the two other weights add up to at least 205. Among pairs from 101 to 105, only $$101+102=203$$ and $$101+103=204$$ fall short.

#### 3. Calculate the probability {#fc-hefty-hundred-showdown-s3}

$$
P=\frac{10-2}{10}=\boxed{\frac45}.
$$

#### 4. The 201 to 206 version {#fc-hefty-hundred-showdown-s4}

Shifting every weight by 100 adds 300 to each side, so the comparison is unchanged and the answer is again $$\frac45$$.

</div>
</div>


<div class="fc-card" id="indicator-expectations" data-title="Indicator Expectations" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 53</span><span class="fc-title">Indicator Expectations</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. There are 100 doors, each hiding one dollar. You roll a fair 100-sided die 100 times and open the door with the rolled number, collecting its dollar the first time it is opened. What is the expected total collected? (Jane Street)
2. Nine married couples, 18 people, are split into 9 pairs uniformly at random. What is the expected number of couples paired together? (Optiver)

Assume rolls are independent, and in part 2 every pairing of the 18 people is equally likely, with same-gender pairs allowed.

**Variant (SIG):** $$A$$ ones and $$B$$ zeros are arranged in a uniformly random order. A cluster is a maximal run of adjacent 1s; for example, 1, 1, 0, 1 has 2 clusters. What is the expected number of clusters?

**Variant (Akuna Capital, Goldman Sachs, Squarepoint Capital):** 25 squares in a row are each colored black or white with equal probability. A connected component is a maximal run of one color; for example, BBWBWWWBBW has 6. What is the expected number of components?

**Variant (Squarepoint Capital):** 100 cars with independent uniform random speeds are lined up in random order. A block is a place where a faster car is directly behind a slower one. What is the expected number of blocks?

**Variant (Hudson River Trading):** 20 people of different, continuously distributed heights stand in a row. A person’s head is visible from the front if they are taller than everyone in front of them. What is the expected number of visible heads, to the nearest tenth?

**Variant (IMC):** A bowl holds 100 noodles. Repeatedly pick two free noodle ends at random and tie them together, until no free ends remain. What is the expected number of loops, to the nearest whole number?

**Variant (DRW):** $$X$$ letters are put into $$X$$ envelopes at random, one per envelope. What is the expected number of letters in the correct envelope?

**Variant (Squarepoint Capital):** Let $$b(n)$$ be the expected number of days of the year on which exactly one of $$n$$ people has a birthday. Two values of $$n$$ maximize $$b(n)$$. What is their sum?

Difficulty: Medium (part 1 medium, part 2 medium, SIG variant medium, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Write each total as a sum of indicator variables: one per door, or one per couple.
2. Find the probability that a single indicator equals 1. For a door, what is the chance that it is never rolled? For a couple, who is one spouse’s partner?
3. Use linearity of expectation. Do you need the indicators to be independent?
4. **Variant:** Count each cluster by its first 1. When does a particular 1 start a cluster?
5. **Variants:** In each part, find one indicator per position, person, tie or day, and the probability that it equals 1. Do not worry about dependence.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Dollars collected | $$100\left[1-\left(\frac{99}{100}\right)^{100}\right]\approx63.40$$ |
| 2. Couples reunited | $$\frac9{17}\approx0.53$$ |

#### 1. Reminder: linearity of expectation {#fc-indicator-expectations-s1}

For indicators $$I_1,\ldots,I_n$$,

$$
\boxed{\mathbb E\left[\sum_iI_i\right]=\sum_iP(I_i=1)},
$$

whether or not the indicators are independent.

#### 2. Doors {#fc-indicator-expectations-s2}

Door $$i$$ is never rolled with probability $$\left(\frac{99}{100}\right)^{100}$$, so it is opened with probability $$1-\left(\frac{99}{100}\right)^{100}$$. Adding over 100 doors,

$$
\mathbb E[\text{collected}]=100\left[1-\left(\frac{99}{100}\right)^{100}\right]\approx\boxed{63.40}.
$$

#### 3. Couples {#fc-indicator-expectations-s3}

One spouse’s partner is equally likely to be any of the other 17 people, so a couple is together with probability $$\frac1{17}$$:

$$
\mathbb E[\text{couples together}]=9\times\frac1{17}=\boxed{\frac9{17}}.
$$

#### 4. Why dependence does not matter {#fc-indicator-expectations-s4}

The doors are dependent (rolls used on one door are not available for another), and so are the couples (if one couple is together, the others are slightly more likely to be together). Linearity of expectation ignores dependence entirely, which is what makes these questions easy.

#### 5. Interpret the result {#fc-indicator-expectations-s5}

About $$\frac1e\approx37\%$$ of the doors are never opened, since $$\left(1-\frac1n\right)^n\approx\frac1e$$. If pairs had to be mixed-gender, each wife’s partner would be uniform over 9 men and the expected number of couples would be exactly 1.

#### 6. Variant: clusters of ones {#fc-indicator-expectations-s6}

A given 1 starts a cluster when it is first in the sequence, with probability $$\frac1{A+B}$$, or when the element just before it is a 0, with probability $$\frac{A+B-1}{A+B}\cdot\frac B{A+B-1}=\frac B{A+B}$$. By linearity over the $$A$$ ones,

$$
\mathbb E[\text{clusters}]=A\cdot\frac{B+1}{A+B}=\boxed{\frac{A(B+1)}{A+B}}.
$$

For example, 5 ones and 7 zeros give $$\frac{10}3$$, which an exhaustive count confirms.

#### 7. Variants: more indicator counts {#fc-indicator-expectations-s7}

**Color components.** A new component starts at square 1 and at each of the 24 later squares whose color differs from the previous one, each with probability $$\frac12$$: $$1+\frac{24}2=\boxed{13}$$.

**Car blocks.** Each of the 99 adjacent pairs is a block with probability $$\frac12$$: $$\boxed{49.5}$$.

**Visible heads.** Person $$k$$ is the tallest of the first $$k$$ with probability $$\frac1k$$: $$H_{20}=\sum_{k=1}^{20}\frac1k\approx\boxed{3.6}$$.

**Noodle loops.** With $$k$$ noodles left there are $$2k$$ ends; after picking one end, the other end of the same noodle is chosen with probability $$\frac1{2k-1}$$, which closes a loop. So the expected number of loops is $$\sum_{k=1}^{100}\frac1{2k-1}\approx3.28$$, about $$\boxed{3}$$.

**Letters.** Each letter is correct with probability $$\frac1X$$, so the expected number is $$\boxed{1}$$, for every $$X$$.

**Unique birthdays.** $$b(n)=n\left(\frac{364}{365}\right)^{n-1}$$, and $$\frac{b(n+1)}{b(n)}=\frac{n+1}n\cdot\frac{364}{365}\ge1$$ exactly when $$n\le364$$. So $$b(364)=b(365)$$ is the maximum, and the sum is $$\boxed{729}$$.

</div>
</div>


<div class="fc-card" id="infinite-coin-toss" data-title="Infinite Coin Toss" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 54</span><span class="fc-title">Infinite Coin Toss</span></div>
<div class="fc-question" markdown="1">

A fair coin is tossed until the first heads, which comes on toss $$n$$. Answer each of the following:

1. The payout is $$2^n$$. What is the fair value of the game? Answer $$-1$$ if it is infinite. (Akuna Capital, Belvedere Trading, Goldman Sachs, IMC, Squarepoint Capital)
2. The payout is $$\min(64,2^n)$$. What is the expected payout? (Goldman Sachs)

Assume tosses are independent.

Difficulty: Medium (part 1 medium, part 2 easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. The first heads comes on toss $$n$$ with probability $$2^{-n}$$. What does each $$n$$ contribute to the expectation?
2. **Uncapped:** Does the series converge?
3. **Capped:** For which $$n$$ is the payout 64? Sum those terms separately.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Uncapped payout | $$\infty$$, so $$-1$$ |
| 2. Payout capped at 64 | $$7$$ |

#### 1. The uncapped game {#fc-infinite-coin-toss-s1}

Each $$n$$ contributes $$2^{-n}\cdot2^n=1$$, so

$$
\mathbb E=\sum_{n\ge1}1=\infty,\qquad\text{answer }\boxed{-1}.
$$

#### 2. The capped game {#fc-infinite-coin-toss-s2}

For $$n\le6$$ the payout is $$2^n$$, contributing 1 each; for $$n\ge7$$ it is 64, contributing $$64\sum_{n\ge7}2^{-n}=64\cdot2^{-6}=1$$:

$$
\mathbb E=6+1=\boxed{7}.
$$

#### 3. Interpret the result {#fc-infinite-coin-toss-s3}

This is the St. Petersburg paradox: the fair value is infinite, yet nobody would pay much to play. Any realistic cap on the payout makes the value small: each doubling of the cap adds only 1 to it.

</div>
</div>


<div class="fc-card" id="intersecting-lines-probability" data-title="Intersecting Lines Probability" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 55</span><span class="fc-title">Intersecting Lines Probability</span></div>
<div class="fc-question" markdown="1">

$$X_1,X_2,X_3,X_4$$ are independent and uniform on $$(0,1)$$. One segment joins $$X_1$$ and $$X_2$$, and another joins $$X_3$$ and $$X_4$$, both on the same line. What is the probability that the two segments intersect?

Assume “intersect” means the segments share at least one point, which happens with probability 1 exactly when they overlap.

Asked at: Citadel.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Only the relative order of the four points matters. Sort them and label the sorted positions 1 to 4.
2. The two segments correspond to a way of splitting the four sorted positions into two pairs. How many such splits are there, and are they equally likely?
3. For which splits do the segments fail to overlap?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Reduce to the order of the points {#fc-intersecting-lines-probability-s1}

The four values are distinct with probability 1, and by symmetry all $$4!=24$$ orderings are equally likely. Whether the segments overlap depends only on which sorted positions belong to which segment.

#### 2. List the pairings {#fc-intersecting-lines-probability-s2}

Splitting sorted positions $$\{1,2,3,4\}$$ into two pairs can be done in 3 ways, and each is equally likely, since each corresponds to 8 of the 24 orderings:

| Pairing | Picture | Overlap? |
|---|---|---|
| $$\{1,2\},\{3,4\}$$ | one segment, then the other | No |
| $$\{1,3\},\{2,4\}$$ | segments cross over | Yes |
| $$\{1,4\},\{2,3\}$$ | one segment inside the other | Yes |

#### 3. Calculate the probability {#fc-intersecting-lines-probability-s3}

$$
P(\text{segments intersect})=\boxed{\frac23\approx66.67\%}.
$$

A simulation with 400,000 trials gives about 0.667.

#### 4. Interpret the result {#fc-intersecting-lines-probability-s4}

The segments fail to meet only when both endpoints of one segment are smaller than both endpoints of the other. That happens in just one of the three equally likely pairings, so overlapping is the typical case.

</div>
</div>


<div class="fc-card" id="lantern-bridge-dash" data-title="Lantern Bridge Dash" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 56</span><span class="fc-title">Lantern Bridge Dash</span></div>
<div class="fc-question" markdown="1">

David, Emma, Frank, and Grace must cross a river at night by a bridge that holds at most 2 people at a time. They have only 1 lantern, which must be carried on every crossing. A pair crosses at the pace of the slower person. David takes 10 minutes, Emma 5 minutes, Frank 2 minutes, and Grace 1 minute. What is the minimum total time for everyone to reach the other side?

Assume the lantern cannot be thrown across, and each crossing takes the time of the slowest person on it.

Asked at: Jane Street, SIG, Belvedere Trading.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Every trip across needs the lantern, so someone must bring it back after each trip except the last. How many forward trips and return trips are needed at minimum?
2. The obvious plan uses Grace, the fastest, to escort everyone. How long does it take?
3. Consider sending the two slowest people across **together**, so David’s 10 minutes also covers Emma.
4. To avoid making a slow person walk back, make sure fast people are waiting on the far side before the slow pair crosses.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Try the escort plan {#fc-lantern-bridge-dash-s1}

Grace escorts each person across and returns alone:

| Step | Crossing | Time |
|---:|---|---:|
| 1 | Grace and David cross | 10 |
| 2 | Grace returns | 1 |
| 3 | Grace and Emma cross | 5 |
| 4 | Grace returns | 1 |
| 5 | Grace and Frank cross | 2 |
| | Total | 19 |

David and Emma cross separately here, so both 10 and 5 are paid.

#### 2. Send the two slowest together {#fc-lantern-bridge-dash-s2}

| Step | Crossing | Time |
|---:|---|---:|
| 1 | Grace and Frank cross | 2 |
| 2 | Grace returns | 1 |
| 3 | David and Emma cross | 10 |
| 4 | Frank returns | 2 |
| 5 | Grace and Frank cross | 2 |
| | Total | 17 |

Emma’s 5 minutes are now hidden inside David’s 10.

#### 3. Show that 17 minutes is optimal {#fc-lantern-bridge-dash-s3}

Any plan needs at least 3 forward trips, and one fewer return trip than forward trips, so at least 2 returns. David’s forward crossing always costs 10.

- **David or Emma walks back at some point.** That return costs at least 5. Adding David’s 10, at least two other forward trips and at least one other return, each at least 1, gives at least $$10+5+1+1+1=18$$.
- **Only Frank and Grace walk back, and David and Emma cross separately.** Their forward trips cost $$10+5$$. At least one more forward trip and 2 returns add at least 3, for a total of at least 18.
- **Only Frank and Grace walk back, and David and Emma cross together.** That trip costs 10. If it were the first trip, one of them would have to bring the lantern back, which this case excludes. Otherwise a return just before it brought the lantern back. If that return was by Grace, she is on the near side, does not cross with David and Emma, and so must later cross again. Then the next return cannot be by Grace either, because she is still on the near side. Either way, **Frank makes at least one return**, costing 2. Having walked back, Frank crosses forward at least twice, and each of his forward trips costs at least 2. With at least one more return costing at least 1, the total is at least $$10+2+2+2+1=17$$.

Every plan takes at least 17 minutes, and Step 2 achieves 17. Therefore, the minimum is

$$
\boxed{17\text{ minutes}}.
$$

#### 4. Interpret the result {#fc-lantern-bridge-dash-s4}

The key idea is to pay for the two slow walkers only once, by sending them together, and to station a fast walker on the far side beforehand so that nobody slow has to walk back.

</div>
</div>


<div class="fc-card" id="letter-blitz-strategy" data-title="Letter Blitz Strategy" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 57</span><span class="fc-title">Letter Blitz Strategy</span></div>
<div class="fc-question" markdown="1">

You start with no letters. Each second you can do one action: type one letter, copy all the letters written so far, or paste the copied block. What is the fewest number of seconds needed to have at least 200 letters?

Assume copying replaces the clipboard, pasting adds the whole clipboard, and the clipboard starts empty.

Asked at: SIG, Akuna Capital.

Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. A copy followed by $$m$$ pastes multiplies the count by $$m+1$$ and uses $$m+1$$ seconds. Which multiplier gives the most growth per second?
2. Typing is only useful at the start. How many letters should you type before you start copying?
3. Try building 200 from a few typed letters and a sequence of multipliers of 2 and 3, and check that one second fewer is not enough.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Growth per second {#fc-letter-blitz-strategy-s1}

A copy followed by $$m$$ pastes multiplies the count by $$m+1$$ in $$m+1$$ seconds. A factor of 3 in 3 seconds ($$3^{1/3}\approx1.44$$ per second) beats a factor of 2 in 2 seconds ($$2^{1/2}\approx1.41$$), and larger factors are worse.

#### 2. Build a 15-second sequence {#fc-letter-blitz-strategy-s2}

Type 4 letters (4 seconds), then multiply by 2, 3, 3 and 3:

| Actions | Seconds | Letters |
|---|---:|---:|
| type ×4 | 4 | 4 |
| copy, paste | 2 | 8 |
| copy, paste, paste | 3 | 24 |
| copy, paste, paste | 3 | 72 |
| copy, paste, paste | 3 | 216 |
| Total | 15 | 216 |

#### 3. Show 14 seconds is not enough {#fc-letter-blitz-strategy-s3}

An exhaustive search over all action sequences shows that 14 seconds give at most 162 letters, short of 200. So the minimum is

$$
\boxed{15\text{ seconds}}.
$$

#### 4. Interpret the result {#fc-letter-blitz-strategy-s4}

This is the “keyboard” or “copy-paste” problem: the best plan types a few letters, then repeatedly multiplies by 3, using a factor of 2 to fine-tune. The number of letters grows exponentially in time, so even large targets need few seconds.

</div>
</div>


<div class="fc-card" id="light-isolation-puzzle" data-title="Light Isolation Puzzle" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 58</span><span class="fc-title">Light Isolation Puzzle</span></div>
<div class="fc-question" markdown="1">

A $$3\times3$$ grid of lamps has each lamp lit independently with probability $$\frac12$$. What is the probability that no two neighboring lamps (lamps in cells that share a side) are both lit?

Assume lamps are independent, and diagonal neighbors do not count as neighbors.

**Variant (Five Rings):** A fair coin is tossed $$n$$ times, and no two heads appear in a row. Let $$p(n)$$ be the probability that the first toss was heads. Find $$p(10)$$.

Asked at: Jane Street, Five Rings.
Difficulty: Medium (main question medium, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. All $$2^9$$ patterns are equally likely, so the task is to count the valid patterns.
2. Work row by row. List the patterns of a single row of 3 lamps with no two adjacent lamps lit.
3. Two consecutive rows are compatible if no column has a lit lamp in both. Count compatible choices for each possible middle row.
4. **Variants:** Count sequences with no two adjacent heads, like rows with no two adjacent lit lamps. Which Fibonacci numbers appear?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Reduce to counting {#fc-light-isolation-puzzle-s1}

Each of the 9 lamps is lit or unlit with probability $$\frac12$$, so all

$$
2^9=512
$$

patterns are equally likely. We need the number of patterns with no two side-adjacent lit lamps.

#### 2. List the valid rows {#fc-light-isolation-puzzle-s2}

Write a row as three digits, with 1 for lit. A row has no two adjacent lit lamps in exactly 5 cases:

$$
000,\ 100,\ 010,\ 001,\ 101.
$$

#### 3. Count compatible neighbors for each row {#fc-light-isolation-puzzle-s3}

A row above or below must not have a lit lamp in the same column. For each valid row, the number of compatible valid rows is:

| Row | Compatible rows | Count |
|---|---|---:|
| 000 | all five | 5 |
| 100 | 000, 010, 001 | 3 |
| 010 | 000, 100, 001, 101 | 4 |
| 001 | 000, 100, 010 | 3 |
| 101 | 000, 010 | 2 |

#### 4. Count the full grids {#fc-light-isolation-puzzle-s4}

Choose the middle row first. The top and bottom rows each need only to be compatible with the middle row, and they do not touch each other, so the choices multiply. A middle row with $$c$$ compatible rows gives $$c^2$$ grids:

$$
5^2+3^2+4^2+3^2+2^2=25+9+16+9+4=63.
$$

#### 5. Calculate the probability {#fc-light-isolation-puzzle-s5}

$$
P(\text{no two neighbors lit})=\boxed{\frac{63}{512}\approx12.30\%}.
$$

#### 6. Interpret the result {#fc-light-isolation-puzzle-s6}

Each grid has 12 neighboring pairs, and each pair is lit together with probability $$\frac14$$. Requiring all 12 pairs to avoid that is restrictive, so only about one pattern in eight qualifies. The row-by-row method (a transfer-matrix count) extends to larger grids, where listing patterns directly becomes impossible.

#### 7. Variant: no two heads in a row {#fc-light-isolation-puzzle-s7}

Sequences of length $$n$$ with no “HH” number $$F_{n+2}$$ (Fibonacci, $$F_1=F_2=1$$). Those starting with H must continue with T, then any valid sequence of length $$n-2$$: $$F_n$$ of them. So

$$
p(n)=\frac{F_n}{F_{n+2}},\qquad p(10)=\boxed{\frac{55}{144}}.
$$

</div>
</div>


<div class="fc-card" id="light-shift-chance" data-title="Light Shift Chance" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 59</span><span class="fc-title">Light Shift Chance</span></div>
<div class="fc-question" markdown="1">

A traffic light cycles green (40 seconds), yellow (4 seconds), red (40 seconds), and back to green. What is the probability that the light changes color during a 4-second interval?

Assume the interval starts at a uniformly random time in the cycle.

Asked at: Transmarket Group.

Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. How long is one full cycle, and how many color changes does it contain?
2. A 4-second interval contains a change if it starts within 4 seconds before a change. How much of the cycle is that?
3. Check that no 4-second interval can contain two changes.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Describe the cycle {#fc-light-shift-chance-s1}

The cycle lasts $$40+4+40=84$$ seconds and has 3 changes: green to yellow, yellow to red, red to green.

#### 2. Measure the favorable start times {#fc-light-shift-chance-s2}

An interval contains a given change exactly when it starts in the 4 seconds before it. The three 4-second windows do not overlap, since the changes are at least 4 seconds apart, so they cover $$3\times4=12$$ seconds.

#### 3. Calculate the probability {#fc-light-shift-chance-s3}

$$
P=\frac{12}{84}=\boxed{\frac17}.
$$

#### 4. Interpret the result {#fc-light-shift-chance-s4}

The short yellow phase does not change the count: every change, wherever it is, adds a 4-second window. (An interval starting exactly at the start of yellow touches two changes only at its endpoints, which has probability 0.)

</div>
</div>


<div class="fc-card" id="line-division-puzzle" data-title="Line Division Puzzle" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 60</span><span class="fc-title">Line Division Puzzle</span></div>
<div class="fc-question" markdown="1">

What is the greatest number of regions into which 10 straight lines, no two parallel, can divide a plane? For example, one line divides the plane into 2 regions.

Assume the maximum is reached by lines in general position: no two parallel and no three through a common point.

Asked at: Jane Street, Five Rings.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Add the lines one at a time. When the $$n$$th line is added, how many of the earlier lines can it cross?
2. Those crossing points cut the new line into pieces. How many pieces are there, and what does each piece do to the region it passes through?
3. Turn this into a recurrence for the number of regions $$R(n)$$, and sum it.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

Let $$R(n)$$ be the maximum number of regions formed by $$n$$ lines.

#### 1. Count what a new line adds {#fc-line-division-puzzle-s1}

Suppose $$n-1$$ lines are already drawn, and we add the $$n$$th line. It crosses each earlier line at most once, so it meets at most $$n-1$$ crossing points. These points cut the new line into at most $$n$$ pieces.

Each piece runs through one existing region and splits it into two. So the new line adds at most $$n$$ regions, with equality exactly when it crosses every earlier line at a different point.

#### 2. Write the recurrence {#fc-line-division-puzzle-s2}

With no lines there is 1 region. Therefore,

$$
R(0)=1,\qquad R(n)=R(n-1)+n.
$$

#### 3. Solve the recurrence {#fc-line-division-puzzle-s3}

Adding up the increments,

$$
R(n)=1+(1+2+\cdots+n)=1+\frac{n(n+1)}2.
$$

#### 4. Apply it to 10 lines {#fc-line-division-puzzle-s4}

$$
R(10)=1+\frac{10\times11}2=1+55=\boxed{56}.
$$

#### 5. Check small cases {#fc-line-division-puzzle-s5}

$$R(1)=2$$, $$R(2)=4$$, and $$R(3)=7$$, which match a quick sketch: three lines in general position make a triangle surrounded by 6 unbounded regions.

#### 6. Why “no two parallel” is not enough {#fc-line-division-puzzle-s6}

The maximum also needs **no three lines through one point**. If three lines meet at a single point, the newest one crosses the others at fewer distinct points and adds fewer regions. With 10 lines all through one point, for example, there are only 20 regions.

</div>
</div>


<div class="fc-card" id="logarithmic-wonderland" data-title="Logarithmic Wonderland" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 61</span><span class="fc-title">Logarithmic Wonderland</span></div>
<div class="fc-question" markdown="1">

Suppose $$\ln X\sim N(0,1)$$. Determine $$\ln(\mathbb E X)$$.

Assume $$N(0,1)$$ is the standard normal distribution, so $$X$$ is lognormal.

Asked at: Citadel.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Write $$X=e^Z$$ with $$Z\sim N(0,1)$$. What is $$\mathbb E[e^Z]$$?
2. Recall the moment generating function of a normal variable, or complete the square in the integral.
3. Take the logarithm. Why is the answer not $$\mathbb E[\ln X]=0$$?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Reminder: the normal moment generating function {#fc-logarithmic-wonderland-s1}

For $$Z\sim N(\mu,\sigma^2)$$,

$$
\boxed{\mathbb E[e^{tZ}]=e^{\mu t+\sigma^2t^2/2}}.
$$

It follows from completing the square in the exponent of the normal density.

#### 2. Compute the mean of X {#fc-logarithmic-wonderland-s2}

With $$X=e^Z$$, $$Z\sim N(0,1)$$ and $$t=1$$,

$$
\mathbb E X=e^{0+1/2}=e^{1/2}.
$$

#### 3. Take the logarithm {#fc-logarithmic-wonderland-s3}

$$
\ln(\mathbb E X)=\boxed{\frac12}.
$$

#### 4. Why the answer is not 0 {#fc-logarithmic-wonderland-s4}

$$\mathbb E[\ln X]=\mathbb E[Z]=0$$, but the logarithm of an average is not the average of the logarithm. Since $$e^z$$ is convex, Jensen’s inequality gives $$\mathbb E[e^Z]>e^{\mathbb E Z}$$, so $$\ln\mathbb E X>0$$. The gap is half the variance, $$\frac{\sigma^2}2$$, the same correction that appears in lognormal asset-price models.

</div>
</div>


<div class="fc-card" id="marble-mirage" data-title="Marble Mirage" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 62</span><span class="fc-title">Marble Mirage</span></div>
<div class="fc-question" markdown="1">

You must split 50 red and 50 blue marbles between two drawers, with no drawer empty. A drawer is then chosen at random and a marble is drawn from it. How should you arrange the marbles to maximize the chance of drawing red, and what is that chance?

Assume each drawer is chosen with probability $$\frac12$$ and each marble in it is equally likely.

Asked at: Squarepoint Capital.

Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Each drawer contributes half of the total probability. Which drawer can you make a guaranteed red?
2. What is the cheapest way to do that?
3. Put everything else in the other drawer and compute.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Make one drawer a sure win {#fc-marble-mirage-s1}

A drawer containing a single red marble gives red with probability 1, and it uses as few red marbles as possible.

#### 2. Put the rest in the other drawer {#fc-marble-mirage-s2}

The other drawer holds 49 red and 50 blue marbles, giving red with probability $$\frac{49}{99}$$.

#### 3. Calculate the probability {#fc-marble-mirage-s3}

$$
P(\text{red})=\frac12\cdot1+\frac12\cdot\frac{49}{99}=\boxed{\frac{74}{99}}\approx74.7\%.
$$

#### 4. Why this is best {#fc-marble-mirage-s4}

Whatever the split, each drawer adds half its red fraction. One drawer can reach red fraction 1 only by holding red marbles alone, and holding more than one red there only lowers the other drawer’s fraction. So the single red marble is optimal, much better than an even split, which gives $$\frac12$$.

</div>
</div>


<div class="fc-card" id="matching-count-odds" data-title="Matching Count Odds" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 63</span><span class="fc-title">Matching Count Odds</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. A fair coin is tossed 5 times. What is the probability that the number of tails in the first 3 tosses equals the number of tails in the last 2? (Citadel)
2. Two players each toss a fair coin 4 times. What is the probability that they get the same number of tails? (Optiver, SIG)

Assume all tosses are independent.

Difficulty: Medium (part 1 medium, part 2 medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. For each possible common count $$k$$, count the ways each group of tosses can have $$k$$ tails, and multiply.
2. Add over $$k$$ and divide by the total number of sequences.
3. Flip every toss in one of the groups. What does “equal numbers of tails” become? Use Vandermonde’s identity.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. First 3 vs. last 2 tosses | $$\frac5{16}=31.25\%$$ |
| 2. Two players, 4 tosses each | $$\frac{35}{128}\approx27.34\%$$ |

#### 1. Reminder: Vandermonde’s identity {#fc-matching-count-odds-s1}

$$
\boxed{\sum_k\binom ak\binom b{c-k}=\binom{a+b}c}.
$$

Choosing $$c$$ items from two groups of sizes $$a$$ and $$b$$ means choosing $$k$$ from the first and $$c-k$$ from the second.

#### 2. Turn “equal counts” into one count {#fc-matching-count-odds-s2}

Group 1 has $$a$$ tosses and group 2 has $$b$$. Flip every toss in group 2. Then “$$k$$ tails in group 1 and $$k$$ tails in group 2” becomes “$$k$$ tails in group 1 and $$b-k$$ tails in flipped group 2”, which is exactly $$b$$ tails in total among all $$a+b$$ tosses. Flipping does not change the distribution of fair tosses, so

$$
P(\text{equal counts})=\frac{\binom{a+b}b}{2^{a+b}}.
$$

#### 3. Calculate part 1 {#fc-matching-count-odds-s3}

With $$a=3$$ and $$b=2$$:

$$
\frac{\binom52}{2^5}=\frac{10}{32}=\boxed{\frac5{16}}.
$$

Directly: $$\binom30\binom20+\binom31\binom21+\binom32\binom22=1+6+3=10$$.

#### 4. Calculate part 2 {#fc-matching-count-odds-s4}

With $$a=b=4$$:

$$
\frac{\binom84}{2^8}=\frac{70}{256}=\boxed{\frac{35}{128}}.
$$

Directly: $$1^2+4^2+6^2+4^2+1^2=70$$.

#### 5. Interpret the result {#fc-matching-count-odds-s5}

A sum of products of binomial coefficients often collapses to a single one once you see the right relabeling. For two players with $$n$$ tosses each, the matching probability $$\binom{2n}n/4^n$$ shrinks roughly like $$\frac1{\sqrt{\pi n}}$$.

</div>
</div>


<div class="fc-card" id="max-stone-product" data-title="Max Stone Product" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 64</span><span class="fc-title">Max Stone Product</span></div>
<div class="fc-question" markdown="1">

Suppose you have 20 stones, and you can place these stones into groups of any size. For example, if you form 10 groups of size 2, the score is the product of the group sizes, namely $$2^{10}$$. Determine the maximum possible score by choosing the optimal grouping.

All stones must be used, and each group must contain a positive integer number of stones.

**Variant:** You have 100 pennies instead, organized into stacks, and your payout is the product of the stack sizes. For example, stacks of 10, 20 and 70 pay $$10\cdot20\cdot70=14000$$. The best arrangement pays $$a\cdot b^c$$, where $$a$$ and $$b$$ are coprime. Determine $$abc$$.

Asked at: Jane Street.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Can a group of size 1 help maximize a product? Compare keeping it separate with combining it with another group.
2. For a group of size $$n\ge5$$, compare its contribution $$n$$ with the product obtained by splitting it into groups of sizes 3 and $$n-3$$.
3. A group of size 4 can be replaced by two groups of size 2 without changing the score.
4. Compare three groups of size 2 with two groups of size 3. Both use six stones.
5. Use these observations to build an optimal grouping whose sizes sum to 20.
6. **Variant:** The same rules apply to 100 pennies. What remainder does 100 leave when divided by 3, and how should that remainder be handled?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

The maximum score is obtained with **six groups of 3 and one group of 2**:

$$
20=3+3+3+3+3+3+2.
$$

Their product is

$$
\boxed{3^6\cdot2=1458}.
$$

#### 1. Avoid groups of size 1 {#fc-max-stone-product-s1}

If a grouping contains a group of size 1, combine it with another group of size $$a$$. The contribution of these two groups changes from

$$
1\cdot a=a
$$

to

$$
a+1>a.
$$

The other groups are unchanged, so the total product increases. Thus an optimal grouping contains no groups of size 1.

#### 2. Split groups of size 5 or larger {#fc-max-stone-product-s2}

A group of size $$n\ge5$$ can be split into groups of sizes 3 and $$n-3$$. This preserves the number of stones but replaces the factor $$n$$ with $$3(n-3)$$.

The improvement is

$$
3(n-3)-n=2n-9>0\qquad\text{for }n\ge5.
$$

Therefore, no optimal grouping contains a group of size 5 or larger.

#### 3. Reduce the remaining choices to 2 and 3 {#fc-max-stone-product-s3}

Only group sizes 2, 3, and 4 remain. A group of size 4 can be replaced by two groups of size 2 without changing the product, since

$$
4=2\cdot2.
$$

Consequently, we can find an optimal grouping using only groups of sizes 2 and 3.

#### 4. Prefer two groups of 3 over three groups of 2 {#fc-max-stone-product-s4}

Both arrangements use six stones, but

$$
3\cdot3=9>2\cdot2\cdot2=8.
$$

Thus an optimal grouping using only 2s and 3s cannot contain three or more groups of size 2: replacing three such groups with two groups of size 3 would increase the score.

#### 5. Fit the groups to 20 stones {#fc-max-stone-product-s5}

Let $$a$$ be the number of groups of size 2 and $$b$$ the number of groups of size 3. We need

$$
2a+3b=20,
$$

with $$a$$ equal to 0, 1, or 2.

- If $$a=0$$, the remaining 20 stones cannot be divided into groups of 3.
- If $$a=1$$, the remaining 18 stones form six groups of 3.
- If $$a=2$$, the remaining 16 stones cannot be divided into groups of 3.

Therefore, the optimal choice is $$a=1$$ and $$b=6$$:

$$
\boxed{\text{Maximum score}=2\cdot3^6=1458}.
$$

#### 6. Variant: 100 pennies {#fc-max-stone-product-s6}

Steps 1 through 4 do not depend on the total, so the best arrangement again uses only stacks of 3 with at most two stacks of 2. Now we need $$2a+3b=100$$ with $$a\in\{0,1,2\}$$:

- If $$a=0$$, 100 is not divisible by 3.
- If $$a=1$$, the remaining 98 is not divisible by 3.
- If $$a=2$$, the remaining 96 forms 32 stacks of 3.

The maximum payout is therefore

$$
2^2\cdot3^{32}=4\cdot3^{32}.
$$

In the form $$a\cdot b^c$$ with $$a$$ and $$b$$ coprime, $$a=4$$, $$b=3$$ and $$c=32$$, so

$$
\boxed{abc=4\times3\times32=384}.
$$

The two stacks of 2 could equally be one stack of 4. Either way, the remainder of 1 when dividing by 3 is absorbed by turning a $$3+1$$ into $$2+2$$, since $$2\cdot2>3\cdot1$$.

</div>
</div>


<div class="fc-card" id="odd-first-charm" data-title="Odd First Charm" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 65</span><span class="fc-title">Odd First Charm</span></div>
<div class="fc-question" markdown="1">

You roll a fair six-sided die repeatedly. What is the probability that all of the odd numbers 1, 3 and 5 appear before any even number?

Assume rolls are independent.

**Variant (IMC):** A die is rolled until the first odd number. What is the probability that 2, 4 and 6 have all appeared before it?

Asked at: SIG, IMC.

Difficulty: Medium (main question medium, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Repeated faces do not change anything. Think about the order in which the six faces make their **first** appearance.
2. Is every order of first appearances equally likely?
3. In how many of those orders do the three odd faces come first?
4. **Variants:** This is the mirror image of the main question: evens must fill the first three places in the order of first appearances.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Look at first appearances {#fc-odd-first-charm-s1}

Only the first time each face appears matters. The order of first appearances of the six faces is a uniformly random arrangement of $$\{1,\ldots,6\}$$, by symmetry between the faces.

#### 2. Count the good orders {#fc-odd-first-charm-s2}

The event happens exactly when the three odd faces fill the first three places in this order. There are $$3!$$ ways to arrange the odd faces and $$3!$$ for the even faces:

$$
P=\frac{3!\times3!}{6!}=\frac{36}{720}=\boxed{\frac1{20}}.
$$

A simulation with 200,000 games gives about 0.050.

#### 3. Check by a sequential argument {#fc-odd-first-charm-s3}

The first new face is odd with probability $$\frac36$$; then the next new face is odd with probability $$\frac25$$; then $$\frac14$$. The product is $$\frac36\cdot\frac25\cdot\frac14=\frac1{20}$$.

#### 4. Interpret the result {#fc-odd-first-charm-s4}

Ignoring repeats turns an infinite process into a question about one random ordering. It is the same as asking that, in a shuffled list of three odd and three even cards, the odd cards come first.

#### 5. Variant: evens before the first odd {#fc-odd-first-charm-s5}

By the same first-appearance argument, the three even faces must come first: $$\frac{3!\,3!}{6!}=\boxed{\frac1{20}}$$.

</div>
</div>


<div class="fc-card" id="orb-forecast-challenge" data-title="Orb Forecast Challenge" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 66</span><span class="fc-title">Orb Forecast Challenge</span></div>
<div class="fc-question" markdown="1">

A bag holds 4 orbs: 2 blue and 2 red. You draw them one at a time without replacement. Before each draw, you predict the color of the next orb, and you earn one dollar for each correct prediction. What is the expected value of your winnings under the best strategy?

Assume each remaining orb is equally likely to be drawn next, and you see each orb’s color after it is drawn.

Asked at: Jane Street, Five Rings.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Your prediction does not affect which orb is drawn. What does that imply about choosing each prediction to maximize the chance of being right on that draw alone?
2. Which color should you predict when one color has more orbs remaining? What if the counts are equal?
3. Let $$E(b,r)$$ be the expected future winnings with $$b$$ blue and $$r$$ red orbs left. Write a recursion and evaluate $$E(2,2)$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Find the optimal strategy {#fc-orb-forecast-challenge-s1}

Your prediction has no effect on the draws, so it cannot change any future situation. Each prediction can therefore be chosen to maximize the chance of being correct on that draw alone: **predict the color with more orbs remaining**, and either color when the counts are equal.

With $$b$$ blue and $$r$$ red orbs left, this prediction is correct with probability

$$
\frac{\max(b,r)}{b+r}.
$$

#### 2. Set up the recursion {#fc-orb-forecast-challenge-s2}

Let $$E(b,r)$$ be the expected winnings from the remaining draws under this strategy. Then $$E(0,0)=0$$, and

$$
E(b,r)=\frac{\max(b,r)}{b+r}+\frac b{b+r}E(b-1,r)+\frac r{b+r}E(b,r-1).
$$

#### 3. Evaluate the small cases {#fc-orb-forecast-challenge-s3}

With only one color left, every prediction is correct:

$$
E(1,0)=E(0,1)=1,\qquad E(2,0)=E(0,2)=2.
$$

With one of each,

$$
E(1,1)=\frac12+\frac12E(0,1)+\frac12E(1,0)=\frac12+1=\frac32.
$$

With two of one color and one of the other,

$$
E(2,1)=\frac23+\frac23E(1,1)+\frac13E(2,0)=\frac23+1+\frac23=\frac73,
$$

and $$E(1,2)=\frac73$$ by symmetry.

#### 4. Calculate the answer {#fc-orb-forecast-challenge-s4}

$$
E(2,2)=\frac12+\frac12E(1,2)+\frac12E(2,1)=\frac12+\frac73=\boxed{\frac{17}6\approx2.83}.
$$

#### 5. Interpret the result {#fc-orb-forecast-challenge-s5}

Guessing at random would earn 2 on average, since each prediction is right with probability $$\frac12$$. Tracking the remaining orbs adds $$\frac56$$. The gain comes from the later draws, when the colors left are unbalanced, and especially from the last orb, whose color is always known.

</div>
</div>


<div class="fc-card" id="orbital-reunion" data-title="Orbital Reunion" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 67</span><span class="fc-title">Orbital Reunion</span></div>
<div class="fc-question" markdown="1">

Three planets orbit a star in the same direction and in the same plane. The first completes an orbit every 40 years, the second every 60 years, and the third every 90 years. The three planets are currently in a straight line with the star. After how many years will all three next be aligned with the star again?

Assume circular orbits at constant angular speeds, all three planets start on the same side of the star, and “aligned” means all three are again on one ray from the star.

Asked at: Jane Street.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Measure each planet’s angle in full turns. How many turns has each completed after $$t$$ years?
2. Two planets are together again when their angle difference is a whole number of turns. Find how often planets 1 and 2 meet, and how often planets 2 and 3 meet.
3. All three are aligned when both pairs are together at the same time. Find the smallest such $$t$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Write the positions in turns {#fc-orbital-reunion-s1}

After $$t$$ years, the planets have completed

$$
\frac t{40},\qquad\frac t{60},\qquad\frac t{90}
$$

turns. Only the fractional parts matter for their positions.

#### 2. Find when planets 1 and 2 meet {#fc-orbital-reunion-s2}

Planets 1 and 2 are together when the difference in their turns is a whole number:

$$
\frac t{40}-\frac t{60}=\frac t{120}\in\mathbb Z.
$$

So they meet every 120 years.

#### 3. Find when planets 2 and 3 meet {#fc-orbital-reunion-s3}

Similarly,

$$
\frac t{60}-\frac t{90}=\frac t{180}\in\mathbb Z,
$$

so planets 2 and 3 meet every 180 years.

#### 4. Combine the conditions {#fc-orbital-reunion-s4}

All three are aligned when $$t$$ is a multiple of both 120 and 180. The smallest such $$t$$ is

$$
\operatorname{lcm}(120,180)=\boxed{360\text{ years}}.
$$

Planets 1 and 3 are then also together, since $$\frac{360}{40}-\frac{360}{90}=9-4=5$$ is a whole number.

#### 5. Why the relative-period method matters {#fc-orbital-reunion-s5}

Here the answer equals $$\operatorname{lcm}(40,60,90)=360$$, when every planet is back at its starting point. That is a coincidence of these numbers. Planets can line up **somewhere else** before they all return to the start. For example, with periods of 3 and 5 years, the planets meet every

$$
\frac1{\frac13-\frac15}=7.5\text{ years},
$$

not every 15 years. The reliable method is to compare relative motion, as in Steps 2 to 4.

#### 6. If opposite sides count as aligned {#fc-orbital-reunion-s6}

If “aligned” also allows planets on opposite sides of the star, two planets are aligned when their turn difference is a multiple of $$\frac12$$. That requires $$t$$ to be a multiple of 60 for planets 1 and 2, and of 90 for planets 2 and 3, giving $$\operatorname{lcm}(60,90)=180$$ years.

</div>
</div>


<div class="fc-card" id="ordered-triple-comparison" data-title="Ordered Triple Comparison" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 68</span><span class="fc-title">Ordered Triple Comparison</span></div>
<div class="fc-question" markdown="1">

Two players A and B play a game. Player A randomly chooses 3 distinct integers from 1 to 9 and then arranges them in descending order to form an ordered triple. Player B does the same with 3 distinct integers chosen from 1 to 8. Determine the probability that the ordered triple produced by player A is strictly larger than that produced by player B. Solve this problem by hand.

Assume each player chooses uniformly and independently. Triples are compared **lexicographically**: compare the first entries; if equal, compare the second entries; if those are also equal, compare the third entries. Requiring all three corresponding entries to be strictly larger would be a different problem.

Asked at: Jane Street.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Split the problem into two cases: A’s selection includes 9, or it does not.
2. If A includes 9, what happens when the first entries of the sorted triples are compared?
3. If A excludes 9, both players select from the same set. Use symmetry to compare their winning probabilities.
4. Account for ties before dividing the remaining probability equally between the players.
5. Combine the two cases using the law of total probability.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Understand “A chooses 9” {#fc-ordered-triple-comparison-s1}

“A chooses 9” means that 9 is **one of the three numbers A selects**, not that A selects only 9.

For example, A might select $$\{2,5,9\}$$, producing the descending triple

$$
(9,5,2).
$$

B can select only numbers from 1 through 8, so B’s first entry is at most 8. Under lexicographic comparison, A wins immediately whenever A includes 9, regardless of the other two entries.

#### 2. Calculate the probability that A includes 9 {#fc-ordered-triple-comparison-s2}

A has

$$
\binom93=\frac{9\times8\times7}{3\times2\times1}=84
$$

equally likely selections. We count combinations because selecting the same three numbers in a different order produces the same sorted triple.

To count selections containing 9, fix 9 as one selected number and choose two more from the other eight:

$$
\binom82=\frac{8\times7}{2\times1}=28.
$$

Let $$I$$ be the event that A includes 9. Then

$$
P(I)=\frac{\binom82}{\binom93}=\frac{28}{84}=\frac13.
$$

Equivalently, A selects 3 of 9 numbers symmetrically, so any particular number has probability $$3/9=1/3$$ of being included.

Thus,

$$
P(A>B\mid I)=1,\qquad P(I^c)=\frac23.
$$

#### 3. Consider the case where A excludes 9 {#fc-ordered-triple-comparison-s3}

Conditional on excluding 9, A chooses uniformly from the three-element subsets of $$\{1,\ldots,8\}$$. This is exactly B’s selection distribution. Their choices remain independent.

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

#### 4. Combine the cases using the law of total probability {#fc-ordered-triple-comparison-s4}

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

</div>
</div>


<div class="fc-card" id="painted-cube-puzzles" data-title="Painted Cube Puzzles" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 69</span><span class="fc-title">Painted Cube Puzzles</span></div>
<div class="fc-question" markdown="1">

A large cube has its outer surface painted and is cut into unit cubes. Answer each of the following:

1. A $$3\times3\times3$$ cube is cut into 27 unit cubes. You pick one at random and inspect 5 of its 6 faces, chosen at random; all 5 are unpainted. What is the probability that the cube has exactly one painted face? (Jane Street, Citadel)
2. A random unit cube from a $$3\times3\times3$$ cube is rolled. What is the probability that the top face is painted? (Jane Street)
3. The same question for a $$5\times5\times5$$ cube. (Jane Street, Citadel, SIG)
4. For the $$3\times3\times3$$ cube, given that the rolled cube shows a painted top, what is the probability that it is a corner cube? (Jane Street, Citadel)
5. A $$10\times10\times10$$ cube is dipped in paint. How many unit cubes have at least one painted face? (Citadel)
6. A $$4\times4\times4$$ puzzle cube has stickers on its outer surface. How many small cubes carry at least one sticker? (Citadel)

Assume every unit cube is equally likely to be picked, a roll shows each face with probability $$\frac16$$, and in part 1 each face is equally likely to be the one left unseen.

**Variant (SIG, Five Rings, Hudson River Trading):** A random unit cube is taken from a painted $$10\times10\times10$$ cube. What is the expected number of painted faces on it? Answer the same question for a painted $$10\times20\times30$$ box cut into 6000 unit cubes.

Difficulty: Medium (part 1 medium, part 2 easy, part 3 easy, part 4 medium, part 5 easy, part 6 easy, SIG variant easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Classify:** In an $$n\times n\times n$$ cube, how many unit cubes have 0, 1, 2 or 3 painted faces?
2. **Five clean faces:** Which types can show five unpainted faces, and how likely is that for each? Combine with the prior using Bayes’ theorem.
3. **Rolling:** A random cube with a random top face is a uniformly random unit-cube face. Count painted faces out of all faces.
4. **Corner given painted:** Among the painted faces, what fraction belongs to corner cubes?
5. **Counting painted cubes:** Count the unpainted inner cube and subtract.
6. **Variant:** The painted unit faces add up to the painted surface area. Spread them over all the cubes.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Five clean faces, one painted face | $$\frac12$$ |
| 2. $$3\times3\times3$$, painted top | $$\frac13$$ |
| 3. $$5\times5\times5$$, painted top | $$\frac15$$ |
| 4. Corner given painted top | $$\frac49$$ |
| 5. $$10\times10\times10$$, painted cubes | $$488$$ |
| 6. $$4\times4\times4$$, stickered cubes | $$56$$ |

#### 1. Classify the 3×3×3 cubes {#fc-painted-cube-puzzles-s1}

| Painted faces | Cubes | Painted faces in total |
|---:|---:|---:|
| 0 | 1 | 0 |
| 1 | 6 | 6 |
| 2 | 12 | 24 |
| 3 | 8 | 24 |
| Total | 27 | 54 |

#### 2. Five unpainted faces (Bayes) {#fc-painted-cube-puzzles-s2}

Only the center cube and the six face-center cubes can show five unpainted faces. The center cube always does; a face-center cube does only if its painted face is the unseen one, probability $$\frac16$$:

$$
P(\text{one painted}\mid\text{5 clean})=\frac{\frac6{27}\cdot\frac16}{\frac6{27}\cdot\frac16+\frac1{27}\cdot1}=\boxed{\frac12}.
$$

If you were simply told that the cube has at least five unpainted faces, without a random inspection, the answer would be $$\frac67$$ instead: the observation procedure matters.

#### 3. Rolling: painted top {#fc-painted-cube-puzzles-s3}

Picking a random cube and a random top face picks a uniform unit-cube face. A cube of side $$n$$ has $$6n^2$$ painted faces out of $$6n^3$$:

$$
P(\text{painted top})=\frac1n:\qquad\boxed{\frac13}\text{ for }n=3,\qquad\boxed{\frac15}\text{ for }n=5.
$$

#### 4. Corner given a painted top {#fc-painted-cube-puzzles-s4}

Given a painted top, it is equally likely to be any of the 54 painted faces, 24 of which belong to corners:

$$
P(\text{corner}\mid\text{painted top})=\frac{24}{54}=\boxed{\frac49}.
$$

#### 5. Counting painted cubes {#fc-painted-cube-puzzles-s5}

A unit cube is unpainted exactly when it lies in the inner cube of side $$n-2$$:

$$
10^3-8^3=\boxed{488},\qquad4^3-2^3=\boxed{56}.
$$

Equivalently, $$8+12(n-2)+6(n-2)^2$$ counts corners, edges and face centers directly.

#### 6. Interpret the result {#fc-painted-cube-puzzles-s6}

The same classification table answers every part. Seeing paint is evidence for cubes with more paint (part 4), while seeing clean faces is evidence against paint, but the face-center cubes are so numerous that they still make up half of the posterior (part 1).

#### 7. Variant: expected painted faces {#fc-painted-cube-puzzles-s7}

Every painted square of the surface is a painted face of exactly one unit cube, so by linearity the expected number of painted faces is the surface area divided by the number of cubes:

$$
\frac{6\times10^2}{1000}=\boxed{\frac35},\qquad\frac{2(10\cdot20+20\cdot30+10\cdot30)}{6000}=\frac{2200}{6000}=\boxed{\frac{11}{30}}.
$$

</div>
</div>


<div class="fc-card" id="paradox-puzzle-parade" data-title="Paradox Puzzle Parade" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 70</span><span class="fc-title">Paradox Puzzle Parade</span></div>
<div class="fc-question" markdown="1">

There are 100 statements. Statement 1 says “at most 0 of these statements are true”, statement 2 says “at most 1 of these statements are true”, and so on, up to statement 100, which says “at most 99 of these statements are true”. Which statements are true, and how many?

Assume each statement is either true or false, consistently.

Asked at: Squarepoint Capital.

Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Let $$k$$ be the number of true statements. When is statement $$i$$ true?
2. Count the true statements in terms of $$k$$.
3. Set that count equal to $$k$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. When is statement i true? {#fc-paradox-puzzle-parade-s1}

Statement $$i$$ says “at most $$i-1$$ statements are true”, so it is true exactly when $$k\le i-1$$, that is, $$i\ge k+1$$.

#### 2. Count the true statements {#fc-paradox-puzzle-parade-s2}

The true statements are $$k+1,\ldots,100$$: there are $$100-k$$ of them.

#### 3. Solve for consistency {#fc-paradox-puzzle-parade-s3}

$$
100-k=k\quad\Longrightarrow\quad k=50.
$$

So statements 51 to 100 are true and 1 to 50 are false:

$$
\boxed{50\text{ true statements: numbers 51 to 100}}.
$$

#### 4. Check {#fc-paradox-puzzle-parade-s4}

With 50 true statements, statement 51 (“at most 50”) is true and statement 50 (“at most 49”) is false, as claimed.

</div>
</div>


<div class="fc-card" id="parity-dance" data-title="Parity Dance" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 71</span><span class="fc-title">Parity Dance</span></div>
<div class="fc-question" markdown="1">

Start with the numbers 1 to 50. At each step, remove any two numbers and put back their absolute difference. Continue until one number remains. Is the final number odd or even?

Assume the two numbers can be chosen freely at every step.

Asked at: SIG.

Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Look for a quantity that does not change, or changes predictably, at every step.
2. How does the parity of $$\vert a-b\vert $$ compare with the parity of $$a+b$$?
3. What is the parity of $$1+2+\cdots+50$$?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Find an invariant {#fc-parity-dance-s1}

Replacing $$a$$ and $$b$$ by $$\vert a-b\vert $$ changes the sum of all numbers by $$a+b-\vert a-b\vert =2\min(a,b)$$, an even number. So the **parity of the sum** never changes.

#### 2. Compute the starting parity {#fc-parity-dance-s2}

$$
1+2+\cdots+50=\frac{50\times51}2=1275,
$$

which is odd.

#### 3. State the answer {#fc-parity-dance-s3}

At the end, the sum is the single remaining number, so it has the same parity as 1275:

$$
\boxed{\text{odd}}.
$$

#### 4. Interpret the result {#fc-parity-dance-s4}

The choices at each step change the final value but not its parity. Invariants like this are the standard tool when a process allows many choices but asks about something that cannot depend on them.

</div>
</div>


<div class="fc-card" id="pattern-waiting-times" data-title="Pattern Waiting Times" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 72</span><span class="fc-title">Pattern Waiting Times</span></div>
<div class="fc-question" markdown="1">

A fair six-sided die is rolled repeatedly. On average, how many rolls are needed to see each pattern?

1. Two 6s in a row. (Citadel, Belvedere Trading)
2. A 5 immediately followed by a 6. (Optiver)

Assume rolls are independent, and the count includes the roll that completes the pattern.

**Variant (SIG, Akuna Capital, Worldquant):** A fair coin is flipped repeatedly. You win if HTH appears before HHT; otherwise your companion wins. What is the probability that your companion wins?

**Variant (Goldman Sachs):** A fair coin is flipped until $$n$$ consecutive flips are all heads or all tails. What is the expected number of flips?

**Variant (Akuna Capital):** How many flips of a fair coin are needed on average to see two heads in a row?

**Variant (IMC, Worldquant):** How many flips are needed on average to see three heads in a row?

**Variant (Goldman Sachs):** How many flips are needed on average to see five heads in a row?

**Variant (Two Sigma):** A die is rolled until a chosen pair of numbers appears consecutively, and you are paid the number of rolls. Should you choose 4 then 5 (option 1), 4 then 4 (option 2), or does it not matter (option 3)?

**Variant (IMC):** A coin is flipped until two heads or two tails appear in a row. What is the probability that the number of flips is even?

Difficulty: Medium (part 1 medium, part 2 medium, SIG variant medium, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Define states by your progress: none, or the first symbol of the pattern was just rolled.
2. From the “first symbol just rolled” state, what does each possible roll do? In particular, what happens if the next roll is the first symbol again?
3. Write equations for the expected remaining rolls from each state and solve.
4. **Variant:** Once two heads in a row have appeared, can HTH still come first? Track the states “just saw H” and “just saw HT”.
5. **Variants:** For $$k$$ heads in a row, each extra head doubles the wait plus a little. For “any $$n$$ in a row”, after the first flip every flip either extends or restarts the run.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. 6 then 6 | $$42$$ |
| 2. 5 then 6 | $$36$$ |

Let $$E_0$$ be the expected remaining rolls with no progress, and $$E_1$$ the expected remaining rolls when the first symbol was just rolled.

#### 1. Equations for 6 then 6 {#fc-pattern-waiting-times-s1}

From state 1, a 6 finishes and any other roll sends you back to state 0:

$$
E_0=1+\frac16E_1+\frac56E_0,\qquad E_1=1+\frac56E_0.
$$

#### 2. Solve for 6 then 6 {#fc-pattern-waiting-times-s2}

The first equation gives $$E_0=6+E_1$$, so $$E_0=7+\frac56E_0$$ and

$$
E_0=\boxed{42}.
$$

#### 3. Equations for 5 then 6 {#fc-pattern-waiting-times-s3}

From state 1, a 6 finishes, another 5 keeps you in state 1, and anything else sends you back to state 0:

$$
E_0=1+\frac16E_1+\frac56E_0,\qquad E_1=1+\frac16E_1+\frac46E_0.
$$

#### 4. Solve for 5 then 6 {#fc-pattern-waiting-times-s4}

Again $$E_0=6+E_1$$, so $$E_1=5+\frac56E_1$$, giving $$E_1=30$$ and

$$
E_0=\boxed{36}.
$$

#### 5. Why the waiting times differ {#fc-pattern-waiting-times-s5}

Both patterns have probability $$\frac1{36}$$ on any two consecutive rolls, which suggests 36 for both. Chasing 5-then-6, a failed second roll that shows 5 is itself a fresh start, so progress is never wasted. Chasing 6-then-6, every miss after a 6 sends you back to zero. A pattern that overlaps with itself takes longer to appear: for $$k$$ sixes in a row the wait is $$6+6^2+\cdots+6^k$$.

#### 6. Variant: HTH against HHT {#fc-pattern-waiting-times-s6}

Let $$p$$ be the probability that HHT wins; nothing matters until the first H. From “just saw H”: another H gives HH, after which HHT must come first (more heads keep HH, and the first tail completes HHT). A tail gives HT: then H completes HTH, while T leaves no useful progress, so the race restarts. Hence

$$
p=\frac12\cdot1+\frac12\left(\frac12\cdot0+\frac12p\right)\quad\Longrightarrow\quad p=\boxed{\frac23}.
$$

Chased alone, HHT takes 8 flips on average and HTH takes 10, because HTH overlaps with itself. But a race is decided by how the two patterns overlap with **each other**, not by their separate waiting times: in some races, the pattern with the longer waiting time is the favorite.

#### 7. Variants: runs of heads {#fc-pattern-waiting-times-s7}

**$$k$$ heads in a row.** The same state argument as part 1 gives $$2^{k+1}-2$$: $$\boxed{6}$$ for HH, $$\boxed{14}$$ for HHH, $$\boxed{62}$$ for five heads.

**$$n$$ of the same side.** After the first flip, each flip matches the previous one with probability $$\frac12$$, which is like waiting for $$n-1$$ “matches” in a row: $$1+(2^n-2)=\boxed{2^n-1}$$.

**Die patterns.** 4-then-5 takes 36 rolls on average and 4-then-4 takes 42, as in parts 1 and 2. Since the reward is the number of rolls, choose option $$\boxed{2}$$.

**Even number of flips.** The game ends on flip $$k\ge2$$ with probability $$\left(\frac12\right)^{k-1}$$, so $$P(\text{even})=\frac12+\frac18+\cdots=\boxed{\frac23}$$.

</div>
</div>


<div class="fc-card" id="pigeonhole-guarantees" data-title="Pigeonhole Guarantees" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 73</span><span class="fc-title">Pigeonhole Guarantees</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. What is the smallest number of people that guarantees five of them share a birth month? (Jane Street)
2. What is the smallest number of people that guarantees two of them share a birth month? (Jane Street)
3. A drawer holds 2 black, 4 blue and 5 gray socks. Picking without looking, what is the smallest number of socks that guarantees a matching pair? (Jane Street, Transmarket Group)

Assume the answer must work for every possible outcome, not just on average.

A related note, Sock Pair Puzzle, asks for the probability that two random socks match instead.

**Variant (Akuna Capital):** Each pair of six cities is joined by one of two kinds of transport. Show that some three cities are all joined by the same kind.

Difficulty: Medium (part 1 easy, part 2 easy, part 3 easy, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Sort the people or socks into groups: months or colors. How many groups are there?
2. Find the largest number that can still avoid the condition: how many can each group hold without triggering it?
3. One more than that number forces the condition. This is the pigeonhole principle.
4. **Variants:** Pick one city. By pigeonhole, at least 3 of its 5 links have the same kind. Look at the links among those 3 cities.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Five sharing a month | $$49$$ |
| 2. Two sharing a month | $$13$$ |
| 3. A matching pair of socks | $$4$$ |

#### 1. Reminder: the pigeonhole principle {#fc-pigeonhole-guarantees-s1}

If more than $$g(k-1)$$ items are placed into $$g$$ groups, some group contains at least $$k$$ items. So the smallest number that guarantees $$k$$ in one group is

$$
\boxed{g(k-1)+1}.
$$

#### 2. Five people in one month {#fc-pigeonhole-guarantees-s2}

With 12 months, 48 people can be spread four per month without five sharing. One more forces it:

$$
12\times4+1=\boxed{49}.
$$

#### 3. Two people in one month {#fc-pigeonhole-guarantees-s3}

Twelve people can have different birth months, so 12 is not enough:

$$
12\times1+1=\boxed{13}.
$$

#### 4. A matching pair of socks {#fc-pigeonhole-guarantees-s4}

There are 3 colors. One sock of each color avoids a pair, so 3 is not enough:

$$
3\times1+1=\boxed{4}.
$$

The numbers of socks of each color do not matter, as long as every color has at least two.

#### 5. Interpret the result {#fc-pigeonhole-guarantees-s5}

These are guarantees, not probabilities. Two random people share a birth month fairly often, but only 13 people make it certain. The worst case is always to spread the items as evenly as possible.

#### 6. Variant: three cities {#fc-pigeonhole-guarantees-s6}

City $$A$$ has 5 links, so at least 3 share a kind, say kind 1, to cities $$B$$, $$C$$, $$D$$. If any link among $$B$$, $$C$$, $$D$$ is kind 1, it forms a kind-1 triangle with $$A$$. Otherwise all three links among $$B$$, $$C$$, $$D$$ are kind 2, a kind-2 triangle. Either way, $$\boxed{\text{a one-kind triangle exists}}$$. (Five cities are not enough, so 6 is the smallest number that works.)

</div>
</div>


<div class="fc-card" id="poison-puzzle" data-title="Poison Puzzle" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 74</span><span class="fc-title">Poison Puzzle</span></div>
<div class="fc-question" markdown="1">

A king has 8 barrels of wine, one of which is poisoned. Anyone who drinks any amount from the poisoned barrel dies exactly 1 month later. Three servants are willing to taste the wine. What is the least number of months needed to identify the poisoned barrel?

Assume each servant can taste from any number of barrels at the start, and you learn only who dies.

Asked at: Jane Street, Five Rings, Goldman Sachs, Two Sigma.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. After one month, each servant is either alive or dead. How many different outcomes can three servants produce?
2. Compare that number with the number of barrels.
3. Label the barrels with three-digit binary numbers. How could each digit tell one servant which barrels to taste?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Count the possible outcomes {#fc-poison-puzzle-s1}

After one month, each of the 3 servants is either alive or dead, so there are

$$
2^3=8
$$

possible outcomes. There are also 8 barrels, so one month can be enough if every barrel produces a different outcome.

#### 2. Label the barrels in binary {#fc-poison-puzzle-s2}

Number the barrels 0 to 7 and write each number with three binary digits:

| Barrel | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Binary | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |

#### 3. Assign the barrels to servants {#fc-poison-puzzle-s3}

Servant $$i$$ tastes every barrel whose $$i$$th binary digit is 1. For example, servant 1 tastes barrels 4, 5, 6, and 7, and barrel 5 (binary 101) is tasted by servants 1 and 3.

#### 4. Read the answer after one month {#fc-poison-puzzle-s4}

The servants who die are exactly those whose digit is 1 in the poisoned barrel’s number. For example, if servants 1 and 3 die, the binary number is 101, so barrel 5 is poisoned. If nobody dies, barrel 0 is poisoned.

Different barrels have different binary labels, so each barrel produces a different pattern of deaths. Therefore, the least number of months is

$$
\boxed{1}.
$$

No test can give an answer in less than a month, because no information arrives until the poison acts.

#### 5. Interpret the result {#fc-poison-puzzle-s5}

Each servant provides one yes-or-no answer, one binary digit. Three digits distinguish $$2^3=8$$ barrels, so the test is perfectly efficient. With 2 months available, each servant could die in month 1, die in month 2, or survive, which distinguishes $$3^3=27$$ barrels.

</div>
</div>


<div class="fc-card" id="random-ant-trek" data-title="Random Ant Trek" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 75</span><span class="fc-title">Random Ant Trek</span></div>
<div class="fc-question" markdown="1">

An ant walks along the edges of a cube, choosing one of the three edges at its current corner uniformly at random at every step. Answer each of the following:

1. Starting at a corner, what is the expected number of steps to reach the opposite corner? (Worldquant)
2. What is the expected number of steps to return to the starting corner? (Worldquant)

Assume steps are independent.

Difficulty: Medium (part 1 medium, part 2 medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Distance states:** Group corners by their distance (0 to 3 edges) from the start. From each distance, where can one step take you?
2. **To the opposite corner:** Write equations for the expected steps from distances 0, 1 and 2.
3. **Return time:** For a random walk on a regular graph, the long-run time spent at each corner is equal. The expected return time is the reciprocal of that fraction.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. To the opposite corner | $$10$$ |
| 2. Back to the start | $$8$$ |

#### 1. Distance equations {#fc-random-ant-trek-s1}

Let $$E_k$$ be the expected steps to the opposite corner from distance $$k$$. From 0 every step goes to distance 1; from 1, one edge goes back and two go forward; from 2, two edges go back and one finishes:

$$
E_0=1+E_1,\qquad E_1=1+\tfrac13E_0+\tfrac23E_2,\qquad E_2=1+\tfrac23E_1.
$$

#### 2. Solve part 1 {#fc-random-ant-trek-s2}

Substituting gives $$E_1=9$$, $$E_2=7$$ and $$E_0=\boxed{10}$$.

#### 3. Solve part 2 {#fc-random-ant-trek-s3}

The cube’s graph is regular, so in the long run the ant spends a fraction $$\frac18$$ of its steps at each corner. The expected return time to a corner is the reciprocal: $$\boxed{8}$$.

#### 4. Interpret the result {#fc-random-ant-trek-s4}

Reaching the far corner takes longer than returning home, because the walk keeps drifting back toward the middle distances, while returning benefits from the start being one of only eight equally visited corners.

</div>
</div>


<div class="fc-card" id="regression-sum-magic" data-title="Regression Sum Magic" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 76</span><span class="fc-title">Regression Sum Magic</span></div>
<div class="fc-question" markdown="1">

Random variables $$X$$ and $$Y$$ have $$\mathbb E[X]=6$$, $$\operatorname{Var}(X)=2$$, $$\mathbb E[Y]=8$$, $$\operatorname{Var}(Y)=10$$ and $$\operatorname{Cov}(X,Y)=0$$. Fit the simple linear regression $$Y=aX+b$$ by least squares. Find $$a+b$$.

Assume the population (theoretical) least-squares line, which minimizes $$\mathbb E[(Y-aX-b)^2]$$.

**Variant (Squarepoint Capital):** Fit $$y=\beta_0+\beta_1x$$ by least squares to $$(-2,0),(-1,0),(0,1),(1,1),(2,3)$$. What is $$\beta_0+\beta_1$$, and what is the usual unbiased estimate of the error variance $$\sigma^2$$? (Two Squarepoint questions ask for these.)

**Variant (Belvedere Trading):** Find the least-squares line through $$(0,4)$$, $$(2,4)$$ and $$(2,6)$$.

Asked at: Optiver, Squarepoint Capital, Belvedere Trading.
Difficulty: Medium (main question easy, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Recall the formulas for the least-squares slope and intercept in terms of means, variance and covariance.
2. What is the slope when the covariance is zero?
3. The fitted line always passes through the point of means. Use this to find $$b$$.
4. **Variants:** Use $$\beta_1=\frac{\sum(x-\bar x)(y-\bar y)}{\sum(x-\bar x)^2}$$ and $$\beta_0=\bar y-\beta_1\bar x$$. The unbiased error variance divides the residual sum of squares by $$n-2$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Reminder: the least-squares line {#fc-regression-sum-magic-s1}

Minimizing $$\mathbb E[(Y-aX-b)^2]$$ gives

$$
\boxed{a=\frac{\operatorname{Cov}(X,Y)}{\operatorname{Var}(X)},\qquad b=\mathbb E[Y]-a\,\mathbb E[X]}.
$$

#### 2. Compute the slope {#fc-regression-sum-magic-s2}

$$
a=\frac02=0.
$$

#### 3. Compute the intercept {#fc-regression-sum-magic-s3}

$$
b=8-0\times6=8.
$$

#### 4. State the answer {#fc-regression-sum-magic-s4}

$$
a+b=\boxed{8}.
$$

#### 5. Interpret the result {#fc-regression-sum-magic-s5}

With zero covariance, $$X$$ carries no linear information about $$Y$$, so the best linear prediction of $$Y$$ is just its mean, 8. The variances of $$X$$ and $$Y$$ do not enter the answer at all; they are there to distract.

#### 6. Variants: fitting lines to data {#fc-regression-sum-magic-s6}

**Five points.** $$\bar x=0$$, $$\bar y=1$$, $$\sum x(y-\bar y)=7$$ and $$\sum x^2=10$$, so $$\beta_1=0.7$$ and $$\beta_0=1$$: $$\beta_0+\beta_1=\boxed{1.7}$$. The residuals $$0.4,-0.3,0,-0.7,0.6$$ have squares adding to 1.1, so $$\hat\sigma^2=\frac{1.1}{5-2}=\boxed{\frac{11}{30}}\approx0.37$$.

**Three points.** $$\bar x=\frac43$$, $$\bar y=\frac{14}3$$, slope $$\frac{4/3}{8/3}=\frac12$$, intercept $$\frac{14}3-\frac12\cdot\frac43=4$$: $$\boxed{y=4+\frac x2}$$. The line passes through $$(0,4)$$ and the midpoint $$(2,5)$$ of the two points at $$x=2$$, as it must.

</div>
</div>


<div class="fc-card" id="rejection-sampling-tricks" data-title="Rejection Sampling Tricks" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 77</span><span class="fc-title">Rejection Sampling Tricks</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. Using two standard six-sided dice, how can you generate one of 15 equally likely outcomes? (Jane Street)
2. Using only a fair six-sided die, generate a uniform integer from 1 to 10 by turning rolls into binary digits, accepting the number if it is in range and otherwise repeating. Why is every outcome equally likely, and how many rolls does it take on average? (Jane Street)
3. To simulate an event of probability $$\frac13$$, toss a fair coin twice: HH means the event happens, HT or TH means it does not, and TT means start over. What is the expected number of tosses? (Optiver, Akuna Capital, Goldman Sachs, Worldquant)

Assume all rolls and tosses are independent, and you may repeat as often as needed.

**Variant (Akuna Capital):** Using only fair coin flips, how can you simulate an event with probability $$\frac25$$?

**Variant (Akuna Capital):** How can you generate a uniformly random point inside an equilateral triangle without rejection sampling?

**Variant (Squarepoint Capital):** Numbers 1 to 100 arrive one at a time in random order. After each one, a stored value $$X$$ must be uniformly distributed over the numbers seen so far. Give an algorithm and prove it works.

Difficulty: Medium (part 1 medium, part 2 medium, part 3 easy, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Rejection:** Generate a uniform choice from a convenient larger set, keep it only if it falls in a set whose size is a multiple of what you need, and otherwise start again.
2. **Uniformity:** Given acceptance, every accepted value has the same probability. Why?
3. **Bits from a die:** Which property of a roll is a fair 0 or 1? How many bits cover 10 values?
4. **Cost:** The number of attempts is geometric. Multiply its mean by the cost of one attempt.
5. **Variants:** For $$\frac25$$, find a uniform choice among a set whose size is a multiple of 5. For the triangle, start from a parallelogram. For the stream, decide whether the $$n$$th number replaces the stored one.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Method | Expected cost |
|---|---|---:|
| 1. 15 outcomes from two dice | accept 30 of 36 outcomes | $$\frac65$$ attempts |
| 2. 1 to 10 from parity bits | accept 10 of 16 values | $$6.4$$ rolls |
| 3. Probability $$\frac13$$ from coins | accept 3 of 4 outcomes | $$\frac83$$ tosses |

#### 1. Why rejection sampling is exact {#fc-rejection-sampling-tricks-s1}

Each attempt produces a uniform outcome from a set $$S$$. Keep it if it is in a subset $$A$$, otherwise retry. Given acceptance, each element of $$A$$ has probability $$\frac{1/\vert S\vert }{\vert A\vert /\vert S\vert }=\frac1{\vert A\vert }$$, so the result is uniform on $$A$$, however many attempts it takes. The number of attempts is geometric with mean $$\frac{\vert S\vert }{\vert A\vert }$$.

#### 2. Fifteen outcomes from two dice {#fc-rejection-sampling-tricks-s2}

Number the 36 ordered outcomes $$1,\ldots,36$$. If the number $$m\le30$$, output $$((m-1)\bmod15)+1$$; each output then comes from exactly 2 of the 30 accepted numbers. Otherwise roll again. An attempt succeeds with probability $$\frac56$$, so it takes $$\frac65$$ attempts on average. (Alternatively, one die gives a uniform choice of 3 by its value mod 3, and the other, rerolled on a 6, gives a uniform choice of 5.)

#### 3. One to ten from parity bits {#fc-rejection-sampling-tricks-s3}

Each roll is odd or even with probability $$\frac12$$, which is one fair bit. Four bits give a uniform number $$B$$ from 0 to 15. Output $$B+1$$ if $$B\le9$$, otherwise start again. Each attempt uses 4 rolls and succeeds with probability $$\frac{10}{16}$$:

$$
\mathbb E[\text{rolls}]=4\times\frac{16}{10}=\boxed{6.4}.
$$

A more efficient method uses one roll for a single bit and a second roll, repeated on a 6, for a value 1 to 5, which averages only 2.2 rolls.

#### 4. Probability one third from a coin {#fc-rejection-sampling-tricks-s4}

Two tosses decide unless they show TT, so a round succeeds with probability $$\frac34$$, and given success, HH has probability $$\frac13$$:

$$
\mathbb E[\text{tosses}]=2\times\frac43=\boxed{\frac83}.
$$

#### 5. Interpret the result {#fc-rejection-sampling-tricks-s5}

Rejection sampling buys exact probabilities with extra randomness. The waste is the rejected fraction, so good methods accept as large a share of each attempt as possible, and use as much of each roll’s information as possible.

#### 6. Variants: three more sampling tricks {#fc-rejection-sampling-tricks-s6}

**Probability $$\frac25$$.** Flip 3 coins for 8 equally likely outcomes. Call 2 of them “yes”, 3 “no”, and flip again on the other 3. Given a decision, $$P(\text{yes})=\frac25$$.

**Point in a triangle.** With vertices $$A$$, $$B$$, $$C$$, draw $$u,v$$ uniform on $$(0,1)$$. If $$u+v>1$$, replace them by $$1-u$$ and $$1-v$$; this folds the parallelogram onto the triangle, keeping the density uniform. Output $$A+u(B-A)+v(C-A)$$.

**Reservoir sampling.** Store the first number. When the $$n$$th number arrives, replace the stored value with probability $$\frac1n$$. By induction, before step $$n$$ each earlier number is stored with probability $$\frac1{n-1}$$; it survives step $$n$$ with probability $$1-\frac1n$$, giving $$\frac1{n-1}\cdot\frac{n-1}n=\frac1n$$, and the new number is stored with probability $$\frac1n$$ too.

</div>
</div>


<div class="fc-card" id="remainder-riddles" data-title="Remainder Riddles" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 78</span><span class="fc-title">Remainder Riddles</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. Find the smallest positive integer that leaves remainder $$n$$ when divided by $$n+1$$, for every $$n$$ from 1 to 9. (Two Sigma)
2. Find the remainder of $$11^{2360}$$ divided by 50. (Belvedere Trading)
3. Find $$15^{2021}\bmod17$$. (Belvedere Trading)
4. For how many integers $$100\le k\le400$$ is $$k^k$$ a perfect square? (Worldquant)
5. The integers $$a$$, $$a+k$$ and $$a+2k$$ have a prime product. Find $$a^2+k^2$$. (Belvedere Trading)
6. Find the smallest positive integer ending in 4 such that moving the 4 to the front multiplies the number by 4. (Worldquant)

Assume in part 5 that $$k>0$$, so the three integers increase.

Difficulty: Medium (part 1 easy, part 2 medium, part 3 medium, part 4 medium, part 5 medium, part 6 medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Remainder $$n$$ mod $$n+1$$:** that means the number plus 1 is divisible by every $$n+1$$.
2. **Powers mod $$m$$:** find a small power that equals 1 modulo $$m$$, then reduce the exponent.
3. **Perfect squares:** $$k^k$$ is a square if $$k$$ is even, or if $$k$$ itself is a square.
4. **Prime product:** two of the three factors must be $$\pm1$$. **Moving digits:** write the number as $$10m+4$$ and set up the equation.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Remainders | $$2519$$ |
| 2. $$11^{2360}\bmod50$$ | $$1$$ |
| 3. $$15^{2021}\bmod17$$ | $$2$$ |
| 4. Square $$k^k$$ | $$156$$ |
| 5. $$a^2+k^2$$ | $$13$$ |
| 6. Ending in 4 | $$102564$$ |

#### 1. Remainders {#fc-remainder-riddles-s1}

The number plus 1 is divisible by 2 to 10, so it is a multiple of $$\operatorname{lcm}(2,\ldots,10)=2520$$: the answer is $$\boxed{2519}$$.

#### 2. A power mod 50 {#fc-remainder-riddles-s2}

$$11^5=161051\equiv1\pmod{50}$$, and $$2360$$ is a multiple of 5, so $$11^{2360}\equiv\boxed{1}$$.

#### 3. A power mod 17 {#fc-remainder-riddles-s3}

$$15\equiv-2$$, and $$2^8\equiv1\pmod{17}$$. Since $$2021=8\cdot252+5$$, $$15^{2021}\equiv-2^5=-32\equiv\boxed{2}$$.

#### 4. Square powers {#fc-remainder-riddles-s4}

$$k^k$$ is a square when $$k$$ is even (151 values from 100 to 400) or when $$k$$ is an odd square ($$121,169,225,289,361$$): $$\boxed{156}$$.

#### 5. A prime product {#fc-remainder-riddles-s5}

For a prime product, two factors are $$\pm1$$ and the product is positive. With $$k>0$$, the only option is $$-3,-1,1$$, so $$a=-3$$, $$k=2$$ and $$a^2+k^2=\boxed{13}$$. (If $$k<0$$ were allowed, $$1,-1,-3$$ would give 5.)

#### 6. Moving the last digit {#fc-remainder-riddles-s6}

For a number $$10m+4$$ where $$m$$ has $$d$$ digits, moving the 4 to the front gives $$4\cdot10^d+m=4(10m+4)$$, so $$m=\frac{4\cdot10^d-16}{39}$$. The smallest $$d$$ that makes this an integer is $$d=5$$, giving $$m=10256$$ and the number $$\boxed{102564}$$; indeed $$410256=4\times102564$$.

</div>
</div>


<div class="fc-card" id="reroll-or-keep" data-title="Reroll Or Keep" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 79</span><span class="fc-title">Reroll Or Keep</span></div>
<div class="fc-question" markdown="1">

In each game you see a roll and then decide whether to keep it or roll again. Find the expected payout under the best strategy:

1. A six-sided die pays its value. You may reroll once, and must keep the second result. (Jane Street, Citadel, Optiver, SIG, Akuna Capital, Belvedere Trading, DRW, Goldman Sachs, Hudson River Trading, Transmarket Group)
2. As in part 1, but you may reroll up to twice; a third roll, if taken, must be kept. (Optiver, SIG, Akuna Capital, Belvedere Trading, DRW, Goldman Sachs, Hudson River Trading, Transmarket Group)
3. A 100-sided die pays its value. You may pay 1 to reroll once and must keep the second result. (Jane Street)
4. A six-sided die pays the face value if it is odd and double the face value if it is even. You may reroll once. (Citadel)
5. Two six-sided dice pay the product of their values. You may pay 4 to reroll both once. (Citadel)
6. An 8-sided die pays its value. You may instead roll a 12-sided die once and take that. (Optiver)

Assume fair dice, independent rolls, and payouts net of any reroll cost.

Difficulty: Medium (part 1 easy, part 2 medium, part 3 medium, part 4 medium, part 5 medium, part 6 easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Work backward:** A roll you must keep is worth its plain average. Subtract any cost to get the value of continuing.
2. **Keep or reroll:** Keep the current result exactly when it is higher than the value of continuing.
3. **Several rerolls:** With two rerolls left, continuing is worth the value of the one-reroll game, so repeat the step.
4. **Unusual payoffs:** For doubled evens or products, list the possible payouts and their average first.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Rule | Value |
|---|---|---:|
| 1. One reroll, six-sided | keep 4 or more | $$\frac{17}4=4.25$$ |
| 2. Two rerolls, six-sided | keep 5 or more first, then 4 or more | $$\frac{14}3\approx4.67$$ |
| 3. One paid reroll, 100-sided | keep 50 or more | $$\frac{12501}{200}=62.505$$ |
| 4. Doubled evens | keep 8 or 12 | $$7$$ |
| 5. Products, reroll costs 4 | keep 9 or more | $$\frac{125}9\approx13.89$$ |
| 6. 8-sided or 12-sided | keep 7 or 8 | $$\frac{27}4=6.75$$ |

#### 1. The general rule {#fc-reroll-or-keep-s1}

If continuing is worth $$C$$ (the average of what you would get, minus any cost), the best decision after seeing $$x$$ is to keep $$x$$ when $$x>C$$. So the value of a stage is the average of $$\max(x,C)$$ over the possible results $$x$$.

#### 2. Six-sided die with one reroll {#fc-reroll-or-keep-s2}

A forced roll is worth 3.5, so keep 4, 5 or 6:

$$
V_1=\frac{4+5+6}6+\frac36\times3.5=\boxed{\frac{17}4}.
$$

#### 3. Six-sided die with two rerolls {#fc-reroll-or-keep-s3}

Now continuing is worth $$V_1=4.25$$, so keep only 5 or 6 on the first roll:

$$
V_2=\frac{5+6}6+\frac46\times\frac{17}4=\boxed{\frac{14}3}.
$$

#### 4. 100-sided die with a paid reroll {#fc-reroll-or-keep-s4}

A reroll is worth $$50.5-1=49.5$$, so keep 50 or more:

$$
V=\frac{50+51+\cdots+100}{100}+\frac{49}{100}\times49.5=\frac{3825+2425.5}{100}=\boxed{62.505}.
$$

#### 5. Doubled evens {#fc-reroll-or-keep-s5}

The payouts for faces 1 to 6 are $$1,4,3,8,5,12$$, with average 5.5. Keep only 8 or 12:

$$
V=\frac{8+12}6+\frac46\times5.5=\boxed{7}.
$$

#### 6. Product of two dice with a paid reroll {#fc-reroll-or-keep-s6}

The product averages $$3.5^2=12.25$$, so a reroll is worth $$8.25$$, and you keep products of 9 or more. The 16 products of 8 or less add up to 73, out of a total of 441 for all 36 outcomes:

$$
V=\frac{441-73}{36}+\frac{16}{36}\times8.25=\boxed{\frac{125}9}.
$$

With unlimited paid rerolls, the best rule would keep 11 or more, worth $$\frac{263}{17}\approx15.47$$.

#### 7. Switching dice {#fc-reroll-or-keep-s7}

A 12-sided die averages 6.5, so keep the 8-sided result only if it is 7 or 8:

$$
V=\frac{7+8}8+\frac68\times6.5=\boxed{\frac{27}4}.
$$

#### 8. Interpret the result {#fc-reroll-or-keep-s8}

Every part is the same comparison: what you hold against what you expect from continuing, after costs. Each extra option raises the value by less than the one before (3.5, 4.25, 4.67) and raises the bar for keeping. With unlimited rerolls the continuation value depends on the strategy itself, as in Optimal Die Strategy.

</div>
</div>


<div class="fc-card" id="ring-roulette" data-title="Ring Roulette" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 80</span><span class="fc-title">Ring Roulette</span></div>
<div class="fc-question" markdown="1">

A dartboard consists of circles of radius 1, 2 and 3, and darts land uniformly on the board. Answer each of the following:

1. What is the probability that a dart lands in the middle ring, between radius 1 and 2? (Belvedere Trading)
2. Three darts are thrown. What is the probability that each lands in a different region? (IMC)
3. A point is chosen uniformly in the unit disk. What is its expected distance from the center? (Five Rings)

Assume darts are independent and every dart hits the board.

Difficulty: Medium (part 1 easy, part 2 medium, part 3 medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Areas:** With a uniform dart, a region’s probability is its share of the area. What are the areas of the three regions?
2. **Different regions:** Count the orders in which three darts can occupy the three regions.
3. **Distance:** The chance of being within distance $$r$$ of the center is $$r^2$$. Find the density of the distance and its mean.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Middle ring | $$\frac13$$ |
| 2. Three different regions | $$\frac{10}{81}$$ |
| 3. Expected distance | $$\frac23$$ |

#### 1. Region probabilities {#fc-ring-roulette-s1}

The regions have areas in the ratio $$1:3:5$$ (that is, $$\pi$$, $$4\pi-\pi$$ and $$9\pi-4\pi$$), so their probabilities are $$\frac19$$, $$\frac39$$ and $$\frac59$$. The middle ring has probability $$\boxed{\frac13}$$.

#### 2. Three different regions {#fc-ring-roulette-s2}

Assign the three darts to the three regions in any of $$3!$$ orders:

$$
P=6\cdot\frac19\cdot\frac39\cdot\frac59=\frac{90}{729}=\boxed{\frac{10}{81}}.
$$

#### 3. Expected distance {#fc-ring-roulette-s3}

The distance $$R$$ satisfies $$P(R\le r)=r^2$$, so its density is $$2r$$ and

$$
\mathbb E[R]=\int_0^1r\cdot2r\,dr=\boxed{\frac23}.
$$

#### 4. Interpret the result {#fc-ring-roulette-s4}

Uniform points in a disk are pulled toward the rim, because outer rings have more area. That is why the expected distance is $$\frac23$$ rather than $$\frac12$$, and why the outer ring alone gets more than half the darts.

</div>
</div>


<div class="fc-card" id="roadside-roulette" data-title="Roadside Roulette" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 81</span><span class="fc-title">Roadside Roulette</span></div>
<div class="fc-question" markdown="1">

Sitting beside a road, you note that on average 1 car passes every 20 minutes. What is the probability that exactly one car passes during a given 5-minute interval?

Assume cars arrive independently at a constant average rate, so the number of cars in any interval follows a Poisson distribution.

**Variant (Two Sigma):** Clients arrive at two companies as independent Poisson processes with rates 6 and 10. Each client leaves excellent feedback with probability $$\frac16$$ and $$\frac15$$ respectively, and those clients receive a thank-you card. What is the expected time between thank-you cards?

**Variant (Five Rings):** An atom decays at an average rate of 1 event per second. The probability that it survives the next 3 seconds is $$e^a$$. Find $$a$$.

Asked at: Jane Street, Two Sigma, Five Rings.
Difficulty: Medium (main question easy, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Convert the rate to the expected number of cars in a 5-minute interval.
2. Write the Poisson probability of exactly $$k$$ arrivals when the mean is $$\mu$$.
3. Substitute $$k=1$$ and your value of $$\mu$$.
4. **Variants:** Thinning a Poisson process keeps it Poisson with a reduced rate, and independent Poisson processes add. The time to the first event is exponential.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Find the mean number of cars {#fc-roadside-roulette-s1}

One car per 20 minutes is a rate of $$\frac1{20}$$ cars per minute. In 5 minutes, the expected number of cars is

$$
\mu=5\times\frac1{20}=\frac14.
$$

#### 2. Reminder: the Poisson distribution {#fc-roadside-roulette-s2}

If arrivals occur independently at a constant rate, the number $$N$$ in an interval with mean $$\mu$$ satisfies

$$
\boxed{P(N=k)=\frac{\mu^ke^{-\mu}}{k!}},\qquad k=0,1,2,\ldots
$$

#### 3. Calculate the probability {#fc-roadside-roulette-s3}

$$
P(N=1)=\frac14e^{-1/4}=\boxed{\frac1{4e^{1/4}}\approx19.47\%}.
$$

#### 4. Compare with the other outcomes {#fc-roadside-roulette-s4}

$$
P(N=0)=e^{-1/4}\approx77.88\%,\qquad P(N\ge2)=1-e^{-1/4}\left(1+\frac14\right)\approx2.65\%.
$$

The three probabilities add to 1.

#### 5. Why the answer is not 1/4 {#fc-roadside-roulette-s5}

The expected number of cars is $$\frac14$$, but that is not the probability of exactly one car. The expectation also counts the small chance of two or more cars, so $$P(N=1)$$ is a little smaller than $$\frac14$$. For a rare event in a short interval, $$P(N=1)\approx\mu$$ is a good approximation, and the exact Poisson formula refines it.

#### 6. Variants: thinning and waiting times {#fc-roadside-roulette-s6}

**Thank-you cards.** The card-earning clients form Poisson processes with rates $$6\cdot\frac16=1$$ and $$10\cdot\frac15=2$$; together they have rate 3, so the expected gap is $$\boxed{\frac13}$$.

**Decay.** No event in 3 seconds at rate 1 has probability $$e^{-3}$$, so $$a=\boxed{-3}$$.

</div>
</div>


<div class="fc-card" id="royal-race-earnings" data-title="Royal Race Earnings" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 82</span><span class="fc-title">Royal Race Earnings</span></div>
<div class="fc-question" markdown="1">

Eve shuffles a standard 52-card deck. She wins 100 if the last queen in the deck comes before the last king. Her friend Jenny looks through the deck and tells Eve that exactly two queens come before the first king. Given this information, what are Eve’s expected winnings?

Assume a uniformly random shuffle, and that Jenny’s statement is true and is the only information Eve has.

Asked at: Citadel, SIG.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Only the relative order of the 4 queens and 4 kings matters. Write it as a sequence of 8 letters Q and K.
2. Restate “the last queen comes before the last king” in terms of the last letter of this sequence.
3. Jenny’s information fixes the first three letters. What are they, and what remains random?
4. Find the probability that the last of the remaining letters is a K.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Reduce to queens and kings {#fc-royal-race-earnings-s1}

The other 44 cards do not affect the question. The relative order of the 4 queens and 4 kings is a uniformly random arrangement of the letters QQQQKKKK.

#### 2. Restate the winning condition {#fc-royal-race-earnings-s2}

The last queen comes before the last king exactly when the last of the 8 letters is a K.

#### 3. Use Jenny’s information {#fc-royal-race-earnings-s3}

“Exactly two queens before the first king” means the sequence starts with Q, Q, K. Given this, the remaining 5 letters are 2 Qs and 3 Ks in a uniformly random order.

#### 4. Calculate the probability and expected winnings {#fc-royal-race-earnings-s4}

The last of those 5 letters is a K with probability $$\frac35$$:

$$
\mathbb E[\text{winnings}]=100\times\frac35=\boxed{60}.
$$

#### 5. Compare with no information {#fc-royal-race-earnings-s5}

Without Jenny’s hint, the last of the 8 letters is equally likely to be Q or K, so Eve would expect 50. Learning that two queens appeared early means more kings are left for the end, which helps Eve.

</div>
</div>


<div class="fc-card" id="scissor-showdown" data-title="Scissor Showdown" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 83</span><span class="fc-title">Scissor Showdown</span></div>
<div class="fc-question" markdown="1">

You play rock, paper, scissors against an opponent who cannot choose rock. Each win earns you one dollar, each loss costs you one dollar, and a tie changes nothing. With optimal play by both sides, what is your expected gain per round?

Assume both players may use mixed (randomized) strategies, and the opponent plays optimally to minimize your gain. Rock beats scissors, scissors beat paper, and paper beats rock.

Asked at: Jane Street.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Write your payoff table: your three choices against the opponent’s two choices, paper and scissors.
2. Compare your paper with your scissors against each opponent choice. Is one of them always at least as good?
3. After removing the dominated choice, mix rock and scissors so that your expected gain is the same whichever choice the opponent makes.
4. Check that the opponent cannot do better by finding their own equalizing mix.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

The value of the game is

$$
\boxed{\frac13\text{ per round}},
$$

with you playing rock $$\frac13$$ and scissors $$\frac23$$ (never paper), and the opponent playing paper $$\frac13$$ and scissors $$\frac23$$.

#### 1. Write the payoff table {#fc-scissor-showdown-s1}

Your gain for each pair of choices:

| You \ Opponent | Paper | Scissors |
|---|---:|---:|
| Rock | $$-1$$ | $$+1$$ |
| Paper | $$0$$ | $$-1$$ |
| Scissors | $$+1$$ | $$0$$ |

#### 2. Remove the dominated choice {#fc-scissor-showdown-s2}

Against paper, scissors gives $$+1$$ and paper gives $$0$$. Against scissors, scissors gives $$0$$ and paper gives $$-1$$. Scissors is better than paper in both cases, so you should **never play paper**.

#### 3. Find your equalizing mix {#fc-scissor-showdown-s3}

Play rock with probability $$q$$ and scissors with probability $$1-q$$. Your expected gain is

$$
\begin{aligned}
\text{against paper:}&\quad -q+(1-q)=1-2q,\\
\text{against scissors:}&\quad q.
\end{aligned}
$$

Setting them equal gives $$1-2q=q$$, so $$q=\frac13$$. You then gain $$\frac13$$ whatever the opponent does.

#### 4. Check the opponent’s best response {#fc-scissor-showdown-s4}

Let the opponent play paper with probability $$p$$. Your gain from each choice is

$$
\text{rock: }1-2p,\qquad\text{paper: }p-1,\qquad\text{scissors: }p.
$$

The opponent wants to minimize your best option, $$\max(1-2p,\,p)$$. The two lines cross at $$p=\frac13$$, where both equal $$\frac13$$. Any other $$p$$ lets you gain more than $$\frac13$$. So the opponent can hold you to $$\frac13$$ and no less, and the value of the game is $$\frac13$$.

#### 5. Interpret the result {#fc-scissor-showdown-s5}

Losing one option hurts the opponent: in standard rock, paper, scissors the value is 0. Without rock, their paper can be punished by your scissors and their scissors by your rock, and the best they can do is concede one dollar every three rounds on average.

</div>
</div>


<div class="fc-card" id="speedy-trio-quest" data-title="Speedy Trio Quest" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 84</span><span class="fc-title">Speedy Trio Quest</span></div>
<div class="fc-question" markdown="1">

There are 25 horses, each with a different constant speed. A race can include at most 5 horses, and it shows only their finishing order, not their times. What is the fewest number of races needed to determine the 3 fastest horses, in order?

Assume speeds never change, so a faster horse always beats a slower one.

Asked at: Jane Street, Goldman Sachs, Transmarket Group.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Every horse must race at least once. How many races does that take?
2. After those races, how can you find the fastest horse with one more race?
3. Use the results to eliminate horses that cannot be in the top 3. A horse is eliminated if at least three horses are known to be faster than it.
4. How many candidates remain for second and third place? Can one more race settle them?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Race in groups {#fc-speedy-trio-quest-s1}

Split the horses into 5 groups of 5 and race each group: 5 races. Label the groups A to E, and label horses within each group by finishing position, so A1 beat A2, and so on.

#### 2. Race the group winners {#fc-speedy-trio-quest-s2}

Race A1, B1, C1, D1, E1: race 6. Relabel the groups so that the winners finish in the order A1, B1, C1, D1, E1. Then A1 is the fastest of all 25 horses, because it beat every other group winner, and each of them beat the rest of their group.

#### 3. Eliminate horses that cannot be in the top 3 {#fc-speedy-trio-quest-s3}

A horse cannot be in the top 3 if at least three horses are known to be faster:

- Groups D and E: D1 is beaten by C1, B1, and A1, so every horse in D and E is out.
- Group C: C1 can still be third, but C2 is beaten by C1, B1, A1, so C2 onward are out.
- Group B: B1 and B2 can still be second or third, but B3 is out.
- Group A: A2 and A3 can still be second or third, but A4 is out.

The candidates for second and third place are

$$
A2,\ A3,\ B1,\ B2,\ C1.
$$

#### 4. Race the candidates {#fc-speedy-trio-quest-s4}

These are exactly 5 horses, so one race settles them: race 7. The top two in this race are the second and third fastest overall. The total is

$$
\boxed{7\text{ races}}.
$$

#### 5. Why fewer races are not enough {#fc-speedy-trio-quest-s5}

Five races are needed just to race every horse once, since an unraced horse could be the fastest. After any 5 races that cover all horses, the fastest could be any of the 5 heat winners, so a 6th race is needed to compare them. After 6 races, the candidates for second and third place still include horses that have never met each other, such as A2 and B1 in the plan above. A careful case analysis shows that this remains true for every 6-race plan, so 7 is the minimum.

</div>
</div>


<div class="fc-card" id="square-lightbulb-game" data-title="Square Lightbulb Game" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 85</span><span class="fc-title">Square Lightbulb Game</span></div>
<div class="fc-question" markdown="1">

Four lightbulbs sit at the corners A, B, C, D of a square, and all start on. A player walks around the square clockwise, A to B to C to D to A, and so on, starting at A. On each step, if the bulb being left is on, the player toggles the bulb at the next corner; if it is off, nothing changes. After 4 steps the bulbs are A on, B off, C on, D off. What is the configuration after the 1000th step? Solve it by hand.

Assume step 1 moves from A to B.

Asked at: Optiver.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Write “on” as 1 and “off” as 0. Toggling the next bulb when the current one is on is the same as replacing the next bulb by its sum with the current one, mod 2.
2. Group the steps into laps of 4 steps. The configuration after each lap is a fixed function of the configuration before it.
3. Track the configuration lap by lap until it returns to all on.
4. 1000 steps is 250 laps. Reduce 250 modulo the cycle length.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Rewrite the rule {#fc-square-lightbulb-game-s1}

With 1 for on and 0 for off, a step from corner $$X$$ to the next corner $$Y$$ does

$$
Y\leftarrow Y+X\pmod 2.
$$

If $$X=0$$ nothing changes, and if $$X=1$$ the bulb $$Y$$ flips.

#### 2. Work lap by lap {#fc-square-lightbulb-game-s2}

One lap is 4 steps, updating B, C, D and then A in turn. Applying the rule to (A, B, C, D):

| Lap | A | B | C | D |
|---:|---|---|---|---|
| 0 | on | on | on | on |
| 1 | on | off | on | off |
| 2 | on | on | off | off |
| 3 | on | off | off | off |
| 4 | off | on | on | on |
| 5 | on | on | off | on |
| 6 | off | off | off | on |
| 7 | on | off | off | on |
| 8 | on | on | on | off |
| 9 | off | off | on | on |
| 10 | off | off | on | off |
| 11 | on | off | on | on |
| 12 | off | on | off | on |
| 13 | off | on | on | off |
| 14 | off | on | off | off |
| 15 | on | on | on | on |

Lap 1 matches the given configuration after 4 steps.

#### 3. Find the cycle {#fc-square-lightbulb-game-s3}

After 15 laps (60 steps) all bulbs are on again, so the pattern repeats every 15 laps.

#### 4. Reduce 1000 steps {#fc-square-lightbulb-game-s4}

1000 steps is exactly 250 laps, and $$250=16\times15+10$$. So the configuration after step 1000 equals the one after lap 10:

$$
\boxed{\text{A off, B off, C on, D off}}.
$$

#### 5. Interpret the result {#fc-square-lightbulb-game-s5}

Each lap is a linear map on the 16 possible configurations, working mod 2. It never reaches all-off from a nonzero state, and here it cycles through all 15 nonzero configurations before repeating. Finding the cycle reduces a 1000-step simulation to a 15-row table.

</div>
</div>


<div class="fc-card" id="stamp-sum-limit" data-title="Stamp Sum Limit" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 86</span><span class="fc-title">Stamp Sum Limit</span></div>
<div class="fc-question" markdown="1">

You have an unlimited supply of stamps worth 5 and 21. What is the largest total value that cannot be made using these stamps?

Assume totals are made by using non-negative whole numbers of each stamp.

Asked at: Jane Street, Goldman Sachs.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Since $$\gcd(5,21)=1$$, every large enough total can be made. Why does it help to look at totals by their remainder when divided by 5?
2. For each remainder, find the smallest multiple of 21 with that remainder. Every larger total with the same remainder is then reachable by adding 5s.
3. The largest unreachable total sits just below the largest of these smallest values. Alternatively, recall the formula for two coprime values $$a$$ and $$b$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Sort totals by remainder modulo 5 {#fc-stamp-sum-limit-s1}

Adding a 5-stamp keeps the remainder modulo 5 unchanged. So once a total with a given remainder can be made, every larger total with the same remainder can be made too, by adding 5s.

The remainder of a total comes only from the 21-stamps, since $$21\equiv1\pmod5$$. Using $$k$$ stamps of 21 gives remainder $$k\bmod5$$.

#### 2. Find the smallest reachable total for each remainder {#fc-stamp-sum-limit-s2}

| Remainder mod 5 | Smallest total | Made as |
|---:|---:|---|
| 0 | 0 | no stamps |
| 1 | 21 | $$21$$ |
| 2 | 42 | $$2\times21$$ |
| 3 | 63 | $$3\times21$$ |
| 4 | 84 | $$4\times21$$ |

#### 3. Find the largest unreachable total {#fc-stamp-sum-limit-s3}

For remainder 4, the totals 4, 9, …, 79 are below 84 and cannot be made, while 84, 89, … can. For the other remainders, every total from 64 upward can be made. So the largest total that cannot be made is

$$
84-5=\boxed{79}.
$$

#### 4. Verify the answer {#fc-stamp-sum-limit-s4}

Subtracting 21-stamps from 79 gives $$79,\ 58,\ 37,\ 16$$, none of which is a multiple of 5, so 79 cannot be made. The five consecutive totals after it can:

$$
80=16\times5,\quad81=21+12\times5,\quad82=2\times21+8\times5,\quad83=3\times21+4\times5,\quad84=4\times21.
$$

Adding 5s to these covers every larger total.

#### 5. Reminder: the Frobenius formula {#fc-stamp-sum-limit-s5}

For coprime positive integers $$a$$ and $$b$$, the largest total that cannot be made is

$$
\boxed{ab-a-b}.
$$

Here $$5\times21-5-21=79$$, matching the direct argument.

</div>
</div>


<div class="fc-card" id="sum-pair-puzzle" data-title="Sum Pair Puzzle" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 87</span><span class="fc-title">Sum Pair Puzzle</span></div>
<div class="fc-question" markdown="1">

Five real numbers $$a\le b\le c\le d\le e$$, possibly repeated, have pairwise sums $$5,11,11,13,13,14,16,19,22,22$$. Find $$a^2+b^2+c^2+d^2+e^2$$.

Assume the ten listed sums are exactly the sums of the ten pairs.

Asked at: Five Rings.

Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Each number appears in 4 of the 10 pairs. What is $$a+b+c+d+e$$?
2. The smallest sums are $$a+b$$ and $$a+c$$; the largest are $$d+e$$ and $$c+e$$. Use them with the total to find $$c$$.
3. Find the rest, then check all ten sums.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Find the total {#fc-sum-pair-puzzle-s1}

The ten sums add up to 146, and each number is counted 4 times, so $$a+b+c+d+e=\frac{146}4=36.5$$.

#### 2. Find c {#fc-sum-pair-puzzle-s2}

$$a+b=5$$ (the smallest sum) and $$d+e=22$$ (the largest), so $$c=36.5-5-22=9.5$$.

#### 3. Find the others {#fc-sum-pair-puzzle-s3}

$$a+c=11$$ gives $$a=1.5$$, so $$b=3.5$$. $$c+e=22$$ gives $$e=12.5$$, so $$d=9.5$$. The ten pairwise sums of $$1.5,3.5,9.5,9.5,12.5$$ match the list exactly.

#### 4. Compute the answer {#fc-sum-pair-puzzle-s4}

$$
1.5^2+3.5^2+9.5^2+9.5^2+12.5^2=2.25+12.25+90.25+90.25+156.25=\boxed{351.25}.
$$

</div>
</div>


<div class="fc-card" id="target-tower-takedown" data-title="Target Tower Takedown" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 88</span><span class="fc-title">Target Tower Takedown</span></div>
<div class="fc-question" markdown="1">

An archer faces 4 columns of identical targets stacked vertically, with 2, 3, 3 and 4 targets. Each shot, the archer picks a column that still has targets and hits its lowest remaining target. In how many different orders can the archer hit all the targets?

Assume every shot hits, and orders differ in which column is chosen at each shot.

**Variant (IMC):** In how many distinct ways can 3 red, 7 blue and 9 green balls be arranged in a row?

**Variant (Old Mission):** How many arrangements of the letters of MISSISSIPPI are palindromes?

Asked at: Optiver, IMC, Old Mission.
Difficulty: Medium (main question easy, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Within a column, is the order of its targets free or forced?
2. So an order of shots is determined by which column is chosen at each of the 12 shots. How many times is each column chosen?
3. Count arrangements of a word with repeated letters.
4. **Variants:** Arrangements of repeated letters are multinomial coefficients. For a palindrome, only the first half is free; which letter must sit in the middle?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Reduce to choosing columns {#fc-target-tower-takedown-s1}

Each column must be hit from the bottom up, so the order within a column is forced. A complete sequence is determined by the column chosen at each of the 12 shots.

#### 2. Count the arrangements {#fc-target-tower-takedown-s2}

Label the columns $$W$$, $$X$$, $$Y$$, $$Z$$. A sequence is an arrangement of the letters $$WWXXXYYYZZZZ$$: 2, 3, 3 and 4 copies. The number of distinct arrangements is the multinomial coefficient

$$
\frac{12!}{2!\,3!\,3!\,4!}=\frac{479001600}{2\times6\times6\times24}=\boxed{277200}.
$$

#### 3. Interpret the result {#fc-target-tower-takedown-s3}

Forced orders inside each column turn a sequencing problem into a counting-letters problem. The answer is the same as the number of ways to interleave four fixed sequences of lengths 2, 3, 3 and 4.

#### 4. Variants: more multinomial counts {#fc-target-tower-takedown-s4}

**Balls.** $$\dfrac{19!}{3!\,7!\,9!}=\boxed{11085360}$$.

**Palindromes.** MISSISSIPPI has one M, four I, four S and two P. In a palindrome of length 11, every letter except the middle one is paired with its mirror image, so the letter with an odd count, M, sits in the middle. The first 5 positions then hold two I, two S and one P in any order:

$$
\frac{5!}{2!\,2!\,1!}=\boxed{30}.
$$

</div>
</div>


<div class="fc-card" id="triangular-square-quest" data-title="Triangular Square Quest" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 89</span><span class="fc-title">Triangular Square Quest</span></div>
<div class="fc-question" markdown="1">

A right triangle has legs of length 15 and 10. What is the largest possible area of a square that fits entirely inside the triangle?

Assume the square may be placed in any position and orientation.

**Variant (Squarepoint Capital):** Two circles share a center. A chord of the outer circle of length 8 is tangent to the inner circle. What is the area between the circles?

**Variant (Transmarket Group):** An ant walks on the surface of a unit cube from one corner to the opposite corner. If $$d$$ is the shortest path length, find $$d^2$$.

Asked at: Citadel, Squarepoint Capital, Transmarket Group.
Difficulty: Medium (main question medium, new-firm variants easy).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Two natural placements exist: a square in the right-angle corner with two sides along the legs, and a square with one side on the hypotenuse. Try both.
2. **Corner square:** Place the right angle at the origin with legs along the axes. The square’s far corner $$(s,s)$$ must lie on the hypotenuse. Write the hypotenuse’s equation.
3. **Hypotenuse square:** Use similar triangles with the altitude $$h$$ to the hypotenuse $$c$$. A square standing on the hypotenuse has side $$\frac{ch}{c+h}$$.
4. Compare the two areas.
5. **Variants:** For the annulus, draw the radius to the tangent point. For the ant, unfold two faces into a flat $$1\times2$$ rectangle.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Place the corner square {#fc-triangular-square-quest-s1}

Put the right angle at the origin, with the legs along the axes to $$(15,0)$$ and $$(0,10)$$. The hypotenuse is

$$
\frac x{15}+\frac y{10}=1.
$$

A square with sides along the legs has its far corner at $$(s,s)$$, which must lie on the hypotenuse.

#### 2. Solve for the corner square’s side {#fc-triangular-square-quest-s2}

$$
\frac s{15}+\frac s{10}=1\quad\Longrightarrow\quad s=\frac{15\times10}{15+10}=6,
$$

so its area is 36.

#### 3. Check the square on the hypotenuse {#fc-triangular-square-quest-s3}

The hypotenuse is $$c=\sqrt{15^2+10^2}=\sqrt{325}\approx18.03$$, and the altitude to it is $$h=\frac{15\times10}c\approx8.32$$. A square standing on the hypotenuse has side

$$
\frac{ch}{c+h}=\frac{150}{c+h}\approx\frac{150}{26.35}\approx5.69,
$$

so its area is about 32.4, smaller than 36.

#### 4. State the answer {#fc-triangular-square-quest-s4}

$$
\boxed{36}.
$$

#### 5. Interpret the result {#fc-triangular-square-quest-s5}

For any right triangle with legs $$a$$ and $$b$$, the corner square has side $$\frac{ab}{a+b}$$, and the square on the hypotenuse has side $$\frac{ab}{c+h}$$. Since $$c+h>a+b$$, which follows from $$(c+h)^2=c^2+2ab+h^2>(a+b)^2$$, the corner square always wins.

#### 6. Variants: two quick geometry facts {#fc-triangular-square-quest-s6}

**Annulus.** The radius to the tangent point is perpendicular to the chord and bisects it, so $$R^2-r^2=4^2$$, and the area is $$\pi(R^2-r^2)=\boxed{16\pi}$$, without knowing either radius.

**Ant on a cube.** Unfolding two adjacent faces gives a $$1\times2$$ rectangle whose diagonal is the shortest path: $$d^2=1^2+2^2=\boxed{5}$$.

</div>
</div>


<div class="fc-card" id="triple-toss-trail" data-title="Triple Toss Trail" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 90</span><span class="fc-title">Triple Toss Trail</span></div>
<div class="fc-question" markdown="1">

A fair coin is tossed 5 times. What is the probability of getting exactly 3 heads in a row at some point during the 5 tosses?

Assume the tosses are independent. “Exactly 3 heads in a row” means a run of exactly 3 heads, bounded by tails or by the start or end of the sequence. A run of 4 or 5 heads does not count. The answer for “at least 3 heads in a row” is also given.

**Variant (Transmarket Group):** A die is rolled 5 times. What is the probability of at least three 1s in a row?

Asked at: Jane Street, SIG, Transmarket Group, Old Mission.
Difficulty: Medium (main question easy, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. There are $$2^5=32$$ equally likely sequences. Where can a run of exactly 3 heads start?
2. For each starting position, what must the tosses just before and just after the run be?
3. Fill in any remaining tosses freely and count. Check that no sequence is counted twice.
4. For “at least 3 in a row”, also count runs of 4 and 5 heads.
5. **Variants:** Treat “1” as success with probability $$\frac16$$, and place a run of at least 3 starting at position 1, 2 or 3 without double counting.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Reading | Favorable sequences | Probability |
|---|---:|---:|
| Run of exactly 3 heads | 5 | $$\frac5{32}$$ |
| Run of at least 3 heads | 8 | $$\frac14$$ |

#### 1. Place a run of exactly 3 heads {#fc-triple-toss-trail-s1}

A run of 3 heads occupies positions 1 through 3, 2 through 4, or 3 through 5. For it to be exactly 3 long, any toss directly before or after it must be tails.

- **Positions 1 through 3:** HHHT followed by either toss: HHHTH, HHHTT. That is 2 sequences.
- **Positions 2 through 4:** THHHT. That is 1 sequence.
- **Positions 3 through 5:** either toss, then THHH: HTHHH, TTHHH. That is 2 sequences.

Two separate runs of 3 would need at least $$3+1+3=7$$ tosses, so no sequence is counted twice. The total is 5.

#### 2. Calculate the probability {#fc-triple-toss-trail-s2}

$$
P(\text{a run of exactly 3 heads})=\boxed{\frac5{32}\approx15.63\%}.
$$

#### 3. Count runs of at least 3 heads {#fc-triple-toss-trail-s3}

A run of at least 3 heads adds the sequences with a run of 4 or 5:

$$
\text{HHHHT},\quad\text{THHHH},\quad\text{HHHHH}.
$$

That gives $$5+3=8$$ sequences, so

$$
P(\text{at least 3 heads in a row})=\frac8{32}=\boxed{\frac14}.
$$

#### 4. Interpret the result {#fc-triple-toss-trail-s4}

The two readings differ by the 3 sequences with longer runs. The word “exactly” matters, so it is worth stating which reading you use. In an interview, giving both answers shows that you noticed the ambiguity.

#### 5. Variant: three 1s in a row on a die {#fc-triple-toss-trail-s5}

Counting the 7,776 outcomes directly, 96 contain a run of at least three 1s, so

$$
P=\frac{96}{7776}=\boxed{\frac1{81}}.
$$

(By first run start: positions 1 to 3 give $$\frac1{216}$$; a run starting at 2 needs a non-1 first, $$\frac56\cdot\frac1{216}$$; starting at 3 needs a non-1 second, $$\frac56\cdot\frac1{216}$$, overlapping nothing. Total $$\frac{1+\frac56+\frac56}{216}=\frac1{81}$$.)

</div>
</div>


<div class="fc-card" id="unhappy-countdown" data-title="Unhappy Countdown" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 91</span><span class="fc-title">Unhappy Countdown</span></div>
<div class="fc-question" markdown="1">

Each day is good (G) or bad (B). After a good day, the next day is good with probability $$\frac35$$. After a bad day, the next day is bad with probability $$\frac7{10}$$. Today is bad. What is the expected number of days until the next bad day?

Assume the weather follows this Markov chain, and the count is the number of days until the next bad day after today (so tomorrow counts as 1).

Asked at: SIG.

Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Let $$m_G$$ be the expected number of days from a good day until a bad day. Condition on tomorrow to write an equation for $$m_G$$.
2. From today (bad), tomorrow is bad with probability $$\frac7{10}$$; otherwise you are in a good day. Combine.
3. As a check, compare with the long-run fraction of bad days.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Expected wait from a good day {#fc-unhappy-countdown-s1}

From a good day, tomorrow is bad with probability $$\frac25$$, ending the wait; otherwise the situation repeats:

$$
m_G=1+\frac35m_G\quad\Longrightarrow\quad m_G=\frac52.
$$

#### 2. Expected wait from today {#fc-unhappy-countdown-s2}

$$
\mathbb E=1+\frac3{10}m_G=1+\frac3{10}\cdot\frac52=\boxed{\frac74}.
$$

#### 3. Check with the stationary distribution {#fc-unhappy-countdown-s3}

In the long run, the fraction of bad days $$\pi_B$$ satisfies $$\pi_B=\frac{2/5}{2/5+3/10}=\frac47$$. For a Markov chain, the expected return time to a state is the reciprocal of its long-run frequency: $$\frac1{\pi_B}=\frac74$$, matching Step 2.

#### 4. Interpret the result {#fc-unhappy-countdown-s4}

Bad days are “sticky”: after a bad day, another bad day usually follows at once, so the expected wait is only $$\frac74$$ days even though bad days make up only $$\frac47$$ of the time.

</div>
</div>


<div class="fc-card" id="uniform-uncertainty" data-title="Uniform Uncertainty" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 92</span><span class="fc-title">Uniform Uncertainty</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. $$X$$ is uniform on $$(0,1)$$. Find $$\operatorname{Var}(X)$$. (IMC)
2. $$\operatorname{Var}(X)=25$$ and $$\mathbb E[X]=3$$. Find $$\mathbb E[X^2]$$. (Five Rings)
3. A random permutation of $$1,\ldots,1000$$ has $$Y$$ fixed points and $$X$$ non-fixed points. Find $$\operatorname{Var}(Y-X)$$. (Worldquant)
4. The entries of a $$2\times2$$ matrix $$A$$ are independent Bernoulli$$(0.5)$$. Find $$\mathbb E[\det(A-A^T)]$$. (Worldquant)

Assume standard definitions.

Difficulty: Medium (part 1 easy, part 2 easy, part 3 medium, part 4 medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Variance formula:** $$\operatorname{Var}(X)=\mathbb E[X^2]-(\mathbb E X)^2$$.
2. **Fixed points:** $$X=1000-Y$$, so $$Y-X$$ is a linear function of $$Y$$. The number of fixed points has mean 1 and variance 1.
3. **Matrix:** Write out $$A-A^T$$. Its determinant depends only on $$a_{12}-a_{21}$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Variance of a uniform | $$\frac1{12}$$ |
| 2. Second moment | $$34$$ |
| 3. Fixed minus moved | $$4$$ |
| 4. Expected determinant | $$\frac12$$ |

#### 1. Uniform variance {#fc-uniform-uncertainty-s1}

$$\mathbb E[X^2]=\int_0^1x^2\,dx=\frac13$$ and $$\mathbb E[X]=\frac12$$, so $$\operatorname{Var}(X)=\frac13-\frac14=\boxed{\frac1{12}}$$.

#### 2. Second moment {#fc-uniform-uncertainty-s2}

$$\mathbb E[X^2]=\operatorname{Var}(X)+(\mathbb E X)^2=25+9=\boxed{34}$$.

#### 3. Fixed points {#fc-uniform-uncertainty-s3}

With indicators $$I_i$$ for “$$i$$ is fixed”, $$\mathbb E[Y]=1$$ and $$\operatorname{Var}(Y)=n\cdot\frac1n\left(1-\frac1n\right)+n(n-1)\left(\frac1{n(n-1)}-\frac1{n^2}\right)=1$$. Since $$Y-X=2Y-1000$$,

$$
\operatorname{Var}(Y-X)=4\operatorname{Var}(Y)=\boxed{4}.
$$

#### 4. The antisymmetric matrix {#fc-uniform-uncertainty-s4}

$$A-A^T=\begin{pmatrix}0&a_{12}-a_{21}\\a_{21}-a_{12}&0\end{pmatrix}$$, whose determinant is $$(a_{12}-a_{21})^2$$. That is 1 when the two entries differ, probability $$\frac12$$, and 0 otherwise: $$\boxed{\frac12}$$.

</div>
</div>


<div class="fc-card" id="unlinked-puzzle" data-title="Unlinked Puzzle" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 93</span><span class="fc-title">Unlinked Puzzle</span></div>
<div class="fc-question" markdown="1">

If two random variables are uncorrelated, must they be independent? Give a counterexample.

Assume both variables have finite variance, so correlation is defined.

Asked at: Citadel.
Difficulty: Medium.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Correlation measures only **linear** dependence. Look for a pair where one variable is a function of the other, but not a linear one.
2. Try a symmetric variable $$X$$ and $$Y=X^2$$. Compute $$\operatorname{Cov}(X,Y)$$.
3. Show dependence by finding events whose joint probability is not the product of their probabilities.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. State the answer {#fc-unlinked-puzzle-s1}

$$
\boxed{\text{No: uncorrelated does not imply independent}}.
$$

#### 2. Build the counterexample {#fc-unlinked-puzzle-s2}

Let $$X$$ take the values $$-1$$, $$0$$ and $$1$$ with probability $$\frac13$$ each, and let $$Y=X^2$$.

#### 3. Show they are uncorrelated {#fc-unlinked-puzzle-s3}

$$\mathbb E[X]=0$$ and $$\mathbb E[XY]=\mathbb E[X^3]=\frac{-1+0+1}3=0$$, so

$$
\operatorname{Cov}(X,Y)=\mathbb E[XY]-\mathbb E[X]\mathbb E[Y]=0.
$$

#### 4. Show they are dependent {#fc-unlinked-puzzle-s4}

$$Y$$ is completely determined by $$X$$. For example,

$$
P(X=0,Y=1)=0,\qquad\text{but}\qquad P(X=0)P(Y=1)=\frac13\times\frac23=\frac29\ne0.
$$

#### 5. Interpret the result {#fc-unlinked-puzzle-s5}

Correlation detects only linear relationships. Here the relationship is a perfect parabola, but its upward and downward halves cancel in the covariance. The same happens with $$X\sim N(0,1)$$ and $$Y=X^2$$. The implication does hold in one important case: if $$X$$ and $$Y$$ are **jointly normal**, uncorrelated does imply independent.

</div>
</div>


<div class="fc-card" id="win-by-two" data-title="Win By Two" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 94</span><span class="fc-title">Win By Two</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. Alice and Bob start at 0 points. Alice wins each game with probability 30%; the winner gains a point and the loser loses one. The first to reach 2 points wins. What is the probability that Alice wins? (Citadel, Optiver)
2. Player 1 has 1 unit and Player 2 has 2. On each flip, heads (probability $$\frac23$$) moves one unit from Player 2 to Player 1, and tails moves one unit the other way. What is the probability that Player 1 wins everything? (Citadel, Optiver, SIG, Old Mission, Squarepoint Capital)
3. In tennis, Novak and Carlos are at 30-30 and Novak wins each point with probability 0.6. With the usual deuce and advantage rules, what is the probability that Novak wins the game? (Optiver, Goldman Sachs)

Assume all games, flips and points are independent.

**Variant (Five Rings, Goldman Sachs):** A symmetric random walk on the points 0 to 10 starts at 6 and stops at 0 or 10. What is the probability of reaching 10 first?

**Variant (Akuna Capital, Five Rings, Goldman Sachs):** Vishnu has 1000 and Jason has 500. On each fair coin flip, one pays the other 1. What is the probability that Jason runs out first?

**Variant (Five Rings):** A table tennis game is at 10-10 and must be won by 2 points. You win each point with probability 40%. What is your chance of winning?

**Variant (IMC):** A dancer stands 3 cm from the left edge of a 20 cm platform and steps 10 cm left or right with equal probability, falling off once past either edge. What is the expected number of steps until it falls?

Difficulty: Medium (part 1 medium, part 2 medium, part 3 medium, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Pairs of points:** When a player must get two ahead, look at the next two points. Which pairs decide, and which return to a tie?
2. **Tennis:** From 30-30, a split of the next two points leads to deuce. How does 30-30 compare with deuce?
3. **Gambler’s ruin:** For part 2, let $$a_i$$ be Player 1’s winning chance with $$i$$ units. Condition on the next flip and use $$a_0=0$$, $$a_3=1$$.
4. **Variants:** For a fair walk the probability of hitting a target is proportional to distance; for the table tennis game, use the win-by-two formula; for the platform, list the few positions the dancer can occupy.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Alice wins | $$\frac9{58}\approx15.52\%$$ |
| 2. Player 1 wins | $$\frac47\approx57.14\%$$ |
| 3. Novak wins from 30-30 | $$\frac9{13}\approx69.23\%$$ |

#### 1. The win-by-two formula {#fc-win-by-two-s1}

From a tied position where one player needs two more points than the other, two points for the first player win, two for the second lose, and a split returns to the tie. Splits only restart the same situation, so

$$
\boxed{P(\text{win})=\frac{p^2}{p^2+q^2}}.
$$

#### 2. Apply it to the basketball match {#fc-win-by-two-s2}

Alice’s score is always minus Bob’s, so reaching 2 points means getting two games ahead. With $$p=0.3$$, $$q=0.7$$:

$$
P=\frac{0.09}{0.09+0.49}=\boxed{\frac9{58}}.
$$

#### 3. Apply it to tennis {#fc-win-by-two-s3}

From 30-30, two Novak points win, two Carlos points lose, and a split gives deuce, which is the same win-by-two situation. So 30-30 is equivalent to deuce:

$$
P=\frac{0.36}{0.36+0.16}=\boxed{\frac9{13}}.
$$

#### 4. Solve the gambler’s ruin {#fc-win-by-two-s4}

$$
a_1=\frac23a_2,\qquad a_2=\frac23+\frac13a_1\quad\Longrightarrow\quad a_1=\frac49+\frac29a_1\quad\Longrightarrow\quad a_1=\boxed{\frac47}.
$$

#### 5. The general gambler’s ruin formula {#fc-win-by-two-s5}

Starting at $$i$$ and stopping at 0 or $$N$$, with $$r=\frac qp\ne1$$,

$$
P(\text{reach }N)=\frac{1-r^i}{1-r^N}.
$$

Part 2 is $$i=1$$, $$N=3$$, $$r=\frac12$$. Parts 1 and 3 are $$i=2$$, $$N=4$$: for example, with $$r=\frac73$$, $$\frac{1-(7/3)^2}{1-(7/3)^4}=\frac9{58}$$.

#### 6. Interpret the result {#fc-win-by-two-s6}

Needing a two-point margin amplifies any per-point edge: Alice wins 30% of games but only about 16% of matches, and Novak wins 60% of points but about 69% of games from 30-30.

#### 7. Variants: more walks and margins {#fc-win-by-two-s7}

**Fair walks.** With $$p=q$$, the chance of reaching $$N$$ before 0 from $$i$$ is $$\frac iN$$: from 6 out of 10 it is $$\boxed{\frac35}$$; Jason, holding 500 of the 1500 total, goes broke first with probability $$\boxed{\frac23}$$.

**Table tennis.** $$\dfrac{0.4^2}{0.4^2+0.6^2}=\boxed{\frac4{13}}\approx30.8\%$$.

**Platform.** The dancer can only be at 3 cm or 13 cm; from 3 a left step falls off, and from 13 a right step falls off. So $$E_3=1+\frac12E_{13}$$ and $$E_{13}=1+\frac12E_3$$, giving $$E_3=\boxed{2}$$ steps.

</div>
</div>


<div class="fc-card" id="windy-pedal-puzzle" data-title="Windy Pedal Puzzle" data-deck="medium" data-deck-label="Medium">
<div class="fc-head"><span class="fc-badge">Medium 95</span><span class="fc-title">Windy Pedal Puzzle</span></div>
<div class="fc-question" markdown="1">

A cyclist rides 1 mile in 3 minutes with the wind behind him, and in 4 minutes against the wind. How long does he take to ride 1 mile with no wind, and at what speed?

Assume the wind adds a fixed amount to his speed when it helps and subtracts the same amount when it opposes him, and his own effort is the same in all cases.

**Variant (Belvedere Trading):** A car drives one lap at 100 mph and a second lap at 200 mph. What is its average speed over both laps?

**Variant (Transmarket Group):** A driver does a one-mile lap at 30 mph. How fast must the second lap be to average 60 mph over both laps? Answer $$-1$$ if it is impossible.

Asked at: Jane Street, Belvedere Trading, Transmarket Group.
Difficulty: Medium (main question easy, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Convert both times into speeds.
2. Let $$v$$ be his still-air speed and $$w$$ the wind’s effect. Write two equations.
3. Solve for $$v$$, then convert back into the time for 1 mile.
4. Is the answer the average of 3 and 4 minutes? Why not?
5. **Variants:** Average speed is total distance over total time. How much time does a 60 mph average over two miles allow?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Convert times into speeds {#fc-windy-pedal-puzzle-s1}

One mile in 3 minutes is $$\frac13$$ mile per minute, or 20 miles per hour. One mile in 4 minutes is 15 miles per hour.

#### 2. Set up the equations {#fc-windy-pedal-puzzle-s2}

With still-air speed $$v$$ and wind effect $$w$$,

$$
v+w=20,\qquad v-w=15.
$$

#### 3. Solve for the still-air speed {#fc-windy-pedal-puzzle-s3}

Adding the equations,

$$
2v=35\quad\Longrightarrow\quad v=17.5\text{ miles per hour}.
$$

#### 4. Convert back into a time {#fc-windy-pedal-puzzle-s4}

$$
t=\frac{1\text{ mile}}{17.5\text{ miles per hour}}=\frac2{35}\text{ hour}=\boxed{\frac{24}7\text{ minutes}\approx3\text{ min }26\text{ s}},
$$

at a speed of 17.5 miles per hour.

#### 5. Why the answer is not 3.5 minutes {#fc-windy-pedal-puzzle-s5}

The wind changes **speed** by a fixed amount, so it is the speeds that average:

$$
v=\frac{20+15}2.
$$

Averaging the times instead gives 3.5 minutes, which corresponds to about 17.14 miles per hour, a different answer. The correct time is the harmonic mean of the two times:

$$
\frac{2\times3\times4}{3+4}=\frac{24}7.
$$

#### 6. Variants: averaging speeds over laps {#fc-windy-pedal-puzzle-s6}

**100 and 200 mph.** Equal distances give the harmonic mean: $$\frac{2\cdot100\cdot200}{300}=\boxed{\frac{400}3}\approx133.3$$ mph, not 150.

**Averaging 60 mph.** Two miles at 60 mph take 2 minutes, but the first lap at 30 mph already took 2 minutes. No finite speed works: $$\boxed{-1}$$.

</div>
</div>


<div class="fc-card" id="bacterial-roulette" data-title="Bacterial Roulette" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 1</span><span class="fc-title">Bacterial Roulette</span></div>
<div class="fc-question" markdown="1">

A single bacterium exists on a petri dish. Every minute, it has an equal chance to die, remain unchanged, divide into two, or divide into three. Assuming each bacterium acts independently and identically, determine the probability that the entire bacterial colony will become extinct. The solution is expressed as $$\sqrt{a}-b$$, where $$a$$ and $$b$$ are integers. Calculate $$a+b$$.

Asked at: Jane Street.
Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Let $$q$$ be the probability of eventual extinction starting from one bacterium. Consider the four equally likely outcomes after the first minute.
2. If the bacterium divides into two, both descendant colonies must become extinct. Use independence to express that probability in terms of $$q$$. Do the same for three bacteria.
3. Average the extinction probabilities for the four outcomes to obtain an equation for $$q$$, then factor it.
4. To choose the correct root, let $$q_n$$ be the probability of extinction by minute $$n$$, starting with $$q_0=0$$. Derive a recurrence and consider its limit. Why can this sequence never exceed any fixed point in $$[0,1]$$?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Set up an equation for extinction {#fc-bacterial-roulette-s1}

Let $$q$$ be the probability that the colony eventually becomes extinct, starting from one bacterium.

After one minute, there are four equally likely outcomes:

| Outcome | Probability of eventual extinction given this outcome |
|---|---:|
| The bacterium dies | $$1$$ |
| It remains unchanged | $$q$$ |
| It divides into two | $$q^2$$ |
| It divides into three | $$q^3$$ |

The powers arise from independence. With two bacteria, both descendant colonies must become extinct, giving probability $$q\times q=q^2$$. With three, all three must become extinct, giving $$q^3$$.

Averaging over the four outcomes gives

$$
q=\frac{1+q+q^2+q^3}{4}.
$$

Rearranging and factoring,

$$
q^3+q^2-3q+1=0,
$$

$$
(q-1)(q^2+2q-1)=0.
$$

The roots are

$$
q=1,\qquad q=\sqrt2-1,\qquad q=-1-\sqrt2.
$$

The negative root cannot be a probability. To choose between the other two, we must determine which root describes eventual extinction.

Note that $$q=1$$ means extinction is certain eventually. A positive chance of dying in minute 1 does **not** rule out $$q=1$$; it is consistent with eventual extinction being certain.

#### 2. Consider extinction within a limited time {#fc-bacterial-roulette-s2}

Define

$$
q_n=P(\text{the colony is extinct by minute }n).
$$

Initially there is one living bacterium, so $$q_0=0$$.

For extinction by minute $$n+1$$, consider the first minute:

- If the bacterium dies, extinction has already happened.
- If it remains unchanged, its colony has $$n$$ more minutes to become extinct, with probability $$q_n$$.
- If it divides into two, both colonies must become extinct within the next $$n$$ minutes, with probability $$q_n^2$$.
- If it divides into three, all three must become extinct within the next $$n$$ minutes, with probability $$q_n^3$$.

Therefore,

$$
q_{n+1}=f(q_n),\qquad f(x)=\frac{1+x+x^2+x^3}{4}.
$$

Starting from zero,

$$
q_0=0,\qquad q_1=0.25,\qquad q_2\approx0.3320,\qquad q_3\approx0.3697.
$$

#### 3. Why does the sequence have a limit? {#fc-bacterial-roulette-s3}

Once the colony is extinct, it stays extinct. Thus, being extinct by minute $$n$$ guarantees being extinct by minute $$n+1$$, and

$$
q_0\le q_1\le q_2\le\cdots\le1.
$$

An increasing sequence bounded above has a limit. Call this limit $$q$$.

Eventual extinction means extinction at some finite minute. As we include more and more minutes, the probabilities $$q_n$$ approach exactly the probability of eventual extinction.

Consecutive terms therefore become close:

$$
q_{n+1}-q_n\longrightarrow0.
$$

This difference is the probability that extinction occurs for the first time at minute $$n+1$$. However, consecutive terms becoming close does not by itself prove convergence; here convergence follows from the sequence being increasing and bounded.

#### 4. Why is the limit itself a root? {#fc-bacterial-roulette-s4}

The recurrence holds for every $$n$$:

$$
q_{n+1}=\frac{1+q_n+q_n^2+q_n^3}{4}.
$$

As $$n$$ grows, $$q_n$$ approaches $$q$$. The shifted sequence $$q_{n+1}$$ approaches the same limit. Also, $$q_n^2$$ approaches $$q^2$$ and $$q_n^3$$ approaches $$q^3$$.

Taking limits therefore gives

$$
q=\frac{1+q+q^2+q^3}{4}=f(q).
$$

This works because $$f$$ is continuous: inputs approaching $$q$$ produce outputs approaching $$f(q)$$.

Thus the limit is a **fixed point** of $$f$$, meaning $$f(q)=q$$. Equivalently, it is a root of

$$
q^3+q^2-3q+1=0.
$$

#### 5. Why must it be the smallest root in [0,1]? {#fc-bacterial-roulette-s5}

Let $$r$$ be any root in $$[0,1]$$, so $$f(r)=r$$. We will show that the sequence starting from zero can never go above $$r$$.

Initially,

$$
q_0=0\le r.
$$

The function $$f$$ is increasing on $$[0,1]$$: increasing $$x$$ increases each of the terms $$x$$, $$x^2$$, and $$x^3$$. Applying $$f$$ therefore preserves inequalities:

$$
q_1=f(q_0)\le f(r)=r.
$$

Repeating the same reasoning,

$$
q_2=f(q_1)\le f(r)=r,
$$

and, in general,

$$
q_n\le r\quad\Longrightarrow\quad q_{n+1}=f(q_n)\le f(r)=r.
$$

Every term is at most $$r$$, so its limit is also at most $$r$$:

$$
q\le r.
$$

This holds for **every root in $$[0,1]$$**. We have now shown that:

- The limit $$q$$ is itself a root in $$[0,1]$$.
- It is no greater than any other root in that interval.

Therefore, $$q$$ must be the **smallest root in $$[0,1]$$**.

In this problem, the roots in that interval are $$\sqrt2-1\approx0.4142$$ and $$1$$. Starting from zero, the sequence can never cross $$\sqrt2-1$$, so its limit cannot be $$1$$.

#### 6. Calculate the requested answer {#fc-bacterial-roulette-s6}

The probability of eventual extinction is

$$
q=\sqrt2-1.
$$

Thus $$a=2$$ and $$b=1$$, giving

$$
\boxed{a+b=3}.
$$

</div>
</div>


<div class="fc-card" id="bean-weight-quest" data-title="Bean Weight Quest" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 2</span><span class="fc-title">Bean Weight Quest</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. There are 8 beans, one slightly heavier than the others. What is the least number of weighings on a balance scale needed to identify the heavier bean?
2. There are 14 identical-looking spheres, one strictly heavier than the others. Using a balance scale that shows whether the left side is heavier, the right side is heavier, or the sides balance, what is the least number of weighings needed to be certain of finding the heavier sphere? Give a general formula for $$n$$ spheres.

Assume all the light items weigh the same, the scale has no weights of its own, and the number of weighings must suffice in the worst case.

**Variant (Belvedere Trading):** Of 18 beans, one is heavier. What is the least number of weighings that guarantees finding it?

**Variant (Worldquant):** Of 12 identical-looking spheres, one is heavier **or** lighter, you do not know which. Using a balance three times, find the odd sphere and whether it is heavier or lighter.

Asked at: Citadel, Optiver, SIG, Belvedere Trading, Worldquant, IMC.
Difficulty: Hard (part 1 easy, part 2 medium, new-firm variants hard).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Outcomes per weighing:** How many different results can a single weighing give? How many candidates can $$k$$ weighings distinguish?
2. **Strategy:** Instead of splitting into two halves, split into three groups and weigh two of them. What does each result tell you?
3. **Eight beans:** Find a first weighing that leaves at most 3 candidates in every case.
4. **General $$n$$:** Combine the counting bound with the three-group strategy to get a formula with a logarithm.
5. **Variants:** For 18 beans, compare with $$3^k$$. For the 12 spheres there are 24 possibilities and $$3^3=27$$ outcomes, so each weighing must keep the remaining cases balanced.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Items | Weighings |
|---|---:|---:|
| 1 | 8 | 2 |
| 2 | 14 | 3 |
| General | $$n$$ | $$\lceil\log_3n\rceil$$ |

#### 1. Count what one weighing can tell you {#fc-bean-weight-quest-s1}

A weighing has 3 possible results: left heavier, right heavier, or balance. So $$k$$ weighings have at most $$3^k$$ result patterns, and each pattern can point to at most one candidate. To identify the heavy item among $$n$$ candidates we need

$$
3^k\ge n.
$$

#### 2. Use three groups, not two {#fc-bean-weight-quest-s2}

Split the candidates into three groups and put two equal-sized groups on the scale. If one side is heavier, the heavy item is there. If they balance, it is in the group left off. Either way, about a third of the candidates remain.

#### 3. Solve for 8 beans {#fc-bean-weight-quest-s3}

Weigh 3 beans against 3 beans:

- **One side heavier:** the heavy bean is among those 3. Weigh 1 against 1. The heavier side is the answer, and a balance means it is the third bean.
- **Balance:** the heavy bean is among the 2 left off. Weigh them against each other.

This always works in 2 weighings. One weighing is not enough, because $$3^1=3<8$$. Therefore,

$$
\boxed{2\text{ weighings}}.
$$

#### 4. Solve for 14 spheres {#fc-bean-weight-quest-s4}

Two weighings distinguish at most $$3^2=9<14$$ candidates, so at least 3 are needed. Three suffice: weigh 5 against 5, leaving 4 aside. The heavy sphere is then among at most 5 candidates. Weigh 2 against 2 to leave at most 2, and a final weighing settles it. Therefore,

$$
\boxed{3\text{ weighings}}.
$$

#### 5. State the general formula {#fc-bean-weight-quest-s5}

The counting bound needs $$3^k\ge n$$, and the three-group strategy achieves it by keeping at most $$\lceil n/3\rceil$$ candidates each time. So the minimum is

$$
\boxed{\lceil\log_3n\rceil}.
$$

#### 6. Why halving is not optimal {#fc-bean-weight-quest-s6}

Splitting into two halves uses only two of the scale’s three outcomes, since a balance can never happen. That wastes information: 8 beans would need 3 weighings by halving, against 2 with three groups.

#### 7. Variants: more weighing puzzles {#fc-bean-weight-quest-s7}

**18 beans.** $$3^2=9<18\le27$$, so $$\boxed{3}$$ weighings.

**12 spheres, heavier or lighter.** Number them 1 to 12. Weigh 1 to 4 against 5 to 8.

- **Balance:** the odd sphere is among 9 to 12. Weigh 9, 10, 11 against 1, 2, 3 (known good). If it balances, 12 is odd: weigh it against 1 to see heavier or lighter. If 9 to 11 go down (or up), the odd one is among them and is heavy (or light): weigh 9 against 10; the heavier (or lighter) one is odd, and a balance means 11.
- **Left side heavier:** either one of 1 to 4 is heavy or one of 5 to 8 is light. Weigh 1, 2, 5 against 3, 6, 9. If the left is heavier, the culprit is 1 or 2 heavy, or 6 light: weigh 1 against 2. If the right is heavier, it is 3 heavy or 5 light: weigh 3 against 9. If it balances, it is 4 heavy, or 7 or 8 light: weigh 7 against 8.
- **Right side heavier:** symmetric to the previous case.

Every one of the 24 possibilities is identified in three weighings, which is $$\boxed{\text{possible}}$$, as the count $$24\le27$$ allows.

</div>
</div>


<div class="fc-card" id="bust-on-six" data-title="Bust On Six" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 3</span><span class="fc-title">Bust On Six</span></div>
<div class="fc-question" markdown="1">

In each game a roll of 6 ends the game with nothing. Find the optimal strategy and its expected value:

1. You roll a fair die repeatedly, adding each roll of 1 to 5 to your total, and may stop at any time to keep the total. A 6 resets the total to 0 and ends the game. (Jane Street)
2. You roll a fair die. A 6 ends the game with nothing. Otherwise you may stop and take the value of that last roll, or roll again under the same rules. (Optiver)

Assume rolls are independent and you decide after seeing each roll.

**Variant (Two Sigma):** You roll a die until a 5 or a 6. On a 5 you collect the total of the earlier rolls; on a 6 you get nothing. You may also cash out at any time with your current total. With optimal play, what is the expected payout, to two decimals?

Difficulty: Hard (part 1 hard, part 2 medium, new-firm variants hard).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Accumulating total:** With total $$s$$, compare stopping with rolling exactly once more. What is the expected total after one more roll?
2. **Why one step is enough:** Once stopping is better, can continuing ever lead back to a position where rolling is better?
3. **Last roll only:** The game looks the same before every roll, so it has one value $$V$$. After a roll $$k\le5$$, you take $$\max(k,V)$$. Write an equation for $$V$$.
4. **Solve:** Guess which rolls to keep, solve for $$V$$, and check the guess.
5. **Variants:** With total $$s$$, compare cashing out with one more roll: a 1 to 4 adds to $$s$$, a 5 pays $$s$$ anyway, and a 6 loses it.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Optimal rule | Expected value |
|---|---|---:|
| 1. Accumulating total | stop once the total is 15 or more | $$\frac{2893395172951}{470184984576}\approx6.15$$ |
| 2. Last roll only | keep 3 or more, roll again on 1 or 2 | $$3$$ |

#### 1. One more roll in part 1 {#fc-bust-on-six-s1}

With total $$s$$, one more roll gives $$s+k$$ for $$k=1,\ldots,5$$ and 0 on a 6:

$$
\mathbb E[\text{total after one roll}]=\frac{5s+15}6,
$$

which beats $$s$$ exactly when $$s<15$$.

#### 2. Why the one-step rule is optimal {#fc-bust-on-six-s2}

Once $$s\ge15$$, any continuation either ends at 0 or keeps the total at least 15, so stopping stays favorable. Below 15, rolling once more already improves the expected total. So: roll while the total is below 15.

#### 3. Value of part 1 {#fc-bust-on-six-s3}

Let $$V(s)$$ be the expected final score from total $$s$$. Then $$V(s)=s$$ for $$s\ge15$$ and $$V(s)=\frac16\sum_{k=1}^5V(s+k)$$ for $$s<15$$. Working backward from 14 to 0 is mechanical, so a short exact computation finishes it:

```python
from fractions import Fraction as F
from functools import lru_cache

@lru_cache(None)
def V(s):
    if s >= 15:
        return F(s)                                   # stop
    return sum(V(s + k) for k in range(1, 6)) / 6     # a 6 contributes 0

print(V(0), float(V(0)))   # exact recurrence, not a simulation
```

This gives $$V(0)\approx\boxed{6.15}$$.

#### 4. Value of part 2 {#fc-bust-on-six-s4}

Keep 4 or 5 and roll again on 1 to 3:

$$
V=\frac{4+5}6+\frac36V\quad\Longrightarrow\quad V=\boxed{3}.
$$

With $$V=3$$, a roll of 3 is exactly as good as continuing, and keeping it gives the same equation solution, so the rule is consistent.

#### 5. Interpret the result {#fc-bust-on-six-s5}

In part 1 the risk grows with what you hold: a 6 wipes out the whole total, so you stop once the expected gain of 2.5 no longer covers the expected loss $$\frac s6$$. In part 2 the value of the game, 3, is also the keeping threshold: you keep a roll exactly when it is worth at least as much as starting over.

#### 6. Variant: cashing out before a 6 {#fc-bust-on-six-s6}

One more roll keeps $$s$$ plus the roll on 1 to 4, pays $$s$$ on a 5, and loses $$s$$ on a 6:

$$
\mathbb E[\text{after one roll}]=\frac{4s+10}6+\frac s6=\frac{5s+10}6,
$$

which beats $$s$$ exactly when $$s<10$$. So roll while the total is below 10, and cash out at 10 or more. Evaluating this rule exactly, as in part 1, gives $$\boxed{3.03}$$.

</div>
</div>


<div class="fc-card" id="card-flip-maximizer" data-title="Card Flip Maximizer" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 4</span><span class="fc-title">Card Flip Maximizer</span></div>
<div class="fc-question" markdown="1">

Imagine you have a standard deck of 52 cards, with exactly 26 red cards and 26 black cards. One by one, you flip over cards without replacing them. Each red card adds +1 to your score, and each black card subtracts 1. At which moment should you stop flipping in order to achieve the greatest possible expected score?

Assume the deck is uniformly shuffled, and you can decide whether to stop after observing each card.

Asked at: Jane Street.
Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Describe your position using the numbers of red and black cards remaining. Express your current score in terms of those numbers.
2. Compare stopping now with drawing one more card and making optimal decisions afterward.
3. Keep your current score separate from the additional points you might earn in the future.
4. Begin with simple positions: no red cards remaining, no black cards remaining, or one of each.
5. Work backward from smaller remaining decks to larger ones. After each possible next card, you already know the best value of the smaller position.
6. Be careful about assuming the score is a martingale: without replacement, the probability of the next color changes after observing cards.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

The optimal strategy compares stopping now with drawing another card and making optimal decisions afterward. There is no single fixed score or number of flips at which you should always stop.

The maximum expected final score is

$$
\boxed{2.62447554899\ldots\approx2.62448}.
$$

This is an **average payoff under optimal play**, not a score at which you should stop.

#### 1. Describe the current position {#fc-card-flip-maximizer-s1}

Let $$r$$ be the number of red cards remaining, $$b$$ the number of black cards remaining, and $$s$$ your current score.

You have drawn $$26-r$$ reds and $$26-b$$ blacks, so

$$
s=(26-r)-(26-b)=\boxed{b-r}.
$$

For example, with 3 reds and 5 blacks remaining, your score is $$5-3=2$$.

The pair $$(r,b)$$ tells us the current score and all future draw probabilities. The order of earlier cards does not otherwise affect the decision.

#### 2. Understand the difference between C and V {#fc-card-flip-maximizer-s2}

Both quantities measure **additional points from now onward**, excluding your current score.

| Quantity | Meaning |
|---|---|
| $$C(r,b)$$ | Expected additional score if you **draw one more card now**, then make optimal decisions afterward |
| $$V(r,b)$$ | Best expected additional score when you may **choose between stopping and drawing now** |

Stopping adds zero points. Therefore,

$$
\boxed{V(r,b)=\max\{0,C(r,b)\}}.
$$

If your current score is $$s$$, the expected final scores are:

| Choice | Expected additional score | Expected final score |
|---|---:|---:|
| Stop now | $$0$$ | $$s$$ |
| Draw now, then play optimally | $$C(r,b)$$ | $$s+C(r,b)$$ |
| Choose optimally now and afterward | $$V(r,b)$$ | $$s+V(r,b)$$ |

For example, suppose your current score is 2:

- If $$C(r,b)=-0.5$$, continuing gives expected final score 1.5. Stop and keep 2, so $$V(r,b)=0$$.
- If $$C(r,b)=0.4$$, continuing gives expected final score 2.4. Continue, so $$V(r,b)=0.4$$.

Thus **C can be negative, but V cannot**, because stopping is always available.

#### 3. Derive the expected value of drawing {#fc-card-flip-maximizer-s3}

To calculate $$C(r,b)$$, assume you draw the next card. There are two branches.

**Red next:** This occurs with probability $$r/(r+b)$$. You gain 1 immediately, leaving $$(r-1,b)$$. Your best expected additional gain after that card is $$V(r-1,b)$$.

The gain along this branch, measured from before the draw, is

$$
\underbrace{1}_{\text{immediate gain}}+
\underbrace{V(r-1,b)}_{\text{optimal future gain}}.
$$

**Black next:** This occurs with probability $$b/(r+b)$$. You lose 1 immediately, leaving $$(r,b-1)$$. Your best expected gain afterward is $$V(r,b-1)$$.

The gain along this branch is

$$
\underbrace{-1}_{\text{immediate loss}}+
\underbrace{V(r,b-1)}_{\text{optimal future gain}}.
$$

Multiply each branch’s value by its probability and add:

$$
\boxed{
C(r,b)=\frac{r}{r+b}[1+V(r-1,b)]
+\frac{b}{r+b}[-1+V(r,b-1)].
}
$$

Terms for a color with no cards remaining are omitted. This expression applies when at least one card remains.

We use **V inside the formula** because after drawing the next card, you may choose whether to stop. Evaluating C forces only the next draw, not all future draws.

Now choose between stopping and drawing:

$$
\boxed{
V(r,b)=\max\left\{0,
\frac{r}{r+b}[1+V(r-1,b)]
+\frac{b}{r+b}[-1+V(r,b-1)]\right\}.
}
$$

- If $$C(r,b)>0$$, continue.
- If $$C(r,b)<0$$, stop.
- If $$C(r,b)=0$$, either choice has the same expected payoff.

#### 4. Boundary values {#fc-card-flip-maximizer-s4}

If only black cards remain, stop:

$$
\boxed{V(0,b)=0}.
$$

If only red cards remain, take them all:

$$
\boxed{V(r,0)=r}.
$$

These include $$V(0,0)=0$$. They provide the starting values for calculating larger positions.

#### 5. Example: one red and one black remain {#fc-card-flip-maximizer-s5}

We know $$V(0,1)=0$$ and $$V(1,0)=1$$. Therefore,

$$
\begin{aligned}
C(1,1)
&=\frac12[1+V(0,1)]+\frac12[-1+V(1,0)]\\
&=\frac12[1+0]+\frac12[-1+1]\\
&=\frac12.
\end{aligned}
$$

| Next card | Optimal action afterward | Total additional score |
|---|---|---:|
| Red | Stop before the remaining black | $$1$$ |
| Black | Take the remaining red | $$0$$ |

Drawing gives expected additional gain $$1/2$$, while stopping gives zero:

$$
V(1,1)=\max\left\{0,\frac12\right\}=\boxed{\frac12}.
$$

Here C and V are equal because drawing is optimal.

#### 6. Example where C and V differ {#fc-card-flip-maximizer-s6}

Consider one red and three blacks remaining. First calculate the smaller position $$(1,2)$$:

$$
\begin{aligned}
C(1,2)
&=\frac13[1+V(0,2)]+\frac23[-1+V(1,1)]\\
&=\frac13(1)+\frac23\left(-\frac12\right)=0.
\end{aligned}
$$

Thus $$V(1,2)=0$$.

Now calculate $$(1,3)$$:

$$
\begin{aligned}
C(1,3)
&=\frac14[1+V(0,3)]+\frac34[-1+V(1,2)]\\
&=\frac14(1)+\frac34(-1)=-\frac12.
\end{aligned}
$$

Drawing would lose half a point on average, even with optimal decisions afterward. Therefore,

$$
\boxed{V(1,3)=\max\left\{0,-\frac12\right\}=0}.
$$

Your current score is $$3-1=2$$. Stopping keeps 2, whereas drawing gives expected final score 1.5. The optimal decision is to stop.

This illustrates the distinction:

$$
\boxed{C(1,3)=-\frac12,\qquad V(1,3)=0}.
$$

#### 7. Build up to the full deck {#fc-card-flip-maximizer-s7}

Each position uses values for positions with one fewer card. We can calculate backward from small positions until reaching $$(26,26)$$. This method is called **dynamic programming**.

For example,

$$
\begin{aligned}
V(2,1)
&=\max\left\{0,\frac23[1+V(1,1)]+\frac13[-1+V(2,0)]\right\}\\
&=\frac23\left(\frac32\right)+\frac13(1)=\frac43.
\end{aligned}
$$

Then

$$
\begin{aligned}
V(2,2)
&=\max\left\{0,\frac12[1+V(1,2)]+\frac12[-1+V(2,1)]\right\}\\
&=\frac12(1)+\frac12\left(\frac13\right)=\frac23.
\end{aligned}
$$

The following Python code repeats the calculation for the full deck. The cache stores previously calculated values so each position is evaluated only once.

```python
from functools import lru_cache

@lru_cache(None)
def V(r, b):
    """Best expected additional score when stopping is allowed."""
    if r == 0:
        return 0.0       # Only black cards remain: stop.

    if b == 0:
        return float(r)  # Only red cards remain: take them all.

    return max(0.0, C(r, b))


def C(r, b):
    """Expected additional score if we draw now, then play optimally."""
    total = r + b
    if total == 0:
        raise ValueError("No cards remain to draw.")

    value = 0.0
    if r > 0:
        value += r / total * (1 + V(r - 1, b))
    if b > 0:
        value += b / total * (-1 + V(r, b - 1))
    return value


print(V(26, 26))
```

The result, up to floating-point rounding, is

$$
V(26,26)=2.624475548993925\ldots
$$

Your initial score is zero, so this additional value is also the maximum expected final score. It comes from evaluating the recurrence, **not from simulation**.

Some examples of the resulting strategy are:

| Red remaining | Black remaining | Current score | Optimal action |
|---:|---:|---:|---|
| 12 | 14 | $$2$$ | Continue |
| 11 | 15 | $$4$$ | Stop |
| 3 | 5 | $$2$$ | Stop |

The same score can lead to different decisions depending on how many cards remain. Also, you never need to stop with a negative score: drawing the entire remaining deck guarantees a final score of zero.

#### 8. Why the finite-deck score is not a martingale {#fc-card-flip-maximizer-s8}

A martingale requires that, given all observations so far, the expected next score equal the current score.

After $$k$$ draws, if the score is $$S_k=s$$, the remaining deck has $$s$$ more black cards than red cards. Thus,

$$
\mathbb E[X_{k+1}\mid\text{observed cards}]=-\frac{s}{52-k},
$$

and

$$
\mathbb E[S_{k+1}\mid\text{observed cards}]=s-\frac{s}{52-k}.
$$

This generally differs from $$s$$, so the score is not a martingale. For example, after a red first card, there are 25 reds and 26 blacks left, giving expected next increment $$-1/51$$.

Stopping at any fixed, predetermined number of draws has expected score zero by symmetry. But a stopping decision based on observed cards can have positive expected value.

A simple counterexample to the claim that every strategy has expectation zero is:

- If the first card is red, stop with score $$+1$$.
- If the first card is black, draw the rest of the deck and finish at $$0$$.

This strategy has expected score

$$
\frac12(1)+\frac12(0)=\frac12.
$$

It is not optimal, but it shows why applying the martingale optional stopping theorem to the finite-deck score is invalid.

#### 9. What if draws are independent and fair forever? {#fc-card-flip-maximizer-s9}

An “infinite deck” gives a different model if each draw is independently red or black with probability $$1/2$$. Drawing with replacement and reshuffling also gives this model.

Now, regardless of earlier draws,

$$
\mathbb E[X_{n+1}\mid\text{past draws}]=\frac12(1)+\frac12(-1)=0,
$$

so

$$
\mathbb E[S_{n+1}\mid\text{past draws}]=S_n.
$$

The running score is a martingale in this model.

**With a fixed deadline:** If your stopping time $$\tau$$ must satisfy $$\tau\le N$$ for a fixed finite $$N$$, optional stopping gives

$$
\mathbb E[S_\tau]=0.
$$

**Without a deadline:** Consider stopping the first time the score reaches $$+1$$. A fair random walk reaches $$+1$$ with probability 1, so the final score is 1 almost surely. However, the expected waiting time is infinite:

$$
\mathbb E[\tau]=\infty.
$$

Finishing in finite time with probability 1 does not imply a finite average waiting time. Rare, extremely long waits can make that average infinite. Optional stopping does not automatically preserve expectation for this unrestricted stopping rule.

To see the issue, define $$\tau_N=\min(\tau,N)$$: stop at $$+1$$ or at draw $$N$$, whichever comes first. For every finite deadline,

$$
\mathbb E[S_{\tau_N}]=0.
$$

As the deadline increases, the chance of reaching $$+1$$ before it approaches 1. But the increasingly rare paths that miss the target can have increasingly large losses, offsetting the gains for every finite deadline.

Although $$S_{\tau_N}\to1$$ almost surely, expectation and limit cannot be interchanged here:

$$
\mathbb E\left[\lim_{N\to\infty}S_{\tau_N}\right]=1,
\qquad
\lim_{N\to\infty}\mathbb E[S_{\tau_N}]=0.
$$

With unlimited time and no lower score limit, any positive integer target can be reached with probability 1, with infinite expected waiting time. That idealized model has no finite greatest expected score.

For the original finite deck without replacement, the optimal expected score remains

$$
\boxed{V(26,26)\approx2.62448}.
$$

</div>
</div>


<div class="fc-card" id="chance-boosting" data-title="Chance Boosting" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 5</span><span class="fc-title">Chance Boosting</span></div>
<div class="fc-question" markdown="1">

A uniform random number on $$(0,1)$$ is generated for free. You may then generate more uniform numbers, as many as you like, paying 0.02 for each extra number, and you may decide after seeing all previous values. Your reward is the largest number generated. What is the expected reward under the best strategy?

Assume draws are independent, and “best” means maximizing the reward minus the costs paid. Both the expected largest number and the expected net value are given.

Asked at: Optiver.
Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. If your current best is $$m$$, what is the expected gain from one more draw, ignoring cost? Write it as an integral.
2. Draw again when that gain exceeds 0.02. Find the threshold $$t$$ at which they are equal.
3. Why is it optimal to use the same threshold at every step?
4. Under the threshold rule, find the expected final maximum and the expected number of paid draws.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Quantity | Value |
|---|---:|
| Optimal rule | stop once the maximum is at least $$0.8$$ |
| Expected largest number | $$0.90$$ |
| Expected net value (after costs) | $$0.82$$ |

#### 1. Find the gain from one more draw {#fc-chance-boosting-s1}

With current maximum $$m$$, a new draw $$U$$ improves it by $$(U-m)^+$$:

$$
\mathbb E[(U-m)^+]=\int_m^1(u-m)\,du=\frac{(1-m)^2}2.
$$

#### 2. Find the threshold {#fc-chance-boosting-s2}

Draw again when $$\frac{(1-m)^2}2>0.02$$, that is, $$(1-m)^2>0.04$$, or $$m<0.8$$. So the threshold is

$$
t=1-\sqrt{2\times0.02}=0.8.
$$

#### 3. Why one threshold is optimal {#fc-chance-boosting-s3}

Each extra draw costs the same and the future draws look the same, so the comparison in Step 2 does not change over time. Once $$m\ge0.8$$, any further draw has an expected gain of at most 0.02, so stopping is optimal; below 0.8, drawing again is strictly worthwhile. This one-step look-ahead rule is optimal because the maximum never decreases.

#### 4. Find the expected largest number {#fc-chance-boosting-s4}

The game ends with the first value above 0.8 (or the free first draw if it is already above 0.8). That value is uniform on $$(0.8,1)$$, so

$$
\mathbb E[\text{largest number}]=\boxed{0.9}.
$$

#### 5. Find the expected net value {#fc-chance-boosting-s5}

The first draw is below 0.8 with probability 0.8, and then each paid draw succeeds with probability 0.2, so on average $$0.8\times5=4$$ paid draws cost $$4\times0.02=0.08$$:

$$
\mathbb E[\text{net}]=0.9-0.08=\boxed{0.82}.
$$

Equivalently, the value is $$\mathbb E[\max(U,0.8)]=0.64+0.18=0.82$$. A simulation with 200,000 games gives 0.900 and 0.820.

#### 6. Interpret the result {#fc-chance-boosting-s6}

The threshold equals the net value of the game: at 0.8 you are exactly indifferent between stopping and paying to continue. This “reservation value” idea appears throughout optimal stopping and search problems.

</div>
</div>


<div class="fc-card" id="circle-eviction-enigma" data-title="Circle Eviction Enigma" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 6</span><span class="fc-title">Circle Eviction Enigma</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. The numbers $$1,2,\ldots,2000$$ are placed clockwise around a circle. Starting at 1, remove it, keep 2, remove 3, keep 4, and so on, alternating until you complete a full cycle. Then start a new cycle by removing the first remaining number, keeping the second, and so on. Repeat until every number has been removed. Which number is removed last?
2. The integers 1 through 1000 are arranged in a circle in increasing order. Starting at 1, eliminate 1, skip the next number, eliminate the next, and keep alternating around the circle, continuing the pattern without restarting at each lap, until one number remains. Which number is it?

Assume “cycle” in part 1 means one pass through the numbers remaining at the start of that pass.

Asked at: Citadel.
Difficulty: Hard (part 1 medium, part 2 hard).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Restart each cycle:** After the first cycle, which numbers remain? After the second? Find a pattern in terms of powers of 2.
2. **Restart each cycle:** Which number survives the most cycles?
3. **Continuous alternation:** Try small circles. If the circle has $$2^m$$ numbers, which one survives, and where does the next round start?
4. **Continuous alternation:** Write $$1000=2^m+L$$. After $$L$$ eliminations, how many numbers remain, and which number is next in line?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Restart each cycle, 2000 numbers | $$1024$$ |
| 2. Continuous alternation, 1000 numbers | $$976$$ |

#### 1. Track the survivors when each cycle restarts {#fc-circle-eviction-enigma-s1}

Each cycle removes the 1st, 3rd, 5th, … remaining numbers and keeps the 2nd, 4th, 6th, …

- After cycle 1, the survivors are the multiples of 2.
- In cycle 2, the list is $$2,4,6,\ldots$$, and keeping every second one leaves the multiples of 4.

Because every cycle restarts by removing the first number, the same thing happens each time: after $$j$$ cycles, the survivors are exactly the multiples of $$2^j$$ that are at most 2000.

#### 2. Find the last number removed in part 1 {#fc-circle-eviction-enigma-s2}

The number removed last is the one that survives the most cycles, which is the number divisible by the highest power of 2. The largest power of 2 not exceeding 2000 is $$2^{10}=1024$$, and it is the only multiple of 1024 up to 2000. Therefore,

$$
\boxed{1024}.
$$

In general, the last number removed is the largest power of 2 not exceeding $$n$$.

#### 3. Solve continuous alternation for a power of 2 {#fc-circle-eviction-enigma-s3}

Now the pattern carries over from one lap to the next. Suppose the circle has $$2^m$$ numbers. One full lap eliminates every second number and keeps the rest, and since the count is even, the next action is again an elimination at the start of the circle. So the situation repeats with $$2^{m-1}$$ numbers, still starting at the first. Repeating down to 1 number, the survivor is the **last** number in the original order.

#### 4. Reduce part 2 to a power of 2 {#fc-circle-eviction-enigma-s4}

Write $$1000=512+488$$. Make the first 488 eliminations: these remove $$1,3,5,\ldots,975$$ and skip $$2,4,\ldots,976$$. Now $$512=2^9$$ numbers remain, and the next action eliminates 977. By Step 3, the survivor is the last number in the circle counted from 977, which is the number just before 977:

$$
\boxed{976}.
$$

In general, for $$n=2^m+L$$ with $$0\le L<2^m$$, the survivor is $$2L$$, or $$n$$ when $$L=0$$. This is the Josephus problem with the first person eliminated.

#### 5. Why the two parts differ {#fc-circle-eviction-enigma-s5}

The rules look alike, but restarting each cycle changes which numbers are removed whenever a cycle ends on an odd count. In part 1 the removed set depends only on divisibility by powers of 2; in part 2 the starting point drifts around the circle. Applying the continuous rule to 2000 numbers would give 1952, not 1024.

</div>
</div>


<div class="fc-card" id="circle-trio-gamble" data-title="Circle Trio Gamble" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 7</span><span class="fc-title">Circle Trio Gamble</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. Three points are chosen at random on the circumference of a circle. What is the probability that all three lie on some semicircle?
2. A table is made from a circular disc with three legs attached at random points on its edge. What is the probability that the table stands stably?
3. Four points are chosen at random on the surface of a unit sphere. What is the probability that the tetrahedron they form contains the center of the sphere?

Assume points are chosen independently and uniformly. In part 2, the table is stable exactly when the center of the disc lies strictly inside the triangle formed by the three legs.

**Variant (Squarepoint Capital):** $$n=100$$ points are chosen uniformly on a circle. The probability that all lie on some semicircle is $$\frac a{b^c}$$ with $$b$$ as small as possible. Find $$a+b+c$$.

Asked at: Citadel, Squarepoint Capital.
Difficulty: Hard (part 1 medium, part 2 medium, part 3 hard, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Semicircle:** For each point, consider the event that the other two lie within the semicircle starting at that point and going clockwise. Can two of these events happen at once?
2. **Table:** When does the triangle of three points on a circle contain the center? Relate this to part 1.
3. **Sphere:** Choose each point by first choosing a random line through the center and then one of its two endpoints. For three fixed lines and a fixed fourth point, how many of the 8 endpoint choices give a tetrahedron containing the center?
4. **Check in two dimensions:** The same trick with 2 lines and a fixed third point should reproduce part 2.
5. **Variants:** Generalize the leading-point argument: each of the $$n$$ points leads with probability $$\left(\frac12\right)^{n-1}$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Three points on a semicircle | $$\frac34$$ |
| 2. Tripod table is stable | $$\frac14$$ |
| 3. Tetrahedron contains the center | $$\frac18$$ |

#### 1. Split by the leading point {#fc-circle-trio-gamble-s1}

Call point $$i$$ **leading** if the other two points lie within the half-circle that starts at point $$i$$ and runs clockwise. All three points lie on some semicircle exactly when one of them is leading, and with probability 1 at most one point can be leading.

#### 2. Calculate part 1 {#fc-circle-trio-gamble-s2}

For a given point, each other point lands in its clockwise half-circle with probability $$\frac12$$, independently:

$$
P(\text{point }i\text{ leads})=\left(\frac12\right)^2=\frac14.
$$

The three events are disjoint, so

$$
P(\text{same semicircle})=3\times\frac14=\boxed{\frac34}.
$$

A simulation with 200,000 trials gives about 0.749.

#### 3. Calculate part 2 {#fc-circle-trio-gamble-s3}

A triangle inscribed in a circle contains the center exactly when its vertices do **not** all lie on one semicircle. Therefore,

$$
P(\text{stable})=1-\frac34=\boxed{\frac14}.
$$

#### 4. Set up the sphere with random lines {#fc-circle-trio-gamble-s4}

Choosing a uniform point on the sphere is the same as choosing a uniform random line through the center and then one of its two endpoints with probability $$\frac12$$ each. Choose the first three points this way and the fourth point directly.

#### 5. Count the good endpoint choices {#fc-circle-trio-gamble-s5}

Fix the three lines and the fourth point. There are $$2^3=8$$ equally likely ways to pick the endpoints. With probability 1, exactly one of these 8 choices gives a tetrahedron containing the center. The reason is that the center lies inside exactly when it can be written as a positive combination of the four points, and flipping endpoints flips the signs of the coefficients, so exactly one sign pattern makes them all positive. Therefore,

$$
P(\text{contains the center})=\boxed{\frac18}.
$$

#### 6. Check the method in two dimensions {#fc-circle-trio-gamble-s6}

On a circle, fix 2 random lines and a third point. Of the $$2^2=4$$ endpoint choices, exactly one gives a triangle containing the center, so the probability is $$\frac14$$, matching part 2. In general, $$n+1$$ random points on the sphere in $$\mathbb R^n$$ surround the center with probability $$\frac1{2^n}$$.

#### 7. Variant: 100 points {#fc-circle-trio-gamble-s7}

The leading-point events are disjoint, so $$P=\frac n{2^{n-1}}=\frac{100}{2^{99}}=\frac{25}{2^{97}}$$, giving $$a+b+c=25+2+97=\boxed{124}$$.

</div>
</div>


<div class="fc-card" id="classical-rabbit-hop" data-title="Classical Rabbit Hop" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 8</span><span class="fc-title">Classical Rabbit Hop</span></div>
<div class="fc-question" markdown="1">

A rabbit sits on the floor in front of an infinite staircase. For a given stair number $$n$$, determine the number of ways the rabbit can reach the $$n^{th}$$ stair under each of the following conditions separately:

1. No restrictions on the leaps.
2. The number of jumps must be odd.
3. The size of each jump must be odd.
4. The number of even-sized jumps is even.

Assume $$n$$ is a positive integer, every jump moves upward by a positive integer number of stairs, and the rabbit starts at stair 0 and must land exactly on stair $$n$$. Different orders of jumps count as different ways.

**Variant (Five Rings):** A rabbit climbs a 10-step staircase and may jump any number of steps at a time. How many ways are there to reach the top? (This is part 1 with $$n=10$$.)

**Variant (Five Rings):** The same rabbit must use an even number of jumps. How many ways are there?

**Variant (Five Rings, Goldman Sachs):** The rabbit may only jump 2 or more steps at a time. How many ways are there?

**Variant (Five Rings, Goldman Sachs):** The rabbit may jump only 1 or 2 steps at a time. How many ways are there?

Asked at: Jane Street, Five Rings, Goldman Sachs.
Difficulty: Hard (part 1 medium, part 2 medium, part 3 medium, part 4 hard, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Unrestricted jumps:** Write $$n$$ as a row of $$n$$ ones. Place separators in the gaps to indicate where one jump ends and the next begins.
2. **Odd number of jumps:** Relate the number of jumps to the number of separators. Can you pair patterns with even and odd numbers of separators?
3. **Odd-sized jumps:** Split paths according to whether their first jump is 1 or at least 3. Remove a first jump of 1, or reduce a larger odd first jump by 2, to obtain smaller problems.
4. **Even number of even-sized jumps:** Try pairing paths by splitting a first jump $$k\ge2$$ into $$(1,k-1)$$, or reversing that operation. How does this affect the number of even-sized jumps?
5. **Variants:** Use parts 1 and 2 with $$n=10$$. For restricted jump sizes, condition on the first jump to get a Fibonacci-type recursion.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

For $$n\ge2$$, the answers are:

| Condition | Number of ways |
|---|---:|
| No restrictions | $$2^{n-1}$$ |
| Odd number of jumps | $$2^{n-2}$$ |
| Every jump has odd size | $$F_n$$ |
| Even number of even-sized jumps | $$2^{n-2}$$ |

Here $$F_1=F_2=1$$ and $$F_n=F_{n-1}+F_{n-2}$$ are the Fibonacci numbers. For $$n=1$$, all four answers are **1**.

#### 1. No restrictions on the jumps {#fc-classical-rabbit-hop-s1}

A path is an ordered list of positive integers whose sum is $$n$$. For example, $$(2,1,2)$$ reaches stair 5 in three jumps.

Represent $$n$$ as a row of $$n$$ ones. There are $$n-1$$ gaps between them. In each gap, either place a separator or leave it empty. Consecutive ones between separators form one jump.

For example, when $$n=5$$,

$$
1\,1\mid1\mid1\,1
$$

represents jumps $$(2,1,2)$$.

Every path corresponds to exactly one separator pattern, and each of the $$n-1$$ gaps has two independent choices. Therefore,

$$
\boxed{2^{n-1}}.
$$

#### 2. The number of jumps must be odd {#fc-classical-rabbit-hop-s2}

The number of jumps is one more than the number of separators. An odd number of jumps therefore requires an **even number of separators**.

For $$n\ge2$$, there is at least one gap. Toggle the separator in the first gap: insert it if absent, or remove it if present. This changes the parity of the number of separators. Applying the operation again returns the original pattern.

Thus every even-separator pattern pairs with exactly one odd-separator pattern. Half of all patterns have an even number of separators, so the answer is

$$
\boxed{\frac{2^{n-1}}2=2^{n-2}}.
$$

For $$n=1$$, the only path is $$(1)$$, which has one jump, so the answer is 1.

#### 3. Every jump must have odd size {#fc-classical-rabbit-hop-s3}

Let $$a_n$$ count paths to stair $$n$$ using only jumps of sizes $$1,3,5,\ldots$$.

For $$n\ge3$$, split paths into two non-overlapping cases:

- **The first jump is 1.** Remove it. The remaining jumps sum to $$n-1$$, giving $$a_{n-1}$$ possibilities. Conversely, prepend a jump of 1 to any such path.
- **The first jump is at least 3.** Reduce it by 2. It remains positive and odd, and the jumps now sum to $$n-2$$, giving $$a_{n-2}$$ possibilities. Conversely, increase the first jump of any odd-jump path to $$n-2$$ by 2.

Both transformations are reversible, so

$$
a_n=a_{n-1}+a_{n-2}.
$$

The initial values are

$$
a_1=1\quad\text{from }(1),\qquad
a_2=1\quad\text{from }(1,1).
$$

This is exactly the Fibonacci recurrence. Therefore,

$$
\boxed{a_n=F_n}.
$$

For example, the five paths to stair 5 are

$$
(5),\quad(3,1,1),\quad(1,3,1),\quad(1,1,3),\quad(1,1,1,1,1).
$$

Thus $$a_5=F_5=5$$.

#### 4. The number of even-sized jumps is even {#fc-classical-rabbit-hop-s4}

Zero counts as even, so paths containing no even-sized jumps satisfy this condition.

For $$n\ge2$$, pair paths using the following rule:

- If the first jump is $$k\ge2$$, replace it with two jumps $$(1,k-1)$$.
- If the first jump is 1, merge it with the next jump.

A path to $$n\ge2$$ beginning with 1 must have another jump, so the second operation is always possible. Both operations preserve the total number of stairs climbed.

For example,

$$
(4,1)\longleftrightarrow(1,3,1).
$$

The first path has one even-sized jump, and the second has zero.

To see why the rule always changes parity, consider splitting $$k$$ into $$(1,k-1)$$:

- If $$k$$ is even, both 1 and $$k-1$$ are odd. The number of even-sized jumps decreases by one.
- If $$k$$ is odd, $$k-1$$ is even. The number of even-sized jumps increases by one.

Merging reverses the same change. Applying the pairing rule twice returns the original path, so every path with an even number of even-sized jumps pairs with exactly one path with an odd number.

Exactly half of the unrestricted paths qualify:

$$
\boxed{\frac{2^{n-1}}2=2^{n-2}}.
$$

For $$n=1$$, the only path is $$(1)$$. It has zero even-sized jumps, so it qualifies and the answer is 1.

#### 5. Variants: the 10-step staircase {#fc-classical-rabbit-hop-s5}

**Any jumps:** $$2^9=\boxed{512}$$. **Even number of jumps:** half of them, $$\boxed{256}$$, by the pairing in part 2.

**Jumps of 1 or 2:** $$c_n=c_{n-1}+c_{n-2}$$ with $$c_0=c_1=1$$, a Fibonacci sequence, so $$c_{10}=\boxed{89}$$.

**Jumps of at least 2:** $$d_n=d_{n-1}+d_{n-2}$$ as well (either the first jump is exactly 2, or reduce a larger first jump by 1), with $$d_1=0$$, $$d_2=1$$, giving $$d_{10}=\boxed{34}$$.

</div>
</div>


<div class="fc-card" id="coin-ratio-chase" data-title="Coin Ratio Chase" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 9</span><span class="fc-title">Coin Ratio Chase</span></div>
<div class="fc-question" markdown="1">

You toss a fair coin repeatedly. After each toss you compute the ratio $$r$$ of heads to tosses so far. You stop the first time $$r$$ is strictly greater than $$\frac12$$ and record that ratio. What is the expected value of the recorded ratio?

Assume tosses are independent; you keep tossing while $$r\le\frac12$$, including when $$r$$ equals $$\frac12$$ exactly.

Asked at: SIG.

Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. The first time heads outnumber tails, they lead by exactly one. If that happens on toss $$2k+1$$, what is the recorded ratio?
2. How many sequences of length $$2k+1$$ end with heads first taking the lead? These are counted by Catalan numbers.
3. Write the expected ratio as a series and recognize it, or check it numerically.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Describe the stopping time {#fc-coin-ratio-chase-s1}

Heads and tails can only be tied after an even number of tosses, and the first time heads lead they lead by exactly one. So stopping happens on an odd toss $$2k+1$$, with $$k+1$$ heads, and the recorded ratio is

$$
r=\frac{k+1}{2k+1}.
$$

#### 2. Count the paths {#fc-coin-ratio-chase-s2}

The game stops at toss $$2k+1$$ exactly when the first $$2k$$ tosses never let heads lead and end tied, and toss $$2k+1$$ is heads. The number of such first $$2k$$ tosses is the Catalan number $$C_k=\frac1{k+1}\binom{2k}k$$, so

$$
P(\text{stop at }2k+1)=\frac{C_k}{2^{2k+1}}.
$$

These probabilities add up to 1, so the game stops with probability 1.

#### 3. Write the expected ratio {#fc-coin-ratio-chase-s3}

$$
\mathbb E[r]=\sum_{k\ge0}\frac{C_k}{2^{2k+1}}\cdot\frac{k+1}{2k+1}=\sum_{k\ge0}\binom{2k}k\frac1{2^{2k+1}(2k+1)}.
$$

#### 4. Evaluate the series {#fc-coin-ratio-chase-s4}

Using $$\sum_k\binom{2k}k\frac{x^{2k+1}}{4^k(2k+1)}=\arcsin x$$ at $$x=1$$,

$$
\mathbb E[r]=\frac12\arcsin1=\boxed{\frac\pi4\approx0.785}.
$$

A simulation with 200,000 games gives about 0.785.

#### 5. Interpret the result {#fc-coin-ratio-chase-s5}

Half the time the first toss is heads and the ratio is 1. Otherwise the game can run a long time and stops at a ratio just above $$\frac12$$. The average of these, $$\frac\pi4$$, is a classic surprise: a fair coin and a simple stopping rule produce $$\pi$$. The terms decay slowly, so adding the series directly converges very slowly.

</div>
</div>


<div class="fc-card" id="dice-completion-quest" data-title="Dice Completion Quest" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 10</span><span class="fc-title">Dice Completion Quest</span></div>
<div class="fc-question" markdown="1">

You repeatedly roll a fair six-sided die. Consider two targets:

1. Every face 1 through 6 appears at least once. What is the expected number of rolls needed?
2. Every face appears at least twice. What is the expected number of rolls needed?

Rolls that give the first appearance of a face may also be followed by its second appearance before all faces have been seen once. Explain why it is incorrect to split target 2 into two independent phases (first collect one of each face, then wait for a second of each), and justify that the whole sequence must be considered together, for example with the tail-sum formula for expectations.

Assume the rolls are independent.

**Variant (Goldman Sachs):** A walk on 10 vertices moves to a uniformly random vertex (possibly the same one) at each step. What is the expected number of moves to visit every vertex, to the nearest whole number?

Asked at: Jane Street, Goldman Sachs.
Difficulty: Hard (part 1 medium, part 2 hard, new-firm variants medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **At least once:** Split the process into stages according to how many distinct faces have been seen. How long does each stage last on average?
2. **Why two phases fail:** By the time every face has appeared once, how many faces have typically already appeared twice?
3. **At least twice:** Track the state $$(a,b)$$, where $$a$$ faces have not appeared yet and $$b$$ faces have appeared exactly once. Write a first-step equation for the expected remaining rolls from each state.
4. **Tail sum:** For a non-negative integer variable $$T$$, use

   $$
   \mathbb E[T]=\sum_{k\ge0}P(T>k),
   $$

   and compute $$P(T\le k)$$ for the whole sequence of $$k$$ rolls at once.
5. **Variants:** The starting vertex is already visited. Each move is a uniform coupon from 10, so this is the coupon collector problem with 9 coupons still missing.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Target | Expected rolls |
|---|---:|
| Every face at least once | $$\frac{147}{10}=14.7$$ |
| Every face at least twice | $$\frac{390968681}{16200000}\approx24.13$$ |

#### 1. Every face at least once {#fc-dice-completion-quest-s1}

When $$j$$ distinct faces have been seen, each roll shows a new face with probability $$\frac{6-j}6$$. The wait for the next new face is geometric with mean $$\frac6{6-j}$$. Adding the six stages,

$$
\mathbb E[T_1]=\frac66+\frac65+\frac64+\frac63+\frac62+\frac61=6\left(1+\frac12+\cdots+\frac16\right)=\boxed{\frac{147}{10}=14.7}.
$$

#### 2. Why two independent phases are wrong {#fc-dice-completion-quest-s2}

The two-phase idea says: first wait 14.7 rolls to see every face, then wait another 14.7 rolls to see every face again, for a total of 29.4. This **overcounts**. While you are waiting for the last few new faces, the faces you have already seen keep reappearing, so many of them reach two appearances before phase 1 even ends.

For example, the last new face takes on average 6 rolls to appear, and during that time the other five faces are being rolled repeatedly. The second phase does not start from scratch, so the stages are not independent, and their expected lengths cannot simply be added. The state of the whole process (how many faces have 0, 1, or at least 2 appearances) has to be tracked together.

#### 3. Set up the state recursion for target 2 {#fc-dice-completion-quest-s3}

Let $$E(a,b)$$ be the expected number of further rolls when $$a$$ faces have not appeared and $$b$$ faces have appeared exactly once. The other $$6-a-b$$ faces are already done. On the next roll:

- with probability $$\frac a6$$ an unseen face appears, moving to $$(a-1,b+1)$$;
- with probability $$\frac b6$$ a once-seen face appears, moving to $$(a,b-1)$$;
- with probability $$\frac{6-a-b}6$$ a finished face appears, and the state is unchanged.

Conditioning on the first roll and solving for $$E(a,b)$$ gives

$$
\boxed{E(a,b)=\frac{6+a\,E(a-1,b+1)+b\,E(a,b-1)}{a+b}},\qquad E(0,0)=0.
$$

The answer is $$E(6,0)$$. Because every state depends only on states with fewer missing appearances, the recursion can be evaluated exactly from $$E(0,0)$$ upward.

#### 4. Evaluate the recursion {#fc-dice-completion-quest-s4}

There are only 28 states, so a short exact computation is the most reliable way to finish:

```python
from fractions import Fraction as F
from functools import lru_cache

@lru_cache(None)
def E(a, b):
    # a faces unseen, b faces seen exactly once
    if a == 0 and b == 0:
        return F(0)
    total = F(6)
    if a: total += a * E(a - 1, b + 1)
    if b: total += b * E(a, b - 1)
    return total / (a + b)

print(E(6, 0), float(E(6, 0)))  # exact recurrence, not a simulation
```

This gives

$$
\mathbb E[T_2]=\boxed{\frac{390968681}{16200000}\approx24.13}.
$$

#### 5. Confirm with the tail-sum formula {#fc-dice-completion-quest-s5}

The tail-sum formula treats the whole sequence at once: $$T_2>k$$ means that after $$k$$ rolls some face has appeared fewer than twice. A convenient way to evaluate it is to imagine rolls arriving at random times at rate 1 (a Poisson process). Then each face appears independently at rate $$\frac16$$, and a face has at least two appearances by time $$t$$ with probability $$1-e^{-t/6}(1+\frac t6)$$. Applying the continuous tail-sum formula to the finishing time,

$$
\mathbb E[T_2]=\int_0^\infty\left[1-\left(1-e^{-t/6}\left(1+\frac t6\right)\right)^6\right]dt\approx24.13,
$$

which matches the recursion. For target 1, a face only needs one appearance, so $$1-e^{-t/6}\left(1+\frac t6\right)$$ is replaced by $$1-e^{-t/6}$$, and the integral gives 14.7.

#### 6. Interpret the result {#fc-dice-completion-quest-s6}

Collecting a second copy of every face costs only about 9.4 extra rolls on average, not another 14.7. Most second appearances happen “for free” while you are still waiting for the rare missing faces.

#### 7. Variant: covering a complete graph {#fc-dice-completion-quest-s7}

With $$j$$ vertices unvisited, a move finds a new one with probability $$\frac j{10}$$. So

$$
\mathbb E=\sum_{j=1}^9\frac{10}j=10H_9\approx28.3,
$$

which rounds to $$\boxed{28}$$.

</div>
</div>


<div class="fc-card" id="dice-duel-balance" data-title="Dice Duel Balance" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 11</span><span class="fc-title">Dice Duel Balance</span></div>
<div class="fc-question" markdown="1">

Alice rolls $$m$$ fair six-sided dice and Bob rolls $$n$$ fair eight-sided dice. Let $$S_m$$ be Alice’s total and $$T_n$$ Bob’s total. Find the product $$m^*n^*$$, where $$m^*$$ and $$n^*$$ are the smallest positive whole numbers such that $$P(S_{m^*}<T_{n^*})=P(S_{m^*}>T_{n^*})$$.

Assume all dice are independent, with faces numbered from 1.

Asked at: Optiver.
Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Each total has a symmetric distribution. About which value is $$S_m$$ symmetric? And $$T_n$$?
2. Consider $$D=T_n-S_m$$. About which value is it symmetric?
3. If that center is 0, the two probabilities are equal. If it is not 0, why must one probability be larger?
4. Solve for the smallest whole numbers that put the center at 0.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Find the centers of symmetry {#fc-dice-duel-balance-s1}

A fair die numbered 1 to $$k$$ is symmetric about $$\frac{k+1}2$$, and so is a sum of such dice about the sum of the centers. So $$S_m$$ is symmetric about $$3.5m$$ and $$T_n$$ about $$4.5n$$, and $$D=T_n-S_m$$ is symmetric about

$$
c=4.5n-3.5m.
$$

#### 2. Equal means give equal probabilities {#fc-dice-duel-balance-s2}

If $$c=0$$, $$D$$ and $$-D$$ have the same distribution, so $$P(D>0)=P(D<0)$$, which is exactly the required condition.

#### 3. Unequal means break the tie {#fc-dice-duel-balance-s3}

If $$c>0$$, symmetry about $$c$$ gives $$P(D<0)=P(D>2c)$$. The event $$D>2c$$ is strictly smaller than $$D>0$$, because $$D$$ takes every integer value between its minimum and maximum, including values in $$(0,2c]$$. So $$P(D<0)<P(D>0)$$. The case $$c<0$$ is the mirror image. So the condition holds exactly when $$c=0$$.

#### 4. Solve for the smallest dice counts {#fc-dice-duel-balance-s4}

$$
4.5n=3.5m\quad\Longleftrightarrow\quad9n=7m.
$$

Since 7 and 9 share no factor, the smallest solution is $$m^*=9$$ and $$n^*=7$$, so

$$
m^*n^*=\boxed{63}.
$$

An exact computation over all $$m\le9$$ and $$n\le7$$ confirms that $$(9,7)$$ is the only pair in that range with equal probabilities.

#### 5. Interpret the result {#fc-dice-duel-balance-s5}

The condition sounds like a delicate balance between two complicated distributions, but symmetry reduces it to equal expected totals: 9 six-sided dice and 7 eight-sided dice both average 31.5.

</div>
</div>


<div class="fc-card" id="dice-duel-dynamics" data-title="Dice Duel Dynamics" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 12</span><span class="fc-title">Dice Duel Dynamics</span></div>
<div class="fc-question" markdown="1">

Four people each roll a fair six-sided die. The person with the highest roll teams up with the person with the lowest roll, and the two people with the middle rolls form the other team. The team with the larger combined total wins, and the payoff is the difference between the two totals. Determine the probability of each outcome (the highest-plus-lowest team wins, the middle team wins, or a tie) and the expected payoff.

Assume the rolls are independent. With ties in the rolls, sort the four values and pair the largest with the smallest; this does not affect the totals. Measure the payoff as the signed difference (highest-plus-lowest total minus middle total), and also report the expected winning margin, its absolute value.

Asked at: Jane Street.
Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Sort the rolls as $$s_1\le s_2\le s_3\le s_4$$, and let $$D=(s_1+s_4)-(s_2+s_3)$$.
2. Replace every roll $$x$$ by $$7-x$$. This is another equally likely outcome. What happens to the sorted order, and to $$D$$?
3. Use this symmetry to relate the probabilities of the two teams winning, and to find the expected signed payoff.
4. The tie probability and the expected margin need counting. Enumerate the $$6^4=1296$$ outcomes, or count sorted patterns with $$s_2-s_1=s_4-s_3$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Quantity | Value |
|---|---:|
| Highest-plus-lowest team wins | $$\frac{10}{27}\approx37.04\%$$ |
| Middle team wins | $$\frac{10}{27}\approx37.04\%$$ |
| Tie | $$\frac7{27}\approx25.93\%$$ |
| Expected signed payoff $$\mathbb E[D]$$ | $$0$$ |
| Expected winning margin $$\mathbb E\lvert D\rvert$$ | $$\frac{203}{162}\approx1.25$$ |

#### 1. Define the payoff {#fc-dice-duel-dynamics-s1}

Sort the four rolls as $$s_1\le s_2\le s_3\le s_4$$. The team totals are $$s_1+s_4$$ and $$s_2+s_3$$, and

$$
D=(s_1+s_4)-(s_2+s_3).
$$

The highest-plus-lowest team wins if $$D>0$$, the middle team wins if $$D<0$$, and the result is a tie if $$D=0$$.

#### 2. Use the reflection symmetry {#fc-dice-duel-dynamics-s2}

Replacing each roll $$x$$ by $$7-x$$ maps every outcome to another equally likely outcome. It reverses the sorted order: the new smallest value is $$7-s_4$$, and the new largest is $$7-s_1$$. The new difference is

$$
D'=\bigl((7-s_4)+(7-s_1)\bigr)-\bigl((7-s_3)+(7-s_2)\bigr)=-D.
$$

So $$D$$ and $$-D$$ have the same distribution. It follows that

$$
P(D>0)=P(D<0),\qquad \mathbb E[D]=\boxed{0}.
$$

Neither team has an advantage.

#### 3. Count the ties {#fc-dice-duel-dynamics-s3}

Symmetry fixes the two winning probabilities to be equal but does not give their value. That needs the tie probability. A tie means $$s_2-s_1=s_4-s_3$$: the gaps at the two ends of the sorted rolls are equal. Counting these outcomes by hand is possible but error-prone, so a short exhaustive enumeration is the most reliable way to finish:

```python
from itertools import product
from fractions import Fraction as F

dist = {}
for r in product(range(1, 7), repeat=4):  # all 1296 equally likely outcomes
    s = sorted(r)
    d = (s[0] + s[3]) - (s[1] + s[2])
    dist[d] = dist.get(d, 0) + 1

print(sorted(dist.items()))  # exact counts, not a simulation
```

The counts are:

| $$D$$ | $$-5$$ | $$-4$$ | $$-3$$ | $$-2$$ | $$-1$$ | $$0$$ | $$1$$ | $$2$$ | $$3$$ | $$4$$ | $$5$$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Outcomes | 4 | 20 | 60 | 136 | 260 | 336 | 260 | 136 | 60 | 20 | 4 |

The table is symmetric, as Step 2 predicts.

#### 4. Calculate the probabilities {#fc-dice-duel-dynamics-s4}

$$
P(\text{tie})=\frac{336}{1296}=\boxed{\frac7{27}},
$$

and each team wins with probability

$$
\frac12\left(1-\frac7{27}\right)=\frac{480}{1296}=\boxed{\frac{10}{27}}.
$$

#### 5. Calculate the expected winning margin {#fc-dice-duel-dynamics-s5}

Using the table,

$$
\mathbb E|D|=\frac{2(1\times260+2\times136+3\times60+4\times20+5\times4)}{1296}=\frac{1624}{1296}=\boxed{\frac{203}{162}\approx1.25}.
$$

#### 6. Interpret the result {#fc-dice-duel-dynamics-s6}

The game is fair: each team wins equally often, and the expected signed payoff is zero. Ties are common, about one game in four, because small equal gaps at both ends of the sorted rolls are likely. When a team does win, the margin is usually 1 or 2.

</div>
</div>


<div class="fc-card" id="dice-paradox-puzzle" data-title="Dice Paradox Puzzle" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 13</span><span class="fc-title">Dice Paradox Puzzle</span></div>
<div class="fc-question" markdown="1">

A six-sided die with faces 1 through 6 is weighted so that, for each of the numbers 2, 3, 4, 5 and 6, the probability of rolling that number once equals the probability of getting that number as the sum of two rolls. Let $$p_1$$ be the probability of rolling a 1. Then $$p_1$$ is the unique positive root of an equation $$\sum_{k=1}^6c_kp_1^k=1$$ for certain real coefficients $$c_1,\ldots,c_6$$. Determine $$\sum_{k=1}^6c_k$$.

Assume the two rolls are independent, and the face probabilities $$p_1,\ldots,p_6$$ are positive and sum to 1.

Asked at: Citadel.
Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Write $$p_n$$ for the probability of face $$n$$. The sum of two rolls equals $$n$$ only if both rolls are smaller than $$n$$. Write $$p_n$$ as a sum of products $$p_ip_{n-i}$$.
2. Starting from $$p_2$$, express each $$p_n$$ as a multiple of a power of $$p_1$$.
3. Do you recognize the sequence of multipliers?
4. The probabilities sum to 1. Read off the coefficients $$c_k$$ and add them.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Write the condition as a recurrence {#fc-dice-paradox-puzzle-s1}

For $$n=2,\ldots,6$$, a sum of $$n$$ requires two faces $$i$$ and $$n-i$$, each at least 1:

$$
p_n=\sum_{i=1}^{n-1}p_ip_{n-i}.
$$

#### 2. Solve for each face in terms of p₁ {#fc-dice-paradox-puzzle-s2}

$$
\begin{aligned}
p_2&=p_1^2,\\
p_3&=2p_1p_2=2p_1^3,\\
p_4&=2p_1p_3+p_2^2=5p_1^4,\\
p_5&=2p_1p_4+2p_2p_3=14p_1^5,\\
p_6&=2p_1p_5+2p_2p_4+p_3^2=42p_1^6.
\end{aligned}
$$

#### 3. Recognize the Catalan numbers {#fc-dice-paradox-puzzle-s3}

The multipliers $$1,1,2,5,14,42$$ are the Catalan numbers $$C_0,\ldots,C_5$$. They satisfy $$C_m=\sum_{i=0}^{m-1}C_iC_{m-1-i}$$, which is exactly the recurrence of Step 1 with $$p_n=C_{n-1}p_1^n$$.

#### 4. Use the normalization {#fc-dice-paradox-puzzle-s4}

The six probabilities sum to 1:

$$
p_1+p_1^2+2p_1^3+5p_1^4+14p_1^5+42p_1^6=1.
$$

The left side increases from 0 as $$p_1$$ increases, so there is exactly one positive root. The coefficients are $$c_k=C_{k-1}$$.

#### 5. Calculate the answer {#fc-dice-paradox-puzzle-s5}

$$
\sum_{k=1}^6c_k=1+1+2+5+14+42=\boxed{65}.
$$

#### 6. Interpret the result {#fc-dice-paradox-puzzle-s6}

The condition “one roll looks like the sum of two rolls” forces the face probabilities to follow the Catalan recurrence. This is the same recurrence that counts bracketings and binary trees, which appear whenever a quantity splits into two independent parts in all possible ways.

</div>
</div>


<div class="fc-card" id="dice-strategy-quest" data-title="Dice Strategy Quest" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 14</span><span class="fc-title">Dice Strategy Quest</span></div>
<div class="fc-question" markdown="1">

A fair 20-sided die starts showing 1, and you have 100 moves. Each move is either **roll**, which replaces the top face with a uniform random number from 1 to 20, or **take**, which adds the top face to your score without changing it. Commit to a threshold $$n$$ from 1 to 20: keep rolling until the die shows at least $$n$$. The move that first reaches the threshold counts as both a roll and a take, and every remaining move takes the same value. So if the threshold is reached on roll $$R$$, you score that value $$101-R$$ times. Which threshold maximizes the expected total score, and what is that score?

Assume rolls are independent, and if the threshold is never reached within 100 moves, the score is 0.

Asked at: Optiver.
Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. For threshold $$n$$, what is the chance $$p$$ that a roll reaches it, and the average value $$\mathbb E[V]$$ of the roll that does?
2. The value reached and the number of rolls $$R$$ are independent. Write the expected score as $$\mathbb E[V]\times\mathbb E[(101-R)^+]$$.
3. Write $$(101-R)^+$$ as a sum of indicators $$1\{R\le m\}$$ and sum the geometric probabilities.
4. Compare neighboring thresholds.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Describe one block of rolling {#fc-dice-strategy-quest-s1}

With threshold $$n$$, a roll reaches it with probability $$p=\frac{21-n}{20}$$. The value reached is uniform on $$n,\ldots,20$$, so

$$
\mathbb E[V]=\frac{n+20}2.
$$

$$R$$ is geometric with success probability $$p$$, independent of $$V$$.

#### 2. Compute the expected number of takes {#fc-dice-strategy-quest-s2}

$$(101-R)^+=\sum_{m=1}^{100}1\{R\le m\}$$, so with $$q=1-p$$,

$$
\mathbb E[(101-R)^+]=\sum_{m=1}^{100}(1-q^m)=100-\frac q{1-q}\left(1-q^{100}\right).
$$

#### 3. Compare thresholds {#fc-dice-strategy-quest-s3}

The factor $$q^{100}$$ is negligible for these thresholds. The expected score is about $$\mathbb E[V]\left(100-\frac qp\right)$$:

| $$n$$ | $$\mathbb E[V]$$ | $$\frac qp$$ | Expected score |
|---:|---:|---:|---:|
| 16 | 18 | 3 | 1746 |
| 17 | 18.5 | 4 | 1776 |
| 18 | 19 | $$\frac{17}3$$ | 1792.33 |
| 19 | 19.5 | 9 | 1774.5 |
| 20 | 20 | 19 | 1620 |

#### 4. State the answer {#fc-dice-strategy-quest-s4}

The best threshold is $$n=18$$, with expected score

$$
19\left[100-\frac{17}3\left(1-\left(\tfrac{17}{20}\right)^{100}\right)\right]\approx\boxed{1792.33}.
$$

#### 5. Interpret the result {#fc-dice-strategy-quest-s5}

Each extra roll spent searching costs one take of the final value, roughly 19 points. Raising the threshold from 18 to 19 improves the average value by only 0.5 per take but costs about 3.3 extra rolls on average, which is not worth it. The best threshold balances a higher value per take against fewer takes.

</div>
</div>


<div class="fc-card" id="drunken-seat-chaos" data-title="Drunken Seat Chaos" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 15</span><span class="fc-title">Drunken Seat Chaos</span></div>
<div class="fc-question" markdown="1">

100 passengers board a plane with 100 seats in order; passenger $$i$$ has a ticket for seat $$i$$. The first passenger is drunk and takes a uniformly random seat. Each later passenger takes their own seat if it is free, and otherwise a uniformly random free seat. You are the last passenger. What is the probability that you get your own seat?

Assume all random choices are uniform over the free seats.

Asked at: IMC.

Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Whenever someone is displaced and chooses at random, the process ends for good the moment someone takes seat 1 or seat 100. Why?
2. At every random choice, compare the chance of taking seat 1 with the chance of taking seat 100.
3. Which of the two seats is left for the last passenger?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Only seats 1 and 100 matter {#fc-drunken-seat-chaos-s1}

If a displaced passenger takes seat 1, everyone after them finds their own seat free, and you get seat 100. If someone takes seat 100, you will end up in seat 1. Any other choice just displaces a later passenger, who chooses again.

#### 2. The two seats are treated symmetrically {#fc-drunken-seat-chaos-s2}

Every random choice is uniform over the free seats, and seats 1 and 100 are both free until one of them is taken. So at each random choice, seat 1 and seat 100 are equally likely to be picked.

#### 3. State the answer {#fc-drunken-seat-chaos-s3}

When you board, exactly one of seats 1 and 100 is free, and each is equally likely:

$$
P(\text{your own seat})=\boxed{\frac12}.
$$

#### 4. Interpret the result {#fc-drunken-seat-chaos-s4}

The answer does not depend on the number of passengers (as long as there are at least 2). The long chain of displacements hides a simple race between two seats.

</div>
</div>


<div class="fc-card" id="duplicated-data-mystery" data-title="Duplicated Data Mystery" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 16</span><span class="fc-title">Duplicated Data Mystery</span></div>
<div class="fc-question" markdown="1">

Answer each of the following about ordinary least squares with an intercept:

1. A regression has $$R^2=0.56$$. If every data point is duplicated and the regression is rerun, what is the new $$R^2$$? Answer $$-1$$ if it cannot be determined. (Squarepoint Capital, Two Sigma)
2. A regression has $$R^2=0.48$$. If every value in every data point is doubled, for example $$(2,5)$$ becomes $$(4,10)$$, what is the new $$R^2$$? (Squarepoint Capital)
3. Regressing $$y$$ on $$x_1$$ alone gives $$R^2=0.05$$, and on $$x_2$$ alone also $$0.05$$. What is the smallest upper bound on $$R^2$$ for regressing $$y$$ on both $$x_1$$ and $$x_2$$? (Squarepoint Capital)
4. In the same setting, what is the greatest lower bound on $$R^2$$ for the regression on both? (Squarepoint Capital, Two Sigma)

Assume all variables have non-zero variance.

Difficulty: Hard (part 1 medium, part 2 easy, part 3 hard, part 4 medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Duplicating and scaling:** $$R^2$$ is a ratio of sums of squares. What happens to every sum of squares when each point appears twice, or when every value is doubled?
2. **Adding a predictor:** Can the fit get worse when you add a predictor? What if $$x_2$$ is just a copy of $$x_1$$?
3. **Upper bound:** Try $$x_1=y+w$$ and $$x_2=y-w$$ for a noise variable $$w$$ independent of $$y$$. What is $$x_1+x_2$$?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Duplicated data | $$0.56$$ |
| 2. Doubled values | $$0.48$$ |
| 3. Upper bound with two predictors | $$1$$ |
| 4. Lower bound with two predictors | $$0.05$$ |

#### 1. Duplicating the data {#fc-duplicated-data-mystery-s1}

Duplicating every point doubles every sum of squares, and the fitted line stays the same. $$R^2=1-\frac{SSE}{SST}$$ is a ratio, so it is unchanged: $$\boxed{0.56}$$.

#### 2. Doubling every value {#fc-duplicated-data-mystery-s2}

Doubling $$x$$ and $$y$$ scales the fit but not its quality: residuals and total deviations both double, so their squares grow by the same factor 4. $$R^2$$ is unchanged: $$\boxed{0.48}$$.

#### 3. The lower bound {#fc-duplicated-data-mystery-s3}

Adding a predictor can never increase the residual sum of squares, so $$R^2\ge0.05$$. It can stay at 0.05, for example when $$x_2=x_1$$. The greatest lower bound is $$\boxed{0.05}$$.

#### 4. The upper bound {#fc-duplicated-data-mystery-s4}

Let $$y$$ and $$w$$ be independent with $$\operatorname{Var}(w)=19\operatorname{Var}(y)$$, and set $$x_1=y+w$$, $$x_2=y-w$$. Each alone has squared correlation with $$y$$ equal to $$\frac{\operatorname{Var}y}{\operatorname{Var}y+\operatorname{Var}w}=0.05$$. But $$x_1+x_2=2y$$, so together they predict $$y$$ perfectly. The bound is $$\boxed{1}$$.

#### 5. Interpret the result {#fc-duplicated-data-mystery-s5}

Two weak predictors can be very strong together when their errors cancel. This is why individual $$R^2$$ values say little about a combined model.

</div>
</div>


<div class="fc-card" id="egg-drop-challenge" data-title="Egg Drop Challenge" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 17</span><span class="fc-title">Egg Drop Challenge</span></div>
<div class="fc-question" markdown="1">

You have two identical eggs and a building with 100 floors. You want to find the highest floor from which an egg can be dropped without breaking. What is the smallest number of drops that guarantees finding it in the worst case?

Assume an egg that survives can be reused, a broken egg cannot, the critical floor could be any of the floors (or none), and the eggs behave identically.

**Variant (Akuna Capital, Transmarket Group, Worldquant):** With 3 eggs and at most 9 drops, what is the largest number of floors $$n$$ for which you can always find the critical floor?

Asked at: Optiver, Akuna Capital, Transmarket Group, Worldquant.
Difficulty: Hard (main question hard, new-firm variants hard).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. With one egg left, what is the only safe strategy?
2. With two eggs and at most $$d$$ drops, if the first egg breaks on the first drop, how many floors below can the second egg check?
3. Find how many floors $$d$$ drops can cover in total, and find the smallest $$d$$ that covers 100.
4. Describe the floors for the first egg’s drops.
5. **Variants:** With $$e$$ eggs and $$d$$ drops, the floors you can handle satisfy $$f(d,e)=1+f(d-1,e-1)+f(d-1,e)$$ for the dropped floor, the floors below and the floors above.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. One egg left {#fc-egg-drop-challenge-s1}

With one egg, you must test floors one by one from the lowest untested floor upward, because a break ends your testing.

#### 2. Count what d drops can cover {#fc-egg-drop-challenge-s2}

Let $$f(d)$$ be the most floors that $$d$$ drops with two eggs can handle. Drop the first egg from floor $$d$$. If it breaks, the second egg checks floors 1 to $$d-1$$ in the remaining $$d-1$$ drops. If it survives, you have $$d-1$$ drops and two eggs for the floors above. So

$$
f(d)=d+f(d-1),\qquad f(d)=1+2+\cdots+d=\frac{d(d+1)}2.
$$

#### 3. Find the smallest d {#fc-egg-drop-challenge-s3}

We need $$\frac{d(d+1)}2\ge100$$. Since $$\frac{13\times14}2=91<100$$ and $$\frac{14\times15}2=105\ge100$$,

$$
\boxed{14\text{ drops}}.
$$

#### 4. Give the strategy {#fc-egg-drop-challenge-s4}

Drop the first egg from floors 14, 27, 39, 50, 60, 69, 77, 84, 90, 95, 99, 100, reducing the step by one each time. If it breaks, test the floors in the last gap one by one with the second egg. Every path uses at most 14 drops.

#### 5. Why equal steps are worse {#fc-egg-drop-challenge-s5}

Dropping every 10 floors seems natural, but it can take 10 drops for the first egg plus 9 for the second, 19 in total. Shrinking the steps balances the worst cases: each extra drop of the first egg is paid for by one fewer floor to check with the second.

#### 6. Variant: three eggs {#fc-egg-drop-challenge-s6}

The number of floors that $$d$$ drops and $$e$$ eggs can handle is $$\sum_{i=1}^e\binom di$$. With 3 eggs and 9 drops,

$$
\binom91+\binom92+\binom93=9+36+84=\boxed{129}.
$$

With 2 eggs this formula gives $$\frac{d(d+1)}2$$, matching Step 2.

</div>
</div>


<div class="fc-card" id="even-quest-rolls" data-title="Even Quest Rolls" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 18</span><span class="fc-title">Even Quest Rolls</span></div>
<div class="fc-question" markdown="1">

You roll a fair six-sided die until you get a 6. Given that every roll was even, what is the expected number of rolls, including the 6?

Assume rolls are independent.

Asked at: Optiver.
Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Rolls of 2 and 4 keep the condition alive but do not end the game. Rolls of 1, 3, 5 and 6 are different: each one ends the question, one way or another.
2. Let $$T$$ be the first roll that shows 1, 3, 5 or 6. Express “all rolls were even and the game ended at a 6” in terms of $$T$$.
3. Is the value shown at time $$T$$ independent of $$T$$ itself? Use this to find $$\mathbb E[T\mid\text{condition}]$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Restate the condition {#fc-even-quest-rolls-s1}

Let $$T$$ be the first roll showing 1, 3, 5 or 6. Every roll before $$T$$ is a 2 or a 4. All rolls are even and the game ends at a 6 exactly when the roll at time $$T$$ is a 6. In that case the game lasts exactly $$T$$ rolls.

#### 2. Find the distribution of T {#fc-even-quest-rolls-s2}

Each roll is in $$\{1,3,5,6\}$$ with probability $$\frac46=\frac23$$, so $$T$$ is geometric with mean $$\frac32$$.

#### 3. Use independence {#fc-even-quest-rolls-s3}

Given that a roll is in $$\{1,3,5,6\}$$, it is a 6 with probability $$\frac14$$, whatever the time $$T$$. So the event “the roll at $$T$$ is a 6” is independent of $$T$$, and conditioning on it does not change $$T$$’s distribution:

$$
\mathbb E[\text{rolls}\mid\text{all even}]=\mathbb E[T]=\boxed{\frac32}.
$$

A simulation with 300,000 games gives about 1.497.

#### 4. Why the answer is not 3 {#fc-even-quest-rolls-s4}

The tempting argument says: given all rolls are even, each roll is 2, 4 or 6 with equal probability, so the wait for a 6 is geometric with mean 3. That conditions each roll separately, but the condition is on the whole sequence. Long sequences have many chances to show an odd number, so conditioning on “all even” heavily favors short games. Rolling a 6 quickly is the most likely way to avoid odd numbers.

</div>
</div>


<div class="fc-card" id="ferry-flux" data-title="Ferry Flux" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 19</span><span class="fc-title">Ferry Flux</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. A ferry starts with an unknown number of passengers. At the first stop, $$\frac34$$ of them get off and 7 new passengers board. The same thing happens at 2 more stops, after which the ferry reaches its final destination. What is the minimum number of passengers that could be on board at the end?
2. A bus starts with a whole number of passengers. At each stop, three quarters of them get off, and then exactly 7 new passengers board. This repeats for an indefinite number of stops, and the number of passengers must be a whole number after every stop. What is the smallest possible starting number?

Assume the number getting off at each stop is a whole number, so the count before each stop must be divisible by 4, and the starting count is a non-negative integer.

Asked at: Jane Street, SIG, IMC.
Difficulty: Hard (part 1 medium, part 2 hard).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Three stops:** Write the update rule $$x\mapsto\frac x4+7$$. Which counts must be divisible by 4?
2. **Three stops:** Work backward from the end. What is the smallest possible count before the last stop, given that it is at least 7 and divisible by 4?
3. **Indefinite stops:** Find the fixed point $$c$$ of the update rule, and show that the distance from $$c$$ is divided by 4 at every stop.
4. **Indefinite stops:** Multiply by 3 to work with integers. What must be true of $$3x_0-28$$ for the count to stay a whole number forever?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---|
| 1. Three stops | Minimum final count $$10$$, starting from $$52$$ |
| 2. Indefinitely many stops | No whole number works |

Let $$x_k$$ be the number of passengers after $$k$$ stops. Each stop applies

$$
x_{k+1}=\frac{x_k}4+7,
$$

and $$x_k$$ must be divisible by 4 before each stop.

#### 1. Bound the counts before the last stop {#fc-ferry-flux-s1}

Every count after a stop is at least 7, because 7 people board. The counts before stops 2 and 3, namely $$x_1$$ and $$x_2$$, must also be divisible by 4. So each is at least 8.

#### 2. Work backward through the three stops {#fc-ferry-flux-s2}

- $$x_2$$ must be divisible by 4. Since $$x_2=\frac{x_1}4+7$$, this requires $$\frac{x_1}4\equiv1\pmod4$$, so $$x_1=4,20,36,\ldots$$ Combined with $$x_1\ge8$$, the smallest choice is $$x_1=20$$.
- Then $$x_2=5+7=12$$, which is divisible by 4.
- Finally, $$x_3=3+7=10$$.

Working back one more step, $$x_1=20$$ requires $$x_0=4(20-7)=52$$, which is divisible by 4. The trip is

$$
52\ \longrightarrow\ 20\ \longrightarrow\ 12\ \longrightarrow\ 10.
$$

Any smaller final count would need $$x_2=8$$, which forces $$x_1=4$$, below the minimum of 8. Therefore, the minimum final count is

$$
\boxed{10}.
$$

#### 3. Find the fixed point for indefinite stops {#fc-ferry-flux-s3}

A count $$c$$ that never changes satisfies $$c=\frac c4+7$$, so

$$
c=\frac{28}3.
$$

Subtracting this from the update rule gives

$$
x_{k+1}-\frac{28}3=\frac14\left(x_k-\frac{28}3\right).
$$

Multiplying by 3 to clear the fraction,

$$
3x_{k+1}-28=\frac{3x_k-28}4,\qquad\text{so}\qquad 3x_k-28=\frac{3x_0-28}{4^k}.
$$

#### 4. Show that no starting number works {#fc-ferry-flux-s4}

If every $$x_k$$ is a whole number, then $$3x_k-28$$ is an integer for every $$k$$. That means $$3x_0-28$$ is divisible by $$4^k$$ for every $$k$$. The only integer divisible by every power of 4 is 0, so

$$
3x_0=28,
$$

which has no whole-number solution. Therefore,

$$
\boxed{\text{no starting number keeps the count whole for indefinitely many stops}}.
$$

The question as stated has no answer.

#### 5. What the indefinite version can mean {#fc-ferry-flux-s5}

The same argument shows how many stops a starting number can survive: surviving $$k$$ stops requires $$4^k\mid3x_0-28$$. For example, 3 stops require $$3x_0\equiv28\pmod{64}$$, whose smallest solution is $$x_0=52$$, matching Part 1. Each extra stop multiplies the required divisibility by 4, so every starting number eventually fails, and no single number works forever. If the question intends a fixed, finite number of stops, use this condition with that number.

</div>
</div>


<div class="fc-card" id="flip-fate-fortune" data-title="Flip Fate Fortune" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 20</span><span class="fc-title">Flip Fate Fortune</span></div>
<div class="fc-question" markdown="1">

You start with 100 dollars. A fair coin is tossed 10 times. Each heads adds 1 dollar to your current amount; each tails replaces your current amount by its reciprocal. What is the expected amount after the ten tosses?

Assume the tosses are independent.

Asked at: Akuna Capital.

Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. What is the amount if there are no tails at all? How likely is that?
2. After any tails, the amount is reset to a reciprocal, so it is small. What does the final amount depend on after the **last** tails?
3. The exact value needs all $$2^{10}$$ sequences. Set up a short computation, or bound the answer by thinking about the last run of heads.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. The case with no tails {#fc-flip-fate-fortune-s1}

Ten heads give $$110$$, with probability $$\frac1{1024}$$, contributing about 0.11.

#### 2. What happens after the last tails {#fc-flip-fate-fortune-s2}

The final amount is the reciprocal of the amount just before the last tails, plus 1 for each heads after it. If the amount before the last tails was large, its reciprocal is tiny; if it was itself a small reciprocal (for example two tails in a row), the reciprocal is large. So the answer depends on the whole sequence, not just the final run of heads.

#### 3. Compute the exact expectation {#fc-flip-fate-fortune-s3}

The reciprocals interact in a complicated way, so the reliable route is to evaluate all $$2^{10}$$ sequences exactly:

```python
from fractions import Fraction as F
from itertools import product

total = F(0)
for flips in product((0, 1), repeat=10):     # 1 = heads, 0 = tails
    v = F(100)
    for h in flips:
        v = v + 1 if h else 1 / v
    total += v
print(float(total / 1024))   # exact enumeration, not a simulation
```

This gives

$$
\mathbb E[\text{final amount}]\approx\boxed{10.81}.
$$

#### 4. Interpret the result {#fc-flip-fate-fortune-s4}

The starting 100 dollars barely matters: the first tails turns it into $$\frac1{100}$$. A tails right after a long-ago tails, though, takes the reciprocal of a small number and can create a large amount, which is why the answer is well above the average length of the final run of heads.

</div>
</div>


<div class="fc-card" id="fueling-odyssey" data-title="Fueling Odyssey" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 21</span><span class="fc-title">Fueling Odyssey</span></div>
<div class="fc-question" markdown="1">

$$N$$ fuel caches lie around a circular route, each with a non-negative amount of fuel, and together they hold exactly enough fuel to drive one full lap. Show that there is a cache at which a traveler with an empty tank can start and complete the lap without running out of fuel.

Assume the traveler picks up all the fuel at each cache as they pass it, and fuel use is proportional to distance.

Asked at: Worldquant.

Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Pretend you may carry a negative amount of fuel. Start anywhere and track your fuel level around the whole lap. What is it at the end?
2. Where along the lap is your fuel level at its lowest?
3. What happens if you start the real trip at the cache right after that lowest point?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Allow negative fuel {#fc-fueling-odyssey-s1}

Start at any cache with an empty tank and drive one full lap, allowing the fuel level to go negative. Since the total fuel equals the total need, the level returns to 0 at the end.

#### 2. Find the lowest point {#fc-fueling-odyssey-s2}

The fuel level, recorded just before each pickup, reaches a minimum value $$m\le0$$ at some cache $$C$$.

#### 3. Start at the lowest point {#fc-fueling-odyssey-s3}

Start the real trip at $$C$$, with an empty tank. Compared with the imaginary trip, your fuel level at every point is shifted up by $$-m$$, because you are effectively starting from the lowest level. Since $$m$$ was the minimum, every shifted level is at least $$m-m=0$$, so you never run out.

#### 4. State the answer {#fc-fueling-odyssey-s4}

$$
\boxed{\text{start at the cache where the imaginary fuel level is lowest}}.
$$

#### 5. Interpret the result {#fc-fueling-odyssey-s5}

The argument also gives an algorithm: one pass around the route finds the minimum, so the starting cache can be found in linear time. It is the classic “gas station” problem.

</div>
</div>


<div class="fc-card" id="glove-harmony-quandary" data-title="Glove Harmony Quandary" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 22</span><span class="fc-title">Glove Harmony Quandary</span></div>
<div class="fc-question" markdown="1">

You have 5 pairs of gloves numbered 1 to 5, ten gloves in all. They are paired up uniformly at random. What is the probability that in every pair, the two numbers differ by at most 1?

Assume every way of splitting the 10 gloves into 5 pairs is equally likely.

Asked at: Five Rings.

Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. How many ways are there to split 10 items into 5 pairs?
2. Picture the numbers 1 to 5 in a line. A good pairing either keeps both gloves of a number together, or joins both gloves of $$k$$ with both gloves of $$k+1$$. Why can’t a single glove cross from $$k$$ to $$k+1$$?
3. Count good pairings like tilings of a strip of length 5 by squares and dominoes, and remember how many ways a domino can be paired.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Count all pairings {#fc-glove-harmony-quandary-s1}

The number of ways to split 10 gloves into pairs is $$9\times7\times5\times3\times1=945$$.

#### 2. Describe the good pairings {#fc-glove-harmony-quandary-s2}

Look at the boundary between numbers $$k$$ and $$k+1$$. The gloves numbered at most $$k$$ are $$2k$$, an even number, so an even number of pairs cross this boundary: 0 or 2. If 2 pairs cross, both gloves of $$k$$ are paired with both gloves of $$k+1$$ (2 ways). So a good pairing is a tiling of the numbers 1 to 5 by **monominoes** (a number paired with itself, 1 way) and **dominoes** (two adjacent numbers cross-paired, 2 ways).

#### 3. Count the tilings {#fc-glove-harmony-quandary-s3}

With $$T(n)$$ the weighted count for $$n$$ numbers, $$T(n)=T(n-1)+2T(n-2)$$, $$T(0)=T(1)=1$$:

$$
T(2)=3,\quad T(3)=5,\quad T(4)=11,\quad T(5)=21.
$$

An exhaustive check over all 945 pairings confirms 21.

#### 4. Calculate the probability {#fc-glove-harmony-quandary-s4}

$$
P=\frac{21}{945}=\boxed{\frac1{45}}.
$$

</div>
</div>


<div class="fc-card" id="handshake-couples" data-title="Handshake Couples" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 23</span><span class="fc-title">Handshake Couples</span></div>
<div class="fc-question" markdown="1">

At a party of married couples, nobody shakes their own hand or their spouse’s, and each pair shakes hands at most once. Answer each of the following:

1. There are 15 couples. Among the 30 people, 29 have different handshake counts. How many hands did the 30th person shake? (Jane Street)
2. You and your partner host eight other couples. You ask everyone except yourself how many hands they shook, and all 17 answers differ. How many hands did your partner shake? (Citadel)

Assume handshakes are mutual. The Citadel source does not state its question; the standard one is used.

Difficulty: Hard (part 1 hard, part 2 hard).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. What is the largest possible handshake count? How many values are possible, and which ones must the different answers use?
2. The person with the largest count shook hands with everyone except their spouse. Who must have the count 0?
3. Remove that couple. How do everyone else’s counts change? Repeat until one couple is left.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. 15 couples | $$14$$ |
| 2. Nine couples, your partner | $$8$$ |

#### 1. The possible counts {#fc-handshake-couples-s1}

With $$n$$ couples, each person can shake at most $$2n-2$$ hands, so the counts lie in $$0,1,\ldots,2n-2$$: $$2n-1$$ values. In both parts, $$2n-1$$ people give different answers, so they use **every** value exactly once.

#### 2. Pair the largest with the smallest {#fc-handshake-couples-s2}

The person with $$2n-2$$ handshakes greeted everyone except their spouse, so everyone else shook at least one hand. The person with 0 must therefore be that spouse.

#### 3. Peel off couples {#fc-handshake-couples-s3}

Remove that couple. Every remaining person lost exactly one handshake, the one with the person who had the maximum. The situation repeats with one fewer couple, so the couples pair up the counts $$(2n-2,0)$$, $$(2n-3,1)$$, and so on, each pair adding up to $$2n-2$$.

#### 4. Find the leftover count {#fc-handshake-couples-s4}

The only value that cannot be paired with a different one is the middle value $$n-1$$. It belongs to the one person left among those asked, who is married to the remaining unasked person. That person, too, ends with $$n-1$$ handshakes, losing one at each removal.

#### 5. Apply to both parts {#fc-handshake-couples-s5}

- **15 couples:** the 30th person shook $$\boxed{14}$$ hands.
- **9 couples:** your partner shook $$\boxed{8}$$ hands, and so did you.

#### 6. Interpret the result {#fc-handshake-couples-s6}

The answer is always half the maximum. The symmetry of “largest pairs with smallest” leaves exactly one unpaired middle value, and it can only belong to the couple at the center of the puzzle.

</div>
</div>


<div class="fc-card" id="heads-marathon" data-title="Heads Marathon" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 24</span><span class="fc-title">Heads Marathon</span></div>
<div class="fc-question" markdown="1">

Thirty people each flip their own fair coin 162 times. What is the expected value of the longest unbroken run of heads among all 30 people?

Assume all flips are independent. Each person’s flips form a separate sequence, so a run cannot continue from one person’s flips into another’s, and the answer is the expected maximum over the 30 longest runs.

Asked at: Jane Street.
Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Let $$L$$ be the longest run of heads for one person, and $$M$$ the maximum over all 30 people. Express $$P(M<k)$$ in terms of $$P(L<k)$$.
2. For a non-negative integer variable, use the tail-sum formula:

   $$
   \mathbb E[M]=\sum_{k\ge1}P(M\ge k).
   $$

3. To find $$P(L<k)$$, track the length of the current run of heads as the flips are made. Which transitions are allowed if no run may reach length $$k$$?
4. The recursion is easy to evaluate numerically. As a sanity check, how long a run of heads would you expect in about 4,860 flips?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

Let:

- $$L$$: the longest run of heads in one person’s 162 flips.
- $$M$$: the longest run among all 30 people.

#### 1. Reduce the maximum to one person {#fc-heads-marathon-s1}

The 30 sequences are independent, and $$M<k$$ exactly when **every** person’s longest run is below $$k$$. Therefore,

$$
P(M<k)=P(L<k)^{30}.
$$

#### 2. Apply the tail-sum formula {#fc-heads-marathon-s2}

For a non-negative integer variable,

$$
\mathbb E[M]=\sum_{k\ge1}P(M\ge k)=\sum_{k\ge1}\left[1-P(L<k)^{30}\right].
$$

#### 3. Compute P(L < k) with a run-length recursion {#fc-heads-marathon-s3}

Fix $$k$$. While flipping, record the length $$r$$ of the current run of heads, which must stay below $$k$$. Each flip moves the state as follows:

- **Tails** (probability $$\frac12$$): $$r$$ resets to 0.
- **Heads** (probability $$\frac12$$): $$r$$ becomes $$r+1$$, which is allowed only if $$r+1<k$$.

Start with $$r=0$$ and apply 162 flips. The total probability remaining in the allowed states is $$P(L<k)$$. This is an exact calculation, but it has 162 steps for each $$k$$, so it is best done with a short program:

```python
def prob_longest_below(n, k):
    # exact probability that n fair flips contain no run of k heads
    dist = [0.0] * k
    dist[0] = 1.0
    for _ in range(n):
        new = [0.0] * k
        for r, p in enumerate(dist):
            new[0] += p / 2              # tails resets the run
            if r + 1 < k:
                new[r + 1] += p / 2      # heads extends the run
        dist = new
    return sum(dist)

E = sum(1 - prob_longest_below(162, k) ** 30 for k in range(1, 163))
print(E)  # exact recurrence, not a simulation
```

#### 4. State the answer {#fc-heads-marathon-s4}

$$
\mathbb E[M]=\boxed{\approx11.49}.
$$

The distribution of $$M$$ is concentrated near this value:

| $$k$$ | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $$P(M=k)$$ | 0.093 | 0.222 | 0.248 | 0.186 | 0.113 | 0.062 | 0.033 |

A Monte Carlo check with 4,000 simulated groups gives an average of about 11.45, consistent with the exact value.

#### 5. Check the size with a rule of thumb {#fc-heads-marathon-s5}

For one person the same method gives $$\mathbb E[L]\approx6.68$$. A useful approximation for the longest run of heads in $$N$$ fair flips is

$$
\log_2\frac N2+\frac{\gamma}{\ln2}-\frac12,
$$

where $$\gamma\approx0.577$$. With $$N=162$$ it gives about 6.67. Combining all $$30\times162=4860$$ flips gives about 11.58, slightly above the exact 11.49, because runs cannot cross from one person’s sequence to the next.

#### 6. Interpret the result {#fc-heads-marathon-s6}

The longest run grows only logarithmically. Multiplying the number of flips by 30 adds only $$\log_2 30\approx4.9$$ to the typical longest run, which is why the answer rises from about 6.7 for one person to about 11.5 for thirty.

</div>
</div>


<div class="fc-card" id="high-rollers-expectation" data-title="High Rollers Expectation" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 25</span><span class="fc-title">High Rollers Expectation</span></div>
<div class="fc-question" markdown="1">

$$X$$ and $$Y$$ are identically distributed normal random variables. What is the expected value of $$X$$ given that $$X$$ is larger than $$Y$$?

Assume $$X$$ and $$Y$$ are independent, each $$N(\mu,\sigma^2)$$ with $$\sigma>0$$.

Asked at: Citadel.
Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Write $$X$$ as $$\frac{X+Y}2+\frac{X-Y}2$$.
2. For independent normals with equal variance, are $$X+Y$$ and $$X-Y$$ independent? Check their covariance.
3. Conditioning on $$X>Y$$ only involves $$X-Y$$. Find $$\mathbb E[X-Y\mid X-Y>0]$$ using the mean absolute value of a centered normal.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

Let $$S=X+Y$$ and $$D=X-Y$$, so $$X=\frac S2+\frac D2$$.

#### 1. Show that S and D are independent {#fc-high-rollers-expectation-s1}

$$S$$ and $$D$$ are jointly normal, and

$$
\operatorname{Cov}(S,D)=\operatorname{Var}(X)-\operatorname{Var}(Y)=0.
$$

Uncorrelated jointly normal variables are independent. So conditioning on $$D>0$$ does not change $$S$$: $$\mathbb E[S\mid D>0]=2\mu$$.

#### 2. Find the conditional mean of D {#fc-high-rollers-expectation-s2}

$$D\sim N(0,2\sigma^2)$$ is symmetric, so

$$
\mathbb E[D\mid D>0]=\mathbb E|D|=\sqrt2\sigma\sqrt{\frac2\pi}=\frac{2\sigma}{\sqrt\pi}.
$$

#### 3. Combine {#fc-high-rollers-expectation-s3}

$$
\mathbb E[X\mid X>Y]=\frac{2\mu}2+\frac12\cdot\frac{2\sigma}{\sqrt\pi}=\boxed{\mu+\frac\sigma{\sqrt\pi}\approx\mu+0.564\,\sigma}.
$$

A simulation with standard normals gives about 0.562, against $$\frac1{\sqrt\pi}\approx0.564$$.

#### 4. Interpret the result {#fc-high-rollers-expectation-s4}

$$\mathbb E[X\mid X>Y]$$ is the expected value of the larger of two independent draws, $$\mathbb E[\max(X,Y)]$$, because $$X$$ is the larger when $$X>Y$$ and the two cases are symmetric. Knowing that $$X$$ won the comparison lifts its expectation by about 0.56 standard deviations.

</div>
</div>


<div class="fc-card" id="king-flip-countdown" data-title="King Flip Countdown" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 26</span><span class="fc-title">King Flip Countdown</span></div>
<div class="fc-question" markdown="1">

A dealer shuffles 10 standard decks together: 520 cards, with 40 of each rank. He turns cards over one at a time from the top, and the game ends when the fifth king appears. You win if your guess of the total number of cards turned over (including the fifth king) is closest to the actual number. What should you guess to maximize your chance of winning? Note that this is not the same as the expected value.

Assume a perfect shuffle, so every arrangement of the 520 cards is equally likely, and your guess should be the single most likely value.

Asked at: Citadel.
Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Let $$N$$ be the position of the fifth king. For $$N=n$$, the $$n$$th card must be a king, and exactly 4 of the first $$n-1$$ cards must be kings. Write $$P(N=n)$$ with binomial coefficients.
2. To find the most likely $$n$$, compare consecutive probabilities: when is $$P(N=n+1)\ge P(N=n)$$?
3. Simplify the ratio to a linear inequality in $$n$$.
4. For comparison, the expected position follows from splitting the 480 non-kings into 41 gaps around the kings.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Write the distribution {#fc-king-flip-countdown-s1}

Choose which 4 of the first $$n-1$$ cards are kings, and which 35 of the last $$520-n$$ cards are the remaining kings:

$$
P(N=n)=\frac{\binom{n-1}4\binom{520-n}{35}}{\binom{520}{40}}.
$$

#### 2. Compare consecutive values {#fc-king-flip-countdown-s2}

$$
\frac{P(N=n+1)}{P(N=n)}=\frac{\binom n4}{\binom{n-1}4}\cdot\frac{\binom{519-n}{35}}{\binom{520-n}{35}}=\frac n{n-4}\cdot\frac{485-n}{520-n}.
$$

#### 3. Find where the probabilities stop increasing {#fc-king-flip-countdown-s3}

The ratio is at least 1 when

$$
n(485-n)\ge(n-4)(520-n)\quad\Longleftrightarrow\quad-39n\ge-2080\quad\Longleftrightarrow\quad n\le53.3.
$$

So $$P(N=n)$$ increases up to $$n=54$$ and decreases afterward. The best guess is

$$
\boxed{54},
$$

with probability about 1.65%.

#### 4. Compare with the expected value {#fc-king-flip-countdown-s4}

The 40 kings split the 480 other cards into 41 gaps, each containing $$\frac{480}{41}$$ cards on average. The fifth king comes after 5 gaps and 5 kings:

$$
\mathbb E[N]=5\times\frac{480}{41}+5=\frac{5\times521}{41}\approx63.5.
$$

#### 5. Why the guess is not the expected value {#fc-king-flip-countdown-s5}

The distribution of $$N$$ is skewed to the right: small values are bounded below by 5, but a long run without kings can push $$N$$ far out. The long right tail pulls the mean above the peak, so the most likely value, 54, sits well below the mean, 63.5. To maximize the chance of being exactly right, guess the mode, not the mean.

</div>
</div>


<div class="fc-card" id="last-roll-roulette" data-title="Last Roll Roulette" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 27</span><span class="fc-title">Last Roll Roulette</span></div>
<div class="fc-question" markdown="1">

A fair six-sided die is rolled repeatedly until the running total reaches or exceeds 1000. Which number is most likely to be the final roll?

Assume rolls are independent.

Asked at: Optiver, SIG.
Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. For the final roll to be $$k$$, where must the running total be just before it?
2. Far from the start, how likely is the running total to land on any particular value? Think about the average step size.
3. Combine the two: how does $$P(\text{final roll}=k)$$ depend on $$k$$?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Where the final roll starts {#fc-last-roll-roulette-s1}

The final roll is $$k$$ exactly when the running total is at some $$s$$ with $$1000-k\le s\le999$$ and the next roll is $$k$$. So there are $$k$$ possible starting totals for a final roll of $$k$$.

#### 2. How often a total is visited {#fc-last-roll-roulette-s2}

The running total moves forward by 3.5 on average per roll, so far from the start each particular value is hit with probability close to $$\frac1{3.5}=\frac27$$.

#### 3. Combine {#fc-last-roll-roulette-s3}

Each of the $$k$$ starting totals is visited with probability about $$\frac27$$, and then the roll is $$k$$ with probability $$\frac16$$:

$$
P(\text{final roll}=k)\approx k\times\frac27\times\frac16=\frac k{21}.
$$

So the probabilities are about $$\frac1{21},\frac2{21},\ldots,\frac6{21}$$, and the most likely final roll is

$$
\boxed{6},
$$

with probability about $$\frac27\approx28.6\%$$. An exact computation over all totals up to 1000 gives the same values to four decimal places.

#### 4. Interpret the result {#fc-last-roll-roulette-s4}

This is the inspection paradox: the roll that crosses the line is more likely to be a big one, because big rolls cover more ground and so have more ways to cross. Each face is equally likely on an ordinary roll, but not on the roll that ends the game.

</div>
</div>


<div class="fc-card" id="marble-mindgame" data-title="Marble Mindgame" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 28</span><span class="fc-title">Marble Mindgame</span></div>
<div class="fc-question" markdown="1">

Players A and B each have 100 marbles and secretly put between 1 and 100 of them into a shared box. Two marbles are then drawn from the box with replacement. For each drawn marble belonging to A, A receives $$100-a$$, where $$a$$ is the number of marbles A put in. For each drawn marble belonging to B, B receives $$100-b$$ in the same way. If both players play optimally, what are A’s expected earnings?

Assume the payments come from a third party, both players maximize their own expected earnings, the choices are whole numbers, and “optimal” means a Nash equilibrium.

Asked at: Citadel.
Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Write A’s expected earnings as a function of $$a$$ and $$b$$. How many A marbles are drawn on average?
2. Treat $$a$$ as continuous and maximize over $$a$$ for fixed $$b$$ by setting the derivative to zero.
3. The game is symmetric. Look for an equilibrium with $$a=b$$.
4. Check nearby whole numbers to find the integer equilibrium, then compute A’s earnings.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Write the expected earnings {#fc-marble-mindgame-s1}

Each draw is one of A’s marbles with probability $$\frac a{a+b}$$, so two draws give A $$\frac{2a}{a+b}$$ marbles on average. A’s expected earnings are

$$
E_A(a,b)=\frac{2a(100-a)}{a+b}.
$$

#### 2. Find A’s best response {#fc-marble-mindgame-s2}

Treating $$a$$ as continuous, set the derivative of $$\frac{a(100-a)}{a+b}$$ to zero:

$$
(100-2a)(a+b)-a(100-a)=0.
$$

#### 3. Solve the symmetric equilibrium {#fc-marble-mindgame-s3}

At a symmetric equilibrium $$a=b$$, the condition becomes

$$
(100-2a)(2a)=a(100-a)\quad\Longrightarrow\quad200-4a=100-a\quad\Longrightarrow\quad a=\frac{100}3.
$$

#### 4. Check the whole-number choice {#fc-marble-mindgame-s4}

Against $$b=33$$, A’s value of $$\frac{a(100-a)}{a+b}$$ is about 33.477 at $$a=32$$, 33.500 at $$a=33$$ and 33.493 at $$a=34$$. So $$a=33$$ is A’s best response to 33, and by symmetry $$a=b=33$$ is an equilibrium.

#### 5. Compute A’s earnings {#fc-marble-mindgame-s5}

With $$a=b=33$$, each draw is A’s with probability $$\frac12$$, so A expects one marble, worth $$100-33$$:

$$
E_A=\boxed{67}.
$$

#### 6. Interpret the result {#fc-marble-mindgame-s6}

Each player faces a trade-off: more marbles mean more draws but a smaller payment per draw. In equilibrium, each puts in about a third of their marbles. Together they would earn more by agreeing to put in just 1 marble each, earning 99 each, but each would then be tempted to add marbles, so that agreement is not stable.

</div>
</div>


<div class="fc-card" id="match-madness" data-title="Match Madness" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 29</span><span class="fc-title">Match Madness</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. In a single-elimination tournament of 8 teams, pairings in each round are random and every match is a coin flip. What is the probability that two given teams meet? (Five Rings)
2. The same with 9 teams: when the number of teams left is odd, one random team gets a bye. What is the probability that two given teams meet? (Five Rings)
3. 128 chess players of distinct ratings play a single-elimination bracket in which the higher rating always wins, with players placed in the bracket at random. What is the probability that the top two players meet in the final? (Five Rings)
4. 50 players numbered 1 to 50 play table tennis on one table: two random players start, the loser leaves, and the winner faces a new random opponent each round. The higher number always wins. What is the probability that player 49 is still in after the first 10 rounds? (Five Rings)

Assume all random choices are uniform.

Difficulty: Hard (part 1 medium, part 2 medium, part 3 medium, part 4 hard).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Random tournaments:** Count the total number of matches, and use symmetry over all pairs of teams.
2. **Seeded bracket:** The top two meet in the final exactly when they start in different halves.
3. **King of the table:** Player 49 can only lose to player 50. When do they meet in the first 10 rounds?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. 8 teams | $$\frac14$$ |
| 2. 9 teams | $$\frac29$$ |
| 3. Top two meet in the final | $$\frac{64}{127}$$ |
| 4. Player 49 survives 10 rounds | $$\frac{234}{245}\approx95.5\%$$ |

#### 1. Symmetry over pairs {#fc-match-madness-s1}

Every match eliminates one team, so $$n$$ teams play $$n-1$$ matches. Random pairings and coin-flip results treat all pairs of teams alike, and two teams meet at most once, so

$$
P(\text{meet})=\frac{n-1}{\binom n2}=\frac2n.
$$

#### 2. Parts 1 and 2 {#fc-match-madness-s2}

With 8 teams, $$\frac28=\boxed{\frac14}$$; with 9 teams (random byes keep the symmetry), $$\frac29=\boxed{\frac29}$$. Simulations give 0.250 and 0.222.

#### 3. The seeded bracket {#fc-match-madness-s3}

The best player wins every match, and so does the second best except against the best. They meet in the final exactly when they start in different halves of the bracket. Given the best player’s spot, 64 of the other 127 spots are in the other half:

$$
P=\boxed{\frac{64}{127}}.
$$

#### 4. King of the table {#fc-match-madness-s4}

After $$r$$ rounds, $$r+1$$ players have played, and the current winner is the best of them. Player 49 is eliminated in the first 10 rounds only if both 49 and 50 are among the first 11 players drawn, since whichever arrives first holds the table until the other comes. So

$$
P(\text{49 survives})=1-\frac{11\cdot10}{50\cdot49}=\boxed{\frac{234}{245}}.
$$

A simulation gives about 0.956.

</div>
</div>


<div class="fc-card" id="optimal-die-strategy" data-title="Optimal Die Strategy" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 30</span><span class="fc-title">Optimal Die Strategy</span></div>
<div class="fc-question" markdown="1">

You have a 100-sided die where the number on the top face represents the dollar amount you win. You may reroll as many times as you want, but each additional roll costs one dollar. What strategy maximizes your net winnings?

Assume the die is fair, numbered 1 through 100, successive rolls are independent, and the first roll is free. The objective is to maximize expected net winnings.

Asked at: Jane Street.
Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. After observing a roll, compare keeping its value with the expected future net payoff from paying to reroll.
2. Previous costs are already incurred under either choice, so they do not affect the decision.
3. Consider a cutoff strategy: keep the first result that is at least $$k$$. Find the probability that a roll is acceptable and the average accepted result.
4. Let $$R$$ be the expected number of additional paid rerolls just before a free or already-paid roll. Condition on whether the upcoming result is acceptable to obtain an equation for $$R$$.
5. Subtract expected reroll costs from expected final payout, then compare neighboring cutoffs to find the best one.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

The optimal strategy is

$$
\boxed{\text{Keep 87 or higher; reroll 86 or lower.}}
$$

The maximum expected net winnings for the whole game are approximately **$87.36**. This is an average, not a guaranteed payout.

#### 1. Compare stopping with continuing {#fc-optimal-die-strategy-s1}

Let $$V$$ be the **expected future net payoff just before a free or already-paid roll**, assuming optimal decisions afterward.

It includes the eventual payout minus additional costs you will incur. It excludes costs already paid.

After observing a roll $$x$$:

| Decision | Expected future net payoff |
|---|---:|
| Stop | $$x$$ |
| Pay one dollar to reroll, then play optimally | $$V-1$$ |

Rerolling returns you to the same situation, regardless of the current result. Therefore, the optimal strategy uses a cutoff:

$$
\boxed{\text{Stop if }x\ge V-1;\text{ otherwise reroll}.}
$$

If the two values are equal, either choice is optimal.

#### 2. Why previous costs do not affect the decision {#fc-optimal-die-strategy-s2}

Suppose you have already spent $$c$$ dollars. Your expected net winnings for the entire game are:

| Choice | Expected net winnings including previous costs |
|---|---:|
| Stop | $$x-c$$ |
| Continue | $$V-1-c$$ |

The same previous cost $$c$$ is subtracted under both choices, so comparing them is equivalent to comparing $$x$$ with $$V-1$$.

Previous costs still affect total winnings, but they do not affect which action is better now. The relevant quantity is **expected future net payoff**: expected future payout minus expected additional costs.

#### 3. Evaluate a strategy that keeps k or higher {#fc-optimal-die-strategy-s3}

Suppose we keep the first result in

$$
k,k+1,\ldots,100.
$$

There are $$101-k$$ acceptable results, so the probability of accepting any roll is

$$
p=\frac{101-k}{100}.
$$

For example, a cutoff of 87 accepts 14 numbers: 87 through 100.

#### 4. Expected final payout {#fc-optimal-die-strategy-s4}

Every acceptable number is equally likely to be the final number kept. Its average is

$$
\boxed{\mathbb E[\text{final payout}]=\frac{k+100}{2}}.
$$

With cutoff 87, the average final payout is $$(87+100)/2=93.5$$, before subtracting fees.

#### 5. Expected additional reroll costs {#fc-optimal-die-strategy-s5}

Let $$R$$ be the expected number of **additional paid rerolls**, measured just before a free or already-paid roll.

| Upcoming result | Probability | Additional paid rerolls |
|---|---:|---|
| Acceptable | $$p$$ | 0 |
| Unacceptable | $$1-p$$ | Pay for one reroll, then expect another $$R$$ |

If the result is unacceptable, you pay for one new roll. You are then back in the same situation: about to receive an already-paid roll and using the same cutoff.

Therefore,

$$
\boxed{R=p\cdot0+(1-p)(1+R)}.
$$

The 1 counts the payment made after rejecting the upcoming result. The $$R$$ on the right counts expected further payments afterward. It is the same expected value because future rolls are independent and the strategy has not changed.

Solving,

$$
\begin{aligned}
R&=(1-p)+(1-p)R,\\
pR&=1-p,\\
R&=\frac{1-p}{p}.
\end{aligned}
$$

Substituting $$p=(101-k)/100$$ gives

$$
\boxed{R=\frac{k-1}{101-k}}.
$$

Each reroll costs one dollar, so this is also the expected additional cost in dollars.

**Does R depend on previous rolls?** Not at the specified moment just before a free or already-paid roll. If you already paid for five rerolls, the expected additional cost is still $$R$$, while expected total cost is $$5+R$$. Past rolls do not change the next roll’s distribution.

For example, if $$p=1/2$$, then

$$
R=\frac12(0)+\frac12(1+R),
$$

which gives $$R=1$$. Whether you previously paid 0, 5, or 20 dollars, the expected additional cost from this point is one dollar. Expected total costs would be 1, 6, or 21 dollars, respectively.

#### 6. Expected net winnings under cutoff k {#fc-optimal-die-strategy-s6}

Before the free first roll, no past costs exist. Expected future net payoff is therefore also expected net winnings for the whole game:

$$
\boxed{
V_k=
\underbrace{\frac{k+100}{2}}_{\text{expected final payout}}
-\underbrace{\frac{k-1}{101-k}}_{\text{expected reroll costs}}.
}
$$

A higher cutoff increases the average payout, but also increases the cost of waiting for an acceptable result.

This is an expectation, not the actual result of an individual game. Actual net winnings equal the final payout minus the actual fees paid.

#### 7. Find the best cutoff by hand {#fc-optimal-die-strategy-s7}

Let

$$
m=101-k
$$

be the number of acceptable results. Then $$k=101-m$$, and

$$
\begin{aligned}
V(m)
&=\frac{201-m}{2}-\frac{100-m}{m}\\
&=\boxed{101.5-\frac m2-\frac{100}{m}}.
\end{aligned}
$$

Compare accepting $$m+1$$ results with accepting $$m$$:

$$
\begin{aligned}
V(m+1)-V(m)
&=-\frac12+\frac{100}{m}-\frac{100}{m+1}\\
&=\boxed{-\frac12+\frac{100}{m(m+1)}}.
\end{aligned}
$$

Increasing the number of acceptable results helps when $$m(m+1)<200$$ and hurts when $$m(m+1)>200$$.

Since

$$
13\cdot14=182<200,
$$

moving from 13 acceptable results to 14 improves the value. But

$$
14\cdot15=210>200,
$$

moving from 14 acceptable results to 15 reduces it.

Because $$m(m+1)$$ increases with $$m$$, the value increases up to $$m=14$$ and decreases afterward. The best choice is therefore

$$
m=14,\qquad k=101-14=\boxed{87}.
$$

#### 8. Calculate the value and verify the decision {#fc-optimal-die-strategy-s8}

With cutoff 87,

$$
\mathbb E[\text{final payout}]=\frac{87+100}{2}=93.5,
$$

$$
\mathbb E[\text{reroll costs}]=\frac{86}{14}\approx6.142857.
$$

Thus,

$$
V=93.5-\frac{86}{14}
=\frac{1223}{14}
\approx87.357143.
$$

After seeing a result, paying to reroll has expected future net payoff

$$
V-1=\frac{1209}{14}\approx86.357143.
$$

- A roll of 86 or less is worth replacing.
- A roll of 87 or more is worth keeping.

The optimal strategy is to **keep the first roll of 87 or higher**, yielding expected net winnings of approximately **$87.36**. Actual winnings vary from game to game.

</div>
</div>


<div class="fc-card" id="option-magic" data-title="Option Magic" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 31</span><span class="fc-title">Option Magic</span></div>
<div class="fc-question" markdown="1">

Answer each of the following, assuming zero interest unless stated:

1. Calls on the same stock and expiry cost 4 at strike 1000, 3.5 at strike 1010 and 2.75 at strike 1020. Find the arbitrage and the guaranteed profit. (Transmarket Group)
2. A stock costs 10, and a call and a put with strike 4 cost 4 and 3. Bonds paying 1 at expiry are available. Give an arbitrage as “# stock + # call + # put + # bonds”. (Goldman Sachs)
3. Under Black-Scholes, what is the value of an at-the-money call with expiry 1000 years on a stock priced 190? (Akuna Capital)

Assume options are European, you can buy or sell any quantity, and there are no transaction costs.

Difficulty: Hard (part 1 hard, part 2 hard, part 3 medium).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Butterfly:** Call prices must be convex in the strike. Check $$C(1000)+C(1020)\ge2C(1010)$$.
2. **Put-call parity:** With zero rates, $$C-P=S-K$$. Which side is too cheap?
3. **Long-dated call:** As $$T\to\infty$$, what happens to $$N(d_1)$$ and $$N(d_2)$$ in the Black-Scholes formula?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---|
| 1. Butterfly arbitrage | buy the 1000 and 1020 calls, sell two 1010 calls; profit $$0.25$$ |
| 2. Parity arbitrage | $$-1$$ stock $$+1$$ call $$-1$$ put $$+4$$ bonds; profit $$5$$ |
| 3. 1000-year call | $$\approx190$$ |

#### 1. The butterfly {#fc-option-magic-s1}

A long butterfly (long 1000 and 1020, short two 1010) pays at least 0 at expiry. Its cost is $$4+2.75-2\times3.5=-0.25$$: you are **paid** 0.25 to hold it. So the guaranteed profit is $$\boxed{0.25}$$ per share, more if the stock ends between 1000 and 1020.

#### 2. Put-call parity {#fc-option-magic-s2}

Parity requires $$C-P=S-K=6$$, but $$C-P=1$$: the call is too cheap relative to the put. Buy the call, sell the put, short the stock and buy 4 bonds. Cash today: $$-4+3+10-4=+5$$. At expiry: the call minus the put is worth $$S-4$$, the short stock costs $$S$$, and the bonds pay 4, totaling 0. So

$$
\boxed{-1\text{ stock}+1\text{ call}-1\text{ put}+4\text{ bonds}},\qquad\text{profit }5.
$$

#### 3. The 1000-year call {#fc-option-magic-s3}

In $$C=S\,N(d_1)-Ke^{-rT}N(d_2)$$, as $$T\to\infty$$ with $$\sigma>0$$, $$d_1\to\infty$$ and $$d_2\to-\infty$$ (or $$Ke^{-rT}\to0$$ when $$r>0$$). So $$C\to S$$:

$$
C\approx\boxed{190}.
$$

A call can never be worth more than the stock, and over a very long horizon the strike becomes irrelevant.

</div>
</div>


<div class="fc-card" id="parity-of-heads" data-title="Parity Of Heads" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 32</span><span class="fc-title">Parity Of Heads</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. Four fair coins are flipped. What are the probabilities of an even and of an odd number of heads? (Jane Street)
2. $$n\ge1$$ fair coins are flipped. What is the probability of an even number of heads? In particular, what is the probability of an odd number of heads with 100 coins? (Jane Street, Citadel)
3. Of $$n$$ coins, one is fair and $$n-1$$ land heads with probability $$\lambda$$, where $$0<\lambda<1$$. What is the probability of an even number of heads? (Jane Street, Citadel, SIG)
4. Of 10 coins, 5 are fair and 5 are biased by unknown amounts. What is the probability of an even number of heads? (Jane Street)
5. Coins land heads with probabilities $$p_1,\ldots,p_n$$. What is the probability of an even number of heads? (Jane Street)
6. A fair die and a die weighted in proportion to its face values are rolled. What is the probability that the total is odd? (Optiver)
7. Two fair coins are tossed, and a fair die is rolled for each head. What is the probability that the total of the dice is odd? (Optiver)

Assume everything is independent. In part 7, if no die is rolled the total is 0, which is even.

**Variant (Hudson River Trading):** A die is rolled until the first 6. What is the probability that the total of all the rolls is even?

Difficulty: Hard (part 1 easy, part 2 easy, part 3 medium, part 4 medium, part 5 hard, part 6 medium, part 7 medium, new-firm variants hard).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **One fair component:** Reveal everything except one fair coin or die. Whatever the parity so far, what is the chance that the last fair item makes the total even?
2. **Small check:** For four coins, count the sequences with 0, 2 or 4 heads.
3. **General probabilities:** Look at $$\mathbb E[(-1)^H]$$, where $$H$$ is the number of heads. Write it as a product using independence, and relate it to $$P(\text{even})-P(\text{odd})$$.
4. **Random number of dice:** In part 7, condition on the number of heads. Which case has no fair die at all?
5. **Variants:** The final 6 does not change parity. The earlier rolls are a random number of rolls, each from 1 to 5. Use the $$\mathbb E[(-1)^S]$$ trick from part 5.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Four fair coins, even or odd | $$\frac12$$ each |
| 2. $$n$$ fair coins (including 100 coins, odd) | $$\frac12$$ |
| 3. One fair coin among biased ones | $$\frac12$$ |
| 4. Five fair and five biased coins | $$\frac12$$ |
| 5. Probabilities $$p_1,\ldots,p_n$$ | $$\frac12\left(1+\prod_i(1-2p_i)\right)$$ |
| 6. Fair die plus weighted die, odd total | $$\frac12$$ |
| 7. A die per head, odd total | $$\frac38$$ |

#### 1. The one-fair-item argument {#fc-parity-of-heads-s1}

Reveal every coin or die except one fair one, and let $$S$$ be the total so far. If $$S$$ is even, the total is even exactly when the last item is even; if $$S$$ is odd, exactly when it is odd. The last item is fair and independent of $$S$$, so either way

$$
\boxed{P(\text{even total})=\frac12\quad\text{whenever at least one independent fair coin or die is included}}.
$$

#### 2. Fair coins only (parts 1 and 2) {#fc-parity-of-heads-s2}

Part 2 follows directly from Step 1 for any $$n\ge1$$, so with 100 coins the odd case also has probability $$\frac12$$. For four coins, a direct count agrees: $$\binom40+\binom42+\binom44=8$$ of the 16 sequences have an even number of heads.

#### 3. Mixed coins (parts 3 and 4) {#fc-parity-of-heads-s3}

One fair coin is enough, so both answers are $$\frac12$$. The values of $$\lambda$$ and of the unknown biases never enter.

#### 4. The general formula (part 5) {#fc-parity-of-heads-s4}

$$(-1)^H$$ is $$+1$$ for an even count and $$-1$$ for an odd one, so $$\mathbb E[(-1)^H]=P(\text{even})-P(\text{odd})$$. By independence,

$$
\mathbb E[(-1)^H]=\prod_i\mathbb E[(-1)^{X_i}]=\prod_i(1-2p_i),\qquad\text{so}\qquad P(\text{even})=\boxed{\frac12\left(1+\prod_i(1-2p_i)\right)}.
$$

Any fair coin makes a factor zero, which recovers Steps 1 to 3.

#### 5. Dice (parts 6 and 7) {#fc-parity-of-heads-s5}

Part 6 contains a fair die, so the answer is $$\frac12$$, whatever the weighting of the other die. In part 7, with 0, 1 or 2 heads (probabilities $$\frac14,\frac12,\frac14$$), the total is odd with probability 0, $$\frac12$$ and $$\frac12$$:

$$
P(\text{odd})=\frac12\times\frac12+\frac14\times\frac12=\boxed{\frac38}.
$$

#### 6. Interpret the result {#fc-parity-of-heads-s6}

Parity is extremely fragile: a single independent fair component makes it a fair coin flip, regardless of everything else. Answers below $$\frac12$$, as in part 7, come only from cases with no fair component at all.

#### 7. Variant: parity of a total before a 6 {#fc-parity-of-heads-s7}

Each earlier roll is uniform on 1 to 5, so $$\mathbb E[(-1)^X]=\frac{2-3}5=-\frac15$$. With $$K$$ earlier rolls, $$P(K=k)=\left(\frac56\right)^k\frac16$$, so

$$
P(\text{even})=\frac12+\frac12\sum_{k\ge0}\left(\frac56\right)^k\frac16\left(-\frac15\right)^k=\frac12+\frac1{12}\cdot\frac1{1+\frac16}=\boxed{\frac47}.
$$

A simulation gives about 0.571.

</div>
</div>


<div class="fc-card" id="sheep-paradox" data-title="Sheep Paradox" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 33</span><span class="fc-title">Sheep Paradox</span></div>
<div class="fc-question" markdown="1">

On a magical grassland there are 100 tigers and 1 sheep. Tigers are perfectly logical and care first about their own survival; given that, they prefer eating a sheep to eating grass. At any moment, one tiger can eat one sheep, and a tiger that eats a sheep turns into a sheep itself. How many sheep remain?

Assume every tiger knows the rules and that all tigers reason perfectly, and only one tiger can eat at a time.

**Variant (Goldman Sachs):** Five pirates of ranks 1 (lowest) to 5 share 100 coins. The highest-ranked pirate proposes a split; it passes with at least 50% of the votes, including his own, or he is thrown overboard and the next pirate proposes. Pirates value survival, then coins. How many coins does pirate 5 keep?

Asked at: Citadel, Goldman Sachs.
Difficulty: Hard (main question medium, new-firm variants hard).

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Start small. With 1 tiger and 1 sheep, what happens?
2. With 2 tigers and 1 sheep, what happens to a tiger that eats the sheep?
3. Find the pattern: for $$n$$ tigers, does a tiger eat the sheep? Use what $$n-1$$ tigers would do.
4. Apply the pattern to 100 tigers.
5. **Variants:** Work backward from one pirate. A proposer only needs to buy the votes of the pirates who would get nothing in the next round, paying each one coin more.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Solve the smallest case {#fc-sheep-paradox-s1}

With 1 tiger, eating the sheep is safe: the tiger becomes a sheep, but there are no tigers left to eat it. So the tiger eats.

#### 2. Solve two tigers {#fc-sheep-paradox-s2}

If one of 2 tigers eats the sheep, it becomes a sheep facing 1 tiger, which will eat it by Step 1. So neither tiger eats, and the sheep survives.

#### 3. Find the pattern {#fc-sheep-paradox-s3}

A tiger that eats leaves $$n-1$$ tigers facing one sheep, itself. It is safe exactly when $$n-1$$ tigers would **not** eat. So

- $$n$$ tigers eat when $$n-1$$ tigers would not;
- $$n$$ tigers do not eat when $$n-1$$ tigers would.

Starting from “1 tiger eats”, the answers alternate: tigers eat when $$n$$ is odd and hold back when $$n$$ is even.

#### 4. Apply it to 100 tigers {#fc-sheep-paradox-s4}

100 is even, so no tiger eats, and

$$
\boxed{1\text{ sheep remains}}.
$$

#### 5. Interpret the result {#fc-sheep-paradox-s5}

This is backward induction: each case is decided by the case below it, so a large problem is solved by working up from the smallest one. The outcome flips with every extra tiger, which is why the answer depends only on whether the number of tigers is odd or even.

#### 6. Variant: the pirate game {#fc-sheep-paradox-s6}

Backward induction (ranks 1 to 5, “at least half” wins):

| Pirates left | Split for ranks 1, 2, 3, 4, 5 |
|---:|---|
| 1 | 100 |
| 2 | 0, 100 |
| 3 | 1, 0, 99 |
| 4 | 0, 1, 0, 99 |
| 5 | 1, 0, 1, 0, 98 |

Pirate 5 needs 3 votes: his own and those of pirates 1 and 3, who would get nothing otherwise, at one coin each. He keeps $$\boxed{98}$$.

</div>
</div>


<div class="fc-card" id="shuffling-ascent" data-title="Shuffling Ascent" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 34</span><span class="fc-title">Shuffling Ascent</span></div>
<div class="fc-question" markdown="1">

A 52-card deck has a particular card $$B$$ at the bottom. Each move takes the top card and inserts it at a uniformly random position in the deck. What is the expected number of moves until $$B$$ is first on top?

Assume the source’s move is “take the top card and reinsert it in one of the 52 positions uniformly at random” (it may go back on top), and positions are numbered 1 (top) to 52 (bottom).

Asked at: DRW.

Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Track $$B$$’s position $$i$$. Removing the top card moves $$B$$ up to $$i-1$$. When does the reinsertion push it back down?
2. Find the probability that $$B$$ moves up one place in a single move.
3. The time spent at each position is geometric. Add the expected times from position 52 to position 1.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. One move from position i {#fc-shuffling-ascent-s1}

Removing the top card lifts $$B$$ to position $$i-1$$. The card is reinserted into one of 52 positions: if it goes above $$B$$, $$B$$ is pushed back to $$i$$; if it goes below $$B$$, $$B$$ stays at $$i-1$$. The positions below $$B$$ number $$52-(i-1)=53-i$$, so

$$
P(\text{B moves up})=\frac{53-i}{52}.
$$

#### 2. Expected time at each position {#fc-shuffling-ascent-s2}

The number of moves to leave position $$i$$ is geometric with mean $$\frac{52}{53-i}$$.

#### 3. Add the stages {#fc-shuffling-ascent-s3}

$$
\mathbb E[\text{moves}]=\sum_{i=2}^{52}\frac{52}{53-i}=52\sum_{j=1}^{51}\frac1j=52H_{51}\approx\boxed{235}.
$$

#### 4. Interpret the result {#fc-shuffling-ascent-s4}

This is a coupon-collector sum in disguise: $$B$$ climbs quickly at first, when many positions lie below it, and slowly near the top, where only the bottom few positions help. If the move were defined differently, for example inserting among only the 51 positions below the top, the same method applies with different probabilities.

</div>
</div>


<div class="fc-card" id="spherical-harmony" data-title="Spherical Harmony" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 35</span><span class="fc-title">Spherical Harmony</span></div>
<div class="fc-question" markdown="1">

To draw a random point on the unit sphere in three dimensions, take three independent standard normal variables $$X_1,X_2,X_3$$ and divide by their length $$r=\sqrt{X_1^2+X_2^2+X_3^2}$$. Show that the point $$\left(\frac{X_1}r,\frac{X_2}r,\frac{X_3}r\right)$$ is uniformly distributed on the sphere, and find the variance of each coordinate.

Assume “uniform on the sphere” means the distribution is unchanged by every rotation.

Asked at: Citadel.
Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Write the joint density of $$(X_1,X_2,X_3)$$. Does it depend on the direction of the vector, or only on its length?
2. What happens to that density under a rotation? What does this imply for the normalized vector?
3. For the variance, find the mean of each coordinate by symmetry. Then use the fact that the three squared coordinates add up to 1.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

Let $$U=(U_1,U_2,U_3)=\left(\frac{X_1}r,\frac{X_2}r,\frac{X_3}r\right)$$.

#### 1. The Gaussian density depends only on length {#fc-spherical-harmony-s1}

$$
f(x_1,x_2,x_3)=\frac1{(2\pi)^{3/2}}e^{-(x_1^2+x_2^2+x_3^2)/2}=\frac1{(2\pi)^{3/2}}e^{-|x|^2/2}.
$$

Rotations preserve length, so the vector $$X=(X_1,X_2,X_3)$$ has the same distribution as any rotation $$QX$$ of it.

#### 2. Show that the direction is uniform {#fc-spherical-harmony-s2}

Normalizing commutes with rotation: $$\frac{QX}{\vert QX\vert }=Q\frac X{\vert X\vert }$$. Since $$QX$$ has the same distribution as $$X$$, the point $$QU$$ has the same distribution as $$U$$ for every rotation $$Q$$. The only distribution on the sphere that is unchanged by every rotation is the uniform one, so

$$
\boxed{U\text{ is uniform on the unit sphere}}.
$$

The vector is nonzero with probability 1, so the normalization is always defined.

#### 3. Find the mean of each coordinate {#fc-spherical-harmony-s3}

Flipping the sign of $$X_1$$ does not change its distribution, so $$U_1$$ and $$-U_1$$ have the same distribution, giving $$\mathbb E[U_1]=0$$. The same holds for $$U_2$$ and $$U_3$$.

#### 4. Find the variance of each coordinate {#fc-spherical-harmony-s4}

The squared coordinates always add to 1, and by symmetry they have the same expectation:

$$
\mathbb E[U_1^2]+\mathbb E[U_2^2]+\mathbb E[U_3^2]=1\quad\Longrightarrow\quad\mathbb E[U_i^2]=\frac13.
$$

With mean zero,

$$
\operatorname{Var}(U_i)=\boxed{\frac13}.
$$

#### 5. Interpret the result {#fc-spherical-harmony-s5}

The standard normal is the only distribution with independent coordinates that is also rotation invariant, which is why this recipe works and, for example, three independent uniforms on $$(-1,1)$$ do not: their cube favors the corners. In $$d$$ dimensions the same argument gives $$\operatorname{Var}(U_i)=\frac1d$$.

</div>
</div>


<div class="fc-card" id="stick-breaking-comparison" data-title="Stick Breaking Comparison" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 36</span><span class="fc-title">Stick Breaking Comparison</span></div>
<div class="fc-question" markdown="1">

You carry a stick of length 1 along a line of people. At each person, you break your stick at a uniformly random point, give that person one of the two pieces chosen at random, and keep the other. For a randomly chosen person who is not last, what is the probability that their piece is longer than the piece given to the next person?

Assume all breaks and choices are independent.

Asked at: IMC.

Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. If the break point is uniform and a random piece is given away, what is the distribution of the fraction given away?
2. With $$L$$ in hand, person $$i$$ gets $$VL$$ and you keep $$(1-V)L$$; the next person gets $$V'(1-V)L$$. Why does $$L$$ not matter?
3. Compute $$P\bigl(V>V'(1-V)\bigr)$$ by conditioning on $$V$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. The fraction given away is uniform {#fc-stick-breaking-comparison-s1}

With a uniform break point $$U$$, the given piece is $$U$$ or $$1-U$$ with probability $$\frac12$$ each, and both are uniform. So each person receives a uniform fraction $$V$$ of the stick you hold, independently of the past.

#### 2. Reduce to two uniforms {#fc-stick-breaking-comparison-s2}

Person $$i$$ gets $$VL$$ and the next person gets $$V'(1-V)L$$, with $$V$$ and $$V'$$ independent uniforms. The length $$L$$ cancels, so the answer is the same for every person.

#### 3. Condition on V {#fc-stick-breaking-comparison-s3}

Given $$V=v$$, the event is $$V'<\frac v{1-v}$$, which is certain when $$v\ge\frac12$$:

$$
P=\int_0^{1/2}\frac v{1-v}\,dv+\frac12=\Bigl[-v-\ln(1-v)\Bigr]_0^{1/2}+\frac12=\boxed{\ln2}\approx0.693.
$$

A simulation gives about 0.694.

#### 4. Interpret the result {#fc-stick-breaking-comparison-s4}

Each person tends to get more than the next because the next person only shares in what is left. The answer is the same for everyone in the line, which is why choosing a random person does not change it.

</div>
</div>


<div class="fc-card" id="sum-surpass-quest" data-title="Sum Surpass Quest" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 37</span><span class="fc-title">Sum Surpass Quest</span></div>
<div class="fc-question" markdown="1">

$$U_1,U_2,\ldots$$ are independent and uniform on $$(0,1)$$. Let $$T$$ be the first $$n$$ for which $$U_1+\cdots+U_n>1$$. Find $$\mathbb E[T]$$.

Assume $$T$$ is defined as above; the source question names the stopping time without stating it, and this is the standard version.

Asked at: Goldman Sachs.

Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Use the tail-sum formula $$\mathbb E[T]=\sum_{n\ge0}P(T>n)$$.
2. $$T>n$$ means $$U_1+\cdots+U_n\le1$$. What is the volume of that region of the unit cube?
3. Sum the resulting series.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Rewrite the tail {#fc-sum-surpass-quest-s1}

$$T>n$$ exactly when the first $$n$$ uniforms sum to at most 1.

#### 2. Compute the probability {#fc-sum-surpass-quest-s2}

The region $$\{u_i\ge0,\ u_1+\cdots+u_n\le1\}$$ is a simplex of volume $$\frac1{n!}$$, so $$P(T>n)=\frac1{n!}$$.

#### 3. Sum the series {#fc-sum-surpass-quest-s3}

$$
\mathbb E[T]=\sum_{n\ge0}\frac1{n!}=\boxed{e}\approx2.718.
$$

#### 4. Interpret the result {#fc-sum-surpass-quest-s4}

Two uniforms often already exceed 1, but sometimes three or more are needed, and the average is exactly $$e$$. This gives a famous way to estimate $$e$$ by simulation.

</div>
</div>


<div class="fc-card" id="weighted-die-strategy" data-title="Weighted Die Strategy" data-deck="hard" data-deck-label="Hard">
<div class="fc-head"><span class="fc-badge">Hard 38</span><span class="fc-title">Weighted Die Strategy</span></div>
<div class="fc-question" markdown="1">

Two players, A and B, play a game with a 12-sided die numbered 1 through 12. The probability of rolling 12 is 40%, while the remaining 11 numbers share the remaining 60% equally. Before the die is rolled, A chooses a number and then B chooses a different number. The player whose number is closer to the roll wins. If the roll is equidistant from the two choices, the die is rolled again. What numbers should A and B choose to maximize their probability of winning?

Assume choices are integers from 1 through 12, both players play optimally, and rerolls are independent with the same probabilities and unchanged player choices.

Asked at: Jane Street.
Difficulty: Hard.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Express the probability of each die result using a common denominator.
2. If A chooses $$a$$, consider B’s choices $$a-1$$ and $$a+1$$. Which rolls does each choice win? Can either produce a tie?
3. Consider why moving farther from A on the same side cannot improve B’s winning probability, even with rerolls after ties.
4. A should choose a number that minimizes B’s best response. Compare the probability mass below and above A’s choice.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

The optimal choices are

$$
\boxed{\text{A chooses 10, and B chooses 9.}}
$$

Their winning probabilities are

$$
\boxed{P(A\text{ wins})=\frac{28}{55}\approx50.91\%,\qquad
P(B\text{ wins})=\frac{27}{55}\approx49.09\%.}
$$

#### 1. Write the probabilities as fractions {#fc-weighted-die-strategy-s1}

Let $$X$$ be the die result. For each integer $$i$$ from 1 through 11,

$$
P(X=i)=\frac{0.60}{11}=\frac3{55}.
$$

For 12,

$$
P(X=12)=0.40=\frac{22}{55}.
$$

#### 2. Find B’s best response to A’s choice {#fc-weighted-die-strategy-s2}

Suppose A chooses $$a$$.

- If B chooses $$a-1$$, B wins on every roll below $$a$$.
- If B chooses $$a+1$$, B wins on every roll above $$a$$.

These choices are considered when they are within 1 through 12. Neither permits a tie, because the midpoint between adjacent integers is not an integer.

Moving farther away on a given side gives up some outcomes that the adjacent choice would win. We must also check that rerolls after ties do not make a farther choice better.

#### 3. Why a farther choice cannot improve B’s chance {#fc-weighted-die-strategy-s3}

Suppose a farther choice gives B one-roll winning probability $$w$$ and tie probability $$t$$. Let $$q$$ be B’s eventual winning probability. After a tie, the same game restarts, so

$$
q=w+tq.
$$

Solving gives

$$
q=\frac{w}{1-t}.
$$

The adjacent choice on the same side wins on every result that would have been either a win or a tie for the farther choice. Its winning probability is therefore at least $$w+t$$.

Also,

$$
w+t-\frac{w}{1-t}
=\frac{t(1-w-t)}{1-t}\ge0,
$$

because $$w+t\le1$$. Thus the adjacent choice is at least as good, even accounting for tie rerolls.

B’s best winning probability against A’s choice $$a$$ is consequently

$$
\boxed{\max\{P(X<a),P(X>a)\}}.
$$

At an endpoint, the unavailable side has probability zero and can be ignored. A should minimize this maximum, thereby maximizing A’s own winning probability.

#### 4. Compare the relevant choices {#fc-weighted-die-strategy-s4}

| A’s choice | B’s win probability choosing immediately below | B’s win probability choosing immediately above | B’s best choice |
|---|---:|---:|---:|
| 9 | $$24/55$$ | $$28/55$$ | 10 |
| 10 | $$27/55$$ | $$25/55$$ | 9 |
| 11 | $$30/55$$ | $$22/55$$ | 10 |

For example, when A chooses 10:

- B choosing 9 wins on rolls 1 through 9, with probability $$9\cdot3/55=27/55$$.
- B choosing 11 wins on rolls 11 and 12, with probability $$3/55+22/55=25/55$$.

Therefore, B prefers 9.

No other A choice is better:

- If A chooses 9 or less, B can win with probability at least $$28/55$$ by choosing immediately above A.
- If A chooses 11 or more, B can win with probability at least $$30/55$$ by choosing immediately below A.

A choosing 10 limits B’s best winning probability to $$27/55$$, so 10 is A’s optimal choice.

#### 5. Calculate the final outcome {#fc-weighted-die-strategy-s5}

With A choosing 10 and B choosing 9:

- B wins on rolls 1 through 9.
- A wins on rolls 10, 11, and 12.
- There are no ties.

Hence,

$$
P(A\text{ wins})=\frac3{55}+\frac3{55}+\frac{22}{55}
=\boxed{\frac{28}{55}\approx50.91\%},
$$

$$
P(B\text{ wins})=9\cdot\frac3{55}
=\boxed{\frac{27}{55}\approx49.09\%}.
$$

</div>
</div>
