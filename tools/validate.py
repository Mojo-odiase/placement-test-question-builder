"""Validate items/task-NN.json against REQUIREMENTS.md, BRIEF.md, FORMAT.md (v2) and feedback/run-1.md.

  python3 -I tools/validate.py                 # all tasks 2–13
  python3 -I tools/validate.py --task 5        # one task (repeatable)
  python3 -I tools/validate.py --items DIR     # another item folder

Prints ERROR and WARN lines; exits 1 if any ERROR. Word matching, number format and level are also
checked here in short form; tools/autochecks.py writes the full report.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reqs import parse, ROOT, items_dir
from autochecks import word_matching, number_format, content, stem, material_text

STD = [
    'Read. Choose a, b or c.',
    'Read the question. Then listen. Choose a, b or c.',
    'Read. Choose picture A, B or C.',
    'Read the question. Then listen. Choose picture A, B or C.',
    'Read the email. Choose a, b or c for each gap.',
    'Put the words in the right order.',
    'Read the form. Then listen. Type the missing information.',
    'Listen. Type the sentence.',
    'Read the message. Choose the best reply.',
    'Read the message. Write a reply.',
    'Read the card. Press record. Answer in German.',
]
CHOICE = {'mc', 'mc_picture', 'true_false', 'choose_reply'}
TYPED = {'gap_typed', 'word_order', 'listen_type'}
PROD = {'written_reply', 'spoken_reply'}
RESPONSES = CHOICE | TYPED | PROD
TIME_RANGE = {'mc': (8, 45), 'mc_picture': (8, 45), 'true_false': (8, 40), 'choose_reply': (15, 50), 'gap_typed': (8, 45),
              'word_order': (15, 45), 'listen_type': (20, 60), 'written_reply': (35, 90), 'spoken_reply': (15, 50)}
OVERHEAD = 20
TEXT_WORDS = {4: (30, 80), 9: (30, 80), 6: (60, 90)}
WPS = 2.0
NUMW = {'null': '0', 'eins': '1', 'zwei': '2', 'drei': '3', 'vier': '4', 'fünf': '5', 'sechs': '6', 'sieben': '7', 'acht': '8', 'neun': '9', 'zehn': '10'}

def words(s): return len(re.findall(r"[\wÄÖÜäöüß'’,.-]+", re.sub(r'\(\d\)', 'X', s or '')))
def script_words(c): return sum(words(ln.split(':', 1)[1] if ':' in ln else ln) for ln in (c or '').split('\n'))
def grader_norm(s):
    """What the grader treats as equal (FORMAT §5): case, punctuation, spaces, umlauts, small number words."""
    s = (s or '').lower().translate(str.maketrans({'ä': 'ae', 'ö': 'oe', 'ü': 'ue', 'ß': 'ss'}))
    s = re.sub(r'[^\w ]', ' ', s)
    s = ' '.join(NUMW.get(w, w) for w in s.split())
    return s.replace(' ', '')
def norm_tokens(s): return re.sub(r'[^\wäöüß ]', '', (s or '').lower()).split()
def has_word(text, w):
    t = (text or '').lower()
    return w.lower() in t or (len(w) > 4 and stem(w) in t)

def check_task(n, tasks, rows, out, names_seen):
    E = lambda m: out.append(('ERROR', n, m)); W = lambda m: out.append(('WARN', n, m))
    p = os.path.join(items_dir(), f'task-{n:02}.json')
    if not os.path.exists(p): E('file missing: ' + p); return
    try: d = json.load(open(p, encoding='utf-8'))
    except Exception as e: E(f'invalid JSON: {e}'); return
    if d.get('task') != n: E('task field != %d' % n)
    for k in ('format', 'format_reason', 'task_instruction', 'rules'):
        if not str(d.get(k) or '').strip(): E(f'task field {k} missing')
    if d.get('task_instruction') and d['task_instruction'] not in STD: W('task_instruction is not a standard instruction (FORMAT §3)')
    if n in (12, 13) and not d.get('scoring_explanation'): E('scoring_explanation missing (shown under the example)')
    mats = {m.get('id'): m for m in d.get('materials', [])}
    if len(mats) != len(d.get('materials', [])): E('duplicate material ids')
    ex = d.get('example')
    want = {r['id']: r for r in rows if r['task'] == n}
    items = d.get('items', [])
    got = [i.get('id') for i in items]
    for m in sorted(set(want) - set(got)): E(f'missing item {m}')
    for m in sorted(set(got) - set(want)): E(f'unexpected item {m}')
    if len(got) != len(set(got)): E('duplicate item ids')
    if not ex: E('example missing')
    elif ex.get('id') != f'T{n:02}-example': E(f'example id must be T{n:02}-example')
    uses = {}
    for it in ([ex] if ex else []) + items:
        if it.get('material'): uses.setdefault(it['material'], []).append(it.get('id'))
    resp = [i.get('response') for i in items]
    if len(set(resp)) > 1: W(f'more than one response format in task: {sorted(set(resp))}')
    if ex and resp and ex.get('response') not in resp: W('example response format differs from all items')
    if resp.count('true_false') > 2: E('more than 2 true/false items')
    total = OVERHEAD
    for it in ([ex] if ex else []) + items:
        iid = it.get('id', '?'); is_ex = iid.endswith('example')
        e = lambda m: E(f'{iid}: {m}'); w = lambda m: W(f'{iid}: {m}')
        rt = it.get('response')
        if rt not in RESPONSES: e(f'response {rt!r} invalid'); continue
        if not is_ex:
            r = want.get(iid)
            if r and it.get('lesson') != r['lesson']: e('lesson does not match id')
            total += it.get('time') or 0
        if not isinstance(it.get('version'), int) or it['version'] < 1: e('version must be an integer ≥ 1')
        for k in ('change_log', 'open_questions', 'course_team_questions', 'lesson_words'):
            if not isinstance(it.get(k, None), list): e(f'{k} must be a list (may be empty)')
        if (it.get('version') or 1) > 1 and not it.get('change_log'): e('version > 1 but change_log is empty')
        for k in ('instruction', 'answer', 'clarity_check', 'cheat_check'):
            if not it.get(k): e(f'{k} missing')
        t = it.get('time')
        if not isinstance(t, (int, float)) or t <= 0: e('time missing')
        else:
            lo, hi = TIME_RANGE[rt]
            if not lo <= t <= hi: w(f'time {t}s outside usual {lo}–{hi}s for {rt}')
        mid = it.get('material'); mat = mats.get(mid) if mid else None
        if mid and not mat: e(f'material {mid} not found')
        shared = mid and len(uses.get(mid, [])) > 1
        if it.get('situation') and shared:
            e('item situation on a shared material is not shown: put the condition into the question (FB A7)')
        if rt not in PROD and rt != 'choose_reply' and not (it.get('situation') or (mat and mat.get('situation'))):
            e('no situation line (item or material)')
        audio = bool(mat and mat.get('kind') == 'audio')
        if audio and mat.get('plays') not in (1, 2): e('audio plays must be 1 or 2')
        # choice items
        if rt in CHOICE:
            keys = ['a', 'b'] if rt == 'true_false' else ['a', 'b', 'c']
            if rt == 'mc_picture':
                pics = it.get('pictures') or {}
                if sorted(pics) != keys: e('pictures must have a, b, c drawing briefs')
                for k, v in pics.items():
                    if '\n' in v or len(v.split()) > 15: w(f'picture brief {k} should be one short line')
                    if re.search(r'[„“"]', v): e(f'picture brief {k} contains quoted text (no words in pictures)')
                if not it.get('question'): e('picture item needs a German question')
            else:
                opts = it.get('options') or {}
                if sorted(opts) != keys: e(f'options must be {keys}'); continue
                if any(not str(v).strip() for v in opts.values()): e('empty option')
                if len({str(v).strip().lower() for v in opts.values()}) < len(keys): e('duplicate options')
                if rt == 'true_false' and [opts['a'].lower(), opts['b'].lower()] != ['richtig', 'falsch']: e('true_false options must be richtig/falsch')
                if rt != 'choose_reply':
                    for k, v in opts.items():
                        nw = words(v)
                        if nw > 4: (e if audio else w)(f'option {k} has {nw} words (max 4)')
            if it.get('answer') not in keys: e('answer must be one of ' + '/'.join(keys))
            elif not is_ex:
                need = [k for k in keys if k != it['answer']]
                wo = it.get('wrong_options') or {}
                if sorted(k for k in wo if str(wo[k]).strip()) != need: e(f'wrong_options must explain {need}')
                if mat and rt in ('mc', 'mc_picture'):
                    src = it.get('wrong_option_sources') or {}
                    if sorted(src) != need or any(v not in ('text', 'none') for v in src.values()):
                        e(f'wrong_option_sources must give "text" or "none" for {need} (FB A3)')
                    elif list(src.values()).count('none') > 1: e('more than one wrong option not from the text (FB A3)')
                    if rt == 'mc' and src:
                        tst = {stem(x) for x in content(material_text(mat))}
                        for k in need:
                            cw = content((it.get('options') or {}).get(k, ''))
                            if src.get(k) == 'text' and cw and not any(stem(x) in tst for x in cw) and not re.search(r'\d', (it.get('options') or {}).get(k, '')):
                                w(f'wrong option {k} is marked "text" but none of its words is in the material')
            # word matching / number format (FB A1, A2, A4)
            _, flags = word_matching(it, mat)
            for f in flags + number_format(it, mat): (e if f.startswith('A4') else w)(f)
        # choose_reply and production cards
        if rt == 'choose_reply' or rt in PROD:
            c = it.get('card') or {}
            for k in ('situation', 'action', 'german', 'words'):
                if not c.get(k): e(f'card.{k} missing')
            cw = c.get('words') or []
            if not 1 <= len(cw) <= 2: e('card needs 1–2 words')
            for x in cw:
                if re.search(r'[–()/,]|\s-\s', x): e(f'card word {x!r} must be a plain word: no pairs or hints (FB E17)')
            if rt == 'choose_reply':
                for k, v in (it.get('options') or {}).items():
                    for x in cw:
                        if not all(has_word(v, y) for y in re.sub(r'\d+', ' ', x).split()): w(f'reply {k} does not contain card word {x!r} literally: confirm it uses it by meaning (FB E19)')
                    if re.search(r'\d', v): e(f'reply {k} has digits: write numbers as words (FB E19)')
        if rt in PROD:
            if not it.get('task_check'): e('task_check missing (what counts as doing the action)')
            rb = it.get('rubric_examples') or {}
            if sorted(rb) != ['0', '0.5', '1'] or any(not (v.get('answer') and v.get('why')) for v in rb.values()):
                e('rubric_examples needs "1", "0.5", "0", each with answer and why (FB E20)')
            elif not is_ex:
                for x in (it.get('card') or {}).get('words') or []:
                    if not has_word(rb['1']['answer'], x): w(f'1-point example does not use card word {x!r}')
        # typed
        if rt in TYPED:
            ans = it.get('answer')
            if not (isinstance(ans, list) and ans): e('answer must be a non-empty list'); continue
            ns = [grader_norm(a) for a in ans]
            dup = sorted({a for a, x in zip(ans, ns) if ns.count(x) > 1})
            if dup: w(f'accepted answers equal under the grader rules, list once: {dup[:3]}')
        if rt == 'word_order':
            tok = it.get('tokens') or []
            if not 4 <= len(tok) <= 7: e(f'{len(tok)} tokens (need 4–7)')
            tk = sorted(x for t_ in tok for x in norm_tokens(t_))
            for a in it['answer']:
                if sorted(norm_tokens(a)) != tk: e(f'accepted order {a!r} does not use exactly the tokens')
        if rt == 'listen_type':
            a0 = it['answer'][0]
            if not audio: e('listen_type needs an audio material')
            if not 5 <= len(norm_tokens(a0)) <= 9: e(f'sentence has {len(norm_tokens(a0))} words (need 5–9)')
            if mat and ' '.join(norm_tokens(a0)) not in ' '.join(norm_tokens(mat.get('content'))): e('sentence not found in the audio script')
    for mid, m in mats.items():
        if m.get('kind') not in ('audio', 'text'): E(f'{mid}: kind must be audio or text')
        if not m.get('content'): E(f'{mid}: content missing')
        if not isinstance(m.get('time'), (int, float)): E(f'{mid}: time missing')
        if mid not in uses: W(f'{mid}: material not used by any item')
        if not isinstance(m.get('people', None), list): E(f'{mid}: people must be a list (may be empty)')
        for pr in m.get('people') or []:
            nm = re.split(r'[:,]', pr)[0].strip()
            if nm and nm.split()[-1] not in m.get('content', '') and nm.split()[0] not in m.get('content', ''):
                W(f'{mid}: person {nm!r} not found in the content')
            key = nm.lower()
            if key in names_seen and names_seen[key] != mid: E(f'{mid}: name {nm!r} already used in {names_seen[key]} (FB B11: one name, one person)')
            names_seen.setdefault(key, mid)
        if m.get('kind') == 'audio':
            if m.get('plays') not in (1, 2): E(f'{mid}: plays must be 1 or 2')
            bad = [ln for ln in m.get('content', '').split('\n') if ln.strip() and not re.match(r'^[^:]{1,25}:', ln)]
            if bad: E(f'{mid}: script line without speaker: {bad[0][:40]!r}')
            est = script_words(m.get('content')) / WPS * (m.get('plays') or 1) + 3 * (m.get('plays') or 1)
            if (m.get('time') or 0) < 0.8 * est: W(f'{mid}: time {m.get("time")}s looks short (≈{est:.0f}s)')
        else:
            lo_hi = TEXT_WORDS.get(n); nw = words(m.get('content'))
            if lo_hi and not (lo_hi[0] - 5 <= nw <= lo_hi[1] + 5) and not mid.endswith('EX'): W(f'{mid}: {nw} words (target {lo_hi[0]}–{lo_hi[1]})')
        total += m.get('time') or 0
    if n == 6:
        txt = ' '.join(m.get('content', '') for m in mats.values())
        for g in range(1, 7):
            if f'({g})' not in txt: E(f'gap ({g}) not found in the email')
    budget = tasks[n]['minutes'] * 60
    if total > budget: E(f'time {total}s > {budget}s task budget')
    elif total > 0.95 * budget: W(f'time {total}s of {budget}s: little or no time to spare')
    keys = [i.get('answer') for i in items if i.get('response') in CHOICE]
    if len(keys) >= 3:
        cnt = {k: keys.count(k) for k in 'abc'}
        if max(cnt.values()) - min(cnt.values()) > (1 if len(keys) < 9 else 2): W(f'key spread uneven: {cnt}')
        for i in range(len(keys) - 2):
            if keys[i] == keys[i + 1] == keys[i + 2]: W(f'three {keys[i]!r} keys in a row'); break
    out.append(('INFO', n, f'{len(items)} items, time {total}/{budget}s'))

def main():
    tasks, rows = parse()
    sel = [int(a) for i, a in enumerate(sys.argv) if i and sys.argv[i - 1] == '--task'] or list(range(2, 14))
    out, names = [], {}
    if sel != list(range(2, 14)):   # names must be unique across the whole test: preload the other tasks
        for n in range(2, 14):
            if n in sel: continue
            p = os.path.join(items_dir(), f'task-{n:02}.json')
            if os.path.exists(p):
                try:
                    for m in json.load(open(p, encoding='utf-8')).get('materials', []):
                        for pr in m.get('people') or []: names.setdefault(re.split(r'[:,]', pr)[0].strip().lower(), m['id'])
                except Exception: pass
    for n in sel: check_task(n, tasks, rows, out, names)
    err = 0
    for lvl, n, m in out:
        print(f'{lvl:5} T{n:02} {m}'); err += lvl == 'ERROR'
    print(f'{err} errors, {sum(1 for o in out if o[0] == "WARN")} warnings')
    sys.exit(1 if err else 0)

if __name__ == '__main__':
    main()
