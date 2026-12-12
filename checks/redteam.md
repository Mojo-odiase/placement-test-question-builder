# Red team: translator + chatbot inside the task time

Learner view from `tools/blind.py NN` (and `--no-audio`), item files as of this run. Assumed phone round-trips: camera-translator overlay 8–12 s (aim, wait, read 1–3 lines); chatbot photo + question 15–25 s (snap, ask, wait, read); translate an L1 phrase and retype the German 25–35 s; phone dictation of heard audio: real time, but needs setup before the play and a speaker rather than headphones. There is no per-item timer, so a learner can borrow a task's slack for the items they cheat on: “available” below = item time + share of slack.

**Totals (83 items):** falls 59 · weak 14 · holds 10. Almost all `falls` are on-screen text and production items that the brief keeps on purpose (clarity first); for those the fix is **accept**. Four items have a giveaway that works with no phone at all (plus one 50 % blind guess, 2022G-a); each has a clarity-neutral fix.

## Worst 10

| # | Item(s) | Verdict | Why | Fix |
|---|---|---|---|---|
| 1 | 2072G-b | falls | Answerable without audio: of 'Sport / Zur Arbeit / Viel Tee', only tea is sensible doctor advice. | Options 'Tabletten nehmen / Viel Tee trinken / Spazieren gehen'; audio negates the other two ('Nehmen Sie keine Tabletten … gehen Sie heute nicht spazieren'). |
| 2 | 2011V-b | falls | Answerable without the text: only a table belongs in a kitchen. | 'Was ist alt?' a) das Sofa b) das Bett c) der Tisch. |
| 3 | 1011V-a | falls | 'Es ist Abend' → 'Guten Abend' by word-matching, no greeting knowledge needed. | Situation 'Es ist 20 Uhr. Sie kommen zu Frau Nowak.' |
| 4 | 1031V-a | weak | Key is the middle option (distractors each differ by one feature), so a blind guess finds it. | c → 'tinarossi@mail.com' (what the man actually says). |
| 5 | Task 6 (all 6 gaps) | falls | One photo → chatbot fills all six gaps in ~30 s: 6 points for one round-trip. | Accept (no format change stops it without hurting clarity). |
| 6 | Task 12 (all 7) | falls | Translating the L1 content line yields a full-score reply without reading the German message. | Accept: the brief requires the exact content; a cheat scores no better than an able learner. Compare task 12 with task 11 in the pilot. |
| 7 | Task 13 (all 6) | falls | Same as 12; one take doesn't help because the learner chooses when to press record. | Accept at item level. Platform option: a visible think-time limit before recording (not an item question). |
| 8 | Tasks 3 + 8 (16 grammar items) | falls | ~100–115 s slack per task gives ~35 s per item, enough for a chatbot round-trip on every item. | Accept (brief keeps on-screen grammar MC). Watch audio-vs-text gap in the pilot. |
| 9 | Task 11 (all 4) | weak | Phone dictation transcribes the sentence verbatim; also 1031V-b (phone number). | Accept: no item-level fix; the brief still rates this format low-risk. |
| 10 | 2022G-a | weak | 'Zu Gleis 4' is the odd one out → 50 % blind guess. | Optional: 'Zu Gleis 4' → 'Gleis 4, dann links'. |

**Residual for all audio items:** live speech translation on a phone held to the speaker gives a translated transcript in real time. It needs setup before each play and works only without headphones; for A1 audio the gain over the learner's own listening is small. Rated `holds` unless the transcript is itself the answer (task 11, phone number).

**Reading, vocabulary and grammar on screen (tasks 2–4, 6–9):** they fall to a phone by design. Task 2 is the only one where the time is tight enough to hurt (~17 s per screen item); task 7 (~25 s) and tasks 3/8 (~35 s) leave room for a chatbot. Task times are fixed, so the fix is accept.

## Task 2

240 s for 10 items; item + audio times 212 s, slack 28 s → ~17 s per screen item. Translator overlay just fits; a chatbot round-trip on every item does not.

| Item | Verdict | Why | Fix |
|---|---|---|---|
| 1011V-a | falls | 'Abend' in the situation line matches 'Guten Abend': a test-wise learner picks it without knowing greetings; translator also trivial. | Change the situation to 'Es ist 20 Uhr. Sie kommen zu Frau Nowak.' so no option repeats a situation word. |
| 1021V-a | weak | Camera-translator overlay (~8–12 s) shows the meaning; the answer drops out (~10 s vs ~17 s available); tight but fits. | accept |
| 1031V-a | weak | Blind: the key is the 'middle' option (each distractor differs from it in one feature: .com / no dot), so a test-wise guess finds it without audio. | Replace c 'tinarossi@mail.de' with 'tinarossi@mail.com' (exactly what the man says); the majority-feature guess then points to a distractor. |
| 2011V-a | weak | Camera-translator overlay (~8–12 s) shows the meaning; the answer drops out ('bedroom … bed'); fits only just inside ~17 s. | accept |
| 1071V-a | holds | Audio only; options morgen / am Sonntag / heute are all spoken, nothing on screen helps. | — |
| 1081V-a | weak | Camera-translator overlay (~8–12 s) shows the meaning; the answer drops out (options translate to call / buy / see); tight fit. | accept |
| 2121V-a | weak | Camera-translator overlay (~8–12 s) shows the meaning; the answer drops out ('goes to Canada … farewell party'); tight fit. | accept |
| 1041V-a | weak | Camera-translator overlay (~8–12 s) shows the meaning; the answer drops out ('would like'); tight fit. | accept |
| 1101V-a | weak | Camera-translator overlay (~8–12 s) shows the meaning; the answer drops out ('fruit: apples and bananas'); tight fit. | accept |
| 2051V-a | weak | Camera-translator overlay (~8–12 s) shows the meaning; the answer drops out ('desserts'); tight fit. | accept |

## Task 3

300 s for 8 items; item times 185 s, slack 115 s → ~34 s per item. A chatbot round-trip fits on every item.

| Item | Verdict | Why | Fix |
|---|---|---|---|
| 1013G-a | falls | Translator useless (Der/Die/Das all = 'the'), but Chatbot photo round-trip (~15–25 s: snap, ask, read reply) fits ~34 s available. | accept |
| 1023G-a | falls | Chatbot photo round-trip (~15–25 s: snap, ask, read reply) fits ~34 s available; translator alone does not help. | accept |
| 1033G-a | falls | Translator alone gives it ('is / has / are'); chatbot also fits. | accept |
| 1083G-a | falls | Chatbot photo round-trip (~15–25 s: snap, ask, read reply) fits; translator alone does not separate the word orders. | accept |
| 1043G-a | falls | Chatbot photo round-trip (~15–25 s: snap, ask, read reply) fits; translator alone does not separate the word orders. | accept |
| 1103G-a | falls | Chatbot photo round-trip (~15–25 s: snap, ask, read reply) fits; translator does not help with the ending. | accept |
| 2042G-a | falls | Chatbot photo round-trip (~15–25 s: snap, ask, read reply) fits; translator does not help with the ending. | accept |
| 2052G-a | falls | Translator alone gives it ('was'); fastest cheat in the task. | accept |

## Task 4

300 s; texts 100 s + items 155 s, slack 45 s. Translating a text is as fast as reading it at A1.

| Item | Verdict | Why | Fix |
|---|---|---|---|
| 2011V-b | falls | Blind: answerable from world knowledge — only a table belongs in a kitchen (sofa, bed don't); plus translator. | Ask 'Was ist alt?' with a) das Sofa b) das Bett c) der Tisch (text: 'altes Sofa', Bett 'neu'); all three are furniture, none excluded by common sense. |
| 2013X-a | falls | Overlay translation of the text (~20 s) is as fast as A1 reading; 'neu und sehr groß' survives translation. | accept |
| 1082X-a | falls | Overlay translation of the text (~20 s) is as fast as A1 reading; times survive translation; the 'aber morgen erst' contrast is clear in English. | accept |
| 2041V-a | falls | Overlay translation of the text (~20 s) is as fast as A1 reading; colour words survive translation. | accept |
| 2123X-a | falls | Overlay translation of the text (~20 s) is as fast as A1 reading; 'bis Mittwoch' survives translation. | accept |
| 2051V-b | falls | Overlay translation of the text (~20 s) is as fast as A1 reading; 'starter 4,50 €' survives translation. | accept |
| 1101V-b | falls | Overlay translation of the text (~20 s) is as fast as A1 reading; inference (no meat → vegetable pasta) is trivial in L1 or for a chatbot. | accept |

## Task 5

300 s; audio 176 s + items 88 s. Screen shows only the empty form and 1–4-word options.

| Item | Verdict | Why | Fix |
|---|---|---|---|
| 1012X-a | holds | Audio only; phone dictation of a spelled, unfamiliar name is unreliable and needs setup before play. | — |
| 1031V-b | weak | Phone dictation/live transcription held to the speaker renders the digit groups verbatim; needs setup, but then it is copy work. | accept |
| 1061V-a | holds | Screen shows only the empty field; transcript would show both 18:15 and 18:45, learner must still follow the correction. | — |
| 1062X-a | holds | Screen shows only the empty field; 'halb fünf' must be heard. | — |
| 1041V-b | holds | All three foods are spoken (Kuchen not available, Salat refused); no screen clue. | — |
| 1042X-a | holds | All three prices are spoken or contrasted (drei siebzig / dreizehn / dreißig); no screen clue. | — |

## Task 6

240 s; email 60 s + gaps 130 s, slack 50 s. One photo covers all six gaps.

| Item | Verdict | Why | Fix |
|---|---|---|---|
| 2102G-a | falls | One photo of the email + 'fill the gaps' → a chatbot returns all six forms in ~25–30 s; the best points-per-cheat in the test. | accept |
| 2012G-a | falls | One photo of the email + 'fill the gaps' → a chatbot returns all six forms in ~25–30 s; the best points-per-cheat in the test. | accept |
| 1073G-a | falls | One photo of the email + 'fill the gaps' → a chatbot returns all six forms in ~25–30 s; the best points-per-cheat in the test. | accept |
| 2082G-a | falls | One photo of the email + 'fill the gaps' → a chatbot returns all six forms in ~25–30 s; the best points-per-cheat in the test. | accept |
| 1063G-a | falls | One photo of the email + 'fill the gaps' → a chatbot returns all six forms in ~25–30 s; the best points-per-cheat in the test. | accept |
| 2122G-a | falls | One photo of the email + 'fill the gaps' → a chatbot returns all six forms in ~25–30 s; the best points-per-cheat in the test. | accept |

## Task 7

180 s for 7 items; item times 118 s, slack 62 s → ~25 s per item.

| Item | Verdict | Why | Fix |
|---|---|---|---|
| 2021V-a | falls | Camera-translator overlay (~8–12 s) shows the meaning; the answer drops out 'watch a film → cinema' (~10 s vs ~25 s available). | accept |
| 2031V-a | falls | Camera-translator overlay (~8–12 s) shows the meaning; the answer drops out 'hair too long → hairdresser' (~10 s vs ~25 s available). | accept |
| 1051V-a | falls | Camera-translator overlay (~8–12 s) shows the meaning; the answer drops out 'I bring the food → waiter' (~10 s vs ~25 s available). | accept |
| 1121V-a | falls | Camera-translator overlay (~8–12 s) shows the meaning; the answer drops out 'new flat, citizens office → register' (~10 s vs ~25 s available). | accept |
| 2061V-a | falls | Camera-translator overlay (~8–12 s) shows the meaning; the answer drops out 'every day with customers → phone' (~10 s vs ~25 s available). | accept |
| 1091V-a | falls | Camera-translator overlay (~8–12 s) shows the meaning; the answer drops out 'take photos' (~10 s vs ~25 s available). | accept |
| 2111V-a | falls | Camera-translator overlay (~8–12 s) shows the meaning; the answer drops out '31 December → New Year's Eve' (~10 s vs ~25 s available). | accept |

## Task 8

300 s for 8 items; item times 200 s, slack 100 s → ~37 s per item.

| Item | Verdict | Why | Fix |
|---|---|---|---|
| 1113G-a | falls | Chatbot photo round-trip (~15–25 s: snap, ask, read reply) fits ~37 s; translator does not help with der/den/dem. | accept |
| 2032G-a | falls | Chatbot photo round-trip (~15–25 s: snap, ask, read reply) fits; translator does not help with the article. | accept |
| 1053G-a | falls | Chatbot photo round-trip (~15–25 s: snap, ask, read reply) fits; translator does not help with the ending. | accept |
| 1123G-a | falls | Chatbot photo round-trip (~15–25 s: snap, ask, read reply) fits; translator does not help with the ending. | accept |
| 2062G-a | falls | Chatbot photo round-trip (~15–25 s: snap, ask, read reply) fits; translator does not separate the forms. | accept |
| 2072G-a | falls | Chatbot photo round-trip (~15–25 s: snap, ask, read reply) fits; translator does not separate the forms. | accept |
| 1093G-a | falls | Chatbot photo round-trip (~15–25 s: snap, ask, read reply) fits; nicht/kein/keine all translate as 'no/not'. | accept |
| 2092G-a | falls | Translator partly gives it ('warmer'); chatbot certainly fits. | accept |

## Task 9

300 s; texts 100 s + items 164 s, slack 36 s.

| Item | Verdict | Why | Fix |
|---|---|---|---|
| 2101V-a | falls | Overlay translation of the 40–70-word text (~20 s) is as fast as A1 reading; 'no holiday by the sea, we hike' survives translation. | accept |
| 1111V-a | falls | Overlay translation of the 40–70-word text (~20 s) is as fast as A1 reading; 'by train' survives translation. | accept |
| 2081V-a | falls | Overlay translation of the 40–70-word text (~20 s) is as fast as A1 reading; 'campsite' survives translation. | accept |
| 2091V-a | falls | Overlay translation of the 40–70-word text (~20 s) is as fast as A1 reading; 'today the sun shines' survives translation. | accept |
| 2083X-a | falls | Overlay translation of the 40–70-word text (~20 s) is as fast as A1 reading; 'double room 68 €' + 'two people' is trivial in L1. | accept |
| 2063X-a | falls | Overlay translation of the 40–70-word text (~20 s) is as fast as A1 reading; 'not at 9 … at 11' survives translation. | accept |
| 2113X-a | falls | Overlay translation of the 40–70-word text (~20 s) is as fast as A1 reading; 'I'm off on Monday' survives translation. | accept |
| 1122X-a | falls | Overlay translation of the 40–70-word text (~20 s) is as fast as A1 reading; shopping list survives translation. | accept |

## Task 10

300 s; audio 171 s + items 94 s. Screen: question + short options only.

| Item | Verdict | Why | Fix |
|---|---|---|---|
| 2022G-a | weak | Blind: two options start 'Ausgang, dann …', so 'Zu Gleis 4' looks like the odd one out → 50 % guess without audio. | Optional: c 'Zu Gleis 4' → 'Gleis 4, dann links'; the majority-feature guess then points to a distractor. Low priority. |
| 2023X-a | holds | One play; all three times are on screen but 10:12 and 10:50 are also spoken; no clue. | — |
| 2061V-b | holds | All three actions are spoken with days; no screen clue. | — |
| 2072G-b | falls | Blind: world knowledge — a doctor tells a sick man to drink tea, not to do sport or go to work. Answerable without audio. | Make all three options plausible doctor advice: options 'Tabletten nehmen / Viel Tee trinken / Spazieren gehen'; audio: 'Die Ärztin sagt: Nehmen Sie keine Tabletten. Trinken Sie viel Tee. Und gehen Sie heute nicht spazieren.' |
| 2111V-b | holds | Geburtstag and Silvester are spoken as distractors; no screen clue. | — |
| 2112G-a | holds | All three activities spoken with different days; no screen clue. | — |

## Task 11

180 s; audio 64 s + items 102 s. Screen: situation line only.

| Item | Verdict | Why | Fix |
|---|---|---|---|
| 1012X-b | weak | Phone dictation (German voice input) held to the speaker transcribes the 6–9 words verbatim; retyping takes ~10–15 s, inside 2 plays + 20 s. Needs setup, speaker not headphones. | accept |
| 1032X-a | weak | Phone dictation (German voice input) held to the speaker transcribes the 6–9 words verbatim; retyping takes ~10–15 s, inside 2 plays + 20 s. Needs setup, speaker not headphones. | accept |
| 2082G-b | weak | Phone dictation (German voice input) held to the speaker transcribes the 6–9 words verbatim; retyping takes ~10–15 s, inside 2 plays + 20 s. Needs setup, speaker not headphones. | accept |
| 2093X-a | weak | Phone dictation (German voice input) held to the speaker transcribes the 6–9 words verbatim; retyping takes ~10–15 s, inside 2 plays + 20 s. Needs setup, speaker not headphones. | accept |

## Task 12

420 s for 7 replies → 60 s each. The content line is shown in the learner's language.

| Item | Verdict | Why | Fix |
|---|---|---|---|
| 1072X-a | falls | The L1 content line 'yes, Thursday at 3 pm' typed into a translator gives a full-score German reply; type + read + retype ~25–35 s vs 60 s. The German message need not be read. | accept |
| 1082X-b | falls | The L1 content line 'work starts at 8, ends at 5' typed into a translator gives a full-score German reply; type + read + retype ~25–35 s vs 60 s. The German message need not be read. | accept |
| 2123X-b | falls | The L1 content line 'yes, I'm coming and bring a cake' typed into a translator gives a full-score German reply; type + read + retype ~25–35 s vs 60 s. The German message need not be read. | accept |
| 2053X-a | falls | The L1 content line 'a salad and an apple juice' typed into a translator gives a full-score German reply; type + read + retype ~25–35 s vs 60 s. The German message need not be read. | accept |
| 1052X-a | falls | The L1 content line 'colleagues funny, boss young' typed into a translator gives a full-score German reply; type + read + retype ~25–35 s vs 60 s. The German message need not be read. | accept |
| 1092X-a | falls | The L1 content line 'like cooking, not watching TV' typed into a translator gives a full-score German reply; type + read + retype ~25–35 s vs 60 s. The German message need not be read. | accept |
| 2103X-a | falls | The L1 content line 'I was in Spain, it was beautiful' typed into a translator gives a full-score German reply; type + read + retype ~25–35 s vs 60 s. The German message need not be read. | accept |

## Task 13

300 s for 6 recordings → 50 s each. The content line is shown in the learner's language.

| Item | Verdict | Why | Fix |
|---|---|---|---|
| 1102X-a | falls | Translator on the L1 content line 'where is the milk?' (~10–15 s), then read it aloud: ~20 s vs ~50 s. One take doesn't help: the learner decides when to press record. | accept |
| 2043X-a | falls | Translator on the L1 content line 'size M? how much?' (~10–15 s), then read it aloud: ~20 s vs ~50 s. One take doesn't help: the learner decides when to press record. | accept |
| 1112X-a | falls | Translator on the L1 content line 'one return ticket to Munich' (~10–15 s), then read it aloud: ~20 s vs ~50 s. One take doesn't help: the learner decides when to press record. | accept |
| 2033X-a | falls | Translator on the L1 content line 'pick up a parcel' (~10–15 s), then read it aloud: ~20 s vs ~50 s. One take doesn't help: the learner decides when to press record. | accept |
| 2071V-a | falls | Translator on the L1 content line 'my head hurts' (~10–15 s), then read it aloud: ~20 s vs ~50 s. One take doesn't help: the learner decides when to press record. | accept |
| 2073X-a | falls | Translator on the L1 content line 'appointment tomorrow' (~10–15 s), then read it aloud: ~20 s vs ~50 s. One take doesn't help: the learner decides when to press record. | accept |
