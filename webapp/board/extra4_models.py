# Batch 4 (18 papers, Q1/Q2): targeted search for the paths of the proposed model that had few or no tests
# (fit -> identification bridge, fit -> OCB/CWB, routes into UPB, EB <-> value congruence). Coded from OpenAlex abstracts.
# Same X() format as extra_models.py (exec after extra3_models.py, appends to B). q="t": abstract short, check the figure.

# ---------------- bridge: fit -> organizational identification -> OCB / CWB ----------------
X('Pugliese et al.',2023,'Team identification more than organizational identification predicts counterproductive work behavior and organizational citizenship behavior and mediates influences of communication climate and perceived external prestige','Journal of Applied Social Psychology','Q1','10.1111/jasp.13017','nv',
 {'CC':('Communication climate','COMM'),'PEP':('Perceived external prestige','REP'),'TI':('Team identification','X'),'OI':('Organizational identification','OI'),'CWB':('Counterproductive work behavior','CWB'),'OCB':('Organizational citizenship behavior','OCB')},
 'CC>TI CC>OI PEP>TI PEP>OI TI>CWB TI>OCB OI>CWB OI>OCB',s='ocb')
X('Anaza',2015,'Relations of fit and organizational identification to employee-customer identification','Journal of Managerial Psychology','Q1','10.1108/jmp-12-2012-0389','nv',
 {'POF':('Person–organization fit','FIT'),'PJF':('Person–job fit','PJ'),'OI':('Organizational identification','OI'),'ECI':('Employee–customer identification','X')},
 'POF>OI PJF>OI POF>ECI PJF>ECI OI>ECI',q='t',s='pof')
X('Travaglianti et al.',2016,'Needs–supplies fit and behavioral outcomes: The mediating role of organizational identification','Journal of Management & Organization','Q2','10.1017/jmo.2016.21','nv',
 {'SNS':('Specific needs–supplies fit (12 work-related needs)','PJ'),'GNS':('Global needs–supplies fit','PJ'),'OI':('Organizational identification','OI'),'TP':('Task performance','PERF'),'OCB':('Organizational citizenship behaviors','OCB')},
 'SNS>GNS GNS>OI OI>TP OI>OCB',s='pjf')
X('Duarte & Mouro',2022,'Environmental Corporate Social Responsibility and Workplace Pro-Environmental Behaviors: Person-Organization Fit and Organizational Identification’s Sequential Mediation','International Journal of Environmental Research and Public Health','Q2*','10.3390/ijerph191610355','nv',
 {'ECSR':('Environmental CSR','CSR'),'POF':('Person–organization fit','FIT'),'OI':('Organizational identification','OI'),'PEB':('Workplace pro-environmental behaviors','X')},
 'ECSR>POF POF>OI OI>PEB ECSR>PEB',s='pof')
X('Malhotra et al.',2020,'Organisational justice, organisational identification and job involvement: the mediating role of psychological need satisfaction and the moderating role of person-organisation fit','The International Journal of Human Resource Management','Q1','10.1080/09585192.2020.1757737','nv',
 {'JUS':('Organisational justice (procedural, distributive, interactional)','X'),'PNS':('Psychological need satisfaction','X'),'OI':('Organisational identification','OI'),'JI':('Job involvement','ENG'),'POF':('Person–organisation fit','FIT')},
 'JUS>PNS PNS>OI PNS>JI',['POF>PNS>OI'],q='t',s='pof')
X('Mandalaki et al.',2019,'Identifying with How We Are, Fitting with What We Do: Personality and Dangerousness at Work as Moderators of Identification and Person–Organization Fit Effects',"Europe's Journal of Psychology",'Q2','10.5964/ejop.v15i2.1518','nv',
 {'OI':('Organizational identification','OI'),'POF':('Person–organization fit','FIT'),'JP':('Job performance','PERF'),'DNG':('Dangerousness at work','X'),'PER':('Personality','X')},
 'OI>JP POF>JP',['DNG>OI>JP','PER>POF>JP'],q='t',s='pof')
X('Helm et al.',2016,'Exploring the impact of employees’ self-concept, brand identification and brand pride on brand citizenship behaviors','European Journal of Marketing','Q1','10.1108/ejm-03-2014-0162','nv',
 {'ASC':('Brand congruity with actual self','FIT'),'ISC':('Brand congruity with ideal self','FIT'),'BI':('Brand identification','OI'),'BP':('Brand pride','X'),'BCB':('Brand citizenship behavior','OCB')},
 'ASC>BI ISC>BI ASC>BP ISC>BP BI>BCB BP>BCB',q='t',s='pof')
X('Straus et al.',2025,"Money or Charity: Is It Irrelevant What Employees Strive for as Long as They Fit the Organization's Values?",'Journal of Organizational Behavior','Q1','10.1002/job.2894','nv',
 {'IVC':('Intrinsic value congruence','FIT'),'EV':('Extrinsic values (individual and organizational)','X'),'ENG':('Work engagement','ENG'),'COM':('Organizational commitment','COM'),'OCB':('Organizational citizenship behavior','OCB'),'DEV':('Deviant behavior','CWB'),'EXH':('Emotional exhaustion','X')},
 'IVC>ENG IVC>COM IVC>OCB EV>DEV EV>EXH',q='t',s='pof')

# ---------------- EB <-> value congruence ----------------
X('Charbonnier-Voirin et al.',2016,'From value congruence to employer brand: Impact on organizational identification and word of mouth','Canadian Journal of Administrative Sciences','Q2','10.1002/cjas.1379','nv',
 {'VC':('Employee–organization values congruence','FIT'),'EB':('Internal employer brand','EB'),'OI':('Organizational identification','OI'),'WOM':('Positive word of mouth about the employer','X')},
 'VC>EB EB>OI EB>WOM',s='eb')

# ---------------- CWB: fit as moderator, P-J misfit ----------------
X('Erkutlu & Chafra',2018,'Despotic leadership and organizational deviance: The mediating role of organizational identification and the moderating role of value congruence','Journal of Strategy and Management','Q2','10.1108/jsma-04-2017-0029','nv',
 {'DL':('Despotic leadership','LEAD'),'OI':('Organizational identification','OI'),'OD':('Organizational deviance','CWB'),'VC':('Value congruence','FIT')},
 'DL>OI OI>OD DL>OD',['VC>DL>OD'],s='cwb')
X('Wang et al.',2025,'How perceived overqualification evokes dual deviant behaviors from optimal distinctiveness theory','Journal of Managerial Psychology','Q1','10.1108/jmp-01-2025-0016','nv',
 {'POQ':('Perceived overqualification (P-J misfit)','PJ'),'THR':('Thriving at work','X'),'ALI':('Work alienation','X'),'CDB':('Constructive deviance','X'),'DDB':('Destructive deviance','CWB'),'AMB':('Employee ambition','X')},
 'POQ>THR POQ>ALI THR>CDB ALI>DDB',['AMB>POQ>THR'],q='t',s='cwb')

# ---------------- UPB: attitude routes that fit could feed (JS, engagement, ownership, embeddedness) ----------------
X('Zhang',2018,'Workplace Spirituality and Unethical Pro-organizational Behavior: The Mediating Effect of Job Satisfaction','Journal of Business Ethics','Q1','10.1007/s10551-018-3966-3','nv',
 {'WS':('Workplace spirituality','MEAN'),'JS':('Job satisfaction','JS'),'UPB':('Unethical pro-organizational behavior','UPB')},
 'WS>JS JS>UPB WS>UPB',q='t',s='upb')
X('Dou et al.',2018,'Why and when does job satisfaction promote unethical pro‐organizational behaviours? Testing a moderated mediation model','International Journal of Psychology','Q2','10.1002/ijop.12528','nv',
 {'JS':('Job satisfaction','JS'),'BEL':('Belongingness','X'),'UPB':('Unethical pro-organizational behaviours','UPB'),'CEV':('Corporate ethical values','X')},
 'JS>BEL BEL>UPB JS>UPB',['CEV>BEL>UPB'],s='upb')
X('Ghosh',2017,'The direct and interactive effects of job insecurity and job embeddedness on unethical pro-organizational behavior: An empirical examination','Personnel Review','Q1','10.1108/pr-05-2015-0126','nv',
 {'JIN':('Job insecurity','X'),'JE':('Job embeddedness (fit, links, sacrifice)','JE'),'UPB':('Unethical pro-organizational behavior','UPB')},
 'JIN>UPB JE>UPB',['JE>JIN>UPB'],s='upb')
X('Fulmore et al.',2024,'Balancing commitment: Work engagement’s role in reducing unethical behavior','Journal of General Management','Q2','10.1177/03063070241286638','nv',
 {'COM':('Organizational commitment','COM'),'ENG':('Work engagement','ENG'),'UPB':('Unethical pro-organizational behavior','UPB')},
 'COM>ENG ENG>UPB COM>UPB',s='upb')
X('Xu & Lv',2018,'HPWS and unethical pro-organizational behavior: a moderated mediation model','Journal of Managerial Psychology','Q1','10.1108/jmp-12-2017-0457','nv',
 {'HPWS':('High-performance work systems','HRM'),'PO':('Psychological ownership','X'),'UPB':('Unethical pro-organizational behavior','UPB'),'MID':('Moral identity','X')},
 'HPWS>PO PO>UPB HPWS>UPB',['MID>PO>UPB'],s='upb')
X('Yu et al.',2026,'A tale of two theories over time: ethical leadership and UPB','Asia Pacific Journal of Management','Q1','10.1007/s10490-026-10183-0','nv',
 {'EL':('Ethical leadership','LEAD'),'MD':('Moral disengagement','X'),'JS':('Job satisfaction','JS'),'UPB':('Unethical pro-organizational behavior','UPB')},
 'EL>MD EL>JS MD>UPB JS>UPB',s='upb')
X('Howard & Kasprzyk',2024,'Integrating modern research on social courage via psychological contract theory: direct and interactive effects of work engagement and moral disengagement','Journal of Organizational Effectiveness: People and Performance','Q2','10.1108/joepp-06-2023-0254','nv',
 {'ENG':('Work engagement','ENG'),'MD':('Moral disengagement','X'),'SC':('Social courage','X'),'UPB':('Unethical pro-organizational behavior','UPB')},
 'ENG>SC ENG>UPB MD>UPB',['MD>ENG>UPB'],q='t',s='upb')
