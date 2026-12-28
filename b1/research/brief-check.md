# B1 brief: sense check (stage 1)

Researcher: `b1-researcher` · 28 Dec 2026 · Sources: `b1/BRIEF.md`, `b1/REQUIREMENTS.md`, `b1/FORMAT.md`, `b1/tools/reqs.py`, `b1/tools/validate.py`, the Goethe B1 Modellsatz and the telc B1 Übungstest 1 in `b1/sources/` (✅ opened, local copies). Web lookups: 0 (none needed). Time figures below are my arithmetic (budget = 90 % of the clock, as `validate.py` checks); reading speed assumed ≈ 100 words/min, speech 2.3 words/s (`validate.py`).

## 1 Verdict

The brief, requirements and format agree on items, points, sub-skill totals (`reqs.py`: 86 items, 93 points, 15 examples, sub-skill points OK) and the merged items. The real gaps are small: a few time budgets only fit if writers aim below the stated maxima, Hören 1 needs 4 recordings (not 3), and two draft checklist lines break rules 15 and the "start with a verb" rule. Nothing needs a redesign.

## 2 Gaps and contradictions

| Issue | Where | Proposed resolution (one line) |
|---|---|---|
| Merged items: rows 1104S + 3031X and 2091X + 2101X + 3062X are one item each. | REQUIREMENTS §1, §12 | Already handled: ids `1104S-a` (2 p) and `2091X-a` (6 p); `scoring_parts` map each checklist point to its row. No action. |
| Hören 2B: "1 min per sentence", but 3 min × 90 % = 162 s for 3 items. | BRIEF size table; REQUIREMENTS §11 | "1 min per sentence" is the clock share; estimate ≈ 45 s per item (2 plays ≈ 10 s + typing ≈ 35 s) → 135 s ≤ 162 s. |
| Sprechen 1: 3 min → 162 s budget. A: read ≈ 10 s + speak 45 s (cap 60). B: read ≈ 10 s + message 2 × ≤ 20 s + take ≤ 40 s. | REQUIREMENTS §1 | Fits: estimate A ≈ 60 s, B ≈ 85 s (keep the message ≈ 15 s, e.g. the Jonas draft is 34 words ≈ 15 s) → ≈ 145 s; even all maxima give 160 s, so no slack for anything else on the clock. |
| Sprechen 2: 6 × (15 s read + 30 s take) = 270 s = exactly 90 % of 300 s. | REQUIREMENTS §2 | Keep the 30 s cap but estimate 40 s per card (15 s read + ≈ 25 s for two short points, rule 18) → 240 s. |
| Are the rules and the solved example on the section clock? If yes, Sprechen 1 and 2 overflow. | BRIEF "Self-explanatory" 1, 3; FORMAT §1 `rules` ("before the clock starts") | Assume rules + example are shown before the clock starts; writers put this in `open_questions` once (W1) for the platform. |
| Grammatik: "about 20–25 s per item" × 12 = up to 300 s > 270 s budget. | REQUIREMENTS §4, §5 | Average ≤ 22 s: gap items ≈ 20 s, word-order items ≤ 25 s. |
| Hören 1: "3–4 conversations, 2 questions each" but 8 items. | BRIEF formats; REQUIREMENTS §10 | Use 4 recordings × 2 questions; audio cap 240 s with 2 plays means ≈ 25–30 s each (not up to 40), and ≈ 38 s per item → ≈ 304 s ≤ 324 s. |
| Hören 1 pairs two lessons per recording; 2 recordings carry a global + detail pair, 2 carry detail + detail. | REQUIREMENTS §10 | Choose recordings whose topic naturally holds both lessons (pairs suggested in W5 notes); global question first. |
| Hören 2A: one radio piece can't carry three global questions on three unrelated lessons (1114X history, 3041R celebrity lifestyle, 2031R mainstream culture). | REQUIREMENTS §11 | Use the "3 listener statements of 20–30 s" option, one statement per lesson, one material each (validator checks 20–30 s per material). |
| Lesen 1: 6 texts × up to 100 words do not fit 324 s with reading the questions. | BRIEF size table | Total text ≤ ≈ 300 words: 6 texts of ≈ 50 words (one item each), or 4–5 texts where two lessons share one text naturally. |
| Lesen 2: 260 + 3 × 70 = 470 words is at the edge of 432 s. | BRIEF size table | Aim at article ≈ 220 words + posts ≈ 60 words (≈ 400 words). |
| Lesen 2 article: three paragraphs on three different lessons (air pollution, upcycling, product traceability). | REQUIREMENTS §9 | Frame one article with one thread (e.g. "Umwelt im Alltag" / a city's environment week), one lesson per paragraph. |
| Headline options: if each paragraph's wrong options are the other paragraphs' headlines, one answer gives the others away. | BRIEF Lesen 2 | Wrong headlines share the paragraph's topic word but change the angle, or name a detail of the same paragraph (too narrow); not the other paragraphs' keys. |
| Sprachbausteine: 4 min → 216 s for 8 gaps. | REQUIREMENTS §7 | Email ≈ 120–130 words (reading ≈ 80 s + ≈ 15 s per gap ≈ 200 s). |
| Schreiben: 10 min → 540 s for an 80-word email + a card; Goethe gives 20 min for the same email ✅. | BRIEF Schreiben; Goethe Schreiben Aufgabe 1 | Accepted by the brief (40-word cap). Estimate email ≈ 400 s, card ≈ 120 s (≈ 25 words) = 520 s; keep the card at "two or three sentences". |
| Card draft (1074X): "Say one advantage or one disadvantage of buying online." is an alternative (rule 15). | REQUIREMENTS §12 | "Say one disadvantage of buying online."; `point_checks`: one sentence may cover both points. |
| Sprechen 1 A draft checklist lines don't start with a verb and "what you do or did" is an alternative. | REQUIREMENTS §1; FORMAT §6 | "Describe your work: what you do, where, and for how long." / "Name one of your strengths at work and give a short example." |
| Sprechen 1 B "no German words on screen" vs FORMAT §7 "production examples show the full answer". | REQUIREMENTS §1; FORMAT §7 | The rule is for the scored card; `example-1B` (other topic) may show its German model answer as text. |
| Validator: every audio line needs a speaker label, also the listen-and-type sentence. | `validate.py` | Write "Sprecherin: …"; the `answer` holds the sentence without the label. |
| telc source is the 2014 edition; the brief names 2019. | BRIEF Sources; `b1/CLAUDE.md` | Already noted; the task formats used here are the same. No action. |

## 3 Patterns from Goethe and telc B1 (✅ local copies)

**Beispiel layout.** Goethe puts "Beispiel" with item "0" (or "01", "02") above item 1, in exactly the item layout, answer marked; Hören adds "Lesen Sie zuerst das Beispiel. Dazu haben Sie 10 Sekunden Zeit." Copy: same response format, answer visibly chosen, other topic.

**Instruction wording.** Goethe: "Wählen Sie bei jeder Aufgabe die richtige Lösung a, b oder c." · "Sie hören jeden Text zweimal." · "Lesen Sie jetzt die Aufgaben 11 bis 15. Dazu haben Sie 60 Sekunden Zeit." telc: "Welche Lösung (a, b oder c) ist jeweils richtig?" Our FORMAT §3 lines already follow this; the number of plays and the time go in `rules`.

**Text and audio lengths.** Goethe Hören Teil 1 voicemail (Frank to Jan) ≈ 78 words ≈ 34 s, played twice: the upper end of our Hören 1 range. Goethe press text ≈ 200+ words, 3 a/b/c. telc gives 30 s to read 5 short statements (Hören Teil 1) and 1 min for 10 (Teil 2). Goethe Schreiben Aufgabe 1 "circa 80 Wörter", "Arbeitszeit: 20 Minuten".

**Wrong options mentioned before the answer.** Goethe voicemail: the aunt ("bei ihr könnten wir vielleicht schlafen"), then the hotel ("Ansonsten … billige Hotelzimmer"), then the key ("campen, das fände ich am besten"): distractors come first, hedged; the key comes last with a clear marker. Goethe traffic report: Unfall, Berufsverkehr and Baustelle are all mentioned; the question pins one place ("Auf der Autobahn …"), so the others are true facts about something else.

**Global question wording.** Goethe: "In diesem Text geht es um …" with noun-phrase options; wrong options are a side person's detail ("die neue Technologie von Eckhard Meier") and a minor mention ("einen Studiengang an der Universität Göttingen"). Goethe Hören global: "Sie hören eine Information für eine Reisegruppe." (we turn this into "Worum geht es?" a/b/c). telc headlines: topic + angle ("Neu bei der Bahn: Spezielle Informationen und Angebote für Radfahrer"); wrong headlines share the topic and change the angle ("Buchtipp: Hilfe bei Schlafproblemen" vs "Neu am Markt: Billige Schlaftabletten"). Goethe also uses stems with "…" ("Frau Stein soll …"), which count as one plain question.

**Sprachbausteine.** telc letter, one gap per sentence or clause; each gap's three options are one word class varying one feature: connectors "aber / denn / sondern", articles "eine / einen / einer", auxiliaries "bin / habe / wurde", relative pronouns "dem / denen / die", prepositions "bis / in / nach".

**Schreiben content points.** Goethe: "Beschreiben Sie: …", "Begründen Sie: … und warum?", "Machen Sie einen Vorschlag für ein Treffen." and "Schreiben Sie etwas zu allen drei Punkten." telc: four bullets as indirect questions ("welche Kleidung sie mitnehmen soll"); a point counts if "inhaltlich angemessen bearbeitet".

**Sprechen task cards.** telc Teil 1 bullets are short prompts with examples in brackets ("wie sie oder er wohnt (Wohnung, Haus, Garten …)"); Teil 2: "Sagen Sie Ihre Meinung und erzählen Sie von eigenen Erfahrungen." A short bracketed example is fine on our cards; a slash or "or" is not (rule 15). Goethe's Sprechen 1 topic (visiting someone in hospital) is the kind of setting we avoid.

## 4 Writer notes

- **All:** item `time` is what a solid learner needs, not the cap; sums must stay ≤ 90 % (table in §2). Rules and examples are assumed to sit before the clock.
- **W1:** Sprechen 1 times ≈ 60 s (A) + 85 s (B); Sprechen 2 ≈ 40 s per card. Add one `open_questions` entry: "Are the rules and the example on the section clock?"
- **W1:** use the reworded checklist lines in §2 for 3101X and 1074X (verb first, no "or"); give each a `format_reason` line.
- **W1:** email ≈ 400 s, card ≈ 120 s; in `point_checks` say that one sentence can cover a point and two points may share one (telc).
- **W2/W3 overlaps (agree before writing):** 1082G = supposition ("wird … sein", "wohl"), 1112G = functions of werden, 2033G = future plans; 1022G = Konj. II present ("könnte", "müsste"), 2042G = past ("hätte … müssen"); 1103G = "brauchen … zu" / with or without zu, 2063G = zu-infinitive vs dass-clause, 3023G = um/ohne/statt … zu.
- **W2:** 3112G "legen" tests prefix verbs (ablegen, festlegen, zurücklegen …), not liegen/legen + case; that belongs to W3's 3043G (Wohin? + Akk.) and 3033G (Wo? + Dat.).
- **W2/W3:** grammar average ≤ 22 s per item.
- **W3:** 2072G (Plusquamperfekt), 2093G (Perfekt with modal / sehen, hören as infinitive), 2103G (Plusquamperfekt with modal) need clearly different targets; 2053G Partizip II vs 3013G Partizip I as adjective.
- **W3:** Sprachbausteine email ≈ 120–130 words; telc-style options (one word class, one feature varied).
- **W4:** Lesen 1 total text ≤ ≈ 300 words; easiest is 6 texts of ≈ 50 words, one item each (a natural pair would be 1013X contract + 2092R internship).
- **W4:** Lesen 2 article ≈ 220 words under one thread, posts ≈ 60 words in one thread ("Wie nutzt ihr das Internet?"); keep 1073R online dating neutral. Headline distractors: same topic, other angle, never another paragraph's key.
- **W5:** Hören 1 = 4 recordings of 25–30 s. Suggested pairs (global first): 1023X meeting + 3094X interview prep (team meeting about a new hire); 2051X family + 2113X DIY (family phone call about renovating); 3061X student life + 3021X sport (university sports club voicemail); 2071X films + 1061X multicultural city (film festival announcement or chat).
- **W5:** Hören 2A = 3 statements of 20–30 s, one per lesson, "Was meint die Person?" or "Worum geht es?"; Hören 2B ≈ 45 s per item, scripts need a speaker label.
- **W5:** Redemittel and Hören distractors as in Goethe: mention the wrong options first, hedged; the key later with a clear marker.
- **W4/W5 global items:** use "Worum geht es …?" / headline formats with wrong options that are real but minor parts of the text.
