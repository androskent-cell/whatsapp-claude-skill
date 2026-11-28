#!/usr/bin/env python3
"""Check WhatsApp Business texts against WhatsApp's limits and Meta's review rules.
No dependencies. Spanish, English, Portuguese and French.

  python3 wa_check.py template "Hi {{name}}, your class is on {{day}} at {{time}}. Reply to change it." --category utility
  python3 wa_check.py template - --category marketing --footer "Reply STOP to stop" < template.txt
  python3 wa_check.py message "Here are my packages 👇" --list "Portrait|Brand|Couple|Event" --list-button "See packages"
  python3 wa_check.py message "The trial class is free." --buttons "Schedules|Prices|Talk to me"
  python3 wa_check.py keywords "HORA,PRICE,MENU" --lang all

A text can come from a file path or "-" (standard input) instead of quotes.
Exit code 1 when there is at least one ERROR (Meta or WhatsApp will refuse it).
WARN lines are things that often get a template rejected, recategorized or ignored.
"""
import argparse
import os
import re
import sys
import unicodedata

# WhatsApp Cloud API limits (characters).
LIMITES = {
    "template_body": 1024,
    "template_header": 60,
    "template_footer": 60,
    "template_button": 25,
    "template_buttons": 10,
    "template_name": 512,
    "text": 4096,
    "interactive_body": 1024,
    "interactive_header": 60,
    "interactive_footer": 60,
    "reply_buttons": 3,
    "reply_button_title": 20,
    "list_rows": 10,
    "list_row_title": 24,
    "list_row_description": 72,
    "list_button": 20,
}

# Words that make Meta treat a template as MARKETING (promotions, offers).
PROMO = {
    "es": ["oferta", "descuento", "promo", "promocion", "rebaja", "aprovecha", "gratis", "regalo", "black friday", "buen fin",
           "cupon", "compra ya", "ultimos dias", "por tiempo limitado", "2x1", "envio gratis", "nuevo producto", "no te lo pierdas"],
    "en": ["offer", "discount", "promo", "sale", "deal", "free", "gift", "black friday", "coupon", "buy now", "limited time",
           "last chance", "% off", "new arrival", "don't miss", "dont miss"],
    "pt": ["oferta", "desconto", "promo", "promocao", "aproveite", "gratis", "brinde", "black friday", "cupom", "compre ja",
           "ultimos dias", "por tempo limitado", "frete gratis", "lancamento", "nao perca"],
    "fr": ["offre", "promo", "reduction", "remise", "soldes", "gratuit", "cadeau", "black friday", "code promo", "achetez",
           "derniers jours", "duree limitee", "livraison offerte", "nouveaute", "ne manquez pas"],
}

# Phrases that hide the price (against consumer rules in Brazil and France, and they lose sales everywhere).
PRECIO_OCULTO = ["precio por inbox", "info por privado", "precio al privado", "te paso info", "preco no direct", "preço no direct",
                 "valor inbox", "valor no privado", "chama no privado", "price in dm", "dm for price", "prix en mp", "prix en privé"]

ACORTADORES = re.compile(r"\b(bit\.ly|tinyurl\.com|goo\.gl|t\.co|ow\.ly|cutt\.ly|is\.gd|rebrand\.ly|shorturl\.at)/", re.I)

# Common words people type in WhatsApp chats, by language. A keyword found INSIDE one of
# these fires the automation by mistake (SocialMaker matches the keyword anywhere in the
# message, ignoring capitals and accents).
COMUNES = {
    "es": """hola holi buenas buenos dias tardes noches gracias muchas porfa favor quiero quisiera necesito puedo podria puedes
tienes tienen hacen saber mandar mandame enviame pasame precio precios cuanto cuesta costo cuestan horario horarios hora
ahora ahorita mañana manana semana hoy ayer tarde temprano minutos donde cuando como porque tambien todavia mucho poco
nada algo todo bien mal listo vale okey perfecto genial excelente claro saludos amigo amiga señor señora senor senora
informacion interesa interesado interesada disponible disponibilidad ubicacion direccion envio envios pago pagos tarjeta
transferencia efectivo deposito factura recibo cotizacion cotizar presupuesto servicio servicios clase clases curso cursos
inscripcion inscribirme nivel maestra maestro profe profesor alumno alumna examen casa casas casamiento departamento depa
renta rentar venta vender comprar terreno credito hipoteca enganche mensualidad contrato visita recorrido foto fotos sesion
paquete paquetes menu pedido pedidos entrega domicilio ayuda agenda agendar cita citas reservar reserva apartar confirmar
cancelar cambiar talla color modelo marca garantia reparacion pantalla bateria descuento oferta promocion gratis prueba
felicidades felicitaciones cumpleaños cumpleanos navidad bendiciones mensaje numero celular llamada llamar link enlace pagina
catalogo instagram facebook whatsapp video audio diseño diseno web pagina landing tienda producto productos medida medidas""",
    "en": """hi hello hey thanks thank you please want would like need can could do does price prices how much cost costs
schedule hours hour now today tomorrow tonight week weekend morning afternoon evening minutes where when what why because
also still much little nothing something everything good great fine okay ok perfect sure cool awesome friend information
info interested available availability location address shipping delivery payment pay card transfer cash deposit invoice
receipt quote estimate service services class classes course courses level teacher student exam house home homes apartment
rent rental sale sell buy land mortgage contract showing tour visit photo photos session package packages menu order orders
help booking book appointment reserve confirm cancel change size color model brand warranty repair screen battery discount
offer free trial birthday christmas message number phone call link page catalog video audio design website landing shop
store product products""",
    "pt": """oi ola bom dia boa tarde noite obrigado obrigada valeu por favor quero queria preciso posso poderia pode tem
fazem saber mandar manda envia passa preco precos quanto custa custo valor horario horarios hora agora amanha semana hoje
ontem cedo minutos onde quando como porque tambem ainda muito pouco nada algo tudo bem mal certo beleza blz perfeito otimo
claro amigo amiga senhor senhora informacao informacoes interesse interessado interessada disponivel disponibilidade
localizacao endereco entrega frete pagamento pix cartao transferencia dinheiro boleto nota orcamento servico servicos aula
aulas curso cursos inscricao nivel professora professor aluno aluna prova casa casamento apartamento ape aluguel alugar venda
vender comprar terreno financiamento contrato visita foto fotos ensaio pacote pacotes cardapio pedido pedidos delivery ajuda
agenda agendar marcar consulta reserva reservar confirmar cancelar trocar tamanho cor modelo marca garantia conserto tela
bateria desconto oferta promocao gratis teste aniversario natal parabens mensagem numero celular ligacao ligar link pagina
catalogo instagram whatsapp zap video audio design site loja produto produtos oito""",
    "fr": """bonjour bonsoir salut merci beaucoup svp plait voudrais veux besoin peux pourriez pouvez avez faites savoir envoyer
envoie prix tarif tarifs combien coute horaires heure maintenant aujourd demain semaine weekend matin apres-midi soir minutes
ou quand comment pourquoi aussi encore peu rien quelque chose tout bien mal ok parfait super genial ami amie monsieur madame
information informations interesse interessee disponible disponibilite adresse livraison paiement carte virement especes
facture devis service services cours niveau prof professeur eleve examen maison appartement location louer vente vendre
acheter terrain credit contrat visite photo photos seance forfait forfaits menu commande commandes aide rendez-vous rdv
reserver reservation confirmer annuler changer taille couleur modele marque garantie reparation ecran batterie remise offre
promo gratuit essai anniversaire noel message numero portable appel appeler lien page catalogue video audio site boutique
produit produits""",
}

# Words people send anyway: a keyword equal to one of these fires on almost every chat.
GENERICAS = {"hola", "holi", "buenas", "gracias", "info", "informacion", "hi", "hello", "hey", "thanks", "ok", "okay", "oi", "ola",
             "obrigado", "obrigada", "bonjour", "salut", "merci", "si", "yes", "sim", "oui", "no", "nao", "non"}


def normalizar(texto):
    """Like SocialMaker: lowercase and no accents (PREÇO = preco)."""
    t = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn")


def leer(valor):
    if valor == "-":
        # Bytes, not text: on Windows the console would decode standard input with its own code page.
        datos = sys.stdin.buffer.read()
        try:
            return datos.decode("utf-8")
        except UnicodeDecodeError:
            return datos.decode("latin-1")
    if valor and len(valor) < 260 and os.path.isfile(valor):
        with open(valor, encoding="utf-8") as f:
            return f.read()
    return valor


def largo(texto):
    # WhatsApp counts characters; emojis made of several code points count as several.
    return len(texto)


class Informe:
    def __init__(self):
        self.lineas = []
        self.errores = 0

    def error(self, msg):
        self.errores += 1
        self.lineas.append("ERROR  " + msg)

    def aviso(self, msg):
        self.lineas.append("WARN   " + msg)

    def ok(self, msg):
        self.lineas.append("OK     " + msg)

    def imprimir(self):
        print("\n".join(self.lineas) if self.lineas else "OK     nothing to fix")
        print("\n%s" % ("Fix the ERROR lines before using it." if self.errores else "No errors."))
        return 1 if self.errores else 0


def revisar_formato(texto, inf):
    if "**" in texto or "__" in texto:
        inf.aviso("WhatsApp uses *bold* and _italic_ with ONE symbol; ** or __ show as symbols.")
    if re.search(r"^\s*#{1,6}\s", texto, re.M):
        inf.aviso("Lines starting with # show the # on WhatsApp: remove the markdown title.")
    for simbolo, nombre in (("*", "bold"), ("~", "strikethrough")):
        if texto.count(simbolo) % 2:
            inf.aviso("An odd number of %s: one %s mark is not closed." % (simbolo, nombre))
    if chr(0x2014) in texto:
        inf.aviso("Long dash found: use a comma, a colon or a period (run humanize.py).")
    bajo = PRECIO_OCULTO
    t = normalizar(texto)
    for frase in bajo:
        if normalizar(frase) in t:
            inf.aviso("«%s» hides the price: write the price (in Brazil and France it must be visible)." % frase)
            break


def idioma_de(texto):
    t = " " + normalizar(texto) + " "
    marcas = {
        "es": [" el ", " la ", " de ", " que ", " tu ", " para ", " hola", " gracias", " clase", " cita "],
        "en": [" the ", " your ", " you ", " and ", " to ", " is ", " hi ", " thanks", " reply "],
        "pt": [" voce", " seu ", " sua ", " nao ", " obrigad", " oi ", " para ", " aula", " com "],
        "fr": [" le ", " la ", " les ", " vous ", " votre ", " est ", " bonjour", " merci", " pour "],
    }
    puntos = {k: sum(t.count(m) for m in v) for k, v in marcas.items()}
    mejor = max(puntos, key=puntos.get)
    return mejor if puntos[mejor] else "en"


def cmd_template(a):
    inf = Informe()
    texto = leer(a.text).strip("\n")
    n = largo(texto)
    if n == 0:
        inf.error("The body is empty.")
        return inf.imprimir()
    if n > LIMITES["template_body"]:
        inf.error("Body has %d characters; the limit is %d." % (n, LIMITES["template_body"]))
    else:
        inf.ok("Body: %d of %d characters." % (n, LIMITES["template_body"]))

    variables = re.findall(r"\{\{\s*([^{}]*?)\s*\}\}", texto)
    numericas = [v for v in variables if v.isdigit()]
    nombradas = [v for v in variables if not v.isdigit()]
    if numericas and nombradas:
        inf.error("Mixes numbered {{1}} and named {{name}} fields: use one kind.")
    if numericas:
        orden = []
        for v in numericas:
            if int(v) not in orden:
                orden.append(int(v))
        if sorted(orden) != list(range(1, len(orden) + 1)):
            inf.error("Numbered fields must be {{1}}, {{2}}, {{3}}… with no gaps (found %s)." % ", ".join("{{%d}}" % x for x in orden))
    if re.search(r"\{[^{}]*\}", re.sub(r"\{\{[^{}]*\}\}", "", texto)):
        inf.error("A field with single braces {x}: fields use double braces {{x}}.")
    for v in nombradas:
        if re.search(r"[#$%]", v):
            inf.error("Field {{%s}}: Meta rejects #, $ or %% inside a field." % v)
        elif not re.fullmatch(r"[a-z0-9_]{1,40}", v):
            inf.aviso("Field {{%s}}: for Meta directly, named fields are lowercase letters, numbers and underscores without accents ({{first_name}}). SocialMaker converts any name for you." % v)

    sin_espacios = texto.strip()
    if re.match(r"^\{\{[^{}]+\}\}", sin_espacios):
        inf.error("The text starts with a field: Meta rejects it. Add words before the first field.")
    if re.search(r"\{\{[^{}]+\}\}[\s.,!?;:)]*$", sin_espacios):
        inf.error("The text ends with a field: Meta rejects it. Add words after the last field.")
    if re.search(r"\}\}\s*\{\{", texto):
        inf.error("Two fields next to each other ({{a}} {{b}}): put words between them.")
    if variables:
        fijo = re.sub(r"\{\{[^{}]*\}\}", " ", texto)
        palabras = len(re.findall(r"\w+", fijo, re.U))
        if palabras < 2 * len(variables) + 2:
            inf.aviso("%d fields for %d fixed words: Meta often rejects templates with too many fields for their length. Add more fixed text." % (len(variables), palabras))
        inf.ok("%d field(s): each one needs a realistic example when you send it to Meta." % len(variables))

    if ACORTADORES.search(texto):
        inf.aviso("Link shorteners (bit.ly and similar) get templates rejected: use the full link of your own site.")
    if re.search(r"\n\s*\n\s*\n", texto):
        inf.aviso("More than one empty line in a row: keep at most one.")

    cat = (a.category or "").lower()
    lang = a.lang if a.lang != "auto" else idioma_de(texto)
    t = normalizar(texto)
    promo = [p for p in PROMO.get(lang, []) + (PROMO["en"] if lang != "en" else []) if re.search(r"(?<!\w)" + re.escape(p), t)]
    if cat == "utility" and promo:
        inf.aviso("Category UTILITY but it sounds like a promotion (%s): Meta may change it to MARKETING. Keep utility to the order, the appointment or the account." % ", ".join(sorted(set(promo))[:5]))
    if cat == "marketing":
        if not re.search(r"\b(stop|parar|baja|unsubscribe|desinscri|ne plus recevoir|cancelar)\b", t):
            inf.aviso("Marketing template without a way to stop (e.g. «Reply STOP to stop», «Responde STOP», «Responda PARAR», «Répondez STOP»): add it in the text or the footer.")
        inf.ok("Marketing: only to people who agreed to receive messages. Meta does not deliver marketing templates to US (+1) numbers.")
    if cat == "authentication":
        inf.aviso("Authentication templates use Meta's fixed text with the code: you only choose options, not the wording.")

    for etiqueta, valor, tope in (("Header", a.header, LIMITES["template_header"]), ("Footer", a.footer, LIMITES["template_footer"])):
        if valor:
            if largo(valor) > tope:
                inf.error("%s has %d characters; the limit is %d." % (etiqueta, largo(valor), tope))
            if etiqueta == "Footer" and "{{" in valor:
                inf.error("The footer cannot have fields.")
    if a.buttons:
        botones = [b.strip() for b in a.buttons.split("|") if b.strip()]
        if len(botones) > LIMITES["template_buttons"]:
            inf.error("%d buttons; a template takes %d at most." % (len(botones), LIMITES["template_buttons"]))
        for b in botones:
            if largo(b) > LIMITES["template_button"]:
                inf.error("Button «%s» has %d characters; the limit is %d." % (b, largo(b), LIMITES["template_button"]))
    if a.name is not None:
        nombre = a.name
        if not re.fullmatch(r"[a-z0-9_]{1,512}", nombre):
            inf.error("Name «%s»: only lowercase letters, numbers and underscores (e.g. class_reminder)." % nombre)

    revisar_formato(texto, inf)
    return inf.imprimir()


def cmd_message(a):
    inf = Informe()
    texto = leer(a.text).strip("\n")
    interactivo = bool(a.buttons)
    # A list message takes up to 4,096 characters of body; reply buttons and link buttons, 1,024.
    tope = LIMITES["interactive_body"] if interactivo else LIMITES["text"]
    n = largo(texto)
    if n > tope:
        inf.error("Text has %d characters; the limit is %d%s." % (n, tope, " for a message with reply buttons" if interactivo else ""))
    else:
        inf.ok("Text: %d of %d characters." % (n, tope))
    lineas = [l for l in texto.splitlines() if l.strip()]
    if len(lineas) > 8 or n > 600:
        inf.aviso("%d lines / %d characters: long for a phone screen. Aim for 3 to 6 short lines." % (len(lineas), n))
    enlaces = re.findall(r"https?://\S+|wa\.me/\S+", texto)
    if len(enlaces) > 1:
        inf.aviso("%d links in one message: keep one, the one for the next step." % len(enlaces))
    if a.buttons and a.list:
        inf.error("Use buttons OR a list, not both.")
    if a.buttons:
        botones = [b.strip() for b in a.buttons.split("|") if b.strip()]
        if len(botones) > LIMITES["reply_buttons"]:
            inf.error("%d buttons: WhatsApp shows 3 at most. With 4 to 10 options use --list (SocialMaker does it for you)." % len(botones))
        vistos = set()
        for b in botones:
            if largo(b) > LIMITES["reply_button_title"]:
                inf.error("Button «%s» has %d characters; the limit is %d." % (b, largo(b), LIMITES["reply_button_title"]))
            if normalizar(b) in vistos:
                inf.error("Two buttons say «%s»: each button needs a different text." % b)
            vistos.add(normalizar(b))
        if botones and len(enlaces):
            inf.aviso("With reply buttons the link goes inside the text (WhatsApp cannot show a link button and reply buttons together).")
    if a.list:
        filas = [f.strip() for f in a.list.split("|") if f.strip()]
        if len(filas) > LIMITES["list_rows"]:
            inf.error("%d rows: a list takes %d at most." % (len(filas), LIMITES["list_rows"]))
        for f in filas:
            if largo(f) > LIMITES["list_row_title"]:
                inf.error("Row «%s» has %d characters; the limit is %d." % (f, largo(f), LIMITES["list_row_title"]))
        if a.list_desc:
            for d in [d.strip() for d in a.list_desc.split("|")]:
                if largo(d) > LIMITES["list_row_description"]:
                    inf.error("Row description «%s…» has %d characters; the limit is %d." % (d[:30], largo(d), LIMITES["list_row_description"]))
        boton = a.list_button or ""
        if not boton:
            inf.aviso("A list needs the text of the button that opens it (e.g. «Ver opciones», \"See options\"): pass --list-button.")
        elif largo(boton) > LIMITES["list_button"]:
            inf.error("List button «%s» has %d characters; the limit is %d." % (boton, largo(boton), LIMITES["list_button"]))
    for etiqueta, valor, tope2 in (("Header", a.header, LIMITES["interactive_header"]), ("Footer", a.footer, LIMITES["interactive_footer"])):
        if valor and largo(valor) > tope2:
            inf.error("%s has %d characters; the limit is %d." % (etiqueta, largo(valor), tope2))
    revisar_formato(texto, inf)
    return inf.imprimir()


def cmd_keywords(a):
    inf = Informe()
    palabras = [k.strip() for k in leer(a.words).replace("\n", ",").split(",") if k.strip()]
    if not palabras:
        inf.error("No keywords.")
        return inf.imprimir()
    langs = list(COMUNES) if a.lang == "all" else [a.lang]
    vistas = {}
    for k in palabras:
        kn = normalizar(k)
        if kn in vistas:
            inf.aviso("«%s» and «%s» are the same keyword for SocialMaker (capitals and accents are ignored)." % (vistas[kn], k))
            continue
        vistas[kn] = k
        if len(kn) < 3:
            inf.error("«%s» is too short: it appears inside many words." % k)
            continue
        generica = kn in GENERICAS
        if generica:
            inf.aviso("«%s» is a word people send in almost every chat: it fires all the time. Use the greeting for that, or a more specific word." % k)
        dentro = []
        for lang in langs:
            for w in COMUNES[lang].split():
                wn = normalizar(w)
                # The plural of the same word is fine: PRECIO also catching «precios» is the point.
                if kn in wn and kn != wn and not (wn.startswith(kn) and wn[len(kn):] in ("s", "es")):
                    dentro.append(w)
        if dentro:
            unicas = sorted(set(dentro))[:6]
            inf.aviso("«%s» is inside %s: a message with those words fires it too. Pick another word or accept it." % (k, ", ".join("«%s»" % x for x in unicas)))
        elif not generica:
            inf.ok("«%s»: not hidden inside common chat words." % k)
        for otra in list(vistas):
            if otra != kn and (otra in kn or kn in otra):
                corta, larga = (vistas[otra], k) if len(otra) < len(kn) else (k, vistas[otra])
                inf.ok("You only need «%s»: it already catches «%s»." % (corta, larga))
    return inf.imprimir()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    t = sub.add_parser("template", help="A message template sent to Meta for review")
    t.add_argument("text", help="The body text, a file path or - for standard input")
    t.add_argument("--category", choices=["utility", "marketing", "authentication"], default=None)
    t.add_argument("--header")
    t.add_argument("--footer")
    t.add_argument("--buttons", help="Button texts separated by |")
    t.add_argument("--name", help="The template name (lowercase_with_underscores)")
    t.add_argument("--lang", default="auto", choices=["auto", "es", "en", "pt", "fr"])
    t.set_defaults(fn=cmd_template)

    m = sub.add_parser("message", help="A reply inside the 24 hours, with buttons or a list")
    m.add_argument("text", help="The message text, a file path or - for standard input")
    m.add_argument("--buttons", help="Reply buttons separated by | (max 3)")
    m.add_argument("--list", help="List rows separated by | (max 10)")
    m.add_argument("--list-desc", help="Row descriptions separated by |, same order")
    m.add_argument("--list-button", help="Text of the button that opens the list")
    m.add_argument("--header")
    m.add_argument("--footer")
    m.set_defaults(fn=cmd_message)

    k = sub.add_parser("keywords", help="The keywords of an automation")
    k.add_argument("words", help="Keywords separated by commas")
    k.add_argument("--lang", default="all", choices=["all", "es", "en", "pt", "fr"])
    k.set_defaults(fn=cmd_keywords)

    a = ap.parse_args()
    sys.exit(a.fn(a))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
