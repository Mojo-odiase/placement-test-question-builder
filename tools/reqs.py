"""Parse REQUIREMENTS.md into the list of item rows the test needs.

  python3 -I tools/reqs.py            # print a summary
  python3 -I tools/reqs.py --json     # write tools/requirements.json

Each row: task, task_name, minutes, points, theme, chapter, lesson, objective, skill, group,
extra (form field / draft / checkpoints, if the table has them) and the expected id.
Ids: lesson code + letter, lettered in order of appearance across the whole test
(1031V appears in task 2 and task 5 -> 1031V-a, 1031V-b).
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Theme names for results (feedback run 1, Part 1). Old name -> (DE, EN). Themes not listed keep their name.
THEMES = {
    'Ich und andere': ('Persönliche Angaben und Sprache im Kurs', 'Personal details and language in class'),
    'Zeit, Termine, Einladungen': ('Die Uhrzeit sagen und Pläne machen', 'Telling the time and making plans'),
    'Arbeit, Ämter, Arzt': ('Bei der Arbeit und beim Arzt', 'At work and at the doctor'),
    'Freizeit, Wetter, Feste': ('Freizeit und Wetter', 'Free time and the weather'),
    'Einkaufen und Essen': ('Einkaufen und Essen', 'Shopping and food'),
    'Unterwegs in der Stadt': ('Unterwegs in der Stadt', 'Getting around town'),
}

def items_dir():
    """--items DIR on any tool's command line, else items/."""
    a = sys.argv
    return os.path.abspath(a[a.index('--items') + 1]) if '--items' in a else os.path.join(ROOT, 'items')

def theme_names(theme):
    num, _, name = theme.partition(' ')
    de, en = THEMES.get(name, (name, ''))
    return f'{num} {de}', en

def cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]

def parse(path=os.path.join(ROOT, 'REQUIREMENTS.md')):
    text = open(path, encoding='utf-8').read()
    tasks, rows, seen = {}, [], {}
    # totals table
    for ln in text.split('\n'):
        m = re.match(r'^\| (\d+) \| ([^|]+) \| (\d+) \| (\d+) \| ', ln)
        if m: tasks[int(m.group(1))] = {'name': m.group(2).strip(), 'minutes': int(m.group(3)), 'points': int(m.group(4))}
    cur = None; head = None
    for ln in text.split('\n'):
        m = re.match(r'^## Task (\d+): ', ln)
        if m: cur = int(m.group(1)); head = None; continue
        if cur is None or not ln.startswith('|'): continue
        c = cells(ln)
        if c[0] == 'Theme': head = c; continue
        if set(''.join(c)) <= set('-: '): continue
        if head is None: continue
        r = dict(zip(head, c))
        sk, _, grp = r['Skill · group'].partition(' · ')
        lesson = r['Lesson']
        n = seen.get(lesson, 0); seen[lesson] = n + 1
        extra = {k: v for k, v in r.items() if k not in ('Theme', 'Chapter', 'Lesson', 'Objective', 'Skill · group')}
        th_de, th_en = theme_names(r['Theme'])
        rows.append({'task': cur, 'theme_de': th_de, 'theme_en': th_en, 'task_name': tasks[cur]['name'], 'minutes': tasks[cur]['minutes'],
                     'theme': r['Theme'], 'chapter': r['Chapter'], 'lesson': lesson, 'objective': r['Objective'],
                     'skill': sk.strip(), 'group': grp.strip(), 'extra': extra, 'id': f'{lesson}-{"abcdefgh"[n]}'})
    return tasks, rows

if __name__ == '__main__':
    tasks, rows = parse()
    if '--json' in sys.argv:
        json.dump({'tasks': tasks, 'rows': rows}, open(os.path.join(ROOT, 'tools', 'requirements.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for t in sorted(tasks):
        r = [x for x in rows if x['task'] == t]
        print(f'Task {t:2} {tasks[t]["name"]:22} {tasks[t]["minutes"]} min  {len(r):2} items  ' + ' '.join(x['id'] for x in r))
    print('total items', len(rows))
