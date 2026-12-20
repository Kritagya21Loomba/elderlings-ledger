"""Builds the one-minute recap update (recapLong on each chapter).

Going forward, every new chapter gets an LR(...) line in the matching rl_*.py file,
and its long recap ships in that chapter's own update.
"""
import json, sys
sys.path.insert(0, '/home/claude/elderlings-ledger/claude-content/story')
import stlib
for m in ['rc_aa', 'rc_ra', 'rc_aq', 'rc_som']:
    __import__(m)
import rl
for m in ['rl_aa', 'rl_ra', 'rl_aq', 'rl_som']:
    __import__(m)

missing = [c for c in stlib.CHAP if c not in rl.LONG]
assert not missing, missing
ops = [{"op": "merge", "col": "chapters", "id": k, "data": {"recapLong": {"text": v, "by": "claude"}}, "ifMissing": "skip"}
       for k, v in rl.LONG.items()]
UID = "2026-12-20-one-minute-recaps"
U = json.load(open('/home/claude/elderlings-ledger/updates.json'))
U['updates'] = [u for u in U['updates'] if u['id'] != UID]
U['updates'].append({"id": UID, "note": "One-minute recaps for every chapter read so far", "ops": ops})
json.dump(U, open('/home/claude/elderlings-ledger/updates.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('ops', len(ops), 'updates', [u['id'] for u in U['updates']])
