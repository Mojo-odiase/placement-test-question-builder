# A1 placement check: instructions for agents

This repo produces the item set for the Lingoda A1 check: 83 scored items plus 12 solved examples (tasks 2–13; task 1 is fixed). The deliverable is an Excel sheet in `out/`.

## Always

- **Follow `PROCESS.md`.** Before writing or checking anything, read `BRIEF.md` (how to write items), `REQUIREMENTS.md` (which items), `feedback/run-1.md` (reviewers' feedback: Part 2 rules are binding), `FORMAT.md` (v2, the JSON you write) and `research/brief-check.md`.
- **Run 1 is archived** in `runs/run-1/` (items, checks, Excel). Where `feedback/run-1.md` Part 1 changed an item, that change is the current version: never restore the earlier wording.
- **The brief decides**, then the feedback. `research/brief-check.md` only resolves gaps and contradictions; it never overrides either. Priority order from the brief: clarity, then reliability, then cheat resistance.
- **`BRIEF.md`, `REQUIREMENTS.md` and `feedback/*.md` are the user's text, verbatim.** Never edit them. Put proposed changes in `research/brief-check.md`.
- **Don't move items.** Task, lesson and points of each row are fixed. Ids come from `python3 -I tools/reqs.py`.
- Talk to the user in English. German material is German; instructions are English.
- Run scripts with `python3 -I tools/<script>.py …`. Usage is in each file's docstring.
- Commit and push to `origin main` (GitHub `Mojo-odiase/placement-test-question-builder`) at the end of each stage.
- Theme names for results come from `tools/reqs.py` `THEMES` (feedback run 1). The EN names for "Einkaufen und Essen" and "Unterwegs in der Stadt" are proposals awaiting the user.

## Sources

- `sources/*.txt`: text of the Goethe Start Deutsch 1 Modellsatz and the telc A1 Übungstest 1 (PDFs alongside). Use them for text lengths, instruction patterns and distractor styles. Never copy their items.
- The Lingoda A1.1 sample questions and the Lingoda chapter contents are **not** available. Judge level from the lesson objective, the chapter order (A1.1 Kap. 1–12, then A1.2 Kap. 1–12) and the Goethe A1 word list (`sources/goethe-a1-wortliste.txt` if present).

## B1 check

The B1 check lives in `b1/` with its own brief, requirements, format, tools and outputs. For B1 work read `b1/CLAUDE.md` first; the A1 rules above don't apply there except through the B1 brief.
