"""Print the learner view of a task, without keys or writer reasoning (for checkers and red team).

  python3 -I tools/blind.py 5             # screen first, then the audio scripts at the end
  python3 -I tools/blind.py 5 --no-audio  # screen only: try answering without the audio
  python3 -I tools/blind.py 5 --items DIR

Shows what the platform shows: task instruction and rules, the solved example (with the scoring
explanation for tasks 12/13), texts and forms, questions, options, picture briefs (as "Bild A: …",
standing in for the drawing), word cards. Item situation lines are shown only for items with their
own material (a situation on a shared text is not displayed, FB A7). Hidden: keys, wrong-option
reasons, rubrics, checks, notes, change log.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reqs import items_dir

CARD_LINE = {'written_reply': 'Use these words to write a German reply',
             'spoken_reply': 'Use these words in your German answer',
             'choose_reply': 'The reply uses these words'}

def show(it, mats, seen, uses):
    out = [f"--- {it['id']}  [{it.get('response')}, {it.get('time')} s]"]
    m = mats.get(it.get('material'))
    if it.get('situation') and not (m and len(uses.get(m['id'], [])) > 1): out.append('Situation: ' + it['situation'])
    if m:
        if m['id'] in seen: out.append(f"({'text' if m.get('kind') == 'text' else 'audio'} {m['id']} as above)")
        elif m.get('kind') == 'text':
            out.append(f"TEXT {m['id']} — {m.get('situation', '')}\n{m['content']}"); seen.add(m['id'])
        else:
            out.append(f"[AUDIO {m['id']}, plays {m.get('plays')}] {m.get('situation', '')}")
            if m.get('form'): out.append('FORM ON SCREEN:\n' + m['form'])
            seen.add(m['id'])
    c = it.get('card')
    if c:
        out.append(f"CARD: {c.get('situation', '')} {c.get('action', '')}\n  German: {c.get('german', '')}\n  {CARD_LINE.get(it.get('response'), 'Words')}: {' · '.join(c.get('words') or [])}")
    out.append('Instruction: ' + str(it.get('instruction', '')))
    if it.get('question'): out.append('Q: ' + it['question'])
    if it.get('pictures'): out += [f"  Bild {k.upper()}: [{v}]" for k, v in sorted(it['pictures'].items())]
    if it.get('options'): out += [f"  {k}) {v}" for k, v in sorted(it['options'].items())]
    if it.get('tokens'): out.append('Tokens: ' + ' | '.join(it['tokens']))
    out.append({'gap_typed': '[typed field]', 'written_reply': '[text box]', 'listen_type': '[text box]',
                'spoken_reply': '[record button, max 20 s, one take]'}.get(it.get('response'), ''))
    return '\n'.join(x for x in out if x)

def main():
    n = int(sys.argv[1]); no_audio = '--no-audio' in sys.argv
    d = json.load(open(os.path.join(items_dir(), f'task-{n:02}.json'), encoding='utf-8'))
    mats = {m['id']: m for m in d.get('materials', [])}
    uses = {}
    for it in ([d['example']] if d.get('example') else []) + d.get('items', []):
        if it.get('material'): uses.setdefault(it['material'], []).append(it['id'])
    print(f"=== TASK {n}: {d.get('format')}\nInstruction: {d.get('task_instruction')}\nRules: {d.get('rules')}\n")
    seen = set(); ex = d.get('example')
    if ex:
        print('### EXAMPLE (solved, shown to the learner)')
        print(show(ex, mats, seen, uses))
        a = ex.get('answer'); print('Solution shown:', a if not isinstance(a, list) else a[0])
        if d.get('scoring_explanation'): print('Scoring shown under the example:', d['scoring_explanation'])
        print()
    print('### ITEMS')
    for it in d.get('items', []): print(show(it, mats, seen, uses) + '\n')
    if not no_audio:
        print('### AUDIO SCRIPTS (what the learner hears)')
        for m in d.get('materials', []):
            if m.get('kind') == 'audio': print(f"[{m['id']}, plays {m.get('plays')}]\n{m['content']}\n")

if __name__ == '__main__':
    main()
