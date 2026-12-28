# B1 red team, round 1

Setup assumed: a phone next to the screen with a camera translator, a chatbot and a dictation app. Photo or paste, wait for the answer and act on it: about 15–30 s per text item. Options are shuffled, plays are fixed and can't be paused, and each section has its own clock. Versions seen are in `redteam.json`. Some re-check fixes were landing while this round ran (for example 2022G v3 and 3082R v3); each row records the version that was rated.

**Totals (86 items):** holds 23 · risk accepted 59 · fix needed 4 (2043X-a, 1023X-a + 3094X-a = one fix, 1061X-a).

| # | Section | Clock | Honest item time (sum) | What a cheater needs | Level |
|---|---|---|---|---|---|
| 1 | Sprechen 1 | 180 s | 145 s | Part A: a chatbot script takes ~20–30 s, then a 45–60 s live take. Part B needs a transcript of the voice message first. Only one part fits the clock. | holds |
| 2 | Sprechen 2 | 300 s | 240 s | Each card needs ~20–30 s extra (photo, chatbot, read aloud), against a 15 s reading window. The ~60 s slack covers about 2 of 6 cards, and each card is worth 1 point. | holds |
| 3 | Wortschatz | 300 s | 243 s | ~15–25 s per item, so all 10 fit at the fast end. | risk accepted |
| 4 | Grammatik 1 | 300 s | 261 s | ~15–25 s per item; most of the 12 fit. | risk accepted |
| 5 | Grammatik 2 | 300 s | 252 s | As section 4. | risk accepted |
| 6 | Lesen 1 | 360 s | 304 s | ~25–35 s per text, ~3–3.5 min for all 6. Everything fits. | risk accepted |
| 7 | Sprachbausteine | 240 s | 200 s | 1–2 photos and one query fill all 8 gaps in ~40–60 s. This is the largest cheat gain in the test (8 points). | risk accepted |
| 8 | Redemittel | 300 s | 240 s | The line is audio only. Live translation of a 4–5 s line adds ~10–20 s per item, so it only partly fits. A photo of the screen gives nothing, except in 2043X. | holds (1 fix) |
| 9 | Lesen 2 | 480 s | 325 s | ~4 photos and queries, ~2–2.5 min. Everything fits. | risk accepted |
| 10 | Hören 1 | 360 s | 304 s | Audio ≈ 230 s with repeats. Live transcription is the only route, and the learner still has to match options during the replay. Two items leak from the screen. | holds (3 fix) |
| 11A | Hören 2A | 300 s | 240 s | Audio ≈ 155 s. A guess by "most general option" no longer works (v2). | holds |
| 11B | Hören 2B | 180 s | 135 s | A dictation app transcribes the 4 s sentence in one play, and retyping takes ~20 s. This fits the 45 s per item. Only proctoring or the platform can stop it. | risk accepted |
| 12 | Schreiben | 600 s | 520 s | Chatbot draft ~30–45 s. Retyping 80 words takes 3–5 min and fits the ~7 min for the email. The card takes ~75 s and fits its 120 s. "Doesn't have to be true" lets a chatbot invent the personal points. Email point 3 is world knowledge, fixed by requirement 3062X. | risk accepted |

## Fix needed

- **2043X-a (Redemittel), v1.** The key can be picked from the screen. Option a answers a common claim (sharing a flat is only for young people). Option c answers a claim nobody makes (students don't like WGs). Option b agrees with an odd claim (students should live alone). **Fix:** replace c with a polite disagreement on another common Wohnen claim that doesn't fit this line: c) „Da bin ich anderer Meinung. Auf dem Land kann man auch gut wohnen.“ The key stays a.
- **1023X-a + 3094X-a (Hören 1), v2.** Both questions are read before the play. The 3094X options (*die drei* + experience + the pay they want) describe applicants, so the 1023X key c (Vorstellungsgespräche) follows without the audio. **Fix in 3094X only:** new stem „Was ist für Fatima bei den Gesprächen am wichtigsten?“ and new options a) der Umgang mit schwierigen Kunden, b) viel Erfahrung im Beruf, c) die Höhe des Gehalts. Each option then echoes a different 1023X option. The key stays a, and 1023X itself is unchanged.
- **1061X-a (Hören 1), v2.** Odd one out: 63 is the only non-round number next to 20 and 90. **Fix:** in S10-M4 change „dreiundsechzig“ to „sechzig“, and option c to „aus 60 Ländern“. The key stays c.

## Notes (no change requested)

- 3041R-a (key c) and 2031R-a (key a): the key is the most balanced-sounding option. The other options are opinions of the same size and come from the recording, so a guesser gains little. A further change risks a second defensible answer.
- Lesen 2 headings 2121R and 3082R use „nur …“ overclaims that a guesser drops. The text is on screen anyway, so rewriting them would not reduce chatbot use.
- Hören 1 and 2A: a live translation app running during the play is the one route left. It is a proctoring question, not something an item change can fix.
