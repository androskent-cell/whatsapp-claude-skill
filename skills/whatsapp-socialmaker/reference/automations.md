# Automations: answer on WhatsApp without being on the phone

A customer writes a word (PRICE, CLASS, TOUR) and gets the answer in seconds, with buttons to choose, even at 2 a.m. On WhatsApp the customer always writes first, so the job is: make it easy to write the word, then answer well.

## The two triggers on WhatsApp

| Trigger | Example | Best for |
| --- | --- | --- |
| Keyword | They send "PRICES" or "Hi, I want the GUIDE" | Prices, a guide, a catalog, a booking link, a quote |
| Greeting (anyMessage) | The first message of someone who never wrote before and did not use a keyword | Welcome + a menu of options |

A keyword wins over the greeting. The greeting goes only to people writing for the first time, so regulars are not greeted again and again.

## Step 1: the door (how people get to write the word)

People do not guess keywords. Put the word in the door they use:

- **Link with the message already typed** (Instagram bio, stories, posts, email, website): `https://wa.me/<number>?text=<message>`. The number with country code and no +, spaces or dashes; the text URL-encoded. Write the word inside the text: «Hola, quiero los PRECIOS», "Hi, I'd like the GUIDE", «Oi, quero o CARDÁPIO», «Bonjour, je voudrais le TARIF». Mexico: 52 + 10 digits (no 1). Argentina: 549 + area code without the 15.
- **QR code** of that same link on a flyer, a business card, the counter, a property sign.
- **Click-to-WhatsApp ads** (Instagram and Facebook): set the ad's pre-filled message with the word.
- **The post or the video:** «Escríbeme PRECIOS al WhatsApp del perfil».

In Build mode, `get_automation_targets` returns the user's WhatsApp numbers and links; build the wa.me link with the message for THAT automation.

## Step 2: the word

- Short, unique, easy to type: PRICES, MENU, CLASS, TOUR, QUOTE, GUIDE, AGENDA.
- SocialMaker ignores capitals and accents (PREÇO = preco) and finds the word ANYWHERE in the message. So avoid words hidden inside common ones: HORA is inside «ahora», CITA inside «felicitaciones», CASA inside «casamento», OI inside «oito». Run `scripts/wa_check.py keywords` to catch them.
- Avoid words people send anyway (hola, hi, info, gracias, ok, oi, obrigado, bonjour, merci): use the greeting for those.
- Add the common variants: PRECIO, PRECIOS; MENU, MENÚ; TOUR, VISITA.

## Step 3: the answer (deliver first)

- **First line = what they asked for.** The price, the guide, the times. Not «¡Gracias por escribirnos! En breve…».
- **3 to 6 short lines.** WhatsApp is read on a phone.
- **Buttons when there are choices:**
  - 1 to 3 options → buttons under the message. Each button title: **20 characters max**, no emojis needed.
  - 4 to 10 options → a list the person opens with a button (button text 20 characters max). Each row title **24 characters max**, optional description **72 characters max**.
  - Each option can have its own answer (text, link, PDF, booking card, products) and, on Pro, a tag.
- **One link per message.** With buttons, the link goes inside the text.
- **Name of the person:** use it only if you are sure it comes from WhatsApp (SocialMaker fills it); never invent one.
- SocialMaker adds «Respuesta automática» at the end of the first message, so do not write "this is an automatic message".

Templates by language (fill the braces):

- ES: «¡Hola! Aquí tienes {lo que pidió}: {enlace o detalle}. ¿Qué te interesa? Elige una opción 👇» + buttons {opción 1} · {opción 2} · {Hablar conmigo}
- EN: "Hi! Here's {the thing}: {link or detail}. What would you like? Pick one 👇" + {option 1} · {option 2} · {Talk to me}
- PT: «Oi! Aqui está {o que pediu}: {link ou detalhe}. O que você procura? Escolhe aqui 👇» + {opção 1} · {opção 2} · {Falar comigo}
- FR: «Bonjour ! Voici {ce que vous avez demandé} : {lien ou détail}. Qu'est-ce qui vous intéresse ? 👇» + {option 1} · {option 2} · {Parler avec moi}

Always include a way to reach a person ("Talk to me", «Falar comigo», «Parler avec moi»): Meta's policy asks for a quick, clear way to reach a human when replies are automatic, and it is the most tapped button for high-ticket services (real estate, courses, agencies).

## Step 4: the follow-up (optional)

Up to 3 follow-ups, all inside the 24 hours after the customer wrote; they stop when the person replies, taps or writes STOP. One is usually enough: «¿Pudiste ver los precios? Si quieres, te aparto un lugar para esta semana.» Each follow-up counts toward the 1,000 free messages a month.

## Ready-made recipes (the real niches)

| Business | Word (ES · EN · PT · FR) | Answer and buttons |
| --- | --- | --- |
| Content creator, travel or lifestyle | GUÍA · GUIDE · GUIA · GUIDE | The guide PDF + Presets · Collabs · Talk to me |
| Photographer, designer | PAQUETES · PACKAGES · PACOTES · FORFAITS | A list of 4 packages, each with its price and the booking link |
| English or language teacher | CLASE · CLASS · AULA · COURS | Trial class booking + Schedules · Prices · Levels |
| Real estate agent | VISITA · TOUR · VISITA · VISITE | The property video, price and area + Book a visit · Similar homes · Talk to me |
| Marketing agency, freelancer | AUDITORÍA · AUDIT · AUDITORIA · AUDIT | 3 questions as buttons (Instagram · Ads · Both), each with its own answer and tag |
| Developer, technician | COTIZAR · QUOTE · ORÇAMENTO · DEVIS | What to send (photo, model, problem) + the booking link for a call |
| Coach, online course | PROGRAMA · PROGRAM · PROGRAMA · PROGRAMME | Program PDF + Dates · Price · Payment plans |
| Shop | CATÁLOGO · CATALOG · CATÁLOGO · CATALOGUE | The catalog link with order-by-WhatsApp |

## Write mode

Give the user: the wa.me link with the word, the word and its variants, the first message, the buttons (or list rows) with their answers and one follow-up. Explain that the WhatsApp Business app can only send ONE greeting and ONE away message with no buttons, so the keyword replies and the buttons need a tool like SocialMaker. Then one line on connecting it.

## Build mode

1. `get_whatsapp_status`: confirm the number and that the free messages are not used up.
2. `list_automations`: do not duplicate a word already in use on that number.
3. `get_automation_targets` for the exact links (booking page, catalog, link in bio, products, WhatsApp numbers).
4. Show the full plan: words, first message, buttons and their answers, follow-up. On yes, `create_automation` with `platform` WhatsApp and type `dm_keyword` (it is created OFF). Tell the user any `networkNotes`.
5. Ask "Turn it on now?" Only on yes, `set_automation_status`.
6. Give the wa.me link with the word so they can put it in their Instagram bio and test it from another phone.

## Never

- Message people who did not write first, or "import" a contact list to message it.
- Hide the price behind "first tell me about you" when they asked for the price.
- Build an "ask me anything" AI bot: the answers are about the business.
- Turn on an automation the user has not approved.
