# 01/01/2027 (Pietro): volta os 50% do 1º mês nas páginas de fora, "oferta por tempo limitado, até 02/01" (23h59 de Brasília).
import re
R={'es':[('🎆 <b>OFERTA DE FIN DE AÑO</b>','⏳ <b>OFERTA POR TIEMPO LIMITADO</b>'),
('🎆 Hasta el 31 de diciembre: US$','⏳ Solo hasta el 2 de enero: US$'),
('Oferta de fin de año, hasta el 31 de diciembre','Oferta por tiempo limitado, hasta el 2 de enero'),
('🎆 Hasta el 31/12 · −50%','⏳ Hasta el 02/01 · −50%'),
('¿Cómo funciona la oferta de fin de año?','¿Cómo funciona la oferta por tiempo limitado?'),
('Vale hasta el 31 de diciembre.','Vale hasta el 2 de enero.')],
'en':[('🎆 <b>END-OF-YEAR OFFER</b>','⏳ <b>LIMITED-TIME OFFER</b>'),
('🎆 Until December 31: US$','⏳ Only until January 2: US$'),
('End-of-year offer, until December 31','Limited-time offer, until January 2'),
('🎆 Until Dec 31 · −50%','⏳ Until Jan 2 · −50%'),
('How does the end-of-year offer work?','How does the limited-time offer work?'),
('It is valid until December 31.','It is valid until January 2.')]}
for l,P in R.items():
    f=f'public/{l}/index.html';s=open(f,encoding='utf8').read()
    for a,b in P+[('"fim": "2027-01-01T02:59:59Z"','"fim": "2027-01-03T02:59:59Z"')]:
        assert s.count(a)==1,(l,a,s.count(a));s=s.replace(a,b)
    open(f,'w',encoding='utf8').write(s)
