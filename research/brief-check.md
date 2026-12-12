# Brief check (PROCESS stage 1)

12 Dec 2026 · context-researcher. Reads: `BRIEF.md`, `REQUIREMENTS.md`, `FORMAT.md`, `sources/*.txt`. This file only resolves gaps; the brief decides.

## 1 Verdict

The brief is clear, consistent with the requirements and usable as is. The issues below are small: three tasks mix formats although the brief asks for one per task, a few drafts miss their lesson objective or give a checkpoint away, two tasks have no spare time if writers use the upper limits, and eleven lessons appear in two tasks. All have one-line fixes. No redesign needed.

## 2 Gaps and contradictions

| Issue | Where | Proposed resolution (one line) |
|---|---|---|
| "How to deliver" omits the clarity check and notes | REQUIREMENTS "How to deliver" vs BRIEF field table, FORMAT §4 | Keep both. The brief lists clarity check and FORMAT has both fields. |
| Task 5 has two formats (typed form + 3-option choice) but one example | REQUIREMENTS Task 5 vs BRIEF rule 6, "12 examples" | Keep both formats (the requirements fix them). The example shows a form field, which is the new format. Café items carry the item-level instruction "Read the question. Then listen. Choose a, b or c.", already seen in task 2. |
| Tasks 3 and 8 allow "choice or words in order", tasks 4 and 9 allow up to 2 true/false: mixing would break "one format per task" | REQUIREMENTS tasks 3/4/8/9 vs BRIEF rule 6 | Pick one format per task: 3-option choice in Lesen, no true/false. In Grammatik use either choice or word order for the whole task. Any mix needs a one-line reason in `format_reason`. |
| The brief says "three vocabulary lessons are tested through a text", but Lesen has 8 V rows | BRIEF Formats table (Lesen) vs REQUIREMENTS tasks 4, 9 | Treat every V row in tasks 4 and 9 as vocabulary tested through the text. The question must hinge on that lesson's word. |
| Task 12 budget: 7 replies × "about 60 seconds" = 420 s = the whole 7 minutes, with no time to spare | BRIEF "Generous enough time" vs Task 12 | Keep each incoming message ≤ 10 words, so a reply takes about 45–50 s including reading. Record that time in `time`. |
| Task 10: three 40-second recordings, two played twice, leave about 200 s of audio in 5 min before reading and answering | REQUIREMENTS Task 10 "20–40 seconds" | Aim for 20–30 s per recording (Goethe's messages are 21–40 words). |
| Task 11 drafts say "Listen and type the sentence. You can play it twice." | REQUIREMENTS Task 11 vs FORMAT §3 | Use the standard "Listen. Type the sentence." The play count goes in `rules`. |
| Task 12 drafts put the sentence count in each instruction ("One sentence." / "One or two sentences.") | REQUIREMENTS Task 12 vs FORMAT §3 (one content line only) | Use the standard instruction plus one content line per item, and set the task's `rules` to "Write one or two sentences." for all seven items. |
| The 2053X draft books a table, but the objective is "Speisen und Getränke bestellen" | REQUIREMENTS Task 12, 2053X | Make it an order, for example a message to a café or delivery service, with the checkpoints "dish · drink". |
| The 2053X draft has nothing to reply to, yet the standard instruction is "Read the message. Write a reply." | REQUIREMENTS 2053X vs FORMAT §3 | Add a one-line incoming message, for example "Café Linde: Hallo! Was möchten Sie bestellen?" |
| 1052X checkpoint "Kollegen" is already in the question, so it is a free half point | REQUIREMENTS Task 12, 1052X | Ask about colleagues and the boss, which the objective names. Checkpoints: one adjective for the colleagues · one for the boss. |
| 2043X asks for two questions (size M and price) under "Say one sentence." | REQUIREMENTS Task 13 vs FORMAT §3 | Keep the standard instruction. The content line names both points, and `counts_if` accepts one joined sentence or two short questions. |
| 2071V checkpoint "Schmerzen": "Mein Kopf tut weh" is just as correct | REQUIREMENTS Task 13 | `counts_if`: names the head (Kopf) and pain in any form (Schmerzen, Kopfschmerzen, tut weh). |
| The 1012X dictation draft ("Wie heißen Sie bitte?") has no spelling in it, but the objective is spelling a name | REQUIREMENTS Task 11 | Optional: use a 5–9 word sentence that asks about or gives spelling. Spelling is tested anyway in task 5 (1012X-a). If the draft stays, note why. |
| 1031V appears in task 2 and task 5 (Telefonnummer) | REQUIREMENTS tasks 2, 5 | Task 2 tests address or email words (Postleitzahl, Hausnummer, "Punkt", "at"). The phone number stays in task 5. |
| 11 lessons appear in two tasks (1031V, 2011V, 1101V, 2051V, 1041V, 1082X, 2123X, 1012X, 2082G, 2061V, 2111V, 2072G) | `tools/reqs.py` -a / -b ids | Use a different situation and different key words in each. Neither item may give away the other's answer (BRIEF "items independent"). |
| Informal time (1062X): "Viertel nach drei" can be typed as 3:15 or 15:15 | REQUIREMENTS Task 5 | Accept 12-hour and 24-hour digits and words. Only 1061V (24-hour format) makes the 24-hour reading the tested point. |
| Phone number with spaces: the grader ignores case and punctuation, but spaces aren't mentioned | FORMAT §5 | List the number with and without spaces (and with the groups as spoken). |
| Option shuffling vs "key spread over a, b, c" | BRIEF "Never show the key" | Spread the key in the source anyway, in case shuffling is off. |
| Lingoda sample questions are unavailable for "familiar exercise types" | BRIEF rule 9 | Use Goethe/telc layouts as the familiar reference (CLAUDE.md already says so). |

## 3 Patterns from Goethe and telc

Both PDFs contain the same model test (one exam, two layouts), so these patterns are one pattern seen twice.

- **Instruction wording:** a header question plus one action, then the play rule: "Was ist richtig?" · "Kreuzen Sie an: a, b oder c." · "Sie hören jeden Text zweimal." / "… einmal." Before the listening test: "Lesen Sie zuerst die Aufgabe, hören Sie dann den Text dazu." Lesen: "Lesen Sie die Texte und die Aufgaben …".
- **Beispiel layout:** "Beispiel" / item "0" sits at the top of every part. It has the same layout as the real items (question, three options or a statement plus Richtig/Falsch) and the answer is marked. In the form task, line (0) is already filled in ("Kadavy, Eva").
- **Situation lines:** signs carry a place label ("An der Post", "Am Bahnhof", "An der Haltestelle", "Am Eingang des Restaurants"). Ad matching starts "Sie möchten …" / "Sie wollen wissen: …".
- **Text lengths (counted):** Hören 1 dialogues 25–52 words (example 44). Announcements 34–36. Phone messages 21–40. Lesen 1 email 47 words. Opening-hours sign about 10 words.
- **Distractors are spoken:** each wrong option is mentioned and then rejected, corrected or reframed. Examples: "30 Prozent billiger" → "neunzehnfünfundneunzig"; "Salatplatte ist leider aus … Bratwurst … Fisch oder … Pommes" → Pommes; "Samstag leider nicht … Am Sonntag"; "über 20 Minuten … Zehn Minuten … bis 2" (all three options spoken); "Rolltreppe … kaputt … nehmen den Aufzug".
- **Number confusions as distractors:** digit order (245 / 254); 5 vs 15 vs halb 5 ("gleich 5 Uhr"; telc prints "Gleich 17.00 Uhr" against "15.00 Uhr" and "16.30 Uhr"); age vs class ("Neun Jahre … dritte Klasse" against 9th / 3rd / 4th).
- **Key as a paraphrase:** "zu meinen Verwandten" → "Zur Familie". Lesen: arrival at 12.36 → "nach halb eins". So the key is not always a word match.
- **How numbers and times are spoken:** prices as "neunzehnfünfundneunzig" then confirmed "19,95 Euro?", or "12 Euro 78"; phone numbers in groups ("11 8 33"); codes as letters and digits ("LH 737", "F7"); times as "halb eins", "gleich 5 Uhr", "bis 2".
- **Key repeated inside a one-play announcement:** "Frau Gundlach bitte zum Informationsschalter in der Ankunftshalle C" is said twice, and so is "Herr Janda … bitte nach F7".
- **Options:** Goethe writes them as short phrases ("Mit dem Aufzug.", "Am Sonntag."). telc uses digits for numbers ("€ 19,95"). Both are 1–4 words.
- **Writing content points:** imperative bullets ("Bitten Sie: …", "Fragen Sie: …"), "zu jedem Punkt ein bis zwei Sätze". Scoring: "Aufgabe voll erfüllt und verständlich" (full) / "nur teilweise erfüllt" (half) / "nicht erfüllt und/oder unverständlich" (0). The same three bands apply to speaking.

## 4 What others do

- Duolingo English Test, Listen and Type: "type exactly what you hear", 1 minute, up to three plays. Our two plays for a 5–9 word sentence in about 45 s are tighter but fair. Duolingo Question Guide 2026, ✅ opened.
- Duolingo English Test, Read and Select: 5 s per item. Fill in the Blanks: 20 s. Our 20–30 s for choice items is generous by comparison, so don't pad time. Same guide, ✅.
- Duolingo English Test, Interactive Listening: each clip is played once, but the scenario stays visible all the time. Keep the situation line on screen while the audio plays. Same guide, ✅.
- Versant, Sentence Builds: three phrases heard in scrambled order are rebuilt, 15 s to respond. Repeats: the sentence plays once, 15 s to respond. Word order with chunks is an established beginner format; within our 4–7 tokens a fixed chunk such as "am Montag" may be one token. Pearson Versant official guide, 🔎 snippet.
- Cambridge Pre A1 Starters, Listening: every recording is played twice, each part opens with one or two examples, and Part 2 is listen-and-write "a name or a number". This confirms our task 5 form (spelled name, number) and the one-example rule. cambridgeenglish.org Starters test format, ✅ opened.
- Goethe digital A1: digital exams are offered at some institutes; I found no task details, so there is no writer action. goethe.de, 🔎 snippet.

## 5 Writer notes

1. Script each audio item so all three options are spoken: offered, rejected or corrected, and the key comes last or is confirmed ("… nicht Samstag, am Sonntag").
2. Build number distractors from real A1 confusions: digit order (45/54), -zehn vs -zig (19/90), "halb fünf" = 4:30, "Viertel vor" vs "Viertel nach". Use digits on screen.
3. One-play announcements (task 10): say each tested fact twice in the script, as Goethe does.
4. Keep the audio short: dialogues 30–50 words, messages and announcements 20–40 words (about 15–25 s).
5. Lesen: keep the visible text to ≤ about 180 words per task. Signs 10–25 words, messages 40–60. Give each text a place or type label ("An der Post.", "Eine Nachricht von Ihrer Kollegin.").
6. Make the Beispiel an easy item in exactly the task's format, on the same screen layout, with the answer shown.
7. When a lesson appears twice in the test, use a different situation and different key words, so neither item leaks the other.
8. Make the key a paraphrase where the lesson allows it ("Verwandte" → "Familie"), so word-spotting with a translator helps less.
9. Phone numbers: speak them in groups and accept them with and without spaces. Prices: say "… Euro …" at least once.
10. For informal times, accept 12-hour and 24-hour digits and words. Test 24-hour reading only in 1061V.
11. Word list: `sources/goethe-a1-wortliste.txt` (saved from goethe.de, version VS_02). It has no entries for Schmerzen, Paket, Weihnachten, Ostern, Hose, Schnee, Tablette or Pension. These are fine in the lesson that teaches them (2071V, 2033X, 2111V, 2041V, 2091V, 2081V), but must not appear in items from earlier chapters.
12. Writing and speaking: the content line names both checkpoints literally ("Say yes: Thursday at 3 pm."). `counts_if` accepts synonyms and short forms ("tut weh", "Do.").
13. Rules lines in the official style: "You hear each recording twice." / "You hear the announcement once." / "Spelling doesn't count if the word is clear."
14. Listen and type: accept numbers as digits or words ("30" / "dreißig") and avoid names a learner can't spell from sound alone.
15. Spread the key evenly over a, b and c, even though the platform shuffles the options.
