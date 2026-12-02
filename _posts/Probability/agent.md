# agent.md: Writing Guide for Probability Puzzle Posts

This guide sets the format and writing style for every puzzle post in this folder. Follow it exactly when adding a new post, so it matches the existing notes in `Combined/`.

---

## 1. Files and naming

- **Location:** `Combined/` (one puzzle per file, or one group of similar puzzles as a multi-part note). Each note also carries an `Asked at:` line naming the firm or firms and a `Difficulty:` line (Easy, Medium or Hard; see `Combined/combined_index.md`). The flashcard build drops the `Asked at:` line and firm labels from the cards, so firm names belong only there, in part labels and in `Variant (Firm)` labels.
- **Filename:** short, playful, `snake_case`, two or three words, `.md` extension. The name is about the puzzle's theme, not its answer.
  - Examples: `bacterial_roulette.md`, `card_flip_maximizer.md`, `bearly_catching_five.md`, `binary_fifteen_quest.md`.
- **Title (H1):** a plain description of the puzzle in Title Case, at most 3 words, unique across `Combined/`: `bacterial_roulette.md` → `# Bacteria Extinction`. The filename stays as it is; the title is what the flashcards show.
- **Encoding:** UTF-8. End the file with `</details>` and then one newline.

---

## 2. Required structure

Each post has exactly three H2 sections, always in this order:

```markdown
# Puzzle Title

## Question

<problem statement>

<optional assumptions paragraph>

## Hint

<optional one-line preamble>

1. <hint>
2. <hint>
3. <hint>

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

<optional upfront answer + definitions>

### 1. <Step title>

...

### 2. <Step title>

...

</details>
```

Hard rules:

- Use only H1 (title), H2 (`Question`, `Hint`, `Result`) and H3 (solution steps). Do not use H4 or deeper headings.
- Put the whole solution inside `<details>`, and leave a blank line after `<summary>…</summary>` and before `</details>`. Without those blank lines, the Markdown and LaTeX inside will not render.
- The summary text is always exactly `Show answer and full explanation`.
- The closing line of the Hint section is always exactly `Try these steps before revealing the solution.` (Two older posts are inconsistent here: one leaves it out and one words it differently. New posts use this exact wording.)

---

## 3. Section-by-section guidance

### 3.1 Question

- **First paragraph:** the puzzle as it is usually stated, in plain prose. It ends with the question itself ("What is the probability…?", "Determine…", "What is the fair value…?").
- **Second paragraph (strongly recommended):** spell out the assumptions that remove ambiguity. Write them in a neutral, declarative voice, starting with "Assume…":
  - *"Assume the deck is uniformly shuffled, and you can decide whether to stop after observing each card."*
  - *"Assume the die is fair, numbered 1 through 100, successive rolls are independent, and the first roll is free."*
- If the ambiguity is serious (two readings give different answers), use a bold label and name the rejected reading:
  - *"**Observation assumption:** You inspect five distinct faces… This is not five repeated observations with possible repeats."*
  - *"Triples are compared **lexicographically**… Requiring all three corresponding entries to be strictly larger would be a different problem."*
- For violent themes (Russian roulette and similar), add: *"Treat this as an abstract probability puzzle."*
- For multi-part questions, use a numbered list inside the Question.
- If the answer has a required form (e.g. $\sqrt a-b$, compute $a+b$), keep that requirement in the statement.

### 3.2 Hint

- 2 to 6 numbered hints, most often 3 or 4. They form a **progressive ladder**: set up the problem → name the key tool → set up the computation → finish the calculation.
- Each hint is 1 to 3 sentences. Write them in the imperative or as guiding questions:
  - *"Classify the small cubes by how many painted faces they have…"*
  - *"Which types can produce five unpainted observed faces?"*
  - *"Why can this sequence never exceed any fixed point in $[0,1]$?"*
- Name the technique without carrying it out ("Use the law of total probability…", "Apply Bayes’ theorem…", "Work backward from smaller remaining decks…").
- Never give the final number in a hint.
- **Optional preamble line** before the list, for global assumptions or notation: *"Assume all flips are independent."* or *"Let $A$ and $B$ be Alice’s and Bob’s numbers of flips."*
- A hint may end with a short display formula when the formula is the tool (e.g. $\binom{n}{r}$, a conditional-probability definition). Put the display directly after the hint's text and continue the numbering on the next item.
- For multi-part questions, start each hint with a bold label that matches the part: `1. **Unrestricted jumps:** …`
- Add a hint that warns about a common trap when there is one: *"Be careful about assuming the score is a martingale…"*

### 3.3 Result

**Opening (optional but preferred for non-trivial problems).** Before the first H3, either:

- state the boxed final answer up front (optimization, game, multi-part, or numeric-heavy problems), possibly followed by a one-line clarification of what it means; **or**
- define notation and events in a short bullet list introduced by "Let:":

```markdown
Let:

- $B$: the selected coin is biased (double-headed).
- $F$: the selected coin is fair.
- $H$: all 10 flips are heads.
```

For multi-part problems, give a summary table of every answer first.

**Steps.** 3 to 9 H3 steps, each formatted `### N. <Title>`:

- Titles are short, sentence case and action-oriented: "Count all possible outcomes", "Apply Bayes’ theorem", "Calculate the requested answer", "Interpret the result".
- A title may be a question when the step justifies something: "Why does the sequence have a limit?", "Why is the limit itself a root?"
- Use a "Reminder:" step to restate a theorem before applying it: `### 1. Reminder: Bayes’ theorem`.
- Typical arc: **define/represent → count or set up the equation → compute → (verify) → interpret or address a pitfall**.
- Common closing steps: `Interpret the result`, `Verify the answer`, `Why the observation procedure matters`, or an unnumbered `### Why the answer is not 1/99` that tackles the tempting wrong answer.

**Inside steps:**

- Short paragraphs of 1 to 3 sentences. Text and display equations alternate.
- Lead into each display with a phrase ending in a comma or colon, or with no punctuation when the sentence continues through the equation ("Therefore, there are $$2^9=512$$ possible sequences.").
- Bullet lists cover case splits ("If the bacterium dies, …", "If it remains unchanged, …").
- Tables (pipes, right-aligned numeric columns `---:`) summarize cases, probabilities, or a comparison of choices.
- **Bold** marks a key concept or a contrast at most once or twice per step: "**before** observing flips", "**C can be negative, but V cannot**", "**not from simulation**".
- Bold inline labels (`**Red next:**`, `**Method 1: …**`) introduce parallel sub-cases inside a step instead of an H4.
- Give a concrete small example when it helps: "For example, HHHHTTTTT and HTHTHTHTT are two different sequences…"
- Explain *why* each tool applies (why combinations instead of permutations, why the power comes from independence, why a limit exists). Explain rigor where it is needed, and do not wave it away.
- Code is rare. Include a fenced `python` block only when a numerical recurrence cannot reasonably be done by hand. Introduce it in one sentence, comment it briefly, and state what kind of result it produces (exact recurrence vs. simulation).

---

## 4. Mathematical notation (LaTeX)

- **Inline math:** `$...$`. **Display math:** `$$` on its own line, the expression on the next line(s), then a closing `$$` on its own line, with a blank line before and after the block:

```markdown
$$
P(H\mid B)=1.
$$
```

- **Punctuation inside displays:** end a display with `.` or `,` inside the math when the sentence ends or continues there.
- **Multi-line derivations:** `\begin{aligned} … \end{aligned}`, aligning on `&=`, using `\\[4pt]` between lines for tall fractions.
- **Final answer:** always in `\boxed{…}`. Use exact form first, then a decimal or percentage with `\approx`, to 2 decimals for percentages:
  - `\boxed{\frac{1024}{2023}\approx50.62\%}`
  - `\boxed{a+b=3}`
- `\boxed{}` may also highlight a key formula or intermediate identity (Bayes’ theorem, a recurrence), but keep this to a few per post.
- **Compact style:** no spaces around `=`, `+` or relations inside math; compact fractions for single digits (`\frac12`, `\frac1{512}`, `\frac{63}{256}`); `\binom94` for single-digit binomials.
- **Symbols:**
  - Conditioning: `\mid` (e.g. `P(B\mid H)`), never a bare `|`.
  - Expectation: `\mathbb E[\cdot]`.
  - Events or text inside math: `\text{…}` (e.g. `P(\text{exactly 4 heads})`).
  - Products of numbers: `\times`. Products with symbols: juxtaposition or `\cdot`.
  - Ellipsis: `\ldots`. Implication: `\Longrightarrow`. Tending to: `\longrightarrow`.
  - Brackets around tall expressions: `\left(…\right)`.
- **Probabilities as fractions** are reduced. Give decimals only alongside the exact value. Currency amounts are plain numbers (e.g. `3.50`, `5.95`) or written as "one dollar". Never use a `$` sign for money, because it conflicts with LaTeX.

---

## 5. Prose style

- **Voice:** clear, calm, instructive. Use the second person ("you") for the reader's choices and "we" for joint reasoning ("We use combinations because…").
- **Register:** formal but accessible. No slang, no jokes in the body. The playfulness lives only in the filename.
- **Sentences:** concise, one idea per sentence. Avoid filler and hedging.
- **Logical connectives** carry the argument: "Therefore,", "Thus", "Hence,", "Equivalently,", "Conversely,", "Consequently".
- **Typography:**
  - Curly apostrophes and quotes (`’`, `“ ”`) in prose, e.g. "Bayes’ theorem", "Alice’s".
  - **No em dashes.** Use commas, colons, or separate sentences.
  - Numbers: digits for quantities ("9 flips", "26 red cards"). Thousands separator in prose ("1,024 times"), none inside math (`1024`).
  - Ranges in prose: "1 through 12", "cards 4 through 10".
- **Interpretation:** end numerical answers with a sentence or two of intuition or a caveat when the result is surprising (e.g. why 10 heads gives only about 50%, or why the answer is not the naive one).
- **Address misconceptions explicitly** and name the wrong reasoning before correcting it.

---

## 6. Quality checklist (run before saving)

- [ ] Filename is playful `snake_case`; the H1 is a descriptive Title Case title of at most 3 words.
- [ ] Sections are exactly `## Question`, `## Hint`, `## Result`, in that order.
- [ ] The Question includes an "Assume…" paragraph that resolves every ambiguity.
- [ ] Hints are numbered, progressive, give no answer, and end with `Try these steps before revealing the solution.`
- [ ] The Result is wrapped in `<details>` / `<summary>Show answer and full explanation</summary>` with blank lines around the content.
- [ ] Steps are `### N. Title`, sentence case, 3 to 9 of them.
- [ ] Every display uses `$$` on separate lines, and the final answer is `\boxed{}` (exact value, then `\approx` decimal or %).
- [ ] `\mid` is used for conditioning, `\mathbb E` for expectation, and fractions are reduced.
- [ ] No em dashes, no `$` used for currency, curly apostrophes.
- [ ] The answer is independently verified (by hand, and with a quick script or Monte Carlo check where practical).
- [ ] The file ends with `</details>` and a newline.
- [ ] The question was checked against every note in `Combined/` and handled as Section 8 describes (skip, variant, merged part, or new note with a pointer).

---

## 7. Minimal template

```markdown
# Title In Title Case

## Question

<Puzzle statement ending in a question.>

Assume <independence / uniformity / interpretation details>.

## Hint

1. <Define a variable or classify cases.>
2. <Name the key tool and what to compute with it.>
3. <Set up the final calculation.>
4. <Combine and simplify.>

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

Let:

- $X$: <definition>.

### 1. <Set up the model>

<Explanation.>

$$
<equation>.
$$

### 2. <Compute the key quantity>

<Explanation.>

$$
\begin{aligned}
<lhs>
&=<step>\\[4pt]
&=\boxed{<exact>\approx<decimal>}.
\end{aligned}
$$

### 3. Interpret the result

<One or two sentences of intuition or a caveat.>

</details>
```

---

## 8. Handling duplicate and similar questions

Many question banks repeat the same puzzle with new wording or new numbers. Before writing a note, compare the question with **every** note already in `Combined/`, and with the other questions in the same batch. Then put it in one of the four categories below.

### 8.1 Classify the question

| Category | Test | Action |
|---|---|---|
| **Exact duplicate** | Same setup and same answer, even if reworded. This includes the complement of an existing question when the answer is identical (for example, “odd number of heads” vs. “even number of heads”, both $\frac12$). | Do not write a note. Record the skip (see 8.5). |
| **Similar: new numbers** | Same setup and same method; only the numbers change, or the question asks for a different form of the same result. | Merge it as a variant (8.2 or 8.3). |
| **Related: different method** | Same theme or objects, but solving it needs a different idea. | Write a separate note and add a one-line pointer to the related note (8.4). |
| **Unrelated** | None of the above. | Write a normal note. |

Judge by **method**, not by surface details. Two die-reroll games are related, not similar, if one allows a single reroll (one comparison) and the other allows unlimited rerolls (a stopping-rule optimization). When in doubt between “similar” and “related”, choose “related” and write a separate note: merging two different methods makes a note harder to follow.

### 8.2 Merging a variant into an existing note

When the similar question matches a note already in `Combined/`:

1. **Back up first.** Copy the folder before editing existing notes, for example `cp -Rp Combined Combined_backup_YYYY-MM-DD`, and confirm the copy matches.
2. **Only add text.** Never change or remove the existing Question, Hint or Result text.
3. Add three pieces:
   - **Question:** a paragraph after the assumptions, starting with `**Variant:**`, that states the new version in full.
   - **Hint:** one extra numbered hint at the end, starting with `**Variant:**`, saying what changes in the method.
   - **Result:** one extra final step, `### N. Variant: <short description>`, with the full working and a `\boxed{}` answer, and a sentence on how and why the answer differs from the original.
4. Keep the closing line `Try these steps before revealing the solution.` and the `</details>` ending in place.
5. After editing, diff against the backup and confirm that only lines were added.

### 8.3 Merging similar questions that are all new

When two or more new questions are similar to each other but not to an existing note, write **one multi-part note**:

- Name the file after one of the source questions.
- List each question as a numbered part in the Question section, following the multi-part rules in Section 3.
- Start each hint with a bold label matching its part.
- Open the Result with a summary table of every part’s answer.
- Prefer a general formula when the parts differ only in a parameter (for example, $\mathbb E|X-Y|=\frac{n^2-1}{3n}$ for $n$-sided dice), then apply it to each part.

If a source question has several unrelated parts, split it: put each part in the note it belongs to, and add a sentence in the Question saying where the other part is solved.

### 8.4 Pointing to a related note

When a new note is related to an existing one but uses a different method, add one sentence at the end of the Question section, for example:

> A related existing note, Blue Cube Mystery, conditions on five unpainted faces instead of one painted face.

Refer to notes by their title, not their filename. If the comparison is instructive, a closing step may also explain how the two methods differ.

### 8.5 Recording decisions

Report every skip and merge to the user, naming the question and the existing note it matches. Keep the list of pulled questions (for example `missing_questions.md`) up to date, so that skipped questions are not mistaken for questions that still need a note.

### 8.6 Examples

| Question | Existing or new note | Category | Action taken |
|---|---|---|---|
| hidden-color-paradox | Blue Cube Mystery | Exact duplicate | Skipped |
| odd-coin-flips | Flip Symmetry | Exact duplicate (complement, same answer) | Skipped |
| digit-multiplier-quest | Digit Jigsaw Quest | Exact duplicate (reworded) | Skipped |
| heads-prediction-puzzle | Biased Coin Puzzle | Similar: 100 coins instead of 1000 | Variant added |
| double-month-puzzle | Birthday Bonanza | Similar: 2 people instead of 5 | Variant added |
| penny-payout-puzzle | Max Stone Product | Similar: 100 instead of 20 | Variant added |
| dice-difference-dream | Dice Delta Dance (new) | Similar: 30-sided instead of 6-sided | Merged as part 2 |
| dicey-decisions | Optimal Die Strategy | Related: one reroll vs. unlimited | Separate note with pointer |
| cubed-color-chance | Blue Cube Mystery | Related: different observation | Separate note with pointer |
