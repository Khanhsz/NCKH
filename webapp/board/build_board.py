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
N3=len(B)
exec(open(os.path.join(D,'extra4_models.py')).read())
N4=len(B)
exec(open(os.path.join(D,'extra5_models.py')).read())
N5=len(B)
exec(open(os.path.join(D,'extra6_models.py')).read())
DVS=['OCB','CWB','UPB']
DVN=dict(OCB='OCB',CWB='CWB',UPB='UPB')
def lanes_for(dv):
  return [dict(k='H1',t='EB → P-O fit',c='EB → P-O fit',s=['EB'],d=['FIT']),
 dict(k='H2',t='EB → P-J fit',c='EB → P-J fit',s=['EB'],d=['PJ']),
 dict(k='H3',t=f'P-O fit → {dv}',c=f'P-O fit → {dv}',s=['FIT'],d=[dv]),
 dict(k='H4',t=f'P-J fit → {dv}',c=f'P-J fit → {dv}',s=['PJ'],d=[dv]),
 dict(k='H5',t=f'EB → {dv} (tác động trực tiếp)',c=f'EB → {dv}',s=['EB'],d=[dv]),
 dict(k='S',t=f'Căn cứ khác về {dv}: biến trung gian, điều tiết, bối cảnh',c=f'Căn cứ khác về {dv}',s=[],d=[dv]),
 dict(k='O',t='Mô hình EB khác: giữ chân, gắn kết, thu hút ứng viên',c='EB → đầu ra khác'),
 dict(k='N',t=f'Bài nền khác (không có EB, không có {dv})',c='Bài nền khác')]
NOTES=json.load(open(os.path.join(D,'lane_notes.json')))
LNS={}
for dv in DVS:
  LNS[dv]=lanes_for(dv)
  for l in LNS[dv]:
    n=NOTES.get(dv,{}).get(l['k']) or NOTES.get(l['k'])
    if n: l['n']=n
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
  cards.append(dict(cap=cap(x['a'],x['y']),y=x['y'],t=x['t'],j=x['j'],Q=x['Q'],doi=x['doi'],a=x['aud'],q=x['q'],v={c:list(t) for c,t in x['v'].items()},e=x['e'],m=x['m'],h=None,hs=x['h'],lib=2,b=2 if bi<N2 else 3 if bi<N3 else 4 if bi<N4 else 5 if bi<N5 else 6))
cards.sort(key=lambda c:(-c['y'],c['cap']))
from collections import Counter
_dc=Counter(c['cap'] for c in cards);_seen=Counter()
for c in cards:
  if _dc[c['cap']]>1:
    _seen[c['cap']]+=1; c['cap']=c['cap']+'abcdefgh'[_seen[c['cap']]-1]
OLDH=dict(OCB={},CWB={},UPB={})
def fam(c,x):return c['v'][x][1]
def fwd(c,st):
  fw=set(st)
  for _ in range(8):
    for a,b in c['e']:
      if a in fw: fw.add(b)
  return fw
def chain(c,mid,dv):
  m=[x for x in fwd(c,[x for x in c['v'] if fam(c,x)=='EB']) if fam(c,x)==mid]
  return any(fam(c,x)==dv for x in fwd(c,m)-set(m))
for i,c in enumerate(cards):
  c['i']=i;c['A']={}
  hasEB=any(v[1]=='EB' for v in c['v'].values())
  for dv in DVS:
    d=[l['k'] for l in LNS[dv] if l['k'].startswith('H') and reach(c['v'],c['e'],l['s'],l['d'])]
    s=[{'H1':'H1','H2':'H2',**OLDH[dv]}.get(h) for h in c['hs']]
    for m in c['m']:
      if fam(c,m[2])==dv and fam(c,m[0])=='FIT': s.append('H3')
      if fam(c,m[2])==dv and fam(c,m[0])=='PJ': s.append('H4')
    s=sorted({x for x in s if x and x not in d})
    hasDV=any(v[1]==dv for v in c['v'].values())
    if d: p,ps=d[0],0
    elif s: p,ps=s[0],1
    else:
      p,ps=('S' if hasDV else 'O' if hasEB else 'N'),0
    if hasDV and not any(k in d for k in ('H3','H4','H5')): d.append('S')
    if p in ('O','N'): d.append(p)
    c['A'][dv]=[d,s,p,ps]
  del c['hs']
def qk(c):return (0 if c['Q'].startswith('Q1') and '*' not in c['Q'] else 1 if '*' not in c['Q'] else 2,-c['y'])
def ev(f):return [c['i'] for c in sorted([c for c in cards if f(c)],key=qk)]
def edge(c,S,Dd):return any(fam(c,a) in S and fam(c,b) in Dd for a,b in c['e'])
PM=dict(H1=ev(lambda c:'H1' in c['A']['OCB'][0]),H2=ev(lambda c:'H2' in c['A']['OCB'][0]),dv={})
for dv in DVS:
  X=PM['dv'][dv]={k:ev(lambda c,k=k:k in c['A'][dv][0]) for k in ('H3','H4','H5')}
  X['H3d']=sum(1 for c in cards if edge(c,['FIT'],[dv]))
  X['H4d']=sum(1 for c in cards if edge(c,['PJ'],[dv]))
  X['H6a']=ev(lambda c:chain(c,'FIT',dv));X['H6b']=ev(lambda c:chain(c,'PJ',dv))
  X['n']=sum(1 for c in cards if any(v[1]==dv for v in c['v'].values()))
  X['br']=[[m,sum(1 for c in cards if edge(c,[m],[dv]))] for m in ('OI','ENG','JS','COM','PC')]
  X['mods']=ev(lambda c:any(fam(c,m[0]) in ('FIT','PJ') and fam(c,m[2])==dv for m in c['m']))
PM['fitOI']=sum(1 for c in cards if edge(c,['FIT','PJ'],['OI']))
PM['poOI']=ev(lambda c:edge(c,['FIT'],['OI']));PM['pjOI']=ev(lambda c:edge(c,['PJ'],['OI']))
PM['ebOI']=ev(lambda c:edge(c,['EB'],['OI']))
for dv in DVS:
  PM['dv'][dv]['oi']=ev(lambda c:edge(c,['OI'],[dv]));PM['dv'][dv]['po']=ev(lambda c:edge(c,['FIT'],[dv]))
def chain2(c,a,m,z):
  A=[x for x in c['v'] if fam(c,x)==a];M=[x for x in fwd(c,A) if fam(c,x)==m and x not in A]
  return any(fam(c,x) in z for x in fwd(c,M)-set(M)-set(A))
PM['ser']=ev(lambda c:chain2(c,'FIT','OI',['OCB','UPB','CWB','PERF','RET','BRAND','ADV','X']))
PM['ebOIx']=ev(lambda c:chain2(c,'EB','OI',['OCB','UPB','CWB','PERF','RET','BRAND','ADV','X']))
PM['par']=ev(lambda c:edge(c,['EB','CSR'],['FIT']) and edge(c,['EB','CSR'],['OI']) and not edge(c,['FIT'],['OI']))
PM['serEB']=ev(lambda c:edge(c,['EB'],['FIT']) and edge(c,['FIT'],['OI']) and edge(c,['OI'],['OCB','UPB','CWB','PERF','RET','BRAND','ADV','X']))
_cap={c['cap']:c['i'] for c in cards}
def pick(*n):
  miss=[x for x in n if x not in _cap]
  assert not miss,miss
  return [c['i'] for c in sorted([cards[_cap[x]] for x in n],key=qk)]
PM['W']=dict(
 MI=dict(d=pick('Johnson & Umphress, 2019','Shaw & Liao, 2020','Mishra et al., 2024','Holmes & Howard, 2022'),o=pick('Xu & Lv, 2018','Cheng et al., 2022b','Wang et al., 2022d','Lu et al., 2021','Ahmed & Khan, 2024','Ahmed & Khan, 2023','Chen & Chen, 2021','Xiao et al., 2026')),
 PP=dict(d=pick('Chen et al., 2016','Graham et al., 2019'),o=pick('Chen & Chen, 2021','Resick et al., 2023')),
 EL=dict(d=pick('Baek & Han, 2026','Zagenczyk et al., 2021'),o=pick('Zhang & He, 2024','Yin et al., 2021','Lee et al., 2020','Dou et al., 2018')),
 PRB=dict(d=pick('Umphress et al., 2010'),o=pick('Zhang et al., 2021','Chhabra & Srivastava, 2022')),
 CL=dict(d=[],o=pick('Ghielen et al., 2020')))
PM['fitENG']=sum(1 for c in cards if edge(c,['FIT','PJ'],['ENG']))
PM['fitJS']=sum(1 for c in cards if edge(c,['FIT','PJ'],['JS']))
data=dict(cards=cards,lanes=LNS,pm=PM,nEb=sum(1 for c in cards if not c['lib']),nLib=sum(1 for c in cards if c['lib']==1),nNew=sum(1 for c in cards if c['lib']==2),nB2=sum(1 for c in cards if c.get('b')==2),nB3=sum(1 for c in cards if c.get('b')==3),nB4=sum(1 for c in cards if c.get('b')==4),nB5=sum(1 for c in cards if c.get('b')==5),nB6=sum(1 for c in cards if c.get('b')==6))
out=open(os.path.join(D,'board.src.html')).read().replace('/*DATA*/',json.dumps(data,ensure_ascii=False,separators=(',',':')))
open(os.path.join(D,'..','board.html'),'w').write(out)
for dv in DVS:
  print('==',dv,{k:(len(v) if isinstance(v,list) else v) for k,v in PM['dv'][dv].items() if k!='br'},PM['dv'][dv]['br'])
  for l in LNS[dv]:
    k=l['k'];print(' ',k,'direct:',sum(1 for c in cards if k in c['A'][dv][0]),'| support:',sum(1 for c in cards if k in c['A'][dv][1]),'| primary:',sum(1 for c in cards if c['A'][dv][2]==k))
print('ebOI',len(PM['ebOI']),'ser',[cards[i]['cap'] for i in PM['ser']],'par',[cards[i]['cap'] for i in PM['par']],{dv:(len(PM['dv'][dv]['oi']),len(PM['dv'][dv]['po'])) for dv in DVS});print('poOI',[cards[i]['cap'] for i in PM['poOI']],'pjOI',[cards[i]['cap'] for i in PM['pjOI']]);print('H1',len(PM['H1']),'H2',len(PM['H2']),PM['fitOI'],PM['fitENG'],PM['fitJS'])
