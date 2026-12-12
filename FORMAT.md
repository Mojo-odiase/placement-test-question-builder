# Item format (v2, after run-1 feedback)

One file per task: `items/task-NN.json` (NN = 02 … 13). UTF-8, real umlauts in German text. Rules referred to as "FB A1" etc. are in `feedback/run-1.md` Part 2.

## 1 Task file

```json
{
  "task": 5,
  "format": "Form from audio (4 typed fields) + café conversation (3 options)",
  "format_reason": "As suggested.",
  "task_instruction": "Read the form. Then listen. Type the missing information.",
  "rules": "You hear each recording twice. You have 5 minutes.",
  "scoring_explanation": null,
  "materials": [ … ],
  "example": { … item, "id": "T05-example" … },
  "items": [ … ]
}
```

- `task_instruction`: shown once at the top of the task, from §3. Short, plain English, one action per sentence; no idioms or phrasal verbs (it is translated into Spanish and Uzbek, FB F21).
- `rules`: what the learner is told before the task starts (plays, time, what counts). One or two short sentences.
- `scoring_explanation` (tasks 12 and 13 only): shown under the example only, in plain English: one tick per check, "= 1 point", then what 1, ½ and 0 mean. Never shown on scored items.
- `format` / `format_reason`: the reason is required when the format differs from the suggestion in `REQUIREMENTS.md`.

## 2 Material (shared text or recording)

Every text or recording is a material, even if only one item uses it. Materials appear once on the Materials sheet; item rows only reference the id.

```json
{
  "id": "T09-M2",
  "kind": "text",                 // "text" | "audio"
  "situation": "Eine Anzeige im Internet.",
  "plays": null,                  // audio only: 1 or 2
  "content": "Pension Seeblick\nEinzelzimmer: 45 € pro Nacht\n…",
  "time": 30,                     // reading time, or total listening time incl. all plays
  "people": ["Kemal: leaves the voicemail", "Ines: receives it"]   // every named person and their role
}
```

- **Names:** each name belongs to one person in the whole test (FB B11). List every named person in `people`; the validator checks that no name is used in two materials.
- Audio `content` is the exact script; every line starts with the speaker and a colon. Spelled letters with dashes (`O – K – A`). Numbers as spoken words.
- Quoted speech only with a clear lead-in ("Die Ärztin sagt: …"), and never in a way that changes who "Sie" or "ich" is (FB B9).
- Text `content` is exactly what the screen shows. Form tasks: the empty form goes in an extra `form` field.
- A material used only by the example gets an id ending in `-EX`. Its time counts towards the task budget.
- Lesen texts 30–80 words; Sprachbausteine email 60–90 words with gaps `(1)` … `(6)` and the example gap `(0)`.

## 3 Instructions

### Task instructions (standard wording)

| Action | Task instruction |
|---|---|
| Choose, on screen | Read. Choose a, b or c. |
| Choose, audio | Read the question. Then listen. Choose a, b or c. |
| Choose a picture | Read. Choose picture A, B or C. / Read the question. Then listen. Choose picture A, B or C. |
| Gap in a text | Read the email. Choose a, b or c for each gap. |
| Words in order | Put the words in the right order. |
| Form from audio | Read the form. Then listen. Type the missing information. |
| Listen and type | Listen. Type the sentence. |
| Choose the best reply | Read the message. Choose the best reply. |
| Write a reply | Read the message. Write a reply. |
| Speak | Read the card. Press record. Answer in German. |

### Item instruction

`instruction` is the item-level instruction, in its own column. For choice items it is usually the same as the task instruction. For production items it is the card (see §6). Never put the answer or harder German in an instruction (FB F22).

## 4 Item

```json
{
  "id": "2083X-a",                // from tools/reqs.py; example: "T09-example"
  "version": 1,                   // +1 on every change after the first check
  "lesson": "2083X",
  "response": "mc",               // mc | mc_picture | choose_reply | true_false | gap_typed | word_order | listen_type | written_reply | spoken_reply
  "material": "T09-M2",
  "situation": null,              // only for items with their OWN material (not shared). Conditions go into the question (FB A7).
  "question": "Was kostet ein Zimmer mit Balkon pro Nacht?",
  "options": {"a": "fünfundvierzig Euro", "b": "neun Euro", "c": "achtundsechzig Euro"},
  "pictures": null,               // mc_picture: {"a": "one-line drawing brief", "b": …, "c": …}
  "tokens": null,                 // word_order: 4–7 tokens, shuffled
  "card": null,                   // choose_reply / written_reply / spoken_reply, see §6
  "instruction": "Read. Choose a, b or c.",
  "time": 20,
  "answer": "c",                  // choice: one letter. Typed: list of the really different accepted answers (§5)
  "wrong_options": {"a": "45 € is the Einzelzimmer, which has no balcony.", "b": "9 € is breakfast per person."},
  "wrong_option_sources": {"a": "text", "b": "text"},   // "text" (in the text/recording) or "none"; at most one "none" (FB A3)
  "lesson_words": ["Doppelzimmer", "Balkon"],            // words from the assigned lesson that are not in the Goethe A1 list
  "clarity_check": "…",
  "cheat_check": "…",
  "notes": "Current reasons for choices the checker should know.",
  "change_log": ["v2: question now asks for the balcony room (two-step lookup) after checker round 1: price question was guessable."],
  "open_questions": [],
  "course_team_questions": ["Is 'Doppelzimmer' taught in A1.2 Kap. 8?"]
}
```

### Choice items (mc, mc_picture, true_false)

- Options 1–4 words (choose_reply excepted). Exactly one option is right against the **whole** text (FB A6).
- **No word matching (FB A1, A2):** if a question word appears in the text next to exactly one option, rewrite: paraphrase, opposite, two-step lookup or picture. The key's own words should not be in the text where avoidable; if they are, at least one wrong option is in the text too.
- **Wrong options come from the text or recording** (corrected number, other room, sold-out dish, room number); at most one option per item that is in neither (FB A3). Record this in `wrong_option_sources`.
- **Number format switches (FB A4):** digits in the text → options in words; numbers spoken in audio → options may be digits.
- **Inferences fully supported by the text (FB A5).**
- Grammar and Sprachbausteine: wrong options test the lesson goal (different verbs in correct form for "möchte", not wrong endings), and none is also grammatical and sensible (FB C12–13).

### Picture options (mc_picture, FB D14–16)

- The German text or recording carries the question; exactly one correct picture; wrong pictures come from the text; one clear object per picture; no words in or under pictures; alt text "Bild A/B/C" (automatic).
- `pictures`: one-line drawing brief per option, e.g. "white long-sleeved shirt, front view".
- Good subjects: rooms and furniture, clothes and colours, food, transport, weather, accommodation, body and health, simple actions. Don't use pictures if the question gives the answer away ("Welches Hemd …?" with three shirts).

## 5 Accepted answers (gap_typed, word_order, listen_type)

The grader applies these rules to every typed answer, so **don't list variants they cover**:

> Case, punctuation and extra spaces are ignored. ä = ae, ö = oe, ü = ue, ß = ss. Digits = number words (17 = siebzehn). Misspellings that don't change the word are accepted by the rater.

List only answers that really differ: other words, other word orders, other time formats ("halb fünf" / "16:30" / "4:30"), with or without an optional word. The validator warns when two listed answers are equal under these rules.

- Word order: lowercase the first token unless it's a noun or name; no final punctuation token; list every grammatical order.
- Listen and type: `answer` = [the exact sentence]; scoring 1 / ⅔ / ⅓ / 0 by the existing grader.

## 6 Word cards (choose_reply, written_reply, spoken_reply)

```json
"card": {
  "situation": "Your friend Fatma sends you a message. Today is Wednesday.",
  "action": "Say yes and suggest a time.",
  "german": "Hast du diese Woche Zeit für einen Kaffee?",
  "words": ["morgen", "15 Uhr"]
}
```

- `situation` and `action`: short, plain English, one action (FB F21). `german`: the German message or quote. `words`: 1–2 plain German key words, no pairing ("Chef – jung") and no hints ("(gern)") (FB E17). Place names are key words (`München`, `Frankreich`).
- The line above the words is fixed by type: written_reply "Use these words to write a German reply"; spoken_reply "Use these words in your German answer"; choose_reply "The reply uses these words".
- **Scoring (written_reply, spoken_reply):** two checks. **Task:** the action is done in the learner's own words and is understandable. **Words:** the card words are used with the right meaning, in any order. Both = 1, one = ½, only copying the words = 0. Grammar, spelling and pronunciation are not scored.
  - `task_check`: one line saying exactly what counts as doing the action for this item.
  - `rubric_examples`: `{"1": {"answer": "…", "why": "…"}, "0.5": {…}, "0": {…}}`. The 1-point answer is a full, natural sentence using both words (FB E18, E20).
- **choose_reply:** all three replies use the card words; wrong replies fail the task (decline, wrong time, answer another question); numbers written as words; where possible the key needs a small inference ("today is Wednesday" + `morgen` → "am Donnerstag"); the two choice items cover different topics (FB E19). Options may be full sentences.

## 7 Example

Same fields as an item, id `T{NN}-example`, fully solved and unscored, same response format as the task's items. For tasks 12 and 13 the example shows the 1-point answer with one tick per check (`scoring_explanation`).

## 8 Check records

`checks/task-NN.json` holds one entry per check round and item, so every row names the item version it checked:

```json
{"task": 9, "rounds": [
  {"round": 1, "stage": "blind check", "item": "2083X-a", "version": 1, "verdict": "sent back",
   "reason": "Guessable from 'zwei Personen'.", "fixed_in_version": 2, "blind_answer": "c", "q": {"self_explanatory": true, …}},
  {"round": 2, "stage": "re-check", "item": "2083X-a", "version": 2, "verdict": "pass", "reason": "", "fixed_in_version": null, …}
]}
```

- `verdict`: `pass` / `sent back` / `fixed by checker` (a checker's clear-cut fix: bump the item `version`, add a `change_log` line, set `fixed_in_version`).
- Red team: `checks/redteam.json` = `{"rounds": [{"round": 1, "item": "…", "version": 1, "level": "holds" | "risk accepted" | "fix needed", "why": "…", "fix": "…", "fixed_in_version": null}]}`. Use `risk accepted` when the risk is real but the brief keeps the format (on-screen grammar, etc.); `fix needed` only when a concrete change would help without hurting clarity.
