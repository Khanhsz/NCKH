# Batch 8 (Q1/Q2): deeper evidence for the locked serial model's paths.
# OI -> OCB (H3a), OI -> UPB (H3b), P-O fit -> OI (H2), fit -> OCB (K2), internal branding -> OCB (K3).
X('Sidorenkov, Borokhovski & Vorontsov',2022,'Associations of employees’ identification and citizenship behavior in organization: a systematic review and a meta-analysis','Management Review Quarterly','Q1','10.1007/s11301-022-00258-9','nv',
 {'OI':('Organizational identification (meta-analysis)','OI'),'OCB':('Organizational citizenship behavior','OCB')},
 'OI>OCB',q='t',s='oi')
X('Wu, Liu, Kwan & Lee',2016,'Why and when workplace ostracism inhibits organizational citizenship behaviors: an organizational identification perspective','Journal of Applied Psychology','Q1','10.1037/apl0000063','nv',
 {'WO':('Workplace ostracism','X'),'OI':('Organizational identification','OI'),'OCB':('Organizational citizenship behavior','OCB'),'PJM':('Perceived job mobility','X')},
 'WO>OI OI>OCB',['PJM>WO>OI'],s='oi')
X('Newman, Miao, Hofman & Zhu',2016,'The impact of socially responsible human resource management on employees’ organizational citizenship behaviour: the mediating role of organizational identification','The International Journal of Human Resource Management','Q1','10.1080/09585192.2015.1042895','nv',
 {'EOH':('Employee-oriented HRM (SR-HRM)','X'),'CFH':('General CSR facilitation HRM (SR-HRM)','X'),'OI':('Organizational identification','OI'),'OCB':('Organizational citizenship behaviour (supervisor-rated)','OCB')},
 'EOH>OI OI>OCB CFH>OCB',s='oi')
X('Teng, Lu, Huang & Fang',2019,'Ethical work climate, organizational identification, leader-member-exchange (LMX) and organizational citizenship behavior (OCB): a study of three star hotels in Taiwan','International Journal of Contemporary Hospitality Management','Q1','10.1108/ijchm-07-2018-0563','nv',
 {'EWC':('Ethical work climate','X'),'OI':('Organizational identification','OI'),'OCB':('Organizational citizenship behavior','OCB'),'LMX':('Leader–member exchange','LEAD')},
 'EWC>OI OI>OCB',['LMX>EWC>OI'],s='oi')
X('Tufan & Wendt',2019,'Organizational identification as a mediator for the effects of psychological contract breaches on organizational citizenship behavior: insights from the perspective of ethnic minority employees','European Management Journal','Q1','10.1016/j.emj.2019.07.001','nv',
 {'PCB':('Psychological contract breach','X'),'OI':('Organizational identification','OI'),'OCB':('Organizational citizenship behavior','OCB')},
 'PCB>OI OI>OCB',q='t',s='oi')
X('Zagenczyk & Powell',2022,'Social networks and citizenship behavior: the mediating effect of organizational identification','Human Resource Management','Q1','10.1002/hrm.22144','nv',
 {'AT':('Advice ties’ organizational identification (social network)','X'),'OI':('Organizational identification','OI'),'OCB':('Organizational citizenship behavior (similarity)','OCB')},
 'AT>OI OI>OCB',s='oi')
X('Marstand, Epitropaki, van Knippenberg & Martin',2020,'Leader and organizational identification and organizational citizenship behaviors: examining cross-lagged relationships and the moderating role of collective identity orientation','Human Relations','Q1','10.1177/0018726720938118','nv',
 {'LI':('Leader identification','X'),'OI':('Organizational identification','OI'),'OCBO':('OCB toward the organization (OCBO)','OCB'),'CIO':('Collective identity orientation','X')},
 'LI>OI OI>OCBO',['CIO>LI>OI'],s='oi')
X('Callea, Urbini & Chirumbolo',2016,'The mediating role of organizational identification in the relationship between qualitative job insecurity, OCB and job performance','Journal of Management Development','Q2','10.1108/jmd-10-2015-0143','nv',
 {'QJI':('Qualitative job insecurity','X'),'OI':('Organizational identification','OI'),'OCB':('Organizational citizenship behavior','OCB'),'JP':('Job performance','PERF')},
 'QJI>OI OI>OCB OI>JP',s='oi')
X('Cheema, Afsar & Javed',2019,'Employees’ corporate social responsibility perceptions and organizational citizenship behaviors for the environment: the mediating roles of organizational identification and environmental orientation fit','Corporate Social Responsibility and Environmental Management','Q1','10.1002/csr.1769','nv',
 {'CSR':('Perceived CSR','CSR'),'OI':('Organizational identification','OI'),'EOF':('Environmental orientation fit (P-O fit on values)','FIT'),'OCBE':('OCB for the environment','OCB')},
 'CSR>OI CSR>EOF OI>OCBE EOF>OCBE CSR>OCBE',s='pof')
X('Manzi, Gorli, Reverberi, Crapolicchio, Regalia & Valenzisi',2023,'What drives young workers? Person-organization fit-in identity motives: a mixed-method study','Journal of Community & Applied Social Psychology','Q2*','10.1002/casp.2730','nv',
 {'POF':('P-O fit in identity needs (efficacy)','FIT'),'OI':('Organizational identification','OI'),'ENG':('Work engagement','ENG'),'TI':('Intention to leave','RET')},
 'POF>OI OI>ENG OI>TI POF>ENG POF>TI',s='pof')
X('Liu, Du, Ling, Cheng & Chen',2026,'A meta-analysis of employee unethical pro-organisational behaviour based on identity and cognitive perspectives','International Journal of Psychology','Q2','10.1002/ijop.70188','nv',
 {'OAO':('Organisational attraction orientation (e.g. support, leadership, climate)','X'),'OSO':('Organisational stress orientation (e.g. pressure, insecurity)','X'),'OI':('Organisational identification','OI'),'MD':('Moral disengagement','X'),'UPB':('Unethical pro-organisational behaviour','UPB')},
 'OAO>OI OI>UPB OSO>MD MD>UPB',s='upb')
X('Buil, Martínez & Matute',2016,'From internal brand management to organizational citizenship behaviours: evidence from frontline employees in the hotel industry','Tourism Management','Q1','10.1016/j.tourman.2016.06.009','nv',
 {'IBM':('Internal brand management (brand training and communications)','EB'),'TFL':('Transformational leadership','LEAD'),'OI':('Organizational identification','OI'),'ENG':('Work engagement','ENG'),'OCBO':('OCB toward the organization','OCB'),'OCBH':('Helping customers and co-workers','OCB')},
 'IBM>OI TFL>OI TFL>ENG OI>OCBO ENG>OCBO ENG>OCBH',q='t',s='eb')
X('Du Preez, Bendixen & Abratt',2017,'The behavioral consequences of internal brand management among frontline employees','Journal of Product & Brand Management','Q1','10.1108/jpbm-09-2016-1325','nv',
 {'IBM':('Internal brand management','EB'),'JS':('Job satisfaction','JS'),'BC':('Brand commitment','COM'),'BCB':('Brand citizenship behavior (brand-directed OCB)','OCB'),'IS':('Intention to stay','RET')},
 'IBM>JS IBM>BC JS>BCB BC>BCB JS>IS BC>IS',q='t',s='eb')
X('Afshardoost, Eshaghi & Bowden',2021,'Internal brand management, brand understanding, employee brand commitment, and brand citizenship behavior: a meta-analysis','Journal of Strategic Marketing','Q1*','10.1080/0965254x.2021.2016896','nv',
 {'IBM':('Internal brand management (meta-analysis, 38 studies)','EB'),'BU':('Brand understanding','X'),'EBC':('Employee brand commitment','COM'),'BCB':('Brand citizenship behavior (brand-directed OCB)','OCB')},
 'IBM>EBC IBM>BCB BU>BCB',s='eb')
X('Chhibber, Chahal & Kaurav',2024,'Is brand commitment the missing link in the internal branding and brand citizenship behaviours relationship in services sector: a meta-analysis','Management Review Quarterly','Q1','10.1007/s11301-024-00408-1','nv',
 {'IB':('Internal branding (meta-analysis)','EB'),'BC':('Brand commitment','COM'),'BCB':('Brand citizenship behaviour (brand-directed OCB)','OCB')},
 'IB>BC BC>BCB IB>BCB',q='t',s='eb')
X('Nguyen, Lu, Hill & Conduit',2019,'The mediating role of brand knowledge on employees’ brand citizenship behaviour: does organizational tenure matter?','Australasian Marketing Journal','Q1','10.1016/j.ausmj.2019.04.003','nv',
 {'IB':('Internal branding','EB'),'BL':('Brand leadership','LEAD'),'BK':('Brand knowledge','X'),'BCB':('Brand citizenship behaviour (brand-directed OCB)','OCB'),'TEN':('Organizational tenure','X')},
 'IB>BK BL>BK BK>BCB',['TEN>IB>BK','TEN>BL>BK'],s='eb')
X('Tong & Kang',2025,'The effect of internal branding on brand citizenship behavior and service performance','Journal of Innovation and Entrepreneurship','Q1*','10.1186/s13731-025-00539-z','nv',
 {'ICO':('Internal customer orientation (internal branding)','EB'),'BI':('Brand identification','BRAND'),'BC':('Brand commitment','COM'),'BCB':('Brand citizenship behavior (brand-directed OCB)','OCB'),'SP':('Service performance','PERF')},
 'ICO>BI ICO>BC BI>BCB BC>BCB BCB>SP',s='eb')
