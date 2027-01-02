# Gera as paginas de VSL em espanhol e ingles a partir da /vsl (02/01/2027)
import re,pathlib
R=pathlib.Path(__file__).resolve().parents[1]/'public'
pt=(R/'vsl/index.html').read_text()
# preload de um video antigo: sai (o teste A/B sorteia o video)
pt=re.sub(r'<link rel="preload" href="https://cdn\.converteai\.net/[^"]+main\.m3u8" as="fetch">\n','',pt)
pt=re.sub(r'05/12/2026: teste A/B .*?-->','02/01/2027: teste A/B 1x x 1,5x com a VSL nova (botão em 3:43 no 1x e 2:29 no 1,5x). -->',pt,flags=re.S)
(R/'vsl/index.html').write_text(pt)
AB='6b148d3f8fc89026fa57076b'
T={
'es':dict(ab='6b3880a80e5c2fac86ed8b51',px='1743506230522709',lang='es',bt='4:09 no 1x e 2:46 no 1,5x',
 tit='Vidraceiro Pro · La herramienta del dueño de la vidriería',desc='Proyecto en 3D, presupuesto profesional por WhatsApp y plan de corte. Hecho para quien trabaja con vidrio y carpintería de aluminio.',
 ogd='Muestra el proyecto en 3D y manda el presupuesto por WhatsApp en minutos, desde el celular.',
 h1='Cierra más presupuestos <em>mostrando</em>, no solo hablando',sub='Manda presupuestos profesionales en 3D por WhatsApp a tu cliente en minutos, directo desde el celular.',som='🔊 <b>Activa el sonido</b> y mira hasta el final'),
'en':dict(ab='6b3880d757532d2e302ce23b',px='1518957250123816',lang='en',bt='3:48 no 1x e 2:32 no 1,5x',
 tit='Vidraceiro Pro · The tool for glass shop owners',desc='3D project, professional quotes on WhatsApp and cutting plan. Made for glass and aluminum frame pros.',
 ogd='Show the project in 3D and send the quote on WhatsApp in minutes, right from your phone.',
 h1='Close more quotes by <em>showing</em>, not just telling',sub='Send professional 3D quotes to your client on WhatsApp in minutes, right from your phone.',som='🔊 <b>Turn on the sound</b> and watch until the end')}
def sub(h,a,b,n=1):
    k=re.subn(a,lambda m:b,h,flags=re.S); assert k[1]>=n,(a,k[1]); return k[0]
for L,t in T.items():
    h=pt
    h=sub(h,'<html lang="pt-BR">',f'<html lang="{t["lang"]}">')
    h=sub(h,r'<title>.*?</title>',f'<title>{t["tit"]}</title>')
    h=sub(h,r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{t["desc"]}">')
    h=sub(h,r'<meta property="og:title" content="[^"]*">',f'<meta property="og:title" content="{t["tit"]}">')
    h=sub(h,r'<meta property="og:description" content="[^"]*">',f'<meta property="og:description" content="{t["ogd"]}">')
    h=sub(h,r'data-pixels="\d+"',f'data-pixels="{t["px"]}" data-moeda="USD"')
    h=sub(h,AB,t['ab'],3)
    h=sub(h,r'<h1>.*?</h1>',f'<h1>{t["h1"]}</h1>')
    h=sub(h,r'<p class="sub">.*?</p>',f'<p class="sub">{t["sub"]}</p>')
    h=sub(h,r'<p class="som">.*?</p>',f'<p class="som">{t["som"]}</p>')
    h=h.replace('botão em 3:43 no 1x e 2:29 no 1,5x',f'botão em {t["bt"]}')
    d=R/L/'vsl';d.mkdir(parents=True,exist_ok=True);(d/'index.html').write_text(h)
    # pagina de vendas: quem vem da VSL cai direto na oferta
    p=R/L/'index.html';s=p.read_text()
    if 'vem-da-vsl' not in s:
        s=s.replace("/* aparecer ao rolar */","/* vem-da-vsl: quem clica no botão da VSL cai direto na oferta */\n if (qs.get('funil') === 'vsl') { L.sck = 'vsl-' + L.lang; const vai = () => { const o = document.getElementById('oferta'); if (o) o.scrollIntoView({block:'start'}); }; vai(); addEventListener('load', () => setTimeout(vai, 60)); }\n /* aparecer ao rolar */",1)
        assert 'vem-da-vsl' in s;p.write_text(s)
