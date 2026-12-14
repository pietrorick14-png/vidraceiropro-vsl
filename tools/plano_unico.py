# 14/12/2026 (Pietro): páginas de fora (/es/ e /en/) com PLANO ÚNICO chamado só "Pro" (por dentro é o equipe) US$ 19,99/mês (US$ 197/ano),
# celulares e computadores sem limite. Roda DEPOIS do gera_es.py e do gera_en.py (o gera_en.py já chama este no fim).
import re,os
B=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','public')
T={
 'es':dict(lede='Un solo plan, con todo incluido: celulares y computadoras sin límite, para ti y todo tu equipo.',
  ribbon='Todo incluido',who='Para ti y todo tu equipo, sin límite de dispositivos',nome_old='Equipo',btn_old='Suscribirme al Equipo',btn_new='Suscribirme al Pro',
  feats=['Todos los proyectos en 3D','Presupuesto, ganancia y PDF','Enlace para que el cliente apruebe','Pedido para la templadora','Soporte por WhatsApp','Celulares y computadoras sin límite'],
  faq_old=r'Sí, en los dos\. El plan Individual vale para 1 celular y 1 computadora\. El plan Equipo, para dispositivos sin límite\.',
  faq_new='Sí, en los dos, y en todos los celulares y computadoras que quieras: el plan no tiene límite de dispositivos.',
  desde='desde US$ 14.99/mes',desde_new='US$ 19.99/mes',tag_old='Plan Individual',tag_new='Plan Pro',per='/mes',abrindo='Abriendo el pago…'),
 'en':dict(lede='One plan, everything included: unlimited phones and computers, for you and your whole team.',
  ribbon='Everything included',who='For you and your whole team, no device limit',nome_old='Team',btn_old='Get Team',btn_new='Get Pro',
  feats=['All 3D projects','Quote, profit and PDF','Link for the client to approve','Order for the glass supplier','WhatsApp support','Unlimited phones and computers'],
  faq_old=r'Yes, both\. The Individual plan covers 1 phone and 1 computer\. The Team plan, unlimited devices\.',
  faq_new='Yes, both, and on as many phones and computers as you want: the plan has no device limit.',
  desde='from US$ 14.99/mo',desde_new='US$ 19.99/mo',tag_old='Individual plan',tag_new='Pro plan',per='/mo',abrindo='Opening checkout…'),
}
for lg,t in T.items():
 p=os.path.join(B,lg,'index.html');s=open(p,encoding='utf-8').read();n0=len(s)
 # tira o card do Individual
 s,k=re.subn(r'\s*<article class="plan">.*?</article>','',s,count=1,flags=re.S);assert k==1,lg+' card'
 # card do Equipo/Team: plano único
 i=s.find('<article class="plan hi">');j=s.find('</article>',i);card=s[i:j]
 card=re.sub(r'<span class="ribbon">.*?</span>','<span class="ribbon">'+t['ribbon']+'</span>',card)
 card=re.sub(r'<p class="who">.*?</p>','<p class="who">'+t['who']+'</p>',card)
 card=re.sub(r'<ul>.*?</ul>','<ul>\n'+''.join('          <li><svg><use href="#i-check"/></svg>'+f+'</li>\n' for f in t['feats'])+'        </ul>',card,flags=re.S)
 card=card.replace('<h3>'+t['nome_old']+'</h3>','<h3>Pro</h3>').replace('>'+t['btn_old']+'</button>','>'+t['btn_new']+'</button>')
 s=s[:i]+card+s[j:]
 s=s.replace("equipe:{nome:'"+t['nome_old']+"'","equipe:{nome:'Pro'")
 s=re.sub(r'(<section id="planos".*?<p class="lede">).*?(</p>)',lambda m:m.group(1)+t['lede']+m.group(2),s,count=1,flags=re.S)
 s=s.replace('</style>','.plans{grid-template-columns:minmax(0,440px)!important}\n</style>',1)
 s,k=re.subn(t['faq_old'],t['faq_new'],s);assert k==1,lg+' faq'
 s=s.replace(t['desde'],t['desde_new']).replace('id="ps-tag">'+t['tag_old'],'id="ps-tag">'+t['tag_new'])
 s=s.replace('data-plan="individual"','data-plan="equipe"').replace('US$ 14.99<i>'+t['per'],'US$ 19.99<i>'+t['per'])
 # qualquer compra vai como Equipo/Team
 s,k=re.subn(r"plano: b\.dataset\.plan,","plano: 'equipe',",s);assert k==1,lg+' plano'
 if lg=='en':s=s.replace("b.innerHTML = 'Abriendo el pago…';","b.innerHTML = 'Opening checkout…';")
 open(p,'w',encoding='utf-8').write(s);print(lg,n0,'->',len(s))
