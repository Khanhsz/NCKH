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
N8=len(B)
exec(open(os.path.join(D,'extra9_models.py')).read())
N9=len(B)
exec(open(os.path.join(D,'extra10_models.py')).read())
N10=len(B)
exec(open(os.path.join(D,'extra11_models.py')).read())
N11=len(B)
exec(open(os.path.join(D,'extra12_models.py')).read())
DVS=['FIN']
OUT=['OCB','UPB']
POS=['EB','CSR','HRM','PC']  # positive organizational antecedents (EB and close analogues)
FINL=[dict(k='H1',t='EB → P-O fit (a1)',c='EB → P-O fit',s=['EB'],d=['FIT']),
 dict(k='H2',t='EB → OI (a2)',c='EB → OI',s=['EB'],d=['OI']),
 dict(k='H3',t='P-O fit → OI (d21)',c='P-O fit → OI',s=['FIT'],d=['OI']),
 dict(k='H4a',t='P-O fit → OCB (b1)',c='P-O fit → OCB',s=['FIT'],d=['OCB']),
 dict(k='H4b',t='P-O fit → UPB (b1)',c='P-O fit → UPB',s=['FIT'],d=['UPB']),
 dict(k='H5a',t='OI → OCB (b2)',c='OI → OCB',s=['OI'],d=['OCB']),
 dict(k='H5b',t='OI → UPB (b2)',c='OI → UPB',s=['OI'],d=['UPB']),
 dict(k='H6a',t='EB → OCB (c′)',c='EB → OCB',s=['EB'],d=['OCB']),
 dict(k='H6b',t='EB → UPB (c′)',c='EB → UPB',s=['EB'],d=['UPB']),
 dict(k='H7',t='Trung gian qua P-O fit: EB → P-O fit → OCB / UPB (H7a, H7b)',c='Trung gian P-O fit',s=['FIT'],d=OUT),
 dict(k='H8',t='Trung gian qua OI: EB → OI → OCB / UPB (H8a, H8b)',c='Trung gian OI',s=['OI'],d=OUT),
 dict(k='H9',t='Trung gian nối tiếp: EB → P-O fit → OI → OCB / UPB (H9a, H9b)',c='Nối tiếp',s=['FIT'],d=['OI']),
 dict(k='D',t='Hai mặt: một yếu tố tổ chức tích cực dẫn tới cả hành vi tốt lẫn UPB',c='Hai mặt',s=POS,d=['UPB'])]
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
  cards.append(dict(cap=cap(x['a'],x['y']),y=x['y'],t=x['t'],j=x['j'],Q=x['Q'],doi=x['doi'],a=x['aud'],q=x['q'],v={c:list(t) for c,t in x['v'].items()},e=x['e'],m=x['m'],h=None,hs=x['h'],lib=2,b=2 if bi<N2 else 3 if bi<N3 else 4 if bi<N4 else 5 if bi<N5 else 6 if bi<N6 else 7 if bi<N7 else 8 if bi<N8 else 9 if bi<N9 else 10 if bi<N10 else 11 if bi<N11 else 12))
# Legal open-access copies only (publisher / repository links from OpenAlex); closed papers get none.
OA={}
for ln in open(os.path.join(D,'oa_links.tsv')):
  if '\t' in ln:
    k,u=ln.rstrip('\n').split('\t',1); OA[k.strip().lower()]=u.strip()
for c in cards: c['oa']=OA.get(c['doi'].lower(),'')
# Papers whose full text the team already holds in its Drive folder (DOIs only; no Drive links on the public page).
DR={l.strip().lower() for l in open(os.path.join(D,'drive_have.txt')) if l.strip() and not l.startswith('#')}
for c in cards: c['dr']=1 if c['doi'].lower() in DR else 0
assert sum(c['dr'] for c in cards)==len(DR),'drive_have.txt has a DOI not on the board'
# Real titles for the background-library cards (their t holds a results summary), from OpenAlex.
LT={k.lower():v for k,v in json.load(open(os.path.join(D,'lib_titles.json'))).items()}
for c in cards:
  if c['lib']==1 and c['doi'].lower() in LT: c['tt']=LT[c['doi'].lower()]
# Same first author and year: add a, b in DOI order.
from collections import defaultdict
_cg=defaultdict(list)
for c in cards: _cg[c['cap']].append(c)
for k,g in _cg.items():
  if len(g)>1:
    for n,c in enumerate(sorted(g,key=lambda c:c['doi'])): c['cap']=k+'abcdefgh'[n]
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
def chainA(c,A,m,z):
  S=[x for x in c['v'] if fam(c,x) in A];M=[x for x in fwd(c,S) if fam(c,x)==m and x not in S]
  return any(fam(c,x) in z for x in fwd(c,M)-set(M)-set(S))
DIR=[l['k'] for l in FINL if l['k'] not in ('H7','H8','H9','D')]
for c in cards:
  c['ch']=chain2(c,'FIT','OI',OUTF)
  c['m1']=chainA(c,['EB'],'FIT',OUTF) or chainA(c,POS+['LEAD'],'FIT',OUT+['CWB'])
  c['m2']=chainA(c,['EB'],'OI',OUTF) or chainA(c,POS,'OI',OUT)
  fams={v[1] for v in c['v'].values()}
  c['dual']=('UPB' in fams and ('OCB' in fams or 'CWB' in fams)) or any(reach(c['v'],c['e'],[a],['UPB']) for a in POS)
for c in cards:
  d=[k for k in DIR for l in FINL if l['k']==k and reach(c['v'],c['e'],l['s'],l['d'])]
  for k,f in (('H7','m1'),('H8','m2'),('H9','ch'),('D','dual')):
    if c[f]: d.append(k)
  s=['H1'] if 'H1' in c['hs'] and 'H1' not in d else []
  for m in c['m']:
    if fam(c,m[0])=='FIT' and fam(c,m[2]) in OUT: s.append('H4a' if fam(c,m[2])=='OCB' else 'H4b')
  if reach(c['v'],c['e'],['FIT'],['CWB']): s.append('H4b')
  s=sorted(set(x for x in s if x not in d))
  mk=[k for k in ('H9','H7','H8') if k in d]
  if mk: p,ps=mk[0],0
  elif d: p,ps=sorted(d,key=ORD.index)[0],0
  elif s: p,ps=s[0],1
  else: p,ps=None,0
  c['A']={'FIN':[d,s,p,ps]}
  del c['hs']
def qk(c):return (int(c['Q'][1]) if c['Q'][1:2].isdigit() else 9,'*' in c['Q'],-c['y'])  # Q1 > Q2 > Q3 > Q4, confirmed before '*'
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
 m1={k:ev(lambda c,k=k:chainA(c,['EB'],'FIT',[k])) for k in OUT},m2={k:ev(lambda c,k=k:chainA(c,['EB'],'OI',[k])) for k in OUT},
 m1x=ev(lambda c:c['m1']),m2x=ev(lambda c:c['m2']),
 ser=ev(lambda c:c['ch']),serEB=ev(lambda c:c['ch'] and edge(c,['EB'],['FIT'])),
 full={k:ev(lambda c,k=k:edge(c,['EB'],['FIT']) and edge(c,['FIT'],['OI']) and edge(c,['OI'],[k])) for k in OUT},
 dual=ev(lambda c:c['dual']),both=ev(lambda c:{'OCB','UPB'}<={v[1] for v in c['v'].values()}),
 posU=ev(lambda c:any(reach(c['v'],c['e'],[a],['UPB']) for a in ['CSR','HRM','PC'])),
 fitUB=ev(lambda c:edge(c,['FIT'],['CWB'])),
 nEB=GAP['nEB'],ebOut=GAP['ebOut'],nCorpus=GAP['nCorpus'],
 h1uv=sum(1 for c in cards if 'H1' in c['A']['FIN'][0] and c['a']=='uv'),
 meta=pick('Dadaboyev et al., 2023','Li, 2023'))
P0=lambda L:len(L)
def LO(L):return sum(1 for i in L if re.search(r'Q[34]',cards[i]['Q']))
def QB(L):
  k=LO(L);return f'{len(L)} bài ({len(L)-k} Q1/Q2, {k} Q3/Q4)' if k else f'{len(L)} bài Q1/Q2'
NN=dict(H1=f"EB → P-O fit: {QB(PM['H1'])} ({PM['h1uv']} bài trên ứng viên). Bonkoski et al. (2026): trong 5 chiều EB, môi trường làm việc lành mạnh, cân bằng công việc – cuộc sống và đạo đức – CSR dự báo P-O fit; lương thưởng và đào tạo thì không. Phần lớn dừng ở thu hút hoặc giữ chân; chưa bài nào ở ngân hàng Việt Nam.",
 H2=f"{QB(PM['ebOI'])} · EB → OI, có Vo et al. (2025, Việt Nam), Bravo et al. (2021, ngân hàng Tây Ban Nha) và Buil et al. (2016: truyền thông và đào tạo thương hiệu nội bộ → OI).",
 H3=f"{QB(PM['poOI'])} · P-O fit → OI. Nền lý thuyết: Cable & DeRue (2002) và Edwards & Cable (2009), đều trên JAP. Straatmann et al. (2020): OI trung gian hoàn toàn P-O fit → cam kết. Chưa bài nào ở Việt Nam.",
 H4a=f"{QB(PM['po']['OCB'])} · P-O fit → OCB, gồm Cheema et al. (2019: phù hợp định hướng môi trường → OCB vì môi trường).",
 H4b=f"P-O fit → UPB: {QB(PM['po']['UPB'])}. Chưa có bài Q1/Q2. Umama et al. (2025a, Q4*) cho thấy fit khuếch đại UPB nhưng đặt OI trước fit (OI → fit → UPB), ngược thứ tự của đề tài. Gần nhất ở Q1: Tsai (2024), P-O fit nối lãnh đạo đạo đức với hành vi phi đạo đức nói chung. Hai bài về P-O fit và hành vi lệch chuẩn nằm ở phần căn cứ: Yang & Huang (2022, Q3*) và Johan & Anom (2022, Q2*). Lee & Jeon (2018, tạp chí Hàn Quốc KCI) chưa có hạng Q. Đây là đường mới nhất của đề tài.",
 H5a=f"{QB(PM['oi']['OCB'])} · OI → OCB, gồm hai phân tích gộp (Peng & Kim, 2020; Sidorenkov et al., 2022). Đường vững.",
 H5b=f"{QB(PM['oi']['UPB'])} · OI → UPB, gồm ba phân tích gộp: Dadaboyev et al. (2023, r = 0,188), Li (2023, khác nhau theo văn hoá) và Liu et al. (2026, 410 nghiên cứu). Đường vững nhưng hệ số chênh theo bối cảnh.",
 H6a=f"{QB(PM['eb']['OCB'])} · EB → OCB trực tiếp, gồm hai phân tích gộp về thương hiệu nội bộ → hành vi công dân với thương hiệu (Afshardoost et al., 2021; Chhibber et al., 2024). Hành vi công dân với thương hiệu là dạng OCB hướng vào thương hiệu, không trùng hẳn với OCB.",
 H6b=f"{QB(PM['eb']['UPB'])} · EB → UPB (Tran Huy et al., 2026, Việt Nam). Bằng chứng gián tiếp: các thực tiễn tổ chức tích cực khác như HPWS, CSR, hỗ trợ tổ chức cũng dẫn tới UPB ({P0(PM['posU'])} bài, xem nhóm D).",
 H7=f"EB → P-O fit → OCB: {P0(PM['m1']['OCB'])} bài, → UPB: {P0(PM['m1']['UPB'])} bài. Thẻ dưới đây gồm các chuỗi EB → P-O fit → đầu ra khác và các chuỗi tương tự với tiền tố khác (CSR, lãnh đạo) đi qua P-O fit tới OCB hoặc hành vi phi đạo đức.",
 H8=f"EB → OI → OCB: {P0(PM['m2']['OCB'])} bài, → UPB: {P0(PM['m2']['UPB'])} bài. Thẻ dưới đây gồm các chuỗi EB → OI → đầu ra khác và các chuỗi CSR, HRM, hỗ trợ tổ chức → OI → OCB hoặc UPB.",
 H9=f"Trọn chuỗi EB → P-O fit → OI → OCB: {P0(PM['full']['OCB'])} bài, → UPB: {P0(PM['full']['UPB'])} bài. {P0(PM['ser'])} bài có chuỗi fit → OI → đầu ra; chỉ Rai & Nandy (2021) và Bonkoski et al. (2026) có EB đứng trước, đều tới ý định ở lại. Đây là khoảng trống chính.",
 D=f"Căn cứ cho khung hai mặt. {P0(PM['both'])} bài đo cả OCB và UPB trong cùng mô hình, như Wang et al. (2022: lãnh đạo trao quyền → OCB và UPB). {P0(PM['posU'])} bài cho thấy thực tiễn tổ chức tích cực (HPWS, CSR, hỗ trợ tổ chức, HRM) có thể dẫn tới UPB; Story & Neves (2025) cho kết quả ngược lại.")
for l in FINL:
  if NN.get(l['k']): l['n']=NN[l['k']]
def chains(c):
  # every source -> ... -> sink path with at least one variable in between, in the paper's own model
  out={};inn=set()
  for a,b in c['e']: out.setdefault(a,[]).append(b);inn.add(b)
  res=[]
  def go(path):
    nx=[b for b in out.get(path[-1],[]) if b not in path]
    if not nx:
      if len(path)>=3: res.append(path)
      return
    for b in nx: go(path+[b])
  for r in [x for x in c['v'] if x in out and x not in inn]: go([r])
  # keep chains whose mediator is one of the locked model's mediators (P-O fit / value congruence, OI)
  res=[p for p in res if any(fam(c,x) in ('FIT','OI') for x in p[1:-1])]
  key=lambda p:(-sum(fam(c,x) in ('FIT','OI') for x in p[1:-1]),-(fam(c,p[-1]) in OUT),-(fam(c,p[0])=='EB'),-len(p))
  return sorted(res,key=key)[:3]
for c in cards:
  c['med']=chains(c)
  for k in ('ch','m1','m2','dual'): c.pop(k,None)
data=dict(cards=cards,lanes=LNS,pm=PM,nAll=len(cards),nEb=sum(1 for c in cards if not c['lib']),nLib=sum(1 for c in cards if c['lib']==1),nNew=sum(1 for c in cards if c['lib']==2),nB2=sum(1 for c in cards if c.get('b')==2),nB3=sum(1 for c in cards if c.get('b')==3),nB4=sum(1 for c in cards if c.get('b')==4),nB5=sum(1 for c in cards if c.get('b')==5),nB6=sum(1 for c in cards if c.get('b')==6),nB7=sum(1 for c in cards if c.get('b')==7),nB8=sum(1 for c in cards if c.get('b')==8),nB9=sum(1 for c in cards if c.get('b')==9),nB10=sum(1 for c in cards if c.get('b')==10),nB11=sum(1 for c in cards if c.get('b')==11),nB12=sum(1 for c in cards if c.get('b')==12),nMed=sum(1 for c in cards if c['med']),nOA=sum(1 for c in cards if c['oa']),nDr=sum(c['dr'] for c in cards),nCorpus=GAP['nCorpus'])
# Summary table as CSV (UTF-8 with BOM so Excel opens Vietnamese correctly), same order as the board's table tab.
import csv
_ord={l['k']:i for i,l in enumerate(FINL)};_aud={'nv':'Nhân viên','uv':'Ứng viên','dn':'Doanh nghiệp'}
def _model(c):
  g={}
  for a,b in c['e']: g.setdefault(a,[]).append(c['v'][b][0])
  t='; '.join(f"{c['v'][a][0]} → {', '.join(bs)}" for a,bs in g.items())
  if c['m']: t+='. Điều tiết: '+'; '.join(f"{c['v'][m[0]][0]} ({c['v'][m[1]][0]} → {c['v'][m[2]][0]})" for m in c['m'])
  return t
_rows=sorted(cards,key=lambda c:(_ord.get(c['A']['FIN'][2],99),-c['y'],c['cap']))
os.makedirs(os.path.join(D,'..','data'),exist_ok=True)
with open(os.path.join(D,'..','data','tong_hop_bai_board.csv'),'w',newline='',encoding='utf-8-sig') as f:
  w=csv.writer(f);w.writerow(['STT','Nhóm chính','Nghiên cứu','Năm','Tên bài','Tạp chí','Hạng','Mô hình kiểm định','Giả thuyết kiểm định','Giả thuyết làm căn cứ','Đối tượng','DOI','PDF mở','Có trong Drive nhóm'])
  for n,c in enumerate(_rows,1):
    d,su=c['A']['FIN'][0],[k for k in c['A']['FIN'][1] if k not in c['A']['FIN'][0]]
    w.writerow([n,c['A']['FIN'][2],re.sub(r', (\d{4}\w?)$',r' (\1)',c['cap']),c['y'],c.get('tt') or ('' if c['t'].startswith('Kết quả:') else c['t']),c['j'],c['Q'],_model(c),', '.join(d),', '.join(su),_aud.get(c['a'],''),'https://doi.org/'+c['doi'],c['oa'],'Có' if c['dr'] else ''])
out=open(os.path.join(D,'board.src.html')).read().replace('/*DATA*/',json.dumps(data,ensure_ascii=False,separators=(',',':')))
open(os.path.join(D,'..','board.html'),'w').write(out)
for l in FINL:
  k=l['k'];print(k,'direct',sum(1 for c in cards if k in c['A']['FIN'][0]),'support',sum(1 for c in cards if k in c['A']['FIN'][1]),'primary',sum(1 for c in cards if c['A']['FIN'][2]==k))
print({k:(len(v) if isinstance(v,list) else v) for k,v in PM.items()})
