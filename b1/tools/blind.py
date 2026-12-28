"""Print the learner view of a B1 section, without keys or writer reasoning (checkers, red team).

  python3 -I b1/tools/blind.py 6              # screen, then the audio scripts at the end
  python3 -I b1/tools/blind.py 10 --no-audio  # screen only: try answering without the audio
  python3 -I b1/tools/blind.py 6 --items DIR

Shows: section instruction and rules (and parts), the solved examples with their label, texts,
the play button with plays, questions, options, tokens, cards with checklist ("Your answer
should:") and the card note. The play button is shown after the card. Hidden: keys, wrong-option
reasons, point checks, rubrics, global evidence, checks, notes, change log.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reqs import items_dir

def show(it, mats, seen):
    out = [f"--- {it['id']}  [{it.get('response')}, {it.get('time')} s]"]
    m = mats.get(it.get('material'))
    c = it.get('card')
    if c:
        if c.get('situation'): out.append('CARD: ' + c['situation'])
        out.append('      ' + (c.get('action') or ''))
        if c.get('german'): out.append('      German: ' + c['german'])
        out.append('      Your answer should:')
        out += [f'      ☐ {x}' for x in it.get('checklist') or []]
        out.append('      ' + (c.get('note') or ''))
        if it.get('speak_seconds'): out.append(f"      [record button, one take, up to {it['speak_seconds']} s, timer visible]")
        if it.get('words_target'): out.append(f"      [text box, about {it['words_target']} words, word counter]")
        elif it.get('response') == 'written_reply': out.append('      [text box]')
    if m:
        if m['id'] in seen: out.append(f"({'text' if m.get('kind') == 'text' else 'recording'} {m['id']} as above)")
        elif m.get('kind') == 'text':
            out.append(f"TEXT {m['id']} — {m.get('situation') or ''}\n{m['content']}"); seen.add(m['id'])
        else:
            out.append(f"[▶ PLAY {m['id']} — plays {m.get('plays')}, {m.get('duration')} s] {m.get('situation') or ''}"); seen.add(m['id'])
    if not c: out.append('Instruction: ' + str(it.get('instruction', '')))
    if it.get('paragraph'): out.append(f"(paragraph {it['paragraph']})")
    if it.get('question'): out.append('Q: ' + it['question'])
    if it.get('options'): out += [f"  {k}) {v}" for k, v in sorted(it['options'].items())]
    if it.get('tokens'): out.append('Tokens: ' + ' | '.join(it['tokens']))
    if it.get('response') in ('gap_typed', 'listen_type'): out.append('[typed field]')
    return '\n'.join(x for x in out if x)

def main():
    n = int(sys.argv[1]); no_audio = '--no-audio' in sys.argv
    d = json.load(open(os.path.join(items_dir(), f'section-{n:02}.json'), encoding='utf-8'))
    mats = {m['id']: m for m in d.get('materials', [])}
    print(f"=== SECTION {n}: {d.get('format')}\nInstruction: {d.get('section_instruction')}\nRules: {d.get('rules')}")
    for k, v in sorted((d.get('parts') or {}).items()):
        print(f"Part {k}: {v.get('instruction')} | {v.get('rules')}")
    print()
    seen = set()
    for part in sorted({it.get('part') for it in d.get('examples', []) + d.get('items', [])}, key=lambda x: x or ''):
        if part: print(f'##### PART {part}')
        for ex in [x for x in d.get('examples', []) if x.get('part') == part]:
            print('### EXAMPLE (solved, shown to the learner) — ' + str(ex.get('example_label')))
            print(show(ex, mats, seen))
            a = ex.get('answer'); print('Solution shown:', a if not isinstance(a, list) else a[0])
            if ex.get('rubric_examples'):
                top = max(ex['rubric_examples'], key=float); print('Model answer shown:', ex['rubric_examples'][top]['answer'])
            print()
        print('### ITEMS')
        for it in [x for x in d.get('items', []) if x.get('part') == part]: print(show(it, mats, seen) + '\n')
    if not no_audio:
        print('### AUDIO SCRIPTS (what the learner hears)')
        for m in d.get('materials', []):
            if m.get('kind') == 'audio': print(f"[{m['id']}, plays {m.get('plays')}, {m.get('duration')} s]\n{m['content']}\n")

if __name__ == '__main__':
    main()
