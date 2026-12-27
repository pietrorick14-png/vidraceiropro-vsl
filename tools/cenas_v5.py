# 27/12: páginas com projetos novos em movimento (media/v5) e vídeos com só largura e altura. python3 tools/cenas_v5.py
import re,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','public')
G=[(19,'Box de canto','Corner shower','Mampara en esquina'),(17,'Box de abrir','Hinged shower','Mampara batiente'),(5,'Box de correr','Sliding shower','Mampara corrediza'),
(56,'Janela com persiana','Window with blinds','Ventana con persiana'),(61,'Janela em U','U-shaped window','Ventana en U'),(63,'Janela de abrir','Casement window','Ventana batiente'),
(41,'Porta pivotante','Pivot door','Puerta pivotante'),(47,'Porta camarão','Bifold door','Puerta plegable'),(45,'Porta de vidro canelado','Fluted glass door','Puerta de vidrio acanalado'),
(83,'Guarda-corpo de vidro','Glass railing','Baranda de vidrio'),(80,'Guarda-corpo de escada','Stair railing','Baranda de escalera'),(81,'Cerca de piscina','Pool fence','Cerco de piscina'),
(73,'Fechamento de sacada','Balcony enclosure','Cierre de balcón'),(91,'Fachada de loja','Storefront','Fachada de local'),(95,'Pergolado','Pergola','Pérgola'),
(85,'Espelho com LED','LED mirror','Espejo con LED'),(97,'Divisória de vidro','Glass partition','División de vidrio')]
S=[27,54,24,49,86,60,52,8,96,65,70,89,112,36,64,99,77,98]
CSS='''<style id="v5">.strip img{width:150px;height:188px}.gal figure{aspect-ratio:4/5}.gal video{width:100%;height:100%;object-fit:cover;display:block}.gal .more{aspect-ratio:4/5}@media (max-width:900px){.strip img{width:112px;height:140px}}</style>
'''
JS='''<script id="v5g">
/* galeria 3D: no máximo alguns vídeos tocando ao mesmo tempo, em rodízio */
(() => { const V = [...document.querySelectorAll('.gal video')]; if (!V.length || !('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion:reduce)').matches) return;
 const vis = new Set(), max = innerWidth < 900 ? 4 : 6; let k = 0;
 const go = () => { let n = V.filter(v => v._on).length; if (n >= max) return;
  [...vis].filter(v => !v._on).sort((a, b) => (a._t || 0) - (b._t || 0)).slice(0, max - n).forEach(v => { v._on = 1; v._t = ++k; v.muted = true; const p = v.play(); p && p.catch(() => { v._on = 0; vis.delete(v); }); }); };
 V.forEach(v => { v.addEventListener('ended', () => { v._on = 0; v._t = ++k; go(); }); });
 const o = new IntersectionObserver(es => { es.forEach(e => { const v = e.target; if (e.isIntersecting) vis.add(v); else { vis.delete(v); if (v._on) { v._on = 0; v.pause(); } } }); go(); }, { threshold: .35 });
 V.forEach(v => o.observe(v)); })();
</script>
'''
N0='hero|galeria|passo1|passo3|cliente|f_orcamento|f_lucro|f_temperadora|f_pdf'
for i,(l,f) in enumerate((('pt','index.html'),('en','en/index.html'),('es','es/index.html'))):
    p=os.path.join(R,f);s=open(p,encoding='utf-8').read();m='media/' if l=='pt' else '../media/'
    s=re.sub(r'(?<=["\'])'+re.escape(m)+r'(?:(?:pt|en|es)/)?('+N0+('|f_obras|f_painel' if l=='pt' else '')+r')\.(mp4|jpg)(\?v=\d)?',lambda q:m+'v4/%s/%s.%s'%(l,q[1],q[2]),s)
    tem=set(x[:-4] for x in os.listdir(os.path.join(R,'media/v5',l)))
    s,a=re.subn(re.escape(m)+r'(?:v4/)?'+l+r'/(\w+)\.(mp4|jpg)(?:\?v=\d)?',lambda q:m+'v5/%s/%s.%s'%(l,q[1],q[2]) if q[1] in tem else q[0],s)
    s,b=re.subn(re.escape(m)+r'(?:v4/)?depois_%s\.jpg'%l,m+'v5/depois_%s.jpg'%l,s)
    fig=''.join('<figure class="rv"><video muted playsinline preload="none" poster="%sv5/g/%d.webp" aria-label="%s"><source src="%sv5/g/%d.mp4" type="video/mp4"></video><figcaption>%s</figcaption></figure>'%(m,x[0],x[1+i],m,x[0],x[1+i]) for x in G)
    mais=re.search(r'<figure class="more rv">.*?(<figcaption>.*?</figcaption>)</figure>',s,re.S)[1]
    fig+='<figure class="more rv">'+''.join('<img src="%sv5/g/s%d.webp" alt="" loading="lazy">'%(m,n) for n in (93,98,100,107))+mais+'</figure>'
    s,c=re.subn(r'<div class="gal">.*?</figure></div>',lambda q:'<div class="gal">'+fig+'</div>',s,count=1,flags=re.S)
    rail=''.join('<img src="%sv5/g/s%d.webp" alt="" loading="lazy" width="150" height="188">'%(m,n) for n in S)
    s,d=re.subn(r'<div class="rail">.*?</div>',lambda q:'<div class="rail">'+rail*2+'</div>',s,count=1,flags=re.S)
    if 'id="v5"' not in s:s=s.replace('</head>',CSS+'</head>',1);j=s.rindex('</body>');s=s[:j]+JS+s[j:]
    print(l,a,b,c,d,'media/p/' in s);open(p,'w',encoding='utf-8').write(s)
