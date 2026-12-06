# Batch 6 (3 papers, Q1/Q2): moderators for the OI-mediated model (moral identity, ethical climate) and the one
# serial test of EB -> P-O fit -> OI. Coded from OpenAlex abstracts/titles. q="t": abstract short or missing, check the figure.

X('Rai & Nandy',2021,'Employer brand to leverage employees’ intention to stay through sequential mediation model: evidence from Indian power sector','International Journal of Energy Sector Management','Q2*','10.1108/ijesm-10-2019-0024','nv',
 {'EB':('Employer brand','EB'),'POF':('Person–organization fit','FIT'),'OI':('Organizational identification','OI'),'ITS':('Intention to stay','RET')},
 'EB>POF POF>OI OI>ITS EB>ITS',s='eb',h='H1')
X('Johnson & Umphress',2019,'To help my supervisor: identification, moral identity, and unethical pro-supervisor behavior','Journal of Business Ethics','Q1','10.1007/s10551-018-3836-z','nv',
 {'SI':('Identification with supervisor','X'),'MI':('Moral identity','X'),'UPSB':('Unethical pro-supervisor behavior','UPB')},
 'SI>UPSB',['MI>SI>UPSB'],q='t',s='upb')
X('Zagenczyk et al.',2021,'Context and social exchange: perceived ethical climate strengthens the relationships between perceived organizational support and organizational identification and commitment','The International Journal of Human Resource Management','Q1','10.1080/09585192.2019.1706618','nv',
 {'POS':('Perceived organizational support','X'),'EC':('Perceived ethical climate','X'),'OI':('Organizational identification','OI'),'AC':('Affective commitment','COM')},
 'POS>OI POS>AC',['EC>POS>OI','EC>POS>AC'],q='t',s='oi')
