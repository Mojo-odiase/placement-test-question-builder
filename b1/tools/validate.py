"""Validate b1/items/section-NN.json against b1/REQUIREMENTS.md, b1/BRIEF.md and b1/FORMAT.md.

  python3 -I b1/tools/validate.py                  # all sections, plus test-wide checks
  python3 -I b1/tools/validate.py --section 6      # one section (repeatable); names still checked test-wide
  python3 -I b1/tools/validate.py --items DIR

Prints ERROR / WARN / INFO lines; exits 1 on any ERROR.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reqs import parse, items_by_section, row_by_id, ROOT, items_dir, EXAMPLES, PART_BUDGET, FS_POINTS
from autochecks import word_matching, number_format, content, stem, material_text, paragraphs, global_check

STD = [
    'Read the sentence. Choose the word that fits: a, b or c.',
    'Put the words in the right order.',
    'Read the text. Choose a, b or c.',
    'Read the article. Which heading fits the paragraph? Choose a, b or c.',
    'Read the posts. Choose a, b or c.',
    'Read the email. Choose a, b or c for each gap.',
    'Read the question. Then listen. Choose a, b or c.',
    'Read the three answers. Then listen. Choose the best answer.',
    'Listen. Type the sentence.',
    'Read the card. Then press record. Answer in German.',
    'Read the card. Then listen to the message. Press record and answer in German.',
    'Read the message and the card. Write your answer in German.',
]
CHOICE = {'mc', 'true_false', 'choose_reaction'}
TYPED = {'gap_typed', 'word_order', 'listen_type'}
PROD = {'written_reply', 'spoken_reply'}
RESPONSES = CHOICE | TYPED | PROD
VERBS = set('''say tell describe explain suggest give name answer ask agree disagree politely write thank apologise apologize
invite accept decline offer recommend compare introduce mention talk reply react report share propose wish congratulate
show express describe state'''.split())
NOTE = "Your answer doesn't have to be true."
GLOBAL = {'le_glob', 'ho_glob'}; DETAIL = {'le_det', 'ho_det'}
FAMILY = lambda t: t[:2] if t in GLOBAL | DETAIL else t
FS_COUNT = {6: {'le_glob': 2, 'le_det': 4}, 9: {'le_glob': 3, 'le_det': 3}, 10: {'ho_glob': 2, 'ho_det': 6},
            (11, 'A'): {'ho_glob': 3}, (11, 'B'): {'ho_det': 3}}
WPS = 2.3   # spoken words per second, natural speed

def words(s): return len(re.findall(r"[\wÄÖÜäöüß'’-]+", re.sub(r'\(\d\)', ' X ', s or '')))
def script_words(c): return sum(words(ln.split(':', 1)[1] if ':' in ln else ln) for ln in (c or '').split('\n'))
def grader_norm(s):
    s = (s or '').lower().translate(str.maketrans({'ä': 'ae', 'ö': 'oe', 'ü': 'ue', 'ß': 'ss'}))
    return re.sub(r'[^\w]', '', s)
def norm_tokens(s): return re.sub(r'[^\wäöüß ]', '', (s or '').lower()).split()

def check_section(n, secs, rows, out, names_seen):
    E = lambda m: out.append(('ERROR', n, m)); W = lambda m: out.append(('WARN', n, m))
    p = os.path.join(items_dir(), f'section-{n:02}.json')
    if not os.path.exists(p): E('file missing: ' + p); return None
    try: d = json.load(open(p, encoding='utf-8'))
    except Exception as e: E(f'invalid JSON: {e}'); return None
    if d.get('section') != n: E(f'section field != {n}')
    for k in ('format', 'format_reason', 'section_instruction', 'rules'):
        if not str(d.get(k) or '').strip(): E(f'section field {k} missing')
    if d.get('section_instruction') and d['section_instruction'] not in STD: W('section_instruction is not a standard instruction (FORMAT §3): explain in format_reason')
    has_parts = n in (1, 11, 12)
    if has_parts:
        pr = d.get('parts') or {}
        if sorted(pr) != ['A', 'B']: E('parts A and B required')
        for k, v in pr.items():
            for f in ('format', 'instruction', 'rules'):
                if not str((v or {}).get(f) or '').strip(): E(f'part {k}: {f} missing')
    mats = {m.get('id'): m for m in d.get('materials', [])}
    if len(mats) != len(d.get('materials', [])): E('duplicate material ids')
    req_items = {x['id']: x for x in items_by_section(rows).get(n, [])}
    items = d.get('items', []); exs = d.get('examples', [])
    got = [i.get('id') for i in items]
    for m in sorted(set(req_items) - set(got)): E(f'missing item {m}')
    for m in sorted(set(got) - set(req_items)): E(f'unexpected item {m}')
    if len(got) != len(set(got)): E('duplicate item ids')
    ex_ids = [x.get('id') for x in exs]
    if sorted(ex_ids) != sorted(EXAMPLES[n]): E(f'examples must be {EXAMPLES[n]}, got {ex_ids}')
    uses = {}
    for it in exs + items:
        if it.get('material'): uses.setdefault(it['material'], []).append(it.get('id'))
    # one format per section / part
    by_part = {}
    for it in items: by_part.setdefault(it.get('part'), set()).add(it.get('response'))
    for pt, rs in by_part.items():
        if len(rs) > 1: W(f'more than one response format in {"part " + pt if pt else "section"}: {sorted(rs)}')
    for ex in exs:
        if ex.get('response') not in by_part.get(ex.get('part'), {ex.get('response')}): W(f"{ex.get('id')}: response differs from the items of its part")
    if [i.get('response') for i in items].count('true_false') > 2: E('more than 2 true/false items')
    # sub-skill tags and global/detail counts
    fsc = {}
    for it in items:
        r = req_items.get(it.get('id'))
        if not r: continue
        want = r['rows'][0]['fs']
        if it.get('fs') != want:
            if it.get('fs') and FAMILY(it['fs']) == FAMILY(want) and want in GLOBAL | DETAIL:
                if not str(it.get('fs_note') or '').strip(): E(f"{it['id']}: fs swapped {want} -> {it['fs']} without fs_note")
            else: E(f"{it['id']}: fs {it.get('fs')!r} must be {want!r}")
        key = (n, it.get('part')) if (n, it.get('part')) in FS_COUNT else n
        fsc.setdefault(key, {}); fsc[key][it.get('fs')] = fsc[key].get(it.get('fs'), 0) + 1
    for key, want in FS_COUNT.items():
        if (key == n or (isinstance(key, tuple) and key[0] == n)) and fsc.get(key, {}) != want: E(f'global/detail counts {fsc.get(key)} must be {want} ({key})')
    times = {}
    for it in exs + items:
        iid = it.get('id', '?'); is_ex = iid.startswith('example')
        e = lambda m: E(f'{iid}: {m}'); w = lambda m: W(f'{iid}: {m}')
        rt = it.get('response')
        if rt not in RESPONSES: e(f'response {rt!r} invalid'); continue
        r = req_items.get(iid)
        if not is_ex:
            if r and it.get('lesson') != r['rows'][0]['lesson']: e('lesson does not match id')
            times[it.get('part') if has_parts else None] = times.get(it.get('part') if has_parts else None, 0) + (it.get('time') or 0)
        else:
            if not str(it.get('example_label') or '').strip().startswith('Example answer:'): e('example_label must start with "Example answer:"')
        if has_parts and it.get('part') not in ('A', 'B'): e('part must be "A" or "B"')
        if not isinstance(it.get('version'), int) or it['version'] < 1: e('version must be an integer ≥ 1')
        for k in ('change_log', 'open_questions', 'course_team_questions', 'lesson_words'):
            if not isinstance(it.get(k, None), list): e(f'{k} must be a list (may be empty)')
        if (it.get('version') or 1) > 1 and not it.get('change_log'): e('version > 1 but change_log is empty')
        for k in ('instruction', 'answer', 'clarity_check', 'cheat_check'):
            if not it.get(k) and not (is_ex and k in ('clarity_check', 'cheat_check')): e(f'{k} missing')
        t = it.get('time')
        if not isinstance(t, (int, float)) or t <= 0: e('time missing')
        mid = it.get('material'); mat = mats.get(mid) if mid else None
        if mid and not mat: e(f'material {mid} not found')
        audio = bool(mat and mat.get('kind') == 'audio')
        if it.get('situation'): e('no item situation lines: conditions go into the question (rule 7)')
        # choice
        if rt in CHOICE:
            keys = ['a', 'b'] if rt == 'true_false' else ['a', 'b', 'c']
            opts = it.get('options') or {}
            if sorted(opts) != keys: e(f'options must be {keys}'); continue
            if any(not str(v).strip() for v in opts.values()): e('empty option')
            if len({str(v).strip().lower() for v in opts.values()}) < len(keys): e('duplicate options')
            if rt == 'true_false' and [opts['a'].lower(), opts['b'].lower()] != ['richtig', 'falsch']: e('true_false options must be richtig/falsch')
            lim = 12 if rt == 'choose_reaction' else (8 if audio else None)
            for k, v in opts.items():
                if lim and words(v) > lim: e(f'option {k} has {words(v)} words (max {lim})')
                elif not lim and words(v) > 12: w(f'option {k} has {words(v)} words: long options test reading speed')
            if not it.get('question'): e('question missing')
            if n in (3, 4, 5):
                q = it.get('question') or ''
                if '___' not in q and rt != 'word_order': e('gap sentence must mark the gap with ___')
                if words(q.replace('___', ' ')) > 15: e(f'sentence has {words(q.replace("___", " "))} words (max 15)')
            if it.get('answer') not in keys: e('answer must be one of ' + '/'.join(keys))
            elif not is_ex:
                need = [k for k in keys if k != it['answer']]
                wo = it.get('wrong_options') or {}
                if sorted(k for k in wo if str(wo[k]).strip()) != need: e(f'wrong_options must explain {need}')
                if mat and n in (6, 9, 10, 11) and rt == 'mc':
                    src = it.get('wrong_option_sources') or {}
                    if sorted(src) != need or any(v not in ('text', 'none') for v in src.values()): e(f'wrong_option_sources must give "text" or "none" for {need} (rule 3)')
                    elif list(src.values()).count('none') > 1: e('more than one wrong option not from the text (rule 3)')
            _, flags = word_matching(it, mat)
            for f in flags + number_format(it, mat): (e if f.startswith('rule 4') else w)(f)
            if it.get('fs') in GLOBAL:
                if not is_ex and not str(it.get('global_evidence') or '').strip(): e('global item needs global_evidence')
                g = global_check(it, mat)
                if g and g[1]: w(f'{g[1]} ({g[0]})')
            if rt == 'choose_reaction':
                if not audio: e('choose_reaction needs an audio material (the line)')
                elif script_words(mat.get('content')) > 12: e(f'Redemittel line has {script_words(mat.get("content"))} words (max 12)')
        if it.get('paragraph') and mat:
            if not 1 <= it['paragraph'] <= len(paragraphs(material_text(mat))): e('paragraph number out of range')
        # typed
        if rt in TYPED:
            ans = it.get('answer')
            if not (isinstance(ans, list) and ans): e('answer must be a non-empty list'); continue
            ns = [grader_norm(a) for a in ans]
            dup = sorted({a for a, x in zip(ans, ns) if ns.count(x) > 1})
            if dup: w(f'accepted answers equal under the grader rules, list once: {dup[:3]}')
        if rt == 'word_order':
            tok = it.get('tokens') or []
            if not 4 <= len(tok) <= 8: e(f'{len(tok)} tokens (need 4–8)')
            tk = sorted(x for t_ in tok for x in norm_tokens(t_))
            for a in it['answer']:
                if sorted(norm_tokens(a)) != tk: e(f'accepted order {a!r} does not use exactly the tokens')
        if rt == 'listen_type':
            a0 = it['answer'][0]
            if not audio: e('listen_type needs an audio material')
            if not 8 <= len(norm_tokens(a0)) <= 12: e(f'sentence has {len(norm_tokens(a0))} words (need 8–12)')
            if mat and ' '.join(norm_tokens(a0)) not in ' '.join(norm_tokens(material_text(mat))): e('sentence not found in the audio script')
        # production
        if rt in PROD:
            c = it.get('card') or {}
            if not str(c.get('action') or '').strip(): e('card.action missing')
            elif 'German' not in c['action']: w('card.action should say "in German"')
            if c.get('note') != NOTE: e(f'card.note must be "{NOTE}"')
            if n == 1 and it.get('part') == 'B' and c.get('german'): e('Sprechen 1 B: no German words on screen')
            if n in (2, 12) and not c.get('german'): e('card.german (the German line or message) missing')
            cl = it.get('checklist') or []
            if not cl: e('checklist missing')
            for line in cl:
                fw = re.sub(r'[^A-Za-z]', '', line.split()[0]).lower() if line.split() else ''
                if fw not in VERBS: w(f'checklist line should start with a verb: {line[:40]!r}')
                if '/' in line: e(f'no slashes or alternatives on cards (rule 15): {line[:40]!r}')
            pc = it.get('point_checks') or []
            if len(pc) != len(cl): e('point_checks needs one line per checklist line')
            if not is_ex:
                sp = it.get('scoring_parts') or []
                pts = req_items[iid]['points'] if iid in req_items else 1
                if sum(x.get('points', 0) for x in sp) != pts: e(f'scoring_parts must add up to {pts} points')
                want_l = sorted({x['lesson'] for x in req_items[iid]['rows']}) if iid in req_items else []
                if sorted({x.get('lesson') for x in sp}) != want_l: e(f'scoring_parts must cover lessons {want_l}')
                rmap = {x['lesson']: x['fs'] for x in req_items[iid]['rows']} if iid in req_items else {}
                for x in sp:
                    if rmap.get(x.get('lesson')) and x.get('fs') != rmap[x['lesson']]: e(f"scoring_parts: {x.get('lesson')} fs must be {rmap[x['lesson']]}")
                if pts == 6 and len(cl) != 3: e('email needs 3 checklist points')
                if pts != 6 and len(cl) != 2: e('card needs 2 checklist points')
            else: pts = 6 if (n == 12 and it.get('part') == 'A') else (2 if (n == 12 or (n == 1 and it.get('part') == 'B')) else 1)
            want_k = {1: ['0', '0.5', '1'], 2: ['0', '1', '2'], 6: ['0', '3', '6']}[pts]
            rb = it.get('rubric_examples') or {}
            if not is_ex:
                if sorted(rb) != want_k or any(not (v.get('answer') and v.get('why')) for v in rb.values()):
                    e(f'rubric_examples needs keys {want_k}, each with answer and why (rule 17)')
            if pts == 6 and not is_ex:
                pe = it.get('point_examples') or []
                if len(pe) != 3 or any(sorted(x) != ['0', '1', '2'] or any(not (v.get('answer') and v.get('why')) for v in x.values()) for x in pe):
                    e('email needs point_examples: 3 content points × "2"/"1"/"0" with answer and why (rule 17)')
                if it.get('words_target') != 80: e('email words_target must be 80')
            if rt == 'spoken_reply':
                s = it.get('speak_seconds')
                lim = 60 if (n == 1 and it.get('part') == 'A') else (40 if n == 1 else 30)
                if not isinstance(s, int) or s > lim: e(f'speak_seconds must be ≤ {lim}')
                if n == 1 and it.get('part') == 'B':
                    if not audio: e('Sprechen 1 B needs the voice message as audio material')
                    elif (mat.get('duration') or 99) > 20: e('voice message must be ≤ 20 s')
        if rt in CHOICE | TYPED and not is_ex and not str(it.get('clarity_check') or '').strip(): e('clarity_check missing')
    # materials
    h1_audio = 0
    for mid, m in mats.items():
        if m.get('kind') not in ('audio', 'text'): E(f'{mid}: kind must be audio or text')
        txt = m.get('content') or ''
        if not txt: E(f'{mid}: content missing')
        if mid not in uses: W(f'{mid}: material not used by any item')
        if not isinstance(m.get('people', None), list): E(f'{mid}: people must be a list (may be empty)')
        for pr_ in m.get('people') or []:
            nm = re.split(r'[:,(]', pr_)[0].strip()
            for part in nm.replace('Frau ', '').replace('Herr ', '').split():
                key = part.lower()
                if key in names_seen and names_seen[key] != (n, mid, nm): E(f'{mid}: name {part!r} already used for {names_seen[key][2]!r} in {names_seen[key][1]} (rule 11)')
                names_seen.setdefault(key, (n, mid, nm))
        is_ex = mid.endswith('-EX')
        if m.get('kind') == 'audio':
            if m.get('plays') not in (1, 2): E(f'{mid}: plays must be 1 or 2')
            bad = [ln for ln in txt.split('\n') if ln.strip() and not re.match(r'^[^:]{1,25}:', ln)]
            if bad: E(f'{mid}: script line without speaker: {bad[0][:40]!r}')
            dur = m.get('duration')
            if not isinstance(dur, (int, float)): E(f'{mid}: duration (one play, seconds) missing'); continue
            est = script_words(txt) / WPS
            if not 0.7 * est <= dur <= 1.4 * est + 3: W(f'{mid}: duration {dur}s vs ≈{est:.0f}s from {script_words(txt)} words')
            if n == 10 and not is_ex:
                if not 25 <= dur <= 40: E(f'{mid}: Hören 1 recording {dur}s (need 25–40)')
                h1_audio += dur * (m.get('plays') or 1)
            if n == 11 and not is_ex and any(mats.get(x) is m for x in [mid]):
                part = {it.get('part') for it in items if it.get('material') == mid}
                if part == {'A'} and not (60 <= dur <= 90 or 20 <= dur <= 30): E(f'{mid}: Hören 2A {dur}s (need 60–90, or 20–30 per statement)')
                if part == {'B'}:
                    if not 8 <= script_words(txt) <= 12: E(f'{mid}: listen-and-type sentence {script_words(txt)} words (need 8–12)')
            if n == 8 and not is_ex and script_words(txt) > 12: E(f'{mid}: Redemittel line over 12 words')
        else:
            nw = words(txt)
            if is_ex: continue
            if n == 6 and not 50 <= nw <= 100: E(f'{mid}: {nw} words (Lesen 1 text 50–100)')
            if n == 7:
                if not 110 <= nw <= 150: E(f'{mid}: {nw} words (email 110–150)')
                for g in range(1, 9):
                    if f'({g})' not in txt: E(f'{mid}: gap ({g}) not found')
            if n == 9:
                ps = paragraphs(txt)
                if len(ps) == 3:
                    if not 200 <= nw <= 260: E(f'{mid}: article {nw} words (200–260)')
                elif not 50 <= nw <= 70: E(f'{mid}: forum post {nw} words (50–70); an article needs 3 paragraphs separated by a blank line')
    for it in exs + items:   # names in sentences and cards of items without a material (FORMAT §4 `people`)
        if it.get('people') is not None and not isinstance(it.get('people'), list): E(f"{it.get('id')}: people must be a list")
        for pr_ in it.get('people') or []:
            nm = re.split(r'[:,(]', pr_)[0].strip()
            for part in nm.replace('Frau ', '').replace('Herr ', '').split():
                key = part.lower()
                if key in names_seen and names_seen[key] != (n, it.get('id'), nm): E(f"{it.get('id')}: name {part!r} already used for {names_seen[key][2]!r} in {names_seen[key][1]} (rule 11)")
                names_seen.setdefault(key, (n, it.get('id'), nm))
    if n == 10 and h1_audio > 240: E(f'Hören 1 audio with repeats {h1_audio}s > 240s')
    # time budget: ≤ 90 % of the section (or part) clock
    for pt, tsum in times.items():
        budget = PART_BUDGET.get((n, pt), secs[n]['minutes'] * 60) if pt else secs[n]['minutes'] * 60
        if n in (1, 12): budget = secs[n]['minutes'] * 60; tsum = sum(times.values())
        if tsum > 0.9 * budget: E(f'item times {tsum}s > 90 % of {budget}s' + (f' (part {pt})' if pt else ''))
        out.append(('INFO', n, f'time {tsum}/{budget}s' + (f' part {pt}' if pt and n == 11 else '')))
        if n in (1, 12): break
    keys = [i.get('answer') for i in items if i.get('response') in CHOICE and i.get('response') != 'true_false']
    if len(keys) >= 3:
        cnt = {k: keys.count(k) for k in 'abc'}
        if max(cnt.values()) - min(cnt.values()) > (1 if len(keys) < 9 else 2): W(f'key spread uneven: {cnt}')
        for i in range(len(keys) - 2):
            if keys[i] == keys[i + 1] == keys[i + 2]: W(f'three {keys[i]!r} keys in a row'); break
    out.append(('INFO', n, f'{len(items)} items, {len(exs)} examples, {len(mats)} materials'))
    return d

def main():
    secs, rows = parse()
    sel = [int(a) for i, a in enumerate(sys.argv) if i and sys.argv[i - 1] == '--section'] or list(range(1, 13))
    out, names = [], {}
    full = sel == list(range(1, 13))
    if not full:   # preload names from the other sections
        for n in range(1, 13):
            if n in sel: continue
            p = os.path.join(items_dir(), f'section-{n:02}.json')
            if not os.path.exists(p): continue
            try:
                dd = json.load(open(p, encoding='utf-8'))
                for m in dd.get('materials', []) + dd.get('examples', []) + dd.get('items', []):
                    for pr_ in m.get('people') or []:
                        nm = re.split(r'[:,(]', pr_)[0].strip()
                        for part in nm.replace('Frau ', '').replace('Herr ', '').split(): names.setdefault(part.lower(), (n, m['id'], nm))
            except Exception: pass
    ds = {n: check_section(n, secs, rows, out, names) for n in sel}
    if full and all(ds.values()):
        keys = [i.get('answer') for d in ds.values() for i in d.get('items', []) if i.get('response') in ('mc', 'choose_reaction')]
        out.append(('INFO', 0, 'key spread overall ' + ' '.join(f'{k}:{keys.count(k)}' for k in 'abc')))
        fs = {}
        for d in ds.values():
            for it in d.get('items', []):
                for x in it.get('scoring_parts') or [{'fs': it.get('fs'), 'points': 1}]: fs[x['fs']] = fs.get(x['fs'], 0) + x['points']
        bad = {k: (fs.get(k, 0), v) for k, v in FS_POINTS.items() if fs.get(k, 0) != v}
        out.append(('ERROR' if bad else 'INFO', 0, f'sub-skill points {"MISMATCH (got, want) " + str(bad) if bad else "OK (93)"}'))
    err = 0
    for lvl, n, m in out:
        print(f'{lvl:5} S{n:02} {m}'); err += lvl == 'ERROR'
    print(f'{err} errors, {sum(1 for o in out if o[0] == "WARN")} warnings')
    sys.exit(1 if err else 0)

if __name__ == '__main__':
    main()
