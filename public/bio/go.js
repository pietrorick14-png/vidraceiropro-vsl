/* Link da bio do Instagram: marca a visita como "bio" e abre a página principal (o radar.js guarda a origem até a compra) */
(function(){var q=new URLSearchParams(location.search),o=new URLSearchParams();
o.set('utm_source','instagram');o.set('utm_medium','bio');o.set('utm_campaign','bio_vidraceiropro');o.set('utm_content','link_in_bio');
var f=q.get('fbclid');if(f)o.set('fbclid',f);
location.replace('/?'+o.toString()+location.hash);})();
