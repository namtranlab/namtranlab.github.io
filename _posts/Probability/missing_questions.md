# Missing Questions

Questions from https://quantquestions.app that are on a firm’s list but have no note yet. Every other question from the Jane Street, Citadel, Optiver and SIG lists, and from the 12 firm files added on 2026-12-02, is covered by a note in `Combined/` (see `Combined/combined_index.md`).

Updated 2026-12-02.

| Firm | Question | Page | Why it is missing |
|---|---|---|---|
| Jane Street | Ending with Four | https://quantquestions.app/questions/jane-street/ending-with-four | First blocked by the site’s daily question limit, then the page showed “Failed to load question content.” (Easy, Counting on the site.) |
| Citadel | Roots of Power | https://quantquestions.app/questions/citadel/roots-of-power | Not in the supplied question file, and the daily limit stopped direct pulling. |
| Optiver | Spin to Win | https://quantquestions.app/questions/optiver/spin-to-win | Not in the supplied question file. |
| Optiver | Token Duel Strategy | https://quantquestions.app/questions/optiver/token-duel-strategy | Not in the supplied question file. |
| Worldquant | Color Code Quest | `color-code-quest` (from `Worldquant.txt`) | Needs the original wording. The supplied file gives only four codes (WHITE 000, RED 101, BLUE 110, PURPLE 100) and no rule that fixes YELLOW. |
| Belvedere Trading | Factor Quandary | `factor-quandary` (from `Belvedere.txt`) | Needs the original wording. The equations in the supplied file are garbled (the products and the lower bound are missing). |
| DRW | Gridlock Pathways | `gridlock-pathways` (from `DRW.txt`) | Needs the original wording. The supplied file does not say which square of the 5×5 grid is blocked, and the answer depends on it. |

## Adding one later

1. Get the question text (the site allows 3 free question views per day).
2. Check it against the notes in `Combined/` as described in `agent.md` Section 8: skip it if it is the same as an existing note, add it as a part of a similar note, or write a new note.
3. Give the note an `Asked at:` line and a `Difficulty:` line, then run `python3 _posts/Probability/build_flashcards.py` to rebuild the flashcards.
4. Remove the question from this table.
