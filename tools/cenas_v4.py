# 24/12: troca as cenas antigas do app pelas novas (media/v4). python3 tools/cenas_v4.py previa|oficial
import re,sys,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','public')
N0='hero|galeria|passo1|passo3|cliente|f_orcamento|f_lucro|f_temperadora|f_pdf'
for l,f in(('pt','index.html'),('en','en/index.html'),('es','es/index.html')):
    N=N0+('|f_obras|f_painel' if l=='pt' else '')
    s=open(os.path.join(R,f),encoding='utf-8').read();m='media/' if l=='pt' else '../media/'
    s,a=re.subn(r'(?<=["\'])'+re.escape(m)+r'(?:(?:pt|en|es)/)?('+N+r')\.(mp4|jpg)(\?v=\d)?',lambda q:m+'v4/%s/%s.%s'%(l,q[1],q[2]),s)
    s,b=re.subn(re.escape(m)+r'depois_%s\.jpg'%l,m+'v4/depois_%s.jpg'%l,s);print(l,a,b)
    if sys.argv[1]=='oficial':open(os.path.join(R,f),'w',encoding='utf-8').write(s);continue
    s=s.replace(m,'../media/' if l=='pt' else '../../media/');s=re.sub(r'<script src="/radar.js"[^>]*></script>','<meta name="robots" content="noindex">',s);s=re.sub(r'<script>!function\(f,b,e,v,n,t,s\).*?</script>','',s,flags=re.S)
    d=os.path.join(R,'' if l=='pt' else l,'novo3d');os.makedirs(d,exist_ok=True);open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(s)
