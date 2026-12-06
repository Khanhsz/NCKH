# Batch 5 (4 papers, Q1/Q2): foundations for organizational identification (OI) as a mediator after P-O fit
# (serial EB -> P-O fit -> OI -> behavior) and for EB/identity -> OI. Coded from OpenAlex abstracts.
# Same X() format as extra_models.py (exec after extra4_models.py, appends to B). q="t": abstract short, check the figure.

X('Cable & DeRue',2002,'The convergent and discriminant validity of subjective fit perceptions','Journal of Applied Psychology','Q1','10.1037/0021-9010.87.5.875','nv',
 {'POF':('Person–organization fit perceptions','FIT'),'NSF':('Needs–supplies fit perceptions','PJ'),'OI':('Organizational identification','OI'),'OCB':('Citizenship behaviors','OCB'),'TD':('Turnover decisions','RET'),'JS':('Job satisfaction','JS'),'OC':('Occupational commitment','COM')},
 'POF>OI POF>OCB POF>TD NSF>JS NSF>OC',q='t',s='pof')
X('Edwards & Cable',2009,'The value of value congruence','Journal of Applied Psychology','Q1','10.1037/a0014891','nv',
 {'VC':('Value congruence (person–organization)','FIT'),'CM':('Communication','COMM'),'PR':('Predictability','X'),'IA':('Interpersonal attraction','X'),'TR':('Trust','X'),'JS':('Job satisfaction','JS'),'OI':('Organizational identification','OI'),'ITS':('Intent to stay','RET')},
 'VC>CM VC>PR VC>IA VC>TR CM>JS CM>OI IA>OI TR>JS TR>OI TR>ITS VC>OI VC>JS',q='t',s='pof')
X('Demir, Demir & Nield',2014,'The relationships between person-organization fit, organizational identification and work outcomes','Journal of Business Economics and Management','Q2','10.3846/16111699.2013.785975','nv',
 {'POF':('Person–organization fit','FIT'),'OI':('Organizational identification','OI'),'PERF':('Employee performance','PERF'),'PD':('Production deviance','CWB'),'ITR':('Intention to remain','RET')},
 'POF>OI POF>PERF POF>PD POF>ITR OI>PERF OI>PD OI>ITR',s='pof')
X('Lievens, Van Hoye & Anseel',2007,'Organizational identity and employer image: towards a unifying framework','British Journal of Management','Q1','10.1111/j.1467-8551.2007.00525.x','nv',
 {'II':('Instrumental employer image (applicants)','EB'),'SI':('Symbolic employer image (applicants)','EB'),'AT':('Attraction to the organization (applicants)','APPLY'),'SID':('Symbolic perceived identity (employees)','EB'),'CEI':('Construed external image','REP'),'OI':('Organizational identification (employees)','OI')},
 'II>AT SI>AT SID>OI CEI>OI',s='eb')
