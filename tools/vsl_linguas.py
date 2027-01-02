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
 h1='Cierra más presupuestos <em>mostrando</em>, no solo hablando',sub='Manda presupuestos profesionales en 3D por WhatsApp a tu cliente en minutos, directo desde el celular.',som='🔊 <b>Activa el sonido</b> y mira hasta el final',cd='<b>50% de descuento</b> en tu primer mes',cf='termina en'),
'en':dict(ab='6b3880d757532d2e302ce23b',px='1518957250123816',lang='en',bt='3:48 no 1x e 2:32 no 1,5x',
 tit='Vidraceiro Pro · The tool for glass shop owners',desc='3D project, professional quotes on WhatsApp and cutting plan. Made for glass and aluminum frame pros.',
 ogd='Show the project in 3D and send the quote on WhatsApp in minutes, right from your phone.',
 h1='Close more quotes by <em>showing</em>, not just telling',sub='Send professional 3D quotes to your client on WhatsApp in minutes, right from your phone.',som='🔊 <b>Turn on the sound</b> and watch until the end',cd='<b>50% off</b> your first month',cf='ends in')}
# Cronômetro da oferta (02/01): aparece junto com o botão do VTurb, na hora em que ele ficar visível, e some quando a oferta acaba.
# A data final vem da página de vendas ("fim"). Mudou a data lá? Rode este script de novo.
CSS=""".cron{display:none;max-width:400px;margin:14px auto 0;padding:13px 14px;border-radius:14px;background:linear-gradient(90deg,#8f1226,#c92540);color:#fff;text-align:center;font-size:15px;line-height:1.35}
.cron.on{display:block;animation:cron .45s ease-out}@keyframes cron{from{opacity:0;transform:translateY(10px)}}
.cron b{color:#ffe08a}.cron .r{display:flex;justify-content:center;align-items:center;gap:6px;margin-top:8px;font-size:13.5px}
.cron .r span{background:rgba(0,0,0,.32);border-radius:7px;padding:6px 8px;font:700 17px/1 ui-monospace,Menlo,Consolas,monospace}
"""
JS="""<script>
/* Cronômetro da oferta: aparece quando o botão do VTurb aparece */
(function(){
 var fim=new Date('%s').getTime(),c=document.getElementById('cron'),s=c.querySelectorAll('.r span'),on=false;
 function z(n){return (n<10?'0':'')+n;}
 function t(){
  var r=fim-Date.now();if(r<=0){c.classList.remove('on');return clearInterval(i);}
  if(!on){on=[].some.call(document.querySelectorAll('.smartplayer-anchor-button'),function(a){return a.offsetHeight>0;});if(on)c.classList.add('on');}
  s[0].textContent=z(Math.floor(r/36e5))+'h';s[1].textContent=z(Math.floor(r/6e4)%%60)+'m';s[2].textContent=z(Math.floor(r/1e3)%%60)+'s';
 }
 var i=setInterval(t,500);t();
})();
</script>
"""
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
    FIM=re.search(r'"fim": "([^"]+)"',(R/L/'index.html').read_text()).group(1)
    h=sub(h,'</style>',CSS+'</style>')
    h=sub(h,r'<p class="som">',f'<div class="cron" id="cron">⏳ {t["cd"]}<div class="r">{t["cf"]} <span>00h</span><span>00m</span><span>00s</span></div></div>\n <p class="som">')
    h=sub(h,'</body>',JS%FIM+'</body>')
    d=R/L/'vsl';d.mkdir(parents=True,exist_ok=True);(d/'index.html').write_text(h)
    # pagina de vendas: quem vem da VSL cai direto na oferta
    p=R/L/'index.html';s=p.read_text()
    if 'vem-da-vsl' not in s:
        s=s.replace("/* aparecer ao rolar */","/* vem-da-vsl: quem clica no botão da VSL cai direto na oferta */\n if (qs.get('funil') === 'vsl') { L.sck = 'vsl-' + L.lang; const vai = () => { const o = document.getElementById('oferta'); if (o) o.scrollIntoView({block:'start'}); }; vai(); addEventListener('load', () => setTimeout(vai, 60)); }\n /* aparecer ao rolar */",1)
        assert 'vem-da-vsl' in s;p.write_text(s)
