# B1 placement check: instructions for agents

This folder produces the item set for the Lingoda B1 check: 86 scored items (93 points, 12 sections) plus 15 solved examples. The deliverable is `b1/out/b1-check-items.xlsx`.

## Always

- **Follow `b1/PROCESS.md`.** Before writing or checking, read `b1/BRIEF.md` (how to write items; "Rules from the A1 run" are binding), `b1/REQUIREMENTS.md` (which items), `b1/FORMAT.md` (the JSON you write), `b1/research/brief-check.md` and `b1/names.md`.
- **Priority from the brief:** clarity, then reliability, then cheat resistance.
- **`b1/BRIEF.md` and `b1/REQUIREMENTS.md` are the user's text, verbatim.** Never edit them. Put proposed changes in `b1/research/brief-check.md` or an item's `open_questions`.
- **Don't move items.** Section, lesson, points and sub-skill are fixed. Ids: `python3 -I b1/tools/reqs.py`. Global/detail may be swapped between lessons inside a section (counts stay); note it in `fs_note`.
- **One test for everyone:** no care-sector, hospital or medical content. Sensitive topics stay neutral.
- Run scripts from the repo root: `python3 -I b1/tools/<script>.py …`. Usage is in each docstring.
- The A1 project (repo root) is separate. Its `feedback/run-1.md` is background; the B1 brief's "Rules from the A1 run" are the binding summary.

## Sources

- `b1/sources/goethe-b1-modellsatz-erwachsene.*`: Goethe-Zertifikat B1 Modellsatz Erwachsene (✅ downloaded from goethe.de).
- `b1/sources/telc-b1-uebungstest-1-2014.*`: telc Zertifikat Deutsch (B1) Übungstest 1, 11th edition 2014 (✅ downloaded; third-party mirror of the telc booklet; the brief names the 2019 revised edition, which was not available).
- `b1/sources/goethe-b1-wortliste.*`: Goethe-Zertifikat B1 Wortliste (✅ goethe.de). Used by the level check.
- **Not available:** the B1 point plan and the Lingoda B1 course material (chapter vocabulary and grammar). Judge level from the lesson objective, chapter order (B1.1 → B1.2 → B1.3, Kap. 1–12 each) and the word list. Anything only the course can confirm goes into `course_team_questions`.
- Use the model tests for lengths, instruction patterns and distractor styles. Never copy their items.

## Decisions from the owner

- **Section clock (28 Dec 2026):** the section rules and the solved example are shown before the section clock starts. Item times (≤ 90 % of the clock) cover the items only.
- **Examples (28 Dec 2026):** keep 15 examples. Lesen 2 has one example (headings); the forum questions get none of their own.
- **2022G and 3043G (28 Dec 2026):** a Nullartikel item whose key is the only article-less option is too obvious; a wrong option heard in everyday speech ("auf meinem Schreibtisch gestellt") is not acceptable. Wrong options must be wrong in every register.
- **3094X (28 Dec 2026, delegated to the lead):** keep the interviewers' side of the recording.
