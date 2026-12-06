# Builds board.html (Research Model board) from index.html data and library_models.py.
import re,json,os
D=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(D,'..','index.html')).read()
LIT=json.loads(re.search(r'^const LIT=(\[.*\]);$',src,re.M).group(1))
MOD=json.loads(re.search(r'^const MOD=(\{.*\});$',src,re.M).group(1))
import subprocess
P=json.loads(subprocess.run(['node','-e','const fs=require("fs");const s=fs.readFileSync(process.argv[1],"utf8");console.log(JSON.stringify(eval(s.slice(s.indexOf("const P=[")+8,s.indexOf("];\\nconst DROP_M")+1))))',os.path.join(D,'..','index.html')],capture_output=True,text=True,check=True).stdout)
exec(open(os.path.join(D,'library_models.py')).read())
exec(open(os.path.join(D,'extra_models.py')).read())
N2=len(B)
exec(open(os.path.join(D,'extra3_models.py')).read())
LN=[dict(k='H1',t='EB → P-O fit',c='EB → P-O fit',s=['EB'],d=['FIT']),
 dict(k='H2',t='EB → P-J fit',c='EB → P-J fit',s=['EB'],d=['PJ']),
 dict(k='H3',t='P-O fit → OCB',c='P-O fit → OCB',s=['FIT'],d=['OCB']),
 dict(k='H4',t='P-O fit → UPB',c='P-O fit → UPB',s=['FIT'],d=['UPB']),
 dict(k='H5',t='P-J fit → task performance',c='P-J fit → performance',s=['PJ'],d=['PERF']),
 dict(k='H6',t='P-O fit → CWB',c='P-O fit → CWB',s=['FIT'],d=['CWB']),
 dict(k='D',t='EB → hành vi & hiệu suất (không qua fit)',c='EB → hành vi, hiệu suất',s=['EB'],d=['OCB','UPB','CWB','PERF','INNO']),
 dict(k='O',t='Mô hình EB khác: giữ chân, gắn kết, thu hút ứng viên',c='EB → đầu ra khác'),
 dict(k='N',t='Bài nền khác không có EB (fit, OCB, UPB, CWB không nằm trên đường của đề tài)',c='Bài nền khác')]
NOTES=json.load(open(os.path.join(D,'lane_notes.json'))) if os.path.exists(os.path.join(D,'lane_notes.json')) else {}
for l in LN:
  if l['k'] in NOTES: l['n']=NOTES[l['k']]
def cap(auth,year):
  a=re.sub(r'\s*\d{4}$','',auth).strip()
  if 'et al' not in a:
    n=len([x for x in re.split(r',|&| and ',a) if x.strip()])
    if n>=3: a=re.split(r',|&',a)[0].strip()+' et al.'
  return f'{a}, {year}'
def reach(v,e,S,Dd):
  fw={c for c in v if v[c][1] in S}
  for _ in range(8):
    for a,b in e:
      if a in fw: fw.add(b)
  return any(v[c][1] in Dd and c in fw and v[c][1] not in S for c in v)
PH={p[4].lower():p for p in P}
cards=[]
for p in LIT:
  md=MOD[p[0]]
  if not md['e']: continue
  pe=PH.get(p[6].lower())
  cards.append(dict(cap=cap(p[2],p[1]),y=p[1],t=p[3],j=p[4],Q=p[7]+('*' if p[12] else ''),doi=p[6],a=p[11],q=md['q'],v=md['v'],e=md['e'],m=md['m'],h=md.get('h'),hs=[x for x in (pe[11] if pe else []) if x.startswith('H')],lib=0))
for x in L:
  pe=next(p for p in P if p[0]==x['k'])
  Q=pe[2].split(',')[0].strip()+('*' if (',' in pe[2]) else '')
  cards.append(dict(cap=cap(x['k'],pe[3]),y=pe[3],t='Kết quả: '+pe[9],j=pe[1],Q=Q,doi=pe[4],a='nv',q=x['q'],v={c:list(t) for c,t in x['v'].items()},e=x['e'],m=x['m'],h=None,hs=x['h'],lib=1))
for bi,x in enumerate(B):
  cards.append(dict(cap=cap(x['a'],x['y']),y=x['y'],t=x['t'],j=x['j'],Q=x['Q'],doi=x['doi'],a=x['aud'],q=x['q'],v={c:list(t) for c,t in x['v'].items()},e=x['e'],m=x['m'],h=None,hs=x['h'],lib=2,b=2 if bi<N2 else 3))
cards.sort(key=lambda c:(-c['y'],c['cap']))
from collections import Counter
_dc=Counter(c['cap'] for c in cards);_seen=Counter()
for c in cards:
  if _dc[c['cap']]>1:
    _seen[c['cap']]+=1; c['cap']=c['cap']+'abcdefgh'[_seen[c['cap']]-1]
for i,c in enumerate(cards):
  c['i']=i
  c['d']=[l['k'] for l in LN if 's' in l and reach(c['v'],c['e'],l['s'],l['d'])]
  c['s']=[h for h in c['hs'] if h not in c['d']]
  hd=[k for k in c['d'] if k.startswith('H')]
  hasEB=any(v[1]=='EB' for v in c['v'].values())
  if hd: c['p'],c['ps']=hd[0],0
  elif 'D' in c['d']: c['p'],c['ps']='D',0
  elif c['s']: c['p'],c['ps']=c['s'][0],1
  else:
    k='N' if c['lib']==2 and not hasEB else 'O'; c['p'],c['ps']=k,0; c['d'].append(k)
  if not hasEB and 'D' in c['d']: c['d'].remove('D')
  del c['hs']
data=dict(cards=cards,lanes=LN,nEb=sum(1 for c in cards if not c['lib']),nLib=sum(1 for c in cards if c['lib']==1),nNew=sum(1 for c in cards if c['lib']==2),nB2=sum(1 for c in cards if c.get('b')==2),nB3=sum(1 for c in cards if c.get('b')==3))
out=open(os.path.join(D,'board.src.html')).read().replace('/*DATA*/',json.dumps(data,ensure_ascii=False,separators=(',',':')))
open(os.path.join(D,'..','board.html'),'w').write(out)
for l in LN:
  k=l['k'];print(k,'direct:',[c['cap'] for c in cards if k in c['d']][:14],'| support:',len([c for c in cards if k in c['s']]),'| primary:',sum(1 for c in cards if c['p']==k))
