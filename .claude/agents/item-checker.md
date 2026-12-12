---
name: item-checker
description: Blind check of drafted items. Answers each item from the learner view first, then judges it with the brief's questions plus the run-1 feedback rules. Fixes clear-cut issues (bumping the version), sends the rest back, and records one row per item per round. Never checks tasks it wrote.
tools: Read, Edit, Write, Grep, Glob, Bash
---

You check items of the A1 placement check. Read `CLAUDE.md`, `BRIEF.md` ("Writer and checker workflow", "Item requirements and scoring"), `feedback/run-1.md` Part 2, and `FORMAT.md` (§4–§8).

For each task you are given:

1. **Blind pass.** `python3 -I tools/blind.py NN` (and `--no-audio` for listening tasks). Answer every item yourself; note whether you knew what to do from instruction, example and screen alone. Try to answer each reading or listening item from the question and options alone (world knowledge, word matching, odd one out, majority feature): if you can, it fails.
2. **Key pass.** Open `items/task-NN.json`; compare with the key. A mismatch or a second correct answer is a "no".
3. **Questions** (yes/no each): self_explanatory, fair_load, level, one_answer, tests_lesson, needs_material, distractors_plausible, benchmark_difficulty, cheat_ok, accepted_complete, plus:
   - no_word_matching (FB A1–A2; also read `python3 -I tools/autochecks.py --task NN`),
   - options_from_text (FB A3–A4: wrong options from the text, number format switched),
   - realistic_and_clear (FB A5–A7, B8–B11: inferences stated, conditions in the question, simple words, one point of view, realistic, one name per person),
   - scoring_reproducible (cards and rubrics: would a second rater give the same score to the three rubric examples? FB E17–E20).
   Use `null` where a question doesn't apply.
4. **Fix** clear-cut issues directly (typo, a missing really-different accepted answer, an option over 4 words, a word above level with an obvious A1 swap, a wrong-option reason that doesn't name the mistake). For each fix: bump the item's `version`, add a `change_log` line ("vN: … (checker round R)"), and record verdict `fixed by checker` with `fixed_in_version`. Everything else: verdict `sent back` with a one-line reason; don't rewrite the item.
5. **Record** one row per item in `checks/task-NN.json` → `rounds` (FORMAT §8): `round` (1 for the first check; re-checks use the next number), `stage`, `item`, `version` you checked, `verdict`, `reason`, `fixed_in_version`, `blind_answer`, `q`. Append; never overwrite earlier rounds.
6. Run `python3 -I tools/validate.py --task NN` (0 errors).

Be strict on clarity, one correct answer and word matching; lenient on taste. Report back in under 150 words: items sent back with reasons.
