"""The three automatic checks of the B1 brief ("How to deliver"): word matching, level, global items.

  python3 -I b1/tools/autochecks.py               # all sections -> b1/checks/autochecks.md (+ flags on stdout)
  python3 -I b1/tools/autochecks.py --section 6   # one section, stdout only (repeatable)
  python3 -I b1/tools/autochecks.py --items DIR

1 Word matching (A1 rules 1, 2, 4): every content word that appears in both the question and the
  text; flags rule 1 (a shared word sits in one sentence with the key and no wrong option), rule 2
  (the key's words are in the text, no wrong option's are) and rule 4 (same digits in text and option).
2 Level: German words in materials, questions, options, tokens and cards that are neither in the
  Goethe B1 word list (sources/goethe-b1-wortliste.txt, plus the A1 list one level up) with rough
  stemming and compound splitting, nor in the item's `lesson_words`, nor a name in `people`.
3 Global items: for every item tagged le_glob / ho_glob, the best single-sentence match for the key
  and for each wrong option (share of the option's content words found in one sentence). Flags the
  item when one sentence holds most of the key (>= 0.6) or clearly more of the key than of any wrong
  option (+0.34). Headline items with `paragraph` are checked against that paragraph.
All three are heuristics for a human to read, not verdicts.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reqs import ROOT, items_dir

STOP = set('''der die das den dem des ein eine einen einem einer eines kein keine keinen keinem keiner
ich du er sie es wir ihr mich dich sich uns euch mir dir ihm ihn ihnen mein meine meinen meinem meiner dein deine sein seine seinen ihre ihren unser unsere euer
und oder aber nicht auch noch nur schon sehr gern bitte ja nein so dann jetzt heute denn doch mal
in im ins an am auf aus bei beim mit nach von vom zu zum zur für um bis über unter vor hinter neben zwischen pro durch gegen ohne
ist sind bin bist war waren wäre hat habe hast haben hatte hatten wird werden wurde würde kann können konnte muss müssen soll sollte möchte will
was wie wo wer wann warum welche welcher welches welchen woher wohin viel viele mehr
da hier dort man alle alles etwas dass wenn weil als ob dieser diese dieses diesen''' .split())
SUF = ['en', 'em', 'er', 'es', 'e', 'n', 's', 't', 'st', 'et', 'est', 'te', 'ten', 'tet', 'nen', 'ern']

def toks(s): return re.findall(r"[A-Za-zÄÖÜäöüß]+", s or '')
def content(s): return [t.lower() for t in toks(s) if len(t) >= 3 and t.lower() not in STOP]
def stem(w):
    w = w.lower()
    for s in sorted(SUF, key=len, reverse=True):
        if w.endswith(s) and len(w) - len(s) >= 3: return w[:-len(s)]
    return w
def sentences(s):
    out = []
    for ln in (s or '').split('\n'):
        ln = re.sub(r'^[^:\n]{1,25}:\s', '', ln)          # drop speaker labels
        out += [x for x in re.split(r'(?<=[.!?])\s+', ln) if x.strip()]
    return out
def paragraphs(s): return [p for p in re.split(r'\n\s*\n', s or '') if p.strip()]

_G = None
def wordlist():
    global _G
    if _G is None:
        _G = set(STOP)
        for f in ('goethe-b1-wortliste.txt',):
            p = os.path.join(ROOT, 'sources', f)
            if os.path.exists(p): _G |= {t.lower() for t in toks(open(p, encoding='utf-8').read())}
        p = os.path.join(os.path.dirname(ROOT), 'sources', 'goethe-a1-wortliste.txt')
        if os.path.exists(p): _G |= {t.lower() for t in toks(open(p, encoding='utf-8').read())}
    return _G

def known(w, depth=0):
    G = wordlist(); w = w.lower()
    cands = {w, w + 'en', w + 'n', w + 'e'}
    for s in SUF:
        if w.endswith(s) and len(w) - len(s) >= 2:
            b = w[:-len(s)]; cands |= {b, b + 'en', b + 'n', b + 'e'}
    if w.startswith('ge') and len(w) > 5:
        b = w[2:]; cands |= {b, b[:-1] + 'en', b[:-1] + 'n', b[:-2] + 'en', b + 'en'}
    for pre in ('ab', 'an', 'auf', 'aus', 'bei', 'ein', 'mit', 'nach', 'vor', 'zu', 'zurück', 'weg', 'um', 'durch', 'über', 'unter', 'hin', 'her'):
        if w.startswith(pre + 'ge') and len(w) > len(pre) + 5:
            b = w[len(pre) + 2:]; cands |= {pre + b, pre + b[:-1] + 'en', pre + b[:-2] + 'en', pre + b + 'en'}
        if w.startswith(pre + 'zu') and len(w) > len(pre) + 4: cands.add(pre + w[len(pre) + 2:])
    if any(c in G for c in cands): return True
    if depth == 0:
        for i in range(3, len(w) - 2):
            a, b = w[:i], w[i:]
            if (known(a, 1) or (a[-1:] in 'sn' and known(a[:-1], 1))) and known(b, 1): return True
    return False

def material_text(m): return (m or {}).get('content', '') or ''

def scope_text(it, mat):
    """The text the item is about: the paragraph for headline items, else the whole material."""
    t = material_text(mat)
    p = it.get('paragraph')
    if p:
        ps = paragraphs(t)
        if 1 <= p <= len(ps): return ps[p - 1]
    return t

CHOICE_ON_MATERIAL = ('mc', 'true_false')

def word_matching(it, mat):
    """(shared words, flags) for one choice item on a text or recording."""
    if not mat or it.get('response') not in CHOICE_ON_MATERIAL: return [], []
    text = scope_text(it, mat); tstems = {stem(w) for w in content(text)}
    shared = sorted({w for w in content(it.get('question')) if stem(w) in tstems})
    opts = it.get('options') or {}; key = it.get('answer'); flags = []
    if opts and it.get('response') == 'mc' and key in opts:
        for w in shared:
            for snt in sentences(text):
                ss = {stem(x) for x in content(snt)}
                if stem(w) not in ss: continue
                hit = [k for k, v in opts.items() if content(v) and any(stem(x) in ss for x in content(v))]
                if hit == [key]: flags.append(f"rule 1 word matching: '{w}' and the key share the sentence «{snt.strip()[:70]}», no wrong option does")
        in_text = lambda v: content(v) and all(stem(x) in tstems for x in content(v))
        if in_text(opts[key]) and not any(in_text(v) for k, v in opts.items() if k != key):
            flags.append('rule 2: all of the key\'s words are in the text, no wrong option\'s are')
    return shared, flags

def number_format(it, mat):
    if not mat or it.get('response') != 'mc': return []
    digs = set(re.findall(r'\d+', material_text(mat)))
    return [f"rule 4 number format: option {k} repeats the text's digits {sorted(set(re.findall(r'[0-9]+', v)) & digs)} (switch digits/words)"
            for k, v in (it.get('options') or {}).items() if set(re.findall(r'\d+', v)) & digs]

def coverage(option, snt):
    cw = {stem(x) for x in content(option)}
    if not cw: return 0.0
    ss = {stem(x) for x in content(snt)}
    return len(cw & ss) / len(cw)

def global_check(it, mat):
    """None for non-global items, else (report, flag or '')."""
    if it.get('fs') not in ('le_glob', 'ho_glob') or not mat: return None
    opts = it.get('options') or {}; key = it.get('answer')
    if key not in opts: return ('no options', '')
    snts = sentences(scope_text(it, mat))
    best = {}
    for k, v in opts.items():
        sc = [(coverage(v, s), s) for s in snts] or [(0.0, '')]
        best[k] = max(sc, key=lambda x: x[0])
    kc, ks = best[key]
    wmax = max([best[k][0] for k in opts if k != key] or [0])
    rep = f"key {key} best sentence {kc:.2f}" + (f" «{ks.strip()[:60]}»" if kc else '') + '; wrong ' + ', '.join(f"{k} {best[k][0]:.2f}" for k in sorted(opts) if k != key)
    flag = ''
    nkey = len({stem(x) for x in content(opts[key])})
    if nkey >= 2 and kc >= 0.6: flag = 'global: one sentence holds most of the key'
    elif kc >= wmax + 0.34 and kc > 0: flag = 'global: one sentence matches the key clearly better than any wrong option'
    return rep, flag

def german_strings(it, mats):
    s = [it.get('question') or ''] + list((it.get('options') or {}).values()) + list(it.get('tokens') or [])
    c = it.get('card') or {}
    s.append(c.get('german') or '')
    m = mats.get(it.get('material'))
    if m: s += [re.sub(r'^[^:\n]{1,25}:', '', ln) for ln in material_text(m).split('\n')]
    return ' '.join(s)

def level(it, mats, names):
    allowed = set(names)
    for w in it.get('lesson_words') or []: allowed |= {x.lower() for x in toks(w)}
    return sorted({w for w in toks(german_strings(it, mats)) if len(w) > 2 and w.lower() not in allowed and not known(w)})

def load(n):
    p = os.path.join(items_dir(), f'section-{n:02}.json')
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else None

def names_of(d):
    return {x.lower() for m in d.get('materials', []) + d.get('examples', []) + d.get('items', []) for pr in m.get('people') or [] for x in toks(re.split(r'[:,(]', pr)[0])}

def run(sel):
    lines, flagged = [], []
    for n in sel:
        d = load(n)
        if not d: continue
        mats = {m['id']: m for m in d.get('materials', [])}; names = names_of(d)
        lines.append(f'\n## Section {n}\n\n| Item | 1 Question words also in the text | Flags | 2 Words outside Goethe B1 and lesson_words | 3 Global: best single sentence |\n|---|---|---|---|---|')
        for it in d.get('examples', []) + d.get('items', []):
            m = mats.get(it.get('material'))
            shared, flags = word_matching(it, m)
            flags += number_format(it, m)
            g = global_check(it, m)
            if g and g[1]: flags.append(g[1])
            if flags and not it['id'].startswith('example'): flagged.append((it['id'], flags))
            lines.append(f"| {it['id']} | {', '.join(shared)} | {'; '.join(flags)} | {', '.join(level(it, mats, names))} | {g[0] if g else ''} |")
    return lines, flagged

if __name__ == '__main__':
    sel = [int(a) for i, a in enumerate(sys.argv) if i and sys.argv[i - 1] == '--section'] or list(range(1, 13))
    lines, flagged = run(sel)
    if '--section' not in sys.argv and '--items' not in sys.argv:
        os.makedirs(os.path.join(ROOT, 'checks'), exist_ok=True)
        open(os.path.join(ROOT, 'checks', 'autochecks.md'), 'w', encoding='utf-8').write(
            '# Automatic checks (B1)\n\n1 word matching (A1 rules 1, 2, 4) · 2 level vs Goethe B1 list + lesson_words · 3 global items vs single sentences. Heuristics: read, don\'t trust blindly.\n'
            + '\n'.join(lines) + '\n')
        print('wrote b1/checks/autochecks.md')
    else: print('\n'.join(lines))
    for i, f in flagged: print('FLAG', i, '|', '; '.join(f))
    print(f'{len(flagged)} items flagged')
