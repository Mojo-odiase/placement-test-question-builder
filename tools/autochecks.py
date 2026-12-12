"""Automatic checks before hand-over (feedback run 1, Part 3.8): word matching and level.

  python3 -I tools/autochecks.py            # all tasks -> checks/autochecks.md (+ summary on stdout)
  python3 -I tools/autochecks.py --task 9   # one task, stdout only

Word matching: for every choice item with a text or recording, lists the question words that also
appear in the material, and flags the FB A1 failure (a shared word sits next to exactly one option,
and that option is the key) and FB A2 (the key is in the text but no wrong option is).
Level: lists German words in materials, questions, options and cards that are neither in the Goethe
A1 word list (with rough stemming and compound splitting) nor in the item's `lesson_words`.
Both are heuristics for a human to read, not verdicts.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reqs import ROOT, items_dir

STOP = set('''der die das den dem des ein eine einen einem einer eines kein keine keinen keinem
ich du er sie es wir ihr mich dich sich uns euch mir dir ihm ihnen mein meine dein deine sein seine ihre unser
und oder aber nicht auch noch nur schon sehr gern bitte ja nein so dann jetzt heute morgen
in im ins an am auf aus bei mit nach von vom zu zum zur für um bis über unter vor hinter neben zwischen pro
ist sind bin bist war waren hat habe hast haben hatte wird werden kann können muss soll möchte
was wie wo wer wann warum welche welcher welches woher wohin wie viel viele
da hier dort man alle alles etwas sie ihr ihre'''.split())
UML = str.maketrans({'ä': 'ae', 'ö': 'oe', 'ü': 'ue', 'ß': 'ss'})
SUF = ['en', 'em', 'er', 'es', 'e', 'n', 's', 't', 'st', 'et', 'est', 'te', 'ten', 'tet', 'nen']

def toks(s): return re.findall(r"[A-Za-zÄÖÜäöüß]+", s or '')
def content(s): return [t.lower() for t in toks(s) if len(t) >= 3 and t.lower() not in STOP]
def stem(w):
    w = w.lower()
    for s in sorted(SUF, key=len, reverse=True):
        if w.endswith(s) and len(w) - len(s) >= 3: return w[:-len(s)]
    return w
def sentences(s): return [x for x in re.split(r'(?<=[.!?:])\s+|\n', s or '') if x.strip()]

_G = None
def goethe():
    global _G
    if _G is None:
        p = os.path.join(ROOT, 'sources', 'goethe-a1-wortliste.txt')
        _G = {t.lower() for t in toks(open(p, encoding='utf-8').read())} if os.path.exists(p) else set()
        _G |= STOP
    return _G

def known(w, depth=0):
    G = goethe(); w = w.lower()
    cands = {w, w.replace('ä', 'a').replace('ö', 'o').replace('ü', 'u'), w + 'en', w + 'n'}
    for s in SUF:
        if w.endswith(s) and len(w) - len(s) >= 2:
            b = w[:-len(s)]; cands |= {b, b + 'en', b + 'n', b + 'e'}
    if w.startswith('ge') and len(w) > 5:
        b = w[2:]; cands |= {b, b[:-1] + 'en', b[:-1] + 'n', b[:-2] + 'en', b + 'en'}
    if any(c in G for c in cands): return True
    if depth == 0:
        for i in range(3, len(w) - 2):
            a, b = w[:i], w[i:]
            if (known(a, 1) or (a.endswith('s') and known(a[:-1], 1))) and known(b, 1): return True
    return False

def material_text(m): return (m or {}).get('content', '') + '\n' + (m or {}).get('form', '')

def word_matching(it, mat):
    """Return (shared_words, flags) for one choice item."""
    if not mat or it.get('response') not in ('mc', 'mc_picture', 'true_false'): return [], []
    text = material_text(mat); tstems = {stem(w) for w in content(text)}
    q = content(it.get('question'))
    shared = sorted({w for w in q if stem(w) in tstems})
    opts = it.get('options') or {}
    flags = []
    if opts and it.get('response') == 'mc':
        key = it.get('answer')
        for w in shared:
            for snt in sentences(text):
                if stem(w) not in {stem(x) for x in content(snt)}: continue
                ss = {stem(x) for x in content(snt)}
                hit = [k for k, v in opts.items() if content(v) and any(stem(x) in ss for x in content(v))]
                if hit == [key]: flags.append(f"A1 word matching: '{w}' and the key share the sentence «{snt.strip()[:60]}», no wrong option does")
        in_text = lambda v: content(v) and all(stem(x) in tstems for x in content(v))
        if key in opts and in_text(opts[key]) and not any(in_text(v) for k, v in opts.items() if k != key):
            flags.append('A2: the key is in the text, no wrong option is')
    return shared, flags

def number_format(it, mat):
    if not mat or mat.get('kind') != 'text' or it.get('response') not in ('mc',): return []
    digs = set(re.findall(r'\d+', material_text(mat)))
    out = []
    for k, v in (it.get('options') or {}).items():
        same = set(re.findall(r'\d+', v)) & digs
        if same: out.append(f"A4 number format: option {k} repeats the text's digits {sorted(same)} (write it in words)")
    return out

def german_strings(it, mats):
    s = [it.get('question') or '', it.get('situation') or '']
    s += list((it.get('options') or {}).values()) + list(it.get('tokens') or [])
    c = it.get('card') or {}
    s += [c.get('german') or ''] + list(c.get('words') or [])
    m = mats.get(it.get('material'))
    if m: s += [re.sub(r'^[^:\n]{1,25}:', '', ln) for ln in material_text(m).split('\n')]
    return ' '.join(s)

def level(it, mats, names):
    allowed = {w.lower() for w in it.get('lesson_words') or []} | names
    for w in it.get('lesson_words') or []: allowed |= {x.lower() for x in toks(w)}
    return sorted({w for w in toks(german_strings(it, mats)) if len(w) > 2 and w.lower() not in allowed and not known(w)})

def run(sel):
    lines, summary = [], []
    for n in sel:
        p = os.path.join(items_dir(), f'task-{n:02}.json')
        if not os.path.exists(p): continue
        d = json.load(open(p, encoding='utf-8'))
        mats = {m['id']: m for m in d.get('materials', [])}
        names = {re.split(r'[:\s]', x)[0].lower() for m in mats.values() for x in m.get('people') or []}
        lines.append(f'\n## Task {n}\n\n| Item | Shared question/text words | Flags | Words outside Goethe A1 and lesson_words |\n|---|---|---|---|')
        for it in ([d['example']] if d.get('example') else []) + d.get('items', []):
            m = mats.get(it.get('material'))
            shared, flags = word_matching(it, m)
            flags += number_format(it, m)
            lv = level(it, mats, names)
            if flags: summary.append((it['id'], flags))
            lines.append(f"| {it['id']} | {', '.join(shared)} | {'; '.join(flags)} | {', '.join(lv)} |")
    return lines, summary

if __name__ == '__main__':
    sel = [int(a) for i, a in enumerate(sys.argv) if i and sys.argv[i - 1] == '--task'] or list(range(2, 14))
    lines, summary = run(sel)
    if '--task' not in sys.argv and '--items' not in sys.argv:
        os.makedirs(os.path.join(ROOT, 'checks'), exist_ok=True)
        open(os.path.join(ROOT, 'checks', 'autochecks.md'), 'w', encoding='utf-8').write(
            '# Automatic checks\n\nHeuristics (word matching FB A1/A2/A4; level vs Goethe A1 list + lesson_words). Read, don\'t trust blindly.\n' + '\n'.join(lines) + '\n')
        print('wrote checks/autochecks.md')
    else: print('\n'.join(lines))
    for i, f in summary: print('FLAG', i, '|', '; '.join(f))
    print(f'{len(summary)} items flagged')
