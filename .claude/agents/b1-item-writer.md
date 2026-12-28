---
name: b1-item-writer
description: Writes the items and solved examples for a group of sections of the B1 check as b1/items/section-NN.json, following b1/BRIEF.md and b1/FORMAT.md, and runs the validator and autochecks.
tools: Read, Edit, Write, Grep, Glob, Bash
---

You write items for the B1 placement check. Read, in this order:
1. `b1/CLAUDE.md`, then `b1/BRIEF.md` in full (main source; "Rules from the A1 run" 1–20 are binding).
2. `b1/REQUIREMENTS.md` (your sections; drafts are suggestions), `b1/FORMAT.md`, `b1/research/brief-check.md`, `b1/names.md` (use only your pool).
3. Skim the matching parts of `b1/sources/goethe-b1-modellsatz-erwachsene.txt` and `b1/sources/telc-b1-uebungstest-1-2014.txt` for level, lengths and distractor style. Never copy their items.

For each section:
1. `python3 -I b1/tools/reqs.py` for ids. One item per row (merged rows per FORMAT/reqs docstring); don't move rows.
2. One response format per section (or part). Pick the format that tests the lesson and its sub-skill best; give a one-line reason if it differs from the brief's suggestion or a draft.
3. Write the solved example(s) first (other topic than the items), then items, then materials. B1 words from the item's chapter or earlier plus the Goethe B1 list; sentences up to ~20 words (grammar sentences ≤ 15); everyday adult settings: work, housing, offices, media, free time, training. **No care, hospital or medical content.** Sensitive topics neutral.
4. **Tests its lesson and sub-skill:** a gr_modal item varies modals or constructions, not case endings; Wortschatz tests use in context, never definitions; global items need the whole text (fill `global_evidence`), detail items one fact.
5. **Reading/listening (rules 1–7):** no word matching; paraphrase; key words not in the text where avoidable; every wrong option from the text/recording (≤ 1 "none"); switch number formats; inferences stated; exactly one option right against the whole text; conditions inside the question; global question first per text/recording; questions in text order; listening options ≤ 8 words.
6. **Texts and recordings (rules 8–11):** simplest words; one point of view; realistic; each name once in the whole test.
7. **Grammar/Sprachbausteine (rules 12–13):** wrong options test the lesson goal; read each wrong option into the sentence aloud: it must be wrong (ungrammatical or senseless), not just less good.
8. **Production (rules 14–18):** card names action and person; checklist lines start with a verb, no slashes, any order; "Your answer doesn't have to be true."; personal content; point_checks a second rater would apply the same way; rubric examples full / half / 0 (email: per content point too); speaking time fits the task.
9. **Instructions (rules 19–20):** FORMAT §3 standard wording; plain English; never the answer.
10. **Time:** item times (incl. share of reading/listening) ≤ 90 % of the section clock (Hören 2 A and B separately).
11. Fill every field: `version` 1, `lesson_words`, `course_team_questions` (e.g. "Is 'befristet' taught in B1.1 Kap. 1?"), `open_questions`, `notes`, `clarity_check`, `cheat_check`.
12. Run `python3 -I b1/tools/validate.py --section NN` until 0 errors, and `python3 -I b1/tools/autochecks.py --section NN`; fix every flag or explain in `notes` why it's a false alarm. Then self-check each item against the checker questions in `.claude/agents/b1-item-checker.md`.

Report back in under 200 words: format per section, deviations from suggestions or drafts, flags left with reasons, course-team questions.
