# Process

| Stage | Who | Output |
|---|---|---|
| 1 Sense check | `context-researcher` (small) | `research/brief-check.md` |
| 2 Write | `item-writer`, one per task pair | `items/task-NN.json` |
| 3 Blind check | `item-checker`, never on its own tasks | `checks/task-NN.json` (round 1), fixes in items |
| 4 Red team | `red-team` | `checks/redteam.json` (round 1), `checks/redteam.md` |
| 5 Rewrite and re-check | writer or lead, then a fresh checker | items with `version` + `change_log`; new rounds in `checks/` |
| 6 Autochecks, validate and build | lead | `tools/autochecks.py` → `checks/autochecks.md`; `tools/validate.py`; `tools/build_xlsx.py` → `out/a1-check-items.xlsx` |

## 1 Sense check (small role)

The brief is already written and is the main source. The researcher does not redesign it. In at most a few hours of agent time, and at most ~10 web lookups:

1. Read `BRIEF.md`, `REQUIREMENTS.md` and both `sources/*.txt`.
2. List contradictions or gaps between brief and requirements, each with a proposed resolution in one line (e.g. "How to deliver" omits the clarity check: keep it, the brief lists it).
3. From the Goethe and telc texts, note concrete patterns writers should copy: instruction wording, example ("Beispiel 0") layout, text lengths, how distractors are mentioned in audio, how numbers and times are spoken.
4. Briefly check what others do for unproctored or computer-based beginner tests (Versant, Duolingo English Test, Cambridge Pre A1/A1, Goethe digital), only where it sharpens a writer decision. One line per finding, with the source and its access status (✅ opened, 🔎 search snippet only, 🧠 from memory).
5. If the Goethe A1 word list (Wortliste, Start Deutsch 1) can be downloaded, save its text as `sources/goethe-a1-wortliste.txt`.
6. End with **Writer notes**: at most 15 bullets.

No new principles. If the brief is clear, say so and stop.

## 2 Write

One writer per task pair. Each writer:

- writes every row of its tasks plus one solved example per task, in `items/task-NN.json` per `FORMAT.md`;
- uses the standard instructions in `FORMAT.md` §3, so the same action has the same words in every task;
- runs `python3 -I tools/validate.py --task NN` until it reports 0 errors;
- records in `notes` any deviation from a suggested format or draft, with a one-line reason.

Every rule from `feedback/run-1.md` Part 2 applies at stages 2–5. Every change after the first check bumps the item's `version` and adds a `change_log` line, and every check or red-team verdict is recorded as a new round naming the version it saw (FORMAT §8). Nothing that was sent back may end up recorded as "pass" without a re-check round.

## 3 Blind check

Checkers see the item JSON **without** the writer's reasoning: they run `python3 -I tools/blind.py NN`, which prints the learner view (instruction, example, situation, material, question, options) without answers, wrong-option reasons, clarity or cheat checks. They first answer every item themselves from that view, then compare with the key, then answer the brief's 10 yes/no questions.

- Clear-cut fixes (typo, missing accepted answer, an option longer than 4 words, a word above level with an obvious A1 replacement): fix it in the item and log it.
- Anything else: "no" with a one-line reason; the item goes back.

## 4 Red team

Simulate a learner with a phone: translator plus chatbot. For each task, estimate whether a translate-and-ask move fits inside the task time per item, using the item's `time` and the length of visible text. Report items that fall and a suggested change that keeps clarity. Audio items: check that nothing on screen gives away the answer without the audio.

## 5 Rewrite

Rewrite items that a checker or the red team sent back. Clarity wins over cheat resistance. Changed items get one more blind check.

## 5 Rewrite and re-check (details)

The writer (or lead) rewrites items that are `sent back` or rated `fix needed`, bumps `version`, logs the change, and sets `fixed_in_version` on the round that triggered it. A checker who didn't write the change re-checks it in a new round. Repeat until every item's latest round is `pass` or `fixed by checker`.

## 6 Autochecks, validate and build

1. `python3 -I tools/autochecks.py`: read `checks/autochecks.md`. Every word-matching or number-format flag is fixed or explained in the item's `notes`. Every word outside the Goethe list is either fixed, listed in `lesson_words`, or turned into a `course_team_questions` entry.
2. `python3 -I tools/validate.py`: 0 errors; warnings fixed or explained in `notes`.
3. `python3 -I tools/build_xlsx.py`, commit, push.
