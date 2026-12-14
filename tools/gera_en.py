# Gera a página de vendas em INGLÊS (public/en/index.html) a partir da página em espanhol (public/es/index.html).
# 13/12/2026 (Pietro): mesma oferta, preços em dólar (Individual US$ 14,99 · Team US$ 19,99 · anual 129 / 197),
# pagamento pela função compra-latam com lang "en". Rodar DEPOIS do tools/gera_es.py.
import re, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(R + '/public/es/index.html', encoding='utf-8').read()

# textos visíveis (nó de texto inteiro, sem espaços nas pontas)
T = {
"Proyecto 3D · Presupuesto · Enlace para el cliente": "3D project · Quote · Link for your client",
"Para quien trabaja con vidrio y aluminio": "For glass and aluminum installers",
"Muestra el proyecto en 3D.": "Show the project in 3D.",
"Cierra en el momento.": "Close the deal on the spot.",
"Pones la medida, eliges el modelo y con Vidraceiro Pro armas el proyecto en 3D con el presupuesto calculado. Mandas el enlace por WhatsApp y tu cliente ve cómo va a quedar antes de que lo instales.": "Enter the size, pick the model and with Vidraceiro Pro you build the 3D project with the quote already calculated. Send the link by WhatsApp and your client sees how it will look before you install it.",
"Quiero Vidraceiro Pro": "I want Vidraceiro Pro",
"Ver cómo funciona": "See how it works",
"+3 mil vidrieros": "3,000+ glaziers",
"&nbsp;ya lo usan": "&nbsp;already use it",
"Todo desde el celular": "All from your phone",
"7 días de garantía": "7-day guarantee",
"Aprobado": "Approved",
"por el enlace, en WhatsApp": "through the link, on WhatsApp",
"Mampara de baño": "Shower enclosure",
"Ventana corrediza": "Sliding window",
"Puerta pivotante": "Pivot door",
"Carpintería de aluminio": "Aluminum frames",
"Cerramiento de balcón": "Balcony enclosure",
"Baranda": "Glass railing",
"Espejo": "Mirror",
"Fachada": "Storefront",
"Divisoria": "Partition",
"y mucho más": "and much more",
"Si eres vidriero": "If you're a glazier",
"Conoces": "You know",
"esta historia.": "this story.",
"Tu trabajo es bueno y tu precio es justo. Aun así, el presupuesto no se cierra. El problema no eres tú: es la forma de mostrarlo.": "Your work is good and your price is fair. Still, the quote doesn't close. The problem isn't you: it's how you show it.",
"01 · DE NOCHE": "01 · AT NIGHT",
"Presupuesto en el cuaderno": "Quotes in a notebook",
"Medida, dibujo, cuentas de cabeza. Te pasas la noche en eso y el cliente ni entiende el garabato.": "Measurements, sketches, math in your head. You spend the night on it and the client can't even read the scribble.",
"02 · EN WHATSAPP": "02 · ON WHATSAPP",
"Lo vio y desapareció": "Seen, then gone",
"Mandas el precio, aparecen los dos tildes azules y nada más. Ni un \"lo voy a pensar\".": "You send the price, the two blue checks show up and that's it. Not even an \"I'll think about it\".",
"03 · CONTRA LA COMPETENCIA": "03 · AGAINST THE COMPETITION",
"Perdiste contra la empresa grande": "You lost to the big company",
"Ellos mandan el proyecto lindo en 3D. Tú mandas un número. ¿Adivina quién se queda con la obra?": "They send a beautiful 3D project. You send a number. Guess who gets the job?",
"04 · EN LA OBRA": "04 · ON THE JOB",
"Precio a ojo": "Guessing the price",
"Te olvidaste un kit, un herraje, el traslado. La ganancia se esfuma en medio de la instalación.": "You forgot a kit, a fitting, the travel. The profit disappears in the middle of the install.",
"Cómo funciona": "How it works",
"Tres pasos.": "Three steps.",
"Pocos minutos.": "A few minutes.",
"Pones la medida": "Enter the size",
"Ancho, alto y cuántas piezas. Mueves la regla o lo escribes. El dibujo técnico sale solo, con cada vidrio medido.": "Width, height and how many panels. Slide the ruler or type it. The technical drawing is made for you, with every glass panel measured.",
"Eliges el modelo": "Pick the model",
"Mampara, ventana, puerta, balcón, baranda, espejo. Línea templada o carpintería de aluminio, color del vidrio y del kit, herrajes y mucho más.": "Shower, window, door, balcony, railing, mirror. Tempered glass or aluminum frames, glass and hardware color, fittings and much more.",
"Mandas el enlace": "Send the link",
"El presupuesto queda listo con el proyecto en 3D. Copias el mensaje, lo mandas por WhatsApp y tu cliente lo abre en su celular.": "The quote is ready with the 3D project. Copy the message, send it by WhatsApp and your client opens it on their phone.",
"Modelos en 3D": "3D models",
"Todo lo que instalas,": "Everything you install,",
"en 3D.": "in 3D.",
"El cliente lo gira, abre la puerta, cambia el color del vidrio y ve el proyecto en su ambiente: baño, cocina, balcón, fachada.": "The client rotates it, opens the door, changes the glass color and sees the project in its room: bathroom, kitchen, balcony, storefront.",
"4 hojas · 180 × 190 cm": "4 panels · 180 × 190 cm",
"4 hojas · cada vidrio medido": "4 panels · every glass measured",
"Puerta de vidrio": "Glass door",
"Corrediza · 80 × 210 cm": "Sliding · 80 × 210 cm",
"360 cm · escenario balcón": "360 cm · balcony scene",
"Escalera · laminado o templado": "Stairs · laminated or tempered",
"Redondo · 70 cm · con LED": "Round · 70 cm · with LED",
"Fachada de vidrio": "Glass storefront",
"Mampara de esquina": "Corner shower",
"Mucho más que 3D": "Much more than 3D",
"Toda tu vidriería": "Your whole glass shop",
"en el bolsillo.": "in your pocket.",
"Del presupuesto al pedido a la templadora, cada pestaña te resuelve un dolor de cabeza del día a día.": "From the quote to the order for the glass supplier, every tab solves an everyday headache.",
"Presupuesto": "Quote",
"El precio sale calculado": "The price is calculated for you",
"Vidrio, kit, herrajes, traslado, descuento, plazo, validez y forma de pago. Hasta puedes armar opciones distintas para que el cliente elija.": "Glass, kit, fittings, travel, discount, lead time, validity and payment terms. You can even build different options for the client to choose.",
"Ganancia": "Profit",
"Sabes cuánto ganas": "You know how much you make",
"Costo del vidrio, kit, insumos, reserva por rotura y tu margen, antes de pasar el precio.": "Glass cost, kit, supplies, breakage reserve and your margin, before you give the price.",
"Templadora": "Glass supplier",
"Pedido del vidrio listo": "Glass order ready",
"La medida de cada vidrio ya calculada para mandar a la templadora, sin rehacer cuentas.": "Every glass size already calculated to send to the tempering supplier, no redoing the math.",
"Propuesta con tu marca": "Proposal with your brand",
"Presupuesto en PDF con el logo de tu vidriería, los proyectos y el valor de cada opción.": "PDF quote with your shop's logo, the projects and the price of each option.",
"Panel": "Dashboard",
"Ningún presupuesto olvidado": "No quote forgotten",
"Cuánto está abierto, quién no respondió y cuánto cerraste en el mes, en una sola pantalla.": "What's open, who didn't reply and how much you closed this month, on one screen.",
"Obras y servicios": "Jobs and services",
"De la medición a la instalación": "From measuring to installing",
"Agenda de medición e instalación, checklist de la obra, fotos, pagos y servicios sueltos como película, cambio de ruedas y regulación.": "Measuring and install schedule, job checklist, photos, payments and small services like window film, roller replacement and adjustments.",
"Del lado de tu cliente": "On your client's side",
"Abre el enlace, lo gira": "Opens the link, rotates it",
"y lo aprueba.": "and approves it.",
"Don Carlos": "Mr. Carlos",
"online": "online",
"Propuesta para Carlos": "Proposal for Carlos",
"Mampara frontal 2 hojas · Vidriería Buena Vista": "2-panel front shower · Clear View Glass",
"¡Hola, don Carlos! Le preparé su presupuesto con el proyecto en 3D. Abra el enlace para girarlo y ver cómo va a quedar:": "Hi Mr. Carlos! I prepared your quote with the 3D project. Open the link to rotate it and see how it will look:",
"¡Qué bárbaro! ¿Hasta se puede girar? ¿Así va a quedar mi baño?": "Wow! I can even rotate it? So that's how my bathroom will look?",
"Hágalo nomás. ¡Trato hecho!": "Go ahead. It's a deal!",
"Sin descargar nada.": "Nothing to download.",
"El cliente lo abre en el navegador del celular.": "The client opens it in the phone's browser.",
"Opciones lado a lado.": "Options side by side.",
"Compara las opciones que armaste y elige la suya.": "Compares the options you built and picks one.",
"Aprobación con un toque.": "One-tap approval.",
"Elige la opción y la aprueba por el enlace.": "Picks the option and approves it through the link.",
"APROBADO": "APPROVED",
"Planes": "Plans",
"Empieza hoy.": "Start today.",
"Cierra el próximo en 3D.": "Close the next one in 3D.",
"Los dos planes incluyen todas las funciones. Solo cambia cuántos dispositivos usan la cuenta.": "Both plans include every feature. The only difference is how many devices use the account.",
"Mensual": "Monthly",
"Anual": "Yearly",
"ahorra": "save",
"Para quien lleva la vidriería solo": "For the one-person glass shop",
"/mes": "/mo",
"Todos los proyectos en 3D": "All 3D projects",
"Presupuesto, ganancia y PDF": "Quote, profit and PDF",
"Enlace para que el cliente apruebe": "Link for the client to approve",
"Pedido a la templadora": "Order for the glass supplier",
"Soporte por WhatsApp": "WhatsApp support",
"1 celular + 1 computadora": "1 phone + 1 computer",
"Suscribirme al Individual": "Get Individual",
"Para vidrierías con equipo": "For shops with a team",
"Equipo": "Team",
"Tú, el medidor y el instalador en la misma cuenta": "You, your measurer and your installer on one account",
"Todo lo del Individual": "Everything in Individual",
"Celulares y computadoras sin límite": "Unlimited phones and computers",
"Ideal si tienes medidor e instalador": "Ideal if you have a measurer and installer",
"Suscribirme al Equipo": "Get Team",
"Pago seguro": "Secure payment",
"Tarjeta de crédito o débito": "Credit or debit card",
"Acceso en el momento, por correo": "Instant access, by email",
"Soporte por WhatsApp: lunes a viernes": "WhatsApp support: Monday to Friday",
"1 mampara": "1 shower",
"Una mampara de baño le cuesta a tu cliente entre": "A shower enclosure costs your client between",
"US$ 250 y US$ 450": "US$ 250 and US$ 450",
"Una sola mampara más en el año": "Just one more shower a year",
"ya paga el plan anual completo.": "already pays for the whole yearly plan.",
"GARANTÍA INCONDICIONAL · RIESGO CERO ·": "UNCONDITIONAL GUARANTEE · ZERO RISK ·",
"DÍAS": "DAYS",
"Úsalo 7 días.": "Use it for 7 days.",
"Si no te gusta, te devolvemos todo.": "If you don't like it, you get all your money back.",
"Te suscribes, armas tus proyectos y se los mandas a tus clientes. Si en 7 días sientes que no vale la pena, pides el reembolso y recibes el 100% de vuelta. Sin preguntas.": "Subscribe, build your projects and send them to your clients. If within 7 days you feel it's not worth it, ask for a refund and get 100% back. No questions asked.",
"Dudas": "FAQ",
"Preguntas que todo vidriero hace": "Questions every glazier asks",
"¿Tengo que saber usar programas de computadora?": "Do I need to know computer software?",
"No. Si usas WhatsApp, puedes usar Vidraceiro Pro. Es todo en el celular: pones la medida, eliges el modelo y la app calcula el resto. Y adentro tienes una clase en video de cómo usarla.": "No. If you use WhatsApp, you can use Vidraceiro Pro. It's all on your phone: enter the size, pick the model and the app calculates the rest. And inside there's a video lesson on how to use it.",
"¿Sirve para carpintería de aluminio?": "Does it work for aluminum frames?",
"Sí. En cada proyecto eliges línea templada o carpintería de aluminio, con las líneas más usadas, y puedes crear tu propia línea con el precio de tu proveedor.": "Yes. In every project you choose tempered glass or aluminum frames, with the most used profile lines, and you can create your own line with your supplier's prices.",
"¿Mi cliente tiene que descargar algo?": "Does my client have to download anything?",
"No. Recibe un enlace por WhatsApp, lo abre en el celular, gira el proyecto en 3D y lo aprueba ahí mismo.": "No. They get a link by WhatsApp, open it on their phone, rotate the 3D project and approve it right there.",
"¿Funciona en el celular y en la computadora?": "Does it work on phone and computer?",
"Sí, en los dos. El plan Individual vale para 1 celular y 1 computadora. El plan Equipo, para dispositivos sin límite.": "Yes, both. The Individual plan covers 1 phone and 1 computer. The Team plan, unlimited devices.",
"¿Cómo recibo el acceso después de pagar?": "How do I get access after paying?",
"En el momento. Te llegan al correo los datos para entrar y ya empiezas a usarla.": "Instantly. Your login details arrive by email and you can start right away.",
"¿Y si no me gusta?": "What if I don't like it?",
"Tienes 7 días de garantía. Pides el reembolso en ese plazo y te devolvemos todo el dinero.": "You have a 7-day guarantee. Ask for a refund within that time and we give all your money back.",
"¿Tiene soporte?": "Is there support?",
"Sí. El soporte es por WhatsApp, de lunes a viernes, directo desde el botón de Soporte de la app. También puedes escribir al correo suportevidraceiropro@gmail.com.": "Yes. Support is by WhatsApp, Monday to Friday, straight from the Support button in the app. You can also email suportevidraceiropro@gmail.com.",
"Última pregunta": "Last question",
"Tu competencia ya manda en 3D.": "Your competition already sends 3D.",
"¿Y tú?": "Do you?",
"El próximo presupuesto que mandes puede ser el primero que tu cliente aprueba en el momento.": "The next quote you send could be the first one your client approves on the spot.",
"Soporte: suportevidraceiropro@gmail.com": "Support: suportevidraceiropro@gmail.com",
"desde US$ 14.99/mes": "from US$ 14.99/mo",
"Suscribirme": "Subscribe",
"Plan Individual": "Individual plan",
"¿Cómo quieres pagar?": "How do you want to pay?",
"Tarjeta": "Card",
"Pago seguro · acceso en el momento, por correo · 7 días de garantía": "Secure payment · instant access by email · 7-day guarantee",
}
# atributos (alt, aria-label, content, data-a)
A = {
"Proyecto en 3D y presupuesto listo en el celular para vidrieros y carpinteros de aluminio. Manda el enlace por WhatsApp y cierra más presupuestos.": "3D projects and ready quotes on your phone for glass and aluminum installers. Send the link by WhatsApp and close more quotes.",
"Proyecto de mampara de esquina girando en 3D en la app": "Corner shower project rotating in 3D in the app",
"Modelos disponibles": "Available models",
"Ejemplo de conversación en WhatsApp": "Example WhatsApp conversation",
"Forma de cobro": "Billing",
"US$ 129 al año · ahorras US$ 50.88": "US$ 129 a year · you save US$ 50.88",
"US$ 197 al año · ahorras US$ 42.88": "US$ 197 a year · you save US$ 42.88",
"Sello de garantía de 7 días": "7-day guarantee seal",
"Cerrar": "Close",
}
def txt(m):
    a, t, b = m.group(1), m.group(2), m.group(3)
    k = t.strip()
    if k in T:
        t = t.replace(k, T[k])
    return a + t + b
partes = re.split(r'(<script.*?</script>|<style.*?</style>)', s, flags=re.S)
for i, p in enumerate(partes):
    if p.startswith('<script') or p.startswith('<style'):
        continue
    p = re.sub(r'(>)([^<]+)(<)', txt, p)
    for k, v in A.items():
        p = p.replace('"' + k + '"', '"' + v + '"')
    partes[i] = p
s = ''.join(partes)

def rep(a, b, n=1):
    global s
    if a not in s:
        raise SystemExit('não achei: ' + a[:80])
    s = s.replace(a, b) if n == 0 else s.replace(a, b, n)

rep('<html lang="es"', '<html lang="en"')
rep("No se pudo reproducir aquí. Toca de nuevo.", "Couldn’t play here. Tap again.")
rep("equipe:{nome:'Equipo',", "equipe:{nome:'Team',")
rep("'Plan ' + P.nome + (an ? ' · anual' : ' · mensual')", "P.nome + ' plan' + (an ? ' · yearly' : ' · monthly')")
rep("(an ? '/año' : '/mes')", "(an ? '/yr' : '/mo')")
rep("Abriendo el pago…", "Opening checkout…")
rep("El pago estará disponible muy pronto.", "Payment will be available very soon.")
rep("lang: 'es'", "lang: 'en'")
rep("No se pudo abrir el pago. Inténtalo de nuevo.", "Couldn’t open the checkout. Please try again.")
rep("Sin conexión. Inténtalo de nuevo.", "No connection. Please try again.")
rep("'pagina-latam'", "'pagina-en'", 0)

# 13/12/2026: pixel próprio do inglês (Vidraceiro Pro EN)
rep('data-pixels="1743506230522709"', 'data-pixels="1518957250123816"')

os.makedirs(R + '/public/en', exist_ok=True)
open(R + '/public/en/index.html', 'w', encoding='utf-8').write(s)
# avisa se sobrou espanhol visível
vis = re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S)
vis = re.sub(r'<[^>]+>', '\n', vis)
sus = sorted(set(l.strip() for l in vis.split('\n') if re.search(r'[áéíóúñ¿¡]|\b(el|la|los|las|del|para|por|con|tu|que|presupuesto|vidrier)\b', l.strip(), re.I)))
print('ok', len(s), 'sobrou espanhol?', sus[:20])

# 14/12: páginas de fora com plano único (Equipo/Team)
import subprocess,sys
subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'plano_unico.py')],check=True)
