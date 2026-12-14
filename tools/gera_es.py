# Gera public/es/index.html (página de vendas em ESPANHOL, Latam, dólar) a partir de public/index.html.
# A página do Brasil (public/index.html) não é alterada. Rodar: python3 tools/gera_es.py
import re,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s=open(R+'/public/index.html',encoding='utf-8').read()
def rep(a,b,count=None):
    global s
    if a not in s: raise SystemExit('NAO ACHEI: '+a[:80])
    s=s.replace(a,b) if count is None else s.replace(a,b,count)
# mídias: as do app em espanhol ficam em media/es/ (se existir), o resto usa as de sempre
ES_MEDIA=[f for f in os.listdir(R+'/public/media/es')] if os.path.isdir(R+'/public/media/es') else []
def med(m):
    f=m.group(1)
    return ('../media/es/'+f) if f in ES_MEDIA else ('../media/'+f)
s=re.sub(r'(?<![\w/])media/([\w.-]+)',med,s)
T=[
('<html lang="pt-BR">','<html lang="es">'),
('<meta name="description" content="Projeto em 3D e orçamento pronto no celular para vidraceiros e serralheiros de esquadria. Mande o link no WhatsApp e feche mais orçamentos.">','<meta name="description" content="Proyecto en 3D y presupuesto listo en el celular para vidrieros y carpinteros de aluminio. Manda el enlace por WhatsApp y cierra más presupuestos.">'),
('Projeto 3D · Orçamento · Link pro cliente','Proyecto 3D · Presupuesto · Enlace para el cliente'),
('Para quem trabalha com vidro e esquadria','Para quien trabaja con vidrio y aluminio'),
('Mostre o projeto em 3D. <span class="l2">Feche na hora.</span>','Muestra el proyecto en 3D. <span class="l2">Cierra en el momento.</span>'),
('Você coloca a medida, escolhe o modelo e o Vidraceiro Pro monta o projeto em 3D com o orçamento calculado. Manda o link no WhatsApp e o cliente vê como vai ficar antes de você instalar.','Pones la medida, eliges el modelo y con Vidraceiro Pro armas el proyecto en 3D con el presupuesto calculado. Mandas el enlace por WhatsApp y tu cliente ve cómo va a quedar antes de que lo instales.'),
('Quero o Vidraceiro Pro','Quiero Vidraceiro Pro'),
('Ver como funciona','Ver cómo funciona'),
('<b>+3 mil vidraceiros</b>&nbsp;usando','<b>+3 mil vidrieros</b>&nbsp;ya lo usan'),
('Tudo pelo celular','Todo desde el celular'),
('<span><b>Aprovado</b>pelo link, no WhatsApp</span>','<span><b>Aprobado</b>por el enlace, en WhatsApp</span>'),
('aria-label="Projeto de box de canto girando em 3D no aplicativo"','aria-label="Proyecto de mampara de esquina girando en 3D en la app"'),
('aria-label="Modelos disponíveis"','aria-label="Modelos disponibles"'),
('<span>Box de banheiro</span><span>Janela de correr</span><span>Porta pivotante</span><span><em>Esquadria de alumínio</em></span><span>Sacada</span><span>Guarda-corpo</span><span>Espelho</span><span>Fachada</span><span>Divisória</span><span><em>e muito mais</em></span>','<span>Mampara de baño</span><span>Ventana corrediza</span><span>Puerta pivotante</span><span><em>Carpintería de aluminio</em></span><span>Cerramiento de balcón</span><span>Baranda</span><span>Espejo</span><span>Fachada</span><span>Divisoria</span><span><em>y mucho más</em></span>'),
('Se você é vidraceiro','Si eres vidriero'),
('Você conhece <span class="gold">essa história.</span>','Conoces <span class="gold">esta historia.</span>'),
('O serviço é bom, o preço é justo. Mesmo assim o orçamento não fecha. O problema não é você: é o jeito de mostrar.','Tu trabajo es bueno y tu precio es justo. Aun así, el presupuesto no se cierra. El problema no eres tú: es la forma de mostrarlo.'),
('01 · À NOITE</span><h3>Orçamento no caderno</h3><p>Medida, desenho, conta de cabeça. Você passa a noite nisso e o cliente nem entende o rabisco.','01 · DE NOCHE</span><h3>Presupuesto en el cuaderno</h3><p>Medida, dibujo, cuentas de cabeza. Te pasas la noche en eso y el cliente ni entiende el garabato.'),
('02 · NO WHATSAPP</span><h3>Visualizou e sumiu</h3><p>Manda o valor, aparecem os dois risquinhos azuis e mais nada. Nem um "vou pensar".','02 · EN WHATSAPP</span><h3>Lo vio y desapareció</h3><p>Mandas el precio, aparecen los dos tildes azules y nada más. Ni un "lo voy a pensar".'),
('03 · NA CONCORRÊNCIA</span><h3>Perdeu pra empresa grande</h3><p>Eles mandam o projeto bonito em 3D. Você manda um número. Adivinha quem fecha a obra?','03 · CONTRA LA COMPETENCIA</span><h3>Perdiste contra la empresa grande</h3><p>Ellos mandan el proyecto lindo en 3D. Tú mandas un número. ¿Adivina quién se queda con la obra?'),
('04 · NA OBRA</span><h3>Preço chutado</h3><p>Esqueceu um kit, uma ferragem, o deslocamento. O lucro some no meio da instalação.','04 · EN LA OBRA</span><h3>Precio a ojo</h3><p>Te olvidaste un kit, un herraje, el traslado. La ganancia se esfuma en medio de la instalación.'),
('<span class="tag">Como funciona</span>','<span class="tag">Cómo funciona</span>'),
('Três passos. <span class="gold">Poucos minutos.</span>','Tres pasos. <span class="gold">Pocos minutos.</span>'),
('<h3>Coloca a medida</h3>','<h3>Pones la medida</h3>'),
('Largura, altura e quantas peças. Arrasta a régua ou digita. O desenho técnico sai sozinho, com cada vidro medido.','Ancho, alto y cuántas piezas. Mueves la regla o lo escribes. El dibujo técnico sale solo, con cada vidrio medido.'),
('<h3>Escolhe o modelo</h3>','<h3>Eliges el modelo</h3>'),
('Box, janela, porta, sacada, guarda-corpo, espelho. Linha temperada ou esquadria de alumínio, cor do vidro e do kit, ferragem e muito mais.','Mampara, ventana, puerta, balcón, baranda, espejo. Línea templada o carpintería de aluminio, color del vidrio y del kit, herrajes y mucho más.'),
('<h3>Manda o link</h3>','<h3>Mandas el enlace</h3>'),
('O orçamento fica pronto com o projeto em 3D. Você copia a mensagem, manda no WhatsApp e o cliente abre no celular dele.','El presupuesto queda listo con el proyecto en 3D. Copias el mensaje, lo mandas por WhatsApp y tu cliente lo abre en su celular.'),
('<span class="tag">Modelos em 3D</span>','<span class="tag">Modelos en 3D</span>'),
('Tudo que você instala, <span class="teal">em 3D.</span>','Todo lo que instalas, <span class="teal">en 3D.</span>'),
('O cliente gira, abre a porta, troca a cor do vidro e vê o projeto no ambiente dele: banheiro, cozinha, varanda, fachada.','El cliente lo gira, abre la puerta, cambia el color del vidrio y ve el proyecto en su ambiente: baño, cocina, balcón, fachada.'),
('<b>Box de banheiro</b><span>4 folhas · 180 × 190 cm</span>','<b>Mampara de baño</b><span>4 hojas · 180 × 190 cm</span>'),
('<b>Janela de correr</b><span>4 folhas · cada vidro medido</span>','<b>Ventana corrediza</b><span>4 hojas · cada vidrio medido</span>'),
('<b>Porta de vidro</b><span>Stanley · 300 × 220 cm</span>','<b>Puerta de vidrio</b><span>Corrediza · 80 × 210 cm</span>'),
('<b>Envidraçamento de sacada</b><span>360 cm · cenário varanda</span>','<b>Cerramiento de balcón</b><span>360 cm · escenario balcón</span>'),
('<b>Guarda-corpo</b><span>Escada · laminado ou temperado</span>','<b>Baranda</b><span>Escalera · laminado o templado</span>'),
('<b>Espelho</b><span>119,5 × 86,5 cm · bisotê e LED</span>','<b>Espejo</b><span>Redondo · 70 cm · con LED</span>'),
('<b>Fachada de vidro</b>','<b>Fachada de vidrio</b>'),
('<b>Box de canto</b>','<b>Mampara de esquina</b>'),
('<span class="tag">Muito além do 3D</span>','<span class="tag">Mucho más que 3D</span>'),
('A vidraçaria inteira <span class="gold">no seu bolso.</span>','Toda tu vidriería <span class="gold">en el bolsillo.</span>'),
('Do orçamento ao pedido pra temperadora, cada aba resolve uma dor do seu dia a dia.','Del presupuesto al pedido a la templadora, cada pestaña te resuelve un dolor de cabeza del día a día.'),
('<span class="k">Orçamento</span><h3>O preço sai calculado</h3><p>Vidro, kit, ferragem, deslocamento, desconto, prazo, validade e forma de pagamento. Você monta até opções diferentes pro cliente escolher.','<span class="k">Presupuesto</span><h3>El precio sale calculado</h3><p>Vidrio, kit, herrajes, traslado, descuento, plazo, validez y forma de pago. Hasta puedes armar opciones distintas para que el cliente elija.'),
('<span class="k">Lucro</span><h3>Você sabe quanto ganha</h3><p>Custo do vidro, kit, insumos, reserva pra quebra e a sua margem, antes de passar o preço.','<span class="k">Ganancia</span><h3>Sabes cuánto ganas</h3><p>Costo del vidrio, kit, insumos, reserva por rotura y tu margen, antes de pasar el precio.'),
('<span class="k">Temperadora</span><h3>Pedido do vidro pronto</h3><p>A medida de cada vidro já calculada pra mandar pra temperadora, sem refazer conta.','<span class="k">Templadora</span><h3>Pedido del vidrio listo</h3><p>La medida de cada vidrio ya calculada para mandar a la templadora, sin rehacer cuentas.'),
('<span class="k">PDF</span><h3>Proposta com a sua marca</h3><p>Orçamento em PDF com a logo da sua vidraçaria, os projetos e o valor de cada opção.','<span class="k">PDF</span><h3>Propuesta con tu marca</h3><p>Presupuesto en PDF con el logo de tu vidriería, los proyectos y el valor de cada opción.'),
('<span class="k">Painel</span><h3>Nenhum orçamento esquecido</h3><p>Quanto está em aberto, quem não respondeu e quanto você fechou no mês, numa tela só.','<span class="k">Panel</span><h3>Ningún presupuesto olvidado</h3><p>Cuánto está abierto, quién no respondió y cuánto cerraste en el mes, en una sola pantalla.'),
('<span class="k">Obras e serviços</span><h3>Da medição à instalação</h3><p>Agenda de medição e instalação, checklist da obra, fotos, pagamentos e serviços avulsos como película, troca de roldana e regulagem.','<span class="k">Obras y servicios</span><h3>De la medición a la instalación</h3><p>Agenda de medición e instalación, checklist de la obra, fotos, pagos y servicios sueltos como película, cambio de ruedas y regulación.'),
('<span class="tag">Do lado do seu cliente</span>','<span class="tag">Del lado de tu cliente</span>'),
('Ele abre o link, gira <span class="gold">e aprova.</span>','Abre el enlace, lo gira <span class="gold">y lo aprueba.</span>'),
('aria-label="Exemplo de conversa no WhatsApp"','aria-label="Ejemplo de conversación en WhatsApp"'),
('<b>Sr. Carlos</b>','<b>Don Carlos</b>'),
('<b>Proposta para Carlos</b><small>Box frontal 2 folhas · Vidraçaria Boa Vista</small>','<b>Propuesta para Carlos</b><small>Mampara frontal 2 hojas · Vidriería Buena Vista</small>'),
('Olá, Sr. Carlos! Preparei o seu orçamento com o projeto em 3D. Abre o link pra girar e ver como vai ficar:','¡Hola, don Carlos! Le preparé su presupuesto con el proyecto en 3D. Abra el enlace para girarlo y ver cómo va a quedar:'),
('Nossa! Dá até pra girar? É assim que vai ficar meu banheiro?','¡Qué bárbaro! ¿Hasta se puede girar? ¿Así va a quedar mi baño?'),
('Pode fazer. Fechado!','Hágalo nomás. ¡Trato hecho!'),
('<b>Sem baixar nada.</b> O cliente abre no navegador do celular.','<b>Sin descargar nada.</b> El cliente lo abre en el navegador del celular.'),
('<b>Opções lado a lado.</b> Ele compara as opções que você montou e escolhe a dele.','<b>Opciones lado a lado.</b> Compara las opciones que armaste y elige la suya.'),
('<b>Aprovação com um toque.</b> Ele escolhe a opção e aprova pelo link.','<b>Aprobación con un toque.</b> Elige la opción y la aprueba por el enlace.'),
('<span class="stamp">APROVADO</span>','<span class="stamp">APROBADO</span>'),
('<span class="tag">Quem já usa</span>','<span class="tag">Quienes ya lo usan</span>'),
('Vidraceiro falando <span class="teal">pra vidraceiro.</span>','Vidrieros hablando <span class="teal">a vidrieros.</span>'),
('Áudios e mensagens que chegaram no nosso WhatsApp, do jeito que chegaram. Toque pra ouvir.','Vidraceiro Pro nació en Brasil, donde ya lo usan más de 3 mil vidrieros. Estos son audios y mensajes reales que nos llegaron por WhatsApp, en portugués, tal cual llegaron. Toca para escuchar.'),
('aria-label="Ouvir o depoimento da G5 Vidros com som"','aria-label="Escuchar el testimonio de G5 Vidros con sonido"'),
('🔊 Toque pra ouvir o áudio','🔊 Toca para escuchar el audio'),
('★ Depoimento em destaque','★ Testimonio destacado'),
('São Mateus · Zona Leste de São Paulo','São Mateus · São Paulo, Brasil'),
('“A maioria dos clientes a gente ganha com os olhos. Ele vê o projeto, já se empolga e já fecha.”','“A la mayoría de los clientes los ganamos por los ojos. Ve el proyecto, se entusiasma y ya cierra.”'),
('“Eu super indico.”','“Lo recomiendo muchísimo.”'),
('Ele mesmo se apresentou no áudio, com o nome da vidraçaria e o bairro. Aperte o play e ouça do jeito que chegou no nosso WhatsApp.','Él mismo se presentó en el audio, con el nombre de su vidriería y su barrio (en portugués). Dale play y escúchalo tal cual nos llegó por WhatsApp.'),
('E não é só ele. <b class="dsk">Arraste pro lado</b><b class="mob">Toque em cada um</b> e ouça outros vidraceiros de todo o Brasil:','Y no es solo él. <b class="dsk">Desliza hacia el lado</b><b class="mob">Toca cada uno</b> y escucha a otros vidrieros de todo Brasil:'),
('aria-label="Ouvir o depoimento"','aria-label="Escuchar el testimonio"'),
('Áudio real no WhatsApp','Audio real de WhatsApp'),
('Print real do WhatsApp','Captura real de WhatsApp'),
('aria-label="Depoimento anterior"','aria-label="Testimonio anterior"'),
('<span>Mais depoimentos</span>','<span>Más testimonios</span>'),
('aria-label="Próximo depoimento"','aria-label="Próximo testimonio"'),
('<span class="tag">Planos</span>','<span class="tag">Planes</span>'),
('Comece hoje. <span class="gold">Feche o próximo em 3D.</span>','Empieza hoy. <span class="gold">Cierra el próximo en 3D.</span>'),
('Os dois planos liberam todas as funções. Muda só quantos aparelhos usam a conta.','Los dos planes incluyen todas las funciones. Solo cambia cuántos dispositivos usan la cuenta.'),
('aria-label="Forma de cobrança"','aria-label="Forma de cobro"'),
('aria-pressed="true">Mensal</button>','aria-pressed="true">Mensual</button>'),
('aria-pressed="false">Anual <em>economize</em></button>','aria-pressed="false">Anual <em>ahorra</em></button>'),
('<p class="who">Pra quem toca a vidraçaria sozinho</p>','<p class="who">Para quien lleva la vidriería solo</p>'),
('<span class="cur">R$</span><span class="val" data-m="89,90" data-a="54,75">89,90</span><span class="per">/mês</span></div><p class="price-sub" data-m="" data-a="R$ 657 por ano · economia de R$ 421,80"></p>','<span class="cur">US$</span><span class="val" data-m="14.99" data-a="10.75">14.99</span><span class="per">/mes</span></div><p class="price-sub" data-m="" data-a="US$ 129 al año · ahorras US$ 50.88"></p>'),
('<li><svg><use href="#i-check"/></svg>Todos os projetos em 3D</li>','<li><svg><use href="#i-check"/></svg>Todos los proyectos en 3D</li>'),
('<li><svg><use href="#i-check"/></svg>Orçamento, lucro e PDF</li>','<li><svg><use href="#i-check"/></svg>Presupuesto, ganancia y PDF</li>'),
('<li><svg><use href="#i-check"/></svg>Link pro cliente aprovar</li>','<li><svg><use href="#i-check"/></svg>Enlace para que el cliente apruebe</li>'),
('<li><svg><use href="#i-check"/></svg>Pedido pra temperadora</li>','<li><svg><use href="#i-check"/></svg>Pedido a la templadora</li>'),
('<li><svg><use href="#i-check"/></svg>Suporte pelo WhatsApp</li>','<li><svg><use href="#i-check"/></svg>Soporte por WhatsApp</li>'),
('<li><svg><use href="#i-check"/></svg>1 celular + 1 computador</li>','<li><svg><use href="#i-check"/></svg>1 celular + 1 computadora</li>'),
('data-pick="individual">Assinar o Individual</button>','data-pick="individual">Suscribirme al Individual</button>'),
('<span class="ribbon">Pra vidraçaria com equipe</span>','<span class="ribbon">Para vidrierías con equipo</span>'),
('<p class="who">Você, o medidor e o instalador na mesma conta</p>','<p class="who">Tú, el medidor y el instalador en la misma cuenta</p>'),
('<span class="cur">R$</span><span class="val" data-m="119,90" data-a="83,08">119,90</span><span class="per">/mês</span></div><p class="price-sub" data-m="" data-a="R$ 997 por ano · economia de R$ 441,80"></p>','<span class="cur">US$</span><span class="val" data-m="19.99" data-a="16.42">19.99</span><span class="per">/mes</span></div><p class="price-sub" data-m="" data-a="US$ 197 al año · ahorras US$ 42.88"></p>'),
('<li><svg><use href="#i-check"/></svg>Tudo do Individual</li>','<li><svg><use href="#i-check"/></svg>Todo lo del Individual</li>'),
('<li><svg><use href="#i-check"/></svg>Celulares e computadores sem limite</li>','<li><svg><use href="#i-check"/></svg>Celulares y computadoras sin límite</li>'),
('<li><svg><use href="#i-check"/></svg>Ideal pra quem tem medidor e instalador</li>','<li><svg><use href="#i-check"/></svg>Ideal si tienes medidor e instalador</li>'),
('data-pick="equipe">Assinar o Equipe</button>','data-pick="equipe">Suscribirme al Equipo</button>'),
('<h3>Equipe</h3>','<h3>Equipo</h3>'),
('<span><svg><use href="#i-lock"/></svg>Pagamento seguro</span><span><svg><use href="#i-card"/></svg>Cartão de crédito</span><span><svg><use href="#i-pix"/></svg>Pix</span><span><svg><use href="#i-check"/></svg>Acesso na hora, por e-mail</span><span><svg><use href="#i-phone"/></svg>Suporte no WhatsApp: seg a sex, das 9h às 20h</span>','<span><svg><use href="#i-lock"/></svg>Pago seguro</span><span><svg><use href="#i-card"/></svg>Tarjeta de crédito o débito</span><span><svg><use href="#i-check"/></svg>Acceso en el momento, por correo</span><span><svg><use href="#i-phone"/></svg>Soporte por WhatsApp: lunes a viernes</span>'),
('<span class="big">1 box</span><p>Um box de banheiro custa pro seu cliente entre <b>R$ 1.200 e R$ 2.300</b>. <b>Um único box a mais no ano</b> já paga o plano anual inteiro.</p>','<span class="big">1 mampara</span><p>Una mampara de baño le cuesta a tu cliente entre <b>US$ 250 y US$ 450</b>. <b>Una sola mampara más en el año</b> ya paga el plan anual completo.</p>'),
('aria-label="Selo de garantia de 7 dias"','aria-label="Sello de garantía de 7 días"'),
('GARANTIA INCONDICIONAL · RISCO ZERO · ','GARANTÍA INCONDICIONAL · RIESGO CERO · '),
('font-size="14" fill="#1b1404">DIAS</text>','font-size="14" fill="#1b1404">DÍAS</text>'),
('Use 7 dias. <span class="gold">Se não gostar, devolvemos tudo.</span>','Úsalo 7 días. <span class="gold">Si no te gusta, te devolvemos todo.</span>'),
('Assina, monta seus projetos, manda pros seus clientes. Se em 7 dias achar que não vale, pede o reembolso e recebe 100% do valor de volta. Sem pergunta.','Te suscribes, armas tus proyectos y se los mandas a tus clientes. Si en 7 días sientes que no vale la pena, pides el reembolso y recibes el 100% de vuelta. Sin preguntas.'),
('<span class="tag">Dúvidas</span><h2>Perguntas que todo vidraceiro faz</h2>','<span class="tag">Dudas</span><h2>Preguntas que todo vidriero hace</h2>'),
('<summary>Preciso saber mexer em programa de computador?</summary><p>Não. Se você usa WhatsApp, usa o Vidraceiro Pro. É tudo no celular: coloca a medida, escolhe o modelo e o app faz o resto. E tem aula de como usar dentro do app.</p>','<summary>¿Tengo que saber usar programas de computadora?</summary><p>No. Si usas WhatsApp, puedes usar Vidraceiro Pro. Es todo en el celular: pones la medida, eliges el modelo y la app calcula el resto. Y adentro tienes una clase en video de cómo usarla.</p>'),
('<summary>Funciona pra esquadria de alumínio?</summary><p>Sim. Em cada projeto você escolhe linha temperada ou esquadria de alumínio, com as linhas mais usadas, como Linha 25, Suprema e Gold.</p>','<summary>¿Sirve para carpintería de aluminio?</summary><p>Sí. En cada proyecto eliges línea templada o carpintería de aluminio, con las líneas más usadas, y puedes crear tu propia línea con el precio de tu proveedor.</p>'),
('<summary>O meu cliente precisa baixar alguma coisa?</summary><p>Não. Ele recebe um link no WhatsApp, abre no celular, gira o projeto em 3D e aprova ali mesmo.</p>','<summary>¿Mi cliente tiene que descargar algo?</summary><p>No. Recibe un enlace por WhatsApp, lo abre en el celular, gira el proyecto en 3D y lo aprueba ahí mismo.</p>'),
('<summary>Funciona no celular e no computador?</summary><p>Sim, nos dois. No plano Individual vale 1 celular e 1 computador. No plano Equipe, aparelhos sem limite.</p>','<summary>¿Funciona en el celular y en la computadora?</summary><p>Sí, en los dos. El plan Individual vale para 1 celular y 1 computadora. El plan Equipo, para dispositivos sin límite.</p>'),
('<summary>Como recebo o acesso depois de pagar?</summary><p>Na hora. Você recebe no e-mail o link pra criar sua senha e já começa a usar.</p>','<summary>¿Cómo recibo el acceso después de pagar?</summary><p>En el momento. Te llegan al correo los datos para entrar y ya empiezas a usarla.</p>'),
('<summary>E se eu não gostar?</summary><p>Você tem 7 dias de garantia. Pede o reembolso nesse prazo e recebe todo o valor de volta.</p>','<summary>¿Y si no me gusta?</summary><p>Tienes 7 días de garantía. Pides el reembolso en ese plazo y te devolvemos todo el dinero.</p>'),
('<summary>Tem suporte?</summary><p>Tem. O suporte é pelo WhatsApp, de segunda a sexta, das 9h às 20h, direto no botão de suporte do app. Também dá pra falar pelo e-mail suportevidraceiropro@gmail.com.</p>','<summary>¿Tiene soporte?</summary><p>Sí. El soporte es por WhatsApp, de lunes a viernes, directo desde el botón de Soporte de la app. También puedes escribir al correo suportevidraceiropro@gmail.com.</p>'),
('<summary>','<summary>',),
('<span class="tag">Última pergunta</span>','<span class="tag">Última pregunta</span>'),
('Seu concorrente já manda em 3D. <span class="gold">E você?</span>','Tu competencia ya manda en 3D. <span class="gold">¿Y tú?</span>'),
('O próximo orçamento que você mandar pode ser o primeiro que o cliente aprova na hora.','El próximo presupuesto que mandes puede ser el primero que tu cliente aprueba en el momento.'),
('<span>Suporte: suportevidraceiropro@gmail.com</span>','<span>Soporte: suportevidraceiropro@gmail.com</span>'),
('<b>a partir de R$ 89,90/mês</b>','<b>desde US$ 14.99/mes</b>'),
('href="#planos" tabindex="-1">Assinar</a>','href="#planos" tabindex="-1">Suscribirme</a>'),
('aria-label="Fechar">&times;</button>','aria-label="Cerrar">&times;</button>'),
('<span class="tag" id="ps-tag">Plano Individual</span>','<span class="tag" id="ps-tag">Plan Individual</span>'),
('<h3 id="ps-tit">Como você quer pagar?</h3>','<h3 id="ps-tit">¿Cómo quieres pagar?</h3>'),
('<b>Cartão de crédito</b></span><span class="ps-v" id="ps-cv">R$ 89,90<i>/mês</i></span>','<b>Tarjeta</b></span><span class="ps-v" id="ps-cv">US$ 14.99<i>/mes</i></span>'),
('<p class="ps-fine">Pagamento seguro · acesso na hora, por e-mail · 7 dias de garantia</p>','<p class="ps-fine">Pago seguro · acceso en el momento, por correo · 7 días de garantía</p>'),
("say('Não deu pra abrir o pagamento. Tente de novo.')","say('No se pudo abrir el pago. Inténtalo de nuevo.')"),
("say('Sem conexão. Tente de novo.')","say('Sin conexión. Inténtalo de nuevo.')"),
("b.innerHTML = 'Abrindo o pagamento…'","b.innerHTML = 'Abriendo el pago…'"),
]
T.append(('7 dias de garantia','7 días de garantía'))
T+= [('alt="Conversa no WhatsApp: acabei de comprar, tô me divertindo fazendo orçamento, parabéns está ótimo"','alt="Conversación de WhatsApp (en portugués): acabo de comprar, me estoy divirtiendo haciendo presupuestos, felicitaciones, está excelente"'),
('alt="Conversa no WhatsApp: irmão, ficou top demais, cara. Vocês é diferenciado. Parabéns"','alt="Conversación de WhatsApp (en portugués): hermano, quedó buenísimo. Ustedes son diferentes. Felicitaciones"'),
('alt="Conversa no WhatsApp: muito top esse aplicativo, parabéns"','alt="Conversación de WhatsApp (en portugués): muy buena esta aplicación, felicitaciones"'),
("Não deu pra tocar aqui. Toque de novo.","No se pudo reproducir aquí. Toca de nuevo."),
("psVolta = b; ps.hidden = false;","const cb = document.getElementById('ps-cartao'); cb.dataset.plan = pl; const t0 = b.innerHTML; b.innerHTML = 'Abriendo el pago…'; setTimeout(() => { b.innerHTML = t0; }, 3000); cb.click(); return;\n    psVolta = b; ps.hidden = false;"),
]
for a,b in T: rep(a,b)
# Pix fora (só cartão em dólar)
s=re.sub(r'\s*<button type="button" class="ps-op" data-plan="individual" data-metodo="pix" id="ps-pix">.*?</button>','',s,flags=re.S)
# preços em dólar no código
rep("""const PRECO = {individual:{nome:'Individual', mensal:{c:'89,90', p:'99,90'}, anual:{c:'657', p:'657'}},
                 equipe:{nome:'Equipe', mensal:{c:'119,90', p:'129,90'}, anual:{c:'997', p:'997'}}};""","""const PRECO = {individual:{nome:'Individual', mensal:{c:'14.99'}, anual:{c:'129'}},
                 equipe:{nome:'Equipo', mensal:{c:'19.99'}, anual:{c:'197'}}};""")
rep("document.getElementById('ps-tag').textContent = 'Plano ' + P.nome + (an ? ' · anual' : ' · mensal');","document.getElementById('ps-tag').textContent = 'Plan ' + P.nome + (an ? ' · anual' : ' · mensual');")
rep("document.getElementById('ps-cv').innerHTML = 'R$ ' + v.c + '<i>' + (an ? '/ano' : '/mês') + '</i>';","document.getElementById('ps-cv').innerHTML = 'US$ ' + v.c + '<i>' + (an ? '/año' : '/mes') + '</i>';")
rep("document.getElementById('ps-pv').innerHTML = 'R$ ' + v.p + '<i>' + (an ? '/ano' : '/mês') + '</i>';\n","")
rep("{currency:'BRL', content_name:","{currency:'USD', content_name:")
rep("if (!utm.sck) utm.sck = 'pagina-vendas';","if (!utm.sck) utm.sck = 'pagina-latam';")
# pagamento: links da Stripe em dólar (Latam). Enquanto não tiver link, avisa.
rep("    fetch(FN, { method: 'POST', headers: { 'Content-Type': 'application/json', apikey: KEY },","""    const LK = (PAGO_LATAM[b.dataset.plan] || {})[cycle];
    if (LK) { const u = new URL(LK); u.searchParams.set('locale', 'es'); if (utm.utm_campaign) u.searchParams.set('utm_campaign', utm.utm_campaign); if (utm.utm_content) u.searchParams.set('utm_content', utm.utm_content); location.href = u.toString(); setTimeout(volta, 8000); return; }
    if (!FN_LATAM) { volta(); say('El pago estará disponible muy pronto.'); return; }
    fetch(FN_LATAM, { method: 'POST', headers: { 'Content-Type': 'application/json', apikey: KEY },""")
rep("body: JSON.stringify({ plano: b.dataset.plan, metodo: b.dataset.metodo || 'cartao', periodo: cycle, utm, funil: FUNIL }) })","body: JSON.stringify({ plano: b.dataset.plan, metodo: 'cartao', periodo: cycle, moeda: 'usd', lang: 'es', utm, funil: FUNIL }) })")
rep("const FN = 'https://mffrtkdxldcgcatsqgnj.supabase.co/functions/v1/compra-site', KEY =","""/* LATAM (dólar): links de pagamento da Stripe do Vidraceiro Pro por plano e ciclo. Vazio = ainda não configurado. */
const PAGO_LATAM = {};  /* 13/12: pagamento pela função compra-latam (preço novo); os links antigos US$ 17,90/23,90 não são mais usados */
const FN_LATAM = 'https://mffrtkdxldcgcatsqgnj.supabase.co/functions/v1/compra-latam';
const KEY_LATAM_COMENT = 'a mesma chave publica do Supabase', KEY =""")
# 13/12/2026 (Pietro): na página em espanhol sai a seção de depoimentos (os áudios e prints são em português)
s=re.sub(r'\n?<section id="depoimentos".*?</section>\n?','\n',s,count=1,flags=re.S)
s=s.replace("document.getElementById('tprev').onclick = () => tgo(-1);","if (trail) document.getElementById('tprev').onclick = () => tgo(-1);",1)
s=s.replace("document.getElementById('tnext').onclick = () => tgo(1);","if (trail) document.getElementById('tnext').onclick = () => tgo(1);",1)
# 13/12/2026 (Pietro): página em espanhol com o pixel PRÓPRIO do Latam (Vidraceiro Pro ES), não os do Brasil.
# radar.js manda PageView, InitiateCheckout (USD) e a visita; o pixel antigo e o IC da própria página saem (senão conta em dobro).
rep('<script src="/radar.js" data-pixels="1447247143568249"></script>','<script src="/radar.js" data-pixels="1743506230522709" data-moeda="USD"></script>')
s=re.sub(r'<!-- Utmify: pixel de conversão do Vidraceiro Pro -->\n<!-- Meta: pixel antigo.*?</noscript>\n','',s,count=1,flags=re.S)
s=re.sub(r"\n[ \t]*try \{ if \(window\.fbq\) fbq\('trackSingle', '1586880086287607', 'InitiateCheckout'.*?catch\(e\) \{\}",'',s,count=1)
assert '1586880086287607' not in s and '1447247143568249' not in s, 'sobrou pixel do Brasil'
open(R+'/public/es/index.html','w',encoding='utf-8').write(s)
# avisa se sobrou português visível
import html
txt=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S);txt=re.sub(r'<[^>]+>',' ',txt)
sus=re.findall(r'\b(você|não|pra|orçamento|vidraçaria|cliente vê|mês|ção|ões|Assinar|Pagamento|grátis)\b',txt)
print('ok', len(s), 'suspeitos:', sorted(set(sus)))
