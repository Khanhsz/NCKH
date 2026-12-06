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
N6=len(B)
exec(open(os.path.join(D,'extra7_models.py')).read())
N7=len(B)
exec(open(os.path.join(D,'extra8_models.py')).read())
DVS=['FIN']
OUT=['OCB','UPB']
FINL=[dict(k='H1',t='EB → P-O fit',c='EB → P-O fit',s=['EB'],d=['FIT']),
 dict(k='H2',t='P-O fit → OI',c='P-O fit → OI',s=['FIT'],d=['OI']),
 dict(k='H3a',t='OI → OCB',c='OI → OCB',s=['OI'],d=['OCB']),
 dict(k='H3b',t='OI → UPB',c='OI → UPB',s=['OI'],d=['UPB']),
 dict(k='H4',t='Chuỗi fit → OI → hành vi (căn cứ cho trung gian nối tiếp)',c='Chuỗi fit → OI',s=['FIT'],d=['OI']),
 dict(k='K1',t='EB → OI (đường kiểm soát a2)',c='EB → OI',s=['EB'],d=['OI']),
 dict(k='K2',t='P-O fit → OCB / UPB (đường kiểm soát b1)',c='P-O fit → OCB/UPB',s=['FIT'],d=OUT),
 dict(k='K3',t='EB → OCB / UPB (đường kiểm soát c′)',c='EB → OCB/UPB',s=['EB'],d=OUT),
]
LNS={'FIN':FINL}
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
  cards.append(dict(cap=cap(x['a'],x['y']),y=x['y'],t=x['t'],j=x['j'],Q=x['Q'],doi=x['doi'],a=x['aud'],q=x['q'],v={c:list(t) for c,t in x['v'].items()},e=x['e'],m=x['m'],h=None,hs=x['h'],lib=2,b=2 if bi<N2 else 3 if bi<N3 else 4 if bi<N4 else 5 if bi<N5 else 6 if bi<N6 else 7 if bi<N7 else 8))
cards.sort(key=lambda c:(-c['y'],c['cap']))
from collections import Counter
_dc=Counter(c['cap'] for c in cards);_seen=Counter()
for c in cards:
  if _dc[c['cap']]>1:
    _seen[c['cap']]+=1; c['cap']=c['cap']+'abcdefgh'[_seen[c['cap']]-1]
def fam(c,x):return c['v'][x][1]
def fwd(c,st):
  fw=set(st)
  for _ in range(8):
    for a,b in c['e']:
      if a in fw: fw.add(b)
  return fw
def edge(c,S,Dd):return any(fam(c,a) in S and fam(c,b) in Dd for a,b in c['e'])
def chain2(c,a,m,z):
  A=[x for x in c['v'] if fam(c,x)==a];M=[x for x in fwd(c,A) if fam(c,x)==m and x not in A]
  return any(fam(c,x) in z for x in fwd(c,M)-set(M)-set(A))
OUTF=['OCB','UPB','CWB','PERF','RET','BRAND','ADV','X']
ORD=[l['k'] for l in FINL]
for i,c in enumerate(cards): c['i']=i
for c in cards: c['ch']=chain2(c,'FIT','OI',OUTF)
for c in cards:
  hasEB=any(v[1]=='EB' for v in c['v'].values());hasDV=any(v[1] in OUT for v in c['v'].values())
  d=[l['k'] for l in FINL if l['k'] not in ('H4','S','O','N') and reach(c['v'],c['e'],l['s'],l['d'])]
  if c['ch']: d.append('H4')
  s=['H1'] if 'H1' in c['hs'] and 'H1' not in d else []
  for m in c['m']:
    if fam(c,m[0])=='FIT' and fam(c,m[2]) in OUT and 'K2' not in d: s.append('K2')
  s=sorted(set(s))
  if d: p,ps=sorted(d,key=ORD.index)[0],0
  elif s: p,ps=s[0],1
  else: p,ps=None,0
  c['A']={'FIN':[d,s,p,ps]}
  del c['hs']
def qk(c):return (0 if c['Q'].startswith('Q1') and '*' not in c['Q'] else 1 if '*' not in c['Q'] else 2,-c['y'])
def ev(f):return [c['i'] for c in sorted([c for c in cards if f(c)],key=qk)]
_cap={c['cap']:c['i'] for c in cards}
def pick(*n):
  miss=[x for x in n if x not in _cap]
  assert not miss,miss
  return [cards[_cap[x]]['i'] for x in n]
EBC=[c for c in cards if any(v[1]=='EB' for v in c['v'].values())]
# corpus-wide gap statistics, computed before pruning
GAP=dict(nCorpus=len(cards),nEB=len(EBC),ebOut={f:sum(1 for c in EBC if any(v[1]==f for v in c['v'].values())) for f in ('APPLY','RET','COM','ENG','JS','PERF','OI','FIT','OCB','UPB','CWB')},
 full=sum(1 for c in cards if edge(c,['EB'],['FIT']) and edge(c,['FIT'],['OI']) and edge(c,['OI'],OUT)))
# keep only cards that test or support a path of the locked model
cards=[c for c in cards if c['A']['FIN'][2]]
for i,c in enumerate(cards): c['i']=i
_cap={c['cap']:c['i'] for c in cards}
PM=dict(H1=ev(lambda c:'H1' in c['A']['FIN'][0]),poOI=ev(lambda c:edge(c,['FIT'],['OI'])),ebOI=ev(lambda c:edge(c,['EB'],['OI'])),pjOI=ev(lambda c:edge(c,['PJ'],['OI'])),
 oi={k:ev(lambda c,k=k:edge(c,['OI'],[k])) for k in OUT},po={k:ev(lambda c,k=k:edge(c,['FIT'],[k])) for k in OUT},eb={k:ev(lambda c,k=k:edge(c,['EB'],[k])) for k in OUT},
 ser=ev(lambda c:c['ch']),serEB=ev(lambda c:c['ch'] and edge(c,['EB'],['FIT'])),
 par=ev(lambda c:edge(c,['EB','CSR'],['FIT']) and edge(c,['EB','CSR'],['OI']) and not edge(c,['FIT'],['OI'])),
 ebOIx=ev(lambda c:chain2(c,'EB','OI',OUTF)),
 full=ev(lambda c:edge(c,['EB'],['FIT']) and edge(c,['FIT'],['OI']) and edge(c,['OI'],OUT)),
 nEB=GAP['nEB'],ebOut=GAP['ebOut'],nCorpus=GAP['nCorpus'],
 h1uv=sum(1 for c in cards if 'H1' in c['A']['FIN'][0] and c['a']=='uv'),
 meta=pick('Dadaboyev et al., 2023','Li, 2023'))
P0=lambda L:len(L)
NN=dict(H1=f"{P0(PM['H1'])} bài kiểm định EB → P-O fit ({PM['h1uv']} bài trên ứng viên). Bonkoski et al. (2026): chỉ chiều biểu tượng và cảm xúc – xã hội của EB dự báo P-O fit. Rai & Nandy (2021) là bài duy nhất đi tiếp EB → P-O fit → OI. Phần lớn dừng ở thu hút hoặc giữ chân, chưa bài nào ở ngân hàng Việt Nam.",
 H2=f"{P0(PM['poOI'])} bài có đường P-O fit → OI. Nền lý thuyết: Cable & DeRue (2002) và Edwards & Cable (2009), đều trên JAP. Straatmann et al. (2020): OI trung gian hoàn toàn P-O fit → cam kết. Schneider et al. (2026): phù hợp giá trị dự báo OI, mạnh hơn khi lãnh đạo xây bản sắc nhóm. Chưa bài nào ở Việt Nam.",
 H3a=f"{P0(PM['oi']['OCB'])} bài OI → OCB, gồm hai phân tích gộp: Peng & Kim (2020) và Sidorenkov et al. (2022). Các bài trên JAP, Human Relations, IJHRM cho thấy OI là cơ chế trung gian ổn định giữa nhiều tiền tố khác nhau (bị cô lập, vi phạm hợp đồng tâm lý, SR-HRM, bầu không khí đạo đức) và OCB. Buil et al. (2016) lưu ý: OI dự báo OCB hướng tới tổ chức, nhưng hành vi giúp khách hàng và đồng nghiệp đi qua gắn kết công việc.",
 H3b=f"{P0(PM['oi']['UPB'])} bài OI → UPB, gồm ba phân tích gộp: Dadaboyev et al. (2023, r = 0,188), Li (2023, khác nhau theo văn hoá) và Liu et al. (2026, 410 nghiên cứu: OI là kênh chính dẫn các yếu tố tổ chức tích cực tới UPB, còn các yếu tố gây áp lực đi qua sự buông lỏng đạo đức (moral disengagement)). Đường vững nhưng hệ số chênh theo bối cảnh: đây là lý do kiểm định ở Việt Nam.",
 H4=f"{P0(PM['ser'])} bài có chuỗi fit → OI → đầu ra. Chỉ Rai & Nandy (2021) có EB đứng trước, và đầu ra là ý định ở lại. Chưa bài nào đi tới OCB hoặc UPB: đây là khoảng trống chính của đề tài.",
 K1=f"{P0(PM['ebOI'])} bài EB → OI, có Vo et al. (2025, Việt Nam) và Bravo et al. (2021, ngân hàng Tây Ban Nha). Trong mô hình, đường này được ước lượng để kiểm soát, không đặt giả thuyết.",
 K2=f"P-O fit → OCB: {P0(PM['po']['OCB'])} bài. P-O fit → UPB: {P0(PM['po']['UPB'])} bài Q1/Q2 (chỉ có bài ngoài Q1/Q2: Lee & Jeon, 2018; Umama et al., 2025).",
 K3=f"EB → OCB trực tiếp: {P0(PM['eb']['OCB'])} bài, gồm hai phân tích gộp về xây dựng thương hiệu nội bộ → hành vi công dân với thương hiệu (Afshardoost et al., 2021; Chhibber et al., 2024). Hai bài Việt Nam: Nguyen et al. (2019) và Tong & Kang (2025). Lưu ý: hành vi công dân với thương hiệu (BCB) là dạng OCB hướng vào thương hiệu, không trùng hẳn với OCB. EB → UPB: {P0(PM['eb']['UPB'])} bài (Tran Huy et al., 2026, Việt Nam).")
for l in FINL:
  if NN.get(l['k']): l['n']=NN[l['k']]
for c in cards: c.pop('ch',None)
data=dict(cards=cards,lanes=LNS,pm=PM,nAll=len(cards),nEb=sum(1 for c in cards if not c['lib']),nLib=sum(1 for c in cards if c['lib']==1),nNew=sum(1 for c in cards if c['lib']==2),nB2=sum(1 for c in cards if c.get('b')==2),nB3=sum(1 for c in cards if c.get('b')==3),nB4=sum(1 for c in cards if c.get('b')==4),nB5=sum(1 for c in cards if c.get('b')==5),nB6=sum(1 for c in cards if c.get('b')==6),nB7=sum(1 for c in cards if c.get('b')==7),nB8=sum(1 for c in cards if c.get('b')==8),nCorpus=GAP['nCorpus'])
out=open(os.path.join(D,'board.src.html')).read().replace('/*DATA*/',json.dumps(data,ensure_ascii=False,separators=(',',':')))
open(os.path.join(D,'..','board.html'),'w').write(out)
for l in FINL:
  k=l['k'];print(k,'direct',sum(1 for c in cards if k in c['A']['FIN'][0]),'support',sum(1 for c in cards if k in c['A']['FIN'][1]),'primary',sum(1 for c in cards if c['A']['FIN'][2]==k))
print({k:(len(v) if isinstance(v,list) else v) for k,v in PM.items()})
