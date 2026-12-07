import json, sys, zipfile, collections
z = zipfile.ZipFile(sys.argv[1]); print(z.testzip(), z.namelist())
L = {}
for n in z.namelist():
    if n.endswith('.jsonl'):
        L[n], bad = [], 0
        for l in z.read(n).decode('utf-8').splitlines():
            try: L[n].append(json.loads(l))
            except ValueError: bad += 1
        print(n, len(L[n]), 'not parsed', bad)
e = L.get('events.jsonl', [])
print('ids', {x['i'][0] for x in e if x.get('m') == 7 and x.get('c') == 1000 and x.get('i')})
print('shapes', [(k, v['shape'], v['chunks'], v['unparsed']) for x in e if 'sum' in x for k, v in x['sum'].items()])
print('frames', collections.Counter((x['raw'], x['type']) for x in e if 'raw' in x))
print('payloads', sum('p' in x for x in e))
print('gps', sum(x.get('m') == -1 for x in e), 'max cm/s', max([x['i'][0] for x in e if x.get('m') == -1] or [0]))
print('strings', {(x['m'], x['c'], s) for x in e if 's' in x for s in x['s']})
s = L.get('steps.jsonl', [])
print('press lines', [x for x in s if x['step'] == 'press' or x['kind'] == 'SENT' or x['step'].startswith('touch:')])
d = json.loads(z.read('device.json')); print(d['ids'], d['idNow'], d['mcu'], d['box'], d['masked'], d['properties']['leftOut'])
for k, v in sorted(d['properties']['values'].items()): print(' ', k, '=', v)
for k in ('input', 'bus', 'problem'):
    print(k, 'lines', [x for x in s if x['step'] == k])
print('earlier problems', [l for l in z.read('report.txt').decode('utf-8').splitlines() if 'earlier:' in l])
