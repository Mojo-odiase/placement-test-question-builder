"""Print the learner view of a task, without keys or writer reasoning (for checkers and red team).

  python3 -I tools/blind.py 5            # screen first, then the audio scripts at the end
  python3 -I tools/blind.py 5 --no-audio # screen only: try answering without the audio

The example is shown solved, as the learner sees it. Items show situation, material (texts on
screen), question, options or tokens, and the item's time. Audio scripts are printed in a separate
section after all questions, to mimic "read first, then listen".
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def show(it, mats, audio_seen):
    out = [f"--- {it['id']}  [{it.get('response')}, {it.get('time')} s]"]
    m = mats.get(it.get('material'))
    if it.get('situation'): out.append('Situation: ' + it['situation'])
    if m:
        if m.get('kind') == 'text':
            if m['id'] not in audio_seen:
                out.append(f"TEXT {m['id']} — {m.get('situation','')}\n{m['content']}"); audio_seen.add(m['id'])
            else: out.append(f"(text {m['id']} as above)")
        else:
            out.append(f"[AUDIO {m['id']}, plays {m.get('plays')}] {m.get('situation','')}")
            if m.get('form') and m['id'] not in audio_seen:
                out.append('FORM ON SCREEN:\n' + m['form']); audio_seen.add(m['id'])
    out.append('Instruction: ' + str(it.get('instruction', '')))
    if it.get('question'): out.append('Q: ' + it['question'])
    if it.get('options'): out += [f"  {k}) {v}" for k, v in sorted(it['options'].items())]
    if it.get('tokens'): out.append('Tokens: ' + ' | '.join(it['tokens']))
    if it.get('response') in ('gap_typed',): out.append('[typed field]')
    if it.get('response') in ('written_reply',): out.append('[text box]')
    if it.get('response') in ('spoken_reply',): out.append('[record button, max 20 s, one take]')
    if it.get('response') in ('listen_type',): out.append('[text box]')
    return '\n'.join(out)

def main():
    n = int(sys.argv[1]); no_audio = '--no-audio' in sys.argv
    d = json.load(open(os.path.join(ROOT, 'items', f'task-{n:02}.json'), encoding='utf-8'))
    mats = {m['id']: m for m in d.get('materials', [])}
    print(f"=== TASK {n}: {d.get('format')}\nInstruction: {d.get('task_instruction')}\nRules: {d.get('rules')}\n")
    seen = set(); ex = d.get('example')
    if ex:
        print('### EXAMPLE (solved, shown to the learner)')
        print(show(ex, mats, seen))
        a = ex.get('answer'); print('Solution shown:', a if not isinstance(a, list) else a[0])
        if ex.get('checkpoints'): print('Shown: the answer contains ' + ' and '.join(c['name'] for c in ex['checkpoints']))
        print()
    print('### ITEMS')
    for it in d.get('items', []): print(show(it, mats, seen) + '\n')
    if not no_audio:
        print('### AUDIO SCRIPTS (what the learner hears)')
        for m in d.get('materials', []):
            if m.get('kind') == 'audio': print(f"[{m['id']}, plays {m.get('plays')}]\n{m['content']}\n")

if __name__ == '__main__':
    main()
