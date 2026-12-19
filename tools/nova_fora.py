# 19/12/2026 (Pietro): página de vendas NOVA de fora do Brasil (/en/ e /es/), repaginada.
# Preço cheio US$ 39,99/mês · anual US$ 297. Oferta de Natal: 1º mês US$ 19,99 até 24/12 23h59 (Brasília);
# depois disso a página tira a oferta sozinha (o desconto de verdade é dado pela função compra-latam).
# Gera em public/<lg>/novo/index.html (prévia). Para virar a oficial: rodar com --oficial (grava em public/<lg>/index.html).
import os, sys, json, html
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public')
FIM = '2026-12-25T02:59:59Z'   # 24/12 23:59:59 em Brasília

T = {
'en': dict(
 lang='en', pixel='1518957250123816', sck='pagina-en',
 title='Vidraceiro Pro: 3D projects and quotes for glass & aluminum installers',
 desc='Show the client the project in 3D on your phone, send the quote by link and close more jobs. For glass and aluminum installers.',
 promo_bar='🎄 Christmas offer: first month for <b>US$ 19.99</b> (regular US$ 39.99) · ends in',
 nav_cta='Start now',
 eyebrow='For glass &amp; aluminum installers',
 h1='Your client sees the job <span class="g">finished in 3D</span> before you even cut the glass.',
 sub='Measure, pick the model and send a professional quote with a 3D project by link, right from your phone. The client opens it, rotates it, and approves it. You close more jobs, faster.',
 cta='I want to close more jobs',
 trust=['Instant access by email','7-day money-back guarantee','Cancel anytime'],
 stats=[('150+','models in 3D'),('2 min','to send a quote'),('1 link','the client approves')],
 strip='Showers, windows, doors, railings, facades, mirrors and much more',
 pain_tag='The old way',
 pain_h='You lose the job <span class="g">in the quote.</span>',
 pain_p='A sketch on paper, a price on WhatsApp, and then silence. The client can’t picture the job, compares you with the cheapest guy and disappears.',
 pain=[('😶','“Let me think about it”','The client can’t see the job, so they don’t trust the price.'),
       ('🧮','Hours doing math','Glass sizes, hardware, profit… every quote eats your night.'),
       ('📉','Fighting on price','Without something to show, the only thing left to compare is the number.'),
       ('📏','Measurement mistakes','A wrong discount in the glass size and the profit is gone.')],
 old_cap='Before: a sketch and a price', new_cap='Now: the project in 3D, with the measurements',
 old_img='antes_en.jpg',
 how_tag='How it works', how_h='Three steps. <span class="g">A few minutes.</span>',
 steps=[('Pick the model','Over 150 models: showers, windows, doors, railings, facades and much more.'),
        ('Type the measurements','The app calculates every glass piece, the hardware, the cost and your profit.'),
        ('Send the link','The client opens it on the phone, sees it in 3D, rotates it and approves it.')],
 gal_tag='What you install', gal_h='Everything you install, <span class="g">ready in 3D.</span>',
 gal_p='Glass and aluminum: just pick the model, type the size and it’s done.',
 gal=[('box-abrir','Hinged shower'),('box-2f','Sliding shower'),('box-walkin','Walk-in shower'),('jan-4f','Sliding windows'),
      ('jan-abrir','Casement windows'),('porta-piv','Pivot doors'),('porta-alu-correr','Aluminum doors'),('gc-frameless','Glass railings'),
      ('gc-piscina','Pool fences'),('sac-cortina','Balcony enclosures'),('fachada','Facades'),('cobertura','Glass roofs'),
      ('pergolado','Pergolas'),('esp-led-front','LED mirrors'),('arm-vidro-giro','Glass cabinets'),('div','Office partitions'),
      ('escada-vidro','Stair railings'),('churr-2lat','BBQ glass')],
 gal_more='more models',
 feat_tag='Inside the app', feat_h='Your whole glass shop <span class="g">in your pocket.</span>',
 feats=[('f_orcamento','Quote in 2 minutes','Glass, hardware and labor calculated for you.'),
        ('f_lucro','Profit on every job','See your margin before you send the price.'),
        ('f_pdf','Professional PDF','With your logo, ready to send.'),
        ('f_temperadora','Order for the supplier','Every glass piece with size and cutouts.'),
        ('f_obras','Jobs organized','Schedule, status and client in one place.'),
        ('f_painel','Your numbers','How much you quoted, closed and earned.')],
 cli_tag='What your client sees', cli_h='The client opens the link, rotates it <span class="g">and approves it.</span>',
 cli_p='No app to install. Your client sees the job in 3D with the measurements, the price and a button to approve. You look like the biggest glass shop in town.',
 cli_list=['3D project with measurements','Your logo and contact','Price and payment terms','Approve button'],
 vs_h='With paper vs. <span class="g">with Vidraceiro Pro</span>',
 vs=[('Sketch on paper','3D project with measurements'),('Price on WhatsApp','Professional quote link'),('Math at night','Calculated in 2 minutes'),
     ('“Let me think about it”','Client approves on the link'),('Guessing the profit','Profit shown on every job')],
 vs_a='Paper', vs_b='Vidraceiro Pro',
 off_tag='Christmas offer', off_h='Start today and pay <span class="g">half in the first month.</span>',
 off_p='Everything included, unlimited phones and computers, for you and your whole team.',
 mo='Monthly', yr='Yearly', save='save 38%',
 reg='US$ 39.99', promo_price='19.99', per='/mo', first='first month', first_s='first month', then='then US$ 39.99/mo',
 full_price='39.99', yr_price='297', per_yr='/yr', yr_eq='= US$ 24.75/mo',
 ends='Offer ends Dec 24 at midnight', ended='',
 inc=['All 3D projects (over 150 models)','Quote, profit and PDF','Link for the client to approve','Order for the glass supplier','Jobs, schedule and clients','Unlimited phones and computers','WhatsApp support'],
 buy='Get Vidraceiro Pro', opening='Opening checkout…',
 secure='Secure payment by card · Instant access by email',
 gar_h='Use it for 7 days. <span class="g">If you don’t like it, you get all your money back.</span>',
 gar_p='No questions, no hassle. Send one email and we refund everything.',
 who_h='Who it’s for', who=['Glass and aluminum installers who quote by WhatsApp','Glass shops that want to look bigger and more professional','Anyone tired of losing jobs to the cheapest price'],
 not_h='Not for you if', nots=['You don’t want to use your phone for work','You already close every quote you send'],
 faq_h='Questions every glazier asks',
 faq=[('Does it work on my phone?','Yes. iPhone, Android and computer. No complicated install: open the link and add it to your home screen.'),
      ('Does it use inches?','Yes. You choose inches or centimeters and the currency of your country.'),
      ('Does my client need to install anything?','No. They just open the link you send, on any phone.'),
      ('How does the Christmas offer work?','Subscribe until December 24 and your first month costs US$ 19.99. After that it’s US$ 39.99/mo. Cancel anytime.'),
      ('Can I cancel?','Yes, anytime, with no fees. And you have 7 days to get all your money back.')],
 fin_h='Your competition is already sending 3D. <span class="g">Are you?</span>',
 fin_p='Send your next quote in 3D today.',
 dock_l='Vidraceiro Pro', support='Support', toast_err='Couldn’t open the checkout. Please try again.', toast_net='No connection. Please try again.',
 d='d', h='h', m='m', s='s', mo_short='/mo',
),
'es': dict(
 lang='es', pixel='1743506230522709', sck='pagina-latam',
 title='Vidraceiro Pro: proyectos en 3D y presupuestos para vidrieros y aluminieros',
 desc='Muestra al cliente el proyecto en 3D en tu celular, manda el presupuesto por enlace y cierra más trabajos. Para vidrieros y aluminieros.',
 promo_bar='🎄 Oferta de Navidad: primer mes por <b>US$ 19.99</b> (normal US$ 39.99) · termina en',
 nav_cta='Empezar ahora',
 eyebrow='Para vidrieros y aluminieros',
 h1='Tu cliente ve el trabajo <span class="g">terminado en 3D</span> antes de que cortes el vidrio.',
 sub='Mides, eliges el modelo y mandas un presupuesto profesional con proyecto en 3D por enlace, desde tu celular. El cliente lo abre, lo gira y lo aprueba. Cierras más trabajos, más rápido.',
 cta='Quiero cerrar más trabajos',
 trust=['Acceso inmediato por email','Garantía de 7 días','Cancela cuando quieras'],
 stats=[('+150','modelos en 3D'),('2 min','para mandar un presupuesto'),('1 enlace','que el cliente aprueba')],
 strip='Mamparas, ventanas, puertas, barandas, fachadas, espejos y mucho más',
 pain_tag='Como se hace hoy',
 pain_h='El trabajo se pierde <span class="g">en el presupuesto.</span>',
 pain_p='Un dibujo en papel, un precio por WhatsApp y después silencio. El cliente no se imagina el trabajo, te compara con el más barato y desaparece.',
 pain=[('😶','“Lo voy a pensar”','El cliente no ve el trabajo, entonces no confía en el precio.'),
       ('🧮','Horas haciendo cuentas','Medidas del vidrio, herrajes, ganancia… cada presupuesto te roba la noche.'),
       ('📉','Pelea por precio','Sin nada para mostrar, lo único que se compara es el número.'),
       ('📏','Errores de medida','Un descuento mal hecho en el vidrio y la ganancia se va.')],
 old_cap='Antes: un dibujo y un precio', new_cap='Ahora: el proyecto en 3D, con las medidas',
 old_img='antes_es.jpg',
 how_tag='Cómo funciona', how_h='Tres pasos. <span class="g">Pocos minutos.</span>',
 steps=[('Elige el modelo','Más de 150 modelos: mamparas, ventanas, puertas, barandas, fachadas y mucho más.'),
        ('Pon las medidas','La app calcula cada vidrio, los herrajes, el costo y tu ganancia.'),
        ('Manda el enlace','El cliente lo abre en el celular, lo ve en 3D, lo gira y lo aprueba.')],
 gal_tag='Lo que instalas', gal_h='Todo lo que instalas, <span class="g">listo en 3D.</span>',
 gal_p='Vidrio y aluminio: eliges el modelo, pones la medida y listo.',
 gal=[('box-abrir','Mampara batiente'),('box-2f','Mampara corrediza'),('box-walkin','Mampara walk-in'),('jan-4f','Ventanas corredizas'),
      ('jan-abrir','Ventanas batientes'),('porta-piv','Puertas pivotantes'),('porta-alu-correr','Puertas de aluminio'),('gc-frameless','Barandas de vidrio'),
      ('gc-piscina','Cercos de piscina'),('sac-cortina','Cierres de balcón'),('fachada','Fachadas'),('cobertura','Techos de vidrio'),
      ('pergolado','Pérgolas'),('esp-led-front','Espejos con LED'),('arm-vidro-giro','Muebles de vidrio'),('div','Divisiones de oficina'),
      ('escada-vidro','Barandas de escalera'),('churr-2lat','Parrillas con vidrio')],
 gal_more='modelos más',
 feat_tag='Dentro de la app', feat_h='Toda tu vidriería <span class="g">en el bolsillo.</span>',
 feats=[('f_orcamento','Presupuesto en 2 minutos','Vidrio, herrajes y mano de obra calculados.'),
        ('f_lucro','Ganancia en cada trabajo','Ves tu margen antes de mandar el precio.'),
        ('f_pdf','PDF profesional','Con tu logo, listo para mandar.'),
        ('f_temperadora','Pedido para la templadora','Cada vidrio con medida y recortes.'),
        ('f_obras','Obras organizadas','Agenda, estado y cliente en un solo lugar.'),
        ('f_painel','Tus números','Cuánto presupuestaste, cerraste y ganaste.')],
 cli_tag='Lo que ve tu cliente', cli_h='El cliente abre el enlace, lo gira <span class="g">y lo aprueba.</span>',
 cli_p='Sin instalar nada. Tu cliente ve el trabajo en 3D con las medidas, el precio y un botón para aprobar. Pareces la vidriería más grande de la ciudad.',
 cli_list=['Proyecto en 3D con medidas','Tu logo y tu contacto','Precio y forma de pago','Botón para aprobar'],
 vs_h='Con papel vs. <span class="g">con Vidraceiro Pro</span>',
 vs=[('Dibujo en papel','Proyecto en 3D con medidas'),('Precio por WhatsApp','Enlace de presupuesto profesional'),('Cuentas de noche','Calculado en 2 minutos'),
     ('“Lo voy a pensar”','El cliente aprueba en el enlace'),('Ganancia a ojo','Ganancia en cada trabajo')],
 vs_a='Papel', vs_b='Vidraceiro Pro',
 off_tag='Oferta de Navidad', off_h='Empieza hoy y paga <span class="g">la mitad el primer mes.</span>',
 off_p='Todo incluido, celulares y computadoras sin límite, para ti y todo tu equipo.',
 mo='Mensual', yr='Anual', save='ahorra 38%',
 reg='US$ 39.99', promo_price='19.99', per='/mes', first='el primer mes', first_s='1er mes', then='después US$ 39.99/mes',
 full_price='39.99', yr_price='297', per_yr='/año', yr_eq='= US$ 24.75/mes',
 ends='La oferta termina el 24 de diciembre a medianoche', ended='',
 inc=['Todos los proyectos en 3D (más de 150 modelos)','Presupuesto, ganancia y PDF','Enlace para que el cliente apruebe','Pedido para la templadora','Obras, agenda y clientes','Celulares y computadoras sin límite','Soporte por WhatsApp'],
 buy='Quiero Vidraceiro Pro', opening='Abriendo el pago…',
 secure='Pago seguro con tarjeta · Acceso inmediato por email',
 gar_h='Úsalo 7 días. <span class="g">Si no te gusta, te devolvemos todo tu dinero.</span>',
 gar_p='Sin preguntas y sin vueltas. Mandas un email y te devolvemos todo.',
 who_h='Para quién es', who=['Vidrieros y aluminieros que presupuestan por WhatsApp','Vidrierías que quieren parecer más grandes y profesionales','Quien ya se cansó de perder trabajos por precio'],
 not_h='No es para ti si', nots=['No quieres usar el celular para trabajar','Ya cierras todos los presupuestos que mandas'],
 faq_h='Lo que todo vidriero pregunta',
 faq=[('¿Funciona en mi celular?','Sí. iPhone, Android y computadora. Sin instalación complicada: abres el enlace y lo agregas a la pantalla de inicio.'),
      ('¿Puedo usar la moneda de mi país?','Sí. Eliges tu moneda y la unidad de medida (centímetros o pulgadas).'),
      ('¿Mi cliente tiene que instalar algo?','No. Solo abre el enlace que le mandas, en cualquier celular.'),
      ('¿Cómo funciona la oferta de Navidad?','Suscríbete hasta el 24 de diciembre y tu primer mes cuesta US$ 19.99. Después son US$ 39.99/mes. Cancelas cuando quieras.'),
      ('¿Puedo cancelar?','Sí, cuando quieras, sin multa. Y tienes 7 días para pedir todo tu dinero de vuelta.')],
 fin_h='Tu competencia ya manda en 3D. <span class="g">¿Y tú?</span>',
 fin_p='Manda tu próximo presupuesto en 3D hoy mismo.',
 dock_l='Vidraceiro Pro', support='Soporte', toast_err='No se pudo abrir el pago. Inténtalo de nuevo.', toast_net='Sin conexión. Inténtalo de nuevo.',
 d='d', h='h', m='m', s='s', mo_short='/mes',
),
'pt': dict(
 lang='pt-BR', lg='pt', br=True, pixel='1447247143568249', sck='pagina-vendas',
 title='Vidraceiro Pro: projeto em 3D e orçamento para vidraçaria e esquadria',
 desc='Projeto em 3D e orçamento pronto no celular para vidraceiros e serralheiros de esquadria. Mande o link no WhatsApp e feche mais orçamentos.',
 promo_bar='', nav_cta='Começar agora',
 eyebrow='Para vidraçaria e esquadria de alumínio',
 h1='Seu cliente vê o serviço <span class="g">pronto em 3D</span> antes de você cortar o vidro.',
 sub='Mede, escolhe o modelo e manda um orçamento profissional com projeto em 3D por link, direto do celular. O cliente abre, gira e aprova. Você fecha mais serviço, mais rápido.',
 cta='Quero fechar mais serviços',
 trust=['Acesso na hora, por e-mail','7 dias de garantia','Cancela quando quiser'],
 stats=[('+150','modelos em 3D'),('2 min','pra mandar o orçamento'),('1 link','que o cliente aprova')],
 strip='Box, janelas, portas, guarda-corpos, fachadas, espelhos e muito mais',
 pain_tag='Do jeito de sempre',
 pain_h='O serviço se perde <span class="g">no orçamento.</span>',
 pain_p='Um desenho no papel, um preço no WhatsApp e depois o silêncio. O cliente não consegue imaginar o serviço, compara você com o mais barato e some.',
 pain=[('😶','“Vou pensar”','O cliente não enxerga o serviço, então não confia no preço.'),
       ('🧮','Horas fazendo conta','Medida do vidro, kit, lucro… cada orçamento rouba a sua noite.'),
       ('📉','Briga por preço','Sem nada pra mostrar, a única coisa que sobra pra comparar é o número.'),
       ('📏','Erro de medida','Um desconto errado no vidro e o lucro do serviço vai embora.')],
 old_cap='Antes: um desenho e um preço', new_cap='Agora: o projeto em 3D, com as medidas',
 old_img='antes.jpg',
 how_tag='Como funciona', how_h='Três passos. <span class="g">Poucos minutos.</span>',
 steps=[('Escolha o modelo','Mais de 150 modelos: box, janelas, portas, guarda-corpos, fachadas e muito mais.'),
        ('Ponha as medidas','O app calcula cada vidro, o kit, o custo e o seu lucro.'),
        ('Mande o link','O cliente abre no celular, vê em 3D, gira e aprova.')],
 gal_tag='O que você instala', gal_h='Tudo o que você instala, <span class="g">pronto em 3D.</span>',
 gal_p='Vidro e esquadria de alumínio: escolhe o modelo, põe a medida e pronto.',
 gal=[('box-abrir','Box de abrir'),('box-2f','Box de correr'),('box-walkin','Box walk-in'),('jan-4f','Janelas de correr'),
      ('jan-abrir','Janelas de abrir'),('porta-piv','Portas pivotantes'),('porta-alu-correr','Portas de alumínio'),('gc-frameless','Guarda-corpos de vidro'),
      ('gc-piscina','Cercas de piscina'),('sac-cortina','Fechamento de sacada'),('fachada','Fachadas'),('cobertura','Coberturas de vidro'),
      ('pergolado','Pergolados'),('esp-led-front','Espelhos com LED'),('arm-vidro-giro','Armários de vidro'),('div','Divisórias'),
      ('escada-vidro','Guarda-corpo de escada'),('churr-2lat','Churrasqueiras')],
 gal_more='modelos a mais',
 feat_tag='Dentro do app', feat_h='A vidraçaria inteira <span class="g">no seu bolso.</span>',
 feats=[('f_orcamento','Orçamento em 2 minutos','Vidro, kit e mão de obra calculados.'),
        ('f_lucro','Lucro em cada serviço','Você vê a sua margem antes de mandar o preço.'),
        ('f_pdf','PDF profissional','Com a sua logo, pronto pra mandar.'),
        ('f_temperadora','Pedido pra temperadora','Cada vidro com medida e furos.'),
        ('f_obras','Obras organizadas','Agenda, etapa e cliente num lugar só.'),
        ('f_painel','Os seus números','Quanto orçou, fechou e ganhou.')],
 cli_tag='O que o seu cliente vê', cli_h='Ele abre o link, gira <span class="g">e aprova.</span>',
 cli_p='Sem instalar nada. O seu cliente vê o serviço em 3D com as medidas, o preço e um botão pra aprovar. Você parece a maior vidraçaria da cidade.',
 cli_list=['Projeto em 3D com medidas','A sua logo e o seu contato','Preço e forma de pagamento','Botão pra aprovar'],
 vs_h='No papel × <span class="g">com o Vidraceiro Pro</span>',
 vs=[('Desenho no papel','Projeto em 3D com medidas'),('Preço no WhatsApp','Link de orçamento profissional'),('Conta de madrugada','Calculado em 2 minutos'),
     ('“Vou pensar”','O cliente aprova no link'),('Lucro no chute','Lucro em cada serviço')],
 vs_a='Papel', vs_b='Vidraceiro Pro',
 off_tag='Planos', off_h='Comece hoje. <span class="g">Feche o próximo em 3D.</span>',
 off_p='Os dois planos liberam todas as funções. Muda só quantos aparelhos usam a conta.',
 mo='Mensal', yr='Anual', save='economize',
 inc=[], buy='', opening='Abrindo o pagamento…', secure='Pagamento seguro · Cartão de crédito ou Pix · Acesso na hora, por e-mail',
 gar_h='Use 7 dias. <span class="g">Se não gostar, devolvemos todo o seu dinheiro.</span>',
 gar_p='Sem pergunta e sem enrolação. Manda um e-mail e a gente devolve tudo.',
 who_h='Pra quem é', who=['Vidraceiro e serralheiro de esquadria que orça pelo WhatsApp','Vidraçaria que quer parecer maior e mais profissional','Quem cansou de perder serviço pro mais barato'],
 not_h='Não é pra você se', nots=['Não quer usar o celular pra trabalhar','Já fecha todos os orçamentos que manda'],
 faq_h='Perguntas que todo vidraceiro faz',
 faq=[('Funciona no meu celular?','Sim. iPhone, Android e computador. Sem instalação complicada: abre o link e põe na tela inicial.'),
      ('Serve pra esquadria de alumínio?','Sim. Tem janelas, portas e fachadas de alumínio, além de box, guarda-corpo, espelho e muito mais.'),
      ('O meu cliente precisa instalar alguma coisa?','Não. Ele só abre o link que você manda, em qualquer celular.'),
      ('Qual a diferença entre o Individual e o Equipe?','Os dois liberam tudo. O Individual vale para 1 celular e 1 computador; o Equipe, para quantos aparelhos você quiser.'),
      ('Posso cancelar?','Sim, quando quiser, sem multa. E você tem 7 dias pra pedir todo o dinheiro de volta.')],
 fin_h='O seu concorrente já manda em 3D. <span class="g">E você?</span>',
 fin_p='Mande o seu próximo orçamento em 3D hoje mesmo.',
 dock_l='Vidraceiro Pro', support='Suporte', toast_err='Não deu pra abrir o pagamento. Tente de novo.', toast_net='Sem conexão. Tente de novo.',
 d='d', h='h', m='m', s='s', mo_short='/mês', reg='', promo_price='', per='/mês', first='', first_s='', then='', full_price='', yr_price='', per_yr='/ano', yr_eq='', ends='', ended='',
),
}

CSS = r'''
:root{--ink:#061316;--p1:#0b1f23;--p2:#0f2a2f;--line:rgba(140,220,228,.14);--tx:#eaf5f4;--mu:#9bb5b6;--te:#3fd6cf;--go:#f7c448;--re:#ff7a6b;--ok:#3ee08f;
--fd:"Archivo","Arial Narrow",system-ui,sans-serif;--fb:"Figtree",system-ui,-apple-system,"Segoe UI",sans-serif;--r:18px;color-scheme:dark}
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%;overflow-x:hidden}
body{margin:0;background:var(--ink);color:var(--tx);font:400 15px/1.5 var(--fb);overflow-x:hidden;-webkit-font-smoothing:antialiased}
img,video{max-width:100%;display:block}a{color:inherit}
h1,h2,h3{font-family:var(--fd);font-stretch:112%;line-height:1.05;margin:0;letter-spacing:-.01em;text-wrap:balance}
.g{color:var(--go)}.t{color:var(--te)}
.w{width:min(1120px,100% - 28px);margin:0 auto}
section{padding:46px 0}
.tag{display:inline-block;font:700 11px/1 var(--fb);letter-spacing:.14em;text-transform:uppercase;color:var(--te);background:rgba(63,214,207,.1);border:1px solid rgba(63,214,207,.25);padding:6px 10px;border-radius:99px}
h2{font-size:clamp(25px,4.6vw,44px);font-weight:850;margin-top:12px}
.lede{color:var(--mu);font-size:15px;max-width:640px;margin:10px 0 0}
.head{margin-bottom:22px}.head.c{text-align:center}.head.c .lede{margin-inline:auto}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:50px;padding:0 24px;border-radius:14px;border:0;cursor:pointer;
font:800 16px/1 var(--fb);color:#06201e;background:linear-gradient(180deg,#5ff0e8,#2fc7bf);box-shadow:0 10px 30px -10px rgba(63,214,207,.7),inset 0 1px 0 rgba(255,255,255,.5);text-decoration:none;transition:transform .15s}
.btn:hover{transform:translateY(-1px)}.btn.gold{color:#2a1c00;background:linear-gradient(180deg,#ffd76a,#f0b52e);box-shadow:0 10px 30px -10px rgba(247,196,72,.7),inset 0 1px 0 rgba(255,255,255,.5)}
.btn.full{width:100%}
/* barra da oferta */
.pbar{position:sticky;top:0;z-index:50;background:linear-gradient(90deg,#7a1020,#b3172b,#7a1020);color:#fff;font-size:13px;text-align:center;padding:8px 10px;line-height:1.3}
.pbar b{color:#ffe08a}.cd{display:inline-flex;gap:4px;margin-left:6px;font:700 13px/1 ui-monospace,Menlo,monospace;vertical-align:middle}
.cd span{background:rgba(0,0,0,.28);border-radius:6px;padding:4px 5px}
.nav{display:flex;align-items:center;justify-content:space-between;padding:12px 0}
.brand{display:flex;align-items:center;gap:9px;font:800 16px/1 var(--fd);text-decoration:none}.brand img{width:32px;height:32px;border-radius:9px}
.nav .btn{min-height:38px;padding:0 14px;font-size:13px;border-radius:11px}
/* hero */
.hero{padding:14px 0 30px;position:relative}
.hero:before{content:"";position:absolute;inset:-80px 0 auto;height:620px;background:radial-gradient(60% 55% at 70% 30%,rgba(63,214,207,.16),transparent 70%),radial-gradient(40% 40% at 10% 10%,rgba(247,196,72,.08),transparent 70%);pointer-events:none}
.hgrid{display:grid;grid-template-columns:1.15fr .85fr;gap:36px;align-items:center;position:relative}
.eyebrow{display:inline-flex;align-items:center;gap:8px;font-size:12px;font-weight:700;color:var(--te);letter-spacing:.06em;text-transform:uppercase}
.eyebrow:before{content:"";width:8px;height:8px;border-radius:50%;background:var(--ok);box-shadow:0 0 0 4px rgba(62,224,143,.18)}
.hero h1{font-size:clamp(30px,5.6vw,58px);font-weight:900;margin:12px 0}
.hero .sub{color:#c6dadb;font-size:16px;max-width:560px;margin:0 0 20px}
.trust{display:flex;flex-wrap:wrap;gap:6px 14px;margin:14px 0 0;padding:0;list-style:none;color:var(--mu);font-size:13px}
.trust li:before{content:"✓ ";color:var(--ok);font-weight:800}
.phone{position:relative;width:min(300px,100%);margin:0 auto;aspect-ratio:9/19.2;border-radius:38px;padding:9px;background:linear-gradient(160deg,#2a3c40,#0c1517);box-shadow:0 40px 80px -30px rgba(0,0,0,.8),0 0 0 1px rgba(255,255,255,.08),0 0 90px -20px rgba(63,214,207,.35)}
.phone video,.phone img{width:100%;height:100%;object-fit:cover;border-radius:30px;background:#000}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:22px;max-width:560px}
.stats div{background:var(--p1);border:1px solid var(--line);border-radius:14px;padding:10px 8px;text-align:center}
.stats b{display:block;font:900 22px/1 var(--fd);color:var(--go)}.stats span{font-size:11.5px;color:var(--mu)}
/* faixa de fotos */
.strip{overflow:hidden;padding:6px 0 10px;mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}
.strip .rail{display:flex;gap:10px;width:max-content;animation:rail 60s linear infinite}
.strip img{width:190px;height:142px;object-fit:cover;border-radius:12px}
@keyframes rail{to{transform:translateX(-50%)}}
.strip-cap{text-align:center;color:var(--mu);font-size:13px;margin:4px 0 0}
/* dor */
.pain{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.card{background:linear-gradient(180deg,var(--p2),var(--p1));border:1px solid var(--line);border-radius:var(--r);padding:14px}
.card .ic{font-size:22px}.card b{display:block;font:800 15px/1.2 var(--fd);margin:8px 0 4px}.card p{margin:0;color:var(--mu);font-size:13px}
.ba{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:18px}
.ba figure{margin:0;position:relative;border-radius:var(--r);overflow:hidden;border:1px solid var(--line);aspect-ratio:3/4;background:#000}
.ba img,.ba video{width:100%;height:100%;object-fit:cover}
.ba figcaption{position:absolute;left:8px;right:8px;bottom:8px;font:700 12.5px/1.25 var(--fb);padding:8px 10px;border-radius:10px;background:rgba(6,19,22,.82);backdrop-filter:blur(6px)}
.ba .bad figcaption{color:#ffb3a9}.ba .good figcaption{color:#9ff3ee}
/* passos */
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.step{background:var(--p1);border:1px solid var(--line);border-radius:var(--r);overflow:hidden}
.step .v{aspect-ratio:9/12;background:#000;overflow:hidden}.step video{width:100%;height:100%;object-fit:cover;object-position:top}
.step .tx{padding:12px 14px 14px}.step .n{font:900 12px/1 var(--fd);color:var(--ink);background:var(--go);border-radius:99px;padding:5px 9px;display:inline-block}
.step h3{font-size:17px;margin:8px 0 4px}.step p{margin:0;color:var(--mu);font-size:13px}
/* galeria */
.gal{display:grid;grid-template-columns:repeat(6,1fr);gap:8px}
.gal figure{margin:0;position:relative;border-radius:12px;overflow:hidden;aspect-ratio:4/3;background:var(--p1)}
.gal img{width:100%;height:100%;object-fit:cover;transition:transform .4s}.gal figure:hover img{transform:scale(1.05)}
.gal figcaption{position:absolute;inset:auto 0 0;padding:16px 8px 6px;font:700 12px/1.2 var(--fb);background:linear-gradient(transparent,rgba(0,0,0,.78))}
.gal .more{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:2px}.gal .more img{width:100%;height:100%;object-fit:cover}
.gal .more figcaption{inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:6px;background:rgba(6,19,22,.62);font:800 13px/1.2 var(--fd);color:#fff}
.gal .more figcaption b{font:900 26px/1 var(--fd);color:var(--go);margin-bottom:3px}
/* recursos */
.feats{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.feat{display:grid;grid-template-columns:96px 1fr;gap:12px;align-items:center;background:var(--p1);border:1px solid var(--line);border-radius:var(--r);padding:10px}
.feat .v{aspect-ratio:9/16;border-radius:10px;overflow:hidden;background:#000}.feat video{width:100%;height:100%;object-fit:cover;object-position:top}
.feat b{display:block;font:800 15px/1.2 var(--fd);margin-bottom:4px}.feat p{margin:0;color:var(--mu);font-size:13px}
/* cliente */
.cli{display:grid;grid-template-columns:.8fr 1.2fr;gap:30px;align-items:center}
.ck{list-style:none;padding:0;margin:16px 0 0;display:grid;grid-template-columns:1fr 1fr;gap:8px}
.ck li{background:var(--p1);border:1px solid var(--line);border-radius:12px;padding:10px 12px;font-size:13.5px;font-weight:600}
.ck li:before{content:"✓ ";color:var(--ok);font-weight:900}
/* comparação */
.vs{border:1px solid var(--line);border-radius:var(--r);overflow:hidden;max-width:760px;margin:0 auto}
.vs .r{display:grid;grid-template-columns:1fr 1fr}.vs .r>div{padding:11px 14px;font-size:14px;border-top:1px solid var(--line)}
.vs .r>div:first-child{color:var(--mu);text-decoration:line-through;text-decoration-color:rgba(255,122,107,.6)}
.vs .r>div:last-child{background:rgba(63,214,207,.07);font-weight:700}.vs .r>div:last-child:before{content:"✓ ";color:var(--ok)}
.vs .hd>div{font:800 13px/1 var(--fd);letter-spacing:.06em;text-transform:uppercase;border-top:0!important;text-decoration:none!important;color:var(--tx)!important}
.vs .hd>div:last-child:before{content:""}
/* oferta */
.offer{background:radial-gradient(70% 60% at 50% 0,rgba(247,196,72,.12),transparent 70%)}
.ocard{max-width:520px;margin:0 auto;background:linear-gradient(180deg,#132f34,#0b1f23);border:1px solid rgba(247,196,72,.4);border-radius:24px;padding:20px;position:relative;box-shadow:0 30px 80px -40px rgba(247,196,72,.45)}
.rib{position:absolute;top:-13px;left:50%;transform:translateX(-50%);white-space:nowrap;background:linear-gradient(90deg,#b3172b,#e0364a);color:#fff;font:800 12px/1 var(--fb);padding:8px 14px;border-radius:99px;letter-spacing:.04em}
.tog{display:grid;grid-template-columns:1fr 1fr;gap:4px;background:rgba(0,0,0,.3);border-radius:12px;padding:4px;margin:8px 0 16px}
.tog button{min-height:40px;border:0;border-radius:9px;background:transparent;color:var(--mu);font:700 14px/1 var(--fb);cursor:pointer}
.tog button[aria-pressed=true]{background:var(--p2);color:var(--tx);box-shadow:0 0 0 1px var(--line)}.tog i{font-style:normal;color:var(--ok);font-size:11px;margin-left:4px}
.pr{text-align:center}.pr .old{color:var(--mu);font-size:15px;text-decoration:line-through}
.pr .big{font:900 54px/1 var(--fd);margin:4px 0}.pr .big small{font-size:20px;font-weight:700;color:var(--mu)}.pr .big .c{font-size:22px;vertical-align:top;margin-right:3px}
.pr .note{font-size:13.5px;color:#c6dadb}.pr .note b{color:var(--go)}
.inc{list-style:none;padding:0;margin:16px 0;display:grid;grid-template-columns:1fr 1fr;gap:6px 10px}
.inc li{font-size:13px;padding-left:20px;position:relative}.inc li:before{content:"✓";position:absolute;left:0;color:var(--ok);font-weight:900}
.secure{text-align:center;font-size:12px;color:var(--mu);margin:10px 0 0}
.ends{text-align:center;font-size:12.5px;color:#ffb3a9;margin:10px 0 0;font-weight:700}
/* garantia */
.gar{display:grid;grid-template-columns:120px 1fr;gap:20px;align-items:center;max-width:820px;margin:0 auto;background:var(--p1);border:1px solid var(--line);border-radius:24px;padding:20px}
.seal{width:120px;height:120px;border-radius:50%;display:grid;place-items:center;text-align:center;background:conic-gradient(from 0deg,#f7c448,#ffe39a,#f0b52e,#ffe39a,#f7c448);color:#3a2700;font:900 34px/0.9 var(--fd);box-shadow:inset 0 0 0 6px rgba(0,0,0,.12)}
.seal small{display:block;font-size:11px;letter-spacing:.08em}
.gar h2{font-size:clamp(20px,3.2vw,30px);margin:0}.gar p{color:var(--mu);margin:8px 0 0;font-size:14px}
/* para quem */
.who{display:grid;grid-template-columns:1fr 1fr;gap:12px;max-width:900px;margin:0 auto}
.who ul{list-style:none;padding:0;margin:10px 0 0;display:grid;gap:8px}.who li{font-size:14px;padding-left:24px;position:relative}
.who .y li:before{content:"✓";position:absolute;left:0;color:var(--ok);font-weight:900}.who .n li:before{content:"✕";position:absolute;left:0;color:var(--re);font-weight:900}
.who h3{font-size:18px}
/* faq */
.faq{max-width:760px;margin:0 auto;display:grid;gap:8px}
.faq details{background:var(--p1);border:1px solid var(--line);border-radius:14px;padding:0 14px}
.faq summary{cursor:pointer;list-style:none;padding:14px 26px 14px 0;font:700 15px/1.3 var(--fb);position:relative}.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:"+";position:absolute;right:0;top:12px;font-size:20px;color:var(--te)}.faq details[open] summary:after{content:"–"}
.faq p{margin:0 0 14px;color:var(--mu);font-size:14px}
.final{text-align:center;padding:56px 0 110px}.final h2{font-size:clamp(28px,5vw,48px)}.final p{color:var(--mu);margin:10px 0 20px}
footer{border-top:1px solid var(--line);padding:18px 0 90px;color:var(--mu);font-size:12px}footer .w{display:flex;flex-wrap:wrap;gap:8px 18px;justify-content:space-between;align-items:center}
.dock{position:fixed;left:10px;right:10px;bottom:10px;z-index:40;display:flex;align-items:center;justify-content:space-between;gap:10px;padding:8px 8px 8px 14px;border-radius:16px;background:rgba(11,31,35,.94);backdrop-filter:blur(10px);border:1px solid var(--line);box-shadow:0 20px 40px -10px rgba(0,0,0,.6);transform:translateY(140%);transition:transform .3s}
.dock.show{transform:none}.dock small{display:block;color:var(--mu);font-size:11px}.dock b{font:800 15px/1.1 var(--fd)}.dock b s{color:var(--mu);font-weight:600;font-size:12px;margin-right:4px}.dock .btn{min-height:44px;font-size:14px;padding:0 16px}
.toast{position:fixed;left:50%;bottom:80px;transform:translate(-50%,30px);opacity:0;background:#1d3a3f;color:#fff;padding:10px 16px;border-radius:12px;font-size:14px;transition:.3s;z-index:60;pointer-events:none}.toast.show{opacity:1;transform:translate(-50%,0)}
.rv{opacity:0;transform:translateY(16px);transition:opacity .6s,transform .6s}.rv.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.rv{opacity:1;transform:none}.strip .rail{animation:none}}
@media (min-width:901px){.dock{left:auto;right:20px;width:380px}}
/* celular: compacto, cara de computador, 2 colunas */
@media (max-width:900px){
 body{font-size:14px}section{padding:32px 0}
 .hgrid{grid-template-columns:1.25fr .75fr;gap:12px;align-items:start}
 .hero h1{font-size:24px;margin:8px 0}.hero .sub{font-size:13px;margin-bottom:12px}
 .phone{border-radius:24px;padding:5px}.phone video,.phone img{border-radius:20px}
 .hero .btn{min-height:44px;font-size:14px;padding:0 14px;width:100%}
 .trust{font-size:11.5px;gap:3px 10px}
 .stats{grid-column:1/-1;margin-top:10px}.stats b{font-size:18px}.stats span{font-size:10.5px}
 h2{font-size:23px}.lede{font-size:13.5px}.head{margin-bottom:14px}
 .strip img{width:130px;height:98px}
 .pain{grid-template-columns:1fr 1fr;gap:8px}.card{padding:11px}.card b{font-size:13.5px}.card p{font-size:12px}
 .steps{gap:6px}.step .tx{padding:8px}.step h3{font-size:13px}.step p{font-size:11px}.step .n{font-size:10px;padding:4px 7px}
 .gal{grid-template-columns:repeat(3,1fr);gap:6px}.gal figcaption{font-size:10.5px;padding:12px 6px 5px}
 .feats{grid-template-columns:1fr 1fr;gap:8px}.feat{grid-template-columns:1fr;padding:8px;gap:8px}.feat .v{aspect-ratio:4/5}.feat b{font-size:13px}.feat p{font-size:11.5px}
 .cli{grid-template-columns:.75fr 1.25fr;gap:14px}.ck{grid-template-columns:1fr;gap:6px}.ck li{font-size:12px;padding:8px 10px}
 .vs .r>div{font-size:12.5px;padding:9px 10px}
 .pr .big{font-size:46px}.inc li{font-size:12px}
 .gar{grid-template-columns:84px 1fr;padding:14px;gap:14px}.seal{width:84px;height:84px;font-size:24px}.seal small{font-size:9px}.gar p{font-size:12.5px}
 .who{gap:8px}.who li{font-size:12.5px;padding-left:18px}.who h3{font-size:15px}
 .faq summary{font-size:14px}
}
/* Brasil: planos, depoimentos, Pix */
.plans{display:grid;grid-template-columns:1fr 1fr;gap:14px;max-width:860px;margin:0 auto}
.plan{max-width:none;margin:0;display:flex;flex-direction:column;gap:6px;min-width:0}.plan:not(.hi){border-color:var(--line);box-shadow:none}
.plan h3{font-size:22px}.plan .mu,.mu{color:var(--mu);font-size:13px;margin:0}.plan .btn{margin-top:auto}
.math{display:flex;gap:14px;align-items:center;max-width:760px;margin:18px auto 0;background:var(--p1);border:1px solid var(--line);border-radius:var(--r);padding:14px}
.math>b{font:900 28px/1 var(--fd);color:var(--go);white-space:nowrap}.math p{margin:0;font-size:14px;color:#c6dadb}
.star{display:grid;grid-template-columns:260px 1fr;gap:22px;align-items:center;background:var(--p1);border:1px solid var(--line);border-radius:22px;padding:16px;margin-bottom:14px}
.star h3{font-size:24px;margin:8px 0 2px}.star blockquote{margin:12px 0 6px;font:700 18px/1.35 var(--fd);color:#fff}
.wgrid{display:grid;grid-template-columns:repeat(6,1fr);gap:10px}
.wcard{position:relative;border-radius:16px;overflow:hidden;background:#000;border:1px solid var(--line);aspect-ratio:9/16}
.wcard video,.wcard img{width:100%;height:100%;object-fit:cover;object-position:top}
.wplay{position:absolute;left:50%;bottom:10px;transform:translateX(-50%);border:0;border-radius:99px;padding:8px 14px;font:800 13px/1 var(--fb);color:#06201e;background:linear-gradient(180deg,#5ff0e8,#2fc7bf);cursor:pointer;white-space:nowrap}
.wcard.on .wplay{display:none}
.psheet{position:fixed;inset:0;z-index:80;background:rgba(0,0,0,.6);display:grid;place-items:end center}.psheet[hidden]{display:none}
.ps-box{width:min(460px,100%);background:#0f2a2f;border-radius:22px 22px 0 0;padding:20px 18px 26px;position:relative;display:grid;gap:10px}
.ps-box h3{font-size:20px}.ps-x{position:absolute;right:12px;top:10px;border:0;background:none;color:var(--mu);font-size:28px;cursor:pointer}
.ps-op{display:flex;justify-content:space-between;align-items:center;min-height:56px;padding:0 16px;border-radius:14px;border:1px solid var(--line);background:var(--p1);color:var(--tx);font:600 15px/1 var(--fb);cursor:pointer}
.ps-op:hover{border-color:var(--te)}
@media (max-width:900px){.plans{grid-template-columns:1fr 1fr;gap:8px}.plan{padding:12px}.plan h3{font-size:17px}.plan .mu{font-size:11px}.plan .big{font-size:27px}.plan .big small{font-size:12px}.plan .big .c{font-size:14px}.plan .note{font-size:11px}.plan .inc{grid-template-columns:1fr}.plan .inc li{font-size:11.5px}.plan .btn{font-size:13px;min-height:44px;padding:0 8px}.plan .rib{font-size:9.5px;padding:5px 8px;white-space:normal;text-align:center;width:max-content;max-width:92%}
 .star{grid-template-columns:120px 1fr;gap:12px;padding:10px}.star h3{font-size:18px}.star blockquote{font-size:14px}.wgrid{grid-template-columns:repeat(3,1fr);gap:6px}.wplay{font-size:11px;padding:6px 10px}.math>b{font-size:22px}.math p{font-size:12.5px}}
@media (min-width:901px){.psheet{place-items:center}.ps-box{border-radius:22px}}

/* Brasil: planos, depoimentos, Pix */
.plans{display:grid;grid-template-columns:1fr 1fr;gap:14px;max-width:860px;margin:0 auto}
.plan{max-width:none;margin:0;display:flex;flex-direction:column;gap:6px;min-width:0}.plan:not(.hi){border-color:var(--line);box-shadow:none}
.plan h3{font-size:22px}.plan .mu,.mu{color:var(--mu);font-size:13px;margin:0}.plan .btn{margin-top:auto}
.math{display:flex;gap:14px;align-items:center;max-width:760px;margin:18px auto 0;background:var(--p1);border:1px solid var(--line);border-radius:var(--r);padding:14px}
.math>b{font:900 28px/1 var(--fd);color:var(--go);white-space:nowrap}.math p{margin:0;font-size:14px;color:#c6dadb}
.star{display:grid;grid-template-columns:260px 1fr;gap:22px;align-items:center;background:var(--p1);border:1px solid var(--line);border-radius:22px;padding:16px;margin-bottom:14px}
.star h3{font-size:24px;margin:8px 0 2px}.star blockquote{margin:12px 0 6px;font:700 18px/1.35 var(--fd);color:#fff}
.wgrid{display:grid;grid-template-columns:repeat(6,1fr);gap:10px}
.wcard{position:relative;border-radius:16px;overflow:hidden;background:#000;border:1px solid var(--line);aspect-ratio:9/16}
.wcard video,.wcard img{width:100%;height:100%;object-fit:cover;object-position:top}
.wplay{position:absolute;left:50%;bottom:10px;transform:translateX(-50%);border:0;border-radius:99px;padding:8px 14px;font:800 13px/1 var(--fb);color:#06201e;background:linear-gradient(180deg,#5ff0e8,#2fc7bf);cursor:pointer;white-space:nowrap}
.wcard.on .wplay{display:none}
.psheet{position:fixed;inset:0;z-index:80;background:rgba(0,0,0,.6);display:grid;place-items:end center}.psheet[hidden]{display:none}
.ps-box{width:min(460px,100%);background:#0f2a2f;border-radius:22px 22px 0 0;padding:20px 18px 26px;position:relative;display:grid;gap:10px}
.ps-box h3{font-size:20px}.ps-x{position:absolute;right:12px;top:10px;border:0;background:none;color:var(--mu);font-size:28px;cursor:pointer}
.ps-op{display:flex;justify-content:space-between;align-items:center;min-height:56px;padding:0 16px;border-radius:14px;border:1px solid var(--line);background:var(--p1);color:var(--tx);font:600 15px/1 var(--fb);cursor:pointer}
.ps-op:hover{border-color:var(--te)}
@media (max-width:900px){.plans{grid-template-columns:1fr 1fr;gap:8px}.plan{padding:12px}.plan h3{font-size:17px}.plan .mu{font-size:11px}.plan .big{font-size:27px}.plan .big small{font-size:12px}.plan .big .c{font-size:14px}.plan .note{font-size:11px}.plan .inc{grid-template-columns:1fr}.plan .inc li{font-size:11.5px}.plan .btn{font-size:13px;min-height:44px;padding:0 8px}.plan .rib{font-size:9.5px;padding:5px 8px;white-space:normal;text-align:center;width:max-content;max-width:92%}
 .star{grid-template-columns:120px 1fr;gap:12px;padding:10px}.star h3{font-size:18px}.star blockquote{font-size:14px}.wgrid{grid-template-columns:repeat(3,1fr);gap:6px}.wplay{font-size:11px;padding:6px 10px}.math>b{font-size:22px}.math p{font-size:12.5px}}
@media (min-width:901px){.psheet{place-items:center}.ps-box{border-radius:22px}}
'''

def OFFER_BR(t, M):
    chk = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
    return f"""<section id="depoimentos"><div class="w">
 <div class="head"><span class="tag">Quem já usa</span><h2>Vidraceiro falando <span class="t">pra vidraceiro.</span></h2><p class="lede">Áudios e mensagens que chegaram no nosso WhatsApp, do jeito que chegaram. Toque pra ouvir.</p></div>
 <div class="star rv"><div class="wcard"><video src="{M}wa_g5.mp4" poster="{M}wa_g5.jpg" playsinline muted loop preload="metadata"></video><button type="button" class="wplay" aria-label="Ouvir com som">🔊 Toque pra ouvir</button></div>
  <div class="star-t"><span class="tag">★ Depoimento em destaque</span><h3>G5 Vidros</h3><p class="mu">São Mateus · Zona Leste de São Paulo</p>
   <blockquote>“A maioria dos clientes a gente ganha com os olhos. Ele vê o projeto, já se empolga e já fecha.”</blockquote><p><b>“Eu super indico.”</b></p></div></div>
 <div class="wgrid">
  <div class="wcard rv"><video src="{M}wa_dr.mp4" poster="{M}wa_dr.jpg" playsinline preload="none"></video><button type="button" class="wplay">▶ Ouvir</button></div>
  <div class="wcard rv"><video src="{M}wa_es.mp4" poster="{M}wa_es.jpg" playsinline preload="none"></video><button type="button" class="wplay">▶ Ouvir</button></div>
  <div class="wcard rv"><video src="{M}wa_sc.mp4" poster="{M}wa_sc.jpg" playsinline preload="none"></video><button type="button" class="wplay">▶ Ouvir</button></div>
  <div class="wcard rv"><video src="{M}wa_rp.mp4" poster="{M}wa_rp.jpg" playsinline preload="none"></video><button type="button" class="wplay">▶ Ouvir</button></div>
  <div class="wcard rv"><img src="{M}wa_print1.jpg" alt="Print real do WhatsApp" loading="lazy"></div>
  <div class="wcard rv"><img src="{M}wa_print3.jpg" alt="Print real do WhatsApp" loading="lazy"></div>
 </div>
</div></section>

<section class="offer" id="oferta"><div class="w">
 <div class="head c"><span class="tag">{t['off_tag']}</span><h2>{t['off_h']}</h2><p class="lede">{t['off_p']}</p></div>
 <div class="tog" style="max-width:360px;margin:0 auto 16px"><button type="button" data-cy="mensal" aria-pressed="true">{t['mo']}</button><button type="button" data-cy="anual" aria-pressed="false">{t['yr']}<i>{t['save']}</i></button></div>
 <div class="plans">
  <div class="ocard plan">
   <h3>Individual</h3><p class="mu">Pra quem toca a vidraçaria sozinho</p>
   <div class="pr"><div class="big"><span class="c">R$</span><span data-m="89,90" data-a="54,75">89,90</span><small>/mês</small></div><div class="note" data-m="ou R$ 99,90/mês no Pix" data-a="R$ 657 por ano · economia de R$ 421,80">ou R$ 99,90/mês no Pix</div></div>
   <ul class="inc">{chk(['Todos os projetos em 3D','Orçamento, lucro e PDF','Link pro cliente aprovar','Pedido pra temperadora','Suporte pelo WhatsApp','1 celular + 1 computador'])}</ul>
   <button type="button" class="btn full" data-pick="individual">Assinar o Individual →</button>
  </div>
  <div class="ocard plan hi">
   <span class="rib">Pra vidraçaria com equipe</span>
   <h3>Equipe</h3><p class="mu">Você, o medidor e o instalador na mesma conta</p>
   <div class="pr"><div class="big"><span class="c">R$</span><span data-m="119,90" data-a="83,08">119,90</span><small>/mês</small></div><div class="note" data-m="ou R$ 129,90/mês no Pix" data-a="R$ 997 por ano · economia de R$ 441,80">ou R$ 129,90/mês no Pix</div></div>
   <ul class="inc">{chk(['Tudo do Individual','Celulares e computadores sem limite','Ideal pra quem tem medidor e instalador'])}</ul>
   <button type="button" class="btn gold full" data-pick="equipe">Assinar o Equipe →</button>
  </div>
 </div>
 <p class="secure">🔒 {t['secure']}</p>
 <div class="math rv"><b>1 box</b><p>Um box de banheiro custa pro seu cliente entre <b>R$ 1.200 e R$ 2.300</b>. Um único box a mais no ano já paga o plano anual inteiro.</p></div>
</div></section>
<div class="psheet" id="psheet" hidden><div class="ps-box">
 <button type="button" class="ps-x" id="ps-x" aria-label="Fechar">&times;</button>
 <span class="tag" id="ps-tag">Plano Individual</span><h3>Como você quer pagar?</h3>
 <button type="button" class="ps-op" data-plan="individual" data-metodo="cartao" id="ps-cartao"><span>💳 <b>Cartão de crédito</b></span><span id="ps-cv">R$ 89,90/mês</span></button>
 <button type="button" class="ps-op" data-plan="individual" data-metodo="pix" id="ps-pix"><span>⚡ <b>Pix</b></span><span id="ps-pv">R$ 99,90/mês</span></button>
 <p class="secure">Pagamento seguro · acesso na hora, por e-mail · 7 dias de garantia</p>
</div></div>"""

def page(t, oficial):
    e = html.escape
    BR = t.get('br', False)
    M = ('media/' if oficial else '../media/') if BR else ('../media/' if oficial else '../../media/')
    LG = t.get('lg', t['lang'])
    VD = (lambda n: M + ('pt/' if n in ('galeria', 'passo1', 'hero') else '') + n) if BR else (lambda n: f'{M}{LG}/{n}')
    VV = '?v=3'   # troca quando regravar vídeo com o mesmo nome (cache)
    vid = lambda n, poster=True: f'<video data-auto muted playsinline loop preload="none" poster="{VD(n)}.jpg{VV}"><source src="{VD(n)}.mp4{VV}" type="video/mp4"></video>'
    imgs = [g[0] for g in t['gal']]
    rail = ''.join(f'<img src="{M}p/{i}.webp" alt="" loading="lazy" width="190" height="142">' for i in imgs + imgs)
    pain = ''.join(f'<div class="card rv"><div class="ic">{a}</div><b>{b}</b><p>{c}</p></div>' for a, b, c in t['pain'])
    SV = ['galeria', 'passo1', 'passo3']   # 1 escolher o modelo (galeria) · 2 pôr as medidas · 3 mandar o link
    steps = ''.join(f'<div class="step rv"><div class="v">{vid(SV[k])}</div><div class="tx"><span class="n">{k+1}</span><h3>{a}</h3><p>{b}</p></div></div>' for k, (a, b) in enumerate(t['steps']))
    gal = ''.join(f'<figure class="rv"><img src="{M}p/{i}.webp" alt="{e(n)}" loading="lazy"><figcaption>{n}</figcaption></figure>' for i, n in t['gal'][:17]) + '<figure class="more rv">' + ''.join(f'<img src="{M}p/{i}.webp" alt="" loading="lazy">' for i in ['sac-gourmet','porta-camarao','gc-escada','esp-camarim']) + f'<figcaption><b>+150</b>{t["gal_more"]}</figcaption></figure>'
    feats = ''.join(f'<div class="feat rv"><div class="v">{vid(v)}</div><div><b>{a}</b><p>{b}</p></div></div>' for v, a, b in t['feats'])
    ck = ''.join(f'<li>{x}</li>' for x in t['cli_list'])
    vs = f'<div class="r hd"><div>{t["vs_a"]}</div><div>{t["vs_b"]}</div></div>' + ''.join(f'<div class="r"><div>{a}</div><div>{b}</div></div>' for a, b in t['vs'])
    inc = ''.join(f'<li>{x}</li>' for x in t['inc'])
    trust = ''.join(f'<li>{x}</li>' for x in t['trust'])
    stats = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in t['stats'])
    who = ''.join(f'<li>{x}</li>' for x in t['who']); nots = ''.join(f'<li>{x}</li>' for x in t['nots'])
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in t['faq'])
    cd = f'<span class="cd" data-cd><span data-k="d">0{t["d"]}</span><span data-k="h">00{t["h"]}</span><span data-k="m">00{t["m"]}</span><span data-k="s">00{t["s"]}</span></span>'
    OFFER_FX = '''<section class="offer" id="oferta"><div class="w">
 <div class="head c"><span class="tag" data-promo>{t[off_tag]}</span><h2 data-promo>{t[off_h]}</h2><p class="lede">{t[off_p]}</p></div>
 <div class="ocard">
  <span class="rib" data-promo>🎄 {t[off_tag]} · −50%</span>
  <div class="tog"><button type="button" data-cy="mensal" aria-pressed="true">{t[mo]}</button><button type="button" data-cy="anual" aria-pressed="false">{t[yr]}<i>{t[save]}</i></button></div>
  <div class="pr" id="pr"></div>
  <ul class="inc">{inc}</ul>
  <button type="button" class="btn gold full" data-buy>{t[buy]} →</button>
  <p class="secure">🔒 {t[secure]}</p>
  <p class="ends" data-promo>⏰ {t[ends]} · {cd}</p>
 </div>
</div></section>'''
    OFFER = OFFER_BR(t, M) if BR else OFFER_FX.format(t=t, cd=cd, inc=inc)
    HEAD = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'head_br.html'), encoding='utf-8').read() if BR else f'<script src="/radar.js" data-pixels="{t["pixel"]}" data-moeda="USD"></script>'
    L = json.dumps(dict(br=BR, fim=FIM, lang=t['lang'], sck=t['sck'], opening=t['opening'], err=t['toast_err'], net=t['toast_net'], d=t['d'], h=t['h'], m=t['m'], s=t['s'],
                        full=t['full_price'], promo=t['promo_price'], yr=t['yr_price'], per=t['per'], per_yr=t['per_yr'], first=t['first'], first_s=t['first_s'], then=t['then'], yr_eq=t['yr_eq'], mo_short=t['mo_short']), ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<meta name="theme-color" content="#061316">
{HEAD}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Figtree:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body id="topo">
{'' if BR else f'<div class="pbar" id="pbar">{t["promo_bar"]} {cd}</div>'}
<header class="w nav"><a class="brand" href="#topo"><img src="{M}logo.png" alt="">Vidraceiro Pro</a><a class="btn" href="#oferta">{t['nav_cta']}</a></header>

<section class="hero"><div class="w hgrid">
 <div>
  <span class="eyebrow">{t['eyebrow']}</span>
  <h1>{t['h1']}</h1>
  <p class="sub">{t['sub']}</p>
  <a class="btn gold" href="#oferta">{t['cta']} →</a>
  <ul class="trust">{trust}</ul>
 </div>
 <div class="phone"><video data-auto muted playsinline loop autoplay preload="auto" poster="{VD('hero')}.jpg{VV}"><source src="{VD('hero')}.mp4{VV}" type="video/mp4"></video></div>
 <div class="stats">{stats}</div>
</div></section>

<div class="strip" aria-hidden="true"><div class="rail">{rail}</div></div>
<p class="strip-cap w">{t['strip']}</p>

<section><div class="w">
 <div class="head"><span class="tag">{t['pain_tag']}</span><h2>{t['pain_h']}</h2><p class="lede">{t['pain_p']}</p></div>
 <div class="pain">{pain}</div>
 <div class="ba">
  <figure class="bad rv"><img src="{M}{t['old_img']}" alt="" loading="lazy"><figcaption>✕ {t['old_cap']}</figcaption></figure>
  <figure class="good rv"><img src="{M}depois_{"pt" if BR else LG}.jpg" alt="" loading="lazy"><figcaption>✓ {t['new_cap']}</figcaption></figure>
 </div>
</div></section>

<section style="background:linear-gradient(180deg,transparent,var(--p1) 15%,var(--p1) 85%,transparent)"><div class="w">
 <div class="head c"><span class="tag">{t['how_tag']}</span><h2>{t['how_h']}</h2></div>
 <div class="steps">{steps}</div>
 <p style="text-align:center;margin:22px 0 0"><a class="btn" href="#oferta">{t['cta']} →</a></p>
</div></section>

<section><div class="w">
 <div class="head c"><span class="tag">{t['gal_tag']}</span><h2>{t['gal_h']}</h2><p class="lede">{t['gal_p']}</p></div>
 <div class="gal">{gal}</div>
</div></section>

<section style="background:linear-gradient(180deg,transparent,var(--p1) 15%,var(--p1) 85%,transparent)"><div class="w">
 <div class="head c"><span class="tag">{t['feat_tag']}</span><h2>{t['feat_h']}</h2></div>
 <div class="feats">{feats}</div>
</div></section>

<section><div class="w cli">
 <div class="phone rv">{vid('cliente')}</div>
 <div><span class="tag">{t['cli_tag']}</span><h2>{t['cli_h']}</h2><p class="lede">{t['cli_p']}</p><ul class="ck">{ck}</ul></div>
</div></section>

<section style="padding-top:10px"><div class="w">
 <div class="head c"><h2>{t['vs_h']}</h2></div>
 <div class="vs rv">{vs}</div>
</div></section>

{OFFER}

<section style="padding-top:6px"><div class="w">
 <div class="gar rv"><div class="seal">7<small>DAYS</small></div><div><h2>{t['gar_h']}</h2><p>{t['gar_p']}</p></div></div>
</div></section>

<section style="padding-top:6px"><div class="w who">
 <div class="card y"><h3>✓ {t['who_h']}</h3><ul>{who}</ul></div>
 <div class="card n"><h3>✕ {t['not_h']}</h3><ul>{nots}</ul></div>
</div></section>

<section><div class="w">
 <div class="head c"><span class="tag">FAQ</span><h2>{t['faq_h']}</h2></div>
 <div class="faq">{faq}</div>
</div></section>

<section class="final"><div class="w">
 <h2>{t['fin_h']}</h2><p>{t['fin_p']}</p>
 <a class="btn gold" href="#oferta">{t['cta']} →</a>
</div></section>

<footer><div class="w"><a class="brand" href="#topo"><img src="{M}logo.png" alt="">Vidraceiro Pro</a><span>{t['support']}: suportevidraceiropro@gmail.com</span><span>© 2026 Vidraceiro Pro</span></div></footer>
<div class="dock" id="dock"><div><small>{t['dock_l']}</small><b id="dock-p"></b></div><a class="btn gold" href="#oferta">{t['nav_cta']}</a></div>
<div class="toast" id="toast" role="status"></div>

<script>
const L = {L};
const FN_LATAM = 'https://mffrtkdxldcgcatsqgnj.supabase.co/functions/v1/compra-latam', KEY = 'sb_publishable_ufkP6XFtMjHhZoTOtbL-hg_Z9sAQmWT';
(function(){{
 const fim = new Date(L.fim).getTime(), qs = new URLSearchParams(location.search);
 const promo = () => Date.now() < fim || qs.get('promo') === '1';
 let cy = 'mensal';
 /* preço */
 const pr = document.getElementById('pr'), dockP = document.getElementById('dock-p');
 const pinta = () => {{
  if (L.br) {{ document.querySelectorAll('[data-m]').forEach(el => el.textContent = cy === 'anual' ? el.dataset.a : el.dataset.m); dockP.innerHTML = 'a partir de R$ 89,90/mês'; return; }}
  const p = promo();
  document.querySelectorAll('[data-promo]').forEach(el => el.hidden = !p);
  document.getElementById('pbar').hidden = !p;
  if (cy === 'anual') pr.innerHTML = '<div class="big"><span class="c">US$</span>' + L.yr + '<small>' + L.per_yr + '</small></div><div class="note">' + L.yr_eq + '</div>';
  else if (p) pr.innerHTML = '<div class="old">US$ ' + L.full + L.per + '</div><div class="big"><span class="c">US$</span>' + L.promo + '</div><div class="note"><b>' + L.first + '</b> · ' + L.then + '</div>';
  else pr.innerHTML = '<div class="big"><span class="c">US$</span>' + L.full + '<small>' + L.per + '</small></div>';
  dockP.innerHTML = p ? '<s>US$ ' + L.full + '</s>US$ ' + L.promo + ' <small style="display:inline;font-size:11px">' + L.first_s + '</small>' : 'US$ ' + L.full + L.mo_short;
 }};
 document.querySelectorAll('.tog button').forEach(b => b.onclick = () => {{ cy = b.dataset.cy; document.querySelectorAll('.tog button').forEach(x => x.setAttribute('aria-pressed', x === b)); pinta(); }});
 pinta();
 /* contador */
 const cds = document.querySelectorAll('[data-cd]');
 const tick = () => {{
  let r = Math.max(0, fim - Date.now()); if (r <= 0 && promo() && qs.get('promo') !== '1') {{ pinta(); return; }} if (r <= 0) {{ pinta(); return; }}
  const d = Math.floor(r / 864e5), h = Math.floor(r / 36e5) % 24, m = Math.floor(r / 6e4) % 60, s = Math.floor(r / 1e3) % 60, z = n => String(n).padStart(2, '0');
  cds.forEach(c => {{ c.querySelector('[data-k=d]').textContent = d + L.d; c.querySelector('[data-k=h]').textContent = z(h) + L.h; c.querySelector('[data-k=m]').textContent = z(m) + L.m; c.querySelector('[data-k=s]').textContent = z(s) + L.s; }});
 }};
 if (!L.br) {{ tick(); setInterval(tick, 1000); }}
 /* vídeos tocam sozinhos quando aparecem */
 const vis = new Set(), toca = v => {{ v.muted = true; if (v.paused) {{ const p = v.play(); if (p) p.catch(()=>{{}}); }} }};
 const vio = new IntersectionObserver(es => es.forEach(e => {{ const v = e.target; if (e.isIntersecting) {{ vis.add(v); v.preload = 'auto'; toca(v); }} else {{ vis.delete(v); v.pause(); }} }}), {{rootMargin:'150px 0px'}});
 document.querySelectorAll('video[data-auto]').forEach(v => {{ v.muted = true; vio.observe(v); }});
 const acorda = () => vis.forEach(toca); ['touchstart','click','scroll'].forEach(ev => addEventListener(ev, acorda, {{passive:true}}));
 /* aparecer ao rolar */
 const rio = new IntersectionObserver(es => es.forEach(e => {{ if (e.isIntersecting) {{ e.target.classList.add('in'); rio.unobserve(e.target); }} }}), {{rootMargin:'0px 0px -8% 0px'}});
 document.querySelectorAll('.rv').forEach(el => rio.observe(el));
 /* aviso */
 const toast = document.getElementById('toast'); let tt; const say = m => {{ toast.textContent = m; toast.classList.add('show'); clearTimeout(tt); tt = setTimeout(() => toast.classList.remove('show'), 3200); }};
 /* comprar */
 const qf = qs.get('funil'), FUNIL = /^[a-z0-9_-]{{2,20}}$/i.test(qf || '') ? qf : 'pagina';
 document.querySelectorAll('[data-buy]').forEach(b => b.addEventListener('click', () => {{
  if (b.dataset.ab) return;
  const utm = {{}}; ['utm_source','utm_medium','utm_campaign','utm_content','utm_term','src','sck'].forEach(k => {{ const v = qs.get(k); if (v) utm[k] = v; }});
  if (!utm.sck) utm.sck = L.sck;
  const t0 = b.innerHTML; b.dataset.ab = '1'; b.innerHTML = L.opening; const volta = () => {{ b.innerHTML = t0; delete b.dataset.ab; }};
  fetch(FN_LATAM, {{ method:'POST', headers:{{'Content-Type':'application/json', apikey: KEY}},
   body: JSON.stringify({{ plano:'equipe', metodo:'cartao', periodo: cy, moeda:'usd', lang: L.lang, utm, funil: FUNIL }}) }})
   .then(r => r.json()).then(j => {{ if (j && j.url) {{ location.href = j.url; setTimeout(volta, 8000); }} else {{ volta(); say(L.err); }} }})
   .catch(() => {{ volta(); say(L.net); }});
 }}));
 /* Brasil: escolhe cartão ou Pix e abre o pagamento pela compra-site */
 if (L.br) {{
  const FN = 'https://mffrtkdxldcgcatsqgnj.supabase.co/functions/v1/compra-site';
  const ps = document.getElementById('psheet');
  const PRECO = {{individual:{{nome:'Individual', mensal:{{c:'89,90', p:'99,90'}}, anual:{{c:'657', p:'657'}}}}, equipe:{{nome:'Equipe', mensal:{{c:'119,90', p:'129,90'}}, anual:{{c:'997', p:'997'}}}}}};
  document.querySelectorAll('[data-pick]').forEach(b => b.addEventListener('click', () => {{
   const pl = b.dataset.pick, P = PRECO[pl], v = P[cy] || P.mensal, an = cy === 'anual', per = an ? '/ano' : '/mês';
   document.getElementById('ps-tag').textContent = 'Plano ' + P.nome + (an ? ' · anual' : ' · mensal');
   document.getElementById('ps-cv').textContent = 'R$ ' + v.c + per; document.getElementById('ps-pv').textContent = 'R$ ' + v.p + per;
   ps.querySelectorAll('.ps-op').forEach(o => o.dataset.plan = pl); ps.hidden = false; document.body.style.overflow = 'hidden';
  }}));
  const fecha = () => {{ ps.hidden = true; document.body.style.overflow = ''; }};
  document.getElementById('ps-x').onclick = fecha; ps.addEventListener('click', e => {{ if (e.target === ps) fecha(); }});
  ps.querySelectorAll('[data-plan]').forEach(b => b.addEventListener('click', () => {{
   if (b.dataset.ab) return;
   const utm = {{}}; ['utm_source','utm_medium','utm_campaign','utm_content','utm_term','src','sck'].forEach(k => {{ const v = qs.get(k); if (v) utm[k] = v; }});
   if (!utm.sck) utm.sck = L.sck;
   try {{ if (window.fbq) fbq('trackSingle', '1586880086287607', 'InitiateCheckout', {{currency:'BRL', content_name: b.dataset.plan + ' ' + cy + ' ' + b.dataset.metodo}}); }} catch(e) {{}}
   const t0 = b.innerHTML; b.dataset.ab = '1'; b.innerHTML = L.opening; const volta = () => {{ b.innerHTML = t0; delete b.dataset.ab; }};
   fetch(FN, {{ method:'POST', headers:{{'Content-Type':'application/json', apikey: KEY}}, body: JSON.stringify({{ plano: b.dataset.plan, metodo: b.dataset.metodo, periodo: cy, utm, funil: FUNIL }}) }})
    .then(r => r.json()).then(j => {{ if (j && j.url) {{ location.href = j.url; setTimeout(volta, 8000); }} else {{ volta(); say(L.err); }} }})
    .catch(() => {{ volta(); say(L.net); }});
  }}));
  /* depoimentos: toque liga o som */
  let tocando = null;
  document.querySelectorAll('.wcard').forEach(c => {{ const v = c.querySelector('video'), b = c.querySelector('.wplay'); if (!v || !b) return;
   b.addEventListener('click', () => {{ if (tocando && tocando !== v) {{ tocando.pause(); tocando.closest('.wcard').classList.remove('on'); }} v.muted = false; v.loop = false; v.currentTime = 0; v.controls = true; c.classList.add('on'); tocando = v; v.play().catch(() => {{}}); }});
   v.addEventListener('ended', () => {{ c.classList.remove('on'); v.controls = false; }}); }});
  const g5 = document.querySelector('.star video'); if (g5) new IntersectionObserver(es => es.forEach(e => {{ if (!g5.muted) return; if (e.isIntersecting) g5.play().catch(()=>{{}}); else g5.pause(); }}), {{threshold:.4}}).observe(g5);
 }}
 /* barra fixa */
 const dock = document.getElementById('dock'); let passou = false, naOferta = false; const up = () => dock.classList.toggle('show', passou && !naOferta);
 new IntersectionObserver(es => {{ passou = !es[0].isIntersecting; up(); }}).observe(document.querySelector('.hero'));
 new IntersectionObserver(es => {{ naOferta = es[0].isIntersecting; up(); }}, {{threshold:.1}}).observe(document.getElementById('oferta'));
}})();
</script>
</body>
</html>
'''

oficial = '--oficial' in sys.argv
for lg, t in T.items():
    if '--so' in sys.argv and lg not in sys.argv: continue
    base = B if t.get('br') else os.path.join(B, lg)
    d = base if oficial else os.path.join(base, 'novo')
    if t.get('br') and oficial and '--br' not in sys.argv: continue   # a do Brasil só vai pro oficial com --br
    os.makedirs(d, exist_ok=True)
    s = page(t, oficial)
    if lg == 'es': s = s.replace('<small>DAYS</small>', '<small>DÍAS</small>')
    if lg == 'pt': s = s.replace('<small>DAYS</small>', '<small>DIAS</small>')
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s)
    print(lg, d, len(s))
