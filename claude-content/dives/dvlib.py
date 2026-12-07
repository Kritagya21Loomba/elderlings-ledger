import json, re
OUT = {}
TAG = "https://elliottrwi.com/tag/hobb-reread/"
ELL = {  # chapter id -> Elliott reread entry URL (when found)
 'fa01':"https://elliottrwi.com/2019/05/24/a-robin-hobb-rereading-series-entry-1-assassins-apprentice-chapter-1/",
 'fa02':"https://elliottrwi.com/2019/05/27/a-robin-hobb-rereading-series-entry-2-assassins-apprentice-chapter-2/",
 'fa03':"https://elliottrwi.com/2019/05/31/a-robin-hobb-rereading-series-entry-3-assassins-apprentice-chapter-3/",
 'fa04':"https://elliottrwi.com/2019/06/03/a-robin-hobb-rereading-series-entry-4-assassins-apprentice-chapter-4/",
 'fa05':"https://elliottrwi.com/2019/06/07/a-robin-hobb-rereading-series-entry-5-assassins-apprentice-chapter-5/",
 'fa06':"https://elliottrwi.com/2019/06/10/a-robin-hobb-rereading-series-entry-6-assassins-apprentice-chapter-6/",
 'fa07':"https://elliottrwi.com/2019/06/14/a-robin-hobb-rereading-series-entry-7-assassins-apprentice-chapter-7/",
 'fa08':"https://elliottrwi.com/2019/06/21/a-robin-hobb-rereading-series-entry-8-assassins-apprentice-chapter-8/",
 'fa09':"https://elliottrwi.com/2019/06/24/a-robin-hobb-rereading-series-entry-9-assassins-apprentice-chapter-9/",
 'fa10':"https://elliottrwi.com/2019/06/28/a-robin-hobb-rereading-series-entry-10-assassins-apprentice-chapter-10/",
 'fa11':"https://elliottrwi.com/2019/07/05/a-robin-hobb-rereading-series-entry-11-assassins-apprentice-chapter-11/",
 'fa12':"https://elliottrwi.com/2019/07/08/a-robin-hobb-rereading-series-entry-12-assassins-apprentice-chapter-12/",
 'fa13':"https://elliottrwi.com/2019/07/12/a-robin-hobb-rereading-series-entry-13-assassins-apprentice-chapter-13/",
 'fa14':"https://elliottrwi.com/2019/07/15/a-robin-hobb-rereading-series-entry-14-assassins-apprentice-chapter-14/",
 'fa15':"https://elliottrwi.com/2019/07/19/a-robin-hobb-rereading-series-entry-15-assassins-apprentice-chapter-15/",
 'fa16':"https://elliottrwi.com/2019/07/22/a-robin-hobb-rereading-series-entry-16-assassins-apprentice-chapter-16/",
 'fa17':"https://elliottrwi.com/2019/07/26/a-robin-hobb-rereading-series-entry-17-assassins-apprentice-chapter-17/",
 'fa18':"https://elliottrwi.com/2019/07/29/a-robin-hobb-rereading-series-entry-18-assassins-apprentice-chapter-18/",
 'fa19':"https://elliottrwi.com/2019/08/02/a-robin-hobb-rereading-series-entry-19-assassins-apprentice-chapter-19/",
 'fa20':"https://elliottrwi.com/2019/08/05/a-robin-hobb-rereading-series-entry-20-assassins-apprentice-chapter-20/",
 'fa21':"https://elliottrwi.com/2019/08/12/a-robin-hobb-rereading-series-entry-21-assassins-apprentice-chapter-21/",
 'fa22':"https://elliottrwi.com/2019/08/16/a-robin-hobb-rereading-series-entry-22-assassins-apprentice-chapter-22/",
 'fa23':"https://elliottrwi.com/2019/08/19/a-robin-hobb-rereading-series-entry-23-assassins-apprentice-chapter-23/",
 'fa24':"https://elliottrwi.com/2019/08/23/a-robin-hobb-rereading-series-entry-24-assassins-apprentice-chapter-24-and-epilogue/",
 'fr00':"https://elliottrwi.com/2019/08/26/a-robin-hobb-rereading-series-entry-25-royal-assassin-prologue/",
 'fr01':"https://elliottrwi.com/2019/08/30/a-robin-hobb-rereading-series-entry-26-royal-assassin-chapter-1/",
 'fr02':"https://elliottrwi.com/2019/09/02/a-robin-hobb-rereading-series-entry-27-royal-assassin-chapter-2/",
 'fr03':"https://elliottrwi.com/2019/09/06/a-robin-hobb-rereading-series-entry-28-royal-assassin-chapter-3/",
 'fr04':"https://elliottrwi.com/2019/09/09/a-robin-hobb-rereading-series-entry-29-royal-assassin-chapter-4/",
 'fr05':"https://elliottrwi.com/2019/09/13/a-robin-hobb-rereading-series-entry-30-royal-assassin-chapter-5/",
 'fr06':"https://elliottrwi.com/2019/09/16/a-robin-hobb-rereading-series-entry-31-royal-assassin-chapter-6/",
 'fr11':"https://elliottrwi.com/2019/10/04/a-robin-hobb-rereading-series-entry-36-royal-assassin-chapter-11-2/",
 'fr12':"https://elliottrwi.com/2019/10/07/a-robin-hobb-rereading-series-entry-37-royal-assassin-chapter-12/",
 'fr13':"https://elliottrwi.com/2019/10/11/a-robin-hobb-rereading-series-entry-38-royal-assassin-chapter-13/",
 'fr14':"https://elliottrwi.com/2019/10/14/a-robin-hobb-rereading-series-entry-39-royal-assassin-chapter-14/",
 'fr15':"https://elliottrwi.com/2019/10/18/a-robin-hobb-rereading-series-entry-40-royal-assassin-chapter-15/",
 'fr16':"https://elliottrwi.com/2019/10/21/a-robin-hobb-rereading-series-entry-40-royal-assassin-chapter-15-2/",
 'fr17':"https://elliottrwi.com/2019/10/25/a-robin-hobb-rereading-series-entry-42-royal-assassin-chapter-17/",
 'fr18':"https://elliottrwi.com/2019/10/28/a-robin-hobb-rereading-series-entry-43-royal-assassin-chapter-18/",
 'fr19':"https://elliottrwi.com/2019/11/01/a-robin-hobb-rereading-series-entry-44-royal-assassin-chapter-19/",
 'fr20':"https://elliottrwi.com/2019/11/04/a-robin-hobb-rereading-series-entry-45-royal-assassin-chapter-20/",
 'fr21':"https://elliottrwi.com/2019/11/08/a-robin-hobb-rereading-series-entry-46-royal-assassin-chapter-21/",
 'fr26':"https://elliottrwi.com/2019/12/02/a-robin-hobb-rereading-series-entry-51-royal-assassin-chapter-26/",
 'fr27':"https://elliottrwi.com/2019/12/06/a-robin-hobb-rereading-series-entry-52-royal-assassin-chapter-27/",
 'fr28':"https://elliottrwi.com/2019/12/09/a-robin-hobb-rereading-series-entry-53-royal-assassin-chapter-28/",
 'fr29':"https://elliottrwi.com/2019/12/13/a-robin-hobb-rereading-series-entry-54-royal-assassin-chapter-29/",
 'fr30':"https://elliottrwi.com/2019/12/16/a-robin-hobb-rereading-series-entry-55-royal-assassin-chapter-30/",
 'fr31':"https://elliottrwi.com/2019/12/20/a-robin-hobb-rereading-series-entry-56-royal-assassin-chapter-31/",
 'fr32':"https://elliottrwi.com/2019/12/23/a-robin-hobb-rereading-series-entry-57-royal-assassin-chapter-32/",
 'fr33':"https://elliottrwi.com/2019/12/27/a-robin-hobb-rereading-series-entry-58-royal-assassin-chapter-33-and-epilogue/",
 'fq00':"https://elliottrwi.com/2019/12/30/a-robin-hobb-rereading-series-entry-59-assassins-quest-prologue/",
 'fq01':"https://elliottrwi.com/2020/01/03/a-robin-hobb-rereading-series-entry-60-assassins-quest-chapter-1/",
 'fq02':"https://elliottrwi.com/2020/01/06/a-robin-hobb-rereading-series-entry-61-assassins-quest-chapter-2/",
 'fq03':"https://elliottrwi.com/2020/01/10/a-robin-hobb-rereading-series-entry-62-assassins-quest-chapter-3/",
 'fq04':"https://elliottrwi.com/2020/01/13/a-robin-hobb-rereading-series-entry-63-assassins-quest-chapter-4/",
 'fq05':"https://elliottrwi.com/2020/01/17/a-robin-hobb-rereading-series-entry-64-assassins-quest-chapter-5/",
 'fq06':"https://elliottrwi.com/2020/01/20/a-robin-hobb-rereading-series-entry-65-assassins-quest-chapter-6/",
 'fq07':"https://elliottrwi.com/2020/01/24/a-robin-hobb-rereading-series-entry-66-assassins-quest-chapter-7/",
 'fq12':"https://elliottrwi.com/2020/02/10/a-robin-hobb-rereading-series-entry-71-assassins-quest-chapter-12/",
 'fq13':"https://elliottrwi.com/2020/02/14/a-robin-hobb-rereading-series-entry-72-assassins-quest-chapter-13/",
 'fq14':"https://elliottrwi.com/2020/02/17/a-robin-hobb-rereading-series-entry-73-assassins-quest-chapter-14/",
 'fq15':"https://elliottrwi.com/2020/02/21/a-robin-hobb-rereading-series-entry-74-assassins-quest-chapter-15/",
 'fq16':"https://elliottrwi.com/2020/02/24/a-robin-hobb-rereading-series-entry-75-assassins-quest-chapter-16/",
 'fq17':"https://elliottrwi.com/2020/02/28/a-robin-hobb-rereading-series-entry-76-assassins-quest-chapter-17/",
 'fq18':"https://elliottrwi.com/2020/03/02/hobbreread77/",
 'fq19':"https://elliottrwi.com/2020/03/06/a-robin-hobb-rereading-series-entry-78-assassins-quest-chapter-19-2/",
 'fq20':"https://elliottrwi.com/2020/03/09/a-robin-hobb-rereading-series-entry-79-assassins-quest-chapter-20/",
 'fq21':"https://elliottrwi.com/2020/03/13/a-robin-hobb-rereading-series-entry-80-assassins-quest-chapter-21/",
 'fq22':"https://elliottrwi.com/2020/03/16/a-robin-hobb-rereading-series-entry-81-assassins-quest-chapter-22/",
 'fq23':"https://elliottrwi.com/2020/03/20/a-robin-hobb-rereading-series-entry-82-assassins-quest-chapter-23/",
 'fq24':"https://elliottrwi.com/2020/03/23/a-robin-hobb-rereading-series-entry-83-assassins-quest-chapter-24/",
 'fq25':"https://elliottrwi.com/2020/03/27/a-robin-hobb-rereading-series-entry-84-assassins-quest-chapter-25/",
 'fq26':"https://elliottrwi.com/2020/03/30/a-robin-hobb-rereading-series-entry-85-assassins-quest-chapter-26/",
 'fq27':"https://elliottrwi.com/2020/04/03/a-robin-hobb-rereading-series-entry-86-assassins-quest-chapter-27/",
 'fq28':"https://elliottrwi.com/2020/04/06/a-robin-hobb-rereading-series-entry-87-assassins-quest-chapter-28/",
 'fq29':"https://elliottrwi.com/2020/04/10/a-robin-hobb-rereading-series-entry-88-assassins-quest-chapter-29/",
 'fq30':"https://elliottrwi.com/2020/04/13/a-robin-hobb-rereading-series-entry-89-assassins-quest-chapter-30/",
 'fq31':"https://elliottrwi.com/2020/04/17/a-robin-hobb-rereading-series-entry-90-assassins-quest-chapter-31/",
 'fq32':"https://elliottrwi.com/2020/04/20/a-robin-hobb-rereading-series-entry-91-assassins-quest-chapter-32/",
 'fq33':"https://elliottrwi.com/2020/04/24/a-robin-hobb-rereading-series-entry-92-assassins-quest-chapter-33/",
 'fq34':"https://elliottrwi.com/2020/04/27/a-robin-hobb-rereading-series-entry-93-assassins-quest-chapter-34/",
 'fq35':"https://elliottrwi.com/2020/05/01/a-robin-hobb-rereading-series-entry-94-assassins-quest-chapter-35/",
 'fq36':"https://elliottrwi.com/2020/05/04/a-robin-hobb-rereading-series-entry-95-assassins-quest-chapter-36/",
 'fq37':"https://elliottrwi.com/2020/05/08/a-robin-hobb-rereading-series-entry-96-assassins-quest-chapter-37/",
 'fq38':"https://elliottrwi.com/2020/05/11/a-robin-hobb-rereading-series-entry-97-assassins-quest-chapter-38/",
 'fq39':"https://elliottrwi.com/2020/05/15/a-robin-hobb-rereading-series-entry-98-assassins-quest-chapter-39/",
 'fq40':"https://elliottrwi.com/2020/05/18/a-robin-hobb-rereading-series-entry-99-assassins-quest-chapter-40/",
 'fq41':"https://elliottrwi.com/2020/05/22/a-robin-hobb-rereading-series-entry-100-assassins-quest-chapter-41/",
 'som00':"https://elliottrwi.com/2020/05/29/a-robin-hobb-rereading-series-entry-101-ship-of-magic-prologue/",
 'som01':"https://elliottrwi.com/2020/06/01/a-robin-hobb-rereading-series-entry-102-ship-of-magic-chapter-1/",
 'som02':"https://elliottrwi.com/2020/06/05/a-robin-hobb-rereading-series-entry-103-ship-of-magic-chapter-2/",
 'som03':"https://elliottrwi.com/2020/06/08/a-robin-hobb-rereading-series-entry-104-ship-of-magic-chapter-3/",
 'som04':"https://elliottrwi.com/2020/06/12/a-robin-hobb-rereading-series-entry-105-ship-of-magic-chapter-4/",
}
SRC = {
 'wiki':("Farseer trilogy (Wikipedia: themes, scholarship and reception)","https://en.wikipedia.org/wiki/Farseer_trilogy"),
 'moon':("Caitlyn Moon, 'I set no limits on my love': magic, queerness and binaries in the Realm of the Elderlings (University of Kent, 2024)","https://kar.kent.ac.uk/108514"),
 'prater':("Lenise Prater, 'Queering magic: Robin Hobb and fantasy literature's radical potential' (Deakin University)","https://dro.deakin.edu.au/articles/chapter/Queering_magic_Robin_Hobb_and_fantasy_literature_s_radical_potential/24579148"),
 'edin':("Thesis on binaries in Mistborn, the Farseer trilogy and The Broken Earth: symbolic and animal selves (University of Edinburgh)","https://era.ed.ac.uk/bitstreams/4fede171-e7be-48da-875f-a9dafef0ac3f/download"),
 'aalborg':("Katrine Gaarde Vahlberg, 'Kicking the Door in From the Side': the Farseer trilogy and the fantasy sidekick (Aalborg University)","https://projekter.aau.dk/projekter/files/500636587/Thesis_KG_Vahlberg.pdf"),
 'steel':("Geoffrey B. Elliott, 'Shades of Steel Gray': Hobb and the warrior-hero","https://elliottrwi.com/2020/04/08/re-presentation-shades-of-steel-gray/"),
 'lareview':("'Bright Home, Dark Heart' (Los Angeles Review of Books)","https://lareviewofbooks.org/article/bright-home-dark-heart/"),
 'tor25':("Robin Hobb at NYCC 2019: Assassin's Apprentice at 25 (Tor.com)","https://tor.com/2019/10/04/robin-hobb-nycc-2019-highlights-assassins-apprentice-25-years"),
 'sff':("Interview with Robin Hobb on first-person narration (SFFWorld, 2007)","https://www.sffworld.com/2007/08/interview-robin-hobb/"),
 'dribble':("Interview with Robin Hobb (A Dribble of Ink)","https://aidanmoher.com/blog/2007/06/interviews/interview-robin-hobb/"),
 'lightspeed':("Interview: Robin Hobb (Lightspeed)","https://www.lightspeedmagazine.com/nonfiction/interview-robin-hobb/"),
 'fbr':("An interview with Robin Hobb (Fantasy Book Review, 2012)","https://www.fantasybookreview.co.uk/interview/2012/robin-hobb/"),
 'janmag':("Profile of Robin Hobb (January Magazine)","https://januarymagazine.com/profiles/hobb.html"),
 'newstat':("Robin Hobb profile (New Statesman)","https://newstatesman.com/?p=23017"),
 'wikils':("Liveship Traders (Wikipedia)","https://en.wikipedia.org/wiki/Liveship_Traders"),
 'reread':("Geoffrey B. Elliott, A Robin Hobb Rereading Series (all entries)",TAG),
}
CH = {}  # chapter id -> (book, ch)
for b,(pre,n,first) in enumerate([('fa',24,1),('fr',33,0),('fq',41,0),('som',4,0)]):
    for i in range(first,n+1):
        CH[f"{pre}{i:02d}"]=(str(b),str(i))
BOOKNO={'0':'b-0','1':'b-1','2':'b-2','3':'b-3'}
def pos(cid):
    b,c=CH[cid];return {"book":b,"ch":c}
def I(sec,t,x,tags="",l="",at=None):
    it={"t":t,"x":x}
    if tags: it["tags"]=tags.split()
    for part in l.split():
        k,v=part.split(':',1);it[{'c':'c','e':'e','h':'h'}[k]]=v.split(',')
    if at: it["at"]=pos(at)
    return (sec,it)
ORDER=['core','threads','patterns','lore','characters','echoes','open','readings','angles']
def build(items):
    secs={}
    for sec,it in items: secs.setdefault(sec,[]).append(it)
    return [{"k":k,"items":secs[k]} for k in ORDER if k in secs]
def srcs(keys,cid=None):
    out=[]
    if cid:
        u=ELL.get(cid)
        b=CH[cid][0];bn=["Assassin's Apprentice","Royal Assassin","Assassin's Quest","Ship of Magic"][int(b)]
        c=CH[cid][1];cl='Prologue' if c=='0' else f'Chapter {c}'
        out.append({"t":f"Geoffrey B. Elliott, A Robin Hobb Rereading Series: {bn}, {cl}" if u else "Geoffrey B. Elliott, A Robin Hobb Rereading Series (archive)","u":u or TAG})
    for k in keys:
        t,u=SRC[k];out.append({"t":t,"u":u})
    return out
def chapter(cid,big,items,src=()):
    OUT['c-'+cid]={"scope":"chapter","ref":cid,"at":pos(cid),"big":big,"sections":build(items),"sources":srcs(src,cid)}
def book(b,title,big,items,src=(),at=None):
    first={'0':'fa01','1':'fr00','2':'fq00','3':'som00'}[str(b)]
    OUT['b-'+str(b)]={"scope":"book","ref":str(b),"title":title,"at":pos(first),"big":big,"sections":build(items),"sources":srcs(src)}
def series(key,title,big,items,src=(),first='fa01'):
    OUT['s-'+key]={"scope":"series","ref":key,"title":title,"at":pos(first),"big":big,"sections":build(items),"sources":srcs(src)}
