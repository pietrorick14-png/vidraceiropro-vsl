/* Link da bio do Instagram: marca a visita como "bio" e abre a página na língua do celular
   (português → página do Brasil, espanhol → /es/, qualquer outra → /en/). Para testar: /bio?lang=es (pt, es ou en).
   O radar.js guarda a origem até a compra. */
(function(){var q=new URLSearchParams(location.search),o=new URLSearchParams();
var langs=(navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language||'pt']).map(function(x){return String(x).toLowerCase();});
var l=(q.get('lang')||'').toLowerCase();
if(!/^(pt|es|en)$/.test(l)){l=langs[0].slice(0,2);if(l!=='pt'&&l!=='es')l='en';}
var dest=l==='pt'?'/':'/'+l+'/';
o.set('utm_source','instagram');o.set('utm_medium','bio');o.set('utm_campaign',l==='pt'?'bio_vidraceiropro':'bio_vidraceiropro_'+l);o.set('utm_content','link_in_bio');
var f=q.get('fbclid');if(f)o.set('fbclid',f);
location.replace(dest+'?'+o.toString()+location.hash);})();
