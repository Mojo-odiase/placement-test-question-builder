"""Build out/a1-check-items.xlsx from items/task-*.json (+ checks/ if present).

  python3 -I tools/build_xlsx.py [--out out/a1-check-items.xlsx]

Sheets: Items (one row per item and example, fields in the brief's order), Materials, Tasks
(format, instruction, rules, time budget, key spread), Checks (checker yes/no answers and red-team verdicts).
"""
import json, os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reqs import parse, ROOT
from validate import OVERHEAD, script_words, words
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter

Q = ['self_explanatory', 'fair_load', 'level', 'one_answer', 'tests_lesson', 'needs_material',
     'distractors_plausible', 'benchmark_difficulty', 'cheat_ok', 'accepted_complete']

def fmt_answer(it):
    a = it.get('answer')
    if isinstance(a, list): return '\n'.join(a)
    o = (it.get('options') or {}).get(a)
    return f'{a}) {o}' if o else str(a)

def sheet(ws, head, rows, widths):
    ws.append(head)
    for r in rows: ws.append(r)
    for c in ws[1]:
        c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='305496')
    for col, wd in enumerate(widths, 1): ws.column_dimensions[get_column_letter(col)].width = wd
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(wrap_text=True, vertical='top')
    ws.freeze_panes = 'B2'; ws.auto_filter.ref = ws.dimensions

def main():
    out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else os.path.join(ROOT, 'out', 'a1-check-items.xlsx')
    tasks, rows = parse(); req = {r['id']: r for r in rows}
    checks, red = {}, {}
    for p in glob.glob(os.path.join(ROOT, 'checks', 'check-task-*.json')):
        checks.update(json.load(open(p, encoding='utf-8')).get('items', {}))
    rp = os.path.join(ROOT, 'checks', 'redteam.json')
    if os.path.exists(rp): red = json.load(open(rp, encoding='utf-8'))
    wb = Workbook(); wi = wb.active; wi.title = 'Items'
    head = ['id', 'type', 'task', 'task name', 'theme', 'chapter', 'lesson', 'objective', 'skill', 'group',
            'format', 'response', 'situation', 'material id', 'German material', 'plays', 'question',
            'option a', 'option b', 'option c', 'tokens (shown)', 'instruction (EN)', 'time (s)',
            'answer / accepted answers', 'why each wrong option is wrong', 'checkpoints', 'clarity check',
            'cheat check', 'notes', 'checker', 'red team']
    irows, mrows, trows, crows = [], [], [], []
    for n in range(2, 14):
        p = os.path.join(ROOT, 'items', f'task-{n:02}.json')
        if not os.path.exists(p): continue
        d = json.load(open(p, encoding='utf-8'))
        mats = {m['id']: m for m in d.get('materials', [])}
        used = {}
        for it in ([d['example']] if d.get('example') else []) + d.get('items', []):
            is_ex = it['id'].endswith('example'); r = req.get(it['id'], {})
            m = mats.get(it.get('material')) or {}
            if m: used.setdefault(m['id'], []).append(it['id'])
            opts = it.get('options') or {}
            wo = it.get('wrong_options') or {}
            cp = it.get('checkpoints') or []
            ck = checks.get(it['id'], {}); rt = red.get(it['id'], {})
            nos = [q for q in Q if ck.get('q', {}).get(q) is False]
            ck_txt = ('ok' if not nos and not ck.get('send_back') else 'no: ' + ', '.join(nos) + (f" — {ck['send_back']}" if ck.get('send_back') else '')) if ck else ''
            irows.append([it['id'], 'example' if is_ex else 'item', n, tasks[n]['name'], r.get('theme', ''), r.get('chapter', ''),
                          r.get('lesson', '') or it.get('lesson', ''), r.get('objective', ''), r.get('skill', ''), r.get('group', ''),
                          d.get('format', '') + ('' if d.get('format_reason') in ('', 'As suggested.', None) else f" ({d['format_reason']})"),
                          it.get('response'), it.get('situation') or m.get('situation', ''), m.get('id', ''), m.get('content', '') + (('\n\n[Form on screen]\n' + m['form']) if m.get('form') else ''),
                          m.get('plays', '') if m.get('kind') == 'audio' else '', it.get('question', ''),
                          opts.get('a', ''), opts.get('b', ''), opts.get('c', ''), ' | '.join(it.get('tokens') or []),
                          it.get('instruction', ''), it.get('time'), fmt_answer(it),
                          '\n'.join(f'{k}) {v}' for k, v in sorted(wo.items())),
                          '\n'.join(f"{c['name']}: {c['counts_if']}" for c in cp), it.get('clarity_check', ''),
                          it.get('cheat_check', ''), it.get('notes', ''), ck_txt,
                          (f"{rt.get('verdict')}: {rt.get('why','')}" + (f" Fix: {rt['fix']}" if rt.get('fix') else '') + (' [verdict is from before the stage-5 rewrite]' if 'REWRITE' in (it.get('notes') or '') else '') if rt else '')])
            if ck or rt:
                crows.append([it['id'], n] + [{True: 'yes', False: 'no'}.get(ck.get('q', {}).get(q), '') for q in Q] +
                             [ck.get('blind_answer', ''), '\n'.join(ck.get('fixes', [])), ck.get('send_back', ''),
                              rt.get('verdict', ''), rt.get('why', ''), rt.get('fix', '')])
        tsum = OVERHEAD + sum(m.get('time') or 0 for m in mats.values()) + sum(i.get('time') or 0 for i in d.get('items', []))
        for mid, m in mats.items():
            nw = script_words(m['content']) if m.get('kind') == 'audio' else words(m['content'])
            mrows.append([mid, n, m.get('kind'), m.get('situation', ''), m.get('plays', ''), nw, m.get('time'), m.get('content') + (('\n\n[Form on screen]\n' + m['form']) if m.get('form') else ''), ', '.join(used.get(mid, []))])
        keys = [i.get('answer') for i in d.get('items', []) if i.get('response') in ('mc', 'true_false')]
        trows.append([n, tasks[n]['name'], tasks[n]['minutes'], len(d.get('items', [])), d.get('format', ''), d.get('format_reason', ''),
                      d.get('task_instruction', ''), d.get('rules', ''), f"{tsum} / {tasks[n]['minutes']*60}",
                      ' '.join(f'{k}:{keys.count(k)}' for k in 'abc') if keys else ''])
    sheet(wi, head, irows, [11, 8, 5, 16, 16, 12, 8, 30, 12, 18, 30, 11, 26, 9, 60, 5, 34, 16, 16, 16, 24, 30, 6, 30, 44, 36, 36, 36, 30, 30, 30])
    for row in wi.iter_rows(min_row=2):
        if row[1].value == 'example':
            for c in row: c.fill = PatternFill('solid', fgColor='EDEDED')
    sheet(wb.create_sheet('Materials'), ['id', 'task', 'kind', 'situation', 'plays', 'words', 'time (s)', 'content', 'used by'], mrows, [11, 5, 7, 30, 5, 6, 7, 80, 30])
    sheet(wb.create_sheet('Tasks'), ['task', 'name', 'minutes', 'items', 'format', 'format reason', 'task instruction', 'rules', 'time used / budget (s)', 'key spread'], trows, [5, 18, 7, 6, 36, 40, 36, 40, 14, 14])
    sheet(wb.create_sheet('Checks'), ['id', 'task'] + Q + ['checker blind answer', 'checker fixes', 'sent back', 'red team', 'why', 'suggested fix'], crows, [11, 5] + [9] * len(Q) + [20, 36, 36, 9, 36, 36])
    os.makedirs(os.path.dirname(out), exist_ok=True); wb.save(out)
    print(f'wrote {out}: {sum(1 for r in irows if r[1] == "item")} items, {sum(1 for r in irows if r[1] == "example")} examples, {len(mrows)} materials')

if __name__ == '__main__':
    main()
