# 27/12: todos os vídeos remontados sem perder quadro (media/v7), capas em webp. python3 tools/cenas_v7.py
import re,os,subprocess
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','public')
C={'pt':('Pergolado','Cobertura de vidro'),'en':('Pergola','Glass roof'),'es':('Pérgola','Techo de vidrio')}
for l,f in (('pt','index.html'),('en','en/index.html'),('es','es/index.html')):
    p=os.path.join(R,f);s=open(p,encoding='utf-8').read();m='media/' if l=='pt' else '../media/'
    tem={x[:-4] for x in os.listdir(os.path.join(R,'media/v7',l)) if x.endswith('.mp4')}
    s,a=re.subn(re.escape(m)+r'(?:v\d/)?(?:'+l+r'/)?(hero|galeria|passo1|passo3|cliente|f_\w+)\.(mp4|jpg)(?:\?v=\d)?',lambda q:m+'v7/%s/%s.%s'%(l,q[1],'mp4' if q[2]=='mp4' else 'webp') if q[1] in tem else q[0],s)
    s=s.replace(m+'v5/g/',m+'v7/g/').replace('v7/g/95.','v7/g/94.').replace('v7/g/s93.','v7/g/s95.')
    o,n=C[l];s=re.sub(r'(v7/g/94\.webp" aria-label=")'+o+'"',lambda q:q[1]+n+'"',s);s=re.sub(r'(v7/g/94\.mp4" type="video/mp4"></video><figcaption>)'+o+'<',lambda q:q[1]+n+'<',s)
    for g in re.findall(re.escape(m)+r'((?:antes\w*|v5/depois_\w+)\.jpg)',s):
        w=g[:-4]+'.webp';subprocess.run(['ffmpeg','-v','error','-y','-i',os.path.join(R,'media',g),'-vf',"scale='min(900,iw)':-2",'-c:v','libwebp','-quality','78',os.path.join(R,'media',w)],check=True);s=s.replace(m+g,m+w)
    print(l,a,n in s);open(p,'w',encoding='utf-8').write(s)
