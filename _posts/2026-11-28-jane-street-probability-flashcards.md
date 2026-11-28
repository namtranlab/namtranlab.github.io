---
layout: distill
title: "Jane Street Probability Flashcards"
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
  var cards, select, counter, current = 0;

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
    current = (i + cards.length) % cards.length;
    cards.forEach(function (c, k) {
      if (k === current) { c.classList.add('active'); } else if (c.classList.contains('active')) { c.classList.remove('active'); resetCard(c); }
    });
    select.value = String(current);
    counter.textContent = (current + 1) + ' / ' + cards.length;
    if (history.replaceState) history.replaceState(null, '', '#' + cards[current].id);
  }

  document.addEventListener('DOMContentLoaded', function () {
    cards = Array.prototype.slice.call(document.querySelectorAll('.fc-card'));
    select = document.getElementById('fc-select');
    counter = document.getElementById('fc-counter');
    if (!cards.length) return;
    cards.forEach(function (card, k) {
      var opt = document.createElement('option');
      opt.value = String(k);
      opt.textContent = (k + 1) + '. ' + card.getAttribute('data-title');
      select.appendChild(opt);
      card.querySelector('.fc-hint-btn').addEventListener('click', function () { nextHint(card); });
      card.querySelector('.fc-sol-btn').addEventListener('click', function () { toggleSolution(card); });
      resetCard(card);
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
    var start = 0, hash = window.location.hash.slice(1);
    cards.forEach(function (c, k) { if (c.id === hash) start = k; });
    show(start);
  });
})();
</script>


<div class="fc-toolbar">
  <button type="button" class="fc-btn" id="fc-prev" aria-label="Previous question">&#8592; Prev</button>
  <select id="fc-select" aria-label="Choose a question"></select>
  <button type="button" class="fc-btn" id="fc-next" aria-label="Next question">Next &#8594;</button>
  <button type="button" class="fc-btn fc-primary" id="fc-random">Random</button>
  <span class="fc-counter" id="fc-counter"></span>
</div>

<p class="fc-keys">Keyboard: <kbd>&#8592;</kbd> <kbd>&#8594;</kbd> previous / next, <kbd>H</kbd> next hint, <kbd>S</kbd> solution, <kbd>R</kbd> random.</p>


<div class="fc-card" id="age-circle-riddle" data-title="Age Circle Riddle">
<div class="fc-head"><span class="fc-badge">Q1</span><span class="fc-title">Age Circle Riddle</span></div>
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


<div class="fc-card" id="alice-bob-coin-flips" data-title="Alice and Bob: Coin Flips">
<div class="fc-head"><span class="fc-badge">Q2</span><span class="fc-title">Alice and Bob: Coin Flips</span></div>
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


<div class="fc-card" id="bacterial-roulette" data-title="Bacterial Roulette">
<div class="fc-head"><span class="fc-badge">Q3</span><span class="fc-title">Bacterial Roulette</span></div>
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


<div class="fc-card" id="bearly-catching-five" data-title="Bearly Catching Five">
<div class="fc-head"><span class="fc-badge">Q4</span><span class="fc-title">Bearly Catching Five</span></div>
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


<div class="fc-card" id="biased-coin-puzzle" data-title="Biased Coin Puzzle">
<div class="fc-head"><span class="fc-badge">Q5</span><span class="fc-title">Biased Coin Puzzle</span></div>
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


<div class="fc-card" id="biased-flip-picks" data-title="Biased Flip Picks">
<div class="fc-head"><span class="fc-badge">Q6</span><span class="fc-title">Biased Flip Picks</span></div>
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


<div class="fc-card" id="binary-fifteen-quest" data-title="Binary Fifteen Quest">
<div class="fc-head"><span class="fc-badge">Q7</span><span class="fc-title">Binary Fifteen Quest</span></div>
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


<div class="fc-card" id="birthday-bonanza" data-title="Birthday Bonanza">
<div class="fc-head"><span class="fc-badge">Q8</span><span class="fc-title">Birthday Bonanza</span></div>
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


<div class="fc-card" id="blue-cube-mystery" data-title="Blue Cube Mystery">
<div class="fc-head"><span class="fc-badge">Q9</span><span class="fc-title">Blue Cube Mystery</span></div>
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


<div class="fc-card" id="bullet-logic-roulette" data-title="Bullet Logic Roulette">
<div class="fc-head"><span class="fc-badge">Q10</span><span class="fc-title">Bullet Logic Roulette</span></div>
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


<div class="fc-card" id="card-flip-gambit" data-title="Card Flip Gambit">
<div class="fc-head"><span class="fc-badge">Q11</span><span class="fc-title">Card Flip Gambit</span></div>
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


<div class="fc-card" id="card-flip-maximizer" data-title="Card Flip Maximizer">
<div class="fc-head"><span class="fc-badge">Q12</span><span class="fc-title">Card Flip Maximizer</span></div>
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


<div class="fc-card" id="card-gamble-value" data-title="Card Gamble Value">
<div class="fc-head"><span class="fc-badge">Q13</span><span class="fc-title">Card Gamble Value</span></div>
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


<div class="fc-card" id="chamber-challenge" data-title="Chamber Challenge">
<div class="fc-head"><span class="fc-badge">Q14</span><span class="fc-title">Chamber Challenge</span></div>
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


<div class="fc-card" id="classical-rabbit-hop" data-title="Classical Rabbit Hop">
<div class="fc-head"><span class="fc-badge">Q15</span><span class="fc-title">Classical Rabbit Hop</span></div>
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


<div class="fc-card" id="clockface-clash" data-title="Clockface Clash">
<div class="fc-head"><span class="fc-badge">Q16</span><span class="fc-title">Clockface Clash</span></div>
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


<div class="fc-card" id="clockhand-reunion" data-title="Clockhand Reunion">
<div class="fc-head"><span class="fc-badge">Q17</span><span class="fc-title">Clockhand Reunion</span></div>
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


<div class="fc-card" id="coin-clash" data-title="Coin Clash">
<div class="fc-head"><span class="fc-badge">Q18</span><span class="fc-title">Coin Clash</span></div>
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


<div class="fc-card" id="coin-flip-paradox" data-title="Coin Flip Paradox">
<div class="fc-head"><span class="fc-badge">Q19</span><span class="fc-title">Coin Flip Paradox</span></div>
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


<div class="fc-card" id="coin-flip-quartet" data-title="Coin Flip Quartet">
<div class="fc-head"><span class="fc-badge">Q20</span><span class="fc-title">Coin Flip Quartet</span></div>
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


<div class="fc-card" id="concert-mystery-math" data-title="Concert Mystery Math">
<div class="fc-head"><span class="fc-badge">Q21</span><span class="fc-title">Concert Mystery Math</span></div>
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


<div class="fc-card" id="counting-ones-challenge" data-title="Counting Ones Challenge">
<div class="fc-head"><span class="fc-badge">Q22</span><span class="fc-title">Counting Ones Challenge</span></div>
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


<div class="fc-card" id="crash-watch-probability" data-title="Crash Watch Probability">
<div class="fc-head"><span class="fc-badge">Q23</span><span class="fc-title">Crash Watch Probability</span></div>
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


<div class="fc-card" id="cubed-color-chance" data-title="Cubed Color Chance">
<div class="fc-head"><span class="fc-badge">Q24</span><span class="fc-title">Cubed Color Chance</span></div>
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


<div class="fc-card" id="dice-ascendancy-exploration" data-title="Dice Ascendancy Exploration">
<div class="fc-head"><span class="fc-badge">Q25</span><span class="fc-title">Dice Ascendancy Exploration</span></div>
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


<div class="fc-card" id="dice-completion-quest" data-title="Dice Completion Quest">
<div class="fc-head"><span class="fc-badge">Q26</span><span class="fc-title">Dice Completion Quest</span></div>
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


<div class="fc-card" id="dice-delta-dance" data-title="Dice Delta Dance">
<div class="fc-head"><span class="fc-badge">Q27</span><span class="fc-title">Dice Delta Dance</span></div>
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


<div class="fc-card" id="dice-dilemma-2" data-title="Dice Dilemma 2">
<div class="fc-head"><span class="fc-badge">Q28</span><span class="fc-title">Dice Dilemma 2</span></div>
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


<div class="fc-card" id="dice-duel-dilemma" data-title="Dice Duel Dilemma">
<div class="fc-head"><span class="fc-badge">Q29</span><span class="fc-title">Dice Duel Dilemma</span></div>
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


<div class="fc-card" id="dice-duel-dynamics" data-title="Dice Duel Dynamics">
<div class="fc-head"><span class="fc-badge">Q30</span><span class="fc-title">Dice Duel Dynamics</span></div>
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


<div class="fc-card" id="dice-fusion-fun" data-title="Dice Fusion Fun">
<div class="fc-head"><span class="fc-badge">Q31</span><span class="fc-title">Dice Fusion Fun</span></div>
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


<div class="fc-card" id="dice-redux-quandary" data-title="Dice Redux Quandary">
<div class="fc-head"><span class="fc-badge">Q32</span><span class="fc-title">Dice Redux Quandary</span></div>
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


<div class="fc-card" id="dice-triad-triumph" data-title="Dice Triad Triumph">
<div class="fc-head"><span class="fc-badge">Q33</span><span class="fc-title">Dice Triad Triumph</span></div>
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


<div class="fc-card" id="dicey-decisions" data-title="Dicey Decisions">
<div class="fc-head"><span class="fc-badge">Q34</span><span class="fc-title">Dicey Decisions</span></div>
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


<div class="fc-card" id="dicey-dilemma" data-title="Dicey Dilemma">
<div class="fc-head"><span class="fc-badge">Q35</span><span class="fc-title">Dicey Dilemma</span></div>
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


<div class="fc-card" id="digit-jigsaw-quest" data-title="Digit Jigsaw Quest">
<div class="fc-head"><span class="fc-badge">Q36</span><span class="fc-title">Digit Jigsaw Quest</span></div>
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


<div class="fc-card" id="duel-mowers-dash" data-title="Duel Mowers Dash">
<div class="fc-head"><span class="fc-badge">Q37</span><span class="fc-title">Duel Mowers Dash</span></div>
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


<div class="fc-card" id="even-odd-duel" data-title="Even Odd Duel">
<div class="fc-head"><span class="fc-badge">Q38</span><span class="fc-title">Even Odd Duel</span></div>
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


<div class="fc-card" id="ferry-flux" data-title="Ferry Flux">
<div class="fc-head"><span class="fc-badge">Q39</span><span class="fc-title">Ferry Flux</span></div>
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


<div class="fc-card" id="flip-symmetry" data-title="Flip Symmetry">
<div class="fc-head"><span class="fc-badge">Q40</span><span class="fc-title">Flip Symmetry</span></div>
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


<div class="fc-card" id="handshake-enigma" data-title="Handshake Enigma">
<div class="fc-head"><span class="fc-badge">Q41</span><span class="fc-title">Handshake Enigma</span></div>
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


<div class="fc-card" id="heads-marathon" data-title="Heads Marathon">
<div class="fc-head"><span class="fc-badge">Q42</span><span class="fc-title">Heads Marathon</span></div>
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


<div class="fc-card" id="lantern-bridge-dash" data-title="Lantern Bridge Dash">
<div class="fc-head"><span class="fc-badge">Q43</span><span class="fc-title">Lantern Bridge Dash</span></div>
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


<div class="fc-card" id="light-isolation-puzzle" data-title="Light Isolation Puzzle">
<div class="fc-head"><span class="fc-badge">Q44</span><span class="fc-title">Light Isolation Puzzle</span></div>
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


<div class="fc-card" id="line-division-puzzle" data-title="Line Division Puzzle">
<div class="fc-head"><span class="fc-badge">Q45</span><span class="fc-title">Line Division Puzzle</span></div>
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


<div class="fc-card" id="lucky-door-rollers" data-title="Lucky Door Rollers">
<div class="fc-head"><span class="fc-badge">Q46</span><span class="fc-title">Lucky Door Rollers</span></div>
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


<div class="fc-card" id="lucky-streak-gamble" data-title="Lucky Streak Gamble">
<div class="fc-head"><span class="fc-badge">Q47</span><span class="fc-title">Lucky Streak Gamble</span></div>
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


<div class="fc-card" id="max-stone-product" data-title="Max Stone Product">
<div class="fc-head"><span class="fc-badge">Q48</span><span class="fc-title">Max Stone Product</span></div>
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


<div class="fc-card" id="optimal-die-strategy" data-title="Optimal Die Strategy">
<div class="fc-head"><span class="fc-badge">Q49</span><span class="fc-title">Optimal Die Strategy</span></div>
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


<div class="fc-card" id="orb-forecast-challenge" data-title="Orb Forecast Challenge">
<div class="fc-head"><span class="fc-badge">Q50</span><span class="fc-title">Orb Forecast Challenge</span></div>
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


<div class="fc-card" id="orbital-reunion" data-title="Orbital Reunion">
<div class="fc-head"><span class="fc-badge">Q51</span><span class="fc-title">Orbital Reunion</span></div>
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


<div class="fc-card" id="ordered-triple-comparison" data-title="Ordered Triple Comparison">
<div class="fc-head"><span class="fc-badge">Q52</span><span class="fc-title">Ordered Triple Comparison</span></div>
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


<div class="fc-card" id="passenger-puzzle-roll" data-title="Passenger Puzzle Roll">
<div class="fc-head"><span class="fc-badge">Q53</span><span class="fc-title">Passenger Puzzle Roll</span></div>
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


<div class="fc-card" id="poison-puzzle" data-title="Poison Puzzle">
<div class="fc-head"><span class="fc-badge">Q54</span><span class="fc-title">Poison Puzzle</span></div>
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


<div class="fc-card" id="power-surprise" data-title="Power Surprise">
<div class="fc-head"><span class="fc-badge">Q55</span><span class="fc-title">Power Surprise</span></div>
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


<div class="fc-card" id="prime-dice-quest" data-title="Prime Dice Quest">
<div class="fc-head"><span class="fc-badge">Q56</span><span class="fc-title">Prime Dice Quest</span></div>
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


<div class="fc-card" id="prime-pair-puzzle" data-title="Prime Pair Puzzle">
<div class="fc-head"><span class="fc-badge">Q57</span><span class="fc-title">Prime Pair Puzzle</span></div>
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


<div class="fc-card" id="river-rush-riddle" data-title="River Rush Riddle">
<div class="fc-head"><span class="fc-badge">Q58</span><span class="fc-title">River Rush Riddle</span></div>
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


<div class="fc-card" id="roadside-roulette" data-title="Roadside Roulette">
<div class="fc-head"><span class="fc-badge">Q59</span><span class="fc-title">Roadside Roulette</span></div>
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


<div class="fc-card" id="scissor-showdown" data-title="Scissor Showdown">
<div class="fc-head"><span class="fc-badge">Q60</span><span class="fc-title">Scissor Showdown</span></div>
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


<div class="fc-card" id="sock-grab-dilemma" data-title="Sock Grab Dilemma">
<div class="fc-head"><span class="fc-badge">Q61</span><span class="fc-title">Sock Grab Dilemma</span></div>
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


<div class="fc-card" id="speedy-trio-quest" data-title="Speedy Trio Quest">
<div class="fc-head"><span class="fc-badge">Q62</span><span class="fc-title">Speedy Trio Quest</span></div>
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


<div class="fc-card" id="stamp-sum-limit" data-title="Stamp Sum Limit">
<div class="fc-head"><span class="fc-badge">Q63</span><span class="fc-title">Stamp Sum Limit</span></div>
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


<div class="fc-card" id="triple-ten-toss" data-title="Triple Ten Toss">
<div class="fc-head"><span class="fc-badge">Q64</span><span class="fc-title">Triple Ten Toss</span></div>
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


<div class="fc-card" id="triple-toss-trail" data-title="Triple Toss Trail">
<div class="fc-head"><span class="fc-badge">Q65</span><span class="fc-title">Triple Toss Trail</span></div>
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


<div class="fc-card" id="weighted-die-strategy" data-title="Weighted Die Strategy">
<div class="fc-head"><span class="fc-badge">Q66</span><span class="fc-title">Weighted Die Strategy</span></div>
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


<div class="fc-card" id="windy-pedal-puzzle" data-title="Windy Pedal Puzzle">
<div class="fc-head"><span class="fc-badge">Q67</span><span class="fc-title">Windy Pedal Puzzle</span></div>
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
