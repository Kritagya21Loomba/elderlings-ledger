import json,sys
sys.path.insert(0,'/home/claude/elderlings-ledger/claude-content/story')
import stlib
for m in ['rc_aa','rc_ra','rc_aq','rc_som','more']: __import__(m)
D=json.load(open('/home/claude/elderlings-ledger/backups/data.json'));chars=set(D['chars'])
miss=[c for c in stlib.CH if c not in stlib.CHAP];print('chapters without data:',miss)
bad=[l['who'] for l in stlib.LINES.values() if l['who'] not in chars]+[x for a in stlib.ARCS.values() for x in (a['a'],a['b']) if x not in chars]
for d in stlib.CHAP.values():
    for p in d.get('povs',[]):
        if p not in chars: bad.append(p)
print('bad ids:',bad)
ops=[{"op":"merge","col":"chapters","id":k,"data":v,"ifMissing":"skip"} for k,v in stlib.CHAP.items()]
ops+=[{"op":"set","col":"lines","id":k,"data":v} for k,v in stlib.LINES.items()]
ops+=[{"op":"set","col":"arcs","id":k,"data":v} for k,v in stlib.ARCS.items()]
ops+=[{"op":"merge","col":"codex","id":k,"data":{"rules":v},"ifMissing":"skip"} for k,v in stlib.RULES.items()]
ops+=[{"op":"merge","col":"dives","id":k,"data":{"pitch":p,"titles":t},"ifMissing":"skip"} for k,(p,t) in stlib.TITLES.items()]
w=sum(len(v['recap']['text'].split()) for v in stlib.CHAP.values());print('recap words',w,'avg',w//len(stlib.CHAP),'lines',len(stlib.LINES),'arcs',len(stlib.ARCS),'rules',sum(len(v) for v in stlib.RULES.values()))
U=json.load(open('/home/claude/elderlings-ledger/updates.json'))
U['updates']=[u for u in U['updates'] if u['id']!='2026-12-07-story-shape']
U['updates'].append({"id":"2026-12-07-story-shape","note":"Moods, voices, relationship arcs, key lines, one-minute recaps, video titles and rules of magic","ops":ops})
json.dump(U,open('/home/claude/elderlings-ledger/updates.json','w'),ensure_ascii=False,separators=(',',':'))
print('ops',len(ops))
