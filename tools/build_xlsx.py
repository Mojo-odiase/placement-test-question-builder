"""Build out/a1-check-items.xlsx from items/task-*.json and checks/ (layout per feedback run 1, Part 3).

  python3 -I tools/build_xlsx.py [--items DIR] [--checks DIR] [--out FILE]

Sheets:
  Items         one row per item and example; materials referenced by id only
  Materials     every text and recording once
  Tasks         format, task instruction, rules, scoring explanation, time used / budget, key spread
  Scoring rules the rules for typed answers, stated once
  Checks        one row per check round and item, naming the version checked
  Red team      one row per round: holds / risk accepted / fix needed
  Autochecks    word matching and level (from tools/autochecks.py)
"""
import json, os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reqs import parse, ROOT, items_dir
from validate import OVERHEAD, script_words, words, CHOICE
import autochecks
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter

Q = ['self_explanatory', 'fair_load', 'level', 'one_answer', 'tests_lesson', 'needs_material',
     'distractors_plausible', 'benchmark_difficulty', 'cheat_ok', 'accepted_complete',
     'no_word_matching', 'options_from_text', 'realistic_and_clear', 'scoring_reproducible']
SCORING_RULES = [
    ('Typed answers (form fields, word order, listen and type)', 'Case, punctuation and extra spaces are ignored. ä = ae, ö = oe, ü = ue, ß = ss. Digits = number words (17 = siebzehn). Misspellings that do not change the word are accepted. The item lists only answers that really differ.'),
    ('Listen and type', '1 word for word; ⅔ with 1–2 small slips; ⅓ core meaning kept but clearly simplified; 0 fragments (existing grader).'),
    ('Writing and speaking (word cards)', 'Two checks. Task: the action is done in the learner\'s own words and is understandable. Words: the card words are used with the right meaning, in any order. Both = 1, one = ½, only copying the words = 0. Grammar, spelling and pronunciation are not scored.'),
    ('Choice items', '1 or 0. Options are shuffled on screen; the key letter refers to the source order.'),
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

def lines(x): return '\n'.join(x or [])

def main():
    idir = items_dir(); cdir = arg('--checks', os.path.join(ROOT, 'checks'))
    out = arg('--out', os.path.join(ROOT, 'out', 'a1-check-items.xlsx'))
    tasks, rows = parse(); req = {r['id']: r for r in rows}
    rounds, red = [], []
    for p in sorted(glob.glob(os.path.join(cdir, 'task-*.json'))):
        d = json.load(open(p, encoding='utf-8')); rounds += [dict(r, task=d.get('task')) for r in d.get('rounds', [])]
    rp = os.path.join(cdir, 'redteam.json')
    if os.path.exists(rp): red = json.load(open(rp, encoding='utf-8')).get('rounds', [])
    last = lambda lst, iid: max((r for r in lst if r.get('item') == iid), key=lambda r: r.get('round', 0), default=None)
    wb = Workbook(); wi = wb.active; wi.title = 'Items'
    head = ['id', 'type', 'version', 'task', 'task name', 'theme (DE)', 'theme (EN)', 'chapter', 'lesson', 'objective', 'skill', 'group',
            'format', 'response', 'task instruction', 'item instruction', 'situation', 'material id', 'plays', 'question',
            'option a', 'option b', 'option c', 'correct letter', 'picture brief', 'tokens (shown)',
            'card: situation and action', 'card: German', 'card words', 'accepted answers / model answer', 'task check',
            'rubric: 1', 'rubric: ½', 'rubric: 0', 'why each wrong option is wrong', 'wrong option from', 'lesson words',
            'time (s)', 'clarity check', 'cheat check', 'notes', 'change log', 'open questions', 'questions for the course team',
            'latest check', 'latest red team']
    irows, mrows, trows = [], [], []
    ac_rows = []
    for n in range(2, 14):
        p = os.path.join(idir, f'task-{n:02}.json')
        if not os.path.exists(p): continue
        d = json.load(open(p, encoding='utf-8'))
        mats = {m['id']: m for m in d.get('materials', [])}
        used = {}
        names = {x.split(':')[0].strip().lower() for m in mats.values() for x in m.get('people') or []}
        for it in ([d['example']] if d.get('example') else []) + d.get('items', []):
            iid = it['id']; is_ex = iid.endswith('example'); r = req.get(iid, {})
            m = mats.get(it.get('material')) or {}
            if m: used.setdefault(m['id'], []).append(iid)
            opts = it.get('options') or {}; c = it.get('card') or {}; rb = it.get('rubric_examples') or {}
            ans = it.get('answer')
            letter = ans if it.get('response') in CHOICE else ''
            acc = '' if letter else lines(ans if isinstance(ans, list) else [str(ans)])
            ck = last(rounds, iid); rt = last(red, iid)
            ck_txt = f"round {ck['round']} (v{ck.get('version')}): {ck.get('verdict')}" + (f" — {ck['reason']}" if ck.get('reason') else '') if ck else ''
            rt_txt = f"round {rt['round']} (v{rt.get('version')}): {rt.get('level')} — {rt.get('why', '')}" if rt else ''
            rbt = lambda k: f"{rb[k]['answer']}\n({rb[k]['why']})" if k in rb else ''
            irows.append([iid, 'example' if is_ex else 'item', it.get('version'), n, tasks[n]['name'], r.get('theme_de', ''), r.get('theme_en', ''),
                          r.get('chapter', ''), r.get('lesson', ''), r.get('objective', ''), r.get('skill', ''), r.get('group', ''),
                          d.get('format', '') + ('' if d.get('format_reason') in ('', 'As suggested.', None) else f" ({d['format_reason']})"),
                          it.get('response'), d.get('task_instruction', ''), it.get('instruction', ''), it.get('situation', ''),
                          m.get('id', ''), m.get('plays', '') if m.get('kind') == 'audio' else '', it.get('question', ''),
                          opts.get('a', ''), opts.get('b', ''), opts.get('c', ''), letter,
                          lines(f"Bild {k.upper()}: {v}" for k, v in sorted((it.get('pictures') or {}).items())),
                          ' | '.join(it.get('tokens') or []),
                          (f"{c.get('situation', '')} {c.get('action', '')}".strip() if c else ''), c.get('german', ''), ' · '.join(c.get('words') or []),
                          acc, it.get('task_check', ''), rbt('1'), rbt('0.5'), rbt('0'),
                          lines(f'{k}) {v}' for k, v in sorted((it.get('wrong_options') or {}).items())),
                          ', '.join(f'{k}: {v}' for k, v in sorted((it.get('wrong_option_sources') or {}).items())),
                          ', '.join(it.get('lesson_words') or []), it.get('time'), it.get('clarity_check', ''), it.get('cheat_check', ''),
                          it.get('notes', ''), lines(it.get('change_log')), lines(it.get('open_questions')), lines(it.get('course_team_questions')),
                          ck_txt, rt_txt])
            shared, flags = autochecks.word_matching(it, m or None)
            flags += autochecks.number_format(it, m or None)
            ac_rows.append([iid, n, ', '.join(shared), '\n'.join(flags), ', '.join(autochecks.level(it, mats, names))])
        tsum = OVERHEAD + sum(m.get('time') or 0 for m in mats.values()) + sum(i.get('time') or 0 for i in d.get('items', []))
        for mid, m in mats.items():
            nw = script_words(m['content']) if m.get('kind') == 'audio' else words(m['content'])
            mrows.append([mid, n, m.get('kind'), m.get('situation', ''), m.get('plays', ''), nw, m.get('time'), lines(m.get('people')),
                          m.get('content') + (('\n\n[Form on screen]\n' + m['form']) if m.get('form') else ''), ', '.join(used.get(mid, []))])
        keys = [i.get('answer') for i in d.get('items', []) if i.get('response') in CHOICE]
        trows.append([n, tasks[n]['name'], tasks[n]['minutes'], len(d.get('items', [])), d.get('format', ''), d.get('format_reason', ''),
                      d.get('task_instruction', ''), d.get('rules', ''), d.get('scoring_explanation') or '', f"{tsum} / {tasks[n]['minutes'] * 60}",
                      ' '.join(f'{k}:{keys.count(k)}' for k in 'abc') if keys else ''])
    W = [11, 8, 5, 5, 14, 22, 22, 11, 8, 30, 11, 16, 28, 12, 26, 30, 24, 9, 5, 32, 18, 18, 18, 7, 30, 22, 30, 30, 16, 30, 28,
         30, 30, 30, 40, 14, 18, 6, 32, 32, 32, 36, 28, 28, 34, 34]
    sheet(wi, head, irows, W)
    for row in wi.iter_rows(min_row=2):
        if row[1].value == 'example':
            for c in row: c.fill = PatternFill('solid', fgColor='EDEDED')
    sheet(wb.create_sheet('Materials'), ['id', 'task', 'kind', 'situation', 'plays', 'words', 'time (s)', 'people', 'content', 'used by'], mrows, [11, 5, 7, 28, 5, 6, 7, 26, 80, 28])
    sheet(wb.create_sheet('Tasks'), ['task', 'name', 'minutes', 'items', 'format', 'format reason', 'task instruction', 'rules', 'scoring explanation (under example)', 'time used / budget (s)', 'key spread'],
          trows, [5, 18, 7, 6, 34, 36, 34, 38, 38, 14, 14])
    sheet(wb.create_sheet('Scoring rules'), ['applies to', 'rule'], SCORING_RULES, [40, 110])
    sheet(wb.create_sheet('Checks'), ['task', 'round', 'stage', 'item', 'version checked', 'verdict', 'reason', 'fixed in version', 'blind answer'] + Q,
          [[r.get('task'), r.get('round'), r.get('stage'), r.get('item'), r.get('version'), r.get('verdict'), r.get('reason'), r.get('fixed_in_version'),
            r.get('blind_answer')] + [{True: 'yes', False: 'no'}.get((r.get('q') or {}).get(q), '') for q in Q]
           for r in sorted(rounds, key=lambda r: (r.get('task') or 0, r.get('item') or '', r.get('round') or 0))],
          [5, 6, 12, 11, 8, 14, 50, 9, 14] + [9] * len(Q))
    sheet(wb.create_sheet('Red team'), ['round', 'item', 'version checked', 'level', 'why', 'fix', 'fixed in version'],
          [[r.get('round'), r.get('item'), r.get('version'), r.get('level'), r.get('why'), r.get('fix'), r.get('fixed_in_version')] for r in red],
          [6, 11, 8, 14, 60, 50, 9])
    sheet(wb.create_sheet('Autochecks'), ['item', 'task', 'question words also in the text', 'flags (FB A1, A2, A4)', 'words outside Goethe A1 and lesson words'],
          ac_rows, [11, 5, 36, 60, 50])
    os.makedirs(os.path.dirname(out), exist_ok=True); wb.save(out)
    print(f'wrote {out}: {sum(1 for r in irows if r[1] == "item")} items, {sum(1 for r in irows if r[1] == "example")} examples, '
          f'{len(mrows)} materials, {len(rounds)} check rows, {len(red)} red-team rows')

if __name__ == '__main__':
    main()
