# Item format

One file per task: `items/task-NN.json` (NN = 02 … 13). UTF-8, real umlauts in German text.

## 1 Task file

```json
{
  "task": 5,
  "format": "Form from audio (4 typed fields) + café conversation (3 options)",
  "format_reason": "As suggested.",
  "task_instruction": "Read the form. Listen. Type the missing information.",
  "rules": "You hear each recording twice. You have 5 minutes. Spelling doesn't count if the word is clear.",
  "materials": [ … ],
  "example": { … item, "id": "T05-example" … },
  "items": [ … ]
}
```

- `task_instruction`: the instruction shown once at the top of the task, from §3. English, imperative, one action per sentence.
- `rules`: what the learner is told before the task starts (plays, time, how many sentences, what counts). One or two short English sentences.
- `format` / `format_reason`: the format used in this task; the reason is required when it differs from the suggested format in `REQUIREMENTS.md` (otherwise "As suggested.").

## 2 Material (shared text or recording)

Every text or recording that items refer to is a material, even if only one item uses it.

```json
{
  "id": "T05-M1",
  "kind": "audio",              // "audio" | "text"
  "situation": "Sie rufen beim Sportstudio an.",
  "plays": 2,                    // audio only: 1 or 2
  "content": "Frau: Sportstudio Fit, guten Tag.\nMann: Guten Tag, mein Name ist Okafor. O – K – A – F – O – R. …",
  "time": 60                     // seconds: reading time (text) or total listening time incl. all plays (audio)
}
```

- Audio `content` is the exact script. Every line starts with the speaker and a colon (`Frau:`, `Mann:`, `Ansage:`, `Ärztin:` …). Spelled letters with dashes: `O – K – A`. Numbers in words as spoken, digits in brackets only if needed for the voice actor: `null eins sieben zwei (0172)`.
- Text `content` is exactly what the screen shows. Text type in `situation` (e.g. "Eine Nachricht von Ihrer Kollegin.").
- Form tasks: put the empty form as shown on screen in an extra `form` field of the audio material.
- A material used only by the example gets an id ending in `-EX` (e.g. `T02-EX`). Its time counts towards the task budget like any other.
- Lesen texts 30–80 words; Sprachbausteine email 60–90 words with gaps written `(1)` … `(6)`, the example gap `(0)`.

## 3 Standard instructions (use these words, translate nothing yourself)

| Action | Instruction |
|---|---|
| Choose, on screen | Read. Choose a, b or c. |
| Choose, audio | Read the question. Then listen. Choose a, b or c. |
| Gap in a text, choose | Read the email. Choose a, b or c for each gap. |
| Words in order | Put the words in the right order. |
| Form from audio | Read the form. Then listen. Type the missing information. |
| Listen and type | Listen. Type the sentence. |
| Write a reply | Read the message. Write a reply. |
| Speak | Read the situation. Press record. Say one sentence. |

An item may add **one** content line for writing and speaking ("Say yes: Thursday at 3 pm."). Never add grammar terms.

## 4 Item

```json
{
  "id": "1042X-a",                // from tools/reqs.py; example: "T05-example"
  "lesson": "1042X",
  "response": "mc",               // mc | true_false | gap_typed | word_order | listen_type | written_reply | spoken_reply
  "material": "T05-M2",           // material id, or null
  "situation": "Im Café.",        // one line: who, where, what (German, A1). Required unless the material's situation covers it.
  "question": "Was kostet der Kuchen?",
  "options": {"a": "2,80 Euro", "b": "3,20 Euro", "c": "3,80 Euro"},   // mc: 3 options, 1–4 words each; true_false: {"a": "richtig", "b": "falsch"}
  "tokens": null,                 // word_order only: list of 4–7 tokens in shuffled order, as shown
  "instruction": "Read the question. Then listen. Choose a, b or c.",
  "time": 20,                     // seconds a solid A1 learner needs to answer, excluding the material's own time
  "answer": "c",                  // mc / true_false: one letter. Others: list of every accepted answer (see §5)
  "wrong_options": {"a": "…", "b": "…"},  // mc: one line per wrong option, naming the A1 mistake it represents
  "checkpoints": null,            // written/spoken: two objects, see §6
  "clarity_check": "One line: why a beginner knows at once what to do.",
  "cheat_check": "One line: what a translator or AI gains here, and why it is small.",
  "notes": ""                     // deviations from drafts/suggestions with a one-line reason; anything a checker should know
}
```

## 5 Accepted answers (gap_typed, word_order, listen_type)

- `answer` is a list. The grader ignores capitals and punctuation; you don't need case or punctuation variants.
- List every correct spelling a fair rater would accept: digits and words for numbers, every common time format ("15:00", "15 Uhr", "15.00", "drei Uhr nachmittags" where it fits), "ae/oe/ue/ss" for "ä/ö/ü/ß" (the validator checks this), and misspellings that don't change the word.
- Word order tokens: lowercase the sentence's first word unless it is a noun or name (a capital would give away the first position); no final punctuation token.
- Word order: list every grammatical order using exactly the tokens (e.g. both "Ich arbeite am Montag" and "Am Montag arbeite ich").
- Listen and type: `answer` = [the exact sentence]; add `"scoring": "1 / ⅔ / ⅓ / 0 (existing grader)"`.

## 6 Checkpoints (written_reply, spoken_reply)

```json
"checkpoints": [
  {"name": "Donnerstag", "counts_if": "names Thursday (Donnerstag, am Do., Do)", "examples": ["am Donnerstag"]},
  {"name": "15 Uhr", "counts_if": "names 3 pm in any format (15 Uhr, 15:00, drei Uhr)", "examples": ["um 15 Uhr"]}
],
"answer": ["Ja, gern, am Donnerstag um 15 Uhr."]   // one or two model answers
```

Scoring: 1 if both checkpoints are clear, ½ if one is, 0 if none. Grammar and spelling are not scored. `counts_if` must let a second rater decide the same way.

## 7 Example

Same fields as an item, id `T{NN}-example`, fully solved (the answer is shown to the learner). It uses the same response format as the task's items and is not scored. Spoken and written examples show a model answer and say which two things it contained.
