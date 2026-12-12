"""Validate items/task-NN.json against REQUIREMENTS.md, BRIEF.md and FORMAT.md.

  python3 -I tools/validate.py              # all tasks 2–13
  python3 -I tools/validate.py --task 5     # one task (repeatable: --task 5 --task 10)

Prints ERROR and WARN lines; exits 1 if any ERROR.
"""
import json, os, re, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reqs import parse, ROOT

STD = [
    'Read. Choose a, b or c.',
    'Read the question. Then listen. Choose a, b or c.',
    'Read the email. Choose a, b or c for each gap.',
    'Put the words in the right order.',
    'Read the form. Then listen. Type the missing information.',
    'Listen. Type the sentence.',
    'Read the message. Write a reply.',
    'Read the situation. Press record. Say one sentence.',
]
RESPONSES = {'mc', 'true_false', 'gap_typed', 'word_order', 'listen_type', 'written_reply', 'spoken_reply'}
OVERHEAD = 20          # seconds per task for instruction + example
TEXT_WORDS = {4: (30, 80), 9: (30, 80), 6: (60, 90)}
WPS = 2.0              # A1 recordings: ~2 words per second
UML = str.maketrans({'ä': 'ae', 'ö': 'oe', 'ü': 'ue', 'ß': 'ss', 'Ä': 'Ae', 'Ö': 'Oe', 'Ü': 'Ue'})

def words(s): return len(re.findall(r"[\wÄÖÜäöüß'’,.-]+", re.sub(r'\(\d\)', 'X', s or '')))
def norm(s): return re.sub(r'[^\wäöüß ]', '', (s or '').lower()).split()
def script_words(c): return sum(words(ln.split(':', 1)[1] if ':' in ln else ln) for ln in (c or '').split('\n'))

def check_task(n, tasks, rows, out):
    E = lambda m: out.append(('ERROR', n, m)); W = lambda m: out.append(('WARN', n, m))
    p = os.path.join(ROOT, 'items', f'task-{n:02}.json')
    if not os.path.exists(p): E('file missing: ' + p); return
    try: d = json.load(open(p, encoding='utf-8'))
    except Exception as e: E(f'invalid JSON: {e}'); return
    if d.get('task') != n: E('task field != %d' % n)
    for k in ('format', 'format_reason', 'task_instruction', 'rules'):
        if not str(d.get(k) or '').strip(): E(f'task field {k} missing')
    if d.get('task_instruction') and d['task_instruction'] not in STD: W('task_instruction not a standard instruction (FORMAT §3)')
    mats = {m.get('id'): m for m in d.get('materials', [])}
    if len(mats) != len(d.get('materials', [])): E('duplicate material ids')
    used = set()
    ex = d.get('example')
    want = {r['id']: r for r in rows if r['task'] == n}
    items = d.get('items', [])
    got = [i.get('id') for i in items]
    for m in sorted(set(want) - set(got)): E(f'missing item {m}')
    for m in sorted(set(got) - set(want)): E(f'unexpected item {m}')
    if len(got) != len(set(got)): E('duplicate item ids')
    if not ex: E('example missing')
    elif ex.get('id') != f'T{n:02}-example': E(f'example id must be T{n:02}-example')
    resp = [i.get('response') for i in items]
    if len(set(resp)) > 1: W(f'more than one response format in task: {sorted(set(resp))}')
    if ex and resp and ex.get('response') not in resp: E('example response format not used by any item')
    if resp.count('true_false') > 2: E('more than 2 true/false items')
    total = OVERHEAD
    for it in ([ex] if ex else []) + items:
        iid = it.get('id', '?'); is_ex = iid.endswith('example')
        e = lambda m: E(f'{iid}: {m}'); w = lambda m: W(f'{iid}: {m}')
        if not is_ex:
            r = want.get(iid)
            if r and it.get('lesson') != r['lesson']: e('lesson does not match id')
            total += it.get('time') or 0
        rt = it.get('response')
        if rt not in RESPONSES: e(f'response {rt!r} invalid'); continue
        for k in ('instruction', 'answer', 'clarity_check', 'cheat_check'):
            if not it.get(k): e(f'{k} missing')
        if not isinstance(it.get('time'), (int, float)) or it['time'] <= 0: e('time missing')
        mid = it.get('material'); mat = None
        if mid:
            mat = mats.get(mid)
            if not mat: e(f'material {mid} not found')
            else: used.add(mid)
        if not (it.get('situation') or (mat and mat.get('situation'))): e('no situation line (item or material)')
        audio = bool(mat and mat.get('kind') == 'audio')
        ins = it.get('instruction') or ''
        if not any(ins.startswith(s) for s in STD): w('instruction does not start with a standard instruction')
        if rt in ('written_reply', 'spoken_reply') and ins in STD: w('writing/speaking item needs a content line after the instruction')
        t = it.get('time') or 0
        rng = {'mc': (8, 45), 'true_false': (8, 40), 'gap_typed': (8, 45), 'word_order': (15, 45),
               'listen_type': (20, 60), 'written_reply': (35, 90), 'spoken_reply': (15, 50)}[rt]
        if t and not rng[0] <= t <= rng[1]: w(f'time {t}s outside usual {rng[0]}–{rng[1]}s for {rt}')
        if rt in ('mc', 'true_false'):
            opts = it.get('options') or {}
            keys = ['a', 'b', 'c'] if rt == 'mc' else ['a', 'b']
            if sorted(opts) != keys: e(f'options must be {keys}'); continue
            if any(not str(v).strip() for v in opts.values()): e('empty option')
            if len({str(v).strip().lower() for v in opts.values()}) < len(keys): e('duplicate options')
            if rt == 'true_false' and [opts['a'].lower(), opts['b'].lower()] != ['richtig', 'falsch']: e('true_false options must be richtig/falsch')
            for k, v in opts.items():
                nw = words(v)
                if nw > 4: (e if audio else w)(f'option {k} has {nw} words (max 4)')
            if it.get('answer') not in keys: e('answer must be one of ' + '/'.join(keys))
            elif not is_ex:
                wo = it.get('wrong_options') or {}
                need = [k for k in keys if k != it['answer']]
                if sorted(k for k in wo if str(wo[k]).strip()) != need: e(f'wrong_options must explain {need}')
            if rt == 'mc' and it.get('options'):
                lens = [len(str(v)) for v in opts.values()]
                if len(str(opts.get(it.get('answer'), ''))) == max(lens) and max(lens) > 1.5 * sorted(lens)[1]: w('correct option is clearly the longest')
        else:
            ans = it.get('answer')
            if rt in ('gap_typed', 'word_order', 'listen_type', 'written_reply', 'spoken_reply') and not (isinstance(ans, list) and ans):
                e('answer must be a non-empty list'); continue
        if rt == 'gap_typed':
            low = {a.lower() for a in ans}
            for a in ans:
                if re.search('[äöüßÄÖÜ]', a) and a.translate(UML).lower() not in low:
                    e(f'accepted answers lack transliteration of {a!r} ({a.translate(UML)})')
        if rt == 'word_order':
            tok = it.get('tokens') or []
            if not 4 <= len(tok) <= 7: e(f'{len(tok)} tokens (need 4–7)')
            tk = sorted(w_ for t_ in tok for w_ in norm(t_))
            for a in ans:
                if sorted(norm(a)) != tk: e(f'accepted order {a!r} does not use exactly the tokens')
            if tok and ' '.join(norm(' '.join(tok))) == ' '.join(norm(ans[0])): e('tokens are shown in the correct order')
        if rt == 'listen_type':
            if not audio: e('listen_type needs an audio material')
            nw = len(norm(ans[0]))
            if not 5 <= nw <= 9: e(f'sentence has {nw} words (need 5–9)')
            if mat and ' '.join(norm(ans[0])) not in ' '.join(norm(mat.get('content'))): e('sentence not found in the audio script')
        if rt in ('written_reply', 'spoken_reply'):
            cp = it.get('checkpoints') or []
            if len(cp) != 2 or any(not (c.get('name') and c.get('counts_if')) for c in cp): e('needs exactly 2 checkpoints with name and counts_if')
        if audio and mat.get('plays') not in (1, 2): e('audio plays must be 1 or 2')
        if rt in ('mc',) and audio and not is_ex and not it.get('question'): e('audio choice item needs a question on screen')
    if ex and ex.get('material'): used.add(ex['material'])
    for mid, m in mats.items():
        if m.get('kind') not in ('audio', 'text'): E(f'{mid}: kind must be audio or text')
        if not m.get('content'): E(f'{mid}: content missing')
        if not isinstance(m.get('time'), (int, float)): E(f'{mid}: time missing')
        if mid not in used: W(f'{mid}: material not used by any item')
        if m.get('kind') == 'audio':
            if m.get('plays') not in (1, 2): E(f'{mid}: plays must be 1 or 2')
            bad = [ln for ln in m.get('content', '').split('\n') if ln.strip() and not re.match(r'^[^:]{1,25}:', ln)]
            if bad: E(f'{mid}: script line without speaker: {bad[0][:40]!r}')
            est = script_words(m.get('content')) / WPS * (m.get('plays') or 1) + 3 * (m.get('plays') or 1)
            if (m.get('time') or 0) < 0.8 * est: W(f'{mid}: time {m.get("time")}s looks short for {script_words(m.get("content"))} words × {m.get("plays")} plays (≈{est:.0f}s)')
        else:
            lo_hi = TEXT_WORDS.get(n)
            nw = words(m.get('content'))
            if lo_hi and not (lo_hi[0] - 5 <= nw <= lo_hi[1] + 5) and not mid.endswith('EX'):
                W(f'{mid}: {nw} words (target {lo_hi[0]}–{lo_hi[1]})')
        total += m.get('time') or 0
    if n == 6:
        txt = ' '.join(m.get('content', '') for m in mats.values())
        for g in range(1, 7):
            if f'({g})' not in txt: E(f'gap ({g}) not found in the email')
    budget = tasks[n]['minutes'] * 60
    if total > budget: E(f'time {total}s > {budget}s task budget (incl. {OVERHEAD}s instruction/example)')
    elif total > 0.95 * budget: W(f'time {total}s of {budget}s: little or no time to spare')
    keys = [i.get('answer') for i in items if i.get('response') in ('mc', 'true_false')]
    if len(keys) >= 3:
        cnt = {k: keys.count(k) for k in 'abc'}
        mcn = [i for i in items if i.get('response') == 'mc']
        if mcn and max(cnt.values()) - min(cnt.values()) > (1 if len(keys) < 9 else 2): W(f'key spread uneven: {cnt}')
        for i in range(len(keys) - 2):
            if keys[i] == keys[i + 1] == keys[i + 2]: W(f'three {keys[i]!r} keys in a row (items {i+1}–{i+3})'); break
    out.append(('INFO', n, f'{len(items)} items, time {total}/{budget}s'))

def main():
    tasks, rows = parse()
    sel = [int(a) for i, a in enumerate(sys.argv) if i and sys.argv[i - 1] == '--task'] or list(range(2, 14))
    out = []
    for n in sel: check_task(n, tasks, rows, out)
    err = 0
    for lvl, n, m in out:
        print(f'{lvl:5} T{n:02} {m}'); err += lvl == 'ERROR'
    print(f'{err} errors, {sum(1 for o in out if o[0] == "WARN")} warnings')
    sys.exit(1 if err else 0)

if __name__ == '__main__':
    main()
