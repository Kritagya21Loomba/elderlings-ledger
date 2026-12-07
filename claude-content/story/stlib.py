import sys
sys.path.insert(0,'/home/claude/elderlings-ledger/claude-content/dives')
from dvlib import CH,pos
CHAP={}   # chapter id -> merge data
LINES={}  # id -> line
ARCS={}   # id -> arc
RULES={}  # codex id -> [rules]
TITLES={} # dive id -> [titles]
MOODS=['wonder','warmth','hope','intrigue','unease','dread','rage','grief','despair']
def C(cid,t,m,beat,hook,text,povs=None):
    assert m in MOODS,(cid,m); assert 1<=t<=10
    d={"tension":t,"mood":m,"beat":beat,"recap":{"hook":hook,"text":text}}
    if povs: d["povs"]=povs
    CHAP[cid]=d
_n=[0]
def L(cid,who,gist,why,kind,tags=""):
    assert kind in ('character','reference','pattern','hint','craft')
    _n[0]+=1;LINES[f"cl-{cid}-{_n[0]}"]={"ch":cid,"at":pos(cid),"who":who,"gist":gist,"why":why,"kind":kind,"tags":tags.split(),"by":"claude"}
def A(a,b,title,beats):
    bs=[]
    for i,x in enumerate(beats):
        cid,v,label,note=x
        bs.append({"at":pos(cid),"h":cid,"v":v,"label":label,"note":note,"o":i})
    ARCS[f"{a}--{b}"]={"a":a,"b":b,"title":title,"beats":bs}
def R(codex,rules):
    RULES[codex]=[{"t":t,"at":pos(h),"h":h} for t,h in rules]
