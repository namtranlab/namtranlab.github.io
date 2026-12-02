#!/usr/bin/env python3
"""Build the hidden flashcard blog post from the puzzle notes.

Usage (from anywhere):
    python3 _posts/Probability/build_flashcards.py

The notes in Combined/ are split into Easy, Medium and Hard decks by their
`Difficulty:` line, in one hidden post,
_posts/2026-12-01-probability-flashcards.md, with a deck
selector on the page.

Files that are not notes (no `## Question` section, such as
combined_index.md) are skipped. Re-run the script after adding or editing
notes. The output file is generated: edit the notes or this script, not the
post.

What it converts:
- Inline math `$x$` becomes `$$x$$`, because the site's kramdown/MathJax setup
  only recognises `$$` (kramdown turns inline `$$...$$` into `\\(...\\)`).
- `|` inside inline math becomes `\\vert`, because kramdown treats any line
  containing `|` as a table row, even inside math.
- Display blocks or paragraphs between numbered hints are indented into the
  previous hint, so the hint list stays one list with correct numbering.
- `### N. Step` headings become level-4 headings with unique ids per card.
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent

DESCRIPTION = ("Interview-style probability and logic puzzles as flashcards. "
               "Pick a question, then reveal hints one at a time or the full solution.")

# The post groups the Combined/ notes into Easy, Medium and Hard decks, using
# each note's `Difficulty:` line
# (/blog/2026/probability-flashcards/).
COMBINED = HERE / "Combined"
LEVELS = ["Easy", "Medium", "Hard"]
DIFFICULTY_OUT = HERE.parent / "2026-12-01-probability-flashcards.md"
DIFFICULTY_TITLE = "Probability Flashcards by Difficulty"
DIFFICULTY_DATE = "2026-12-01"

# @@TITLE@@, @@DESCRIPTION@@ and @@DATE@@ are filled in per deck (the CSS
# below contains braces, so str.format is not used).
FRONT_MATTER = """---
layout: distill
title: "@@TITLE@@"
description: @@DESCRIPTION@@
tags: Probability Quant Interview Puzzles
giscus_comments: false
date: @@DATE@@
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
"""

SCRIPT = """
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
"""

TOOLBAR = """
<div class="fc-toolbar">
  <select id="fc-deck" class="fc-deck" aria-label="Choose a deck"></select>
  <button type="button" class="fc-btn" id="fc-prev" aria-label="Previous question">&#8592; Prev</button>
  <select id="fc-select" aria-label="Choose a question"></select>
  <button type="button" class="fc-btn" id="fc-next" aria-label="Next question">Next &#8594;</button>
  <button type="button" class="fc-btn fc-primary" id="fc-random">Random</button>
  <span class="fc-counter" id="fc-counter"></span>
</div>

<p class="fc-keys">Keyboard: <kbd>&#8592;</kbd> <kbd>&#8594;</kbd> previous / next, <kbd>H</kbd> next hint, <kbd>S</kbd> solution, <kbd>R</kbd> random.</p>
"""

INLINE = re.compile(r"(?<![\\$])\$(?!\$)(.+?)(?<![\\$])\$(?!\$)")


def convert_math(text):
    """Turn inline $x$ into $$x$$, leaving display blocks and code alone."""
    out, in_code, in_display = [], False, False
    for line in text.split("\n"):
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code
            out.append(line)
            continue
        if in_code:
            out.append(line)
            continue
        if s == "$$":
            in_display = not in_display
            out.append(line)
            continue
        if in_display:
            out.append(line)
            continue
        def repl(m):
            # kramdown reads any line containing `|` as a table row, even
            # inside math, so write absolute values as \vert instead.
            body = re.sub(r"(?<!\\)\|", r"\\vert ", m.group(1))
            return "$$" + body + "$$"

        out.append(INLINE.sub(repl, line))
    if in_code or in_display:
        raise ValueError("unbalanced code fence or $$ block")
    return "\n".join(out)


FIRMS = ("Jane Street", "Citadel", "Optiver", "SIG", "Akuna Capital", "Belvedere Trading", "DRW",
         "Five Rings", "Goldman Sachs", "Hudson River Trading", "IMC", "Old Mission",
         "Squarepoint Capital", "Transmarket Group", "Two Sigma", "Worldquant")
FIRM_LIST = r"(?:" + "|".join(re.escape(f) for f in FIRMS) + r")(?:, (?:" + "|".join(re.escape(f) for f in FIRMS) + r"))*"
LEVEL_RANK = {"easy": 0, "medium": 1, "hard": 2}


def strip_firms(question):
    """The notes record which firms asked each question; the cards leave that out."""
    question = re.sub(r"^Asked at:.*\n?", "", question, flags=re.M)
    question = re.sub(r" \(" + FIRM_LIST + r"\)$", "", question, flags=re.M)        # part labels
    question = re.sub(r"\*\*Variant \(" + FIRM_LIST + r"\):\*\*", "**Variant:**", question)

    def difficulty(m):
        # "SIG variant medium, new-firm variants easy" -> "variants medium"
        parts = [p.strip() for p in m.group(2).split(",")]
        keep = [p for p in parts if not re.match(r"(SIG variant|new-firm variants) ", p)]
        levels = [p.split()[-1] for p in parts if p not in keep]
        if levels:
            keep.append("variants " + max(levels, key=LEVEL_RANK.get))
        return m.group(1) + "(" + ", ".join(keep) + ")."

    question = re.sub(r"^(Difficulty: \w+ )\((.*)\)\.$", difficulty, question, flags=re.M)
    leftover = re.search(r"\b(" + "|".join(re.escape(f) for f in FIRMS) + r")\b", question)
    if leftover:
        raise ValueError("firm name left on a card: " + leftover.group(0))
    return re.sub(r"\n{3,}", "\n\n", question).strip("\n")


def section(text, name, nxt):
    m = re.search(r"^## " + name + r"\s*$(.*?)" + (r"^## " + nxt + r"\s*$" if nxt else r"\Z"), text, re.S | re.M)
    if not m:
        raise ValueError("missing section " + name)
    return m.group(1).strip("\n")


def build_hint(hint):
    hint = re.sub(r"^Try .*before revealing the solution\.\s*$", "", hint, flags=re.M).strip("\n")
    lines = hint.split("\n")
    out, in_list, in_display = [], False, False
    for line in lines:
        s = line.strip()
        if s == "$$":
            in_display = not in_display
        starts_item = (not in_display) and bool(re.match(r"^\d+\. ", line))
        if starts_item:
            in_list = True
            out.append(line)
        elif in_list and s != "":
            out.append("   " + line)   # continuation of the previous hint
        else:
            out.append(line)
    text = "\n".join(out).strip("\n")
    n_items = len(re.findall(r"^\d+\. ", text, re.M))
    if n_items == 0:
        raise ValueError("no numbered hints")
    return text


def build_solution(result, slug):
    result = re.sub(r"^\s*<details>\s*$", "", result, flags=re.M)
    result = re.sub(r"^\s*</details>\s*$", "", result, flags=re.M)
    result = re.sub(r"^\s*<summary>.*?</summary>\s*$", "", result, flags=re.M)
    counter = [0]

    def head(m):
        counter[0] += 1
        return "#### " + m.group(1).strip() + " {#fc-" + slug + "-s" + str(counter[0]) + "}"

    result = re.sub(r"^### (.+)$", head, result, flags=re.M)
    return result.strip("\n")


def card(note_path, index, deck, label, id_prefix):
    text = note_path.read_text(encoding="utf-8")
    title = text.split("\n", 1)[0].lstrip("# ").strip()
    slug = id_prefix + note_path.stem.replace("_", "-")
    question = convert_math(strip_firms(section(text, "Question", "Hint")))
    hint = convert_math(build_hint(section(text, "Hint", "Result")))
    solution = convert_math(build_solution(section(text, "Result", None), slug))
    title_attr = title.replace('"', "&quot;")
    return f"""
<div class="fc-card" id="{slug}" data-title="{title_attr}" data-deck="{deck}" data-deck-label="{label}">
<div class="fc-head"><span class="fc-badge">{label} {index}</span><span class="fc-title">{title}</span></div>
<div class="fc-question" markdown="1">

{question}

</div>
<div class="fc-actions">
<button type="button" class="fc-btn fc-hint-btn">Show hint</button>
<button type="button" class="fc-btn fc-primary fc-sol-btn">Show solution</button>
</div>
<div class="fc-hint" markdown="1">
<div class="fc-label">Hints</div>

{hint}

</div>
<div class="fc-solution" markdown="1">
<div class="fc-label">Solution</div>

{solution}

</div>
</div>
"""


def is_note(path):
    """A note has the agent.md sections; other files in the folder are skipped."""
    return re.search(r"^## Question\s*$", path.read_text(encoding="utf-8"), re.M) is not None


def sorted_notes(paths):
    return sorted(paths, key=lambda p: p.read_text(encoding="utf-8").split("\n", 1)[0].lower())


def front_matter(title, date):
    return (FRONT_MATTER.replace("@@TITLE@@", title)
            .replace("@@DESCRIPTION@@", DESCRIPTION)
            .replace("@@DATE@@", date))


def build_difficulty_post():
    """One deck per difficulty, from the Combined/ notes' `Difficulty:` lines."""
    notes = [p for p in COMBINED.glob("*.md") if is_note(p)]
    by_level = {level: [] for level in LEVELS}
    for p in notes:
        m = re.search(r"^Difficulty: (Easy|Medium|Hard)\b", p.read_text(encoding="utf-8"), re.M)
        if not m:
            sys.exit(f"Combined/{p.name}: no Difficulty line")
        by_level[m.group(1)].append(p)
    parts = [front_matter(DIFFICULTY_TITLE, DIFFICULTY_DATE), SCRIPT, TOOLBAR]
    for level in LEVELS:
        for i, p in enumerate(sorted_notes(by_level[level]), 1):
            try:
                parts.append(card(p, i, level.lower(), level, ""))
            except ValueError as e:
                sys.exit(f"Combined/{p.name}: {e}")
        print(f"{level}: {len(by_level[level])} cards")
    DIFFICULTY_OUT.write_text("\n".join(parts).rstrip("\n") + "\n", encoding="utf-8")
    print(f"wrote {DIFFICULTY_OUT}")


def main():
    build_difficulty_post()


if __name__ == "__main__":
    main()
