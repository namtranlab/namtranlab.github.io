---
layout: distill
title: "Quant Interview Probability Flashcards"
description: Interview-style probability and logic puzzles as flashcards. Pick a question, then reveal hints one at a time or the full solution.
tags: Probability Quant Interview Puzzles
giscus_comments: false
date: 2026-11-28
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


<div class="fc-card" id="age-circle-riddle" data-title="Age Circle Riddle" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 1</span><span class="fc-title">Age Circle Riddle</span></div>
<div class="fc-question" markdown="1">

Seven individuals, each with a unique age, are seated at random around a circular table with seven seats. Find the probability that they position themselves in order of increasing age, disregarding the direction.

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


<div class="fc-card" id="alice-bob-coin-flips" data-title="Alice and Bob: Coin Flips" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 2</span><span class="fc-title">Alice and Bob: Coin Flips</span></div>
<div class="fc-question" markdown="1">

Alice and Bob each have a coin and flip it until they get a heads. If Bob flipped his coin more times than Alice, what is the expected number of times Alice flipped her coin?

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


<div class="fc-card" id="bacterial-roulette" data-title="Bacterial Roulette" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 3</span><span class="fc-title">Bacterial Roulette</span></div>
<div class="fc-question" markdown="1">

A single bacterium exists on a petri dish. Every minute, it has an equal chance to die, remain unchanged, divide into two, or divide into three. Assuming each bacterium acts independently and identically, determine the probability that the entire bacterial colony will become extinct. The solution is expressed as $$\sqrt{a}-b$$, where $$a$$ and $$b$$ are integers. Calculate $$a+b$$.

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


<div class="fc-card" id="bearly-catching-five" data-title="Bearly Catching Five" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 4</span><span class="fc-title">Bearly Catching Five</span></div>
<div class="fc-question" markdown="1">

A bear aims to catch 3 fish from a stream. Once the bear has 3 fish, it will depart. The bear captures each fish with a probability of $$1/2$$. Determine the probability that the 5th fish is caught.

Assume catches on successive attempts are independent. “The 5th fish” means the fifth fish that would pass the bear’s fishing spot.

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


<div class="fc-card" id="biased-coin-puzzle" data-title="Biased Coin Puzzle" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 5</span><span class="fc-title">Biased Coin Puzzle</span></div>
<div class="fc-question" markdown="1">

There are 1000 coins, 999 of which are fair and 1 is double-headed (biased). You randomly select one coin, flip it 10 times, and observe heads on every flip. What is the probability that the coin you selected is the biased coin?

**Variant:** The collection has 100 coins instead: 1 double-headed coin and 99 fair coins. You again select one at random, flip it 10 times, and observe heads every time. What is the probability that it is the double-headed coin?

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Distinguish the probability of selecting the biased coin before the flips from its probability after observing 10 heads.
2. Calculate the probability of 10 heads for each type of coin. For a fair coin, assume independent flips.
3. Use the law of total probability to calculate the overall probability of observing 10 heads, accounting for both coin types.
4. Apply Bayes’ theorem to update the probability that the selected coin is biased.
5. **Variant:** Only the prior changes. Replace 999 fair coins with 99 and repeat the Bayes calculation.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

Let:

- $$B$$: the selected coin is biased (double-headed).
- $$F$$: the selected coin is fair.
- $$H$$: all 10 flips are heads.

#### 1. Reminder: Bayes’ theorem {#fc-biased-coin-puzzle-s1}

Bayes’ theorem updates the probability of an event after observing evidence:

$$
\boxed{P(B\mid H)=\frac{P(H\mid B)P(B)}{P(H)}}.
$$

Here:

- $$P(B)$$ is the probability of choosing the biased coin **before** observing flips.
- $$P(H\mid B)$$ is the probability of 10 heads **if the coin is biased**.
- $$P(H)$$ is the overall probability of observing 10 heads.
- $$P(B\mid H)$$ is the probability the coin is biased **after** observing 10 heads.

#### 2. Reminder: the law of total probability {#fc-biased-coin-puzzle-s2}

If an event can occur through separate, non-overlapping cases that cover all possibilities, add the contribution from each case:

$$
\boxed{P(H)=\sum_i P(H\mid A_i)P(A_i)}.
$$

The cases $$A_i$$ must be mutually exclusive and collectively exhaustive. Here, the coin must be either biased or fair, so

$$
\boxed{P(H)=P(H\mid B)P(B)+P(H\mid F)P(F)}.
$$

Each contribution is the probability of selecting that type multiplied by the probability of observing 10 heads given that type.

#### 3. Calculate the probabilities {#fc-biased-coin-puzzle-s3}

There is 1 biased coin and 999 fair coins, each equally likely to be selected:

$$
P(B)=\frac1{1000},\qquad P(F)=\frac{999}{1000}.
$$

The biased coin always produces heads:

$$
P(H\mid B)=1.
$$

For a fair coin, the flips are independent, so

$$
P(H\mid F)=\left(\frac12\right)^{10}=\frac1{1024}.
$$

The law of total probability therefore gives

$$
P(H)=1\cdot\frac1{1000}+\frac1{1024}\cdot\frac{999}{1000}.
$$

#### 4. Apply Bayes’ theorem {#fc-biased-coin-puzzle-s4}

$$
\begin{aligned}
P(B\mid H)
&=\frac{P(H\mid B)P(B)}{P(H\mid B)P(B)+P(H\mid F)P(F)}\\[4pt]
&=\frac{1\cdot\frac1{1000}}{1\cdot\frac1{1000}+\frac1{1024}\cdot\frac{999}{1000}}\\[4pt]
&=\frac{1024}{1024+999}\\[4pt]
&=\boxed{\frac{1024}{2023}\approx50.62\%}.
\end{aligned}
$$

#### 5. Interpret the result {#fc-biased-coin-puzzle-s5}

Ten heads are 1,024 times more likely with the biased coin than with a fair coin. This slightly outweighs the initial 999-to-1 odds against choosing the biased coin, making its updated probability slightly above 50%.

Observing 10 heads does not prove that the coin is biased: a fair coin can also produce that sequence, and there are many more fair coins available to select.

#### 6. Variant: 100 coins {#fc-biased-coin-puzzle-s6}

The likelihoods are unchanged: $$P(H\mid B)=1$$ and $$P(H\mid F)=\frac1{1024}$$. Only the prior changes, to $$P(B)=\frac1{100}$$ and $$P(F)=\frac{99}{100}$$. Therefore,

$$
\begin{aligned}
P(B\mid H)
&=\frac{1\cdot\frac1{100}}{1\cdot\frac1{100}+\frac1{1024}\cdot\frac{99}{100}}\\[4pt]
&=\frac{1024}{1024+99}\\[4pt]
&=\boxed{\frac{1024}{1123}\approx91.18\%}.
\end{aligned}
$$

The same evidence, a likelihood ratio of 1,024 to 1, now faces prior odds of only 99 to 1 against the biased coin. The posterior odds are therefore 1,024 to 99, which makes the biased coin very likely.

</div>
</div>


<div class="fc-card" id="biased-flip-picks" data-title="Biased Flip Picks" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 6</span><span class="fc-title">Biased Flip Picks</span></div>
<div class="fc-question" markdown="1">

A group includes 98 unbiased coins, one coin with heads on both sides, and another coin with tails on both sides. A coin is picked randomly and tossed once, landing on a head. What is the chance that the tossed coin is the one with two heads?

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Let $$D$$ mean the two-headed coin was selected, and $$H$$ mean the toss landed on heads. We want $$P(D\mid H)$$.
2. Find the probability of selecting the two-headed coin and observing heads.
3. Find the total probability of observing heads by considering each type of coin: fair, two-headed, and two-tailed.
4. Use conditional probability:

   $$
   P(D\mid H)=\frac{P(D\cap H)}{P(H)}.
   $$

   Observing heads rules out the two-tailed coin, but it does not make all remaining coins equally likely. Compare how likely each type is to produce heads.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Define the events {#fc-biased-flip-picks-s1}

Let $$D$$ mean we selected the two-headed coin, and $$H$$ mean we observed heads.

Each of the 100 coins is equally likely to be selected. However, after observing heads, their probabilities change: the two-headed coin always produces heads, while each fair coin produces heads only half the time.

#### 2. Find the probability of selecting the two-headed coin and getting heads {#fc-biased-flip-picks-s2}

The probability of selecting the two-headed coin is $$1/100$$. Given that selection, heads is certain. Thus,

$$
P(D\cap H)=P(D)P(H\mid D)=\frac1{100}\times1=\frac1{100}.
$$

#### 3. Find the total probability of heads {#fc-biased-flip-picks-s3}

Consider the three possible types of coin:

| Coin type | Probability of selecting this type | Probability of heads given this type |
|---|---:|---:|
| Fair | $$98/100$$ | $$1/2$$ |
| Two-headed | $$1/100$$ | $$1$$ |
| Two-tailed | $$1/100$$ | $$0$$ |

Multiply within each row, then add:

$$
P(H)=\frac{98}{100}\times\frac12+\frac1{100}\times1+\frac1{100}\times0
=\frac{49}{100}+\frac1{100}
=\frac12.
$$

#### 4. Condition on observing heads {#fc-biased-flip-picks-s4}

We now restrict attention to outcomes where heads appears. The fraction of those outcomes that involve the two-headed coin is

$$
P(D\mid H)=\frac{P(D\cap H)}{P(H)}
=\frac{1/100}{1/2}
=\boxed{\frac1{50}=2\%}.
$$

#### 5. An intuitive way to count {#fc-biased-flip-picks-s5}

Imagine labeling the two sides of every coin so they are distinguishable, even when both show the same symbol. Selecting a coin uniformly and observing a random side gives 200 equally likely side outcomes.

- The 98 fair coins contribute 98 heads sides.
- The two-headed coin contributes 2 heads sides.
- The two-tailed coin contributes no heads sides.

There are therefore 100 heads sides in total, of which 2 belong to the two-headed coin. Given that we observed heads, the desired probability is $$2/100=1/50$$.

#### Why the answer is not 1/99 {#fc-biased-flip-picks-s6}

Heads rules out the two-tailed coin, leaving 99 possible coins. But those coins are not equally likely after the observation. The two-headed coin is twice as likely to produce heads as any individual fair coin, so it receives twice the conditional probability of each fair coin.

</div>
</div>


<div class="fc-card" id="binary-fifteen-quest" data-title="Binary Fifteen Quest" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 7</span><span class="fc-title">Binary Fifteen Quest</span></div>
<div class="fc-question" markdown="1">

Identify the smallest positive multiple of 15 that is composed solely of the digits 1 and 0.

The number is written in ordinary decimal notation; only its digits are restricted to 0 and 1.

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


<div class="fc-card" id="birthday-bonanza" data-title="Birthday Bonanza" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 8</span><span class="fc-title">Birthday Bonanza</span></div>
<div class="fc-question" markdown="1">

Suppose you have a gathering of people. What is the smallest number you must have in that room so that, no matter how birthdays are distributed, there will definitely be five people born in the same month?

**Variant:** What is the least number of people needed in a group so that at least two of them have their birthday in the same month?

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Group people according to their birth month. How many groups are there?
2. To avoid having five people in any one group, how many people can each group contain at most?
3. Find the largest total that could still avoid five people sharing a birth month. Then consider what happens when one more person enters.
4. **Variant:** Repeat the same argument when the goal is only two people sharing a month. How many people can each month hold before the condition is forced?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Find the largest gathering that could avoid five matching birth months {#fc-birthday-bonanza-s1}

There are **12 months**. To avoid having five people born in the same month, each month can contain at most **4 people**.

This allows

$$
12\times4=48
$$

people without necessarily having five born in the same month. For example, there could be exactly four people born in each month.

This example shows that **48 people are not enough to guarantee the condition**.

#### 2. Add one more person {#fc-birthday-bonanza-s2}

With 49 people, it is impossible for every month to contain at most four people, because that would account for at most 48 people.

Therefore, at least one month must contain five or more people.

This is the **pigeonhole principle**: placing 49 people into 12 month groups forces at least one group to contain at least five people.

#### 3. State the minimum {#fc-birthday-bonanza-s3}

Since 48 people can avoid the condition, but 49 people always satisfy it, the smallest required number is

$$
\boxed{49}.
$$

No assumption about how likely each birth month is is needed. The conclusion holds for every possible distribution of birthdays.

#### 4. Variant: two people in the same month {#fc-birthday-bonanza-s4}

To avoid two people sharing a birth month, each month can contain at most **1 person**. So 12 people, one born in each month, do not guarantee a match.

A 13th person must share a month with someone, because 13 people cannot fit into 12 months with at most one per month. In general, guaranteeing $$k$$ people in the same month requires

$$
12(k-1)+1
$$

people. For $$k=2$$ this gives

$$
\boxed{13}.
$$

</div>
</div>


<div class="fc-card" id="blue-cube-mystery" data-title="Blue Cube Mystery" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 9</span><span class="fc-title">Blue Cube Mystery</span></div>
<div class="fc-question" markdown="1">

A $$3\times3\times3$$ cube, painted blue on the exterior, is divided into 27 smaller $$1\times1\times1$$ cubes. You pick one cube at random from the 27 and observe 5 faces that lack color. Determine the probability that this cube has a single face that is painted.

**Observation assumption:** You inspect five distinct faces of the selected cube, chosen uniformly at random. Equivalently, each of its six faces is equally likely to be the one left unseen. This is not five repeated observations with possible repeats.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Classify the small cubes by how many painted faces they have: interior, face centers, edge middles, and corners.
2. Which types can produce five unpainted observed faces?
3. For each possible type, calculate the chance of observing five unpainted faces. Remember that a painted face must be left unseen.
4. Use Bayes’ theorem to combine the prior chance of selecting each type with its likelihood of producing the observation:

   $$
   P(A\mid B)=\frac{P(B\mid A)P(A)}{P(B)}.
   $$

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Count the types of small cubes {#fc-blue-cube-mystery-s1}

| Painted faces | Number of cubes | Location |
|---|---:|---|
| 0 | 1 | Center of the large cube |
| 1 | 6 | Center of each exterior face |
| 2 | 12 | Middle of each edge |
| 3 | 8 | Corners |

The counts sum to $$1+6+12+8=27$$.

Seeing five distinct unpainted faces rules out cubes with two or three painted faces. Only the unpainted center cube and the six cubes with one painted face can produce this observation.

#### 2. Calculate the likelihood of the observation {#fc-blue-cube-mystery-s2}

Let $$A$$ mean the cube has exactly one painted face, $$C$$ mean it has no painted faces, and $$B$$ mean the five observed faces are all unpainted.

For the unpainted center cube, any five faces are unpainted:

$$
P(B\mid C)=1.
$$

For a cube with one painted face, all five observed faces are unpainted only if the painted face is the one left unseen:

$$
P(B\mid A)=\frac16.
$$

**Why is this probability $$1/6$$?** A cube has six faces. Inspecting five different faces leaves exactly one unseen. Each face is equally likely to be unseen, and only one is painted. Thus exactly one of the six equally likely choices hides the painted face.

Another way to see this is to consider the opposite event. When you randomly select five different faces out of six, the probability that the single painted face is included is $$5/6$$. Therefore, the probability that it is **not included** is

$$
1-\frac56=\frac16.
$$

Since only one face is painted, excluding it means that **all five selected faces are unpainted**.

For example, label the painted face 1 and the unpainted faces 2 through 6:

| Unseen face | Are all five observed faces unpainted? |
|---|---|
| 1 (painted) | Yes |
| 2, 3, 4, 5, or 6 | No: face 1 is observed |

#### 3. Apply Bayes’ theorem {#fc-blue-cube-mystery-s3}

The prior probabilities are

$$
P(A)=\frac6{27},\qquad P(C)=\frac1{27}.
$$

**Reminder: The law of total probability.** Find the probability of an event by splitting it into separate, non-overlapping cases and adding their contributions. If $$A_1,\ldots,A_n$$ are mutually exclusive cases that cover all possibilities, then

$$
P(B)=\sum_{i=1}^{n}P(B\mid A_i)P(A_i).
$$

Each contribution is the probability of selecting that case, $$P(A_i)$$, multiplied by the probability of observing $$B$$ given that case, $$P(B\mid A_i)$$.

For this problem, the cases are cubes with 0, 1, 2, or 3 painted faces. Cubes with 2 or 3 painted faces cannot show five unpainted faces, so their contributions are zero. Only $$A$$ (one painted face) and $$C$$ (no painted faces) can produce $$B$$. Therefore, the total probability of the observation is

$$
P(B)=P(B\mid A)P(A)+P(B\mid C)P(C).
$$

Therefore,

$$
P(A\mid B)=\frac{P(B\mid A)P(A)}{P(B\mid A)P(A)+P(B\mid C)P(C)}.
$$

Substituting,

$$
P(A\mid B)
=\frac{\frac16\cdot\frac6{27}}
{\frac16\cdot\frac6{27}+1\cdot\frac1{27}}
=\frac{1/27}{2/27}
=\boxed{\frac12}.
$$

Although there are six cubes with one painted face, each is only one-sixth as likely as the center cube to produce this observation. These effects exactly balance.

#### 4. Why the observation procedure matters {#fc-blue-cube-mystery-s4}

If we were merely told that the selected cube **has at least five unpainted faces**, without randomly inspecting faces, redefine $$B$$ to mean this condition. A cube with one painted face ($$A$$) always satisfies it, as does a cube with no painted faces ($$C$$). Therefore,

$$
P(B\mid A)=1,\qquad P(B\mid C)=1.
$$

Applying Bayes’ theorem,

$$
P(A\mid B)
=\frac{1\cdot\frac6{27}}
{1\cdot\frac6{27}+1\cdot\frac1{27}}
=\boxed{\frac67}.
$$

Equivalently, there are seven eligible cubes: six with one painted face and one with none.

The answer $$1/2$$ uses the stated assumption that five distinct faces are chosen randomly and all five are found to be unpainted.

</div>
</div>


<div class="fc-card" id="bullet-logic-roulette" data-title="Bullet Logic Roulette" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 10</span><span class="fc-title">Bullet Logic Roulette</span></div>
<div class="fc-question" markdown="1">

You and a companion are engaged in a game of Russian Roulette. The revolver has six chambers, with two bullets placed next to each other. At the start, the cylinder is spun randomly. Your companion takes the first turn and survives. You then decide whether to spin the cylinder again or leave it as is before your turn. What is the probability difference in your survival between choosing to spin and not to spin the cylinder?

Treat this as an abstract probability puzzle. Assume a spin selects each chamber with equal probability, and without another spin the mechanism advances to the next chamber in a fixed direction.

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


<div class="fc-card" id="card-flip-gambit" data-title="Card Flip Gambit" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 11</span><span class="fc-title">Card Flip Gambit</span></div>
<div class="fc-question" markdown="1">

You are participating in a card game at a casino involving a standard deck of 52 cards arranged face down. Each round, you flip over two cards; if both cards are black, they go to the dealer’s collection, if both are red, they go to your collection, otherwise, they are discarded. This continues for 26 rounds until all the cards are used. If your collection has more cards, you earn 10. Otherwise, if you lose or tie, you receive nothing. What is the fair value of playing this game?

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

</div>
</div>


<div class="fc-card" id="card-flip-maximizer" data-title="Card Flip Maximizer" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 12</span><span class="fc-title">Card Flip Maximizer</span></div>
<div class="fc-question" markdown="1">

Imagine you have a standard deck of 52 cards, with exactly 26 red cards and 26 black cards. One by one, you flip over cards without replacing them. Each red card adds +1 to your score, and each black card subtracts 1. At which moment should you stop flipping in order to achieve the greatest possible expected score?

Assume the deck is uniformly shuffled, and you can decide whether to stop after observing each card.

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


<div class="fc-card" id="card-gamble-value" data-title="Card Gamble Value" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 13</span><span class="fc-title">Card Gamble Value</span></div>
<div class="fc-question" markdown="1">

You have ten cards, each numbered from 1 to 10, placed face down. You randomly pick one card and see its number. You can either receive a payment of 3.50 or take the card’s number as your payout. What is the fair value for participating in this game?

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


<div class="fc-card" id="chamber-challenge" data-title="Chamber Challenge" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 14</span><span class="fc-title">Chamber Challenge</span></div>
<div class="fc-question" markdown="1">

You and a companion play Russian Roulette using a revolver with six chambers containing one bullet. At the start of every turn, the cylinder is spun to randomize the next chamber. You alternate turns until someone fires the bullet and loses. What is the probability that you win if your companion takes the first turn?

Treat this as an abstract probability puzzle. Assume every spin selects each chamber uniformly and independently of earlier spins.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Find the probability of losing and surviving on each turn.
2. Consider a round consisting of your companion’s turn followed, if necessary, by your turn.
3. If both players survive, the game returns to the same situation as at the start.
4. Let $$p$$ be your winning probability. Express it in terms of an immediate win and the probability of restarting the same situation.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Find the probabilities for one turn {#fc-chamber-challenge-s1}

Because the cylinder is independently randomized before each turn, the probability of losing on any turn is $$1/6$$, and the probability of surviving is $$5/6$$.

Let $$p$$ be your probability of winning when your companion takes the next turn.

#### 2. Consider the first round {#fc-chamber-challenge-s2}

There are three possible outcomes:

| Outcome | Probability | Your eventual winning probability after this outcome |
|---|---:|---:|
| Your companion loses immediately | $$1/6$$ | $$1$$ |
| Your companion survives, then you lose | $$(5/6)(1/6)=5/36$$ | $$0$$ |
| Both players survive | $$(5/6)^2=25/36$$ | $$p$$ |

If both survive, your companion takes the next turn. Independent spins mean the situation is identical to the initial one, so your winning probability from that point is again $$p$$.

#### 3. Form and solve the recurrence {#fc-chamber-challenge-s3}

Weight the winning probability in each case by the probability of that case:

$$
p=\frac16\cdot1+\frac5{36}\cdot0+\frac{25}{36}p.
$$

Thus,

$$
\begin{aligned}
p-\frac{25}{36}p&=\frac16,\\
\frac{11}{36}p&=\frac16,\\
p&=\frac16\cdot\frac{36}{11}.
\end{aligned}
$$

Therefore,

$$
\boxed{p=\frac6{11}\approx54.55\%}.
$$

#### 4. Equivalent geometric-series calculation {#fc-chamber-challenge-s4}

You win if your companion loses on their first turn, or after one complete round of survival, or after two complete rounds of survival, and so on:

$$
p=\frac16+\frac{25}{36}\frac16+
\left(\frac{25}{36}\right)^2\frac16+\cdots.
$$

Using the geometric-series formula $$a/(1-r)$$,

$$
p=\frac{1/6}{1-25/36}=\boxed{\frac6{11}}.
$$

The probability of surviving $$m$$ complete rounds is $$(25/36)^m$$, which approaches zero. Thus the game ends with probability 1, and your companion’s winning probability is $$1-6/11=5/11$$.

</div>
</div>


<div class="fc-card" id="classical-rabbit-hop" data-title="Classical Rabbit Hop" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 15</span><span class="fc-title">Classical Rabbit Hop</span></div>
<div class="fc-question" markdown="1">

A rabbit sits on the floor in front of an infinite staircase. For a given stair number $$n$$, determine the number of ways the rabbit can reach the $$n^{th}$$ stair under each of the following conditions separately:

1. No restrictions on the leaps.
2. The number of jumps must be odd.
3. The size of each jump must be odd.
4. The number of even-sized jumps is even.

Assume $$n$$ is a positive integer, every jump moves upward by a positive integer number of stairs, and the rabbit starts at stair 0 and must land exactly on stair $$n$$. Different orders of jumps count as different ways.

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

</div>
</div>


<div class="fc-card" id="clockface-clash" data-title="Clockface Clash" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 16</span><span class="fc-title">Clockface Clash</span></div>
<div class="fc-question" markdown="1">

Find the angle, in degrees, between the hour and minute hands of a standard clock at each of the following times:

1. 9:45 PM.
2. 3:15 PM.

Assume both hands move continuously at constant speeds, and report the smaller of the two angles the hands make, so the answer lies between 0° and 180°.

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


<div class="fc-card" id="clockhand-reunion" data-title="Clockhand Reunion" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 17</span><span class="fc-title">Clockhand Reunion</span></div>
<div class="fc-question" markdown="1">

It is 12:00, and the hour and minute hands of a clock coincide. After how many hours will they coincide again? Give a fractional answer if necessary.

Assume both hands move continuously at constant speeds.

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


<div class="fc-card" id="coin-clash" data-title="Coin Clash" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 18</span><span class="fc-title">Coin Clash</span></div>
<div class="fc-question" markdown="1">

Emilia has $$n+1$$ fair coins, while Ron has $$n$$ fair coins. Both flip all of their coins. What is the probability that Emilia flips more heads than Ron?

Assume all flips are independent and $$n\ge0$$ is an integer.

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


<div class="fc-card" id="coin-flip-paradox" data-title="Coin Flip Paradox" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 19</span><span class="fc-title">Coin Flip Paradox</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. There are $$n$$ coins. One is fair, while the other $$n-1$$ land heads with probability $$\lambda$$, where $$0<\lambda<1$$. All $$n$$ coins are tossed. What is the probability of an even number of heads?
2. You have 10 coins: 5 are fair, and 5 are biased, landing heads with some probability other than $$\frac12$$. All 10 are tossed once. What is the probability that the total number of heads is even?
3. Fair coins are tossed a fixed number of times. If the number of tosses is odd, what is the probability that the number of heads is even? What if the number of tosses is even? Finally, how does the answer change if the coins have different probabilities of heads?

Assume all tosses are independent. In part 3, assume at least one toss.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **One fair coin:** Toss every other coin first. Whatever parity they produce, what is the chance that the fair coin makes the total even?
2. **Five fair coins:** Does it matter how many fair coins there are, as long as there is at least one?
3. **Odd number of fair tosses:** Swap heads and tails in every toss. What happens to the parity of the number of heads when the number of tosses is odd?
4. **General probabilities:** Consider $$\mathbb E[(-1)^H]$$, where $$H$$ is the number of heads. Use independence to write it as a product, and relate it to $$P(\text{even})-P(\text{odd})$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. One fair coin, $$n-1$$ biased coins | $$\frac12$$ |
| 2. Five fair coins, five biased coins | $$\frac12$$ |
| 3. Fair coins, odd or even number of tosses | $$\frac12$$ |
| 3. Probabilities $$p_1,\ldots,p_n$$ | $$\frac12\left(1+\prod_i(1-2p_i)\right)$$ |

#### 1. One fair coin decides the parity {#fc-coin-flip-paradox-s1}

Toss the $$n-1$$ biased coins first, and let $$S$$ be their number of heads. $$S$$ is either even or odd.

- If $$S$$ is even, the total is even exactly when the fair coin shows tails.
- If $$S$$ is odd, the total is even exactly when the fair coin shows heads.

In either case the fair coin, which is independent of $$S$$, makes the total even with probability $$\frac12$$. By the law of total probability,

$$
P(\text{even})=\frac12P(S\text{ even})+\frac12P(S\text{ odd})=\boxed{\frac12}.
$$

The value of $$\lambda$$ never enters the calculation.

#### 2. Several fair coins {#fc-coin-flip-paradox-s2}

The argument in Step 1 needs only **one** fair coin. With 5 fair and 5 biased coins, toss everything except one fair coin first. That last fair coin makes the total even with probability $$\frac12$$, whatever happened before, so

$$
P(\text{even})=\boxed{\frac12}.
$$

The unknown bias of the other coins does not matter.

#### 3. Fair coins, odd or even number of tosses {#fc-coin-flip-paradox-s3}

**Even number of tosses:** every coin is fair, so Step 1 applies directly: $$P(\text{even})=\frac12$$.

**Odd number of tosses $$n$$:** there is also a symmetry argument. Swapping heads and tails in every toss maps a sequence with $$k$$ heads to one with $$n-k$$ heads. When $$n$$ is odd, $$k$$ and $$n-k$$ have opposite parity, so the swap pairs every even-heads sequence with an odd-heads sequence. For fair coins both sequences are equally likely, so $$P(\text{even})=\frac12$$.

Either way, for fair coins and at least one toss,

$$
\boxed{P(\text{even number of heads})=\frac12}.
$$

#### 4. Coins with different probabilities {#fc-coin-flip-paradox-s4}

Let coin $$i$$ land heads with probability $$p_i$$, and let $$H$$ be the total number of heads. The quantity $$(-1)^H$$ equals $$+1$$ when $$H$$ is even and $$-1$$ when $$H$$ is odd, so

$$
\mathbb E[(-1)^H]=P(\text{even})-P(\text{odd}).
$$

Write $$(-1)^H=\prod_i(-1)^{X_i}$$, where $$X_i$$ is 1 for heads on coin $$i$$. The coins are independent, so the expectation of the product is the product of the expectations:

$$
\mathbb E[(-1)^H]=\prod_i\mathbb E[(-1)^{X_i}]=\prod_i\bigl((1-p_i)-p_i\bigr)=\prod_i(1-2p_i).
$$

Combining this with $$P(\text{even})+P(\text{odd})=1$$ gives

$$
\boxed{P(\text{even})=\frac12\left(1+\prod_i(1-2p_i)\right)}.
$$

#### 5. Interpret the result {#fc-coin-flip-paradox-s5}

The product is zero whenever **any** $$p_i=\frac12$$, which is why a single fair coin forces the answer to $$\frac12$$ in every part. Without a fair coin the answer moves away from $$\frac12$$. For example, two coins with $$p=\frac13$$ and $$p=\frac15$$ give

$$
P(\text{even})=\frac12\left(1+\frac13\cdot\frac35\right)=\frac35.
$$

</div>
</div>


<div class="fc-card" id="coin-flip-quartet" data-title="Coin Flip Quartet" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 20</span><span class="fc-title">Coin Flip Quartet</span></div>
<div class="fc-question" markdown="1">

We flip a fair coin 9 times. What is the probability of getting exactly 4 heads among all tosses?

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

Assume all flips are independent.

1. Each flip has two possible outcomes. How many possible sequences are there for 9 flips? These sequences are equally likely.
2. A sequence with exactly 4 heads must have tails in the remaining 5 positions. Count how many ways you can choose 4 of the 9 positions for heads.
3. Use combinations to count these choices:

   $$
   \binom{n}{r}=\frac{n!}{r!(n-r)!}.
   $$

4. Divide the number of sequences with exactly 4 heads by the total number of possible sequences.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Count all possible outcomes {#fc-coin-flip-quartet-s1}

Each of the 9 flips has two possible results: heads or tails. Therefore, there are

$$
2^9=512
$$

possible sequences. Because the coin is fair and the flips are independent, each sequence has probability

$$
\left(\frac12\right)^9=\frac1{512}.
$$

#### 2. Count the outcomes with exactly 4 heads {#fc-coin-flip-quartet-s2}

Choose which 4 of the 9 positions contain heads. The remaining 5 positions must contain tails.

For example, HHHHTTTTT and HTHTHTHTT are two different sequences, each containing exactly 4 heads.

The number of ways to choose the positions is

$$
\binom94=\frac{9!}{4!\,5!}
=\frac{9\times8\times7\times6}{4\times3\times2\times1}
=126.
$$

We use combinations because choosing the same four positions in a different order does not create a new sequence. Dividing by $$4!$$ removes that repeated counting.

#### 3. Calculate the probability {#fc-coin-flip-quartet-s3}

Divide the number of favorable sequences by the total number of equally likely sequences:

$$
P(\text{exactly 4 heads})
=\frac{126}{512}
=\boxed{\frac{63}{256}\approx24.61\%}.
$$

Equivalently, using the binomial probability formula,

$$
P(\text{exactly 4 heads})
=\binom94\left(\frac12\right)^4\left(\frac12\right)^5
=\frac{63}{256}.
$$

</div>
</div>


<div class="fc-card" id="concert-mystery-math" data-title="Concert Mystery Math" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 21</span><span class="fc-title">Concert Mystery Math</span></div>
<div class="fc-question" markdown="1">

Of the people attending a concert, $$\frac5{12}$$ are adults. A bus carrying 50 more people arrives. Now $$\frac{11}{25}$$ of the attendees are adults. What is the minimum number of adults who could have been at the concert before the bus arrived?

Assume the numbers of attendees and adults are whole numbers at both times, and the bus carries between 0 and 50 adults.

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


<div class="fc-card" id="counting-ones-challenge" data-title="Counting Ones Challenge" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 22</span><span class="fc-title">Counting Ones Challenge</span></div>
<div class="fc-question" markdown="1">

How many times does the digit 1 appear when you write out all the integers from 1 through 1000?

Assume the numbers are written in ordinary decimal notation, without leading zeros, and every occurrence of the digit counts (so 11 contributes two 1s).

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

</div>
</div>


<div class="fc-card" id="crash-watch-probability" data-title="Crash Watch Probability" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 23</span><span class="fc-title">Crash Watch Probability</span></div>
<div class="fc-question" markdown="1">

You are at a bus station watching traffic. The probability of seeing at least one collision during a 60-minute period is $$\frac34$$. What is the probability of seeing at least one collision during a 30-minute period?

Assume collisions are equally likely at any moment, and what happens in non-overlapping time periods is independent. In other words, collisions follow a time-homogeneous process, such as a Poisson process.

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


<div class="fc-card" id="cubed-color-chance" data-title="Cubed Color Chance" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 24</span><span class="fc-title">Cubed Color Chance</span></div>
<div class="fc-question" markdown="1">

A large cube has its outer faces painted, and is then cut into unit cubes. One unit cube is chosen at random and rolled, so each of its six faces is equally likely to land on top. Answer each of the following:

1. The large cube is $$3\times3\times3$$, cut into 27 unit cubes. What is the probability that the top face is painted?
2. The large cube is $$5\times5\times5$$, cut into 125 unit cubes. What is the probability that the top face is painted?
3. The large cube is $$3\times3\times3$$, and the top face of the rolled cube is painted. What is the probability that the chosen cube is a corner cube?

Assume the unit cube is chosen uniformly at random and the roll is fair.

A related existing note, Blue Cube Mystery, conditions on five unpainted faces instead of one painted face.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **3×3×3 cube:** Choosing a random cube and then a random face is the same as choosing one face uniformly from all unit-cube faces. How many unit-cube faces are there, and how many are painted?
2. **5×5×5 cube:** Count painted faces using the surface of the large cube. Can you find a formula for an $$n\times n\times n$$ cube?
3. **Corner cube given painted top:** Use the same face-counting view. Among all painted unit-cube faces, what fraction belong to corner cubes? Alternatively, apply Bayes’ theorem to the four types of cubes.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. $$3\times3\times3$$, painted top | $$\frac13$$ |
| 2. $$5\times5\times5$$, painted top | $$\frac15$$ |
| 3. $$3\times3\times3$$, corner given painted top | $$\frac49$$ |

#### 1. Turn the experiment into choosing one face {#fc-cubed-color-chance-s1}

Every unit cube is equally likely, and each of its 6 faces is equally likely to land on top. Therefore, every one of the unit-cube faces is equally likely to be the top face. The probability that the top is painted is

$$
\frac{\text{painted unit-cube faces}}{\text{all unit-cube faces}}.
$$

#### 2. Count the faces for the 3×3×3 cube {#fc-cubed-color-chance-s2}

There are $$27\times6=162$$ unit-cube faces. The painted ones are exactly the small squares on the surface of the large cube: 6 large faces with 9 squares each, so $$6\times9=54$$. Therefore,

$$
P(\text{painted top})=\frac{54}{162}=\boxed{\frac13}.
$$

#### 3. Count the faces for the 5×5×5 cube {#fc-cubed-color-chance-s3}

There are $$125\times6=750$$ unit-cube faces and $$6\times25=150$$ painted ones:

$$
P(\text{painted top})=\frac{150}{750}=\boxed{\frac15}.
$$

In general, an $$n\times n\times n$$ cube has $$6n^2$$ painted faces out of $$6n^3$$, giving $$\frac1n$$.

#### 4. Classify the 3×3×3 unit cubes {#fc-cubed-color-chance-s4}

| Type | Number of cubes | Painted faces each | Painted faces in total |
|---|---:|---:|---:|
| Corner | 8 | 3 | 24 |
| Edge | 12 | 2 | 24 |
| Face center | 6 | 1 | 6 |
| Interior | 1 | 0 | 0 |
| Total | 27 | | 54 |

The total of 54 painted faces matches Step 2.

#### 5. Find the probability of a corner cube given a painted top {#fc-cubed-color-chance-s5}

Given that the top face is painted, it is equally likely to be any of the 54 painted unit-cube faces. Of these, 24 belong to corner cubes, so

$$
P(\text{corner}\mid\text{painted top})=\frac{24}{54}=\boxed{\frac49}.
$$

Equivalently, by Bayes’ theorem,

$$
P(\text{corner}\mid\text{painted top})=\frac{\frac8{27}\cdot\frac36}{\frac13}=\frac{4/27}{1/3}=\frac49.
$$

#### 6. Interpret the result {#fc-cubed-color-chance-s6}

Corner cubes make up only $$\frac8{27}\approx30\%$$ of the cubes, but they carry $$\frac49\approx44\%$$ of the paint. Seeing a painted face is evidence in favor of cubes with more painted faces, which is why the probability of a corner rises after the observation.

</div>
</div>


<div class="fc-card" id="dice-ascendancy-exploration" data-title="Dice Ascendancy Exploration" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 25</span><span class="fc-title">Dice Ascendancy Exploration</span></div>
<div class="fc-question" markdown="1">

You roll a fair six-sided die three times. What is the probability that the three results are strictly increasing?

Assume the rolls are independent. “Strictly increasing” means first < second < third, so repeated values do not count.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. How many equally likely ordered outcomes are there for three rolls?
2. A strictly increasing sequence uses three different values. How many sets of three different values can you choose from 1 through 6?
3. For a given set of three values, how many of its orderings are strictly increasing?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Count all outcomes {#fc-dice-ascendancy-exploration-s1}

Each roll has 6 results, and the rolls are independent, so there are

$$
6^3=216
$$

equally likely ordered outcomes.

#### 2. Count the strictly increasing outcomes {#fc-dice-ascendancy-exploration-s2}

A strictly increasing outcome uses three distinct values. Conversely, any set of three distinct values can be arranged in exactly one increasing order. For example, the set $$\{2,3,6\}$$ gives only the sequence $$(2,3,6)$$.

So the number of strictly increasing outcomes equals the number of 3-element subsets of $$\{1,\ldots,6\}$$:

$$
\binom63=20.
$$

#### 3. Calculate the probability {#fc-dice-ascendancy-exploration-s3}

$$
P(\text{strictly increasing})=\frac{20}{216}=\boxed{\frac5{54}\approx9.26\%}.
$$

#### 4. Check with a symmetry argument {#fc-dice-ascendancy-exploration-s4}

The three results are all distinct with probability

$$
\frac{6\times5\times4}{216}=\frac{120}{216}.
$$

Given that they are distinct, all $$3!=6$$ relative orders are equally likely, and exactly one of them is increasing. Therefore,

$$
P(\text{strictly increasing})=\frac{120}{216}\times\frac16=\frac{20}{216}=\frac5{54}.
$$

#### 5. Why the answer is not 1/6 {#fc-dice-ascendancy-exploration-s5}

The answer $$\frac16$$ would hold if ties were impossible. With a six-sided die, about 44% of outcomes contain a repeated value, and none of those is strictly increasing. The answer is therefore much smaller than $$\frac16$$.

</div>
</div>


<div class="fc-card" id="dice-completion-quest" data-title="Dice Completion Quest" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 26</span><span class="fc-title">Dice Completion Quest</span></div>
<div class="fc-question" markdown="1">

You repeatedly roll a fair six-sided die. Consider two targets:

1. Every face 1 through 6 appears at least once. What is the expected number of rolls needed?
2. Every face appears at least twice. What is the expected number of rolls needed?

Rolls that give the first appearance of a face may also be followed by its second appearance before all faces have been seen once. Explain why it is incorrect to split target 2 into two independent phases (first collect one of each face, then wait for a second of each), and justify that the whole sequence must be considered together, for example with the tail-sum formula for expectations.

Assume the rolls are independent.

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

</div>
</div>


<div class="fc-card" id="dice-delta-dance" data-title="Dice Delta Dance" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 27</span><span class="fc-title">Dice Delta Dance</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. You roll two fair six-sided dice. What is the expected absolute difference between the two results?
2. $$X$$ and $$Y$$ are the results of two independent rolls of a fair 30-sided die numbered 1 through 30. Determine $$\mathbb E\vert X-Y\vert $$.

Assume the two rolls are independent in both parts.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Six-sided dice:** Let $$D=\vert X-Y\vert $$. For each value $$d$$, how many of the 36 ordered outcomes have $$\vert X-Y\vert =d$$?
2. **General $$n$$-sided dice:** For $$d\ge1$$, count the pairs with $$Y=X+d$$, then double for $$X=Y+d$$.
3. **Sum the series:** Compute $$\sum d\,P(D=d)$$ using the formulas for $$\sum d$$ and $$\sum d^2$$, then substitute $$n=6$$ and $$n=30$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

For an $$n$$-sided die,

$$
\boxed{\mathbb E|X-Y|=\frac{n^2-1}{3n}}.
$$

| Part | $$n$$ | Answer |
|---|---:|---:|
| 1 | 6 | $$\frac{35}{18}\approx1.94$$ |
| 2 | 30 | $$\frac{899}{90}\approx9.99$$ |

#### 1. Tabulate the six-sided case {#fc-dice-delta-dance-s1}

| $$d$$ | Outcomes with $$\lvert X-Y\rvert=d$$ | $$d\times$$ count |
|---:|---:|---:|
| 0 | 6 | 0 |
| 1 | 10 | 10 |
| 2 | 8 | 16 |
| 3 | 6 | 18 |
| 4 | 4 | 16 |
| 5 | 2 | 10 |
| Total | 36 | 70 |

Therefore,

$$
\mathbb E|X-Y|=\frac{70}{36}=\boxed{\frac{35}{18}\approx1.94}.
$$

#### 2. Count the pairs for an n-sided die {#fc-dice-delta-dance-s2}

For $$d\ge1$$, the pairs with $$Y=X+d$$ are $$X=1,\ldots,n-d$$, so there are $$n-d$$ of them. The pairs with $$X=Y+d$$ give another $$n-d$$. Hence

$$
P(|X-Y|=d)=\frac{2(n-d)}{n^2},\qquad d=1,\ldots,n-1.
$$

For $$n=6$$ this gives counts $$10,8,6,4,2$$, matching the table.

#### 3. Sum the series {#fc-dice-delta-dance-s3}

$$
\begin{aligned}
\mathbb E|X-Y|
&=\frac2{n^2}\sum_{d=1}^{n-1}d(n-d)
=\frac2{n^2}\left[n\cdot\frac{(n-1)n}2-\frac{(n-1)n(2n-1)}6\right]\\[4pt]
&=\frac{2(n-1)}n\cdot\frac{3n-(2n-1)}6
=\frac{(n-1)(n+1)}{3n}
=\frac{n^2-1}{3n}.
\end{aligned}
$$

#### 4. Apply the formula to both parts {#fc-dice-delta-dance-s4}

For $$n=6$$:

$$
\frac{36-1}{18}=\frac{35}{18}\approx1.94,
$$

which agrees with the table. For $$n=30$$:

$$
\mathbb E|X-Y|=\frac{900-1}{90}=\boxed{\frac{899}{90}\approx9.99}.
$$

#### 5. Interpret the result {#fc-dice-delta-dance-s5}

For large $$n$$, the answer is close to $$\frac n3$$. This matches the continuous version: for two independent uniform points on an interval of length $$L$$, the expected distance between them is $$\frac L3$$.

</div>
</div>


<div class="fc-card" id="dice-dilemma-2" data-title="Dice Dilemma 2" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 28</span><span class="fc-title">Dice Dilemma 2</span></div>
<div class="fc-question" markdown="1">

You choose at random between a fair four-sided die, with faces 1 through 4, and a fair six-sided die, with faces 1 through 6. You roll the chosen die and get a 2. What is the probability that you chose the four-sided die?

Assume each die is chosen with probability $$\frac12$$.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

Let $$A$$ be the event that the four-sided die was chosen, and $$T$$ the event that the roll is 2.

1. Find $$P(T\mid A)$$ and $$P(T\mid A^c)$$.
2. Use the law of total probability to find $$P(T)$$.
3. Apply Bayes’ theorem to find $$P(A\mid T)$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

Let:

- $$A$$: the four-sided die was chosen.
- $$A^c$$: the six-sided die was chosen.
- $$T$$: the roll shows 2.

#### 1. Write down the priors and likelihoods {#fc-dice-dilemma-2-s1}

Each die is equally likely to be chosen:

$$
P(A)=P(A^c)=\frac12.
$$

A 2 is one of 4 faces on the small die and one of 6 faces on the large die:

$$
P(T\mid A)=\frac14,\qquad P(T\mid A^c)=\frac16.
$$

#### 2. Find the overall probability of rolling 2 {#fc-dice-dilemma-2-s2}

By the law of total probability,

$$
P(T)=\frac14\cdot\frac12+\frac16\cdot\frac12=\frac18+\frac1{12}=\frac5{24}.
$$

#### 3. Apply Bayes’ theorem {#fc-dice-dilemma-2-s3}

$$
P(A\mid T)=\frac{P(T\mid A)P(A)}{P(T)}=\frac{\frac18}{\frac5{24}}=\boxed{\frac35=60\%}.
$$

#### 4. Interpret the result {#fc-dice-dilemma-2-s4}

A 2 can come from either die, but the four-sided die produces it more often, $$\frac14$$ against $$\frac16$$. With equal priors, the posterior odds equal this likelihood ratio, $$\frac14:\frac16=3:2$$, which gives $$\frac35$$.

Any result from 1 through 4 gives the same answer. A result of 5 or 6 would rule out the four-sided die completely.

</div>
</div>


<div class="fc-card" id="dice-duel-dilemma" data-title="Dice Duel Dilemma" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 29</span><span class="fc-title">Dice Duel Dilemma</span></div>
<div class="fc-question" markdown="1">

You can play one of two games with fair six-sided dice. Which gives a better chance of winning? Answer 1 for the first game, 2 for the second, or 3 if the chances are equal.

- **Game 1:** Roll one die 4 times. You win if at least one roll is a 6.
- **Game 2:** Roll two dice 24 times. You win if at least one roll is a double 6.

Assume all rolls are independent.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. “At least one” events are easiest through their complement. What is the probability of never succeeding?
2. In Game 1, what is the probability that a single roll is not a 6? In Game 2, what is the probability that a single roll of two dice is not a double 6?
3. Raise each failure probability to the number of attempts, subtract from 1, and compare.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Use the complement {#fc-dice-duel-dilemma-s1}

For independent attempts with success probability $$p$$, the probability of no success in $$n$$ attempts is $$(1-p)^n$$. Therefore,

$$
P(\text{at least one success})=1-(1-p)^n.
$$

#### 2. Calculate Game 1 {#fc-dice-duel-dilemma-s2}

A single die is not a 6 with probability $$\frac56$$. Over 4 rolls,

$$
P(\text{win Game 1})=1-\left(\frac56\right)^4=1-\frac{625}{1296}=\frac{671}{1296}\approx51.77\%.
$$

#### 3. Calculate Game 2 {#fc-dice-duel-dilemma-s3}

Two dice show a double 6 with probability $$\frac1{36}$$. Over 24 rolls,

$$
P(\text{win Game 2})=1-\left(\frac{35}{36}\right)^{24}\approx1-0.5086=49.14\%.
$$

#### 4. Compare the games {#fc-dice-duel-dilemma-s4}

$$
51.77\%>49.14\%,
$$

so Game 1 is better:

$$
\boxed{1}.
$$

#### 5. Why the games are not equal {#fc-dice-duel-dilemma-s5}

A tempting argument says both games are equal: Game 1 gives $$4\times\frac16=\frac23$$ and Game 2 gives $$24\times\frac1{36}=\frac23$$. That calculation is the **expected number of successes**, not the probability of at least one. It counts outcomes with several successes more than once. Multiple successes are relatively more common in Game 1, where each attempt is more likely to succeed, so the overcount differs between the games.

This is the historical problem of the Chevalier de Méré, which helped motivate the early development of probability theory.

</div>
</div>


<div class="fc-card" id="dice-duel-dynamics" data-title="Dice Duel Dynamics" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 30</span><span class="fc-title">Dice Duel Dynamics</span></div>
<div class="fc-question" markdown="1">

Four people each roll a fair six-sided die. The person with the highest roll teams up with the person with the lowest roll, and the two people with the middle rolls form the other team. The team with the larger combined total wins, and the payoff is the difference between the two totals. Determine the probability of each outcome (the highest-plus-lowest team wins, the middle team wins, or a tie) and the expected payoff.

Assume the rolls are independent. With ties in the rolls, sort the four values and pair the largest with the smallest; this does not affect the totals. Measure the payoff as the signed difference (highest-plus-lowest total minus middle total), and also report the expected winning margin, its absolute value.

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


<div class="fc-card" id="dice-fusion-fun" data-title="Dice Fusion Fun" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 31</span><span class="fc-title">Dice Fusion Fun</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. You need to simulate a fair 15-sided die, but you only have two standard six-sided dice. How can you generate one of 15 equally likely outcomes?
2. You need a uniform random integer from 1 through 10 using only rolls of a fair six-sided die. Do it by mapping each roll to a binary digit, using several rolls to build a binary number, and accepting that number if it lies in a target range; otherwise repeat. Explain why every valid outcome is equally likely.

Assume all rolls are independent, and you may roll as many times as needed.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **15-sided die:** Two dice give 36 equally likely ordered outcomes. Number them, and use only a multiple of 15 of them. What do you do with the rest?
2. **Alternative for part 1:** $$15=3\times5$$. Can one die produce a uniform choice from 3 values, and the other a uniform choice from 5 values?
3. **Binary digits:** Which property of a die roll is equally likely to be 0 or 1? How many binary digits are needed to cover 10 values?
4. **Rejection:** Show that, conditional on acceptance, every accepted value has the same probability. Then compute the expected number of rolls.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Method | Expected rolls |
|---|---|---:|
| 1 | Two dice, accept 30 of 36 outcomes | $$\frac65$$ pairs |
| 2 | Four parity bits, accept 10 of 16 values | $$\frac{32}5=6.4$$ |

#### 1. Number the outcomes of two dice {#fc-dice-fusion-fun-s1}

Roll both dice and record the ordered pair $$(a,b)$$. Assign it the number

$$
n=6(a-1)+b,
$$

which runs through $$1,2,\ldots,36$$, each with probability $$\frac1{36}$$.

#### 2. Accept 30 outcomes for the 15-sided die {#fc-dice-fusion-fun-s2}

If $$n\le30$$, output

$$
((n-1)\bmod15)+1.
$$

Each output value comes from exactly two of the numbers $$1,\ldots,30$$, for example $$n=1$$ and $$n=16$$ both give 1. If $$n>30$$, discard the roll and roll both dice again.

Given acceptance, each of the 30 numbers is equally likely, so each of the 15 outputs has probability $$\frac2{30}=\frac1{15}$$. An attempt succeeds with probability $$\frac{30}{36}=\frac56$$, so the expected number of attempts is $$\frac65$$.

**Alternative:** The first die gives a uniform choice from 3 values with no rejection, because $$(a-1)\bmod3$$ takes each value for exactly two faces. Roll the second die until it is not a 6 to get a uniform value from 1 through 5. Combining a choice of 3 and a choice of 5 gives 15 equally likely outcomes.

#### 3. Build binary digits from die rolls {#fc-dice-fusion-fun-s3}

A roll is odd with probability $$\frac36=\frac12$$ and even with probability $$\frac12$$. Map odd to 0 and even to 1. Each roll then gives one fair, independent binary digit.

Ten values need 4 binary digits, since $$2^3=8<10\le16=2^4$$. Roll four times and read the bits as a number $$B$$ from 0 to 15. Each value of $$B$$ has probability $$\frac1{16}$$.

#### 4. Accept or repeat {#fc-dice-fusion-fun-s4}

- If $$0\le B\le9$$, output $$B+1$$.
- If $$10\le B\le15$$, discard all four rolls and start again.

Given acceptance, each value from 0 to 9 has probability

$$
\frac{1/16}{10/16}=\frac1{10}.
$$

Attempts are independent, and each succeeds with probability $$\frac{10}{16}$$, so the process ends with probability 1. The final output is uniform on $$\{1,\ldots,10\}$$ regardless of how many attempts it takes.

#### 5. Calculate the expected number of rolls {#fc-dice-fusion-fun-s5}

The number of attempts is geometric with success probability $$\frac58$$, so on average $$\frac85$$ attempts are needed, each using 4 rolls:

$$
\mathbb E[\text{rolls}]=4\times\frac85=\boxed{\frac{32}5=6.4}.
$$

#### 6. A faster method (supplementary) {#fc-dice-fusion-fun-s6}

The binary method wastes information, because it uses only the parity of each roll. A more efficient method uses one roll for a single bit (odd or even) and a second roll, rerolled while it shows 6, for a value $$j$$ from 1 through 5. Output $$5\times\text{bit}+j$$. This is uniform on 1 through 10 and uses on average

$$
1+\frac65=2.2
$$

rolls, compared with 6.4 for the binary method.

</div>
</div>


<div class="fc-card" id="dice-redux-quandary" data-title="Dice Redux Quandary" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 32</span><span class="fc-title">Dice Redux Quandary</span></div>
<div class="fc-question" markdown="1">

A fair six-sided die shows the numbers 1 through 6. The number on one randomly chosen face is reduced by 1. What is the probability of rolling an even number with the altered die?

Assume the altered face is chosen uniformly at random, the die is still fair after the change, and 0 counts as even.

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


<div class="fc-card" id="dice-triad-triumph" data-title="Dice Triad Triumph" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 33</span><span class="fc-title">Dice Triad Triumph</span></div>
<div class="fc-question" markdown="1">

You roll 5 fair six-sided dice and add the highest 3 results. What is the probability that this total equals 18?

Assume the dice are independent.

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


<div class="fc-card" id="dicey-decisions" data-title="Dicey Decisions" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 34</span><span class="fc-title">Dicey Decisions</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. A casino offers a game with a six-sided die that pays the number rolled. You roll once. If you are satisfied, you collect that payout. Otherwise, you may roll a second time and must accept the second result. What is the fair value of this game?
2. A 100-sided die is numbered 1 through 100. You roll it and see the result. You can either keep that value in dollars, or pay one dollar to discard it and roll again, keeping the second result no matter what. What is the fair price to play if you use the optimal strategy?

Assume the dice are fair, rolls are independent, and the fair value is the expected payout under the optimal strategy. In part 2, the payout is the kept value minus any reroll cost.

A related existing note, Optimal Die Strategy, allows unlimited paid rerolls. Here only one reroll is allowed, so the decision is a single comparison.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Six-sided die:** If you reroll, what is your expected payout? Keep the first roll only when it beats that value.
2. **Six-sided die:** Average the payout over the six possible first rolls under that rule.
3. **100-sided die:** Rerolling is worth the expected second roll minus the cost. Which first rolls are worth keeping?
4. **100-sided die:** Split the expected payout into the kept first rolls and the rerolled cases.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Optimal rule | Fair value |
|---|---|---:|
| 1. Six-sided die | Keep 4, 5 or 6 | $$\frac{17}4=4.25$$ |
| 2. 100-sided die, reroll costs 1 | Keep 50 or more | $$\frac{12501}{200}=62.505$$ |

#### 1. Value the second roll {#fc-dicey-decisions-s1}

A second roll must be accepted, so its expected value is the plain average of a die. For a six-sided die,

$$
\mathbb E[\text{second roll}]=\frac{1+2+\cdots+6}6=3.5.
$$

#### 2. Choose the keeping rule for the six-sided die {#fc-dicey-decisions-s2}

After seeing the first roll $$x$$, keep it if $$x>3.5$$ and reroll if $$x<3.5$$. So you keep 4, 5 or 6, and reroll 1, 2 or 3.

#### 3. Calculate the fair value for the six-sided die {#fc-dicey-decisions-s3}

$$
\mathbb E[\text{payout}]=\frac{4+5+6}6+\frac36\times3.5=2.5+1.75=\boxed{\frac{17}4=4.25}.
$$

The option to reroll adds 0.75 to the value of a single roll.

#### 4. Choose the keeping rule for the 100-sided die {#fc-dicey-decisions-s4}

The second roll has mean $$\frac{1+100}2=50.5$$, but it costs one dollar, so rerolling is worth

$$
50.5-1=49.5.
$$

Keep the first roll $$x$$ if $$x>49.5$$, that is, if $$x\ge50$$. Reroll if $$x\le49$$.

#### 5. Calculate the fair value for the 100-sided die {#fc-dicey-decisions-s5}

The kept rolls 50 through 100 contribute their values, each with probability $$\frac1{100}$$. The 49 rerolled cases each contribute 49.5:

$$
\begin{aligned}
\mathbb E[\text{payout}]
&=\frac{50+51+\cdots+100}{100}+\frac{49}{100}\times49.5\\[4pt]
&=\frac{3825}{100}+\frac{2425.5}{100}\\[4pt]
&=\boxed{\frac{12501}{200}=62.505}.
\end{aligned}
$$

#### 6. Verify the threshold {#fc-dicey-decisions-s6}

Keeping from a threshold $$t$$ gives an expected payout of $$\frac1{100}\left[\sum_{k=t}^{100}k+(t-1)\times49.5\right]$$. Near the optimum:

| Threshold $$t$$ | 48 | 49 | 50 | 51 | 52 |
|---|---:|---:|---:|---:|---:|
| Expected payout | 62.485 | 62.500 | 62.505 | 62.500 | 62.485 |

The maximum is at $$t=50$$, as the comparison in Step 4 predicts.

#### 7. Interpret the result {#fc-dicey-decisions-s7}

In both games, the rule is to compare what you hold with what you **expect** to get by continuing, after subtracting any cost. Past costs are irrelevant, and only the comparison at the moment of decision matters. With unlimited rerolls, as in Optimal Die Strategy, the value of continuing itself depends on the strategy, so the threshold has to be found differently.

</div>
</div>


<div class="fc-card" id="dicey-dilemma" data-title="Dicey Dilemma" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 35</span><span class="fc-title">Dicey Dilemma</span></div>
<div class="fc-question" markdown="1">

You are offered a choice: either roll one fair six-sided die and receive the square of the result, or roll two fair six-sided dice and receive the product of their results. Which option has the higher expected payout, and by how much?

Assume the payout is the number obtained, the dice are independent in the second option, and “better” means higher expected payout.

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


<div class="fc-card" id="digit-jigsaw-quest" data-title="Digit Jigsaw Quest" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 36</span><span class="fc-title">Digit Jigsaw Quest</span></div>
<div class="fc-question" markdown="1">

Find the smallest positive integer whose digits multiply to exactly 10000.

Assume ordinary decimal notation. The product is taken over all digits of the number.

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

</div>
</div>


<div class="fc-card" id="duel-mowers-dash" data-title="Duel Mowers Dash" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 37</span><span class="fc-title">Duel Mowers Dash</span></div>
<div class="fc-question" markdown="1">

Mr. Rabbit can mow a lawn in 1 hour, while Mr. Turtle takes 1 hour and 15 minutes. How long, in minutes, will it take them to mow one lawn working together?

Assume each works at a constant rate, and working together their rates add.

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

</div>
</div>


<div class="fc-card" id="even-odd-duel" data-title="Even Odd Duel" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 38</span><span class="fc-title">Even Odd Duel</span></div>
<div class="fc-question" markdown="1">

You repeatedly roll two fair dice. If the total is even, you win immediately. If the total is 7, I win immediately. If the total is odd but not 7, you roll again. What is the probability that you eventually win?

Assume all rolls are independent.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Find the probabilities of the three kinds of roll: even total, total 7, and odd total other than 7.
2. After a roll that continues the game, the situation is exactly the same as at the start.
3. Let $$p$$ be your winning probability. Write an equation for $$p$$ by conditioning on the first roll, or condition on the roll that ends the game.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Classify a single roll {#fc-even-odd-duel-s1}

Of the 36 equally likely ordered outcomes:

- **Even total:** both dice even or both odd, $$9+9=18$$ outcomes, probability $$\frac12$$.
- **Total 7:** $$(1,6),(2,5),\ldots,(6,1)$$, 6 outcomes, probability $$\frac16$$.
- **Odd, not 7:** the remaining $$36-18-6=12$$ outcomes, probability $$\frac13$$.

#### 2. Set up the equation {#fc-even-odd-duel-s2}

Let $$p$$ be your probability of winning. Condition on the first roll:

- with probability $$\frac12$$ you win immediately;
- with probability $$\frac16$$ you lose immediately;
- with probability $$\frac13$$ the game restarts, and you then win with probability $$p$$.

Therefore,

$$
p=\frac12+\frac13p.
$$

#### 3. Solve {#fc-even-odd-duel-s3}

$$
\frac23p=\frac12\quad\Longrightarrow\quad p=\boxed{\frac34}.
$$

#### 4. Check by conditioning on the final roll {#fc-even-odd-duel-s4}

The game ends on the first roll that is even or a 7. Given that a roll ends the game, it is even with probability

$$
\frac{P(\text{even})}{P(\text{even})+P(7)}=\frac{1/2}{1/2+1/6}=\frac34.
$$

The rolls that continue the game are irrelevant: they only delay the result.

#### 5. Interpret the result {#fc-even-odd-duel-s5}

Your winning outcomes are three times as likely as mine on each roll, 18 outcomes against 6, so you win three games out of four. The game also ends with probability 1, since each roll ends it with probability $$\frac23$$.

</div>
</div>


<div class="fc-card" id="ferry-flux" data-title="Ferry Flux" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 39</span><span class="fc-title">Ferry Flux</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. A ferry starts with an unknown number of passengers. At the first stop, $$\frac34$$ of them get off and 7 new passengers board. The same thing happens at 2 more stops, after which the ferry reaches its final destination. What is the minimum number of passengers that could be on board at the end?
2. A bus starts with a whole number of passengers. At each stop, three quarters of them get off, and then exactly 7 new passengers board. This repeats for an indefinite number of stops, and the number of passengers must be a whole number after every stop. What is the smallest possible starting number?

Assume the number getting off at each stop is a whole number, so the count before each stop must be divisible by 4, and the starting count is a non-negative integer.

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


<div class="fc-card" id="flip-symmetry" data-title="Flip Symmetry" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 40</span><span class="fc-title">Flip Symmetry</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. You flip four fair coins at once. What is the probability that the number of heads is even? What is the probability that it is odd?
2. You toss 100 fair coins at once. What is the probability of an odd number of heads?

Assume all flips are independent.

A related note, Coin Flip Paradox, covers coins with different probabilities of heads.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Four coins:** List the possible even numbers of heads, and count each with $$\binom4k$$.
2. **Any number of coins:** Flip all coins except the last. Whatever parity they produce, what is the chance that the last coin makes the total even?
3. **100 coins:** Apply the same argument. Does the number of coins matter, as long as there is at least one?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Four coins, even number of heads | $$\frac12$$ |
| 1. Four coins, odd number of heads | $$\frac12$$ |
| 2. 100 coins, odd number of heads | $$\frac12$$ |

#### 1. Count directly for four coins {#fc-flip-symmetry-s1}

There are $$2^4=16$$ equally likely sequences. An even number of heads means 0, 2, or 4 heads:

$$
\binom40+\binom42+\binom44=1+6+1=8.
$$

Therefore,

$$
P(\text{even})=\frac8{16}=\boxed{\frac12},\qquad P(\text{odd})=1-\frac12=\boxed{\frac12}.
$$

#### 2. Let the last coin decide {#fc-flip-symmetry-s2}

Flip all coins except the last one, and let $$S$$ be the number of heads so far.

- If $$S$$ is even, the total is even exactly when the last coin is tails.
- If $$S$$ is odd, the total is even exactly when the last coin is heads.

Either way, the last coin is fair and independent of $$S$$, so it makes the total even with probability $$\frac12$$. This works for any number of coins $$n\ge1$$.

#### 3. Apply it to 100 coins {#fc-flip-symmetry-s3}

By Step 2,

$$
P(\text{odd number of heads among 100 coins})=\boxed{\frac12}.
$$

#### 4. Check with the binomial theorem {#fc-flip-symmetry-s4}

The difference between the even and odd counts is

$$
\sum_{k=0}^n(-1)^k\binom nk=(1-1)^n=0\qquad(n\ge1).
$$

So exactly half of the $$2^n$$ sequences have an even number of heads.

#### 5. Interpret the result {#fc-flip-symmetry-s5}

The answer does not depend on the number of coins. It also does not need **every** coin to be fair. One fair coin, flipped independently of the others, is enough to make the parity a fair coin flip, as shown in Coin Flip Paradox.

</div>
</div>


<div class="fc-card" id="handshake-enigma" data-title="Handshake Enigma" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 41</span><span class="fc-title">Handshake Enigma</span></div>
<div class="fc-question" markdown="1">

There are 30 people forming 15 married couples. Each person may shake hands with anyone except themselves and their own spouse, and no pair shakes hands more than once. Among these 30 people, 29 have handshake counts that are all different. How many hands did the remaining person shake?

Assume handshakes are mutual: if A shakes hands with B, both count it.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. What is the largest number of handshakes any one person can make? How many possible counts are there?
2. The 29 different counts must use every possible value except one. Which values do they take?
3. The person with the largest count shook hands with everyone except one person. Who must the person with 0 handshakes be?
4. Remove that couple. How do the counts of everyone else change? Repeat the argument.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

Call the person whose count is unknown $$X$$.

#### 1. Find the possible counts {#fc-handshake-enigma-s1}

Each person can shake hands with at most $$30-2=28$$ people: everyone except themselves and their spouse. So each count is one of the 29 values

$$
0,1,2,\ldots,28.
$$

The 29 people other than $$X$$ have different counts, so they use **every** value from 0 to 28 exactly once.

#### 2. Pair the largest count with the smallest {#fc-handshake-enigma-s2}

The person with 28 handshakes shook hands with everyone except their spouse. Therefore, everyone except that spouse has at least one handshake. The person with 0 handshakes must be the spouse of the person with 28.

#### 3. Remove that couple and repeat {#fc-handshake-enigma-s3}

Remove the couple with counts 28 and 0. Every remaining person shook hands with the person with 28, and none with the person with 0, so each remaining count drops by exactly 1. The other 27 people now have counts

$$
1-1,\ 2-1,\ \ldots,\ 27-1=0,1,\ldots,26,
$$

all different, and $$X$$’s count also drops by 1. This is the same situation as before, with 14 couples and a maximum of 26 handshakes per person. The same argument shows that the people with original counts 27 and 1 are married. Remove them too.

#### 4. Continue until one couple remains {#fc-handshake-enigma-s4}

Each step removes the couple with the largest and smallest remaining counts:

$$
(28,0),\ (27,1),\ (26,2),\ \ldots,\ (15,13).
$$

That is 14 couples, using every value except 14. The remaining couple consists of $$X$$ and the person with 14 handshakes.

#### 5. Find X’s count {#fc-handshake-enigma-s5}

After the 14 removals, $$X$$ and their spouse are the only people left, and they cannot shake hands with each other. So each has 0 handshakes in the reduced group. $$X$$ lost exactly 1 handshake at each of the 14 steps, so originally

$$
\boxed{X\text{ shook 14 hands}}.
$$

#### 6. Interpret the result {#fc-handshake-enigma-s6}

$$X$$ has the same count as their spouse, 14, which is exactly half of the maximum of 28. The couples pair counts that add to 28, and the middle value 14 is the only one that cannot be paired with a different value, so it must be shared within the last couple.

</div>
</div>


<div class="fc-card" id="heads-marathon" data-title="Heads Marathon" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 42</span><span class="fc-title">Heads Marathon</span></div>
<div class="fc-question" markdown="1">

Thirty people each flip their own fair coin 162 times. What is the expected value of the longest unbroken run of heads among all 30 people?

Assume all flips are independent. Each person’s flips form a separate sequence, so a run cannot continue from one person’s flips into another’s, and the answer is the expected maximum over the 30 longest runs.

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


<div class="fc-card" id="lantern-bridge-dash" data-title="Lantern Bridge Dash" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 43</span><span class="fc-title">Lantern Bridge Dash</span></div>
<div class="fc-question" markdown="1">

David, Emma, Frank, and Grace must cross a river at night by a bridge that holds at most 2 people at a time. They have only 1 lantern, which must be carried on every crossing. A pair crosses at the pace of the slower person. David takes 10 minutes, Emma 5 minutes, Frank 2 minutes, and Grace 1 minute. What is the minimum total time for everyone to reach the other side?

Assume the lantern cannot be thrown across, and each crossing takes the time of the slowest person on it.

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


<div class="fc-card" id="light-isolation-puzzle" data-title="Light Isolation Puzzle" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 44</span><span class="fc-title">Light Isolation Puzzle</span></div>
<div class="fc-question" markdown="1">

A $$3\times3$$ grid of lamps has each lamp lit independently with probability $$\frac12$$. What is the probability that no two neighboring lamps (lamps in cells that share a side) are both lit?

Assume lamps are independent, and diagonal neighbors do not count as neighbors.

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

</div>
</div>


<div class="fc-card" id="line-division-puzzle" data-title="Line Division Puzzle" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 45</span><span class="fc-title">Line Division Puzzle</span></div>
<div class="fc-question" markdown="1">

What is the greatest number of regions into which 10 straight lines, no two parallel, can divide a plane? For example, one line divides the plane into 2 regions.

Assume the maximum is reached by lines in general position: no two parallel and no three through a common point.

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


<div class="fc-card" id="lucky-door-rollers" data-title="Lucky Door Rollers" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 46</span><span class="fc-title">Lucky Door Rollers</span></div>
<div class="fc-question" markdown="1">

There are 100 doors, each hiding one dollar. You roll a fair 100-sided die 100 times. Each time you roll a number, you open the corresponding door and collect its dollar if that door has not been opened before. What is the expected total amount you collect?

Assume the rolls are independent, and each door can pay out only once.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. The total collected equals the number of distinct doors opened. Write it as a sum of indicator variables, one per door.
2. What is the probability that a particular door is never rolled in 100 rolls?
3. Use linearity of expectation. The indicators are not independent, but linearity does not need them to be.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Write the total as a sum of indicators {#fc-lucky-door-rollers-s1}

For door $$i$$, let $$I_i=1$$ if it is opened at least once and $$I_i=0$$ otherwise. The amount collected is

$$
T=I_1+I_2+\cdots+I_{100}.
$$

#### 2. Find the probability that a door is opened {#fc-lucky-door-rollers-s2}

A single roll misses door $$i$$ with probability $$\frac{99}{100}$$. The rolls are independent, so

$$
P(\text{door }i\text{ never opened})=\left(\frac{99}{100}\right)^{100},
\qquad
\mathbb E[I_i]=1-\left(\frac{99}{100}\right)^{100}.
$$

#### 3. Apply linearity of expectation {#fc-lucky-door-rollers-s3}

All 100 doors have the same expectation, so

$$
\mathbb E[T]=100\left[1-\left(\frac{99}{100}\right)^{100}\right]=\boxed{\approx63.40}.
$$

#### 4. Why linearity is valid here {#fc-lucky-door-rollers-s4}

The indicators are dependent: if one door is opened often, fewer rolls remain for the others. Linearity of expectation holds for **any** random variables, dependent or not, so this dependence does not affect the calculation.

#### 5. Interpret the result {#fc-lucky-door-rollers-s5}

Since $$\left(1-\frac1n\right)^n\approx e^{-1}$$, about $$\frac1e\approx36.8\%$$ of the doors are never opened, and you collect about $$100\left(1-\frac1e\right)\approx63.2$$. The exact value, 63.40, is slightly higher. Even with as many rolls as doors, repeats waste more than a third of the rolls.

</div>
</div>


<div class="fc-card" id="lucky-streak-gamble" data-title="Lucky Streak Gamble" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 47</span><span class="fc-title">Lucky Streak Gamble</span></div>
<div class="fc-question" markdown="1">

You repeatedly roll a fair six-sided die. A roll of 1 through 5 is added to your total. You may stop at any time and keep your total. If you ever roll a 6, your total resets to 0 and the game ends. What stopping rule maximizes your expected score, and what is that maximum expected value?

Assume rolls are independent, and you decide whether to roll again after seeing each result.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. With current total $$s$$, compare stopping with rolling exactly once more and then stopping. What is the expected total after one more roll?
2. Find the values of $$s$$ for which one more roll increases the expected total.
3. Once the rule says stop, can rolling ever lead to a position where the rule says continue? Use this to argue the one-step rule is optimal.
4. Compute the expected score of that rule by working backward from the stopping totals.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

The optimal rule is to **keep rolling while your total is below 15, and stop as soon as it reaches 15 or more**. The maximum expected score is

$$
\boxed{\frac{2893395172951}{470184984576}\approx6.15}.
$$

#### 1. Compare stopping with one more roll {#fc-lucky-streak-gamble-s1}

With total $$s$$, one more roll gives $$s+k$$ for $$k=1,\ldots,5$$, each with probability $$\frac16$$, and 0 with probability $$\frac16$$:

$$
\mathbb E[\text{total after one roll}]=\frac16\sum_{k=1}^5(s+k)=\frac{5s+15}6.
$$

#### 2. Find when one more roll helps {#fc-lucky-streak-gamble-s2}

Rolling once more beats stopping when

$$
\frac{5s+15}6>s\quad\Longleftrightarrow\quad s<15.
$$

The expected gain from the dice is $$\frac{15}6=2.5$$, while the expected loss is $$\frac s6$$. At $$s=15$$ they balance exactly, so stopping and rolling are equally good there.

#### 3. Why this one-step rule is optimal {#fc-lucky-streak-gamble-s3}

Once $$s\ge15$$, any further roll either ends the game or increases the total, which keeps it at least 15. So once stopping is favorable, it stays favorable after any continuation. For such problems, the rule “stop as soon as one more step does not help” is optimal. Below 15, rolling once more already increases the expected total, so stopping early can never be optimal.

#### 4. Compute the value of the rule {#fc-lucky-streak-gamble-s4}

Let $$V(s)$$ be the expected final score from total $$s$$ under the rule. Then $$V(s)=s$$ for $$s\ge15$$, and

$$
V(s)=\frac16\sum_{k=1}^5V(s+k)\qquad(s<15),
$$

since a 6 gives 0. Working backward from $$s=14$$ down to $$s=0$$ is mechanical but long, so a short exact computation finishes it:

```python
from fractions import Fraction as F
from functools import lru_cache

@lru_cache(None)
def V(s):
    if s >= 15:
        return F(s)          # stop and keep the total
    return sum(V(s + k) for k in range(1, 6)) / 6   # a 6 contributes 0

print(V(0), float(V(0)))     # exact recurrence, not a simulation
```

The result is

$$
V(0)=\frac{2893395172951}{470184984576}\approx6.15.
$$

#### 5. Interpret the result {#fc-lucky-streak-gamble-s5}

Stopping at 15 does not mean you usually end with 15. Many games end with a 6 and a score of 0, which pulls the average down to about 6.15. The threshold comes from a simple balance: one more roll gains 2.5 on average and risks losing your whole total with probability $$\frac16$$, which is worth it only while $$\frac s6<2.5$$.

</div>
</div>


<div class="fc-card" id="max-stone-product" data-title="Max Stone Product" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 48</span><span class="fc-title">Max Stone Product</span></div>
<div class="fc-question" markdown="1">

Suppose you have 20 stones, and you can place these stones into groups of any size. For example, if you form 10 groups of size 2, the score is the product of the group sizes, namely $$2^{10}$$. Determine the maximum possible score by choosing the optimal grouping.

All stones must be used, and each group must contain a positive integer number of stones.

**Variant:** You have 100 pennies instead, organized into stacks, and your payout is the product of the stack sizes. For example, stacks of 10, 20 and 70 pay $$10\cdot20\cdot70=14000$$. The best arrangement pays $$a\cdot b^c$$, where $$a$$ and $$b$$ are coprime. Determine $$abc$$.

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


<div class="fc-card" id="optimal-die-strategy" data-title="Optimal Die Strategy" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 49</span><span class="fc-title">Optimal Die Strategy</span></div>
<div class="fc-question" markdown="1">

You have a 100-sided die where the number on the top face represents the dollar amount you win. You may reroll as many times as you want, but each additional roll costs one dollar. What strategy maximizes your net winnings?

Assume the die is fair, numbered 1 through 100, successive rolls are independent, and the first roll is free. The objective is to maximize expected net winnings.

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


<div class="fc-card" id="orb-forecast-challenge" data-title="Orb Forecast Challenge" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 50</span><span class="fc-title">Orb Forecast Challenge</span></div>
<div class="fc-question" markdown="1">

A bag holds 4 orbs: 2 blue and 2 red. You draw them one at a time without replacement. Before each draw, you predict the color of the next orb, and you earn one dollar for each correct prediction. What is the expected value of your winnings under the best strategy?

Assume each remaining orb is equally likely to be drawn next, and you see each orb’s color after it is drawn.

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


<div class="fc-card" id="orbital-reunion" data-title="Orbital Reunion" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 51</span><span class="fc-title">Orbital Reunion</span></div>
<div class="fc-question" markdown="1">

Three planets orbit a star in the same direction and in the same plane. The first completes an orbit every 40 years, the second every 60 years, and the third every 90 years. The three planets are currently in a straight line with the star. After how many years will all three next be aligned with the star again?

Assume circular orbits at constant angular speeds, all three planets start on the same side of the star, and “aligned” means all three are again on one ray from the star.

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


<div class="fc-card" id="ordered-triple-comparison" data-title="Ordered Triple Comparison" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 52</span><span class="fc-title">Ordered Triple Comparison</span></div>
<div class="fc-question" markdown="1">

Two players A and B play a game. Player A randomly chooses 3 distinct integers from 1 to 9 and then arranges them in descending order to form an ordered triple. Player B does the same with 3 distinct integers chosen from 1 to 8. Determine the probability that the ordered triple produced by player A is strictly larger than that produced by player B. Solve this problem by hand.

Assume each player chooses uniformly and independently. Triples are compared **lexicographically**: compare the first entries; if equal, compare the second entries; if those are also equal, compare the third entries. Requiring all three corresponding entries to be strictly larger would be a different problem.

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


<div class="fc-card" id="passenger-puzzle-roll" data-title="Passenger Puzzle Roll" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 53</span><span class="fc-title">Passenger Puzzle Roll</span></div>
<div class="fc-question" markdown="1">

Two fair six-sided dice are rolled, and their results are multiplied. What is the probability that the product is a perfect square?

Assume the dice are independent, and 1 counts as a perfect square.

This question was originally paired with a bus-passenger puzzle (three quarters get off and 7 get on at each stop). That part is solved in Ferry Flux, which shows it has no whole-number solution when the stops continue indefinitely.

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


<div class="fc-card" id="poison-puzzle" data-title="Poison Puzzle" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 54</span><span class="fc-title">Poison Puzzle</span></div>
<div class="fc-question" markdown="1">

A king has 8 barrels of wine, one of which is poisoned. Anyone who drinks any amount from the poisoned barrel dies exactly 1 month later. Three servants are willing to taste the wine. What is the least number of months needed to identify the poisoned barrel?

Assume each servant can taste from any number of barrels at the start, and you learn only who dies.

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


<div class="fc-card" id="power-surprise" data-title="Power Surprise" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 55</span><span class="fc-title">Power Surprise</span></div>
<div class="fc-question" markdown="1">

Given the function $$f(x)=x^x$$, find its derivative with respect to $$x$$.

Assume $$x>0$$, so that $$x^x$$ is defined as $$e^{x\ln x}$$.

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


<div class="fc-card" id="prime-dice-quest" data-title="Prime Dice Quest" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 56</span><span class="fc-title">Prime Dice Quest</span></div>
<div class="fc-question" markdown="1">

You roll two six-sided dice whose faces are labeled with the first 6 prime numbers: 2, 3, 5, 7, 11, and 13. What is the probability that the sum of the two top faces is prime?

Assume the dice are fair and independent.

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


<div class="fc-card" id="prime-pair-puzzle" data-title="Prime Pair Puzzle" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 57</span><span class="fc-title">Prime Pair Puzzle</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. Two different primes are chosen at random from those between 1 and 20, inclusive. What is the probability that their sum is even?
2. Four different primes are chosen at random from the first 16 primes. What is the probability that their sum is even?

Assume every set of distinct primes of the required size is equally likely.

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


<div class="fc-card" id="river-rush-riddle" data-title="River Rush Riddle" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 58</span><span class="fc-title">River Rush Riddle</span></div>
<div class="fc-question" markdown="1">

You are in a river of unknown width and current speed. If you stay still in the water and do not swim, it takes you 6 seconds to reach the other side. If you swim with the current at 3 feet per second, it takes 4 seconds. What is the width of the river, in feet?

Assume, as the puzzle intends, that the current carries you along the crossing distance, and swimming with the current adds your swimming speed to the current speed. Both speeds are constant.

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


<div class="fc-card" id="roadside-roulette" data-title="Roadside Roulette" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 59</span><span class="fc-title">Roadside Roulette</span></div>
<div class="fc-question" markdown="1">

Sitting beside a road, you note that on average 1 car passes every 20 minutes. What is the probability that exactly one car passes during a given 5-minute interval?

Assume cars arrive independently at a constant average rate, so the number of cars in any interval follows a Poisson distribution.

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

</div>
</div>


<div class="fc-card" id="scissor-showdown" data-title="Scissor Showdown" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 60</span><span class="fc-title">Scissor Showdown</span></div>
<div class="fc-question" markdown="1">

You play rock, paper, scissors against an opponent who cannot choose rock. Each win earns you one dollar, each loss costs you one dollar, and a tie changes nothing. With optimal play by both sides, what is your expected gain per round?

Assume both players may use mixed (randomized) strategies, and the opponent plays optimally to minimize your gain. Rock beats scissors, scissors beat paper, and paper beats rock.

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


<div class="fc-card" id="sock-grab-dilemma" data-title="Sock Grab Dilemma" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 61</span><span class="fc-title">Sock Grab Dilemma</span></div>
<div class="fc-question" markdown="1">

Your drawer holds 2 black socks, 4 blue socks, and 5 grey socks. You pick socks without looking. What is the least number of socks you must take to be sure of having a matching pair of the same color?

Assume you cannot see the socks while picking, so the answer must work in the worst case.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. How many colors are there?
2. What is the largest number of socks you could take without getting two of the same color?
3. What happens when you take one more sock? Which principle does this use?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Find the worst case {#fc-sock-grab-dilemma-s1}

There are 3 colors. You can take one sock of each color, black, blue, and grey, without making a pair. So

$$
3\text{ socks}
$$

are not enough to guarantee a match.

#### 2. Add one more sock {#fc-sock-grab-dilemma-s2}

A fourth sock must be black, blue, or grey, and each color already has one sock in your hand. So it completes a pair. This is the **pigeonhole principle**: 4 socks in 3 color groups force at least one group to contain 2 socks.

#### 3. State the answer {#fc-sock-grab-dilemma-s3}

$$
\boxed{4}.
$$

#### 4. Why the sock counts do not matter {#fc-sock-grab-dilemma-s4}

The numbers 2, 4, and 5 are a distraction. Only the number of colors matters, as long as every color has at least two socks so that a pair is possible. Black has exactly 2, which is enough.

The question asks for a guarantee, not a probability. Taking 2 socks **might** give a pair, but only 4 socks make a pair certain.

</div>
</div>


<div class="fc-card" id="speedy-trio-quest" data-title="Speedy Trio Quest" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 62</span><span class="fc-title">Speedy Trio Quest</span></div>
<div class="fc-question" markdown="1">

There are 25 horses, each with a different constant speed. A race can include at most 5 horses, and it shows only their finishing order, not their times. What is the fewest number of races needed to determine the 3 fastest horses, in order?

Assume speeds never change, so a faster horse always beats a slower one.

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


<div class="fc-card" id="stamp-sum-limit" data-title="Stamp Sum Limit" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 63</span><span class="fc-title">Stamp Sum Limit</span></div>
<div class="fc-question" markdown="1">

You have an unlimited supply of stamps worth 5 and 21. What is the largest total value that cannot be made using these stamps?

Assume totals are made by using non-negative whole numbers of each stamp.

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


<div class="fc-card" id="triple-ten-toss" data-title="Triple Ten Toss" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 64</span><span class="fc-title">Triple Ten Toss</span></div>
<div class="fc-question" markdown="1">

What is the probability of rolling a total of 10 with three fair six-sided dice?

Assume the dice are independent.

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


<div class="fc-card" id="triple-toss-trail" data-title="Triple Toss Trail" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 65</span><span class="fc-title">Triple Toss Trail</span></div>
<div class="fc-question" markdown="1">

A fair coin is tossed 5 times. What is the probability of getting exactly 3 heads in a row at some point during the 5 tosses?

Assume the tosses are independent. “Exactly 3 heads in a row” means a run of exactly 3 heads, bounded by tails or by the start or end of the sequence. A run of 4 or 5 heads does not count. The answer for “at least 3 heads in a row” is also given.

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

</div>
</div>


<div class="fc-card" id="weighted-die-strategy" data-title="Weighted Die Strategy" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 66</span><span class="fc-title">Weighted Die Strategy</span></div>
<div class="fc-question" markdown="1">

Two players, A and B, play a game with a 12-sided die numbered 1 through 12. The probability of rolling 12 is 40%, while the remaining 11 numbers share the remaining 60% equally. Before the die is rolled, A chooses a number and then B chooses a different number. The player whose number is closer to the roll wins. If the roll is equidistant from the two choices, the die is rolled again. What numbers should A and B choose to maximize their probability of winning?

Assume choices are integers from 1 through 12, both players play optimally, and rerolls are independent with the same probabilities and unchanged player choices.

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


<div class="fc-card" id="windy-pedal-puzzle" data-title="Windy Pedal Puzzle" data-deck="jane-street" data-deck-label="Jane Street">
<div class="fc-head"><span class="fc-badge">Jane Street 67</span><span class="fc-title">Windy Pedal Puzzle</span></div>
<div class="fc-question" markdown="1">

A cyclist rides 1 mile in 3 minutes with the wind behind him, and in 4 minutes against the wind. How long does he take to ride 1 mile with no wind, and at what speed?

Assume the wind adds a fixed amount to his speed when it helps and subtracts the same amount when it opposes him, and his own effort is the same in all cases.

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

</div>
</div>


<div class="fc-card" id="citadel-absolute-expectation-twist" data-title="Absolute Expectation Twist" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 1</span><span class="fc-title">Absolute Expectation Twist</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. $$X\sim N(0,1)$$ and $$Y\sim N(0,4)$$ are independent. Determine $$\mathbb E\vert Y-X\vert $$.
2. $$X$$ and $$Y$$ are independent and uniform on $$(3,4)$$. Determine $$\mathbb E\vert X-Y\vert $$.

Assume $$N(\mu,\sigma^2)$$ denotes a normal distribution with mean $$\mu$$ and variance $$\sigma^2$$.

A related Jane Street note, Dice Delta Dance, computes $$\mathbb E\vert X-Y\vert $$ for two dice.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Normal case:** What is the distribution of $$Y-X$$ when $$X$$ and $$Y$$ are independent normals? Remember that variances add.
2. **Normal case:** For $$Z\sim N(0,\sigma^2)$$, compute $$\mathbb E\vert Z\vert $$ by integrating over the positive half and doubling.
3. **Uniform case:** Shifting both variables by 3 does not change $$\vert X-Y\vert $$. Find the density of $$D=\vert X-Y\vert $$ for two uniforms on $$(0,1)$$, using the unit square.
4. **Uniform case:** Integrate $$d$$ against that density.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Normals with variances 1 and 4 | $$\sqrt{\frac{10}{\pi}}\approx1.784$$ |
| 2. Uniforms on $$(3,4)$$ | $$\frac13$$ |

#### 1. Find the distribution of Y − X {#fc-citadel-absolute-expectation-twist-s1}

A difference of independent normals is normal. Its mean is $$0-0=0$$ and its variance is the **sum** of the variances, $$4+1=5$$:

$$
Y-X\sim N(0,5).
$$

#### 2. Compute E|Z| for a centered normal {#fc-citadel-absolute-expectation-twist-s2}

For $$Z\sim N(0,\sigma^2)$$, the density is symmetric, so

$$
\mathbb E|Z|=2\int_0^\infty z\,\frac1{\sigma\sqrt{2\pi}}e^{-z^2/(2\sigma^2)}\,dz=\frac{2}{\sigma\sqrt{2\pi}}\cdot\sigma^2=\boxed{\sigma\sqrt{\frac2\pi}}.
$$

#### 3. Answer part 1 {#fc-citadel-absolute-expectation-twist-s3}

With $$\sigma=\sqrt5$$,

$$
\mathbb E|Y-X|=\sqrt5\cdot\sqrt{\frac2\pi}=\boxed{\sqrt{\frac{10}\pi}\approx1.784}.
$$

A simulation with 400,000 samples gives about 1.782, consistent with this value.

#### 4. Reduce part 2 to the unit interval {#fc-citadel-absolute-expectation-twist-s4}

Subtracting 3 from both variables leaves $$\vert X-Y\vert $$ unchanged, so we may take $$X$$ and $$Y$$ uniform on $$(0,1)$$. In the unit square, the event $$\vert X-Y\vert >d$$ is two corner triangles with legs $$1-d$$, so

$$
P(|X-Y|>d)=(1-d)^2,\qquad 0\le d\le1.
$$

#### 5. Answer part 2 {#fc-citadel-absolute-expectation-twist-s5}

Using the tail formula for a non-negative variable,

$$
\mathbb E|X-Y|=\int_0^1P(|X-Y|>d)\,dd=\int_0^1(1-d)^2\,dd=\boxed{\frac13}.
$$

#### 6. Interpret the result {#fc-citadel-absolute-expectation-twist-s6}

In both parts the answer measures typical spread. For the normals, $$\sqrt{2/\pi}\approx0.80$$ of the standard deviation $$\sqrt5$$. For the uniforms, a third of the interval length, which matches the large-die limit $$\frac n3$$ in Dice Delta Dance.

</div>
</div>


<div class="fc-card" id="citadel-basketball-decider" data-title="Basketball Decider" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 2</span><span class="fc-title">Basketball Decider</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. Alice and Bob both start with 0 points. In each game, Alice wins with probability 30%, independently of other games. The winner of a game gains 1 point and the loser loses 1 point. The first player to reach 2 points wins the match. What is the probability that Alice wins the match?
2. Player 1 starts with 1 unit and Player 2 with 2 units. A coin lands heads with probability $$\frac23$$ on each flip. On heads, Player 2 gives 1 unit to Player 1; on tails, Player 1 gives 1 unit to Player 2. What is the probability that Player 2 runs out first, so that Player 1 wins?

Assume all games and flips are independent, and play continues until someone wins.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Basketball:** Alice’s score is always the negative of Bob’s. Restate the match as a walk that starts at 0 and stops at $$+2$$ or $$-2$$.
2. **Basketball:** Look at games in pairs. After two games from a tied score, what can happen, and when does the situation repeat?
3. **Coin game:** Let $$a_i$$ be Player 1’s winning probability when Player 1 holds $$i$$ units. Condition on the next flip to write equations for $$a_1$$ and $$a_2$$.
4. **Coin game:** Use the boundary values $$a_0=0$$ and $$a_3=1$$, then solve.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Alice wins the match | $$\frac9{58}\approx15.52\%$$ |
| 2. Player 1 wins | $$\frac47\approx57.14\%$$ |

#### 1. Restate the basketball match as a walk {#fc-citadel-basketball-decider-s1}

Each game moves Alice’s score up or down by 1, and Bob’s score is always its negative, since every game adds 1 to one score and subtracts 1 from the other. So the match is a walk starting at 0 that ends when Alice’s score reaches $$+2$$ (Alice wins) or $$-2$$ (Bob wins).

#### 2. Look at pairs of games {#fc-citadel-basketball-decider-s2}

From a score of 0, the next two games give:

- **Alice wins both** (probability $$p^2=0.09$$): Alice reaches 2 and wins.
- **Bob wins both** (probability $$q^2=0.49$$): Bob wins.
- **One each** (probability $$2pq=0.42$$): the score returns to 0, and the match effectively restarts.

#### 3. Calculate the basketball answer {#fc-citadel-basketball-decider-s3}

Restarts do not change the odds, so only the deciding pairs matter:

$$
P(\text{Alice wins})=\frac{p^2}{p^2+q^2}=\frac{0.09}{0.09+0.49}=\boxed{\frac9{58}\approx15.52\%}.
$$

Alice wins 30% of single games but only about 16% of matches, because needing two net wins amplifies Bob’s advantage.

#### 4. Set up the coin game equations {#fc-citadel-basketball-decider-s4}

The two players hold 3 units in total. Let $$a_i$$ be Player 1’s winning probability when Player 1 holds $$i$$ units, so $$a_0=0$$ and $$a_3=1$$. Conditioning on the next flip,

$$
a_1=\frac23a_2+\frac13a_0=\frac23a_2,\qquad a_2=\frac23a_3+\frac13a_1=\frac23+\frac13a_1.
$$

#### 5. Solve the coin game {#fc-citadel-basketball-decider-s5}

Substituting the second equation into the first,

$$
a_1=\frac23\left(\frac23+\frac13a_1\right)=\frac49+\frac29a_1\quad\Longrightarrow\quad\frac79a_1=\frac49\quad\Longrightarrow\quad a_1=\boxed{\frac47\approx57.14\%}.
$$

#### 6. Check with the gambler’s ruin formula {#fc-citadel-basketball-decider-s6}

For a walk that gains 1 with probability $$p$$ and loses 1 with probability $$q=1-p$$, starting at $$i$$ and stopping at 0 or $$N$$, the probability of reaching $$N$$ is

$$
\boxed{\frac{1-(q/p)^i}{1-(q/p)^N}}\qquad(p\ne q).
$$

With $$q/p=\frac12$$, $$i=1$$, $$N=3$$, this gives $$\frac{1-\frac12}{1-\frac18}=\frac47$$, matching Step 5. Part 1 is the same formula with $$i=2$$, $$N=4$$ and $$q/p=\frac73$$.

</div>
</div>


<div class="fc-card" id="citadel-bean-weight-quest" data-title="Bean Weight Quest" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 3</span><span class="fc-title">Bean Weight Quest</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. There are 8 beans, one slightly heavier than the others. What is the least number of weighings on a balance scale needed to identify the heavier bean?
2. There are 14 identical-looking spheres, one strictly heavier than the others. Using a balance scale that shows whether the left side is heavier, the right side is heavier, or the sides balance, what is the least number of weighings needed to be certain of finding the heavier sphere? Give a general formula for $$n$$ spheres.

Assume all the light items weigh the same, the scale has no weights of its own, and the number of weighings must suffice in the worst case.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Items | Weighings |
|---|---:|---:|
| 1 | 8 | 2 |
| 2 | 14 | 3 |
| General | $$n$$ | $$\lceil\log_3n\rceil$$ |

#### 1. Count what one weighing can tell you {#fc-citadel-bean-weight-quest-s1}

A weighing has 3 possible results: left heavier, right heavier, or balance. So $$k$$ weighings have at most $$3^k$$ result patterns, and each pattern can point to at most one candidate. To identify the heavy item among $$n$$ candidates we need

$$
3^k\ge n.
$$

#### 2. Use three groups, not two {#fc-citadel-bean-weight-quest-s2}

Split the candidates into three groups and put two equal-sized groups on the scale. If one side is heavier, the heavy item is there. If they balance, it is in the group left off. Either way, about a third of the candidates remain.

#### 3. Solve for 8 beans {#fc-citadel-bean-weight-quest-s3}

Weigh 3 beans against 3 beans:

- **One side heavier:** the heavy bean is among those 3. Weigh 1 against 1. The heavier side is the answer, and a balance means it is the third bean.
- **Balance:** the heavy bean is among the 2 left off. Weigh them against each other.

This always works in 2 weighings. One weighing is not enough, because $$3^1=3<8$$. Therefore,

$$
\boxed{2\text{ weighings}}.
$$

#### 4. Solve for 14 spheres {#fc-citadel-bean-weight-quest-s4}

Two weighings distinguish at most $$3^2=9<14$$ candidates, so at least 3 are needed. Three suffice: weigh 5 against 5, leaving 4 aside. The heavy sphere is then among at most 5 candidates. Weigh 2 against 2 to leave at most 2, and a final weighing settles it. Therefore,

$$
\boxed{3\text{ weighings}}.
$$

#### 5. State the general formula {#fc-citadel-bean-weight-quest-s5}

The counting bound needs $$3^k\ge n$$, and the three-group strategy achieves it by keeping at most $$\lceil n/3\rceil$$ candidates each time. So the minimum is

$$
\boxed{\lceil\log_3n\rceil}.
$$

#### 6. Why halving is not optimal {#fc-citadel-bean-weight-quest-s6}

Splitting into two halves uses only two of the scale’s three outcomes, since a balance can never happen. That wastes information: 8 beans would need 3 weighings by halving, against 2 with three groups.

</div>
</div>


<div class="fc-card" id="citadel-blue-overload-quest" data-title="Blue Overload Quest" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 4</span><span class="fc-title">Blue Overload Quest</span></div>
<div class="fc-question" markdown="1">

A basket holds 2 red orbs and 1 blue orb. On each turn, one orb is drawn at random and replaced by a blue orb, whatever its color. What is the expected number of draws until all the orbs are blue?

Assume each orb in the basket is equally likely to be drawn on every turn, independently of the past.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Track the number of red orbs {#fc-citadel-blue-overload-quest-s1}

The basket always holds 3 orbs. Drawing a red orb replaces it with a blue one, so the red count drops by 1. Drawing a blue orb replaces it with another blue one, so nothing changes. The red count goes $$2\to1\to0$$.

#### 2. Find the waiting time at each stage {#fc-citadel-blue-overload-quest-s2}

With $$r$$ red orbs, a draw is red with probability $$\frac r3$$. The number of draws until the next red one is geometric with mean $$\frac3r$$:

| Red orbs | Probability a draw is red | Expected draws in this stage |
|---:|---:|---:|
| 2 | $$\frac23$$ | $$\frac32$$ |
| 1 | $$\frac13$$ | $$3$$ |

#### 3. Add the stages {#fc-citadel-blue-overload-quest-s3}

By linearity of expectation,

$$
\mathbb E[\text{draws}]=\frac32+3=\boxed{\frac92=4.5}.
$$

#### 4. Interpret the result {#fc-citadel-blue-overload-quest-s4}

The last red orb is the slowest to find, since it is drawn only one time in three. This is the same structure as the coupon collector problem: the final stages dominate the total waiting time. With $$n$$ orbs of which $$r$$ start red, the same argument gives $$n\left(\frac1r+\frac1{r-1}+\cdots+1\right)$$.

</div>
</div>


<div class="fc-card" id="citadel-bread-slice-triangles" data-title="Bread Slice Triangles" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 5</span><span class="fc-title">Bread Slice Triangles</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. Gabe has two loaves of bread, of lengths 5 and 8. He cuts the loaf of length 8 at a uniformly random point. What is the probability that the loaf of length 5 and the two pieces of the cut loaf can form a triangle?
2. A rod of length 1 meter is cut at two points chosen independently and uniformly along it. What is the probability that the three pieces can form a triangle?

Assume a triangle needs strictly positive area, so each side must be shorter than the sum of the other two.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Loaves of 5 and 8 | $$\frac58$$ |
| 2. Rod cut at two points | $$\frac14$$ |

#### 1. Apply the triangle inequality to the bread {#fc-citadel-bread-slice-triangles-s1}

Let the cut be at $$x$$, uniform on $$(0,8)$$, giving pieces $$x$$ and $$8-x$$. The three conditions are

$$
\begin{aligned}
x+(8-x)>5&\quad\text{always true},\\
x+5>8-x&\quad\Longleftrightarrow\quad x>1.5,\\
(8-x)+5>x&\quad\Longleftrightarrow\quad x<6.5.
\end{aligned}
$$

#### 2. Calculate part 1 {#fc-citadel-bread-slice-triangles-s2}

The cut works for $$x\in(1.5,6.5)$$, an interval of length 5 out of 8:

$$
P(\text{triangle})=\boxed{\frac58}.
$$

#### 3. Restate the rod condition {#fc-citadel-bread-slice-triangles-s3}

For pieces summing to 1, a piece $$a$$ satisfies $$a<(1-a)$$ exactly when $$a<\frac12$$. So the pieces form a triangle exactly when **every** piece is shorter than $$\frac12$$.

#### 4. Compute the complement for the rod {#fc-citadel-bread-slice-triangles-s4}

Two pieces cannot both be at least $$\frac12$$ unless they are exactly $$\frac12$$ each, which has probability 0. So the events “piece $$i$$ is at least $$\frac12$$” are effectively disjoint.

- **Left piece:** at least $$\frac12$$ when both cut points are above $$\frac12$$, probability $$\frac14$$.
- **Right piece:** at least $$\frac12$$ when both cut points are below $$\frac12$$, probability $$\frac14$$.
- **Middle piece:** by symmetry of the three pieces, also $$\frac14$$.

The middle case can be checked directly: with cuts $$U$$ and $$V$$, the event $$\vert U-V\vert \ge\frac12$$ is two corner triangles of the unit square with total area $$\frac14$$.

#### 5. Calculate part 2 {#fc-citadel-bread-slice-triangles-s5}

$$
P(\text{triangle})=1-3\times\frac14=\boxed{\frac14}.
$$

A simulation with 400,000 rods gives about 0.250.

#### 6. Interpret the result {#fc-citadel-bread-slice-triangles-s6}

The bread version is much more favorable, $$\frac58$$ against $$\frac14$$, because one side is fixed at a middling length of 5 and only one random cut can go wrong. With two random cuts, it is common for one piece to be too long.

</div>
</div>


<div class="fc-card" id="citadel-bullseye-odds" data-title="Bullseye Odds" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 6</span><span class="fc-title">Bullseye Odds</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. An archer hits the target on any single shot with probability $$\frac34$$. What is the probability that she hits it at least once in her next three shots?
2. Three darts land at random on a circular dartboard made of concentric circles with radii 1 ft, 2 ft and 3 ft. Given that every dart lands on the board, what is the probability that at least one lands inside the inner circle of radius 1 ft?
3. Alex rolls a pair of dice $$n$$ times. Let $$p$$ be the probability that the total is 4 or less on at least one roll. What is the largest $$n$$ for which $$p<0.5$$?

Assume all shots, darts and rolls are independent. In part 2, each dart is uniformly distributed over the area of the board.

A related Jane Street note, Dice Duel Dilemma, uses the same complement idea.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **At least once:** Use the complement. What is the probability of failing on every attempt?
2. **Archer:** Find the probability of missing all three shots.
3. **Darts:** For a uniform point on the board, the probability of landing in a region is its share of the area. What fraction of the board is the inner circle?
4. **Dice:** How many of the 36 outcomes have total 4 or less? Write $$p$$ as a function of $$n$$ and test small values.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Archer hits at least once in 3 | $$\frac{63}{64}\approx98.44\%$$ |
| 2. At least one dart in the inner circle | $$\frac{217}{729}\approx29.77\%$$ |
| 3. Largest $$n$$ with $$p<0.5$$ | $$3$$ |

#### 1. Reminder: the complement rule for “at least one” {#fc-citadel-bullseye-odds-s1}

If each of $$n$$ independent attempts succeeds with probability $$s$$, then all fail with probability $$(1-s)^n$$, so

$$
\boxed{P(\text{at least one success})=1-(1-s)^n}.
$$

#### 2. Calculate part 1 {#fc-citadel-bullseye-odds-s2}

The archer misses a shot with probability $$\frac14$$:

$$
P(\text{at least one hit})=1-\left(\frac14\right)^3=\boxed{\frac{63}{64}\approx98.44\%}.
$$

#### 3. Find the dart’s success probability {#fc-citadel-bullseye-odds-s3}

A dart is uniform over the board of radius 3, so landing in the inner circle has probability equal to the area ratio:

$$
s=\frac{\pi\cdot1^2}{\pi\cdot3^2}=\frac19.
$$

The middle ring does not matter.

#### 4. Calculate part 2 {#fc-citadel-bullseye-odds-s4}

$$
P(\text{at least one in the inner circle})=1-\left(\frac89\right)^3=1-\frac{512}{729}=\boxed{\frac{217}{729}\approx29.77\%}.
$$

#### 5. Find the dice success probability {#fc-citadel-bullseye-odds-s5}

A total of 4 or less comes from $$(1,1)$$, $$(1,2)$$, $$(2,1)$$, $$(1,3)$$, $$(2,2)$$, $$(3,1)$$: 6 of 36 outcomes, so $$s=\frac16$$ and

$$
p_n=1-\left(\frac56\right)^n.
$$

#### 6. Calculate part 3 {#fc-citadel-bullseye-odds-s6}

$$p_n$$ increases with $$n$$, so we need the last $$n$$ below 0.5:

| $$n$$ | $$p_n$$ |
|---:|---:|
| 3 | $$1-\frac{125}{216}=\frac{91}{216}\approx0.421$$ |
| 4 | $$1-\frac{625}{1296}=\frac{671}{1296}\approx0.518$$ |

Therefore, the largest $$n$$ is

$$
\boxed{3}.
$$

#### 7. Interpret the result {#fc-citadel-bullseye-odds-s7}

All three parts reduce to one move: compute the chance that **nothing** happens, which multiplies across independent attempts. Adding the single-attempt probabilities instead overcounts, as Dice Duel Dilemma explains.

</div>
</div>


<div class="fc-card" id="citadel-chance-meeting" data-title="Chance Meeting" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 7</span><span class="fc-title">Chance Meeting</span></div>
<div class="fc-question" markdown="1">

Two quants plan to meet for dinner. Each arrives at a uniformly random time between 8:00 pm and 9:00 pm, independently of the other, waits exactly 10 minutes, and then leaves if the other has not arrived. What is the probability that they meet?

Assume arrival times are independent and uniform on the hour, and they meet exactly when their arrival times differ by at most 10 minutes. Someone arriving after 8:50 pm still waits the full 10 minutes, even past 9:00 pm.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

Let $$X$$ and $$Y$$ be the arrival times in hours after 8:00 pm, independent and uniform on $$[0,1]$$.

#### 1. Write the meeting condition {#fc-citadel-chance-meeting-s1}

Each person waits 10 minutes, which is $$\frac16$$ of an hour. They meet exactly when the later arrival comes within $$\frac16$$ hour of the earlier one:

$$
|X-Y|\le\frac16.
$$

#### 2. Represent the problem geometrically {#fc-citadel-chance-meeting-s2}

The point $$(X,Y)$$ is uniform on the unit square, so probabilities are areas. The meeting region is the band around the diagonal $$Y=X$$ between the lines $$Y=X-\frac16$$ and $$Y=X+\frac16$$.

#### 3. Compute the complement {#fc-citadel-chance-meeting-s3}

They fail to meet when $$Y>X+\frac16$$ or $$Y<X-\frac16$$. Each of these regions is a right triangle with legs $$1-\frac16=\frac56$$, so each has area $$\frac12\left(\frac56\right)^2$$. Together,

$$
P(\text{no meeting})=2\times\frac12\left(\frac56\right)^2=\frac{25}{36}.
$$

#### 4. Calculate the probability {#fc-citadel-chance-meeting-s4}

$$
P(\text{meet})=1-\frac{25}{36}=\boxed{\frac{11}{36}\approx30.56\%}.
$$

#### 5. Interpret the result {#fc-citadel-chance-meeting-s5}

Each person is present for only $$\frac16$$ of the hour, yet the chance of meeting is almost twice that. Either person can be the one who waits, which doubles the window: the band has width $$\frac16$$ on each side of the diagonal. In general, with waiting time $$w$$ as a fraction of the window, the answer is $$1-(1-w)^2$$.

</div>
</div>


<div class="fc-card" id="citadel-cheesecake-geometry" data-title="Cheesecake Geometry" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 8</span><span class="fc-title">Cheesecake Geometry</span></div>
<div class="fc-question" markdown="1">

How can a round cheesecake be cut with exactly three straight cuts to produce eight identical pieces?

Assume the cheesecake is a solid cylinder of uniform height, each cut is a single flat plane, and the pieces are not moved between cuts. “Identical” means congruent: the same shape and size.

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

#### 1. Why vertical cuts alone fail {#fc-citadel-cheesecake-geometry-s1}

Seen from above, three vertical cuts are three straight lines across a disc. Three lines can make at most 7 regions, and those regions are not all the same shape. Three lines through the center make only 6 equal wedges. So eight identical pieces need a different idea.

#### 2. Make four equal wedges {#fc-citadel-cheesecake-geometry-s2}

Cut vertically through the center, then cut vertically through the center again at a right angle to the first cut. This gives 4 identical quarter-wedges, each a quarter of the cylinder.

#### 3. Use the third dimension {#fc-citadel-cheesecake-geometry-s3}

Make the third cut **horizontal**, parallel to the base and exactly halfway up the cake. It passes through all four wedges at once and splits each into a top half and a bottom half of the same shape.

#### 4. State the answer {#fc-citadel-cheesecake-geometry-s4}

$$
\boxed{\text{two perpendicular vertical cuts through the center, then one horizontal cut halfway up}}
$$

This gives 8 congruent pieces, each a quarter-wedge of half the height.

#### 5. Interpret the result {#fc-citadel-cheesecake-geometry-s5}

The trick is to stop thinking of the cake as a flat disc. A horizontal plane meets every existing piece, so a single cut can double the number of pieces, which no vertical cut can do here.

</div>
</div>


<div class="fc-card" id="citadel-cinema-seat-shuffle" data-title="Cinema Seat Shuffle" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 9</span><span class="fc-title">Cinema Seat Shuffle</span></div>
<div class="fc-question" markdown="1">

You take 10 students, 5 boys and 5 girls, to the cinema, where they sit in one row of 10 seats. No two children of the same gender may sit next to each other. In how many different ways can the students be seated?

Assume the students are distinct people, and seatings differ if any student is in a different seat.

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

#### 1. Find the gender patterns {#fc-citadel-cinema-seat-shuffle-s1}

Adjacent seats must alternate genders, so the row is either

$$
BGBGBGBGBG\quad\text{or}\quad GBGBGBGBGB.
$$

Both use exactly 5 boys and 5 girls, so both are valid. There are **2** patterns.

#### 2. Place the boys and girls {#fc-citadel-cinema-seat-shuffle-s2}

For a fixed pattern, the 5 boys fill the 5 boys’ seats in $$5!$$ ways and the 5 girls fill the girls’ seats in $$5!$$ ways. These choices are independent, so they multiply.

#### 3. Count the seatings {#fc-citadel-cinema-seat-shuffle-s3}

$$
2\times5!\times5!=2\times120\times120=\boxed{28800}.
$$

#### 4. Interpret the result {#fc-citadel-cinema-seat-shuffle-s4}

Out of $$10!=3628800$$ unrestricted seatings, only $$\frac{28800}{3628800}=\frac1{126}$$ alternate. With unequal numbers, for example 6 boys and 4 girls, alternation would be impossible: equal numbers allow either gender to start, which is where the factor 2 comes from.

</div>
</div>


<div class="fc-card" id="citadel-circle-eviction-enigma" data-title="Circle Eviction Enigma" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 10</span><span class="fc-title">Circle Eviction Enigma</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. The numbers $$1,2,\ldots,2000$$ are placed clockwise around a circle. Starting at 1, remove it, keep 2, remove 3, keep 4, and so on, alternating until you complete a full cycle. Then start a new cycle by removing the first remaining number, keeping the second, and so on. Repeat until every number has been removed. Which number is removed last?
2. The integers 1 through 1000 are arranged in a circle in increasing order. Starting at 1, eliminate 1, skip the next number, eliminate the next, and keep alternating around the circle, continuing the pattern without restarting at each lap, until one number remains. Which number is it?

Assume “cycle” in part 1 means one pass through the numbers remaining at the start of that pass.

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

#### 1. Track the survivors when each cycle restarts {#fc-citadel-circle-eviction-enigma-s1}

Each cycle removes the 1st, 3rd, 5th, … remaining numbers and keeps the 2nd, 4th, 6th, …

- After cycle 1, the survivors are the multiples of 2.
- In cycle 2, the list is $$2,4,6,\ldots$$, and keeping every second one leaves the multiples of 4.

Because every cycle restarts by removing the first number, the same thing happens each time: after $$j$$ cycles, the survivors are exactly the multiples of $$2^j$$ that are at most 2000.

#### 2. Find the last number removed in part 1 {#fc-citadel-circle-eviction-enigma-s2}

The number removed last is the one that survives the most cycles, which is the number divisible by the highest power of 2. The largest power of 2 not exceeding 2000 is $$2^{10}=1024$$, and it is the only multiple of 1024 up to 2000. Therefore,

$$
\boxed{1024}.
$$

In general, the last number removed is the largest power of 2 not exceeding $$n$$.

#### 3. Solve continuous alternation for a power of 2 {#fc-citadel-circle-eviction-enigma-s3}

Now the pattern carries over from one lap to the next. Suppose the circle has $$2^m$$ numbers. One full lap eliminates every second number and keeps the rest, and since the count is even, the next action is again an elimination at the start of the circle. So the situation repeats with $$2^{m-1}$$ numbers, still starting at the first. Repeating down to 1 number, the survivor is the **last** number in the original order.

#### 4. Reduce part 2 to a power of 2 {#fc-citadel-circle-eviction-enigma-s4}

Write $$1000=512+488$$. Make the first 488 eliminations: these remove $$1,3,5,\ldots,975$$ and skip $$2,4,\ldots,976$$. Now $$512=2^9$$ numbers remain, and the next action eliminates 977. By Step 3, the survivor is the last number in the circle counted from 977, which is the number just before 977:

$$
\boxed{976}.
$$

In general, for $$n=2^m+L$$ with $$0\le L<2^m$$, the survivor is $$2L$$, or $$n$$ when $$L=0$$. This is the Josephus problem with the first person eliminated.

#### 5. Why the two parts differ {#fc-citadel-circle-eviction-enigma-s5}

The rules look alike, but restarting each cycle changes which numbers are removed whenever a cycle ends on an odd count. In part 1 the removed set depends only on divisibility by powers of 2; in part 2 the starting point drifts around the circle. Applying the continuous rule to 2000 numbers would give 1952, not 1024.

</div>
</div>


<div class="fc-card" id="citadel-circle-trio-gamble" data-title="Circle Trio Gamble" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 11</span><span class="fc-title">Circle Trio Gamble</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. Three points are chosen at random on the circumference of a circle. What is the probability that all three lie on some semicircle?
2. A table is made from a circular disc with three legs attached at random points on its edge. What is the probability that the table stands stably?
3. Four points are chosen at random on the surface of a unit sphere. What is the probability that the tetrahedron they form contains the center of the sphere?

Assume points are chosen independently and uniformly. In part 2, the table is stable exactly when the center of the disc lies strictly inside the triangle formed by the three legs.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Three points on a semicircle | $$\frac34$$ |
| 2. Tripod table is stable | $$\frac14$$ |
| 3. Tetrahedron contains the center | $$\frac18$$ |

#### 1. Split by the leading point {#fc-citadel-circle-trio-gamble-s1}

Call point $$i$$ **leading** if the other two points lie within the half-circle that starts at point $$i$$ and runs clockwise. All three points lie on some semicircle exactly when one of them is leading, and with probability 1 at most one point can be leading.

#### 2. Calculate part 1 {#fc-citadel-circle-trio-gamble-s2}

For a given point, each other point lands in its clockwise half-circle with probability $$\frac12$$, independently:

$$
P(\text{point }i\text{ leads})=\left(\frac12\right)^2=\frac14.
$$

The three events are disjoint, so

$$
P(\text{same semicircle})=3\times\frac14=\boxed{\frac34}.
$$

A simulation with 200,000 trials gives about 0.749.

#### 3. Calculate part 2 {#fc-citadel-circle-trio-gamble-s3}

A triangle inscribed in a circle contains the center exactly when its vertices do **not** all lie on one semicircle. Therefore,

$$
P(\text{stable})=1-\frac34=\boxed{\frac14}.
$$

#### 4. Set up the sphere with random lines {#fc-citadel-circle-trio-gamble-s4}

Choosing a uniform point on the sphere is the same as choosing a uniform random line through the center and then one of its two endpoints with probability $$\frac12$$ each. Choose the first three points this way and the fourth point directly.

#### 5. Count the good endpoint choices {#fc-citadel-circle-trio-gamble-s5}

Fix the three lines and the fourth point. There are $$2^3=8$$ equally likely ways to pick the endpoints. With probability 1, exactly one of these 8 choices gives a tetrahedron containing the center. The reason is that the center lies inside exactly when it can be written as a positive combination of the four points, and flipping endpoints flips the signs of the coefficients, so exactly one sign pattern makes them all positive. Therefore,

$$
P(\text{contains the center})=\boxed{\frac18}.
$$

#### 6. Check the method in two dimensions {#fc-citadel-circle-trio-gamble-s6}

On a circle, fix 2 random lines and a third point. Of the $$2^2=4$$ endpoint choices, exactly one gives a triangle containing the center, so the probability is $$\frac14$$, matching part 2. In general, $$n+1$$ random points on the sphere in $$\mathbb R^n$$ surround the center with probability $$\frac1{2^n}$$.

</div>
</div>


<div class="fc-card" id="citadel-coin-toss-parity" data-title="Coin Toss Parity" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 12</span><span class="fc-title">Coin Toss Parity</span></div>
<div class="fc-question" markdown="1">

A fair coin is tossed 5 times. What is the probability that the number of tails in the first 3 tosses equals the number of tails in the last 2 tosses?

Assume the tosses are independent.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. The common number of tails $$k$$ can be at most 2. List the possible values.
2. For each $$k$$, count the ways to get $$k$$ tails in the first 3 tosses and $$k$$ tails in the last 2.
3. Add up and divide by $$2^5$$. Can you see the sum as a single binomial coefficient?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. List the cases {#fc-citadel-coin-toss-parity-s1}

The last 2 tosses contain 0, 1 or 2 tails, so the common count $$k$$ is 0, 1 or 2.

#### 2. Count each case {#fc-citadel-coin-toss-parity-s2}

The first 3 tosses have $$k$$ tails in $$\binom3k$$ ways, and the last 2 in $$\binom2k$$ ways:

| $$k$$ | $$\binom3k$$ | $$\binom2k$$ | Sequences |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 |
| 1 | 3 | 2 | 6 |
| 2 | 3 | 1 | 3 |
| Total | | | 10 |

#### 3. Calculate the probability {#fc-citadel-coin-toss-parity-s3}

All $$2^5=32$$ sequences are equally likely, so

$$
P=\frac{10}{32}=\boxed{\frac5{16}=31.25\%}.
$$

#### 4. Check with Vandermonde’s identity {#fc-citadel-coin-toss-parity-s4}

Since $$\binom2k=\binom2{2-k}$$, the count is

$$
\sum_k\binom3k\binom2{2-k}=\binom52=10.
$$

This has a direct meaning: choosing $$k$$ tails among the first 3 and $$2-k$$ **heads** among the last 2 is the same as choosing 2 marked positions out of 5. Flipping the last two tosses turns “equal tails” into “exactly 2 marks in total”.

</div>
</div>


<div class="fc-card" id="citadel-colorful-coincidence" data-title="Colorful Coincidence" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 13</span><span class="fc-title">Colorful Coincidence</span></div>
<div class="fc-question" markdown="1">

You have three fair six-sided dice: two blue and one red. You roll all three. What is the probability that exactly one of the blue dice shows the same number as the red die?

Assume the dice are independent.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Condition on the red die {#fc-citadel-colorful-coincidence-s1}

Whatever the red die shows, each blue die matches it with probability $$\frac16$$ and misses with probability $$\frac56$$, independently of the other blue die.

#### 2. Count the arrangements {#fc-citadel-colorful-coincidence-s2}

Exactly one match happens in two disjoint ways: the first blue die matches and the second does not, or the reverse. Each has probability

$$
\frac16\times\frac56=\frac5{36}.
$$

#### 3. Calculate the probability {#fc-citadel-colorful-coincidence-s3}

$$
P(\text{exactly one match})=2\times\frac5{36}=\boxed{\frac5{18}\approx27.78\%}.
$$

#### 4. Check with the full distribution {#fc-citadel-colorful-coincidence-s4}

The number of matching blue dice is binomial with $$n=2$$ and $$p=\frac16$$:

$$
P(0)=\frac{25}{36},\qquad P(1)=\frac{10}{36},\qquad P(2)=\frac1{36},
$$

which add to 1. The case of both blue dice matching is easy to forget, and it must be excluded for “exactly one”.

</div>
</div>


<div class="fc-card" id="citadel-covariance-conundrum" data-title="Covariance Conundrum" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 14</span><span class="fc-title">Covariance Conundrum</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. Random variables $$X$$ and $$Y$$ have standard deviations $$\sigma_X=4$$, $$\sigma_Y=7$$ and $$\sigma_{X+Y}=11$$. Determine the correlation $$\rho(X,Y)$$.
2. A pizza restaurant has 25 workers who make pizzas independently. The number of pizzas each worker makes in a day has standard deviation 60. What is the standard deviation of the restaurant’s total daily output?

Assume all variances are finite. In part 2, the workers’ outputs are independent.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Correlation | $$\rho=1$$ |
| 2. Standard deviation of total output | $$300$$ |

#### 1. Reminder: the variance of a sum {#fc-citadel-covariance-conundrum-s1}

For any two random variables with finite variances,

$$
\boxed{\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)+2\rho\,\sigma_X\sigma_Y},
$$

since $$\operatorname{Cov}(X,Y)=\rho\,\sigma_X\sigma_Y$$.

#### 2. Solve for the correlation {#fc-citadel-covariance-conundrum-s2}

Substituting the values,

$$
11^2=4^2+7^2+2\rho\times4\times7\quad\Longrightarrow\quad121=65+56\rho\quad\Longrightarrow\quad\rho=\boxed{1}.
$$

#### 3. Interpret part 1 {#fc-citadel-covariance-conundrum-s3}

$$\sigma_{X+Y}=11=4+7=\sigma_X+\sigma_Y$$. Standard deviations add exactly only when the variables are perfectly positively correlated, so $$Y$$ is an increasing linear function of $$X$$ (plus a constant), namely $$Y=\frac74X+c$$.

#### 4. Solve part 2 {#fc-citadel-covariance-conundrum-s4}

The 25 outputs are independent, so their covariances are zero and the variances add:

$$
\operatorname{Var}(\text{total})=25\times60^2,\qquad \sigma_{\text{total}}=\sqrt{25}\times60=\boxed{300}.
$$

#### 5. Why standard deviations do not simply add {#fc-citadel-covariance-conundrum-s5}

Adding standard deviations, $$25\times60=1500$$, would be correct only if all workers rose and fell together, the perfectly correlated case of part 1. Independent fluctuations partly cancel, so the total spread grows like $$\sqrt n$$ rather than $$n$$.

</div>
</div>


<div class="fc-card" id="citadel-dark-deck-dilemma" data-title="Dark Deck Dilemma" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 15</span><span class="fc-title">Dark Deck Dilemma</span></div>
<div class="fc-question" markdown="1">

You may choose one of two decks. The first has 13 red and 13 black cards; the second has 26 red and 26 black cards. You draw two cards from the chosen deck without replacement, and you win if both are black. Which deck should you choose?

Assume each deck is well shuffled.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Calculate the small deck {#fc-citadel-dark-deck-dilemma-s1}

$$
P(\text{both black})=\frac{13}{26}\times\frac{12}{25}=\frac{6}{25}=24\%.
$$

#### 2. Calculate the large deck {#fc-citadel-dark-deck-dilemma-s2}

$$
P(\text{both black})=\frac{26}{52}\times\frac{25}{51}=\frac{25}{102}\approx24.51\%.
$$

#### 3. Compare {#fc-citadel-dark-deck-dilemma-s3}

$$
\frac{25}{102}>\frac6{25},
$$

so choose the **second deck**, with 52 cards:

$$
\boxed{\text{the 52-card deck, }\tfrac{25}{102}\approx24.51\%\text{ vs. }24\%}.
$$

#### 4. Interpret the result {#fc-citadel-dark-deck-dilemma-s4}

The first card is black with probability $$\frac12$$ in both decks. The difference is in the second draw: removing one black card hurts more in a small deck, $$\frac{12}{25}=0.48$$, than in a large one, $$\frac{25}{51}\approx0.49$$. As the deck grows, the probability rises toward $$\frac14$$, the value for drawing with replacement.

</div>
</div>


<div class="fc-card" id="citadel-dialing-dreams" data-title="Dialing Dreams" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 16</span><span class="fc-title">Dialing Dreams</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. A phone number has 6 digits, and each position can be any digit from 0 to 9 with no restrictions. How many different phone numbers are possible?
2. A safe has a three-digit passcode. The code is not an odd number, does not contain the digit 6, and has at least one repeated digit. How many codes satisfy these conditions?
3. How many integers from 1 to 100000 have digits that add up to 9? Examples are 81, 144 and 13212.

Assume in part 2 that codes run from 000 to 999, so a leading 0 is allowed, and “not odd” means the last digit is even.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Six-digit phone numbers | $$1000000$$ |
| 2. Safe codes | $$100$$ |
| 3. Digit sum 9, up to 100000 | $$715$$ |

#### 1. Count phone numbers {#fc-citadel-dialing-dreams-s1}

Each of the 6 positions has 10 independent choices:

$$
10^6=\boxed{1000000}.
$$

#### 2. Count safe codes without the repeat condition {#fc-citadel-dialing-dreams-s2}

Excluding 6 leaves 9 possible digits. The last digit must be even and not 6, so it is 0, 2, 4 or 8, giving 4 choices. The first two digits have 9 choices each:

$$
9\times9\times4=324.
$$

#### 3. Subtract codes with all digits different {#fc-citadel-dialing-dreams-s3}

Choose the last digit (4 ways), then the first digit from the 8 remaining allowed digits, then the middle digit from the 7 left:

$$
4\times8\times7=224.
$$

So the codes with at least one repeat number

$$
324-224=\boxed{100}.
$$

If the code could not start with 0, the same method gives 85.

#### 4. Count digit sums with stars and bars {#fc-citadel-dialing-dreams-s4}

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

#### 5. Interpret the result {#fc-citadel-dialing-dreams-s5}

All three parts are counting with the multiplication principle. The safe code shows the value of the complement: “at least one repeat” is awkward to count directly but easy as “all minus all-different”. The digit-sum count works because a fixed total turns digits into indistinguishable units shared among positions.

</div>
</div>


<div class="fc-card" id="citadel-dice-dilemma" data-title="Dice Dilemma" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 17</span><span class="fc-title">Dice Dilemma</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. You roll a fair six-sided die repeatedly until a 5 or a 6 appears, which ends the game. If the final roll is a 5, you are paid the sum of all earlier rolls, which can only be 1, 2, 3 or 4. If the final roll is a 6, you are paid nothing. What is the expected payout?
2. You roll a fair six-sided die. If it shows 3 or more, you eat that many Brussels sprouts and the game ends. Otherwise, you eat that many sprouts and roll again, until the game ends. On average, how many sprouts do you eat?

Assume all rolls are independent.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Expected payout | $$\frac52=2.5$$ |
| 2. Expected sprouts | $$\frac{21}4=5.25$$ |

#### 1. Describe the earlier rolls {#fc-citadel-dice-dilemma-s1}

Each roll is 1 to 4 with probability $$\frac23$$ and ends the game with probability $$\frac13$$. So the number $$N$$ of earlier rolls satisfies $$P(N=n)=\left(\frac23\right)^n\frac13$$, with mean

$$
\mathbb E[N]=\frac{2/3}{1/3}=2.
$$

Each earlier roll is uniform on $$\{1,2,3,4\}$$ with mean 2.5, so the earlier rolls sum to $$2\times2.5=5$$ on average.

#### 2. Use independence of the final roll {#fc-citadel-dice-dilemma-s2}

The final roll is a 5 or a 6, each with probability $$\frac12$$, independently of how many rolls came before and what they were. So

$$
\mathbb E[\text{payout}]=P(\text{final roll is }5)\times\mathbb E[\text{sum of earlier rolls}]=\frac12\times5=\boxed{\frac52}.
$$

#### 3. Check part 1 by first-step analysis {#fc-citadel-dice-dilemma-s3}

Let $$V$$ be the expected payout. On the first roll, with probability $$\frac23$$ you roll 1 to 4: that roll is paid only if the game later ends with a 5, worth $$2.5\times\frac12$$ on average, and the rest of the game is worth $$V$$ again. Otherwise the game ends with nothing from this roll:

$$
V=\frac23\left(\frac{2.5}2+V\right)\quad\Longrightarrow\quad\frac13V=\frac56\quad\Longrightarrow\quad V=\frac52.
$$

#### 4. Solve part 2 by first-step analysis {#fc-citadel-dice-dilemma-s4}

Every roll is eaten, including the one that ends the game. Let $$S$$ be the total. The first roll averages 3.5, and with probability $$\frac13$$ (a roll of 1 or 2) the game restarts:

$$
\mathbb E[S]=3.5+\frac13\mathbb E[S]\quad\Longrightarrow\quad\mathbb E[S]=\boxed{\frac{21}4=5.25}.
$$

#### 5. Check part 2 with Wald’s identity {#fc-citadel-dice-dilemma-s5}

The number of rolls $$T$$ is geometric with success probability $$\frac23$$, so $$\mathbb E[T]=\frac32$$. Wald’s identity gives $$\mathbb E[S]=\mathbb E[T]\times3.5=5.25$$. It applies here because **every** roll counts toward $$S$$. In part 1, only the earlier rolls count, and only when the game ends with a 5, so the independence argument of Step 2 is needed instead.

</div>
</div>


<div class="fc-card" id="citadel-dice-dilemma-delight" data-title="Dice Dilemma Delight" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 18</span><span class="fc-title">Dice Dilemma Delight</span></div>
<div class="fc-question" markdown="1">

You can choose between two games, each costing 4 to enter. In the first, you roll one fair six-sided die and are paid its value. In the second, you roll 100 fair six-sided dice and are paid the average of their values. Which choice is preferable?

Assume all dice are independent. Compare the games by their expected net payoff first, then by how the payoffs are spread out.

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

#### 1. Compare the expected payouts {#fc-citadel-dice-dilemma-delight-s1}

One die pays 3.5 on average. The average of 100 dice also has expectation 3.5, because averaging does not change the mean:

$$
\mathbb E[\text{single}]=\mathbb E[\text{average}]=3.5.
$$

#### 2. Subtract the entry fee {#fc-citadel-dice-dilemma-delight-s2}

Both games have the same expected net payoff:

$$
3.5-4=-0.5.
$$

A risk-neutral player is indifferent, and neither game is worth playing for profit on average.

#### 3. Compare the spreads {#fc-citadel-dice-dilemma-delight-s3}

One die has variance $$\frac{35}{12}$$, so its standard deviation is about 1.71. The average of 100 independent dice has variance $$\frac{35}{12}\div100$$, so its standard deviation is about 0.171, ten times smaller.

#### 4. Compare the chances of not losing {#fc-citadel-dice-dilemma-delight-s4}

- **One die:** you break even or profit with a 4, 5 or 6, probability $$\frac12$$, and strictly profit with a 5 or 6, probability $$\frac13$$.
- **Average of 100 dice:** the average reaches 4 with probability about 0.18%, computed exactly by convolving the 100 dice.

#### 5. State the answer {#fc-citadel-dice-dilemma-delight-s5}

$$
\boxed{\text{equal expected value }(-0.5)\text{; the single die is preferable if you want a real chance of profit}}
$$

The average of 100 dice almost guarantees a loss of about 0.5. The single die has the same expected loss but gives a one-in-three chance of a profit. A risk-averse player who must play would choose the average for its predictability.

#### 6. Interpret the result {#fc-citadel-dice-dilemma-delight-s6}

Averaging removes risk without changing the mean. When the expected value is negative, removing risk also removes almost all chance of winning. This is why a gambler facing an unfavorable game should prefer high variance.

</div>
</div>


<div class="fc-card" id="citadel-dice-gamble-quandary" data-title="Dice Gamble Quandary" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 19</span><span class="fc-title">Dice Gamble Quandary</span></div>
<div class="fc-question" markdown="1">

You roll two fair dice. If both show 6, you win 100. If exactly one shows 6, you lose $$x$$. Otherwise, you roll both dice again, and keep rolling until you get either a double 6 or exactly one 6. What is the largest $$x$$ for which the game has non-negative expected value?

Assume all rolls are independent.

A related Jane Street note, Even Odd Duel, uses the same idea of conditioning on the roll that ends the game.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Find the probabilities of a double 6, exactly one 6, and no 6 on a single roll of two dice.
2. Rolls with no 6 only delay the result. Given that a roll ends the game, what is the probability that it is a win?
3. Write the expected value in terms of $$x$$ and set it to be non-negative.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Classify a single roll {#fc-citadel-dice-gamble-quandary-s1}

Of the 36 outcomes:

| Outcome | Count | Probability |
|---|---:|---:|
| Double 6 | 1 | $$\frac1{36}$$ |
| Exactly one 6 | 10 | $$\frac{10}{36}$$ |
| No 6 | 25 | $$\frac{25}{36}$$ |

#### 2. Condition on the roll that ends the game {#fc-citadel-dice-gamble-quandary-s2}

Rolls with no 6 change nothing, and the game ends with probability 1. Given that a roll ends the game, it is a double 6 with probability

$$
\frac{1}{1+10}=\frac1{11},
$$

and exactly one 6 with probability $$\frac{10}{11}$$.

#### 3. Write the expected value {#fc-citadel-dice-gamble-quandary-s3}

$$
\mathbb E[\text{value}]=\frac1{11}\times100-\frac{10}{11}\times x.
$$

#### 4. Solve for the largest x {#fc-citadel-dice-gamble-quandary-s4}

$$
\frac{100-10x}{11}\ge0\quad\Longleftrightarrow\quad x\le\boxed{10}.
$$

#### 5. Interpret the result {#fc-citadel-dice-gamble-quandary-s5}

A single 6 is ten times as likely as a double 6, so the loss can be at most a tenth of the prize. The rerolls make the game longer but do not change the odds, because they never decide anything.

</div>
</div>


<div class="fc-card" id="citadel-dice-ladder-expectation" data-title="Dice Ladder Expectation" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 20</span><span class="fc-title">Dice Ladder Expectation</span></div>
<div class="fc-question" markdown="1">

Ab rolls a fair six-sided die and gets $$k$$. He then rolls a fair die with $$6+k$$ sides, numbered $$1,2,\ldots,6+k$$. What is the expected value of his second roll?

Assume both dice are fair.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Find the conditional expectation {#fc-citadel-dice-ladder-expectation-s1}

A fair die numbered 1 to $$m$$ has mean $$\frac{m+1}2$$. With $$m=6+k$$,

$$
\mathbb E[\text{second roll}\mid k]=\frac{7+k}2.
$$

#### 2. Reminder: the law of total expectation {#fc-citadel-dice-ladder-expectation-s2}

$$
\boxed{\mathbb E[Y]=\mathbb E\bigl[\mathbb E[Y\mid K]\bigr]}.
$$

The overall average is the average of the conditional averages.

#### 3. Calculate the answer {#fc-citadel-dice-ladder-expectation-s3}

Since the conditional expectation is linear in $$k$$ and $$\mathbb E[k]=3.5$$,

$$
\mathbb E[\text{second roll}]=\frac{7+3.5}2=\boxed{\frac{21}4=5.25}.
$$

#### 4. Interpret the result {#fc-citadel-dice-ladder-expectation-s4}

The second die has on average $$6+3.5=9.5$$ sides, and its mean is the mean of a die with that many sides, $$\frac{9.5+1}2$$. Averaging over the first roll only needs its mean here because the conditional expectation is linear in $$k$$.

</div>
</div>


<div class="fc-card" id="citadel-dice-paradox-puzzle" data-title="Dice Paradox Puzzle" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 21</span><span class="fc-title">Dice Paradox Puzzle</span></div>
<div class="fc-question" markdown="1">

A six-sided die with faces 1 through 6 is weighted so that, for each of the numbers 2, 3, 4, 5 and 6, the probability of rolling that number once equals the probability of getting that number as the sum of two rolls. Let $$p_1$$ be the probability of rolling a 1. Then $$p_1$$ is the unique positive root of an equation $$\sum_{k=1}^6c_kp_1^k=1$$ for certain real coefficients $$c_1,\ldots,c_6$$. Determine $$\sum_{k=1}^6c_k$$.

Assume the two rolls are independent, and the face probabilities $$p_1,\ldots,p_6$$ are positive and sum to 1.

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

#### 1. Write the condition as a recurrence {#fc-citadel-dice-paradox-puzzle-s1}

For $$n=2,\ldots,6$$, a sum of $$n$$ requires two faces $$i$$ and $$n-i$$, each at least 1:

$$
p_n=\sum_{i=1}^{n-1}p_ip_{n-i}.
$$

#### 2. Solve for each face in terms of p₁ {#fc-citadel-dice-paradox-puzzle-s2}

$$
\begin{aligned}
p_2&=p_1^2,\\
p_3&=2p_1p_2=2p_1^3,\\
p_4&=2p_1p_3+p_2^2=5p_1^4,\\
p_5&=2p_1p_4+2p_2p_3=14p_1^5,\\
p_6&=2p_1p_5+2p_2p_4+p_3^2=42p_1^6.
\end{aligned}
$$

#### 3. Recognize the Catalan numbers {#fc-citadel-dice-paradox-puzzle-s3}

The multipliers $$1,1,2,5,14,42$$ are the Catalan numbers $$C_0,\ldots,C_5$$. They satisfy $$C_m=\sum_{i=0}^{m-1}C_iC_{m-1-i}$$, which is exactly the recurrence of Step 1 with $$p_n=C_{n-1}p_1^n$$.

#### 4. Use the normalization {#fc-citadel-dice-paradox-puzzle-s4}

The six probabilities sum to 1:

$$
p_1+p_1^2+2p_1^3+5p_1^4+14p_1^5+42p_1^6=1.
$$

The left side increases from 0 as $$p_1$$ increases, so there is exactly one positive root. The coefficients are $$c_k=C_{k-1}$$.

#### 5. Calculate the answer {#fc-citadel-dice-paradox-puzzle-s5}

$$
\sum_{k=1}^6c_k=1+1+2+5+14+42=\boxed{65}.
$$

#### 6. Interpret the result {#fc-citadel-dice-paradox-puzzle-s6}

The condition “one roll looks like the sum of two rolls” forces the face probabilities to follow the Catalan recurrence. This is the same recurrence that counts bracketings and binary trees, which appear whenever a quantity splits into two independent parts in all possible ways.

</div>
</div>


<div class="fc-card" id="citadel-dice-range-quest" data-title="Dice Range Quest" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 22</span><span class="fc-title">Dice Range Quest</span></div>
<div class="fc-question" markdown="1">

You roll three fair six-sided dice. Answer each of the following:

1. What is the probability that the difference between the highest and lowest numbers is exactly 4?
2. What is the expected value of the smallest of the three numbers?
3. What is the probability that the largest number is exactly 4?

Assume the dice are independent.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Range exactly 4 | $$\frac29\approx22.22\%$$ |
| 2. Expected minimum | $$\frac{49}{24}\approx2.04$$ |
| 3. Maximum exactly 4 | $$\frac{37}{216}\approx17.13\%$$ |

There are $$6^3=216$$ equally likely ordered outcomes.

#### 1. Find the distribution of the maximum {#fc-citadel-dice-range-quest-s1}

All three dice are at most $$k$$ with probability $$\left(\frac k6\right)^3$$. The maximum equals $$k$$ when all are at most $$k$$ but not all at most $$k-1$$:

$$
P(\max=4)=\frac{4^3-3^3}{216}=\frac{64-27}{216}=\boxed{\frac{37}{216}\approx17.13\%}.
$$

#### 2. Find the expected minimum {#fc-citadel-dice-range-quest-s2}

The minimum is at least $$k$$ when every die shows at least $$k$$, which has probability $$\left(\frac{7-k}6\right)^3$$. By the tail-sum formula,

$$
\mathbb E[\min]=\sum_{k=1}^6\left(\frac{7-k}6\right)^3=\frac{216+125+64+27+8+1}{216}=\frac{441}{216}=\boxed{\frac{49}{24}\approx2.04}.
$$

#### 3. Count outcomes with range exactly 4 {#fc-citadel-dice-range-quest-s3}

The lowest and highest values must be $$(a,a+4)$$ with $$a=1$$ or $$a=2$$. For a fixed $$a$$, count outcomes where all dice lie in $$[a,a+4]$$ (5 values), subtract those that never show $$a$$ or never show $$a+4$$, and add back those that show neither:

$$
5^3-2\times4^3+3^3=125-128+27=24.
$$

#### 4. Calculate part 1 {#fc-citadel-dice-range-quest-s4}

Both choices of $$a$$ give 24 outcomes:

$$
P(\text{range}=4)=\frac{48}{216}=\boxed{\frac29\approx22.22\%}.
$$

#### 5. Interpret the result {#fc-citadel-dice-range-quest-s5}

All three parts use the same move: events about the maximum or minimum are easiest through “all dice at most $$k$$” or “all dice at least $$k$$”, which multiply across independent dice. The expected minimum, about 2.04, is well below the single-die mean of 3.5, as the smallest of three values should be.

</div>
</div>


<div class="fc-card" id="citadel-dice-strategy-duel" data-title="Dice Strategy Duel" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 23</span><span class="fc-title">Dice Strategy Duel</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. A fair six-sided die is rolled. You earn the face value if it is odd and double the face value if it is even. You may roll once more, in which case you must keep the second result. What are your expected earnings under the optimal strategy?
2. Two fair six-sided dice are rolled. You may keep the product of the two numbers, or pay 4 to roll both dice again and keep the new product. What are your expected winnings under the optimal strategy?

Assume rolls are independent. In part 2, only one paid reroll is allowed, and the expected winnings subtract the 4 if you reroll.

A related Jane Street note, Dicey Decisions, solves the plain one-reroll die game.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Keep or reroll:** You decide after seeing the first result. Compare it with the expected value of rerolling, after any cost.
2. **Doubled evens:** List the six possible earnings and their average.
3. **Products:** Find the average product of two dice. What is a reroll worth after paying 4?
4. **Products:** Count the products below the threshold and add up the rest.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Optimal rule | Expected value |
|---|---|---:|
| 1. Doubled evens | Keep 8 or 12 | $$7$$ |
| 2. Products, reroll costs 4 | Keep products of 9 or more | $$\frac{125}9\approx13.89$$ |

#### 1. List the earnings for part 1 {#fc-citadel-dice-strategy-duel-s1}

| Face | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Earnings | 1 | 4 | 3 | 8 | 5 | 12 |

The average is $$\frac{33}6=5.5$$, which is the value of a forced second roll.

#### 2. Calculate part 1 {#fc-citadel-dice-strategy-duel-s2}

Keep the first result only if it beats 5.5, that is, keep 8 or 12 and reroll otherwise:

$$
\mathbb E=\frac{8+12}6+\frac46\times5.5=\frac{20}6+\frac{22}6=\boxed{7}.
$$

#### 3. Value a reroll in part 2 {#fc-citadel-dice-strategy-duel-s3}

The product of two independent dice has mean $$3.5\times3.5=12.25$$. After paying 4, a reroll is worth $$12.25-4=8.25$$. Keep a product if it is more than 8.25, that is, 9 or more.

#### 4. Count the low products {#fc-citadel-dice-strategy-duel-s4}

Products of 8 or less come from 16 of the 36 outcomes, and those products add up to 73. All 36 products add up to $$21\times21=441$$, so the kept products add up to $$441-73=368$$.

#### 5. Calculate part 2 {#fc-citadel-dice-strategy-duel-s5}

$$
\mathbb E=\frac{368}{36}+\frac{16}{36}\times8.25=\frac{368+132}{36}=\boxed{\frac{125}9\approx13.89}.
$$

If unlimited paid rerolls were allowed, the best rule would keep products of 11 or more, worth $$\frac{263}{17}\approx15.47$$.

#### 6. Interpret the result {#fc-citadel-dice-strategy-duel-s6}

Both parts follow the rule from Dicey Decisions: keep what you have when it beats the expected value of continuing, after costs. Doubling the even faces makes the high results 8 and 12 much more valuable, so it is worth rerolling everything else, including a 5.

</div>
</div>


<div class="fc-card" id="citadel-divisor-hunt" data-title="Divisor Hunt" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 24</span><span class="fc-title">Divisor Hunt</span></div>
<div class="fc-question" markdown="1">

The number 20 has exactly 6 positive divisors. Using the same idea, find the number of positive divisors of 2160.

Assume divisors include 1 and the number itself.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Check the method on 20 {#fc-citadel-divisor-hunt-s1}

$$20=2^2\cdot5$$. Each divisor has the form $$2^a5^b$$ with $$a\in\{0,1,2\}$$ and $$b\in\{0,1\}$$, giving $$3\times2=6$$ divisors: 1, 2, 4, 5, 10, 20.

#### 2. Reminder: the divisor-counting formula {#fc-citadel-divisor-hunt-s2}

If $$n=p_1^{e_1}p_2^{e_2}\cdots p_r^{e_r}$$, then the number of positive divisors is

$$
\boxed{(e_1+1)(e_2+1)\cdots(e_r+1)}.
$$

Each exponent can be chosen independently from $$0$$ to $$e_i$$.

#### 3. Factor 2160 {#fc-citadel-divisor-hunt-s3}

$$
2160=216\times10=2^3\cdot3^3\cdot2\cdot5=2^4\cdot3^3\cdot5.
$$

#### 4. Count the divisors {#fc-citadel-divisor-hunt-s4}

$$
(4+1)(3+1)(1+1)=5\times4\times2=\boxed{40}.
$$

#### 5. Interpret the result {#fc-citadel-divisor-hunt-s5}

The count depends only on the exponents, not on the primes themselves. This is why highly divisible numbers, such as 2160, use many small primes with moderate exponents.

</div>
</div>


<div class="fc-card" id="citadel-double-dice-delight" data-title="Double Dice Delight" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 25</span><span class="fc-title">Double Dice Delight</span></div>
<div class="fc-question" markdown="1">

On average, how many times must a fair six-sided die be rolled to get two 6s in a row?

Assume the rolls are independent, and the count includes the roll that completes the pair.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Define states by how much progress you have: no current 6, or the last roll was a 6.
2. Let $$E_0$$ and $$E_1$$ be the expected numbers of further rolls from these states. Condition on the next roll to write two equations.
3. Notice what happens after a 6 followed by a non-6. Solve the equations for $$E_0$$.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

Let:

- $$E_0$$: expected further rolls when the last roll was not a 6 (or at the start).
- $$E_1$$: expected further rolls when the last roll was a 6.

#### 1. Write the state equations {#fc-citadel-double-dice-delight-s1}

From state 0, a roll of 6 moves to state 1, and anything else stays in state 0. From state 1, a 6 finishes, and anything else sends you back to state 0:

$$
E_0=1+\frac16E_1+\frac56E_0,\qquad E_1=1+\frac56E_0.
$$

#### 2. Solve the equations {#fc-citadel-double-dice-delight-s2}

From the first equation, $$\frac16E_0=1+\frac16E_1$$, so $$E_0=6+E_1$$. Substituting the second equation,

$$
E_0=6+1+\frac56E_0\quad\Longrightarrow\quad\frac16E_0=7\quad\Longrightarrow\quad E_0=\boxed{42}.
$$

#### 3. Check with a quick argument {#fc-citadel-double-dice-delight-s3}

A single 6 takes 6 rolls on average. Each time you have just rolled a 6, the next roll completes the pair with probability $$\frac16$$, so on average you need 6 such attempts, and each failed attempt sends you back to waiting for a 6. This gives the general formula $$6+36=42$$, and for $$k$$ sixes in a row, $$6+6^2+\cdots+6^k$$.

#### 4. Why the answer is not 36 {#fc-citadel-double-dice-delight-s4}

A double 6 has probability $$\frac1{36}$$ per pair of rolls, which suggests 36. But consecutive pairs overlap, and a failure after a 6 wastes the progress made. The waiting time for a pattern depends on how the pattern overlaps with itself, so it is longer than $$\frac1{36}$$ would suggest.

</div>
</div>


<div class="fc-card" id="citadel-duo-draw-drama" data-title="Duo Draw Drama" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 26</span><span class="fc-title">Duo Draw Drama</span></div>
<div class="fc-question" markdown="1">

Marissa has a pack of 40 cards: four cards each of the numbers 1 through 10. A matching pair (two cards with the same number) is removed from the pack. She then draws 2 more cards at random from the remaining cards. What is the probability that they also form a matching pair?

Assume the 2 cards are drawn without replacement and all pairs of remaining cards are equally likely.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Describe the remaining pack {#fc-citadel-duo-draw-drama-s1}

38 cards remain. Nine numbers still have 4 cards each, and the number of the removed pair has only 2 cards left.

#### 2. Count the matching pairs {#fc-citadel-duo-draw-drama-s2}

Each number with 4 cards gives $$\binom42=6$$ pairs, and the depleted number gives $$\binom22=1$$:

$$
9\times6+1=55.
$$

#### 3. Calculate the probability {#fc-citadel-duo-draw-drama-s3}

There are $$\binom{38}2=703$$ equally likely pairs, so

$$
P(\text{matching pair})=\frac{55}{703}\approx7.82\%.
$$

#### 4. Check by drawing one card at a time {#fc-citadel-duo-draw-drama-s4}

Draw the first card. With probability $$\frac{36}{38}$$ it is one of the 9 full numbers, leaving 3 matches among 37 cards; with probability $$\frac2{38}$$ it is the depleted number, leaving 1 match:

$$
\frac{36}{38}\times\frac3{37}+\frac2{38}\times\frac1{37}=\frac{108+2}{1406}=\frac{110}{1406}=\boxed{\frac{55}{703}}.
$$

#### 5. Interpret the result {#fc-citadel-duo-draw-drama-s5}

It is tempting to think that removing a pair makes another match less likely. In fact it is slightly **more** likely: from a full pack the probability is $$\frac3{39}\approx7.69\%$$, against $$\frac{55}{703}\approx7.82\%$$ here. Only one number loses matching cards, while the other nine numbers keep all four cards in a smaller pack.

</div>
</div>


<div class="fc-card" id="citadel-endless-square-roots" data-title="Endless Square Roots" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 27</span><span class="fc-title">Endless Square Roots</span></div>
<div class="fc-question" markdown="1">

Find the value of the infinitely nested radical

$$
\sqrt{2+\sqrt{2+\sqrt{2+\cdots}}}.
$$

Assume the expression means the limit of the sequence $$a_1=\sqrt2$$, $$a_{n+1}=\sqrt{2+a_n}$$.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Set up the self-similar equation {#fc-citadel-endless-square-roots-s1}

If the limit is $$x$$, then the part under the first square root is the same expression again, so

$$
x=\sqrt{2+x}.
$$

#### 2. Solve the equation {#fc-citadel-endless-square-roots-s2}

Squaring gives $$x^2-x-2=0$$, so $$(x-2)(x+1)=0$$. The value must be positive, so

$$
x=\boxed{2}.
$$

#### 3. Why the limit exists {#fc-citadel-endless-square-roots-s3}

The sequence starts at $$a_1=\sqrt2<2$$. If $$a_n<2$$, then $$a_{n+1}=\sqrt{2+a_n}<\sqrt4=2$$, so every term is below 2. If $$a_n<2$$, then $$a_n^2<a_n+2$$, so $$a_n<\sqrt{2+a_n}=a_{n+1}$$, and the sequence increases. An increasing sequence that is bounded above converges, so Step 1 is justified.

#### 4. Interpret the result {#fc-citadel-endless-square-roots-s4}

The equation in Step 1 is only valid once we know a limit exists; that is why Step 3 matters. A nice check: $$a_n=2\cos\frac\pi{2^{n+1}}$$, which follows from $$2+2\cos\theta=4\cos^2\frac\theta2$$, and this tends to $$2\cos0=2$$.

</div>
</div>


<div class="fc-card" id="citadel-equal-growth-riddle" data-title="Equal Growth Riddle" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 28</span><span class="fc-title">Equal Growth Riddle</span></div>
<div class="fc-question" markdown="1">

A circle’s radius grows from 0 at a steady positive rate. At what radius are the rates of change of the circle’s circumference and area equal?

Assume rates are measured with respect to time, in a fixed unit of length, and the radius grows at a constant rate $$r'>0$$.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Write the formulas {#fc-citadel-equal-growth-riddle-s1}

$$
C=2\pi r,\qquad A=\pi r^2.
$$

#### 2. Differentiate with respect to time {#fc-citadel-equal-growth-riddle-s2}

By the chain rule,

$$
\frac{dC}{dt}=2\pi r',\qquad \frac{dA}{dt}=2\pi r\,r'.
$$

#### 3. Set the rates equal {#fc-citadel-equal-growth-riddle-s3}

$$
2\pi r'=2\pi r\,r'.
$$

Since $$r'>0$$, divide by $$2\pi r'$$:

$$
r=\boxed{1}.
$$

#### 4. Interpret the result {#fc-citadel-equal-growth-riddle-s4}

The area grows at a rate equal to the circumference times $$r'$$, because a thin ring of width $$dr$$ has area about $$C\,dr$$. So the two rates differ by a factor of $$r$$, and they agree when $$r=1$$. The answer depends on the unit of length: the circumference and area have different units, so “equal rates” compares only the numbers.

</div>
</div>


<div class="fc-card" id="citadel-fair-door-hunt" data-title="Fair Door Hunt" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 29</span><span class="fc-title">Fair Door Hunt</span></div>
<div class="fc-question" markdown="1">

On a game show, a prize of 200 is behind one of 7 doors, and the other 6 doors are empty. You do not know which door hides the prize. You open doors at random, one at a time, until you find the money, and each door you open costs $$x$$. What value of $$x$$ makes the game fair?

Assume you never reopen a door, every door is equally likely to hide the prize, and you pay for every door you open, including the one with the prize.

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

#### 1. Find the distribution of the number of doors opened {#fc-citadel-fair-door-hunt-s1}

Opening doors at random without repeats is the same as choosing a random order of the 7 doors. The prize door is equally likely to be in any of the 7 positions, so

$$
P(N=k)=\frac17,\qquad k=1,\ldots,7.
$$

#### 2. Calculate the expected number of doors {#fc-citadel-fair-door-hunt-s2}

$$
\mathbb E[N]=\frac{1+2+\cdots+7}7=4.
$$

#### 3. Solve for the fair price {#fc-citadel-fair-door-hunt-s3}

The game is fair when the expected total cost equals the prize:

$$
4x=200\quad\Longrightarrow\quad x=\boxed{50}.
$$

#### 4. What if doors could be reopened {#fc-citadel-fair-door-hunt-s4}

If each pick were a fresh random door, possibly one already opened, then $$N$$ would be geometric with success probability $$\frac17$$, so $$\mathbb E[N]=7$$ and the fair price would drop to $$\frac{200}7\approx28.57$$. Remembering which doors you have opened cuts the expected cost almost in half.

</div>
</div>


<div class="fc-card" id="citadel-fives-roulette" data-title="Fives Roulette" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 30</span><span class="fc-title">Fives Roulette</span></div>
<div class="fc-question" markdown="1">

A fair six-sided die is rolled repeatedly until the first 6 appears. Answer each of the following:

1. What is the expected number of 5s rolled before stopping?
2. What is the probability that exactly four 5s are rolled before stopping?

Assume the rolls are independent.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Expected number of 5s | $$1$$ |
| 2. Exactly four 5s | $$\frac1{32}=3.125\%$$ |

#### 1. Keep only the rolls that matter {#fc-citadel-fives-roulette-s1}

Rolls of 1 to 4 neither end the game nor count as 5s, so remove them. Each remaining roll is a 5 or a 6 with equal probability:

$$
P(5\mid5\text{ or }6)=P(6\mid5\text{ or }6)=\frac12,
$$

independently from one remaining roll to the next.

#### 2. Identify the distribution {#fc-citadel-fives-roulette-s2}

The game is now a sequence of fair coin flips (5 or 6) that stops at the first 6. The number $$F$$ of 5s before the first 6 satisfies

$$
P(F=k)=\left(\frac12\right)^k\cdot\frac12=\left(\frac12\right)^{k+1},\qquad k=0,1,2,\ldots
$$

#### 3. Calculate part 1 {#fc-citadel-fives-roulette-s3}

This geometric distribution has mean

$$
\mathbb E[F]=\sum_{k\ge0}k\left(\frac12\right)^{k+1}=\boxed{1}.
$$

#### 4. Calculate part 2 {#fc-citadel-fives-roulette-s4}

$$
P(F=4)=\left(\frac12\right)^5=\boxed{\frac1{32}}.
$$

#### 5. Interpret the result {#fc-citadel-fives-roulette-s5}

The game lasts 6 rolls on average, and five sixths of those rolls are not 6s, so about 5 rolls come before the 6. Each of these is a 5 with probability $$\frac15$$, which gives an expected count of 1, matching Step 3. Throwing away irrelevant outcomes turns a six-sided problem into a coin-flip problem.

</div>
</div>


<div class="fc-card" id="citadel-handshake-hoopla" data-title="Handshake Hoopla" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 31</span><span class="fc-title">Handshake Hoopla</span></div>
<div class="fc-question" markdown="1">

Ten people sit around a circle. Every pair of different people shakes hands exactly once. How many handshakes take place in total?

Assume a handshake involves exactly two people and is counted once.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Ignore the seating {#fc-citadel-handshake-hoopla-s1}

Every pair shakes hands, whatever their seats, so the circle is irrelevant. We just count pairs.

#### 2. Count pairs {#fc-citadel-handshake-hoopla-s2}

Each handshake is one unordered pair of people:

$$
\binom{10}2=\frac{10\times9}2=\boxed{45}.
$$

#### 3. Check by double counting {#fc-citadel-handshake-hoopla-s3}

Each of the 10 people shakes 9 hands, giving $$10\times9=90$$. Every handshake has been counted twice, once by each person, so the total is $$\frac{90}2=45$$.

#### 4. Interpret the result {#fc-citadel-handshake-hoopla-s4}

The general answer for $$n$$ people is $$\binom n2=\frac{n(n-1)}2$$. The circle would matter only if people shook hands with their neighbors alone, in which case there would be 10 handshakes.

</div>
</div>


<div class="fc-card" id="citadel-handshake-puzzle" data-title="Handshake Puzzle" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 32</span><span class="fc-title">Handshake Puzzle</span></div>
<div class="fc-question" markdown="1">

You and your partner invite eight other couples to a party. Some people shake hands when they greet each other, but nobody shakes their own hand or their spouse’s. Afterwards, you ask every other person how many hands they shook, and all of their answers are different. How many hands did your partner shake?

Assume handshakes are mutual and each pair shakes hands at most once. The source question stops before asking; this is the standard question for this setup.

A related Jane Street note, Handshake Enigma, solves the same puzzle with 15 couples.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. How many people are there, and what is the largest possible number of handshakes for one person?
2. You asked everyone except yourself. How many answers did you get, and which values must they be?
3. The person with the most handshakes shook hands with everyone except one person. Who must have shaken no hands?
4. Remove that couple and repeat. Which count is left over at the end?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Find the possible counts {#fc-citadel-handshake-puzzle-s1}

There are 9 couples, so 18 people. Each person can shake at most $$18-2=16$$ hands, so the possible counts are $$0,1,\ldots,16$$: 17 values.

#### 2. Identify the answers {#fc-citadel-handshake-puzzle-s2}

You asked the other 17 people, and their answers were all different. So they used every value from 0 to 16 exactly once.

#### 3. Pair the largest count with the smallest {#fc-citadel-handshake-puzzle-s3}

The person with 16 handshakes shook hands with everyone except their spouse. So everyone except that spouse shook at least one hand, and the person with 0 must be the spouse of the person with 16.

#### 4. Remove couples and repeat {#fc-citadel-handshake-puzzle-s4}

Remove that couple. Everyone left lost exactly one handshake, the one with the person who had 16. The remaining guests now have different counts $$0,\ldots,14$$, and the same argument pairs 15 with 1, then 14 with 2, and so on:

$$
(16,0),\ (15,1),\ (14,2),\ (13,3),\ (12,4),\ (11,5),\ (10,6),\ (9,7).
$$

#### 5. Find your partner’s count {#fc-citadel-handshake-puzzle-s5}

These 8 couples use every value except 8. The only guest left is the one with 8 handshakes, and they are not married to any other guest, so they must be your partner:

$$
\boxed{8}.
$$

You also shook 8 hands, since you lost one handshake at each of the 8 removals and end up with nobody left to greet.

#### 6. Interpret the result {#fc-citadel-handshake-puzzle-s6}

The answer is always half the maximum. With $$n$$ other couples there are $$2n+1$$ guests answering $$0,\ldots,2n$$, and the unpaired middle value $$n$$ belongs to your partner, exactly as in Handshake Enigma.

</div>
</div>


<div class="fc-card" id="citadel-hat-chaos-calculus" data-title="Hat Chaos Calculus" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 33</span><span class="fc-title">Hat Chaos Calculus</span></div>
<div class="fc-question" markdown="1">

$$N$$ people each leave a distinct hat in a common room. Each person then takes one hat at random. What is the probability that nobody gets their own hat back?

Assume the hats are handed out as a uniformly random permutation, so every assignment of hats to people is equally likely.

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

#### 1. Probability that k given people all match {#fc-citadel-hat-chaos-calculus-s1}

If $$k$$ specific people get their own hats, the other $$N-k$$ hats can be arranged in any of $$(N-k)!$$ ways, out of $$N!$$ in total:

$$
P(A_{i_1}\cap\cdots\cap A_{i_k})=\frac{(N-k)!}{N!}.
$$

#### 2. Reminder: inclusion-exclusion {#fc-citadel-hat-chaos-calculus-s2}

$$
\boxed{P\left(\bigcup_iA_i\right)=\sum_{k=1}^N(-1)^{k+1}\sum_{i_1<\cdots<i_k}P(A_{i_1}\cap\cdots\cap A_{i_k})}.
$$

#### 3. Simplify the terms {#fc-citadel-hat-chaos-calculus-s3}

There are $$\binom Nk$$ groups of $$k$$ people, each contributing $$\frac{(N-k)!}{N!}$$:

$$
\binom Nk\frac{(N-k)!}{N!}=\frac1{k!}.
$$

So $$P(\text{at least one match})=\sum_{k=1}^N\frac{(-1)^{k+1}}{k!}$$.

#### 4. State the answer {#fc-citadel-hat-chaos-calculus-s4}

$$
P(\text{nobody gets their own hat})=\boxed{\sum_{k=0}^N\frac{(-1)^k}{k!}}\ \longrightarrow\ \frac1e\approx36.79\%.
$$

#### 5. Check small cases {#fc-citadel-hat-chaos-calculus-s5}

| $$N$$ | 2 | 3 | 5 | 10 |
|---|---:|---:|---:|---:|
| Probability | $$\frac12$$ | $$\frac13$$ | $$\frac{11}{30}\approx0.367$$ | $$\approx0.367879$$ |

#### 6. Interpret the result {#fc-citadel-hat-chaos-calculus-s6}

The answer converges extremely fast to $$\frac1e$$ and barely depends on $$N$$ once $$N\ge5$$. Intuitively, each person avoids their own hat with probability $$1-\frac1N$$, and $$\left(1-\frac1N\right)^N\approx\frac1e$$, even though the events are not quite independent.

</div>
</div>


<div class="fc-card" id="citadel-heads-below-five" data-title="Heads Below Five" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 34</span><span class="fc-title">Heads Below Five</span></div>
<div class="fc-question" markdown="1">

A fair coin is tossed ten times. What is the probability that the total number of heads is at most four?

Assume the tosses are independent.

A related Jane Street note, Coin Flip Quartet, counts exactly 4 heads in 9 tosses.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. The number of heads is binomial. How many of the $$2^{10}$$ sequences have exactly $$k$$ heads?
2. Add the counts for $$k=0,1,2,3,4$$.
3. Check with symmetry: how does $$P(\le4)$$ relate to $$P(\ge6)$$ and $$P(=5)$$?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Count sequences with k heads {#fc-citadel-heads-below-five-s1}

Exactly $$k$$ heads means choosing their positions, in $$\binom{10}k$$ ways:

| $$k$$ | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| $$\binom{10}k$$ | 1 | 10 | 45 | 120 | 210 |

The total is 386.

#### 2. Calculate the probability {#fc-citadel-heads-below-five-s2}

$$
P(\text{at most 4 heads})=\frac{386}{1024}=\boxed{\frac{193}{512}\approx37.70\%}.
$$

#### 3. Check with symmetry {#fc-citadel-heads-below-five-s3}

Heads and tails are symmetric, so $$P(\le4)=P(\ge6)$$. With $$P(=5)=\frac{252}{1024}$$,

$$
P(\le4)=\frac12\left(1-\frac{252}{1024}\right)=\frac12\cdot\frac{772}{1024}=\frac{386}{1024}.
$$

#### 4. Interpret the result {#fc-citadel-heads-below-five-s4}

The most likely single outcome, exactly 5 heads, has probability about 24.6%. The rest splits evenly between “fewer than 5” and “more than 5”, so each side gets about 37.7%.

</div>
</div>


<div class="fc-card" id="citadel-height-harmony" data-title="Height Harmony" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 35</span><span class="fc-title">Height Harmony</span></div>
<div class="fc-question" markdown="1">

Ten students of different heights line up in a row for a photograph. The two tallest must stand in the two central positions, and the others must be arranged so that heights decrease moving outward from the center on each side. How many arrangements are possible?

Assume the row has positions 1 through 10, the central positions are 5 and 6, and the two tallest may stand in either order.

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

#### 1. Place the two tallest {#fc-citadel-height-harmony-s1}

The tallest two take positions 5 and 6 in either order: 2 ways. Both are taller than everyone else, so the decreasing condition next to the center always holds.

#### 2. Split the other students {#fc-citadel-height-harmony-s2}

Choose which 4 of the remaining 8 students stand on the left; the other 4 stand on the right:

$$
\binom84=70.
$$

#### 3. Order each side {#fc-citadel-height-harmony-s3}

On each side, heights must decrease moving outward, so the order is forced: the tallest of that side stands next to the center, and so on. Each side has exactly 1 arrangement.

#### 4. Count the arrangements {#fc-citadel-height-harmony-s4}

$$
2\times70\times1\times1=\boxed{140}.
$$

#### 5. Interpret the result {#fc-citadel-height-harmony-s5}

Order constraints turn arrangement problems into selection problems: once you decide **who** is on each side, the ordering takes care of itself. If the two tallest had fixed positions, the answer would be 70.

</div>
</div>


<div class="fc-card" id="citadel-high-rollers-expectation" data-title="High Rollers Expectation" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 36</span><span class="fc-title">High Rollers Expectation</span></div>
<div class="fc-question" markdown="1">

$$X$$ and $$Y$$ are identically distributed normal random variables. What is the expected value of $$X$$ given that $$X$$ is larger than $$Y$$?

Assume $$X$$ and $$Y$$ are independent, each $$N(\mu,\sigma^2)$$ with $$\sigma>0$$.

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

#### 1. Show that S and D are independent {#fc-citadel-high-rollers-expectation-s1}

$$S$$ and $$D$$ are jointly normal, and

$$
\operatorname{Cov}(S,D)=\operatorname{Var}(X)-\operatorname{Var}(Y)=0.
$$

Uncorrelated jointly normal variables are independent. So conditioning on $$D>0$$ does not change $$S$$: $$\mathbb E[S\mid D>0]=2\mu$$.

#### 2. Find the conditional mean of D {#fc-citadel-high-rollers-expectation-s2}

$$D\sim N(0,2\sigma^2)$$ is symmetric, so

$$
\mathbb E[D\mid D>0]=\mathbb E|D|=\sqrt2\sigma\sqrt{\frac2\pi}=\frac{2\sigma}{\sqrt\pi}.
$$

#### 3. Combine {#fc-citadel-high-rollers-expectation-s3}

$$
\mathbb E[X\mid X>Y]=\frac{2\mu}2+\frac12\cdot\frac{2\sigma}{\sqrt\pi}=\boxed{\mu+\frac\sigma{\sqrt\pi}\approx\mu+0.564\,\sigma}.
$$

A simulation with standard normals gives about 0.562, against $$\frac1{\sqrt\pi}\approx0.564$$.

#### 4. Interpret the result {#fc-citadel-high-rollers-expectation-s4}

$$\mathbb E[X\mid X>Y]$$ is the expected value of the larger of two independent draws, $$\mathbb E[\max(X,Y)]$$, because $$X$$ is the larger when $$X>Y$$ and the two cases are symmetric. Knowing that $$X$$ won the comparison lifts its expectation by about 0.56 standard deviations.

</div>
</div>


<div class="fc-card" id="citadel-intersecting-lines-probability" data-title="Intersecting Lines Probability" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 37</span><span class="fc-title">Intersecting Lines Probability</span></div>
<div class="fc-question" markdown="1">

$$X_1,X_2,X_3,X_4$$ are independent and uniform on $$(0,1)$$. One segment joins $$X_1$$ and $$X_2$$, and another joins $$X_3$$ and $$X_4$$, both on the same line. What is the probability that the two segments intersect?

Assume “intersect” means the segments share at least one point, which happens with probability 1 exactly when they overlap.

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

#### 1. Reduce to the order of the points {#fc-citadel-intersecting-lines-probability-s1}

The four values are distinct with probability 1, and by symmetry all $$4!=24$$ orderings are equally likely. Whether the segments overlap depends only on which sorted positions belong to which segment.

#### 2. List the pairings {#fc-citadel-intersecting-lines-probability-s2}

Splitting sorted positions $$\{1,2,3,4\}$$ into two pairs can be done in 3 ways, and each is equally likely, since each corresponds to 8 of the 24 orderings:

| Pairing | Picture | Overlap? |
|---|---|---|
| $$\{1,2\},\{3,4\}$$ | one segment, then the other | No |
| $$\{1,3\},\{2,4\}$$ | segments cross over | Yes |
| $$\{1,4\},\{2,3\}$$ | one segment inside the other | Yes |

#### 3. Calculate the probability {#fc-citadel-intersecting-lines-probability-s3}

$$
P(\text{segments intersect})=\boxed{\frac23\approx66.67\%}.
$$

A simulation with 400,000 trials gives about 0.667.

#### 4. Interpret the result {#fc-citadel-intersecting-lines-probability-s4}

The segments fail to meet only when both endpoints of one segment are smaller than both endpoints of the other. That happens in just one of the three equally likely pairings, so overlapping is the typical case.

</div>
</div>


<div class="fc-card" id="citadel-king-flip-countdown" data-title="King Flip Countdown" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 38</span><span class="fc-title">King Flip Countdown</span></div>
<div class="fc-question" markdown="1">

A dealer shuffles 10 standard decks together: 520 cards, with 40 of each rank. He turns cards over one at a time from the top, and the game ends when the fifth king appears. You win if your guess of the total number of cards turned over (including the fifth king) is closest to the actual number. What should you guess to maximize your chance of winning? Note that this is not the same as the expected value.

Assume a perfect shuffle, so every arrangement of the 520 cards is equally likely, and your guess should be the single most likely value.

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

#### 1. Write the distribution {#fc-citadel-king-flip-countdown-s1}

Choose which 4 of the first $$n-1$$ cards are kings, and which 35 of the last $$520-n$$ cards are the remaining kings:

$$
P(N=n)=\frac{\binom{n-1}4\binom{520-n}{35}}{\binom{520}{40}}.
$$

#### 2. Compare consecutive values {#fc-citadel-king-flip-countdown-s2}

$$
\frac{P(N=n+1)}{P(N=n)}=\frac{\binom n4}{\binom{n-1}4}\cdot\frac{\binom{519-n}{35}}{\binom{520-n}{35}}=\frac n{n-4}\cdot\frac{485-n}{520-n}.
$$

#### 3. Find where the probabilities stop increasing {#fc-citadel-king-flip-countdown-s3}

The ratio is at least 1 when

$$
n(485-n)\ge(n-4)(520-n)\quad\Longleftrightarrow\quad-39n\ge-2080\quad\Longleftrightarrow\quad n\le53.3.
$$

So $$P(N=n)$$ increases up to $$n=54$$ and decreases afterward. The best guess is

$$
\boxed{54},
$$

with probability about 1.65%.

#### 4. Compare with the expected value {#fc-citadel-king-flip-countdown-s4}

The 40 kings split the 480 other cards into 41 gaps, each containing $$\frac{480}{41}$$ cards on average. The fifth king comes after 5 gaps and 5 kings:

$$
\mathbb E[N]=5\times\frac{480}{41}+5=\frac{5\times521}{41}\approx63.5.
$$

#### 5. Why the guess is not the expected value {#fc-citadel-king-flip-countdown-s5}

The distribution of $$N$$ is skewed to the right: small values are bounded below by 5, but a long run without kings can push $$N$$ far out. The long right tail pulls the mean above the peak, so the most likely value, 54, sits well below the mean, 63.5. To maximize the chance of being exactly right, guess the mode, not the mean.

</div>
</div>


<div class="fc-card" id="citadel-lilypad-countdown" data-title="Lilypad Countdown" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 39</span><span class="fc-title">Lilypad Countdown</span></div>
<div class="fc-question" markdown="1">

A pond starts with one lilypad at time $$t=0$$. The number of lilypads doubles every minute: 2 at $$t=1$$, 4 at $$t=2$$, 8 at $$t=3$$, and so on. At $$t=60$$ the pond is completely covered. What fraction of the pond is still uncovered at $$t=58$$?

Assume each lilypad covers the same area, so the covered area doubles every minute.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Work backward {#fc-citadel-lilypad-countdown-s1}

The coverage doubles each minute, so going back one minute halves it:

| Time | Fraction covered |
|---:|---:|
| 60 | 1 |
| 59 | $$\frac12$$ |
| 58 | $$\frac14$$ |

#### 2. Calculate the uncovered fraction {#fc-citadel-lilypad-countdown-s2}

$$
1-\frac14=\boxed{\frac34}.
$$

#### 3. Interpret the result {#fc-citadel-lilypad-countdown-s3}

Two minutes before the pond is full, three quarters of it is still open water. Exponential growth does most of its visible work at the very end: after 58 of the 60 minutes, only a quarter of the pond is covered. The tempting shortcut of scaling linearly in time (58 of 60 minutes, so about 97% covered) is badly wrong.

</div>
</div>


<div class="fc-card" id="citadel-logarithmic-wonderland" data-title="Logarithmic Wonderland" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 40</span><span class="fc-title">Logarithmic Wonderland</span></div>
<div class="fc-question" markdown="1">

Suppose $$\ln X\sim N(0,1)$$. Determine $$\ln(\mathbb E X)$$.

Assume $$N(0,1)$$ is the standard normal distribution, so $$X$$ is lognormal.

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

#### 1. Reminder: the normal moment generating function {#fc-citadel-logarithmic-wonderland-s1}

For $$Z\sim N(\mu,\sigma^2)$$,

$$
\boxed{\mathbb E[e^{tZ}]=e^{\mu t+\sigma^2t^2/2}}.
$$

It follows from completing the square in the exponent of the normal density.

#### 2. Compute the mean of X {#fc-citadel-logarithmic-wonderland-s2}

With $$X=e^Z$$, $$Z\sim N(0,1)$$ and $$t=1$$,

$$
\mathbb E X=e^{0+1/2}=e^{1/2}.
$$

#### 3. Take the logarithm {#fc-citadel-logarithmic-wonderland-s3}

$$
\ln(\mathbb E X)=\boxed{\frac12}.
$$

#### 4. Why the answer is not 0 {#fc-citadel-logarithmic-wonderland-s4}

$$\mathbb E[\ln X]=\mathbb E[Z]=0$$, but the logarithm of an average is not the average of the logarithm. Since $$e^z$$ is convex, Jensen’s inequality gives $$\mathbb E[e^Z]>e^{\mathbb E Z}$$, so $$\ln\mathbb E X>0$$. The gap is half the variance, $$\frac{\sigma^2}2$$, the same correction that appears in lognormal asset-price models.

</div>
</div>


<div class="fc-card" id="citadel-lucky-even-tosses" data-title="Lucky Even Tosses" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 41</span><span class="fc-title">Lucky Even Tosses</span></div>
<div class="fc-question" markdown="1">

A fair six-sided die is rolled repeatedly until the running total of all rolls is even. What is the expected number of rolls?

Assume the rolls are independent.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Look at the first roll {#fc-citadel-lucky-even-tosses-s1}

The first roll is even with probability $$\frac12$$, and then the game ends after 1 roll.

#### 2. Handle an odd start {#fc-citadel-lucky-even-tosses-s2}

If the first roll is odd, the total is odd. Each later roll makes it even exactly when that roll is odd, with probability $$\frac12$$, and an even roll keeps it odd. So the number of further rolls is geometric with mean 2.

#### 3. Combine the cases {#fc-citadel-lucky-even-tosses-s3}

$$
\mathbb E[\text{rolls}]=\frac12\times1+\frac12\times(1+2)=\boxed{2}.
$$

#### 4. Interpret the result {#fc-citadel-lucky-even-tosses-s4}

Every roll, the first included, ends the game with probability $$\frac12$$: the first because the total starts at 0, which is even, and later ones because an odd roll flips an odd total to even. So the number of rolls is geometric with success probability $$\frac12$$, whose mean is 2.

</div>
</div>


<div class="fc-card" id="citadel-marble-mindgame" data-title="Marble Mindgame" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 42</span><span class="fc-title">Marble Mindgame</span></div>
<div class="fc-question" markdown="1">

Players A and B each have 100 marbles and secretly put between 1 and 100 of them into a shared box. Two marbles are then drawn from the box with replacement. For each drawn marble belonging to A, A receives $$100-a$$, where $$a$$ is the number of marbles A put in. For each drawn marble belonging to B, B receives $$100-b$$ in the same way. If both players play optimally, what are A’s expected earnings?

Assume the payments come from a third party, both players maximize their own expected earnings, the choices are whole numbers, and “optimal” means a Nash equilibrium.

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

#### 1. Write the expected earnings {#fc-citadel-marble-mindgame-s1}

Each draw is one of A’s marbles with probability $$\frac a{a+b}$$, so two draws give A $$\frac{2a}{a+b}$$ marbles on average. A’s expected earnings are

$$
E_A(a,b)=\frac{2a(100-a)}{a+b}.
$$

#### 2. Find A’s best response {#fc-citadel-marble-mindgame-s2}

Treating $$a$$ as continuous, set the derivative of $$\frac{a(100-a)}{a+b}$$ to zero:

$$
(100-2a)(a+b)-a(100-a)=0.
$$

#### 3. Solve the symmetric equilibrium {#fc-citadel-marble-mindgame-s3}

At a symmetric equilibrium $$a=b$$, the condition becomes

$$
(100-2a)(2a)=a(100-a)\quad\Longrightarrow\quad200-4a=100-a\quad\Longrightarrow\quad a=\frac{100}3.
$$

#### 4. Check the whole-number choice {#fc-citadel-marble-mindgame-s4}

Against $$b=33$$, A’s value of $$\frac{a(100-a)}{a+b}$$ is about 33.477 at $$a=32$$, 33.500 at $$a=33$$ and 33.493 at $$a=34$$. So $$a=33$$ is A’s best response to 33, and by symmetry $$a=b=33$$ is an equilibrium.

#### 5. Compute A’s earnings {#fc-citadel-marble-mindgame-s5}

With $$a=b=33$$, each draw is A’s with probability $$\frac12$$, so A expects one marble, worth $$100-33$$:

$$
E_A=\boxed{67}.
$$

#### 6. Interpret the result {#fc-citadel-marble-mindgame-s6}

Each player faces a trade-off: more marbles mean more draws but a smaller payment per draw. In equilibrium, each puts in about a third of their marbles. Together they would earn more by agreeing to put in just 1 marble each, earning 99 each, but each would then be tempted to add marbles, so that agreement is not stable.

</div>
</div>


<div class="fc-card" id="citadel-painted-cubes-quest" data-title="Painted Cubes Quest" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 43</span><span class="fc-title">Painted Cubes Quest</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. A cube of edge 10 is made of $$1\times1\times1$$ unit cubes and dipped in paint, covering all of its outer surface. How many unit cubes have paint on at least one face?
2. A $$4\times4\times4$$ puzzle cube is made of $$1\times1\times1$$ cubes, with stickers on its outer surface. How many of the small cubes carry at least one sticker?

Assume only the outer surface of the large cube is painted or stickered.

A related Jane Street note, Cubed Color Chance, counts the painted faces of a cut-up cube.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. It is easier to count the cubes with **no** paint. Where are they?
2. The unpainted cubes form a smaller cube inside. What is its edge length?
3. Subtract from the total. Can you write the answer for an $$n\times n\times n$$ cube?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Edge 10 | $$488$$ |
| 2. Edge 4 | $$56$$ |

#### 1. Count the unpainted cubes {#fc-citadel-painted-cubes-quest-s1}

A unit cube is unpainted exactly when it does not touch the surface. Removing one layer from every side leaves an inner cube of edge $$n-2$$, containing $$(n-2)^3$$ unit cubes.

#### 2. Calculate part 1 {#fc-citadel-painted-cubes-quest-s2}

$$
10^3-8^3=1000-512=\boxed{488}.
$$

#### 3. Calculate part 2 {#fc-citadel-painted-cubes-quest-s3}

$$
4^3-2^3=64-8=\boxed{56}.
$$

#### 4. Check by counting surface cubes directly {#fc-citadel-painted-cubes-quest-s4}

The surface cubes are the 8 corners, the edge cubes ($$12(n-2)$$) and the face-center cubes ($$6(n-2)^2$$):

$$
8+12(n-2)+6(n-2)^2=6n^2-12n+8.
$$

For $$n=10$$ this gives $$600-120+8=488$$, and for $$n=4$$ it gives $$96-48+8=56$$.

#### 5. Interpret the result {#fc-citadel-painted-cubes-quest-s5}

Counting the complement avoids double counting the edges and corners, where several painted faces meet. For a real $$4\times4\times4$$ puzzle cube, the 8 hidden inner cubes are usually replaced by a mechanism, but the count of stickered pieces is the same.

</div>
</div>


<div class="fc-card" id="citadel-prep-odds-mixup" data-title="Prep Odds Mixup" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 44</span><span class="fc-title">Prep Odds Mixup</span></div>
<div class="fc-question" markdown="1">

Of all students, 45% do not use a particular prep service, 25% are heavy users and 30% are light users. Heavy users are twice as likely as light users to receive an offer, and light users are twice as likely as non-users. What is the probability that a student who received an offer was a heavy user?

Assume the offer probabilities are proportional as stated and the three groups cover all students.

A related Jane Street note, Dice Dilemma 2, uses the same Bayes’ theorem setup.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Let a non-user receive an offer with probability $$r$$. Write the offer probabilities for light and heavy users in terms of $$r$$.
2. Use the law of total probability to find $$P(\text{offer})$$ in terms of $$r$$.
3. Apply Bayes’ theorem. Does the unknown $$r$$ cancel?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

Let $$H$$, $$L$$ and $$N$$ be the events that a student is a heavy user, light user or non-user, and $$O$$ the event of an offer.

#### 1. Write the offer rates {#fc-citadel-prep-odds-mixup-s1}

With $$P(O\mid N)=r$$,

$$
P(O\mid L)=2r,\qquad P(O\mid H)=4r.
$$

#### 2. Find the overall offer probability {#fc-citadel-prep-odds-mixup-s2}

$$
P(O)=0.45r+0.30\times2r+0.25\times4r=(0.45+0.60+1.00)r=2.05r.
$$

#### 3. Apply Bayes’ theorem {#fc-citadel-prep-odds-mixup-s3}

$$
P(H\mid O)=\frac{P(O\mid H)P(H)}{P(O)}=\frac{0.25\times4r}{2.05r}=\frac{1}{2.05}=\boxed{\frac{20}{41}\approx48.78\%}.
$$

The unknown base rate $$r$$ cancels, so only the ratios matter.

#### 4. Interpret the result {#fc-citadel-prep-odds-mixup-s4}

Heavy users are only a quarter of the students, but each is four times as likely as a non-user to get an offer. Among students with offers, they make up almost half. A posterior is proportional to prior times likelihood: $$0.25\times4=1.00$$ against $$0.60$$ and $$0.45$$ for the other groups.

</div>
</div>


<div class="fc-card" id="citadel-royal-race-earnings" data-title="Royal Race Earnings" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 45</span><span class="fc-title">Royal Race Earnings</span></div>
<div class="fc-question" markdown="1">

Eve shuffles a standard 52-card deck. She wins 100 if the last queen in the deck comes before the last king. Her friend Jenny looks through the deck and tells Eve that exactly two queens come before the first king. Given this information, what are Eve’s expected winnings?

Assume a uniformly random shuffle, and that Jenny’s statement is true and is the only information Eve has.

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

#### 1. Reduce to queens and kings {#fc-citadel-royal-race-earnings-s1}

The other 44 cards do not affect the question. The relative order of the 4 queens and 4 kings is a uniformly random arrangement of the letters QQQQKKKK.

#### 2. Restate the winning condition {#fc-citadel-royal-race-earnings-s2}

The last queen comes before the last king exactly when the last of the 8 letters is a K.

#### 3. Use Jenny’s information {#fc-citadel-royal-race-earnings-s3}

“Exactly two queens before the first king” means the sequence starts with Q, Q, K. Given this, the remaining 5 letters are 2 Qs and 3 Ks in a uniformly random order.

#### 4. Calculate the probability and expected winnings {#fc-citadel-royal-race-earnings-s4}

The last of those 5 letters is a K with probability $$\frac35$$:

$$
\mathbb E[\text{winnings}]=100\times\frac35=\boxed{60}.
$$

#### 5. Compare with no information {#fc-citadel-royal-race-earnings-s5}

Without Jenny’s hint, the last of the 8 letters is equally likely to be Q or K, so Eve would expect 50. Learning that two queens appeared early means more kings are left for the end, which helps Eve.

</div>
</div>


<div class="fc-card" id="citadel-sheep-paradox" data-title="Sheep Paradox" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 46</span><span class="fc-title">Sheep Paradox</span></div>
<div class="fc-question" markdown="1">

On a magical grassland there are 100 tigers and 1 sheep. Tigers are perfectly logical and care first about their own survival; given that, they prefer eating a sheep to eating grass. At any moment, one tiger can eat one sheep, and a tiger that eats a sheep turns into a sheep itself. How many sheep remain?

Assume every tiger knows the rules and that all tigers reason perfectly, and only one tiger can eat at a time.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Solve the smallest case {#fc-citadel-sheep-paradox-s1}

With 1 tiger, eating the sheep is safe: the tiger becomes a sheep, but there are no tigers left to eat it. So the tiger eats.

#### 2. Solve two tigers {#fc-citadel-sheep-paradox-s2}

If one of 2 tigers eats the sheep, it becomes a sheep facing 1 tiger, which will eat it by Step 1. So neither tiger eats, and the sheep survives.

#### 3. Find the pattern {#fc-citadel-sheep-paradox-s3}

A tiger that eats leaves $$n-1$$ tigers facing one sheep, itself. It is safe exactly when $$n-1$$ tigers would **not** eat. So

- $$n$$ tigers eat when $$n-1$$ tigers would not;
- $$n$$ tigers do not eat when $$n-1$$ tigers would.

Starting from “1 tiger eats”, the answers alternate: tigers eat when $$n$$ is odd and hold back when $$n$$ is even.

#### 4. Apply it to 100 tigers {#fc-citadel-sheep-paradox-s4}

100 is even, so no tiger eats, and

$$
\boxed{1\text{ sheep remains}}.
$$

#### 5. Interpret the result {#fc-citadel-sheep-paradox-s5}

This is backward induction: each case is decided by the case below it, so a large problem is solved by working up from the smallest one. The outcome flips with every extra tiger, which is why the answer depends only on whether the number of tigers is odd or even.

</div>
</div>


<div class="fc-card" id="citadel-sock-pair-puzzle" data-title="Sock Pair Puzzle" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 47</span><span class="fc-title">Sock Pair Puzzle</span></div>
<div class="fc-question" markdown="1">

A drawer holds 10 pairs of socks, each pair a different color. You pick 2 socks at random. What is the probability that they are the same color?

Assume the 2 socks are drawn without replacement, and every pair of socks is equally likely.

A related Jane Street note, Sock Grab Dilemma, asks how many socks guarantee a match, rather than the chance of one.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Draw the socks one at a time. After the first sock, how many socks remain, and how many of them match it?
2. Alternatively, count all ways to choose 2 of the 20 socks and the number of matching choices.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Draw one sock at a time {#fc-citadel-sock-pair-puzzle-s1}

Whatever the first sock is, 19 socks remain and exactly 1 of them matches it:

$$
P(\text{same color})=\frac1{19}.
$$

#### 2. Check by counting {#fc-citadel-sock-pair-puzzle-s2}

There are $$\binom{20}2=190$$ ways to choose 2 socks, and 10 of them are matching pairs:

$$
\frac{10}{190}=\boxed{\frac1{19}\approx5.26\%}.
$$

#### 3. Interpret the result {#fc-citadel-sock-pair-puzzle-s3}

The first sock never matters; only the second sock has to find the single match among those left. With many colors, a random pair rarely matches, which is why the guaranteed-match question in Sock Grab Dilemma needs a pigeonhole argument rather than probability.

</div>
</div>


<div class="fc-card" id="citadel-spherical-harmony" data-title="Spherical Harmony" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 48</span><span class="fc-title">Spherical Harmony</span></div>
<div class="fc-question" markdown="1">

To draw a random point on the unit sphere in three dimensions, take three independent standard normal variables $$X_1,X_2,X_3$$ and divide by their length $$r=\sqrt{X_1^2+X_2^2+X_3^2}$$. Show that the point $$\left(\frac{X_1}r,\frac{X_2}r,\frac{X_3}r\right)$$ is uniformly distributed on the sphere, and find the variance of each coordinate.

Assume “uniform on the sphere” means the distribution is unchanged by every rotation.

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

#### 1. The Gaussian density depends only on length {#fc-citadel-spherical-harmony-s1}

$$
f(x_1,x_2,x_3)=\frac1{(2\pi)^{3/2}}e^{-(x_1^2+x_2^2+x_3^2)/2}=\frac1{(2\pi)^{3/2}}e^{-|x|^2/2}.
$$

Rotations preserve length, so the vector $$X=(X_1,X_2,X_3)$$ has the same distribution as any rotation $$QX$$ of it.

#### 2. Show that the direction is uniform {#fc-citadel-spherical-harmony-s2}

Normalizing commutes with rotation: $$\frac{QX}{\vert QX\vert }=Q\frac X{\vert X\vert }$$. Since $$QX$$ has the same distribution as $$X$$, the point $$QU$$ has the same distribution as $$U$$ for every rotation $$Q$$. The only distribution on the sphere that is unchanged by every rotation is the uniform one, so

$$
\boxed{U\text{ is uniform on the unit sphere}}.
$$

The vector is nonzero with probability 1, so the normalization is always defined.

#### 3. Find the mean of each coordinate {#fc-citadel-spherical-harmony-s3}

Flipping the sign of $$X_1$$ does not change its distribution, so $$U_1$$ and $$-U_1$$ have the same distribution, giving $$\mathbb E[U_1]=0$$. The same holds for $$U_2$$ and $$U_3$$.

#### 4. Find the variance of each coordinate {#fc-citadel-spherical-harmony-s4}

The squared coordinates always add to 1, and by symmetry they have the same expectation:

$$
\mathbb E[U_1^2]+\mathbb E[U_2^2]+\mathbb E[U_3^2]=1\quad\Longrightarrow\quad\mathbb E[U_i^2]=\frac13.
$$

With mean zero,

$$
\operatorname{Var}(U_i)=\boxed{\frac13}.
$$

#### 5. Interpret the result {#fc-citadel-spherical-harmony-s5}

The standard normal is the only distribution with independent coordinates that is also rotation invariant, which is why this recipe works and, for example, three independent uniforms on $$(-1,1)$$ do not: their cube favors the corners. In $$d$$ dimensions the same argument gives $$\operatorname{Var}(U_i)=\frac1d$$.

</div>
</div>


<div class="fc-card" id="citadel-triangular-ant-trek" data-title="Triangular Ant Trek" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 49</span><span class="fc-title">Triangular Ant Trek</span></div>
<div class="fc-question" markdown="1">

Three ants sit on an equilateral triangle, one at each corner. Each ant independently picks a direction, clockwise or counterclockwise, and walks along the edges at the same speed. What is the probability that no two ants collide?

Assume each direction has probability $$\frac12$$, and the source’s wording (one ant on each side) is read in the standard way: one ant per corner, all moving around the perimeter.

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

#### 1. Count the patterns {#fc-citadel-triangular-ant-trek-s1}

Each of the 3 ants has 2 choices, so there are $$2^3=8$$ equally likely direction patterns.

#### 2. Find the safe patterns {#fc-citadel-triangular-ant-trek-s2}

If the ants do not all move the same way, then some ant moving clockwise is followed, going clockwise, by an ant moving counterclockwise. Those two walk toward each other along the edge between them and collide. If all three move in the same direction, they chase each other around the triangle at equal speed and never meet. So the safe patterns are “all clockwise” and “all counterclockwise”.

#### 3. Calculate the probability {#fc-citadel-triangular-ant-trek-s3}

$$
P(\text{no collision})=\frac28=\boxed{\frac14}.
$$

#### 4. Interpret the result {#fc-citadel-triangular-ant-trek-s4}

The argument works for any polygon: with $$n$$ ants on the corners of an $$n$$-gon, only the two uniform patterns are safe, so the probability is $$\frac2{2^n}=\frac1{2^{n-1}}$$. Collisions become almost certain as the number of ants grows.

</div>
</div>


<div class="fc-card" id="citadel-triangular-square-quest" data-title="Triangular Square Quest" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 50</span><span class="fc-title">Triangular Square Quest</span></div>
<div class="fc-question" markdown="1">

A right triangle has legs of length 15 and 10. What is the largest possible area of a square that fits entirely inside the triangle?

Assume the square may be placed in any position and orientation.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Place the corner square {#fc-citadel-triangular-square-quest-s1}

Put the right angle at the origin, with the legs along the axes to $$(15,0)$$ and $$(0,10)$$. The hypotenuse is

$$
\frac x{15}+\frac y{10}=1.
$$

A square with sides along the legs has its far corner at $$(s,s)$$, which must lie on the hypotenuse.

#### 2. Solve for the corner square’s side {#fc-citadel-triangular-square-quest-s2}

$$
\frac s{15}+\frac s{10}=1\quad\Longrightarrow\quad s=\frac{15\times10}{15+10}=6,
$$

so its area is 36.

#### 3. Check the square on the hypotenuse {#fc-citadel-triangular-square-quest-s3}

The hypotenuse is $$c=\sqrt{15^2+10^2}=\sqrt{325}\approx18.03$$, and the altitude to it is $$h=\frac{15\times10}c\approx8.32$$. A square standing on the hypotenuse has side

$$
\frac{ch}{c+h}=\frac{150}{c+h}\approx\frac{150}{26.35}\approx5.69,
$$

so its area is about 32.4, smaller than 36.

#### 4. State the answer {#fc-citadel-triangular-square-quest-s4}

$$
\boxed{36}.
$$

#### 5. Interpret the result {#fc-citadel-triangular-square-quest-s5}

For any right triangle with legs $$a$$ and $$b$$, the corner square has side $$\frac{ab}{a+b}$$, and the square on the hypotenuse has side $$\frac{ab}{c+h}$$. Since $$c+h>a+b$$, which follows from $$(c+h)^2=c^2+2ab+h^2>(a+b)^2$$, the corner square always wins.

</div>
</div>


<div class="fc-card" id="citadel-unlinked-puzzle" data-title="Unlinked Puzzle" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 51</span><span class="fc-title">Unlinked Puzzle</span></div>
<div class="fc-question" markdown="1">

If two random variables are uncorrelated, must they be independent? Give a counterexample.

Assume both variables have finite variance, so correlation is defined.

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

#### 1. State the answer {#fc-citadel-unlinked-puzzle-s1}

$$
\boxed{\text{No: uncorrelated does not imply independent}}.
$$

#### 2. Build the counterexample {#fc-citadel-unlinked-puzzle-s2}

Let $$X$$ take the values $$-1$$, $$0$$ and $$1$$ with probability $$\frac13$$ each, and let $$Y=X^2$$.

#### 3. Show they are uncorrelated {#fc-citadel-unlinked-puzzle-s3}

$$\mathbb E[X]=0$$ and $$\mathbb E[XY]=\mathbb E[X^3]=\frac{-1+0+1}3=0$$, so

$$
\operatorname{Cov}(X,Y)=\mathbb E[XY]-\mathbb E[X]\mathbb E[Y]=0.
$$

#### 4. Show they are dependent {#fc-citadel-unlinked-puzzle-s4}

$$Y$$ is completely determined by $$X$$. For example,

$$
P(X=0,Y=1)=0,\qquad\text{but}\qquad P(X=0)P(Y=1)=\frac13\times\frac23=\frac29\ne0.
$$

#### 5. Interpret the result {#fc-citadel-unlinked-puzzle-s5}

Correlation detects only linear relationships. Here the relationship is a perfect parabola, but its upward and downward halves cancel in the covariance. The same happens with $$X\sim N(0,1)$$ and $$Y=X^2$$. The implication does hold in one important case: if $$X$$ and $$Y$$ are **jointly normal**, uncorrelated does imply independent.

</div>
</div>


<div class="fc-card" id="citadel-weighted-dice-duet" data-title="Weighted Dice Duet" data-deck="citadel" data-deck-label="Citadel">
<div class="fc-head"><span class="fc-badge">Citadel 52</span><span class="fc-title">Weighted Dice Duet</span></div>
<div class="fc-question" markdown="1">

A six-sided die is weighted so that the probability of rolling a face with $$n$$ dots is proportional to $$n$$. The die is rolled twice. What is the probability that the two results add up to 7?

Assume the two rolls are independent.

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

#### 1. Find the face probabilities {#fc-citadel-weighted-dice-duet-s1}

The weights add up to $$1+2+\cdots+6=21$$, so

$$
P(n)=\frac n{21},\qquad n=1,\ldots,6.
$$

#### 2. List the pairs that sum to 7 {#fc-citadel-weighted-dice-duet-s2}

The ordered pairs are $$(n,7-n)$$ for $$n=1,\ldots,6$$. Each has probability $$\frac{n(7-n)}{441}$$:

| $$n$$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| $$n(7-n)$$ | 6 | 10 | 12 | 12 | 10 | 6 |

#### 3. Calculate the probability {#fc-citadel-weighted-dice-duet-s3}

$$
P(\text{sum}=7)=\frac{6+10+12+12+10+6}{441}=\frac{56}{441}=\boxed{\frac8{63}\approx12.70\%}.
$$

#### 4. Interpret the result {#fc-citadel-weighted-dice-duet-s4}

A fair die gives $$\frac16\approx16.67\%$$. Weighting toward high faces makes the low faces rare, and every way to make 7 needs one low face paired with a high one. The products $$n(7-n)$$ are largest for the balanced pairs $$(3,4)$$ and $$(4,3)$$, but even these cannot make up for the rare 1s and 2s.

</div>
</div>


<div class="fc-card" id="optiver-above-seven-hills" data-title="Above Seven Hills" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 1</span><span class="fc-title">Above Seven Hills</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. Find the smallest integer $$n$$ with $$77n\ge700000$$, that is, the smallest multiple of 77 that is at least 700000. Explain why no smaller multiple of 77 works.
2. Find the smallest multiple of 77 that is not less than 70000.

Assume $$n$$ is a positive integer.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Smallest $$n$$ | Smallest multiple |
|---|---:|---:|
| 1. At least 700000 | $$9091$$ | $$700007$$ |
| 2. At least 70000 | $$910$$ | $$70070$$ |

#### 1. Reduce to a division {#fc-optiver-above-seven-hills-s1}

The smallest multiple of 77 that is at least $$T$$ is $$77\left\lceil\frac T{77}\right\rceil$$: round the quotient up to the next whole number.

#### 2. Divide 700000 by 77 {#fc-optiver-above-seven-hills-s2}

Since $$77\times9=693$$, we get $$77\times9000=693000$$, leaving $$700000-693000=7000$$. Then $$77\times90=6930$$ leaves $$70$$, which is less than 77. So

$$
700000=77\times9090+70,\qquad\frac{700000}{77}\approx9090.9.
$$

#### 3. Answer part 1 {#fc-optiver-above-seven-hills-s3}

Rounding up gives $$n=9091$$ and

$$
77\times9091=699930+77=\boxed{700007}.
$$

No smaller multiple works: the one before it is $$77\times9090=699930$$, which is 70 short of 700000.

#### 4. Answer part 2 {#fc-optiver-above-seven-hills-s4}

Dividing by 10 in Step 2, $$70000=77\times909+7$$, since $$77\times909=69993$$. Rounding up gives $$n=910$$:

$$
77\times910=\boxed{70070}.
$$

The previous multiple, 69993, is 7 short.

#### 5. Interpret the result {#fc-optiver-above-seven-hills-s5}

Both answers follow from the remainder: the target exceeds a multiple of 77 by the remainder $$r$$, so you need $$77-r$$ more to reach the next multiple. In part 1, $$77-70=7$$ gives 700007; in part 2, $$77-7=70$$ gives 70070. A quick check is that 700007 and 70070 are both divisible by 7 and by 11.

</div>
</div>


<div class="fc-card" id="optiver-ace-probability-playoff" data-title="Ace Probability Playoff" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 2</span><span class="fc-title">Ace Probability Playoff</span></div>
<div class="fc-question" markdown="1">

In a tennis game, scores go 0, 15, 30, 40. A player at 40 wins the game with the next point unless the opponent is also at 40. At 40-40 (deuce), the next point gives a player the advantage; if the player with the advantage wins the following point, they win the game, and if they lose it, the score returns to deuce. Novak and Carlos are at 30-30, and Novak wins each point with probability 0.6, independently. What is the probability that Novak wins the game?

Assume points are independent with the same probability throughout.

A related Citadel note, Basketball Decider, uses the same “win by two” formula.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. From deuce, look at the next two points. Which pairs end the game, and which pair returns to deuce?
2. Find the probability $$D$$ that Novak wins from deuce.
3. From 30-30, list what the next two points can do. What state does a split take you to?
4. Do you notice anything about 30-30 compared with deuce?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

Let $$p=0.6$$ be Novak’s probability of winning a point and $$q=0.4$$ Carlos’s.

#### 1. Solve deuce {#fc-optiver-ace-probability-playoff-s1}

From deuce, two Novak points win the game, two Carlos points lose it, and a split returns to deuce. Splits only restart the same situation, so

$$
D=\frac{p^2}{p^2+q^2}=\frac{0.36}{0.36+0.16}=\frac9{13}.
$$

#### 2. Analyze 30-30 {#fc-optiver-ace-probability-playoff-s2}

From 30-30, the next two points give:

- **Novak wins both** (probability $$p^2=0.36$$): 40-30, then game to Novak.
- **Carlos wins both** (probability $$q^2=0.16$$): game to Carlos.
- **One each** (probability $$2pq=0.48$$): 40-40, which is deuce.

#### 3. Calculate the probability {#fc-optiver-ace-probability-playoff-s3}

$$
P(\text{Novak wins})=p^2+2pq\,D=0.36+0.48\times\frac9{13}=\frac{4.68+4.32}{13}=\boxed{\frac9{13}\approx69.23\%}.
$$

#### 4. Interpret the result {#fc-optiver-ace-probability-playoff-s4}

30-30 is equivalent to deuce: in both cases a player needs two more points than the opponent, and a split leads to deuce. So the answer equals the deuce probability. Novak wins 60% of points but about 69% of games from this position, because winning by two amplifies a per-point edge.

</div>
</div>


<div class="fc-card" id="optiver-binary-sibling-puzzle" data-title="Binary Sibling Puzzle" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 3</span><span class="fc-title">Binary Sibling Puzzle</span></div>
<div class="fc-question" markdown="1">

A family has two children. You are told that at least one of them is a girl. What is the probability that the other child is a boy?

Assume each child is a boy or a girl with probability $$\frac12$$, independently, and the information is “at least one is a girl”, without saying which child.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. List the possibilities {#fc-optiver-binary-sibling-puzzle-s1}

For (older, younger), the four equally likely cases are

$$
GG,\quad GB,\quad BG,\quad BB.
$$

#### 2. Apply the information {#fc-optiver-binary-sibling-puzzle-s2}

“At least one is a girl” rules out only $$BB$$. Three equally likely cases remain: $$GG$$, $$GB$$, $$BG$$.

#### 3. Calculate the probability {#fc-optiver-binary-sibling-puzzle-s3}

“The other child is a boy” means the family has one girl and one boy, which holds in $$GB$$ and $$BG$$:

$$
P=\boxed{\frac23}.
$$

#### 4. Why the answer is not 1/2 {#fc-optiver-binary-sibling-puzzle-s4}

The tempting answer, $$\frac12$$, would be right if you were told that a **specific** child is a girl, for example “the older child is a girl”. Then only $$GG$$ and $$GB$$ remain, and the other child is a boy with probability $$\frac12$$. “At least one” is weaker information: it does not identify which child, so the mixed families $$GB$$ and $$BG$$ both stay in play.

</div>
</div>


<div class="fc-card" id="optiver-canoe-clock-conundrum" data-title="Canoe Clock Conundrum" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 4</span><span class="fc-title">Canoe Clock Conundrum</span></div>
<div class="fc-question" markdown="1">

Friends paddle upstream from their campsite for 3 hours, then turn and paddle downstream for 5 hours, ending 32 miles downstream of the campsite. The next day they paddle upstream from that point back to the campsite, arriving at 7:00 pm (1900). The river flows at 2 mph, and they row at a constant $$x$$ mph in still water, so they move at $$x-2$$ upstream and $$x+2$$ downstream. At what time did they leave on the return journey? Give the answer in military time (for example, 4:30 pm is 1630).

Assume the speeds are constant and turning around takes no time.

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

#### 1. Write the first day’s displacement {#fc-optiver-canoe-clock-conundrum-s1}

Upstream for 3 hours moves them $$3(x-2)$$ miles up; downstream for 5 hours moves them $$5(x+2)$$ miles down. The net position downstream of the campsite is

$$
5(x+2)-3(x-2)=2x+16.
$$

#### 2. Solve for the rowing speed {#fc-optiver-canoe-clock-conundrum-s2}

$$
2x+16=32\quad\Longrightarrow\quad x=8\text{ mph}.
$$

#### 3. Find the return time {#fc-optiver-canoe-clock-conundrum-s3}

Upstream they move at $$8-2=6$$ mph, so 32 miles take

$$
\frac{32}6=5\tfrac13\text{ hours}=5\text{ h }20\text{ min}.
$$

#### 4. Calculate the departure time {#fc-optiver-canoe-clock-conundrum-s4}

$$
19{:}00-5{:}20=13{:}40\quad\Longrightarrow\quad\boxed{1340}.
$$

#### 5. Interpret the result {#fc-optiver-canoe-clock-conundrum-s5}

The key step is to use the **net** displacement: the 3 hours upstream partly cancel the 5 hours downstream. Treating 32 miles as the downstream distance alone would give $$x=4.4$$ and the wrong answer.

</div>
</div>


<div class="fc-card" id="optiver-card-chaos" data-title="Card Chaos" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 5</span><span class="fc-title">Card Chaos</span></div>
<div class="fc-question" markdown="1">

There are 2 containers and 100 different cards labeled 1 through 100. Each card is placed into one of the two containers, chosen uniformly at random. What is the expected value of the smallest card in the container that holds card 100? The answer has the form $$a(1-a^{-b})$$ for integers $$a$$ and $$b$$. Compute $$ab$$.

Assume each card’s container is chosen independently.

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

#### 1. Describe the container of card 100 {#fc-optiver-card-chaos-s1}

Each card $$1,\ldots,99$$ is in the same container as card 100 with probability $$\frac12$$, independently. Card 100 is always there, so the minimum $$M$$ is at most 100.

#### 2. Find the tail probabilities {#fc-optiver-card-chaos-s2}

$$M\ge k$$ means none of cards $$1,\ldots,k-1$$ is with card 100:

$$
P(M\ge k)=\left(\frac12\right)^{k-1},\qquad k=1,\ldots,100.
$$

#### 3. Apply the tail-sum formula {#fc-optiver-card-chaos-s3}

$$
\mathbb E[M]=\sum_{k=1}^{100}\left(\frac12\right)^{k-1}=\frac{1-2^{-100}}{1-\frac12}=2\left(1-2^{-100}\right).
$$

#### 4. Read off the answer {#fc-optiver-card-chaos-s4}

This matches $$a(1-a^{-b})$$ with $$a=2$$ and $$b=100$$:

$$
ab=\boxed{200}.
$$

A simulation with 100,000 trials gives an average of about 2.003, consistent with $$\mathbb E[M]\approx2$$.

#### 5. Interpret the result {#fc-optiver-card-chaos-s5}

The minimum is card 1 with probability $$\frac12$$, card 2 with probability $$\frac14$$, and so on, so it averages almost exactly 2. The tiny correction $$2^{-100}$$ comes from the cap at 100: card 100 itself is the minimum only if all 99 other cards went to the other container.

</div>
</div>


<div class="fc-card" id="optiver-card-select-strategy" data-title="Card Select Strategy" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 6</span><span class="fc-title">Card Select Strategy</span></div>
<div class="fc-question" markdown="1">

A deck of 100 cards numbered 1 through 100 is shuffled and dealt one card at a time. For each card you choose to keep it or discard it, and each discard costs 1. At the end you are paid the average value of the cards you kept, minus your discard costs. What is the optimal strategy, and what are the expected earnings?

Assume you must keep at least one card, so the average is defined, and you decide on each card when it is dealt.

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

#### 1. Value of keeping everything {#fc-optiver-card-select-strategy-s1}

Keeping all 100 cards gives the average of 1 through 100, at no cost:

$$
\frac{1+100}2=50.5.
$$

#### 2. Bound any strategy that discards {#fc-optiver-card-select-strategy-s2}

If you discard $$D$$ cards, you keep $$100-D$$ cards. Their average is at most the average of the $$100-D$$ largest cards, $$D+1,\ldots,100$$:

$$
\frac{(D+1)+100}2=50.5+\frac D2.
$$

So the payout is at most

$$
50.5+\frac D2-D=50.5-\frac D2.
$$

#### 3. Conclude the optimal strategy {#fc-optiver-card-select-strategy-s3}

The bound is below 50.5 for every $$D\ge1$$, even with perfect knowledge of the deck. So the optimal strategy is to **keep every card**, and the expected earnings are

$$
\boxed{50.5}.
$$

#### 4. Interpret the result {#fc-optiver-card-select-strategy-s4}

Discarding one card can raise the average by at most about half a point, but it always costs a full point. Selective strategies such as “discard low cards early” look attractive, but they cannot beat the perfect-information bound, which already loses.

</div>
</div>


<div class="fc-card" id="optiver-chance-boosting" data-title="Chance Boosting" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 7</span><span class="fc-title">Chance Boosting</span></div>
<div class="fc-question" markdown="1">

A uniform random number on $$(0,1)$$ is generated for free. You may then generate more uniform numbers, as many as you like, paying 0.02 for each extra number, and you may decide after seeing all previous values. Your reward is the largest number generated. What is the expected reward under the best strategy?

Assume draws are independent, and “best” means maximizing the reward minus the costs paid. Both the expected largest number and the expected net value are given.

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

#### 1. Find the gain from one more draw {#fc-optiver-chance-boosting-s1}

With current maximum $$m$$, a new draw $$U$$ improves it by $$(U-m)^+$$:

$$
\mathbb E[(U-m)^+]=\int_m^1(u-m)\,du=\frac{(1-m)^2}2.
$$

#### 2. Find the threshold {#fc-optiver-chance-boosting-s2}

Draw again when $$\frac{(1-m)^2}2>0.02$$, that is, $$(1-m)^2>0.04$$, or $$m<0.8$$. So the threshold is

$$
t=1-\sqrt{2\times0.02}=0.8.
$$

#### 3. Why one threshold is optimal {#fc-optiver-chance-boosting-s3}

Each extra draw costs the same and the future draws look the same, so the comparison in Step 2 does not change over time. Once $$m\ge0.8$$, any further draw has an expected gain of at most 0.02, so stopping is optimal; below 0.8, drawing again is strictly worthwhile. This one-step look-ahead rule is optimal because the maximum never decreases.

#### 4. Find the expected largest number {#fc-optiver-chance-boosting-s4}

The game ends with the first value above 0.8 (or the free first draw if it is already above 0.8). That value is uniform on $$(0.8,1)$$, so

$$
\mathbb E[\text{largest number}]=\boxed{0.9}.
$$

#### 5. Find the expected net value {#fc-optiver-chance-boosting-s5}

The first draw is below 0.8 with probability 0.8, and then each paid draw succeeds with probability 0.2, so on average $$0.8\times5=4$$ paid draws cost $$4\times0.02=0.08$$:

$$
\mathbb E[\text{net}]=0.9-0.08=\boxed{0.82}.
$$

Equivalently, the value is $$\mathbb E[\max(U,0.8)]=0.64+0.18=0.82$$. A simulation with 200,000 games gives 0.900 and 0.820.

#### 6. Interpret the result {#fc-optiver-chance-boosting-s6}

The threshold equals the net value of the game: at 0.8 you are exactly indifferent between stopping and paying to continue. This “reservation value” idea appears throughout optimal stopping and search problems.

</div>
</div>


<div class="fc-card" id="optiver-chasing-aces" data-title="Chasing Aces" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 8</span><span class="fc-title">Chasing Aces</span></div>
<div class="fc-question" markdown="1">

On average, how many cards must be turned over from a standard 52-card deck to see the first ace?

Assume the deck is well shuffled, and the count includes the ace itself.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Split the non-aces into gaps {#fc-optiver-chasing-aces-s1}

The 4 aces divide the deck into 5 gaps. Every non-ace falls into one of them.

#### 2. Use symmetry {#fc-optiver-chasing-aces-s2}

A given non-ace is equally likely to be in any of the 5 gaps, because its position relative to the 4 aces is uniformly random. So the gap before the first ace holds on average

$$
\frac{48}5=9.6
$$

non-aces.

#### 3. Calculate the answer {#fc-optiver-chasing-aces-s3}

The first ace comes after those cards:

$$
\mathbb E[\text{cards turned}]=9.6+1=\boxed{\frac{53}5=10.6}.
$$

#### 4. Interpret the result {#fc-optiver-chasing-aces-s4}

In general, with $$n$$ cards of which $$k$$ are special, the first special card is at position $$\frac{n+1}{k+1}$$ on average. The tempting answer $$\frac{52}4=13$$ treats the aces as evenly spaced with one at the end of each block, which ignores the extra gap at the end of the deck.

</div>
</div>


<div class="fc-card" id="optiver-circular-puzzle-quandary" data-title="Circular Puzzle Quandary" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 9</span><span class="fc-title">Circular Puzzle Quandary</span></div>
<div class="fc-question" markdown="1">

Five people labeled 1, 2, 3, 4, 5 sit at a round table with 5 chairs. Person 4 sits directly to the right of 2, and 2 sits directly to the right of 5. Person 1 does not sit next to 2 or 5. Who sits directly to the left of 5?

Assume “directly to the right of” refers to the same direction around the table each time, and every seat has exactly two neighbors.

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

#### 1. Build the fixed block {#fc-optiver-circular-puzzle-quandary-s1}

2 is directly to the right of 5, and 4 is directly to the right of 2. Going around the table in the “right” direction, three consecutive seats are

$$
5,\ 2,\ 4.
$$

#### 2. Place person 1 {#fc-optiver-circular-puzzle-quandary-s2}

The two remaining seats are the one after 4 and the one between that seat and 5. The seat next to 5 would make 1 a neighbor of 5, which is not allowed. So 1 sits next to 4, and 1 is then adjacent to 4 and the last seat, not to 2 or 5.

#### 3. Place person 3 {#fc-optiver-circular-puzzle-quandary-s3}

Person 3 takes the last seat, which is next to 5 on the side opposite 2. Going around: $$5,2,4,1,3$$, and back to 5.

#### 4. State the answer {#fc-optiver-circular-puzzle-quandary-s4}

5’s two neighbors are 2, on the right, and 3, on the other side. So the person directly to the left of 5 is

$$
\boxed{3}.
$$

#### 5. Interpret the result {#fc-optiver-circular-puzzle-quandary-s5}

The arrangement is forced up to rotation: the two “right of” conditions fix a block, and the adjacency condition leaves only one seat for person 1. Whatever orientation you use for “right”, the answer is the same because the conditions use it consistently.

</div>
</div>


<div class="fc-card" id="optiver-coin-dice-quest" data-title="Coin Dice Quest" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 10</span><span class="fc-title">Coin Dice Quest</span></div>
<div class="fc-question" markdown="1">

A fair coin is tossed until the first head appears. If the first head comes on toss $$n$$, a fair six-sided die is then rolled $$n$$ times. What is the probability that at least one 1 appears among the die rolls?

Assume all tosses and rolls are independent.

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

#### 1. Distribution of the number of rolls {#fc-optiver-coin-dice-quest-s1}

The first head comes on toss $$n$$ with probability

$$
P(N=n)=\left(\frac12\right)^n,\qquad n=1,2,\ldots
$$

#### 2. Condition on the number of rolls {#fc-optiver-coin-dice-quest-s2}

Given $$N=n$$, the probability of no 1 in $$n$$ rolls is $$\left(\frac56\right)^n$$.

#### 3. Sum over n {#fc-optiver-coin-dice-quest-s3}

By the law of total probability,

$$
P(\text{no }1)=\sum_{n\ge1}\left(\frac12\right)^n\left(\frac56\right)^n=\sum_{n\ge1}\left(\frac5{12}\right)^n=\frac{5/12}{1-5/12}=\frac57.
$$

#### 4. Calculate the answer {#fc-optiver-coin-dice-quest-s4}

$$
P(\text{at least one }1)=1-\frac57=\boxed{\frac27\approx28.57\%}.
$$

#### 5. Interpret the result {#fc-optiver-coin-dice-quest-s5}

On average the die is rolled twice, and two rolls give a 1 with probability $$1-\frac{25}{36}\approx30.6\%$$. The true answer is a little lower because the number of rolls is random, and $$1-\left(\frac56\right)^n$$ grows more slowly than linearly in $$n$$, so averaging over $$n$$ loses a little.

</div>
</div>


<div class="fc-card" id="optiver-coin-flip-balance" data-title="Coin Flip Balance" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 11</span><span class="fc-title">Coin Flip Balance</span></div>
<div class="fc-question" markdown="1">

Alice and Bob each choose the probability of heads for their own coin, then both flip. If both show heads, Alice pays Bob 6. If both show tails, Alice pays Bob 4. Otherwise, Bob pays Alice 5. Alice must announce her probability $$p_1$$ before Bob chooses his $$p_2$$. Answer each of the following:

1. The set of $$p_1$$ for which Bob’s expected value is non-positive whatever he chooses is an interval $$[a,b]$$ with rational endpoints. Find $$b-a$$.
2. If $$p_1=\frac34$$, the values of $$p_2$$ that give Bob a positive expected return form an interval $$(a,1]$$. Find $$a$$.

Assume $$p_1,p_2\in[0,1]$$ and the flips are independent.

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

#### 1. Write Bob’s expected value {#fc-optiver-coin-flip-balance-s1}

Bob gains 6 on HH and 4 on TT, and loses 5 on HT or TH:

$$
E_B=6p_1p_2+4(1-p_1)(1-p_2)-5\bigl[p_1(1-p_2)+(1-p_1)p_2\bigr].
$$

Collecting terms in $$p_2$$,

$$
E_B=(4-9p_1)+(20p_1-9)\,p_2.
$$

#### 2. Find Bob’s best response {#fc-optiver-coin-flip-balance-s2}

For fixed $$p_1$$, $$E_B$$ is linear in $$p_2$$, so Bob’s best value is at an endpoint:

$$
\max_{p_2}E_B=\max\bigl(4-9p_1,\ 11p_1-5\bigr),
$$

from $$p_2=0$$ and $$p_2=1$$.

#### 3. Solve part 1 {#fc-optiver-coin-flip-balance-s3}

Bob cannot make a profit exactly when both endpoint values are at most 0:

$$
4-9p_1\le0\quad\text{and}\quad11p_1-5\le0\quad\Longleftrightarrow\quad\frac49\le p_1\le\frac5{11}.
$$

So $$b-a=\frac5{11}-\frac49=\frac{45-44}{99}=\boxed{\frac1{99}}$$.

#### 4. Solve part 2 {#fc-optiver-coin-flip-balance-s4}

With $$p_1=\frac34$$,

$$
E_B=\left(4-\frac{27}4\right)+\left(15-9\right)p_2=-\frac{11}4+6p_2,
$$

which is positive when $$p_2>\frac{11}{24}$$. So $$a=\boxed{\frac{11}{24}}$$.

#### 5. Interpret the result {#fc-optiver-coin-flip-balance-s5}

Alice can protect herself only by choosing $$p_1$$ in a very narrow window around 0.45. Announcing $$p_1=\frac34$$ is far outside it, and Bob then profits by choosing any $$p_2$$ above $$\frac{11}{24}$$, most of all with $$p_2=1$$.

</div>
</div>


<div class="fc-card" id="optiver-coin-flip-dynamics" data-title="Coin Flip Dynamics" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 12</span><span class="fc-title">Coin Flip Dynamics</span></div>
<div class="fc-question" markdown="1">

To simulate an event with probability $$\frac13$$, toss a fair coin twice. HH means the event occurs; HT or TH means it does not; TT means you start over with two new tosses. What is the expected number of tosses needed?

Assume tosses are independent.

A related Jane Street note, Dice Fusion Fun, uses the same accept-or-repeat idea with dice.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Each round uses 2 tosses. What is the probability that a round gives an answer?
2. The number of rounds is geometric. What is its mean?
3. Multiply by the tosses per round. As a check, why does the method give probability $$\frac13$$?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Probability that a round decides {#fc-optiver-coin-flip-dynamics-s1}

A round of two tosses decides the outcome unless it is TT:

$$
P(\text{round decides})=1-\frac14=\frac34.
$$

#### 2. Expected number of rounds {#fc-optiver-coin-flip-dynamics-s2}

The number of rounds is geometric with success probability $$\frac34$$, so it has mean $$\frac43$$.

#### 3. Expected number of tosses {#fc-optiver-coin-flip-dynamics-s3}

Each round uses 2 tosses:

$$
\mathbb E[\text{tosses}]=2\times\frac43=\boxed{\frac83\approx2.67}.
$$

#### 4. Check that the method is correct {#fc-optiver-coin-flip-dynamics-s4}

Given that a round decides, the outcomes HH, HT and TH are equally likely, so the event occurs with probability $$\frac13$$, as required.

#### 5. Interpret the result {#fc-optiver-coin-flip-dynamics-s5}

Rejection sampling trades extra tosses for exact probabilities. Here a quarter of the rounds are wasted, which costs $$\frac23$$ of a toss on top of the 2 needed for one round.

</div>
</div>


<div class="fc-card" id="optiver-coin-flip-synchronicity" data-title="Coin Flip Synchronicity" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 13</span><span class="fc-title">Coin Flip Synchronicity</span></div>
<div class="fc-question" markdown="1">

Two players each toss a fair coin 4 times. What is the probability that they get the same number of tails?

Assume all tosses are independent.

A related Citadel note, Coin Toss Parity, uses the same counting trick.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. For each possible number of tails $$k$$, how many sequences of 4 tosses have exactly $$k$$ tails?
2. Both players must get the same $$k$$. Add up the squared counts and divide by the number of pairs of sequences.
3. Use Vandermonde’s identity to see the sum as a single binomial coefficient.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Count matching pairs {#fc-optiver-coin-flip-synchronicity-s1}

Each player gets $$k$$ tails in $$\binom4k$$ ways, so both get $$k$$ tails in $$\binom4k^2$$ ways:

$$
\sum_{k=0}^4\binom4k^2=1+16+36+16+1=70.
$$

#### 2. Calculate the probability {#fc-optiver-coin-flip-synchronicity-s2}

There are $$2^4\times2^4=256$$ equally likely pairs of sequences:

$$
P(\text{same number of tails})=\frac{70}{256}=\boxed{\frac{35}{128}\approx27.34\%}.
$$

#### 3. Check with Vandermonde’s identity {#fc-optiver-coin-flip-synchronicity-s3}

Since $$\binom4k=\binom4{4-k}$$,

$$
\sum_k\binom4k^2=\sum_k\binom4k\binom4{4-k}=\binom84=70.
$$

This has a direct meaning: flip every toss of the second player. Then “same number of tails” becomes “4 tails in total among 8 tosses”, which has probability $$\frac{\binom84}{2^8}$$.

#### 4. Interpret the result {#fc-optiver-coin-flip-synchronicity-s4}

Matching is most likely around the middle, with 2 tails each contributing more than half of the matches. In general, two players with $$n$$ tosses each match with probability $$\binom{2n}n/4^n\approx\frac1{\sqrt{\pi n}}$$.

</div>
</div>


<div class="fc-card" id="optiver-conflicted-companions" data-title="Conflicted Companions" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 14</span><span class="fc-title">Conflicted Companions</span></div>
<div class="fc-question" markdown="1">

Jimmy has 8 friends and will invite 5 of them to a party. Two of the friends refuse to attend together. How many different groups of guests can he invite?

Assume a group is an unordered set of 5 friends, and the two who dislike each other cannot both be in it.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Count all groups {#fc-optiver-conflicted-companions-s1}

$$
\binom85=56.
$$

#### 2. Count the forbidden groups {#fc-optiver-conflicted-companions-s2}

If both quarrelling friends are invited, the other 3 guests come from the remaining 6 friends:

$$
\binom63=20.
$$

#### 3. Calculate the answer {#fc-optiver-conflicted-companions-s3}

$$
56-20=\boxed{36}.
$$

#### 4. Check by cases {#fc-optiver-conflicted-companions-s4}

Invite neither of the two: $$\binom65=6$$ groups. Invite exactly one of them: $$2\times\binom64=30$$ groups. The total is $$6+30=36$$.

</div>
</div>


<div class="fc-card" id="optiver-dice-bet-dilemma" data-title="Dice Bet Dilemma" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 15</span><span class="fc-title">Dice Bet Dilemma</span></div>
<div class="fc-question" markdown="1">

A fair six-sided die is rolled, and you may bet on even or odd. For each 4 staked on even, you get back 6 if the result is even. For each 6 staked on odd, you get back 9 if the result is odd. Under the best strategy, how much should you stake?

Assume “get back” is the total returned, including your stake, and you may also bet on both outcomes or not at all.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Value the even bet {#fc-optiver-dice-bet-dilemma-s1}

Stake 4: you get back 6 with probability $$\frac12$$ and nothing otherwise.

$$
\mathbb E[\text{net}]=\frac12\times6-4=-1,
$$

a loss of 25% of the stake.

#### 2. Value the odd bet {#fc-optiver-dice-bet-dilemma-s2}

Stake 6: you get back 9 with probability $$\frac12$$.

$$
\mathbb E[\text{net}]=\frac12\times9-6=-1.5,
$$

also a loss of 25% of the stake.

#### 3. Check combinations {#fc-optiver-dice-bet-dilemma-s3}

Betting 4 on even and 6 on odd costs 10 and returns either 6 or 9, so it loses for sure. Any mix of the two bets has negative expected value, because each component does.

#### 4. State the answer {#fc-optiver-dice-bet-dilemma-s4}

$$
\boxed{\text{stake }0}.
$$

#### 5. Interpret the result {#fc-optiver-dice-bet-dilemma-s5}

Both bets pay 1.5 times the stake on a fair 50% outcome, while a fair bet would pay 2 times. The payouts look generous in absolute terms, but they are the same unfavorable odds in disguise, so the best strategy is not to play.

</div>
</div>


<div class="fc-card" id="optiver-dice-chase-duo" data-title="Dice Chase Duo" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 16</span><span class="fc-title">Dice Chase Duo</span></div>
<div class="fc-question" markdown="1">

On average, how many rolls of a fair six-sided die are needed to see a 5 immediately followed by a 6?

Assume rolls are independent, and the count includes the 6 that completes the pattern.

A related Citadel note, Double Dice Delight, finds the waiting time for two 6s in a row, which turns out to be longer.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Define states: no progress, or the last roll was a 5.
2. From the “last roll was 5” state, what does each roll do? Note what happens if you roll another 5.
3. Write equations for the expected remaining rolls and solve.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

Let $$E_0$$ be the expected remaining rolls with no progress, and $$E_1$$ the expected remaining rolls when the last roll was a 5.

#### 1. Write the state equations {#fc-optiver-dice-chase-duo-s1}

From state 0, a 5 moves to state 1 and anything else stays in state 0. From state 1, a 6 finishes, another 5 keeps you in state 1, and anything else sends you back to state 0:

$$
E_0=1+\frac16E_1+\frac56E_0,\qquad E_1=1+\frac16E_1+\frac46E_0.
$$

#### 2. Solve the equations {#fc-optiver-dice-chase-duo-s2}

The first equation gives $$E_0=6+E_1$$. Substituting into the second,

$$
E_1=1+\frac16E_1+\frac46(6+E_1)=5+\frac56E_1\quad\Longrightarrow\quad E_1=30,
$$

so

$$
E_0=\boxed{36}.
$$

#### 3. Compare with two 6s in a row {#fc-optiver-dice-chase-duo-s3}

Two 6s in a row take 42 rolls on average. The difference is what a failed attempt costs. Chasing 5-then-6, if you roll a 5 when you needed a 6, that 5 is itself a fresh start, so you keep your progress. Chasing 6-then-6, a miss after a 6 is never a 6, so it always sends you back to no progress.

#### 4. Interpret the result {#fc-optiver-dice-chase-duo-s4}

Both patterns have probability $$\frac1{36}$$ per pair of rolls, but their waiting times differ. A pattern that cannot overlap with itself, such as 56, takes exactly $$\frac1{p}=36$$ rolls on average; an overlapping pattern such as 66 takes longer.

</div>
</div>


<div class="fc-card" id="optiver-dice-climb-challenge" data-title="Dice Climb Challenge" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 17</span><span class="fc-title">Dice Climb Challenge</span></div>
<div class="fc-question" markdown="1">

A fair 10-sided die, numbered 1 through 10, is rolled 5 times. The probability that the results are strictly increasing can be written as $$\frac x{10^5}$$. Find $$x$$.

Assume the rolls are independent.

A related Jane Street note, Dice Ascendancy Exploration, solves the same question for three rolls of a six-sided die.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. How many ordered outcomes are there?
2. A strictly increasing sequence uses 5 different values. How many sets of 5 values can you choose from 1 to 10?
3. For each set, how many orderings are strictly increasing?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Count all outcomes {#fc-optiver-dice-climb-challenge-s1}

There are $$10^5$$ equally likely ordered outcomes.

#### 2. Count the strictly increasing outcomes {#fc-optiver-dice-climb-challenge-s2}

Each set of 5 different values has exactly one increasing order, and a strictly increasing sequence must use 5 different values. So the favorable outcomes correspond to 5-element subsets:

$$
\binom{10}5=252.
$$

#### 3. State the answer {#fc-optiver-dice-climb-challenge-s3}

$$
P=\frac{252}{10^5},\qquad x=\boxed{252}.
$$

#### 4. Interpret the result {#fc-optiver-dice-climb-challenge-s4}

The probability is about 0.25%. Two things make it small: all five values must be different, which happens with probability $$\frac{10\cdot9\cdot8\cdot7\cdot6}{10^5}\approx30\%$$, and then only one of the $$5!=120$$ orders is increasing.

</div>
</div>


<div class="fc-card" id="optiver-dice-deja-vu" data-title="Dice Deja Vu" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 18</span><span class="fc-title">Dice Deja Vu</span></div>
<div class="fc-question" markdown="1">

Two fair six-sided dice are rolled and the results noted. Both dice are then rolled again. What is the probability that the second roll gives the same results as the first?

Assume the dice are distinguishable (say, one red and one blue), so “the same results” means each die shows the same number as before. The answer for indistinguishable dice is also given.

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

#### 1. Distinguishable dice {#fc-optiver-dice-deja-vu-s1}

Each die must repeat its own number, which has probability $$\frac16$$, independently:

$$
P=\frac16\times\frac16=\boxed{\frac1{36}}.
$$

#### 2. Indistinguishable dice: condition on the first roll {#fc-optiver-dice-deja-vu-s2}

- **First roll is a double** (probability $$\frac6{36}$$): only that double repeats it, probability $$\frac1{36}$$.
- **First roll shows two different numbers** (probability $$\frac{30}{36}$$): either order repeats the pair, probability $$\frac2{36}$$.

#### 3. Calculate the indistinguishable case {#fc-optiver-dice-deja-vu-s3}

$$
P=\frac6{36}\times\frac1{36}+\frac{30}{36}\times\frac2{36}=\frac{6+60}{1296}=\frac{11}{216}.
$$

#### 4. Interpret the result {#fc-optiver-dice-deja-vu-s4}

The first roll does not matter when the dice are distinguishable, so the answer is just the chance of one specific ordered outcome. When only the pair of numbers matters, mixed pairs are twice as easy to repeat as doubles, which almost doubles the probability.

</div>
</div>


<div class="fc-card" id="optiver-dice-delight" data-title="Dice Delight" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 19</span><span class="fc-title">Dice Delight</span></div>
<div class="fc-question" markdown="1">

A six-sided die has faces 1 through 6 with probabilities $$\frac16$$, $$\frac15-x$$, $$\frac1{10}+2x$$, $$\frac15-x$$, $$\frac16$$ and $$\frac16$$. Find the value of $$x$$ that maximizes the probability of a total of 7 when the die is rolled twice.

Assume the rolls are independent and all probabilities are non-negative, so $$-\frac1{20}\le x\le\frac15$$.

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

#### 1. Check the probabilities {#fc-optiver-dice-delight-s1}

$$
\frac16+\left(\frac15-x\right)+\left(\frac1{10}+2x\right)+\left(\frac15-x\right)+\frac16+\frac16=\frac12+\frac12=1.
$$

#### 2. Write the probability of a 7 {#fc-optiver-dice-delight-s2}

$$
P(7)=2\left(p_1p_6+p_2p_5+p_3p_4\right)=2\left[\frac1{36}+\frac16\left(\frac15-x\right)+\left(\frac1{10}+2x\right)\left(\frac15-x\right)\right].
$$

#### 3. Differentiate {#fc-optiver-dice-delight-s3}

$$
\frac{d}{dx}P(7)=2\left[-\frac16+2\left(\frac15-x\right)-\left(\frac1{10}+2x\right)\right]=2\left[\frac2{15}-4x\right].
$$

The second derivative is $$-8<0$$, so the quadratic has a maximum where the derivative is zero:

$$
x=\boxed{\frac1{30}}.
$$

This lies inside $$\left[-\frac1{20},\frac15\right]$$.

#### 4. Compute the maximum {#fc-optiver-dice-delight-s4}

At $$x=\frac1{30}$$ the faces have probabilities $$\frac16,\frac16,\frac16,\frac16,\frac16,\frac16$$, a fair die, and

$$
P(7)=\frac16\approx16.67\%,
$$

compared with $$\frac{73}{450}\approx16.22\%$$ at $$x=0$$.

#### 5. Interpret the result {#fc-optiver-dice-delight-s5}

The optimum makes the die fair. For a total of 7, each pair $$(k,7-k)$$ contributes $$p_kp_{7-k}$$, and with faces 2, 3 and 4 tied together by $$x$$, the products are balanced best when the probabilities are equal.

</div>
</div>


<div class="fc-card" id="optiver-dice-delight-value" data-title="Dice Delight Value" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 20</span><span class="fc-title">Dice Delight Value</span></div>
<div class="fc-question" markdown="1">

You are paid the value shown on a fair six-sided die, and you decide after each roll whether to keep it. Answer each of the following:

1. You may reroll once, but then you must keep the second result. What is the game worth?
2. You may reroll up to twice: after the first or second roll you may stop, and the third roll, if taken, must be kept. What is the game worth?
3. You roll a fair 8-sided die once. You may keep it or roll a fair 12-sided die once and keep that instead. What is your expected payout under the best strategy?

Assume rolls are independent and the game’s worth is its expected payout under optimal play.

A related Jane Street note, Dicey Decisions, solves part 1 and a 100-sided variant.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Work backward:** The last roll must be kept, so its value is the plain average of the die.
2. **One step earlier:** Keep a result only if it beats the value of continuing. Average over the six outcomes to get the value of that stage.
3. **Two rerolls:** Repeat the same step once more with the new continuation value.
4. **Two different dice:** Compare each 8-sided result with the average of a 12-sided die.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Rule | Value |
|---|---|---:|
| 1. One optional reroll | keep 4 or more | $$\frac{17}4=4.25$$ |
| 2. Two optional rerolls | keep 5 or more on the first roll | $$\frac{14}3\approx4.67$$ |
| 3. 8-sided, then optional 12-sided | keep 7 or 8 | $$\frac{27}4=6.75$$ |

#### 1. Value the last roll {#fc-optiver-dice-delight-value-s1}

A roll you must keep is worth its average, $$\frac{1+\cdots+6}6=3.5$$.

#### 2. Solve part 1 {#fc-optiver-dice-delight-value-s2}

With one reroll left, keep a first roll above 3.5, that is 4, 5 or 6:

$$
V_1=\frac{4+5+6}6+\frac36\times3.5=2.5+1.75=\boxed{\frac{17}4}.
$$

#### 3. Solve part 2 {#fc-optiver-dice-delight-value-s3}

With two rerolls left, continuing is worth $$V_1=4.25$$. Keep the first roll only if it is 5 or 6:

$$
V_2=\frac{5+6}6+\frac46\times\frac{17}4=\frac{11}6+\frac{17}6=\boxed{\frac{14}3\approx4.67}.
$$

#### 4. Solve part 3 {#fc-optiver-dice-delight-value-s4}

A 12-sided die averages $$\frac{13}2=6.5$$. Keep the 8-sided result if it is 7 or 8:

$$
V=\frac{7+8}8+\frac68\times6.5=\frac{15}8+\frac{39}8=\boxed{\frac{27}4=6.75}.
$$

#### 5. Interpret the result {#fc-optiver-dice-delight-value-s5}

Each extra option raises the value but by less each time: 3.5, then 4.25, then 4.67. The keeping threshold also rises, because the option to continue becomes more valuable. Part 3 shows the same rule with different dice: the second die is better on average, so you switch unless the first roll is already high.

</div>
</div>


<div class="fc-card" id="optiver-dice-duality" data-title="Dice Duality" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 21</span><span class="fc-title">Dice Duality</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. Emma has two six-sided dice numbered 1 to 6. One is fair; the other is weighted so that each face’s probability is proportional to its number. She rolls both. What is the probability that the total is odd?
2. Abdelrahman tosses 2 fair coins, and for each head he rolls a fair six-sided die. What is the probability that the total of the dice rolled is odd?

Assume all coins and dice are independent. In part 2, if no die is rolled, the total is 0, which is even.

A related Jane Street note, Coin Flip Paradox, shows why one fair component makes the parity a fair coin flip.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Two dice:** The total is odd exactly when the two dice have different parities. Condition on the weighted die’s parity.
2. **Two dice:** What is the chance that the fair die is even?
3. **Coins and dice:** Condition on the number of heads, 0, 1 or 2. For each case, what is the chance that the total is odd?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Fair die plus weighted die | $$\frac12$$ |
| 2. Dice rolled for each head | $$\frac38$$ |

#### 1. Use the fair die in part 1 {#fc-optiver-dice-duality-s1}

Whatever the weighted die shows, the total is odd exactly when the fair die has the opposite parity. The fair die is odd or even with probability $$\frac12$$ each, independently of the weighted die. So

$$
P(\text{odd total})=\boxed{\frac12}.
$$

The weighting does not matter.

#### 2. Condition on heads in part 2 {#fc-optiver-dice-duality-s2}

The number of heads is 0, 1 or 2 with probabilities $$\frac14$$, $$\frac12$$, $$\frac14$$:

- **No heads:** no dice, total 0, which is even.
- **One head:** one fair die, odd with probability $$\frac12$$.
- **Two heads:** two fair dice, whose total is odd with probability $$\frac12$$, by the argument of Step 1.

#### 3. Calculate part 2 {#fc-optiver-dice-duality-s3}

$$
P(\text{odd total})=\frac14\times0+\frac12\times\frac12+\frac14\times\frac12=\boxed{\frac38}.
$$

#### 4. Interpret the result {#fc-optiver-dice-duality-s4}

Once at least one fair die is rolled, the parity of the total is a fair coin flip, whatever else is added. The only way to lose that symmetry is to roll no dice at all, which in part 2 happens a quarter of the time and always gives an even total. That pulls the answer from $$\frac12$$ down to $$\frac38$$.

</div>
</div>


<div class="fc-card" id="optiver-dice-duel" data-title="Dice Duel" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 22</span><span class="fc-title">Dice Duel</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. Dave and Buster each roll a fair six-sided die at the same time. Buster wins if the dice are equal. Dave wins if Buster’s die is strictly greater. If Dave’s die is strictly greater, they roll again. What is the probability that Buster wins?
2. A red and a blue fair 10-sided die, numbered 1 to 10, are rolled together repeatedly. The game ends when they show the same number. On any roll where the blue die is at least 3 more than the red die, you earn 1 and the game continues. Every other roll earns nothing. What are your expected total earnings?

Assume all rolls are independent.

A related Jane Street note, Even Odd Duel, conditions on the roll that ends the game in the same way.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Duel:** Count the outcomes for each result among the 36. Rerolls only delay the decision.
2. **Duel:** Given that a roll is decisive, what is the chance that it is a tie?
3. **Earnings:** Count the pairs with blue at least 3 above red, and the pairs that end the game.
4. **Earnings:** On average, how many earning rolls happen for each game-ending roll?

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Buster wins | $$\frac27\approx28.57\%$$ |
| 2. Expected earnings | $$\frac{14}5=2.8$$ |

#### 1. Classify the duel outcomes {#fc-optiver-dice-duel-s1}

Of the 36 outcomes: 6 are ties (Buster wins), 15 have Buster’s die greater (Dave wins), and 15 have Dave’s die greater (reroll).

#### 2. Solve part 1 {#fc-optiver-dice-duel-s2}

Rerolls change nothing, so only the decisive outcomes matter:

$$
P(\text{Buster wins})=\frac{6}{6+15}=\boxed{\frac27}.
$$

#### 3. Count the earning rolls in part 2 {#fc-optiver-dice-duel-s3}

Blue exceeds red by exactly $$d$$ in $$10-d$$ pairs. For $$d=3,\ldots,9$$:

$$
7+6+5+4+3+2+1=28
$$

of the 100 pairs earn 1. Ties, which end the game, are 10 of the 100 pairs.

#### 4. Solve part 2 {#fc-optiver-dice-duel-s4}

Each roll ends the game with probability $$\frac1{10}$$, so the number of rolls $$N$$ has mean 10. Every roll, including the last, earns with probability $$\frac{28}{100}$$ (the last roll is a tie, so it earns 0 automatically). By Wald’s identity,

$$
\mathbb E[\text{earnings}]=\mathbb E[N]\times\frac{28}{100}=\boxed{\frac{14}5=2.8}.
$$

Equivalently, the earnings are the count of earning rolls before the first tie, with ratio $$\frac{28}{10}$$ of earning outcomes to ending outcomes.

#### 5. Interpret the result {#fc-optiver-dice-duel-s5}

Both parts use the same idea: in a sequence of independent rolls, only the relative frequencies of the outcomes that matter count. Buster’s 6 winning outcomes face Dave’s 15, and the 28 earning outcomes are counted against the 10 ending ones.

</div>
</div>


<div class="fc-card" id="optiver-dice-duel-balance" data-title="Dice Duel Balance" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 23</span><span class="fc-title">Dice Duel Balance</span></div>
<div class="fc-question" markdown="1">

Alice rolls $$m$$ fair six-sided dice and Bob rolls $$n$$ fair eight-sided dice. Let $$S_m$$ be Alice’s total and $$T_n$$ Bob’s total. Find the product $$m^*n^*$$, where $$m^*$$ and $$n^*$$ are the smallest positive whole numbers such that $$P(S_{m^*}<T_{n^*})=P(S_{m^*}>T_{n^*})$$.

Assume all dice are independent, with faces numbered from 1.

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

#### 1. Find the centers of symmetry {#fc-optiver-dice-duel-balance-s1}

A fair die numbered 1 to $$k$$ is symmetric about $$\frac{k+1}2$$, and so is a sum of such dice about the sum of the centers. So $$S_m$$ is symmetric about $$3.5m$$ and $$T_n$$ about $$4.5n$$, and $$D=T_n-S_m$$ is symmetric about

$$
c=4.5n-3.5m.
$$

#### 2. Equal means give equal probabilities {#fc-optiver-dice-duel-balance-s2}

If $$c=0$$, $$D$$ and $$-D$$ have the same distribution, so $$P(D>0)=P(D<0)$$, which is exactly the required condition.

#### 3. Unequal means break the tie {#fc-optiver-dice-duel-balance-s3}

If $$c>0$$, symmetry about $$c$$ gives $$P(D<0)=P(D>2c)$$. The event $$D>2c$$ is strictly smaller than $$D>0$$, because $$D$$ takes every integer value between its minimum and maximum, including values in $$(0,2c]$$. So $$P(D<0)<P(D>0)$$. The case $$c<0$$ is the mirror image. So the condition holds exactly when $$c=0$$.

#### 4. Solve for the smallest dice counts {#fc-optiver-dice-duel-balance-s4}

$$
4.5n=3.5m\quad\Longleftrightarrow\quad9n=7m.
$$

Since 7 and 9 share no factor, the smallest solution is $$m^*=9$$ and $$n^*=7$$, so

$$
m^*n^*=\boxed{63}.
$$

An exact computation over all $$m\le9$$ and $$n\le7$$ confirms that $$(9,7)$$ is the only pair in that range with equal probabilities.

#### 5. Interpret the result {#fc-optiver-dice-duel-balance-s5}

The condition sounds like a delicate balance between two complicated distributions, but symmetry reduces it to equal expected totals: 9 six-sided dice and 7 eight-sided dice both average 31.5.

</div>
</div>


<div class="fc-card" id="optiver-dice-option-puzzle" data-title="Dice Option Puzzle" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 24</span><span class="fc-title">Dice Option Puzzle</span></div>
<div class="fc-question" markdown="1">

The underlying is the product $$P$$ of two fair six-sided dice. Answer each of the following:

1. What is the fair value of a put option with strike 4?
2. You make a market 2 units wide around the fair value of the call option with strike 19. What is the sum of your bid and ask? (For example, a market of 5 @ 7 gives 12.)
3. A fair 12-sided die shows the numbers 1 through 12. What is the fair value of a call option with strike 12 on the number rolled?

Assume a call with strike $$K$$ pays $$\max(P-K,0)$$, a put pays $$\max(K-P,0)$$, and fair value means expected payoff. In part 3 the source lists the faces as “1, 3, …, 12”, read here as 1 through 12.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Put, strike 4 | $$\frac14=0.25$$ |
| 2. Bid + ask for the 19 call | $$\frac{19}6\approx3.17$$ |
| 3. 12-sided die, call strike 12 | $$0$$ |

#### 1. Value the put {#fc-optiver-dice-option-puzzle-s1}

The product is below 4 only for:

| Product | Outcomes | Payoff each | Total |
|---:|---:|---:|---:|
| 1 | 1 | 3 | 3 |
| 2 | 2 | 2 | 4 |
| 3 | 2 | 1 | 2 |

$$
\text{Put}(4)=\frac{9}{36}=\boxed{\frac14}.
$$

#### 2. Value the 19 call {#fc-optiver-dice-option-puzzle-s2}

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

#### 3. Make the market {#fc-optiver-dice-option-puzzle-s3}

A 2-unit-wide market centered on $$\frac{19}{12}$$ is about $$0.58$$ @ $$2.58$$. The sum of bid and ask is twice the fair value:

$$
2\times\frac{19}{12}=\boxed{\frac{19}6\approx3.17}.
$$

#### 4. Value the 12-sided call {#fc-optiver-dice-option-puzzle-s4}

The die never exceeds 12, so a call with strike 12 never pays:

$$
\text{Call}(12)=\boxed{0}.
$$

If the option were a put instead, it would be worth $$12-6.5=5.5$$.

#### 5. Interpret the result {#fc-optiver-dice-option-puzzle-s5}

Option values on a discrete underlying are just expected payoffs over the outcomes in the money. Deep out-of-the-money options, such as the 4 put and the 19 call on a product averaging 12.25, are cheap because only a few outcomes pay.

</div>
</div>


<div class="fc-card" id="optiver-dice-strategy-quest" data-title="Dice Strategy Quest" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 25</span><span class="fc-title">Dice Strategy Quest</span></div>
<div class="fc-question" markdown="1">

A fair 20-sided die starts showing 1, and you have 100 moves. Each move is either **roll**, which replaces the top face with a uniform random number from 1 to 20, or **take**, which adds the top face to your score without changing it. Commit to a threshold $$n$$ from 1 to 20: keep rolling until the die shows at least $$n$$. The move that first reaches the threshold counts as both a roll and a take, and every remaining move takes the same value. So if the threshold is reached on roll $$R$$, you score that value $$101-R$$ times. Which threshold maximizes the expected total score, and what is that score?

Assume rolls are independent, and if the threshold is never reached within 100 moves, the score is 0.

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

#### 1. Describe one block of rolling {#fc-optiver-dice-strategy-quest-s1}

With threshold $$n$$, a roll reaches it with probability $$p=\frac{21-n}{20}$$. The value reached is uniform on $$n,\ldots,20$$, so

$$
\mathbb E[V]=\frac{n+20}2.
$$

$$R$$ is geometric with success probability $$p$$, independent of $$V$$.

#### 2. Compute the expected number of takes {#fc-optiver-dice-strategy-quest-s2}

$$(101-R)^+=\sum_{m=1}^{100}1\{R\le m\}$$, so with $$q=1-p$$,

$$
\mathbb E[(101-R)^+]=\sum_{m=1}^{100}(1-q^m)=100-\frac q{1-q}\left(1-q^{100}\right).
$$

#### 3. Compare thresholds {#fc-optiver-dice-strategy-quest-s3}

The factor $$q^{100}$$ is negligible for these thresholds. The expected score is about $$\mathbb E[V]\left(100-\frac qp\right)$$:

| $$n$$ | $$\mathbb E[V]$$ | $$\frac qp$$ | Expected score |
|---:|---:|---:|---:|
| 16 | 18 | 3 | 1746 |
| 17 | 18.5 | 4 | 1776 |
| 18 | 19 | $$\frac{17}3$$ | 1792.33 |
| 19 | 19.5 | 9 | 1774.5 |
| 20 | 20 | 19 | 1620 |

#### 4. State the answer {#fc-optiver-dice-strategy-quest-s4}

The best threshold is $$n=18$$, with expected score

$$
19\left[100-\frac{17}3\left(1-\left(\tfrac{17}{20}\right)^{100}\right)\right]\approx\boxed{1792.33}.
$$

#### 5. Interpret the result {#fc-optiver-dice-strategy-quest-s5}

Each extra roll spent searching costs one take of the final value, roughly 19 points. Raising the threshold from 18 to 19 improves the average value by only 0.5 per take but costs about 3.3 extra rolls on average, which is not worth it. The best threshold balances a higher value per take against fewer takes.

</div>
</div>


<div class="fc-card" id="optiver-dicey-multiples" data-title="Dicey Multiples" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 26</span><span class="fc-title">Dicey Multiples</span></div>
<div class="fc-question" markdown="1">

Two fair six-sided dice are rolled. What is the probability that the product of the two numbers is a multiple of 6?

Assume the dice are independent, so all 36 ordered outcomes are equally likely.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Count products without a factor 2 {#fc-optiver-dicey-multiples-s1}

The product is odd exactly when both dice are odd: $$3\times3=9$$ outcomes.

#### 2. Count products without a factor 3 {#fc-optiver-dicey-multiples-s2}

Neither die may be 3 or 6, so both come from $$\{1,2,4,5\}$$: $$4\times4=16$$ outcomes.

#### 3. Count products without either factor {#fc-optiver-dicey-multiples-s3}

Both dice from $$\{1,5\}$$: $$2\times2=4$$ outcomes.

#### 4. Apply inclusion-exclusion {#fc-optiver-dicey-multiples-s4}

The outcomes missing a factor 2 or a factor 3 number $$9+16-4=21$$. So the multiples of 6 number $$36-21=15$$:

$$
P(\text{multiple of }6)=\frac{15}{36}=\boxed{\frac5{12}\approx41.67\%}.
$$

#### 5. Interpret the result {#fc-optiver-dicey-multiples-s5}

The answer also equals $$P(\text{factor }2)\times P(\text{factor }3)=\frac34\times\frac59=\frac5{12}$$. This is not a coincidence: for a fair die, a face’s remainder mod 2 and its remainder mod 3 are independent, since the six faces 1 to 6 cover every combination of the two remainders exactly once. So “the product is even” and “the product is a multiple of 3” are independent events.

</div>
</div>


<div class="fc-card" id="optiver-die-dilemma" data-title="Die Dilemma" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 27</span><span class="fc-title">Die Dilemma</span></div>
<div class="fc-question" markdown="1">

You roll a fair six-sided die. If it shows 6, the game ends and you get nothing. Otherwise you may stop and take the value $$k$$ of that roll, or roll again under the same rules. What is your expected gain under the best strategy?

Assume rolls are independent and you may continue as many times as you like.

A related Jane Street note, Lucky Streak Gamble, has the same risk of losing everything to a 6, but accumulates a total.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Let $$V$$ be the value of the game before a roll. After rolling $$k\in\{1,\ldots,5\}$$, you choose the better of $$k$$ and $$V$$.
2. Write an equation for $$V$$ that averages over the six outcomes, with a 6 contributing 0.
3. Guess which values you should keep, solve the equation, and check that the guess is consistent.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Write the optimality equation {#fc-optiver-die-dilemma-s1}

The game looks the same before every roll, so it has a single value $$V$$. After rolling $$k\le5$$ you take $$\max(k,V)$$, and a 6 gives 0:

$$
V=\frac16\sum_{k=1}^5\max(k,V).
$$

#### 2. Guess a stopping set {#fc-optiver-die-dilemma-s2}

Suppose you keep 4 or 5 and roll again on 1, 2 or 3:

$$
V=\frac{4+5}6+\frac36V\quad\Longrightarrow\quad\frac12V=\frac32\quad\Longrightarrow\quad V=3.
$$

#### 3. Check consistency {#fc-optiver-die-dilemma-s3}

With $$V=3$$, rolls of 1 and 2 are worth less than continuing, rolls of 4 and 5 are worth more, and a roll of 3 is exactly as good as continuing. Keeping 3 instead gives $$V=\frac{3+4+5}6+\frac26V$$, which also solves to $$V=3$$. So the guess is consistent, and

$$
\mathbb E[\text{gain}]=\boxed{3},
$$

with the rule: keep any roll of 3 or more, and roll again on 1 or 2.

#### 4. Interpret the result {#fc-optiver-die-dilemma-s4}

The value of the game, 3, is also the threshold for keeping: you keep a roll exactly when it is at least what the game is worth. The constant risk of a 6 keeps the value well below the 5 you could get by waiting for the top non-losing face.

</div>
</div>


<div class="fc-card" id="optiver-double-trouble-dice" data-title="Double Trouble Dice" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 28</span><span class="fc-title">Double Trouble Dice</span></div>
<div class="fc-question" markdown="1">

You roll a fair six-sided die. You may keep the roll and win its value in dollars, or roll again. If you roll again and the two rolls total at least 7, you lose an amount equal to your first roll; if the total is less than 7, you win the total of both rolls. Under the best strategy, what is the expected payout?

Assume rolls are independent and the decision is made after seeing the first roll.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Value of rolling again {#fc-optiver-double-trouble-dice-s1}

Given a first roll $$x$$, a second roll $$y\le6-x$$ pays $$x+y$$, and $$y\ge7-x$$ costs $$x$$. There are $$x$$ losing values of $$y$$, so

$$
R(x)=\frac16\left[\sum_{y=1}^{6-x}(x+y)-x\cdot x\right].
$$

#### 2. Compare with keeping {#fc-optiver-double-trouble-dice-s2}

| $$x$$ | Keep | Roll again $$R(x)$$ | Best |
|---:|---:|---:|---|
| 1 | 1 | $$\frac{20-1}6=\frac{19}6\approx3.17$$ | roll |
| 2 | 2 | $$\frac{18-4}6=\frac73\approx2.33$$ | roll |
| 3 | 3 | $$\frac{15-9}6=1$$ | keep |
| 4 | 4 | $$\frac{11-16}6<0$$ | keep |
| 5 | 5 | $$\frac{6-25}6<0$$ | keep |
| 6 | 6 | $$-6$$ | keep |

#### 3. Calculate the expected payout {#fc-optiver-double-trouble-dice-s3}

$$
\mathbb E=\frac16\left(\frac{19}6+\frac73+3+4+5+6\right)=\frac16\times\frac{141}6=\boxed{\frac{47}{12}\approx3.92}.
$$

#### 4. Interpret the result {#fc-optiver-double-trouble-dice-s4}

Rolling again is only worth it on a 1 or 2. A higher first roll both raises what you would give up and makes busting more likely, because more second rolls push the total to 7 or above. The option adds about 0.42 to the plain value of 3.5.

</div>
</div>


<div class="fc-card" id="optiver-egg-drop-challenge" data-title="Egg Drop Challenge" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 29</span><span class="fc-title">Egg Drop Challenge</span></div>
<div class="fc-question" markdown="1">

You have two identical eggs and a building with 100 floors. You want to find the highest floor from which an egg can be dropped without breaking. What is the smallest number of drops that guarantees finding it in the worst case?

Assume an egg that survives can be reused, a broken egg cannot, the critical floor could be any of the floors (or none), and the eggs behave identically.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. One egg left {#fc-optiver-egg-drop-challenge-s1}

With one egg, you must test floors one by one from the lowest untested floor upward, because a break ends your testing.

#### 2. Count what d drops can cover {#fc-optiver-egg-drop-challenge-s2}

Let $$f(d)$$ be the most floors that $$d$$ drops with two eggs can handle. Drop the first egg from floor $$d$$. If it breaks, the second egg checks floors 1 to $$d-1$$ in the remaining $$d-1$$ drops. If it survives, you have $$d-1$$ drops and two eggs for the floors above. So

$$
f(d)=d+f(d-1),\qquad f(d)=1+2+\cdots+d=\frac{d(d+1)}2.
$$

#### 3. Find the smallest d {#fc-optiver-egg-drop-challenge-s3}

We need $$\frac{d(d+1)}2\ge100$$. Since $$\frac{13\times14}2=91<100$$ and $$\frac{14\times15}2=105\ge100$$,

$$
\boxed{14\text{ drops}}.
$$

#### 4. Give the strategy {#fc-optiver-egg-drop-challenge-s4}

Drop the first egg from floors 14, 27, 39, 50, 60, 69, 77, 84, 90, 95, 99, 100, reducing the step by one each time. If it breaks, test the floors in the last gap one by one with the second egg. Every path uses at most 14 drops.

#### 5. Why equal steps are worse {#fc-optiver-egg-drop-challenge-s5}

Dropping every 10 floors seems natural, but it can take 10 drops for the first egg plus 9 for the second, 19 in total. Shrinking the steps balances the worst cases: each extra drop of the first egg is paid for by one fewer floor to check with the second.

</div>
</div>


<div class="fc-card" id="optiver-equitable-odds-challenge" data-title="Equitable Odds Challenge" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 30</span><span class="fc-title">Equitable Odds Challenge</span></div>
<div class="fc-question" markdown="1">

You can bet on a football match. Team Alpha pays odds of 2:1, so a winning stake of 1 returns 3 (a net gain of 2). Team Beta pays 3:1 and a draw pays 10:1. Let $$A$$, $$B$$ and $$C$$ be the smallest whole-dollar stakes on Alpha, Beta and the draw that give the same profit whatever the result. What is that profit? If betting is unwise, the answer is 0.

Assume you may bet on all three outcomes at once, and returns include the stake.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Equalize the returns {#fc-optiver-equitable-odds-challenge-s1}

The profit is the return minus the total stake $$A+B+C$$. It is the same for every outcome exactly when the returns are equal:

$$
3A=4B=11C.
$$

#### 2. Find the smallest whole stakes {#fc-optiver-equitable-odds-challenge-s2}

The common return must be a multiple of $$3$$, $$4$$ and $$11$$, so the smallest is $$\operatorname{lcm}(3,4,11)=132$$:

$$
A=44,\qquad B=33,\qquad C=12.
$$

#### 3. Calculate the profit {#fc-optiver-equitable-odds-challenge-s3}

The total stake is $$44+33+12=89$$, and every outcome returns 132:

$$
\text{profit}=132-89=\boxed{43}.
$$

#### 4. Check with implied probabilities {#fc-optiver-equitable-odds-challenge-s4}

Odds returning $$r$$ per unit imply a probability of $$\frac1r$$. Here

$$
\frac13+\frac14+\frac1{11}=\frac{44+33+12}{132}=\frac{89}{132}<1.
$$

A sum below 1 means the odds are too generous overall, and spreading stakes in proportion to these implied probabilities locks in a profit. This is an **arbitrage**.

#### 5. Interpret the result {#fc-optiver-equitable-odds-challenge-s5}

Bookmakers normally set odds whose implied probabilities add to more than 1, their margin. When they add to less than 1, betting on every outcome in the right proportions is risk-free, and the guaranteed return on the 89 staked is about 48%.

</div>
</div>


<div class="fc-card" id="optiver-even-quest-rolls" data-title="Even Quest Rolls" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 31</span><span class="fc-title">Even Quest Rolls</span></div>
<div class="fc-question" markdown="1">

You roll a fair six-sided die until you get a 6. Given that every roll was even, what is the expected number of rolls, including the 6?

Assume rolls are independent.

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

#### 1. Restate the condition {#fc-optiver-even-quest-rolls-s1}

Let $$T$$ be the first roll showing 1, 3, 5 or 6. Every roll before $$T$$ is a 2 or a 4. All rolls are even and the game ends at a 6 exactly when the roll at time $$T$$ is a 6. In that case the game lasts exactly $$T$$ rolls.

#### 2. Find the distribution of T {#fc-optiver-even-quest-rolls-s2}

Each roll is in $$\{1,3,5,6\}$$ with probability $$\frac46=\frac23$$, so $$T$$ is geometric with mean $$\frac32$$.

#### 3. Use independence {#fc-optiver-even-quest-rolls-s3}

Given that a roll is in $$\{1,3,5,6\}$$, it is a 6 with probability $$\frac14$$, whatever the time $$T$$. So the event “the roll at $$T$$ is a 6” is independent of $$T$$, and conditioning on it does not change $$T$$’s distribution:

$$
\mathbb E[\text{rolls}\mid\text{all even}]=\mathbb E[T]=\boxed{\frac32}.
$$

A simulation with 300,000 games gives about 1.497.

#### 4. Why the answer is not 3 {#fc-optiver-even-quest-rolls-s4}

The tempting argument says: given all rolls are even, each roll is 2, 4 or 6 with equal probability, so the wait for a 6 is geometric with mean 3. That conditions each roll separately, but the condition is on the whole sequence. Long sequences have many chances to show an odd number, so conditioning on “all even” heavily favors short games. Rolling a 6 quickly is the most likely way to avoid odd numbers.

</div>
</div>


<div class="fc-card" id="optiver-fraction-fibbing" data-title="Fraction Fibbing" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 32</span><span class="fc-title">Fraction Fibbing</span></div>
<div class="fc-question" markdown="1">

Find the next term in each sequence:

1. $$\frac11,\ \frac12,\ \frac13,\ \frac15,\ \frac18,\ \ldots$$
2. $$\frac35,\ \frac1{10},\ \frac{23}{30},\ \frac1{60},\ \frac{49}{60},\ -\frac1{60},\ \ldots$$
3. $$1,\ 4,\ 9,\ 16,\ 25,\ \ldots$$

Assume each sequence follows the simplest rule that fits all the given terms.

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

#### 1. Solve part 1 {#fc-optiver-fraction-fibbing-s1}

The denominators $$1,2,3,5,8$$ are Fibonacci numbers: each is the sum of the two before. The next is $$5+8=13$$:

$$
\boxed{\frac1{13}}.
$$

#### 2. Find the differences in part 2 {#fc-optiver-fraction-fibbing-s2}

$$
\begin{aligned}
\frac1{10}-\frac35&=-\frac12, &\frac{23}{30}-\frac1{10}&=\frac23, &\frac1{60}-\frac{23}{30}&=-\frac34,\\[4pt]
\frac{49}{60}-\frac1{60}&=\frac45, &-\frac1{60}-\frac{49}{60}&=-\frac56.
\end{aligned}
$$

The differences are $$\pm\frac{k}{k+1}$$ with alternating signs.

#### 3. Solve part 2 {#fc-optiver-fraction-fibbing-s3}

The next difference is $$+\frac67$$:

$$
-\frac1{60}+\frac67=\frac{-7+360}{420}=\boxed{\frac{353}{420}}.
$$

#### 4. Solve part 3 {#fc-optiver-fraction-fibbing-s4}

The terms are the squares $$1^2,2^2,\ldots,5^2$$, so the next is

$$
6^2=\boxed{36}.
$$

#### 5. Interpret the result {#fc-optiver-fraction-fibbing-s5}

Sequence questions reward checking a few standard transformations: the denominators or numerators alone, the differences, and familiar families such as squares and Fibonacci numbers. Part 2 looks irregular until you take differences, which reveal a clean pattern.

</div>
</div>


<div class="fc-card" id="optiver-last-roll-roulette" data-title="Last Roll Roulette" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 33</span><span class="fc-title">Last Roll Roulette</span></div>
<div class="fc-question" markdown="1">

A fair six-sided die is rolled repeatedly until the running total reaches or exceeds 1000. Which number is most likely to be the final roll?

Assume rolls are independent.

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

#### 1. Where the final roll starts {#fc-optiver-last-roll-roulette-s1}

The final roll is $$k$$ exactly when the running total is at some $$s$$ with $$1000-k\le s\le999$$ and the next roll is $$k$$. So there are $$k$$ possible starting totals for a final roll of $$k$$.

#### 2. How often a total is visited {#fc-optiver-last-roll-roulette-s2}

The running total moves forward by 3.5 on average per roll, so far from the start each particular value is hit with probability close to $$\frac1{3.5}=\frac27$$.

#### 3. Combine {#fc-optiver-last-roll-roulette-s3}

Each of the $$k$$ starting totals is visited with probability about $$\frac27$$, and then the roll is $$k$$ with probability $$\frac16$$:

$$
P(\text{final roll}=k)\approx k\times\frac27\times\frac16=\frac k{21}.
$$

So the probabilities are about $$\frac1{21},\frac2{21},\ldots,\frac6{21}$$, and the most likely final roll is

$$
\boxed{6},
$$

with probability about $$\frac27\approx28.6\%$$. An exact computation over all totals up to 1000 gives the same values to four decimal places.

#### 4. Interpret the result {#fc-optiver-last-roll-roulette-s4}

This is the inspection paradox: the roll that crosses the line is more likely to be a big one, because big rolls cover more ground and so have more ways to cross. Each face is equally likely on an ordinary roll, but not on the roll that ends the game.

</div>
</div>


<div class="fc-card" id="optiver-million-hunt-challenge" data-title="Million Hunt Challenge" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 34</span><span class="fc-title">Million Hunt Challenge</span></div>
<div class="fc-question" markdown="1">

On a game show, one of 3 doors hides a million and the other two are empty. You may spin a wheel twice. On each spin, independently, the wheel reveals the prize door with probability $$\frac35$$ and otherwise tells you nothing. If neither spin reveals the door, you guess at random. What is the probability that you find the million?

Assume a revealed door is always correct, and a random guess picks each door with probability $$\frac13$$.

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

#### 1. Probability of no reveal {#fc-optiver-million-hunt-challenge-s1}

Each spin fails to reveal the door with probability $$\frac25$$, independently:

$$
P(\text{no reveal})=\left(\frac25\right)^2=\frac4{25}.
$$

#### 2. Combine the cases {#fc-optiver-million-hunt-challenge-s2}

$$
P(\text{win})=\left(1-\frac4{25}\right)\times1+\frac4{25}\times\frac13=\frac{21}{25}+\frac4{75}=\boxed{\frac{67}{75}\approx89.33\%}.
$$

#### 3. Interpret the result {#fc-optiver-million-hunt-challenge-s3}

The two spins do most of the work: they reveal the door 84% of the time. The random guess only adds a third of the remaining 16%, about 5 percentage points.

</div>
</div>


<div class="fc-card" id="optiver-prime-roll-luck" data-title="Prime Roll Luck" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 35</span><span class="fc-title">Prime Roll Luck</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. A fair six-sided die is rolled 6 times. A roll is a success if it shows a prime number. What is the probability of exactly 3 successes?
2. Three fair six-sided dice are rolled. What is the probability that the product of the three numbers is prime?

Assume all rolls are independent, and recall that 1 is not prime.

A related Jane Street note, Coin Flip Quartet, uses the same binomial count.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. **Successes:** Which faces are prime? What is the probability of a success on one roll?
2. **Successes:** The number of successes is binomial. Count the ways to place 3 successes among 6 rolls.
3. **Product:** A product of whole numbers is prime only if one factor is prime and all the others equal 1. Count those outcomes.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Exactly 3 prime rolls in 6 | $$\frac5{16}=31.25\%$$ |
| 2. Product of three dice is prime | $$\frac1{24}\approx4.17\%$$ |

#### 1. Success probability {#fc-optiver-prime-roll-luck-s1}

The prime faces are 2, 3 and 5, so each roll succeeds with probability $$\frac36=\frac12$$.

#### 2. Solve part 1 {#fc-optiver-prime-roll-luck-s2}

The number of successes is binomial with $$n=6$$ and $$p=\frac12$$:

$$
P(3)=\binom63\left(\frac12\right)^6=\frac{20}{64}=\boxed{\frac5{16}}.
$$

#### 3. Characterize prime products {#fc-optiver-prime-roll-luck-s3}

If a product of positive whole numbers is prime, one factor must be that prime and the rest must be 1, since any factor above 1 would be a nontrivial divisor. So two dice show 1 and the third shows 2, 3 or 5.

#### 4. Solve part 2 {#fc-optiver-prime-roll-luck-s4}

Choose which die shows the prime (3 ways) and which prime it is (3 ways): 9 outcomes out of 216.

$$
P(\text{prime product})=\frac9{216}=\boxed{\frac1{24}}.
$$

#### 5. Interpret the result {#fc-optiver-prime-roll-luck-s5}

Part 1 is a coin-flip problem in disguise, since half the faces are prime. Part 2 is a reminder that a product is prime only in a very special situation; requiring the dice to be prime individually would be a very different question.

</div>
</div>


<div class="fc-card" id="optiver-regression-sum-magic" data-title="Regression Sum Magic" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 36</span><span class="fc-title">Regression Sum Magic</span></div>
<div class="fc-question" markdown="1">

Random variables $$X$$ and $$Y$$ have $$\mathbb E[X]=6$$, $$\operatorname{Var}(X)=2$$, $$\mathbb E[Y]=8$$, $$\operatorname{Var}(Y)=10$$ and $$\operatorname{Cov}(X,Y)=0$$. Fit the simple linear regression $$Y=aX+b$$ by least squares. Find $$a+b$$.

Assume the population (theoretical) least-squares line, which minimizes $$\mathbb E[(Y-aX-b)^2]$$.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Reminder: the least-squares line {#fc-optiver-regression-sum-magic-s1}

Minimizing $$\mathbb E[(Y-aX-b)^2]$$ gives

$$
\boxed{a=\frac{\operatorname{Cov}(X,Y)}{\operatorname{Var}(X)},\qquad b=\mathbb E[Y]-a\,\mathbb E[X]}.
$$

#### 2. Compute the slope {#fc-optiver-regression-sum-magic-s2}

$$
a=\frac02=0.
$$

#### 3. Compute the intercept {#fc-optiver-regression-sum-magic-s3}

$$
b=8-0\times6=8.
$$

#### 4. State the answer {#fc-optiver-regression-sum-magic-s4}

$$
a+b=\boxed{8}.
$$

#### 5. Interpret the result {#fc-optiver-regression-sum-magic-s5}

With zero covariance, $$X$$ carries no linear information about $$Y$$, so the best linear prediction of $$Y$$ is just its mean, 8. The variances of $$X$$ and $$Y$$ do not enter the answer at all; they are there to distract.

</div>
</div>


<div class="fc-card" id="optiver-roll-dollar-deeds" data-title="Roll Dollar Deeds" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 37</span><span class="fc-title">Roll Dollar Deeds</span></div>
<div class="fc-question" markdown="1">

Answer each of the following:

1. You roll a fair six-sided die and win its value in dollars. What should you pay to play so that the expected net result is zero?
2. Each card in a standard deck is worth its rank (A = 1, J = 11, Q = 12, K = 13), and hearts are worth double. What is the expected value of a randomly drawn card?
3. A stack has 35 cards labeled 1 through 35. Each card drawn pays 5 times its number. What is the expected reward for drawing 2 cards, with replacement?
4. A container holds one 100 bill, three 20 bills and four 10 bills. You draw 7 bills at random without replacement. What is the expected total value?

Assume all draws and rolls are uniformly random.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

| Part | Answer |
|---|---:|
| 1. Fair price of a die roll | $$3.5$$ |
| 2. Card with doubled hearts | $$8.75$$ |
| 3. Two cards from 35 | $$180$$ |
| 4. Seven of eight bills | $$175$$ |

#### 1. Reminder: linearity of expectation {#fc-optiver-roll-dollar-deeds-s1}

$$
\boxed{\mathbb E[X_1+\cdots+X_n]=\mathbb E[X_1]+\cdots+\mathbb E[X_n]},
$$

for any random variables, independent or not.

#### 2. Calculate part 1 {#fc-optiver-roll-dollar-deeds-s2}

The fair price is the expected payout:

$$
\frac{1+2+\cdots+6}6=\boxed{3.5}.
$$

#### 3. Calculate part 2 {#fc-optiver-roll-dollar-deeds-s3}

The rank is uniform on 1 to 13, with mean 7. A heart (probability $$\frac14$$) adds its rank again, so

$$
\mathbb E[\text{value}]=7+\frac14\times7=\boxed{8.75}.
$$

#### 4. Calculate part 3 {#fc-optiver-roll-dollar-deeds-s4}

Each draw pays 5 times a uniform number from 1 to 35, with mean $$5\times18=90$$. Two draws give

$$
2\times90=\boxed{180}.
$$

Linearity means the answer would be the same without replacement.

#### 5. Calculate part 4 {#fc-optiver-roll-dollar-deeds-s5}

The 8 bills total $$100+3\times20+4\times10=200$$. Drawing 7 of 8 leaves exactly one bill behind, and each bill is equally likely to be the one left. So each bill is taken with probability $$\frac78$$:

$$
\mathbb E[\text{total}]=\frac78\times200=\boxed{175}.
$$

#### 6. Interpret the result {#fc-optiver-roll-dollar-deeds-s6}

All four parts are linearity of expectation. The fair price of a game is its expected payout, and expected totals add up item by item, so there is no need to list the many possible combinations of cards or bills.

</div>
</div>


<div class="fc-card" id="optiver-shuffled-unions" data-title="Shuffled Unions" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 38</span><span class="fc-title">Shuffled Unions</span></div>
<div class="fc-question" markdown="1">

Nine married couples, 18 people in all, are split into 9 pairs uniformly at random. What is the expected number of married couples who end up paired together?

Assume every way of splitting the 18 people into 9 pairs is equally likely, and same-gender pairs are allowed.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Define an indicator for each couple that equals 1 if they are paired together.
2. For one particular couple, what is the probability that the wife’s partner is her husband?
3. Use linearity of expectation.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Use indicators {#fc-optiver-shuffled-unions-s1}

For couple $$i$$, let $$I_i=1$$ if they are paired together. The number of reunited couples is $$I_1+\cdots+I_9$$.

#### 2. Probability for one couple {#fc-optiver-shuffled-unions-s2}

By symmetry, one spouse’s partner is equally likely to be any of the other 17 people, so

$$
P(I_i=1)=\frac1{17}.
$$

#### 3. Apply linearity {#fc-optiver-shuffled-unions-s3}

$$
\mathbb E[\text{reunited couples}]=9\times\frac1{17}=\boxed{\frac9{17}\approx0.53}.
$$

#### 4. Interpret the result {#fc-optiver-shuffled-unions-s4}

Linearity works even though the indicators are dependent: if one couple is together, the others are slightly more likely to be together too. Allowing same-gender pairs is what makes each person’s partner uniform over all 17 others; restricting to mixed pairs would give $$9\times\frac19=1$$.

</div>
</div>


<div class="fc-card" id="optiver-square-lightbulb-game" data-title="Square Lightbulb Game" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 39</span><span class="fc-title">Square Lightbulb Game</span></div>
<div class="fc-question" markdown="1">

Four lightbulbs sit at the corners A, B, C, D of a square, and all start on. A player walks around the square clockwise, A to B to C to D to A, and so on, starting at A. On each step, if the bulb being left is on, the player toggles the bulb at the next corner; if it is off, nothing changes. After 4 steps the bulbs are A on, B off, C on, D off. What is the configuration after the 1000th step? Solve it by hand.

Assume step 1 moves from A to B.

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

#### 1. Rewrite the rule {#fc-optiver-square-lightbulb-game-s1}

With 1 for on and 0 for off, a step from corner $$X$$ to the next corner $$Y$$ does

$$
Y\leftarrow Y+X\pmod 2.
$$

If $$X=0$$ nothing changes, and if $$X=1$$ the bulb $$Y$$ flips.

#### 2. Work lap by lap {#fc-optiver-square-lightbulb-game-s2}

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

#### 3. Find the cycle {#fc-optiver-square-lightbulb-game-s3}

After 15 laps (60 steps) all bulbs are on again, so the pattern repeats every 15 laps.

#### 4. Reduce 1000 steps {#fc-optiver-square-lightbulb-game-s4}

1000 steps is exactly 250 laps, and $$250=16\times15+10$$. So the configuration after step 1000 equals the one after lap 10:

$$
\boxed{\text{A off, B off, C on, D off}}.
$$

#### 5. Interpret the result {#fc-optiver-square-lightbulb-game-s5}

Each lap is a linear map on the 16 possible configurations, working mod 2. It never reaches all-off from a nonzero state, and here it cycles through all 15 nonzero configurations before repeating. Finding the cycle reduces a 1000-step simulation to a 15-row table.

</div>
</div>


<div class="fc-card" id="optiver-target-tower-takedown" data-title="Target Tower Takedown" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 40</span><span class="fc-title">Target Tower Takedown</span></div>
<div class="fc-question" markdown="1">

An archer faces 4 columns of identical targets stacked vertically, with 2, 3, 3 and 4 targets. Each shot, the archer picks a column that still has targets and hits its lowest remaining target. In how many different orders can the archer hit all the targets?

Assume every shot hits, and orders differ in which column is chosen at each shot.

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

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Reduce to choosing columns {#fc-optiver-target-tower-takedown-s1}

Each column must be hit from the bottom up, so the order within a column is forced. A complete sequence is determined by the column chosen at each of the 12 shots.

#### 2. Count the arrangements {#fc-optiver-target-tower-takedown-s2}

Label the columns $$W$$, $$X$$, $$Y$$, $$Z$$. A sequence is an arrangement of the letters $$WWXXXYYYZZZZ$$: 2, 3, 3 and 4 copies. The number of distinct arrangements is the multinomial coefficient

$$
\frac{12!}{2!\,3!\,3!\,4!}=\frac{479001600}{2\times6\times6\times24}=\boxed{277200}.
$$

#### 3. Interpret the result {#fc-optiver-target-tower-takedown-s3}

Forced orders inside each column turn a sequencing problem into a counting-letters problem. The answer is the same as the number of ways to interleave four fixed sequences of lengths 2, 3, 3 and 4.

</div>
</div>


<div class="fc-card" id="optiver-tilted-coin-rivalry" data-title="Tilted Coin Rivalry" data-deck="optiver" data-deck-label="Optiver">
<div class="fc-head"><span class="fc-badge">Optiver 41</span><span class="fc-title">Tilted Coin Rivalry</span></div>
<div class="fc-question" markdown="1">

Annie and Bob take turns flipping their own biased coins, with Annie first. Annie’s coin shows heads with probability $$\frac13$$ and Bob’s with probability $$\frac25$$. The first person to flip heads wins. What is the probability that Annie wins?

Assume all flips are independent.

A related Jane Street note, Chamber Challenge, solves an alternating game the same way.

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

1. Consider one round: Annie flips, then Bob flips if needed. What is the probability that both miss?
2. If both miss, the game is back where it started.
3. Let $$p$$ be Annie’s winning probability. Write an equation for $$p$$ and solve it.

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

#### 1. Analyze one round {#fc-optiver-tilted-coin-rivalry-s1}

Annie wins immediately with probability $$\frac13$$. Both miss with probability

$$
\frac23\times\frac35=\frac25,
$$

and then the game restarts.

#### 2. Write the equation {#fc-optiver-tilted-coin-rivalry-s2}

$$
p=\frac13+\frac25p.
$$

#### 3. Solve {#fc-optiver-tilted-coin-rivalry-s3}

$$
\frac35p=\frac13\quad\Longrightarrow\quad p=\boxed{\frac59\approx55.56\%}.
$$

#### 4. Check by summing rounds {#fc-optiver-tilted-coin-rivalry-s4}

Annie wins in round $$r$$ with probability $$\left(\frac25\right)^{r-1}\frac13$$. Summing the geometric series gives $$\frac{1/3}{1-2/5}=\frac59$$.

#### 5. Interpret the result {#fc-optiver-tilted-coin-rivalry-s5}

Bob’s coin is better, $$\frac25$$ against $$\frac13$$, but going first is worth more here: Annie wins about 56% of games. Going first gives her a full turn before Bob has any chance.

</div>
</div>
