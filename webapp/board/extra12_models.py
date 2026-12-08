# Batch 12 (Dec 2026): papers that TEST MEDIATION between variables of the locked model
# (via P-O fit / value congruence, via organizational identification, serial chains), not single paths only.
# Quartiles carry '*' when they still need checking on scimagojr.com.

# ---- mediation via P-O fit / value congruence (H7 and analogues) ----
X('Hu, Ma & Kim',2018,'Examining effects of internal branding on hospitality student interns’ brand-supportive behaviors: the role of value congruence','Journal of Hospitality & Tourism Education','Q2*','10.1080/10963758.2018.1438903','nv',
 {'IB':('Internal branding','EB'),'VC':('Value congruence (mediator)','FIT'),'IW':('Intention to work for the brand','RET'),'WOM':('Positive word of mouth','X'),'BSP':('Brand-supportive participation','X')},
 'IB>VC VC>IW VC>WOM IB>BSP IB>IW IB>WOM',s='pof')
X('Ruiz-Palomino & Martínez-Cañas',2013,'Ethical culture, ethical intent, and organizational citizenship behavior: the moderating and mediating role of person–organization fit','Journal of Business Ethics','Q1','10.1007/s10551-013-1650-1','nv',
 {'EC':('Ethical culture','X'),'POF':('Person–organization fit (mediator)','FIT'),'OCB':('Organizational citizenship behavior','OCB')},
 'EC>POF POF>OCB EC>OCB',q='t',s='pof')
X('Aubouin-Bonnaventure, Chevalier, Coillot, Lahiani & Fouquereau',2022,'Effects of virtuous organizational practices on citizenship behaviors and intention to stay: the mediating role of person–organization fit (in French)','Psychologie du Travail et des Organisations','Q3*','10.1016/j.pto.2022.05.001','nv',
 {'VOP':('Virtuous organizational practices','HRM'),'POF':('Person–organization fit (mediator)','FIT'),'OCB':('Organizational citizenship behavior','OCB'),'ITS':('Intention to stay','RET')},
 'VOP>POF POF>OCB POF>ITS',q='t',s='pof')
X('Afsar & Badir',2016,'Person–organization fit, perceived organizational support, and organizational citizenship behavior: the role of job embeddedness','Journal of Human Resources in Hospitality & Tourism','Q2*','10.1080/15332845.2016.1147936','nv',
 {'POF':('Person–organization fit','FIT'),'POS':('Perceived organizational support (mediator)','PC'),'OCB':('Organizational citizenship behavior','OCB'),'JE':('Job embeddedness (moderator)','X')},
 'POF>POS POS>OCB POF>OCB',['JE>POF>OCB','JE>POS>OCB'],s='pof')
X('Farzaneh, Dehghanpour Farashah & Kazemi',2014,'The impact of person–job fit and person–organization fit on OCB: the mediating and moderating effects of organizational commitment and psychological empowerment','Personnel Review','Q2*','10.1108/pr-07-2013-0118','nv',
 {'PJF':('Person–job fit','PJ'),'POF':('Person–organization fit','FIT'),'OC':('Organizational commitment (mediator)','COM'),'OCB':('Organizational citizenship behavior','OCB'),'PE':('Psychological empowerment (moderator)','X')},
 'PJF>OC POF>OC OC>OCB',['PE>OC>OCB'],s='pof')
X('Oo, Jung & Park',2018,'Psychological factors linking perceived CSR to OCB: the role of organizational pride, collectivism, and person–organization fit','Sustainability','Q2*','10.3390/su10072481','nv',
 {'CSR':('Perceived CSR','CSR'),'PR':('Organizational pride (mediator)','X'),'OCB':('Organizational citizenship behavior','OCB'),'COL':('Collectivism (moderator)','X'),'POF':('Person–organization fit (moderator)','FIT')},
 'CSR>PR PR>OCB',['COL>CSR>PR','POF>PR>OCB'],s='pof')

# ---- mediation via organizational identification (H8 and analogues) ----
X('Aman Ullah, Aziz & Ibrahim',2025,'New insights on employee retention through employer branding: a multiple (serial) mediation study of job satisfaction, organisational identification and loyalty (doctors, Pakistan)','International Journal of Business Excellence','Q3*','10.1504/ijbex.2025.149879','nv',
 {'EB':('Employer branding','EB'),'JS':('Job satisfaction','JS'),'OI':('Organizational identification','OI'),'LOY':('Employee loyalty','COM'),'RET':('Employee retention','RET')},
 'EB>JS JS>OI OI>LOY LOY>RET EB>RET',s='oi')
X('Zhao, Wu, Chen & Zhou',2020,'The influence of corporate social responsibility on incumbent employees: a meta-analytic investigation of the mediating and moderating mechanisms','Journal of Management','Q1','10.1177/0149206320946108','nv',
 {'CSR':('Perceived CSR','CSR'),'OJ':('Organizational justice','X'),'TR':('Organizational trust','X'),'OI':('Organizational identification (strongest mediator for OCB)','OI'),'OCB':('Organizational citizenship behavior','OCB'),'TI':('Turnover intention','RET')},
 'CSR>OJ CSR>TR CSR>OI OJ>OCB TR>OCB OI>OCB OI>TI',s='oi')
X('He, Zhang & Morrison',2019,'The impacts of corporate social responsibility on organization citizenship behavior and task performance in hospitality: a sequential mediation model','International Journal of Contemporary Hospitality Management','Q1','10.1108/ijchm-05-2018-0378','nv',
 {'CSR':('Perceived CSR','CSR'),'OI':('Organizational identification','OI'),'OCB':('Organizational citizenship behavior','OCB'),'TP':('Task performance','PERF')},
 'CSR>OI OI>OCB OCB>TP',s='oi')
X('Jones',2010,'Does serving the community also serve the company? Organizational identification and social exchange explain employee responses to a volunteerism programme','Journal of Occupational and Organizational Psychology','Q1','10.1348/096317909x477495','nv',
 {'VPA':('Attitudes toward the corporate volunteerism programme','CSR'),'OI':('Organizational identification','OI'),'ITS':('Intention to stay','RET'),'OCB':('Organizational citizenship behavior','OCB'),'EI':('Exchange ideology (moderator)','X')},
 'VPA>OI OI>ITS VPA>OCB',['EI>VPA>OCB'],s='oi')
X('van Dick, Crawshaw, Karpf, Schuh & Zhang',2019,'Identity, importance, and their roles in how corporate social responsibility affects workplace attitudes and behavior','Journal of Business and Psychology','Q1','10.1007/s10869-019-09619-w','nv',
 {'CSR':('Perceived CSR','CSR'),'OI':('Organizational identification (mediator)','OI'),'ENG':('Work engagement','ENG'),'OCB':('Organizational citizenship behavior','OCB'),'IMP':('Personal importance of CSR (moderator)','X')},
 'CSR>OI OI>ENG OI>OCB',['IMP>CSR>OI'],q='t',s='oi')
X('Li & Chen',2023,'The impact of employee-perceived CSR on organizational citizenship behavior: evidence from China','Asia Pacific Management Review','Q1*','10.1016/j.apmrv.2023.02.003','nv',
 {'CA':('Perceived CSR altruism','CSR'),'CE':('Perceived CSR execution','CSR'),'CP':('Perceived CSR participation','CSR'),'OI':('Organizational identification (partial mediator)','OI'),'OCB':('Organizational citizenship behavior','OCB'),'POS':('Perceived organizational support (moderator)','PC')},
 'CA>OI CE>OI CP>OI OI>OCB CA>OCB CE>OCB CP>OCB',['POS>OI>OCB'],s='oi')
X('Freire, Gonçalves & Carvalho',2022,'Corporate social responsibility: the impact of employees’ perceptions on organizational citizenship behavior through organizational identification','Administrative Sciences','Q2*','10.3390/admsci12030120','nv',
 {'CSR':('Perceived CSR','CSR'),'OI':('Organizational identification (mediator)','OI'),'OCB':('Organizational citizenship behavior','OCB')},
 'CSR>OI OI>OCB CSR>OCB',s='oi')
X('Hameli & Yaşlıoğlu',2025,'Corporate social responsibility in a developing country context: employees’ organizational identification and organizational citizenship behavior','Journal of Accounting & Organizational Change','Q2*','10.1108/jaoc-05-2024-0142','nv',
 {'CSR':('Perceived CSR','CSR'),'OI':('Organizational identification (full mediator)','OI'),'OCB':('Organizational citizenship behavior','OCB')},
 'CSR>OI OI>OCB CSR>OCB',s='oi')
X('Freire & Pieta',2022,'The impact of green human resource management on organizational citizenship behaviors: the mediating role of organizational identification and job satisfaction','Sustainability','Q2*','10.3390/su14137557','nv',
 {'GHRM':('Green HRM','HRM'),'OI':('Organizational identification','OI'),'JS':('Job satisfaction','JS'),'OCB':('Organizational citizenship behavior','OCB')},
 'GHRM>OI GHRM>JS OI>OCB JS>OCB',s='oi')
X('Çek & Eyüpoğlu',2019,'Does teachers’ perceived corporate social responsibility lead to organisational citizenship behaviour? The mediating roles of job satisfaction and organisational identification','South African Journal of Business Management','Q3*','10.4102/sajbm.v50i1.1481','nv',
 {'CSR':('Perceived CSR','CSR'),'JS':('Job satisfaction','JS'),'OI':('Organizational identification','OI'),'OCB':('Organizational citizenship behavior','OCB')},
 'CSR>JS JS>OCB CSR>OI OI>OCB',s='oi')
X('El-Kassar, Yunis & El-Khalil',2017,'The mediating effects of employee–company identification on the relationship between ethics, corporate social responsibility, and organizational citizenship behavior','Journal of Promotion Management','Q2*','10.1080/10496491.2017.1294872','nv',
 {'ETH':('Corporate ethics','X'),'CSR':('Perceived CSR','CSR'),'ECI':('Employee–company identification (mediator)','OI'),'OCB':('Organizational citizenship behavior','OCB')},
 'ETH>ECI CSR>ECI ECI>OCB',q='t',s='oi')
X('Demir',2015,'The effect of organizational justice and perceived organizational support on organizational citizenship behaviors: the mediating role of organizational identification (preschool teachers, Turkey)','Eurasian Journal of Educational Research','Q2*','10.14689/ejer.2015.60.8','nv',
 {'OJ':('Organizational justice','X'),'POS':('Perceived organizational support','PC'),'OI':('Organizational identification (mediator)','OI'),'OCB':('Organizational citizenship behavior','OCB')},
 'OJ>OI POS>OI OI>OCB',s='oi')
X('Cho & Treadway',2010,'Organizational identification and perceived organizational support as mediators of the procedural justice–citizenship behaviour relationship: a cross-cultural constructive replication','European Journal of Work and Organizational Psychology','Q1','10.1080/1359432x.2010.487363','nv',
 {'PJU':('Procedural justice','X'),'OI':('Organizational identification (mediator)','OI'),'POS':('Perceived organizational support (mediation n.s.)','PC'),'OCB':('Organizational citizenship behavior','OCB')},
 'PJU>OI OI>OCB PJU>POS POS>OCB',s='oi')
X('Kalshoven, van Dijk & Boon',2016,'Why and when does ethical leadership evoke unethical follower behavior?','Journal of Managerial Psychology','Q2*','10.1108/jmp-10-2014-0314','nv',
 {'EL':('Ethical leadership','LEAD'),'OI':('Organizational identification (mediator)','OI'),'UPB':('Unethical pro-organizational behavior','UPB'),'JA':('Job autonomy (moderator)','X')},
 'EL>OI OI>UPB EL>UPB',['JA>EL>OI'],s='upb')
X('Koçak',2022,'Leader–member exchange and unethical pro-organizational behavior: a moderated mediation model (organizational identification, employee unethical tolerance)','Ekonomski vjesnik','Q3*','10.51680/ev.35.2.6','nv',
 {'LMX':('Leader–member exchange','LEAD'),'OI':('Organizational identification (mediator)','OI'),'UPB':('Unethical pro-organizational behavior','UPB'),'EUT':('Employee unethical tolerance (moderator)','X')},
 'LMX>OI OI>UPB',['EUT>OI>UPB'],s='upb')
