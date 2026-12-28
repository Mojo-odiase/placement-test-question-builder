# B1 process

| Stage | Who | Output |
|---|---|---|
| 1 Sense check | `b1-researcher` (small) | `b1/research/brief-check.md` |
| 2 Write | `b1-item-writer`, one per section group (W1–W5, `b1/names.md`) | `b1/items/section-NN.json` |
| 3 Blind check | `b1-item-checker`, never on its own sections | `b1/checks/section-NN.json` (round 1), clear-cut fixes in items |
| 4 Red team | `b1-red-team` | `b1/checks/redteam.json` (round 1), `b1/checks/redteam.md` |
| 5 Rewrite and re-check | writer or lead, then a fresh checker | items with `version` + `change_log`; new rounds |
| 6 Autochecks, validate, build | lead | `b1/checks/autochecks.md`; `validate.py` 0 errors; `b1/out/b1-check-items.xlsx` |

Run every script from the repo root: `python3 -I b1/tools/<script>.py …`.

## Writer groups

| Writer | Sections | Items |
|---|---|---|
| W1 | 1 Sprechen 1, 2 Sprechen 2, 12 Schreiben | 10 items (2 merged), 6 examples |
| W2 | 3 Wortschatz, 4 Grammatik 1 | 22 items, 2 examples |
| W3 | 5 Grammatik 2, 7 Sprachbausteine | 20 items, 2 examples |
| W4 | 6 Lesen 1, 9 Lesen 2 | 12 items, 2 examples |
| W5 | 8 Redemittel, 10 Hören 1, 11 Hören 2 | 22 items, 4 examples |

Checkers rotate: W1's sections are checked by checker C2, W2's by C3, W3's by C4, W4's by C5, W5's by C1 (each checker is a fresh agent that wrote nothing it checks).

## 1 Sense check (small role)

The brief is the main source and it is detailed. The researcher does not redesign it. At most ~8 web lookups.

1. Read `b1/BRIEF.md`, `b1/REQUIREMENTS.md`, `b1/FORMAT.md` and skim `b1/sources/*.txt` (Goethe B1 Modellsatz, telc B1 Übungstest 1).
2. List real gaps or contradictions between brief, requirements and format, each with a one-line resolution.
3. Note concrete patterns from the Goethe and telc model tests writers should copy: Beispiel layout, instruction wording, text and audio lengths, how distractors are mentioned before the answer, global question wording, Schreiben content points.
4. End with **Writer notes**: at most 15 bullets, per writer group where useful.

## 2 Write

Each writer writes its sections per `FORMAT.md`, with examples, uses only its name pool, runs `validate.py --section NN` to 0 errors and `autochecks.py --section NN`, and resolves or explains every flag in `notes`. Deviations from suggested formats or drafts: one line in `format_reason` or `notes`.

## 3 Blind check

Checkers run `blind.py NN` (and `--no-audio` for listening), answer every item themselves first, then compare with the key, then answer the brief's 10 questions (FORMAT §8 `q`). Clear-cut fixes (typo, a missing accepted answer, an over-long option, an above-level word with an obvious swap, a missing `wrong_options` reason) are made in place: bump `version`, add a `change_log` line, verdict `fixed by checker`. Anything else: `sent back` with a one-line reason.

## 4 Red team

One agent tries every section with a phone translator and a chatbot inside the section time. Levels: `holds` / `risk accepted` (the brief keeps the format on purpose; no item-level change helps without hurting clarity) / `fix needed` (with a concrete fix that costs no clarity).

## 5 Rewrite and re-check

Clarity wins, then reliability, then cheat resistance. Rewrite `sent back` and `fix needed` items, bump `version`, log, set `fixed_in_version` on the round that triggered it. A checker who did not write the change re-checks it in a new round. Nothing sent back ends as `pass` without a re-check round.

## 6 Autochecks, validate and build

1. `autochecks.py` → `b1/checks/autochecks.md`. Every flag fixed or explained in the item's `notes`; level words fixed, listed in `lesson_words`, or turned into a `course_team_questions` entry.
2. `validate.py`: 0 errors; warnings fixed or explained.
3. `build_xlsx.py`, commit, push.
