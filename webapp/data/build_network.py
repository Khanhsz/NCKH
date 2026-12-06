import re,json
exec(open('eb_122_models.py').read())
R=[ # (family, regex) order matters
('PJ',r'person.job fit'),('FIT',r'person.organi[sz]ation fit|value congruence|personality.brand fit|brand attributes congruence|^P-O'),
('EB',r'employer brand|employer branding|employee value proposition|signalled evp|internal branding|internal employer|^eb |employer of choice|creativity & innovation value|economic value|employment experience|rankings|innovation-oriented|employer image|ideal employer branding'),
('CSR',r'csr|social responsib|sustainab|pollution|ethics$|sustainable development'),('GHRM',r'green|environmental'),
('LEAD',r'leadership'),('HRM',r'hrm|hr flex|talent management|tm practices|human resource|work.life|pay level|learning|university partnership|employee-centered|family support|internal marketing|antecedent factors|organisational culture|organizational culture|organisational support|^ai$|perceived ai'),
('DIG',r'social media|linkedin|online|review|content|word-of-mouth recommendation|informativeness|social presence|job ad|wom recommendation|impression management|responses to|responsiveness|page'),
('COMM',r'communication'),
('PC',r'psychological contract|trust|organizational support|^pos|caring'),
('REP',r'reputation|image|brand perception|prestige|brand personality|authenticity'),
('OI',r'identification|pride|social identity|psychological ownership|organization-related sacrifice|organizational identification'),
('JS',r'satisfaction|job satisfaction'),('MEAN',r'well-being|meaning|motivation|affect'),('JE',r'embeddedness'),('CRAFT',r'crafting'),
('ENG',r'engagement'),('COM',r'commitment|loyalty'),
('RET',r'retention|turnover|intention to stay|intent|loyalty|stay'),
('ADV',r'advocacy|voice|recommend|word.of.mouth|wom'),('BRAND',r'brand citizenship|brand supporting|brand equity|patronage|brand commitment|customer-centric|service recovery|citizenship behaviors'),
('OCB',r'citizenship|ocb'),('UPB',r'unethical'),('CWB',r'counterproductive|deviance'),
('PERF',r'performance|creativity'),('INNO',r'innovative work|innovation behaviour|innovative'),
('FIRM',r'financial|firm performance|company performance|business performance|organizational performance|recruitment efficiency|intellectual capital|hrm outcomes|outcomes'),
('APPLY',r'apply|application|job pursuit|attractiveness|attraction|interest|prehire|job seekers|choice'),
]
def fam(name):
  n=name.lower()
  for f,rx in R:
    if re.search(rx,n): return f
  return None
OV={'Employee recommendation (employer of choice)':'ADV','Employer brand identification':'OI','Ideal employer branding deviation':'OTH','Employer image':'REP','Employer image / impression':'REP','Intention to apply':'APPLY','Intention to apply for a job vacancy':'APPLY','Job application intention':'APPLY','Intention to recommend':'ADV','Intention to recommend employment':'ADV','Business performance':'FIRM','Company performance results':'FIRM','Financial performance':'FIRM','Firm performance':'FIRM','Organizational performance':'FIRM','Employee creativity':'INNO','Brand commitment':'BRAND','Affective commitment':'COM','Online brand citizenship behaviour':'BRAND','Prehire outcomes':'APPLY','Positive affective climate':'MEAN','Organizational safety climate':'PRE','Career development':'OTH','Brand individuality':'REP','Perceived HR strength':'HRM','Brand awareness':'OI','Internal brand knowledge dissemination':'EB','Internal brand knowledge':'EB','Employer brand perception':'EB','HR outcomes (attraction / retention)':'RET','Employer of choice':'APPLY','Employer of choice (Gen Z attraction)':'APPLY'}
TYPE={**{k:'a' for k in 'CSR GHRM LEAD HRM DIG PRE'.split()},'EB':'e',**{k:'m' for k in 'FIT PJ REP PC OI JS MEAN JE CRAFT ENG COMM COM OTH'.split()},**{k:'o' for k in 'RET ADV BRAND OCB PERF INNO UPB CWB APPLY FIRM'.split()}}
src=open('../index.html').read()
m=re.search(r'^const LIT=(\[.*\]);(\nconst MOD=.*;)?$',src,re.M);LIT=json.loads(m.group(1))
out={}
for p in LIT:
  md=M[p[0]];F={}
  for c,n in md['v'].items(): F[c]=OV.get(n) or fam(n) or 'OTH'
  for a,b in md['e']:
    if F[a]=='EB' and TYPE[F[b]]=='a': F[b]='OTH'
  for a,b in md['e']:
    if F[b]=='EB' and TYPE[F[a]] in 'mo': F[a]='PRE'
  fe=[]
  for a,b in md['e']:
    e=F[a]+'>'+F[b]
    if F[a]!=F[b] and e not in fe: fe.append(e)
  p[13]=fe
  out[p[0]]={'v':{c:[n,F[c]] for c,n in md['v'].items()},'e':md['e'],'m':md['m'],'q':md['q']}
# Al-Romeedy hypothesis labels from the paper's Figure 1
out['W4401820252']['h']={'EB>PJF':'H1','EB>EP':'H2','PJF>EP':'H3','EB>WE':'H5','WE>EP':'H6','EB>IC':'H8','IC>EP':'H9','PJF>WE':'H11'}
new='const LIT='+json.dumps(LIT,ensure_ascii=False,separators=(',',':'))+';\nconst MOD='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';'
src=src[:m.start()]+new+src[m.end():]
open('../index.html','w').write(src)
from collections import Counter
C=Counter(e for p in LIT for e in p[13])
print(len(C)); print(C.most_common(25))
for e in ['EB>FIT','EB>PJ','FIT>OCB','FIT>UPB','FIT>CWB','PJ>PERF','EB>UPB','EB>OCB','EB>PERF']: print(e,C.get(e,0),[p[2] for p in LIT if e in p[13]][:6])
print('fams used',sorted({f for p in LIT for e in p[13] for f in e.split('>')}))
