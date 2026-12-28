"""Parse b1/REQUIREMENTS.md into the rows and items of the B1 check.

  python3 -I b1/tools/reqs.py            # summary per section
  python3 -I b1/tools/reqs.py --json     # also write b1/tools/requirements.json

Each row: section, section_name, minutes, theme, chapter, lesson, objective, subskill (label),
fs (tag), points, draft, id. Ids: lesson code + letter in order of appearance (`2112G-a`).

Rows vs items: 89 rows, 86 items. Two items cover more than one row:
  * Sprechen 1 part B (voice message): rows 1104S + 3031X -> one item `1104S-a`, 2 points
    (one checklist point per row).
  * Schreiben email: rows 2091X + 2101X + 3062X -> one item `2091X-a`, 6 points
    (one content point per row, 2 / 1 / 0 each).
ITEMS lists the items per section with the rows each covers. The item's `scoring_parts`
map each checklist point to its row (lesson, fs, points).
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # .../b1

FS = {
    'Wortschatz': 'ws',
    'Grammatik · Zeiten und Verbformen': 'gr_zeit',
    'Grammatik · Modalverben': 'gr_modal',
    'Grammatik · Nebensätze und Satzbau': 'gr_satz',
    'Grammatik · Kasus und Präpositionen': 'gr_kasus',
    'Grammatik · Artikel, Pronomen und Adjektive': 'gr_art',
    'Lesen · global': 'le_glob', 'Lesen · detail': 'le_det',
    'Hören · global': 'ho_glob', 'Hören · detail': 'ho_det',
    'Kommunikation · Etwas erklären und begründen': 'ko_erkl',
    'Kommunikation · Auf Anliegen reagieren': 'ko_reag',
    'Kommunikation · Über sich und Erfahrungen sprechen': 'ko_sich',
    'Kommunikation · Nachrichten und E-Mails schreiben': 'ko_schr',
}
FS_POINTS = {'ws': 10, 'gr_zeit': 8, 'gr_modal': 4, 'gr_satz': 7, 'gr_kasus': 7, 'gr_art': 6, 'le_glob': 5, 'le_det': 7,
             'ho_glob': 5, 'ho_det': 9, 'ko_erkl': 5, 'ko_reag': 6, 'ko_sich': 6, 'ko_schr': 8}
MERGED = {'3031X-a': '1104S-a', '2101X-a': '2091X-a', '3062X-a': '2091X-a'}   # row id -> item id that covers it
# Examples: one per section, plus one for Sprechen 1 B, Hören 2 B and the Schreiben card (15).
EXAMPLES = {1: ['example-1A', 'example-1B'], 2: ['example-2'], 3: ['example-3'], 4: ['example-4'], 5: ['example-5'],
            6: ['example-6'], 7: ['example-7'], 8: ['example-8'], 9: ['example-9'], 10: ['example-10'],
            11: ['example-11A', 'example-11B'], 12: ['example-12A', 'example-12B']}
# Section parts with their own clock (seconds). Others: the whole section.
PART_BUDGET = {(11, 'A'): 300, (11, 'B'): 180}

def items_dir():
    a = sys.argv
    return os.path.abspath(a[a.index('--items') + 1]) if '--items' in a else os.path.join(ROOT, 'items')

def cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]

def fs_tag(label):
    lab = re.sub(r'\*', '', label).strip()
    if lab not in FS: raise ValueError(f'unknown sub-skill {label!r}')
    return lab, FS[lab]

def parse(path=os.path.join(ROOT, 'REQUIREMENTS.md')):
    text = open(path, encoding='utf-8').read()
    secs, rows, seen = {}, [], {}
    for ln in text.split('\n'):
        m = re.match(r'^\| (\d+) \| ([^|]+) \| (\d+) \| (\d+) \| (\d+) \|', ln)
        if m: secs[int(m.group(1))] = {'name': m.group(2).strip(), 'minutes': int(m.group(3)), 'points': int(m.group(4)), 'items': int(m.group(5))}
    cur = head = None
    for ln in text.split('\n'):
        m = re.match(r'^## Section (\d+): ', ln)
        if m: cur = int(m.group(1)); head = None; continue
        if ln.startswith('## '): cur = None; continue
        if cur is None or not ln.startswith('|'): continue
        c = cells(ln)
        if c[0] == 'Theme': head = c; continue
        if set(''.join(c)) <= set('-: ') or head is None: continue
        r = dict(zip(head, c))
        extra = c[len(head):]   # Sprechen 1 table has an extra unlabelled scoring cell
        lesson = r['Lesson'].split(' ')[0]
        n = seen.get(lesson, 0); seen[lesson] = n + 1
        lab, tag = fs_tag(r['Sub-skill'])
        rows.append({'section': cur, 'section_name': secs[cur]['name'], 'minutes': secs[cur]['minutes'],
                     'theme': r['Theme'], 'chapter': r['Chapter'], 'lesson': lesson, 'lesson_title': r['Lesson'],
                     'objective': r['Objectives'], 'subskill': lab, 'fs': tag,
                     'points': int(r.get('Points') or 1), 'draft': r.get('Draft (suggestion)', ''),
                     'draft_scoring': ' '.join(extra), 'id': f'{lesson}-{"abcdefgh"[n]}'})
    return secs, rows

def items_by_section(rows):
    """{section: [{'id', 'rows': [row,…], 'points'}]} in requirement order."""
    out = {}
    for r in rows:
        iid = MERGED.get(r['id'], r['id'])
        lst = out.setdefault(r['section'], [])
        it = next((x for x in lst if x['id'] == iid), None)
        if it is None: it = {'id': iid, 'rows': [], 'points': 0}; lst.append(it)
        it['rows'].append(r); it['points'] += r['points']
    return out

def row_by_id(rows): return {r['id']: r for r in rows}

if __name__ == '__main__':
    secs, rows = parse()
    its = items_by_section(rows)
    if '--json' in sys.argv:
        json.dump({'sections': secs, 'rows': rows}, open(os.path.join(ROOT, 'tools', 'requirements.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    tot_i = tot_p = 0
    fs_pts = {}
    for r in rows: fs_pts[r['fs']] = fs_pts.get(r['fs'], 0) + r['points']
    for s in sorted(secs):
        lst = its.get(s, []); pts = sum(x['points'] for x in lst)
        tot_i += len(lst); tot_p += pts
        ok = '' if (len(lst), pts) == (secs[s]['items'], secs[s]['points']) else '  <-- MISMATCH with totals table'
        print(f"S{s:2} {secs[s]['name']:24} {secs[s]['minutes']:2} min {pts:2} pts {len(lst):2} items  "
              + ' '.join(x['id'] + (f"({'+'.join(r['lesson'] for r in x['rows'])},{x['points']}p)" if len(x['rows']) > 1 else '') for x in lst) + ok)
    print(f'total {tot_i} items, {tot_p} points, {len(rows)} rows, {sum(len(v) for v in EXAMPLES.values())} examples')
    bad = {k: (v, FS_POINTS[k]) for k, v in fs_pts.items() if v != FS_POINTS[k]}
    print('sub-skill points', 'OK' if not bad else f'MISMATCH {bad}')
