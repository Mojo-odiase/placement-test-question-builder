"""Build b1/out/b1-check-items.xlsx from b1/items/section-*.json and b1/checks/.

  python3 -I b1/tools/build_xlsx.py [--items DIR] [--checks DIR] [--out FILE]

Sheets (brief "How to deliver" first, then three reference sheets):
  Items           one row per item and example (examples shaded), columns as in the brief
  Materials       every text and recording once
  Checks          one row per check round and item, naming the version checked
  Red team        one row per round: holds / risk accepted / fix needed
  Open questions  open questions and course-team questions, apart from notes
  Sections        format, instructions, rules, time used / 90 % budget, key spread, global/detail
  Scoring rules   rules for typed answers and production, stated once
  Autochecks      word matching, level, global items (tools/autochecks.py)
"""
import json, os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reqs import parse, items_by_section, ROOT, items_dir, PART_BUDGET
from validate import script_words, words, CHOICE
import autochecks
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter

Q = ['self_explanatory', 'fair_load', 'tests_lesson_and_subskill', 'level', 'one_answer', 'needs_material',
     'a1_rules', 'benchmark_difficulty', 'cheat_ok', 'accepted_complete']
SCORING_RULES = [
    ('Choice items', '1 or 0. Options are shuffled on screen; the correct letter refers to the source order. The key is never shown after the test.'),
    ('Typed answers (gap, word order, listen and type)', 'Capitals, punctuation and extra spaces are ignored. ä = ae, ö = oe, ü = ue, ß = ss. Digits = number words. Misspellings that do not change the word are accepted. Items list only answers that really differ.'),
    ('Listen and type (Hören 2 B)', '1 word for word; ⅔ with 1–2 small slips; ⅓ core meaning kept but clearly simplified; 0 fragments (existing grader).'),
    ('Sprechen 1 A, Sprechen 2 (1 point)', 'Two checklist points: both = 1, one = ½, none = 0.'),
    ('Sprechen 1 B (2 points)', '1 point per checklist point, done and understandable in German.'),
    ('Schreiben email (6 points)', '2 / 1 / 0 per content point. 2: done and understandable (one sentence can be enough; two points may share a sentence). 1: half done or hard to understand. 0: missing, off-topic or copied from the message. Under 40 words in total: at most 1 per content point.'),
    ('Schreiben card (2 points)', '1 per checklist point.'),
    ('All production', 'Grammar, spelling and pronunciation are not scored, only where they block understanding. Content points may come in any order. Any answer counts: it does not have to be true.'),
]

def arg(name, default):
    return os.path.abspath(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default

def sheet(ws, head, rows, widths):
    ws.append(head)
    for r in rows: ws.append(['' if v is None else v for v in r])
    for c in ws[1]:
        c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='305496')
    for col, wd in enumerate(widths, 1): ws.column_dimensions[get_column_letter(col)].width = wd
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(wrap_text=True, vertical='top')
    ws.freeze_panes = 'B2'; ws.auto_filter.ref = ws.dimensions

def lines(x): return '\n'.join(str(v) for v in (x or []))
FRAC = {'0.5': '½', '1': '1', '0': '0', '2': '2', '3': '3', '6': '6'}

def main():
    idir = items_dir(); cdir = arg('--checks', os.path.join(ROOT, 'checks'))
    out = arg('--out', os.path.join(ROOT, 'out', 'b1-check-items.xlsx'))
    secs, rows = parse(); req = {x['id']: x for lst in items_by_section(rows).values() for x in lst}
    rounds, red = [], []
    for p in sorted(glob.glob(os.path.join(cdir, 'section-*.json'))):
        d = json.load(open(p, encoding='utf-8')); rounds += [dict(r, section=d.get('section')) for r in d.get('rounds', [])]
    rp = os.path.join(cdir, 'redteam.json')
    if os.path.exists(rp): red = json.load(open(rp, encoding='utf-8')).get('rounds', [])
    last = lambda lst, iid: max((r for r in lst if r.get('item') == iid), key=lambda r: r.get('round', 0), default=None)
    wb = Workbook(); wi = wb.active; wi.title = 'Items'
    head = ['id', 'type', 'version', 'section', 'part', 'theme', 'chapter', 'lesson', 'objective', 'sub-skill (fs)', 'fs note', 'points',
            'format', 'response', 'material id', 'German material', 'plays', 'section instruction', 'item instruction',
            'card (situation · action · German line · note)', 'question', 'option a', 'option b', 'option c', 'correct letter',
            'tokens (shown shuffled)', 'accepted answers', 'checklist', 'what counts per checklist point', 'scoring parts',
            'example answers: full', 'example answers: half', 'example answers: 0', 'email: examples per content point',
            'why each wrong option is wrong', 'wrong option from', 'global evidence', 'lesson words', 'time (s)',
            'clarity check', 'cheat check', 'notes', 'change log', 'latest check', 'latest red team']
    irows, mrows, srows, qrows, ac_rows = [], [], [], [], []
    for n in range(1, 13):
        p = os.path.join(idir, f'section-{n:02}.json')
        if not os.path.exists(p): continue
        d = json.load(open(p, encoding='utf-8'))
        mats = {m['id']: m for m in d.get('materials', [])}
        names = autochecks.names_of(d); used = {}
        parts = d.get('parts') or {}
        for it in d.get('examples', []) + d.get('items', []):
            iid = it['id']; is_ex = iid.startswith('example'); r = req.get(iid)
            r0 = r['rows'][0] if r else {}
            m = mats.get(it.get('material')) or {}
            if m: used.setdefault(m['id'], []).append(iid)
            opts = it.get('options') or {}; c = it.get('card') or {}; rb = it.get('rubric_examples') or {}
            ans = it.get('answer'); rt = it.get('response')
            letter = ans if rt in CHOICE else ''
            acc = lines(ans) if rt in ('gap_typed', 'word_order', 'listen_type') else ''
            ks = sorted(rb, key=float, reverse=True)
            rbt = lambda k: f"[{FRAC.get(k, k)}] {rb[k]['answer']}\n({rb[k]['why']})" if k in rb else ''
            full = rbt(ks[0]) if ks else (ans if rt in ('written_reply', 'spoken_reply') else '')
            pe = it.get('point_examples') or []
            pe_txt = '\n\n'.join(f"Point {i + 1}:\n" + '\n'.join(f"[{k}] {x[k]['answer']} ({x[k]['why']})" for k in ('2', '1', '0') if k in x) for i, x in enumerate(pe))
            ck = last(rounds, iid); rtm = last(red, iid)
            ck_txt = f"round {ck['round']} (v{ck.get('version')}): {ck.get('verdict')}" + (f" — {ck['reason']}" if ck.get('reason') else '') if ck else ''
            rt_txt = f"round {rtm['round']} (v{rtm.get('version')}): {rtm.get('level')} — {rtm.get('why', '')}" if rtm else ''
            pinfo = parts.get(it.get('part')) or {}
            fmt = pinfo.get('format') or d.get('format', '')
            if d.get('format_reason') not in ('', 'As suggested.', None): fmt += f" ({d['format_reason']})"
            card = ' · '.join(x for x in (c.get('situation'), c.get('action'), ('German: ' + c['german']) if c.get('german') else '', c.get('note')) if x) if c else ''
            sp = lines(f"point {x.get('point')}: {x.get('lesson')} · {x.get('fs')} · {x.get('points')} p" for x in it.get('scoring_parts') or [])
            irows.append([iid, 'example' if is_ex else 'item', it.get('version'), n, it.get('part') or '',
                          r0.get('theme', ''), r0.get('chapter', ''), ' + '.join(x['lesson_title'] for x in r['rows']) if r else '',
                          '\n'.join(x['objective'] for x in r['rows']) if r else (it.get('example_label') or ''),
                          ' + '.join(sorted({x['fs'] for x in (it.get('scoring_parts') or [])})) or it.get('fs') or '', it.get('fs_note', ''),
                          r['points'] if r else 0, fmt, rt, m.get('id', ''), m.get('content', ''), m.get('plays', '') if m.get('kind') == 'audio' else '',
                          pinfo.get('instruction') or d.get('section_instruction', ''), it.get('instruction', ''), card, it.get('question', ''),
                          opts.get('a', ''), opts.get('b', ''), opts.get('c', ''), letter, ' | '.join(it.get('tokens') or []), acc,
                          lines('☐ ' + x for x in it.get('checklist') or []), lines(it.get('point_checks')), sp,
                          full, rbt(ks[1]) if len(ks) > 1 else '', rbt(ks[2]) if len(ks) > 2 else '', pe_txt,
                          lines(f'{k}) {v}' for k, v in sorted((it.get('wrong_options') or {}).items())),
                          ', '.join(f'{k}: {v}' for k, v in sorted((it.get('wrong_option_sources') or {}).items())),
                          it.get('global_evidence', ''), ', '.join(it.get('lesson_words') or []), it.get('time'),
                          it.get('clarity_check', ''), it.get('cheat_check', ''), it.get('notes', ''), lines(it.get('change_log')), ck_txt, rt_txt])
            for q in it.get('open_questions') or []: qrows.append([iid, n, 'open question', q])
            for q in it.get('course_team_questions') or []: qrows.append([iid, n, 'course team', q])
            shared, flags = autochecks.word_matching(it, m or None)
            flags += autochecks.number_format(it, m or None)
            g = autochecks.global_check(it, m or None)
            if g and g[1]: flags.append(g[1])
            ac_rows.append([iid, n, ', '.join(shared), '\n'.join(flags), ', '.join(autochecks.level(it, mats, names)), g[0] if g else ''])
        for mid, mm in mats.items():
            nw = script_words(mm['content']) if mm.get('kind') == 'audio' else words(mm['content'])
            mrows.append([mid, n, mm.get('kind'), mm.get('situation', ''), mm.get('plays', ''), mm.get('duration', ''), nw,
                          lines(mm.get('people')), mm.get('content'), ', '.join(used.get(mid, []))])
        its = d.get('items', [])
        def tline(pt):
            sel = [i for i in its if pt is None or i.get('part') == pt]
            b = PART_BUDGET.get((n, pt), secs[n]['minutes'] * 60)
            return f"{sum(i.get('time') or 0 for i in sel)} / {int(0.9 * b)} (90 % of {b})"
        tl = ' · '.join(f'{pt}: {tline(pt)}' for pt in ('A', 'B')) if n == 11 else tline(None)
        keys = [i.get('answer') for i in its if i.get('response') in CHOICE and i.get('response') != 'true_false']
        fsc = {}
        for i in its: fsc[i.get('fs')] = fsc.get(i.get('fs'), 0) + 1
        srows.append([n, secs[n]['name'], secs[n]['minutes'], secs[n]['points'], len(its), d.get('format', ''), d.get('format_reason', ''),
                      d.get('section_instruction', '') + ''.join(f"\nPart {k}: {v.get('instruction')}" for k, v in sorted(parts.items())),
                      d.get('rules', '') + ''.join(f"\nPart {k}: {v.get('rules')}" for k, v in sorted(parts.items())), tl,
                      ' '.join(f'{k}:{keys.count(k)}' for k in 'abc') if keys else '',
                      ', '.join(f'{k} {v}' for k, v in sorted(fsc.items()) if k in ('le_glob', 'le_det', 'ho_glob', 'ho_det'))])
    W = [11, 8, 5, 5, 5, 20, 22, 26, 34, 14, 20, 5, 28, 12, 9, 50, 5, 26, 26, 36, 34, 22, 22, 22, 7, 24, 24, 34, 36, 24,
         40, 40, 40, 50, 42, 14, 34, 16, 6, 32, 32, 32, 30, 34, 34]
    sheet(wi, head, irows, W)
    for row in wi.iter_rows(min_row=2):
        if row[1].value == 'example':
            for c in row: c.fill = PatternFill('solid', fgColor='EDEDED')
    sheet(wb.create_sheet('Materials'), ['id', 'section', 'kind', 'situation (shown)', 'plays', 'duration of one play (s)', 'words', 'people', 'content', 'used by'],
          mrows, [11, 6, 7, 28, 5, 8, 6, 28, 90, 28])
    sheet(wb.create_sheet('Checks'), ['section', 'round', 'stage', 'item', 'version checked', 'verdict', 'reason', 'fixed in version', 'blind answer'] + Q,
          [[r.get('section'), r.get('round'), r.get('stage'), r.get('item'), r.get('version'), r.get('verdict'), r.get('reason'), r.get('fixed_in_version'),
            r.get('blind_answer')] + [{True: 'yes', False: 'no'}.get((r.get('q') or {}).get(q), '') for q in Q]
           for r in sorted(rounds, key=lambda r: (r.get('section') or 0, r.get('item') or '', r.get('round') or 0))],
          [6, 6, 12, 11, 8, 14, 60, 9, 12] + [10] * len(Q))
    sheet(wb.create_sheet('Red team'), ['round', 'item', 'version checked', 'level', 'why', 'fix', 'fixed in version'],
          [[r.get('round'), r.get('item'), r.get('version'), r.get('level'), r.get('why'), r.get('fix'), r.get('fixed_in_version')]
           for r in sorted(red, key=lambda r: (r.get('item') or '', r.get('round') or 0))], [6, 11, 8, 14, 60, 50, 9])
    sheet(wb.create_sheet('Open questions'), ['item', 'section', 'for', 'question'], qrows, [11, 7, 14, 110])
    sheet(wb.create_sheet('Sections'), ['section', 'name', 'minutes', 'points', 'items', 'format', 'format reason', 'instruction', 'rules',
                                        'item time / 90 % budget (s)', 'key spread', 'global / detail'], srows,
          [6, 20, 7, 6, 6, 34, 36, 34, 40, 22, 14, 20])
    sheet(wb.create_sheet('Scoring rules'), ['applies to', 'rule'], SCORING_RULES, [36, 120])
    sheet(wb.create_sheet('Autochecks'), ['item', 'section', '1 question words also in the text', 'flags', '2 words outside Goethe B1 list and lesson words',
                                          '3 global items: best single sentence per option'], ac_rows, [11, 6, 30, 60, 50, 60])
    os.makedirs(os.path.dirname(out), exist_ok=True); wb.save(out)
    print(f'wrote {out}: {sum(1 for r in irows if r[1] == "item")} items, {sum(1 for r in irows if r[1] == "example")} examples, '
          f'{len(mrows)} materials, {len(rounds)} check rows, {len(red)} red-team rows, {len(qrows)} questions')

if __name__ == '__main__':
    main()
