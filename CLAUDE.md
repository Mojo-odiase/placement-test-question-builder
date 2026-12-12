# A1 placement check: instructions for agents

This repo produces the item set for the Lingoda A1 check: 83 scored items plus 12 solved examples (tasks 2–13; task 1 is fixed). The deliverable is an Excel sheet in `out/`.

## Always

- **Follow `PROCESS.md`.** Before writing or checking anything, read `BRIEF.md` (how to write items), `REQUIREMENTS.md` (which items), `FORMAT.md` (the JSON you write) and `research/brief-check.md` once it exists.
- **The brief decides.** `research/brief-check.md` only resolves gaps and contradictions in the brief; it never overrides it. Priority order from the brief: clarity, then reliability, then cheat resistance.
- **`BRIEF.md` and `REQUIREMENTS.md` are the user's text, verbatim.** Never edit them. Put proposed changes in `research/brief-check.md`.
- **Don't move items.** Task, lesson and points of each row are fixed. Ids come from `python3 -I tools/reqs.py`.
- Talk to the user in English. German material is German; instructions are English.
- Run scripts with `python3 -I tools/<script>.py …`. Usage is in each file's docstring.
- Commit at the end of each stage. No GitHub remote yet: ask the user for one before the container is reclaimed.

## Sources

- `sources/*.txt`: text of the Goethe Start Deutsch 1 Modellsatz and the telc A1 Übungstest 1 (PDFs alongside). Use them for text lengths, instruction patterns and distractor styles. Never copy their items.
- The Lingoda A1.1 sample questions and the Lingoda chapter contents are **not** available. Judge level from the lesson objective, the chapter order (A1.1 Kap. 1–12, then A1.2 Kap. 1–12) and the Goethe A1 word list (`sources/goethe-a1-wortliste.txt` if present).
