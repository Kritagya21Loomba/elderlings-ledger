import json,sys
sys.path.insert(0,'/home/claude/build/dv')
import dvlib
for m in ['aa','ra','aq','som','big']: __import__(m)
D=dvlib.OUT
# dedupe sources, validate ids
data=json.load(open('/home/claude/elderlings-ledger/backups/data.json'))
chars=set(data['chars']);codex=set(json.load(open('/home/claude/elderlings-ledger/updates.json'))['updates'][0]['ops'][i]['id'] for i in range(51))
bad=[]
for k,d in D.items():
    seen=set();d['sources']=[s for s in d['sources'] if not (s['u'] in seen or seen.add(s['u']))]
    for s in d['sections']:
        for it in s['items']:
            for c in it.get('c',[]):
                if c not in chars:bad.append((k,'char',c))
            for e in it.get('e',[]):
                if e not in codex:bad.append((k,'codex',e))
            for h in it.get('h',[]):
                if h not in dvlib.CH:bad.append((k,'ch',h))
            for t in it.get('tags',[]):
                pass
print('dives',len(D),'items',sum(len(s['items']) for d in D.values() for s in d['sections']),'bad',bad)
words=sum(len((it['t']+' '+it['x']).split()) for d in D.values() for s in d['sections'] for it in s['items']);print('words',words)
json.dump(D,open('/home/claude/build/dv/dives.json','w'),ensure_ascii=False)
