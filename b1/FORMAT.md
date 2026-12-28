# B1 item format

One file per section: `b1/items/section-NN.json` (NN = 01 … 12). UTF-8, real umlauts. "Rule N" = the brief's "Rules from the A1 run" (1–20). Ids and rows come from `python3 -I b1/tools/reqs.py`.

## 1 Section file

```json
{
  "section": 6,
  "format": "Four short texts, 3 options per question",
  "format_reason": "As suggested.",
  "section_instruction": "Read the text. Choose a, b or c.",
  "rules": "You have 6 minutes. There are 4 short texts and 6 questions.",
  "parts": null,
  "materials": [ … ],
  "examples": [ … ],
  "items": [ … ]
}
```

- `section_instruction`: shown once at the top, from §3. Short plain English, one action per sentence, no idioms or phrasal verbs (rule 19).
- `rules`: what the learner is told before the clock starts: time, number of plays, how long to speak or write, what counts (brief "Self-explanatory", point 3). For production: "Grammar and spelling don't count here, only the content."
- `parts` (sections 1, 11, 12 only): `{"A": {"format": …, "instruction": …, "rules": …}, "B": {…}}`. Items and examples carry `"part": "A"` or `"B"`. Hören 2 A and B have their own clocks (5 and 3 minutes).
- `format_reason` is required when the format differs from the suggestion in the brief ("Formats by section") or a draft is changed: one line.

## 2 Material

Every text and recording is a material, even when one item uses it.

```json
{
  "id": "S10-M2",
  "kind": "audio",                 // "text" | "audio"
  "situation": "Lea ruft ihren Kollegen an.",   // one German line shown above the text / play button
  "plays": 2,                      // audio: 1 or 2 (2 by default; 1 only for announcements and very short lines)
  "duration": 32,                  // audio: seconds for ONE play at natural speed
  "content": "Lea: Hallo Ömer, …\nÖmer: …",
  "people": ["Lea Brandt: calls", "Ömer Yıldız: colleague"]
}
```

- **Names:** each name belongs to one person in the whole test (rule 11), including first names. List every named person in `people` ("Name: role"). Vary names; include names from the learners' countries (the Philippines, India, Tunisia, Morocco, Colombia, Uzbekistan, …). Use only the names you were assigned (see `b1/names.md`).
- Audio `content` is the exact script; every line starts with the speaker and a colon. Numbers as spoken words.
- Quotes only with a clear lead-in, never nested (rule 9).
- Sizes (validator): Lesen 1 text 50–100 words · Lesen 2 article 200–260 words in 3 paragraphs separated by a blank line · forum post 50–70 words (one material per post) · Sprachbausteine email 110–150 words with gaps `(1)` … `(8)` (example gap `(0)` goes in the example's own short text) · Hören 1 recording 25–40 s, all Hören 1 audio × plays ≤ 240 s · Hören 2A 60–90 s, or 3 statements of 20–30 s · Redemittel line ≤ 12 words, about 5 s · listen-and-type sentence 8–12 words · Sprechen 1 B voice message ≤ 20 s.
- A material used only by an example gets an id ending in `-EX`.

## 3 Standard instructions

| Action | Instruction |
|---|---|
| Gap in a sentence | Read the sentence. Choose the word that fits: a, b or c. |
| Words in order | Put the words in the right order. |
| Short texts | Read the text. Choose a, b or c. |
| Headlines | Read the article. Which heading fits the paragraph? Choose a, b or c. |
| Forum | Read the posts. Choose a, b or c. |
| Gaps in an email | Read the email. Choose a, b or c for each gap. |
| Listening, choice | Read the question. Then listen. Choose a, b or c. |
| Redemittel | Read the three answers. Then listen. Choose the best answer. |
| Listen and type | Listen. Type the sentence. |
| Speak (card) | Read the card. Then press record. Answer in German. |
| Speak (voice message) | Read the card. Then listen to the message. Press record and answer in German. |
| Write | Read the message and the card. Write your answer in German. |

If a section needs other wording, keep it to the same pattern and explain in `format_reason`. Never put the answer or harder German in an instruction (rule 20).

## 4 Item

```json
{
  "id": "2023R-a",                 // from reqs.py; examples "example-6", "example-1B", …
  "version": 1,                    // +1 on every change after the first check
  "lesson": "2023R",
  "part": null,                    // "A" / "B" in sections 1, 11, 12
  "fs": "le_det",                  // sub-skill tag from the requirements
  "fs_note": "",                   // global/detail swap inside the section: one line why
  "response": "mc",                // mc | true_false | gap_typed | word_order | choose_reaction | listen_type | written_reply | spoken_reply
  "material": "S06-M3",
  "paragraph": null,               // headline items: 1, 2 or 3
  "question": "Was müssen Firmen für die Aktion zuerst tun?",
  "options": {"a": "…", "b": "…", "c": "…"},
  "tokens": null,                  // word_order: 4–8 tokens, shown shuffled
  "instruction": "Read the text. Choose a, b or c.",
  "answer": "b",                   // choice: letter. Typed: list of really different accepted answers (§5)
  "wrong_options": {"a": "…why wrong…", "c": "…"},
  "wrong_option_sources": {"a": "text", "c": "text"},   // reading/listening: "text" or "none"; at most one "none" (rule 3)
  "global_evidence": "",           // global items: which parts of the text together give the answer, and why no single sentence does
  "people": [],                    // items WITHOUT a material (gap sentences, cards): every named person, "Name: role" (rule 11)
  "lesson_words": [],              // words the item needs that are outside the Goethe B1 list (lesson vocabulary)
  "time": 45,                      // seconds a solid B1 learner needs, incl. its share of reading/listening
  "clarity_check": "…",
  "cheat_check": "…",
  "notes": "",
  "change_log": [],
  "open_questions": [],            // for the project owner
  "course_team_questions": []      // only the Lingoda course team can answer (is X taught in chapter Y?)
}
```

### Choice items

- **3 options**, true/false at most 2 per section (options `richtig` / `falsch`).
- **Grammar and Wortschatz:** `question` is the sentence with one gap written `___`, at most 15 words (gap = 1 word). All three options are real forms; exactly one is correct in the sentence; none of the wrong ones is also grammatical and sensible (rules 12–13: read each into the sentence). Wrong options vary what the sub-skill names: a `gr_modal` item varies the modal or construction, never a case ending. Wortschatz: test use in context, never definitions.
- **Reading and listening (rules 1–7):** no word matching; key words not in the text where avoidable (if they are, a wrong option is too); every wrong option from the text or recording (at most one "none"); switch number format between text and options; inferences fully stated; exactly one option right against the whole text; one plain question with every condition inside it, no situation lines per item on shared texts.
- **Global vs detail:** global = main point, purpose, overall opinion; fails if one sentence contains the answer. Detail = one fact; fails if it needs the whole text. Where a text or recording has both, the global question comes first. Global items fill `global_evidence`.
- **Listening options at most 8 words.** Redemittel reactions at most 12 words.
- **Questions follow the order of the text or recording.**

### choose_reaction (Redemittel)

Material = the one line the colleague or friend says (audio, plays 2). `question` = "Was antworten Sie?" Options = three written reactions (≤ 12 words). The key does what the lesson teaches (gives a reason, a consequence, a contrast, stays vague or gets specific, disagrees politely, shows regret or thanks); wrong reactions do something else or don't fit the line. Nothing on screen gives away the key without the audio: all three reactions must be plausible replies to *some* line on the topic.

## 5 Accepted answers (gap_typed, word_order, listen_type)

The grader ignores case, punctuation and extra spaces; ä = ae, ö = oe, ü = ue, ß = ss; digits = number words; the rater accepts misspellings that don't change the word. List only answers that really differ (other words, other orders, optional words). Word order: lowercase the first token unless it's a noun or name; no punctuation tokens; list every grammatical order. Listen and type: `answer` = [the exact sentence]; scored 1 / ⅔ / ⅓ / 0 by the existing grader.

## 6 Production items (spoken_reply, written_reply)

```json
"card": {
  "situation": "Your friend Jonas sends you a voice message.",   // English; null if the action says it all
  "action": "Reply to Jonas in German.",                         // names the action AND the person (brief point 4)
  "german": null,                                               // the German line on the card (Sprechen 2, Schreiben); null for Sprechen 1
  "note": "Your answer doesn't have to be true."
},
"checklist": ["Say where you would like to live, and why.", "Politely disagree with Jonas: not everything is better in a big city."],
"point_checks": ["Counts if …", "Counts if …"],                 // one per checklist line: exactly what a rater accepts
"scoring_parts": [{"point": 1, "lesson": "1104S", "fs": "ko_sich", "points": 1},
                  {"point": 2, "lesson": "3031X", "fs": "ko_reag", "points": 1}],
"speak_seconds": 40,                                            // spoken: max length of the one take
"words_target": null,                                           // written: 80 for the email, null for the card
"rubric_examples": {"2": {"answer": "…", "why": "…"}, "1": {…}, "0": {…}},
"point_examples": null,                                         // email only, see below
"answer": "…"                                                    // the full-points model answer (same as the top rubric example)
```

- **Checklist:** ☐ one line per content point, English, starts with a verb ("Describe …", "Say …", "Explain why …", "Suggest …"). No slashes or alternatives (rule 15). Personal content where it fits (brief "Cheating", point 4). Order is free (rule 16).
- **Card note** "Your answer doesn't have to be true." on every production card and example.
- **No label that claims more than is true** above the checklist (rule 14). The platform shows "Your answer should:" above it; don't add other labels.
- **Sprechen 1 B:** no German words on screen; the play button comes after the card and checklist; message ≤ 20 s, 2 plays; one take of up to 40 s.
- **Scoring** (shown to raters, never to learners on scored items):
  - 1-point cards (Sprechen 1 A, Sprechen 2): both points = 1, one = ½, none = 0. `rubric_examples` keys `"1"`, `"0.5"`, `"0"`.
  - Sprechen 1 B and the Schreiben card (2 points): 1 per checklist point. Keys `"2"`, `"1"`, `"0"`.
  - Email (6 points): 2 / 1 / 0 per content point; under 40 words at most 1 per point. Keys `"6"`, `"3"`, `"0"` (whole emails), plus `point_examples`: a list of three dicts (one per content point) with keys `"2"`, `"1"`, `"0"`, each `{answer, why}` (rule 17).
  - Grammar, spelling and pronunciation are not scored, only where they block understanding.
  - Full-points examples are natural B1 German, not padded. Speaking times fit the task (rule 18).
- `scoring_parts` maps every checklist point to its requirement row: the points add up to the item's points, and every lesson of the item's rows appears.

## 7 Examples

Same fields as an item, id `example-<section>` (`example-1A`, `example-1B`, `example-11A`, `example-11B`, `example-12A` = email, `example-12B` = card), fully solved, unscored, on another topic than the items, same response format as the items of its section or part. `lesson` and `fs` may be null. The screen shows "Example answer: choose your answers like this." (or write / say / type): put that line in `example_label`. Production examples show the full answer and a tick per checklist point.

## 8 Check records

`b1/checks/section-NN.json` = `{"section": N, "rounds": [{"round", "stage", "item", "version", "verdict", "reason", "fixed_in_version", "blind_answer", "q": {…}}]}`, one row per item per round, appended, never overwritten. `verdict`: `pass` / `sent back` / `fixed by checker`. `q` keys: `self_explanatory`, `fair_load`, `tests_lesson_and_subskill`, `level`, `one_answer`, `needs_material`, `a1_rules`, `benchmark_difficulty`, `cheat_ok`, `accepted_complete` (true / false / null).

Red team: `b1/checks/redteam.json` = `{"rounds": [{"round", "item", "version", "level": "holds" | "risk accepted" | "fix needed", "why", "fix", "fixed_in_version"}]}`.
