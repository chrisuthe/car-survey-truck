import re, sys, zipfile
z = zipfile.ZipFile(sys.argv[1])
terms = [t.strip() for t in open(sys.argv[2], encoding='utf-8') if len(t.strip()) >= 4]
for n in z.namelist():
    text = z.read(n).decode('utf-8', 'replace'); low = text.lower()
    for no, t in enumerate(terms, 1):
        a = t.encode('utf-8'); digits = re.sub(r'\D', '', t)
        forms = {'text': t.lower(), 'hex': a.hex(), 'hex16le': t.encode('utf-16-le').hex(), 'hex16be': t.encode('utf-16-be').hex(),
                 'ints': ','.join(str(b) for b in a)}
        if len(digits) >= 5: forms.update({'digits': digits, 'digit ints': ','.join(digits), 'reversed': digits[::-1]})
        for k, f in forms.items():
            if f in low: print(n, 'term', no, k, low.count(f), 'times')
    for what, p in {'MAC': r'([0-9a-f]{2}[:-]){5}[0-9a-f]{2}', 'decimal degrees': r'[^0-9]-?[0-9]{1,3}\.[0-9]{4,}',
                    'phone': r'\+?[0-9][0-9 ().-]{8,}[0-9]', '17': r'\b[a-hj-npr-z0-9]{17}\b'}.items():
        hits = [m[0] for m in re.finditer(p, low)]
        if n == 'events.jsonl': hits = [h for h in hits if not re.fullmatch(r'[0-9]{13}', h.strip('": ,'))]
        print(n, what, len(hits), hits[:5] if n == 'device.json' else '')
